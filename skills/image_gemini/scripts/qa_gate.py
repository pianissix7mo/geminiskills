#!/usr/bin/env python3
"""Image Gemini V4.7 offline Style 3 QA gate (self-contained, zero GitHub dependency)."""
import argparse, hashlib, io, json, math, os, re, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
from fractions import Fraction

VERSION = 'Image Gemini V4.7'
SLIDE = re.compile(r'^\s*#{0,6}\s*(?:【|\[)?\s*(?:Slide|Scene)\s*(\d+)(?:\s*[｜|:：\-–—]\s*.*|\s*[】\]]\s*|\s*)$', re.I)
MEDIA = re.compile(r'^(?:slide|scene)[-_ ]*0*([1-9]\d*)(?:[-_ ][^.]*)?\.(png|jpg|jpeg|webp|mp4)$', re.I)
TAG = re.compile(r'\[(?=[^\[\]\r\n]*[^\W\d_])[^\[\]\r\n]+\]')
RULE = re.compile(r'\s*[-*_]{3,}\s*')
HOOK = re.compile(r'^\s*(?:#+\s*)?[【\[]?\s*HOOK\b', re.I)
PLACEHOLDER = re.compile(r'(?i)(?:\*{1,2})?(?:title|untitled|video title|slideshow title|episode\s*\d+|ep\s*\d+|标题|主标题|视频标题|未命名)(?:\*{1,2})?')
NARR = {'original_narration.txt', 'narration.txt'}
IMG = {'.png', '.jpg', '.jpeg', '.webp'}
MEDIA_EXT = IMG | {'.mp4'}
AUDIO = {'.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg', '.opus', '.wma', '.aiff', '.aif', '.alac', '.m4b', '.webm'}


def require(ok, msg):
    if not ok: raise ValueError(msg)


def sha_stream(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
    return h.hexdigest()


def sha_file(p):
    with open(p, 'rb') as f: return sha_stream(f)


def base(n): return PurePosixPath(n).name.casefold()
def ext(n): return PurePosixPath(n).suffix.casefold()
def parent(n): return PurePosixPath(n).parent


def json_load(raw):
    def unique(pairs):
        out = {}
        for k, v in pairs:
            require(k not in out, f'duplicate JSON key: {k}')
            out[k] = v
        return out
    def invalid(v): raise ValueError(f'invalid JSON constant: {v}')
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique, parse_constant=invalid)


def json_file(p): return json_load(Path(p).read_bytes())
def write_new(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    with open(p, 'x', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, indent=2)


def inventory(z):
    entries = z.infolist(); count = sum(not i.is_dir() for i in entries)
    require(1 <= count <= 500 and len(entries) <= 1000, 'ZIP file count outside 1–500 or >1000 total entries')
    require(sum(i.file_size for i in entries if not i.is_dir()) <= 2 * 1024**3, 'ZIP exceeds 2 GiB uncompressed')
    out = {}; seen = set(); kinds = {}
    for i in entries:
        n = i.orig_filename; parts = n.rstrip('/').split('/')
        require(n == i.filename and not n.startswith('/') and '\\' not in n and n.casefold() != '.extracted-ok' and not re.search(r'[\x00-\x1f<>:"|?*]', n) and all(p not in ('', '.', '..') and p == p.rstrip(' .') and not re.fullmatch(r'(?i)(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?', p) for p in parts), f'unsafe Windows ZIP path: {n}')
        key = n.rstrip('/').casefold(); require(key not in seen, f'duplicate/case collision: {n}'); seen.add(key)
        mode = (i.external_attr >> 16) & 0o170000
        require(mode not in {stat.S_IFLNK, stat.S_IFCHR, stat.S_IFBLK, stat.S_IFIFO, stat.S_IFSOCK}, f'unsafe special member: {n}')
        require(not i.flag_bits & 1, f'encrypted member: {n}')
        kinds[key] = i.is_dir()
        with z.open(i) as f: digest = sha_stream(f)
        out[n] = {'size': i.file_size, 'sha256': digest, 'directory': i.is_dir()}
    for key in kinds:
        for p in PurePosixPath(key).parents:
            if str(p) != '.': require(kinds.get(str(p), True), f'file/directory path collision: {key}')
    return out


def files(inv): return [n for n, v in inv.items() if not v['directory']]
def one(names, nameset, label):
    hits = [n for n in names if base(n) in nameset]; require(len(hits) == 1, f'{label}: expected exactly one, got {hits}'); return hits[0]


def narration(raw):
    lines = raw.decode('utf-8-sig').splitlines()
    i = next((i for i, l in enumerate(lines) if l.strip()), None)
    require(i is not None, 'SLIDESHOW_NARRATION: empty')
    line = lines[i]; title = line.strip().lstrip('#').strip()
    require(title and len(title) <= 100 and not SLIDE.match(line.replace('**', '')) and not TAG.fullmatch(title), f'SLIDESHOW_TITLE: invalid first nonempty line {line!r} ({len(title)} chars)')
    require(not PLACEHOLDER.fullmatch(title), 'SLIDESHOW_TITLE: placeholder main title')
    require(not any(HOOK.match(l) for l in lines), 'SLIDESHOW_HOOK: independent HOOK')
    malformed = re.compile(r'^\s*#{0,6}\s*[【\[]\s*(?:Slide|Scene)\s*\d+\s*[】\]]\s*\S', re.I)
    require(not any(malformed.match(l.replace('**', '')) for l in lines),
            'use Slide 1: Title or a standalone bracketed heading')
    heads = [(j, int(m.group(1))) for j, l in enumerate(lines) if (m := SLIDE.match(l.replace('**', '')))]
    require(heads and [n for _, n in heads] == list(range(1, len(heads) + 1)), 'SLIDESHOW_SCENES: missing/nonconsecutive/duplicate Slide numbers')
    require(not any(l.strip() and not RULE.fullmatch(l) for l in lines[i + 1:heads[0][0]]), 'SLIDESHOW_PRELUDE: orphan prelude')
    bodies = []
    for j, (start, n) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        body = '\n'.join(l for l in lines[start + 1:end] if not RULE.fullmatch(l)).strip()
        require(body and TAG.sub('', body).strip(), f'SLIDESHOW_BODY: Slide {n} has no spoken body'); bodies.append(body)
    return title, bodies


def metadata(z, n):
    m = json_load(z.read(n)); require(isinstance(m, dict), 'SLIDESHOW_METADATA: must be object'); d = m.get('long')
    require(isinstance(d, dict), 'SLIDESHOW_METADATA: missing long object')
    title, desc = d.get('title'), d.get('description')
    require(isinstance(title, str) and title.strip() and 1 <= len(title) <= 100, 'SLIDESHOW_METADATA: long.title must be 1–100 characters')
    require(isinstance(desc, str) and desc.strip() and 1 <= len(desc) <= 5000, f'SLIDESHOW_METADATA: long.description must be 1–5000 characters (actual {len(desc) if isinstance(desc, str) else "not a string"})')
    require('language' not in m or m['language'] in ('zh', 'en'), 'SLIDESHOW_LANGUAGE: only zh/en')
    return m, {'title_chars': len(title), 'description_chars': len(desc), 'description_utf8_bytes': len(desc.encode('utf-8'))}


def local_target(n):
    return ext(n) in MEDIA_EXT and (MEDIA.fullmatch(PurePosixPath(n).name) or PurePosixPath(n).stem.casefold() in ('thumbnail', 'cover'))


def asset_role(n):
    m = MEDIA.fullmatch(PurePosixPath(n).name)
    return ('slide', int(m.group(1))) if m else ('cover', 0) if local_target(n) else None


def preflight(ep):
    p = Path(ep['source']).resolve(); require(p.is_file(), f'missing source {p}')
    with zipfile.ZipFile(p) as z:
        inv = inventory(z); names = files(inv); hits = [n for n in names if base(n) in NARR]
        require(len(hits) <= 1, 'SLIDESHOW_NARRATION: ambiguous source narration')
        n = hits[0] if hits else ep.get('source_narration')
        require(n in names, 'no original narration; specify exact source_narration')
        title, bodies = narration(z.read(n))
        require(ep['expected_title'] == title, f'main title differs from expected_title: {title!r}')
        require(type(ep['expected_slides']) is int and len(bodies) == ep['expected_slides'], 'Slide count differs from expected_slides')
        changes = ep.get('changes', {}); require(isinstance(changes, dict), 'changes must be an object')
        for old, new in changes.items():
            require(old in names and isinstance(new, str), 'authorized change must refer to an existing file and nonempty destination')
            if base(old) == 'metadata.json': require(new == old, 'metadata may only be edited in place')
            else: require(local_target(old) and local_target(new) and asset_role(old) == asset_role(new) and parent(old) == parent(new), f'not a same-role authorized media change: {old} -> {new}')
        require(len(set(changes.values())) == len(changes), 'duplicate change destinations')
        require(all(new == old or new not in inv for old, new in changes.items()), 'change destination collides with existing member')
        mode = ep.get('mode', 'dynamic')
        require(mode in ('dynamic', 'repair', 'static'), 'unknown mode')
        targets = ep.get('target_durations')
        if mode == 'dynamic' or targets is not None:
            require(isinstance(targets, list) and len(targets) == len(bodies)
                    and all(type(t) in (int, float) and finite_positive(t) and t <= 7200 for t in targets),
                    'provide a positive target duration per Slide')
        exact = ep.get('byte_exact_renames', mode == 'repair'); require(type(exact) is bool, 'byte_exact_renames must be boolean')
        return {'mode': mode, 'target_durations': ep.get('target_durations'), 'source': str(p), 'source_sha256': sha_file(p), 'members': inv, 'narration': n, 'title': title, 'slides': len(bodies), 'changes': changes, 'byte_exact_renames': exact}


def run(cmd, logs):
    cmd = [str(x) for x in cmd]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
        logs.append({'command': cmd, 'exit_code': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr})
        require(p.returncode == 0, f'command failed ({p.returncode}): {cmd[0]}: {p.stderr[-500:]} {p.stdout[-500:]}'); return p.stdout
    except (OSError, subprocess.TimeoutExpired) as e:
        logs.append({'command': cmd, 'exit_code': None, 'error': str(e)}); raise


def check_faststart(path):
    end = path.stat().st_size
    seen = False
    with path.open('rb') as f:
        while f.tell() + 8 <= end:
            pos = f.tell()
            size = int.from_bytes(f.read(4), 'big')
            kind = f.read(4)
            if size == 1:
                size = int.from_bytes(f.read(8), 'big')
            elif size == 0:
                size = end - pos
            require(f.tell() <= pos + size <= end, 'invalid MP4 box')
            if kind == b'mdat':
                require(seen, 'MP4 needs +faststart')
                return
            seen |= kind == b'moov'
            f.seek(pos + size)
    raise ValueError('missing MP4 mdat')


def check_rate(v):
    try:
        rate = Fraction(v.get('avg_frame_rate', '0/1'))
    except (TypeError, ValueError, ZeroDivisionError):
        raise ValueError('invalid avg_frame_rate') from None
    require(abs(rate - 30) <= Fraction(1, 200), 'expected 30fps')
    return float(rate)


def probe(z, n, folder, logs):
    p = folder / ('media' + ext(n))
    with z.open(n) as src, p.open('wb') as dst: shutil.copyfileobj(src, dst)
    try:
        if ext(n) == '.mp4':
            check_faststart(p)
        return json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], logs))
    finally: p.unlink(missing_ok=True)


def finite_positive(v):
    try: return math.isfinite(float(v)) and float(v) > 0
    except (TypeError, ValueError): return False


def mp4(z, n, folder, logs, target=None):
    data = probe(z, n, folder, logs); s = data.get('streams', []); videos = [v for v in s if v.get('codec_type') == 'video']
    require(len(videos) == 1, f'SLIDESHOW_VIDEO: {n}: not one video stream')
    v = videos[0]; durations = [float(t) for t in (v.get('duration'), data.get('format', {}).get('duration')) if finite_positive(t)]
    require(durations and max(durations) <= 7200, f'SLIDESHOW_VIDEO: invalid duration {n}')
    duration = min(durations); require((v.get('width'), v.get('height')) == (1920, 1080), f'{n}: resolution is not 1920x1080')
    require(not any(x.get('codec_type') == 'audio' for x in s), f'{n}: has an audio track')
    require(v.get('codec_name') == 'h264' and v.get('pix_fmt') == 'yuv420p', f'{n}: must be H.264 yuv420p')
    fps = check_rate(v)
    require(v.get('sample_aspect_ratio') == '1:1', f'{n}: expected SAR 1:1')
    if target is not None:
        require(max(durations) <= target + 5, f'{n}: over target by more than 5s')
    if target is not None: require(duration + 0.05 >= target, f'{n}: {duration:.3f}s shorter than planned {target:.3f}s')
    return {'duration': duration, 'width': v['width'], 'height': v['height'], 'fps': fps, 'codec': 'h264', 'audio': False, 'target_duration': target}


def image(z, n):
    from PIL import Image
    raw = z.read(n)
    with Image.open(io.BytesIO(raw)) as im:
        require(im.format == {'.png': 'PNG', '.jpg': 'JPEG', '.jpeg': 'JPEG', '.webp': 'WEBP'}[ext(n)], f'{n}: incorrect actual format')
        require(im.size == (1920, 1080), f'{n}: expected 1920x1080, got {im.size}'); im.verify()
    with Image.open(io.BytesIO(raw)) as im:
        im.load()
        require(im.getexif().get(274, 1) == 1, f'{n}: normalize EXIF orientation')
        require(im.format != 'JPEG' or im.mode == 'RGB', f'{n}: expected RGB JPEG')
    return {'width': 1920, 'height': 1080}


def final_check(ep, old, candidate, logs):
    with zipfile.ZipFile(candidate) as z, tempfile.TemporaryDirectory(prefix='gemini-probe-') as td:
        folder = Path(td); inv = inventory(z); names = files(inv); changes = old['changes']; protected = old['members']
        for n, v in protected.items():
            if n in changes:
                new = changes[n]; require(new in inv, f'authorized output missing: {new}')
                if new != n: require(n not in inv, f'old target alias still present: {n}')
                if new != n and ext(new) == ext(n) and old['byte_exact_renames']: require(inv[new] == v, f'visual rename changed bytes: {n}')
            else: require(inv.get(n) == v, f'PROTECTED_MEMBER_CHANGED_OR_MISSING: {n}')
        n = one(names, NARR, 'SLIDESHOW_NARRATION'); require(inv[n] == protected[old['narration']] and parent(n) == parent(old['narration']), 'frozen narration changed/relocated')
        title, bodies = narration(z.read(n)); require(title == old['title'] and len(bodies) == old['slides'], 'title/Slide mismatch')
        m = one(names, {'metadata.json'}, 'SLIDESHOW_METADATA'); meta, mlen = metadata(z, m)
        if m in protected and m in changes:
            with zipfile.ZipFile(old['source']) as original: orig = json_load(original.read(m))
            require({k: v for k, v in orig.items() if k != 'long'} == {k: v for k, v in meta.items() if k != 'long'}, 'non-publishing metadata fields changed')
            require({k: v for k, v in orig.get('long', {}).items() if k not in ('title', 'description')} == {k: v for k, v in meta['long'].items() if k not in ('title', 'description')}, 'non-target long metadata fields changed')
        pron = [p for p in names if base(p) == 'fish_pronunciation.json']; require(len(pron) <= 1, 'duplicate fish_pronunciation.json')
        if pron:
            require(pron[0] in protected or parent(pron[0]) == parent(n), 'new pronunciation file must accompany narration')
            v = json_load(z.read(pron[0])); require(isinstance(v, dict) and set(v) == {'slides'} and isinstance(v['slides'], dict), 'invalid fish_pronunciation.json')
            for k, items in v['slides'].items():
                require(re.fullmatch(r'[1-9]\d*', k) and int(k) <= len(bodies) and isinstance(items, list), 'invalid pronunciation Slide')
                for x in items: require(isinstance(x, dict) and isinstance(x.get('original'), str) and isinstance(x.get('spoken'), str) and x.get('kind', 'pronunciation') in ('pronunciation', 'spoken_link', 'english_number'), 'invalid pronunciation replacement')
        slides = {}; covers = []
        for f in names:
            if ext(f) not in MEDIA_EXT: continue
            match = MEDIA.fullmatch(PurePosixPath(f).name)
            if match:
                i = int(match.group(1)); require(i not in slides, f'SLIDESHOW_MEDIA_DUPLICATE: Slide {i}'); slides[i] = f
            elif PurePosixPath(f).stem.casefold() == 'thumbnail' and ext(f) in {'.png', '.jpg', '.jpeg'}: covers.append(f)
            else: raise ValueError(f'SLIDESHOW_MEDIA_NAME: {f}')
        require(set(slides) == set(range(1, len(bodies) + 1)), f'SLIDESHOW_MEDIA_COUNT: {sorted(slides)}')
        require(len(covers) == 1, 'SLIDESHOW_THUMBNAIL: require one independent thumbnail')
        cover = covers[0]; require(inv[cover]['size'] <= 50_000_000, 'thumbnail > 50 MB'); image(z, cover)
        require(inv[cover]['sha256'] not in {inv[f]['sha256'] for f in slides.values()}, 'thumbnail duplicates Slide')
        mode = ep.get('mode', 'dynamic'); require(mode in ('dynamic', 'repair', 'static'), 'unknown mode')
        targets = ep.get('target_durations')
        if mode == 'dynamic':
            require(isinstance(targets, list) and len(targets) == len(bodies) and all(finite_positive(x) for x in targets), 'dynamic production requires exact per-Slide duration plan')
        results = []
        for i, f in sorted(slides.items()):
            if mode == 'dynamic': require(base(f) == f'slide{i}.mp4', f'noncanonical dynamic output: {f}')
            target = float(targets[i - 1]) if targets is not None else None
            res = mp4(z, f, folder, logs, target) if ext(f) == '.mp4' else image(z, f)
            results.append({'slide': i, 'file': f, **res})
        allowed = set(slides.values()) | {n, m, cover} | set(pron) | set(changes.values())
        for f in set(inv) - set(protected):
            require(f in allowed or (inv[f]['directory'] and any(x.startswith(f) for x in allowed)), f'unexpected added member: {f}')
        if mode == 'dynamic' and not any(ext(x) in AUDIO for x in files(protected)) and parent(old['narration']) == PurePosixPath('.'):
            require(all(parent(f) == PurePosixPath('.') for f in allowed), 'new ordinary package must use root layout')
        review = ep.get('visual_qa', {})
        require(all(type(i) is int for i in review.get('slides_passed', [])), 'expected numeric slide IDs')
        require(review.get('slides_passed') == list(range(1, len(bodies) + 1)) and review.get('cover_passed') is True and review.get('metadata_passed') is True and review.get('license_passed') is True, 'VISUAL_QA_UNVERIFIED: missing actual visual/metadata/license review')
        return {'title': title, 'slides': len(bodies), 'metadata': mlen, 'media': results, 'protected_members': len(protected) - len(changes), 'preservation': 'PASS', 'zip_crc': 'PASS', 'sha256': sha_file(candidate)}


def estimate(body):
    # Approximate spoken word groups, preserving pauses and digit runs.
    seconds = 0.0
    for token in re.findall(r"[A-Za-z]+(?:[-.][A-Za-z0-9]+)*|\d+(?:[.,]\d+)*|[^\s]", TAG.sub('', body)):
        if token[0].isascii() and token[0].isalpha():
            seconds += max(1, len(token) / 6) / 2.4
        else:
            seconds += (2 if token in '$¥%' else len(token)) / 4.8
    return round(max(5, seconds) + 1.5, 2)


def main():
    if sys.argv[1:2] == ['estimate']:
        parser = argparse.ArgumentParser()
        parser.add_argument('narration', type=Path)
        _, bodies = narration(parser.parse_args(sys.argv[2:]).narration.read_bytes())
        print(json.dumps({'target_durations': [estimate(b) for b in bodies]}))
        return
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('mode', choices=['preflight', 'release']); p.add_argument('--plan', required=True); p.add_argument('--state', required=True); p.add_argument('--report', required=True); p.add_argument('--output'); a = p.parse_args()
    report = {'version': VERSION, 'mode': a.mode, 'ok': False, 'status': 'BLOCKED', 'episodes': []}; out = Path(a.output).resolve() if a.output else None; created = False; reserved = False
    try:
        plan = json_file(a.plan); eps = plan['episodes']; ids = [e['id'] for e in eps]; require(ids and len(ids) == len(set(ids)) and ids == plan['expected_ids'], 'requested episode set mismatch'); report['expected'] = len(ids)
        paths = [Path(a.plan).resolve(), Path(a.state).resolve(), Path(a.report).resolve()] + ([out] if out else [])
        inputs = {Path(e[k]).resolve() for e in eps for k in ('source', 'candidate') if e.get(k)}
        require(len(paths) == len(set(paths)) and not set(paths) & inputs, 'plan/state/report/output overlaps another path or input')
        require(not Path(a.report).exists(), 'report must be new'); require(a.mode == 'preflight' or out is not None, 'release requires output path'); require(a.mode != 'preflight' or out is None, 'preflight must not output ZIP'); require(not out or (out.suffix.lower() == '.zip' and not out.exists()), 'output must be new ZIP')
        write_new(a.report, {'ok': False, 'status': 'IN_PROGRESS_OR_INTERRUPTED'}); reserved = True
        state = {'version': VERSION, 'ids': ids, 'episodes': {}} if a.mode == 'preflight' else json_file(a.state)
        require(state['version'] == VERSION and state['ids'] == ids, 'preflight scope/version mismatch')
        if a.mode == 'preflight': require(not Path(a.state).exists(), 'state already exists')
        else: require(set(state['episodes']) == set(ids), 'not all episodes passed preflight')
        with tempfile.TemporaryDirectory(prefix='gemini-release-') as tmp:
            staged = []
            for i, ep in enumerate(eps):
                row = {'id': ep['id'], 'ok': False, 'commands': []}; report['episodes'].append(row)
                try:
                    old = preflight(ep)
                    if a.mode == 'preflight':
                        review = ep.get('visual_qa', {})
                        require(isinstance(review, dict) and not any(review.values()), 'visual_qa must be empty before production')
                        state['episodes'][ep['id']] = old; row.update(title=old['title'], slides=old['slides'])
                    else:
                        require(old == state['episodes'][ep['id']], 'immutable source or authorization changed since preflight')
                        cand = Path(ep['candidate']).resolve(); require(cand.suffix.lower() == '.zip', 'candidate is not ZIP'); require(cand.name.casefold() not in [x.name.casefold() for x in staged], 'duplicate candidate filenames')
                        stage = Path(tmp) / str(i) / cand.name; stage.parent.mkdir(); shutil.copyfile(cand, stage)
                        row.update(final_check(ep, old, stage, row['commands'])); staged.append(stage)
                    row['ok'] = True
                except Exception as e: row['error'] = f'{type(e).__name__}: {e}'
            report['passed'] = sum(r['ok'] for r in report['episodes']); require(report['passed'] == len(ids), f'batch blocked: {report["passed"]}/{len(ids)}')
            if a.mode == 'preflight': write_new(a.state, state); report['status'] = 'PREFLIGHT_PASS'
            else:
                report['status'] = 'PASS'
                out.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=out.parent, suffix='.zip', delete=False) as f: temp = Path(f.name)
                try:
                    if len(staged) == 1:
                        shutil.copyfile(staged[0], temp); require(sha_file(temp) == report['episodes'][0]['sha256'], 'final ZIP hash mismatch')
                    else:
                        with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_STORED) as z:
                            for x in staged: z.write(x, x.name)
                        with zipfile.ZipFile(temp) as z:
                            require(z.namelist() == [x.name for x in staged], 'outer ZIP inventory mismatch')
                            for x, row in zip(staged, report['episodes']):
                                with z.open(x.name) as f: require(sha_stream(f) == row['sha256'], 'outer ZIP inner hash mismatch')
                    report['output_sha256'] = sha_file(temp); require(not out.exists(), 'output appeared during processing'); os.replace(temp, out); created = True; report['output'] = str(out)
                finally: temp.unlink(missing_ok=True)
        report['ok'] = True
    except Exception as e: report['error'] = f'{type(e).__name__}: {e}'; report['status'] = 'BLOCKED'
    try:
        if reserved and Path(a.report).is_file() and json_file(a.report) == {'ok': False, 'status': 'IN_PROGRESS_OR_INTERRUPTED'}:
            Path(a.report).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        elif not Path(a.report).exists(): write_new(a.report, report)
        else: raise ValueError('report path already occupied')
    except Exception:
        if created: out.unlink(missing_ok=True)
        raise
    print(json.dumps({k: report.get(k) for k in ('ok', 'status', 'passed', 'expected', 'error')}, ensure_ascii=False)); return 0 if report['ok'] else 2


if __name__ == '__main__': sys.exit(main())
