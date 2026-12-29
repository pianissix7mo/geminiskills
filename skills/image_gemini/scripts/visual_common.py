"""Local font discovery and batch CLI for Image Gemini."""
from functools import lru_cache
import argparse
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageFont


@lru_cache(maxsize=8)
def cjk(bold=True, serif=False, display=False):
    weight = 'Bold' if bold else 'Regular'
    family = 'Serif' if serif else 'Sans'
    roots = ['/usr/share/fonts/opentype/noto', '/usr/share/fonts/truetype/noto',
             '/usr/share/fonts/noto-cjk', '/usr/share/fonts/opentype/noto-cjk',
             '/usr/local/share/fonts']
    paths = []
    if display:
        paths.extend(['/usr/share/fonts/truetype/smiley-sans/SmileySans-Oblique.ttf',
                      '/usr/share/fonts/opentype/smiley-sans/SmileySans-Oblique.otf',
                      '/usr/local/share/fonts/SmileySans-Oblique.ttf'])
    for style in dict.fromkeys([family, 'Sans']):
        for wt in dict.fromkeys([weight, 'Regular']):
            for root in roots:
                paths.extend([f'{root}/Noto{style}CJK-{wt}.ttc', f'{root}/Noto{style}CJKsc-{wt}.otf'])
    if serif:
        paths.extend(['C:/Windows/Fonts/simsun.ttc', '/System/Library/Fonts/Supplemental/Songti.ttc'])
    paths.extend(['C:/Windows/Fonts/msyhbd.ttc' if bold else 'C:/Windows/Fonts/msyh.ttc',
                  '/System/Library/Fonts/PingFang.ttc', '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'])
    if shutil.which('fc-match'):
        match = subprocess.run(['fc-match', '-f', '%{file}', f'{family}:lang=zh-cn:weight={weight}'],
                               capture_output=True, text=True)
        paths.append(match.stdout)
    for path in paths:
        if not Path(path).is_file():
            continue
        faces = []
        for idx in range(128):
            try:
                face = ImageFont.truetype(path, 32, index=idx)
            except OSError:
                break
            name = ' '.join(face.getname()).lower()
            if bytes(face.getmask('中')) == bytes(face.getmask('国')):
                continue
            score = 4 * ('sc' in name) + 2 * (weight.lower() in name) - ('mono' in name)
            faces.append((score, -idx))
        if faces:
            return path, -max(faces)[1]
    raise FileNotFoundError('Install a local Chinese font such as Noto Sans CJK SC')


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def cli(kind, render):
    key = 'plan' if kind == 'slide' else 'spec'
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--' + key)
    group.add_argument('--batch')
    parser.add_argument('--output')
    parser.add_argument('--qa-dir', type=Path)
    if kind == 'slide':
        quality = parser.add_mutually_exclusive_group()
        quality.add_argument('--compact', action='store_true')
        quality.add_argument('--high-bitrate', action='store_true')
    args = parser.parse_args()
    if args.batch:
        jobs = read_json(args.batch)
        if args.output or not isinstance(jobs, list) or not jobs:
            parser.error('--batch requires a nonempty job array with per-job outputs')
    else:
        if not args.output:
            parser.error('missing --output')
        jobs = [{key: getattr(args, key), 'output': args.output}]
    outputs = [Path(j['output']).resolve() for j in jobs]
    if len(set(outputs)) != len(outputs):
        parser.error('duplicate output paths')
    qa = args.qa_dir
    if args.batch and kind == 'thumbnail' and not qa:
        qa = outputs[0].parent / 'qa'
    if qa and len({p.stem for p in outputs}) != len(outputs):
        parser.error('use unique output stems for shared QA')
    results = []
    for job, out in zip(jobs, outputs):
        spec = job[key]
        if isinstance(spec, str):
            spec = read_json(spec)
        if kind == 'slide':
            result = render(spec, out, qa, args.compact, args.high_bitrate)
        elif kind == 'thumbnail':
            result = render(spec, out, qa)
        else:
            render(spec, out)
            result = dict(ok=True, output=str(out), **{k:spec[k] for k in ('chart_type','title','source','as_of_date')})
        results.append(result)
    report = dict(ok=True, results=results) if args.batch else results[0]
    if kind == 'thumbnail' and args.batch:
        sheet = Image.new('RGB', (500, 240 * len(results)))
        for i, result in enumerate(results):
            with Image.open(result['qa_previews']['sheet']) as im:
                sheet.paste(im, (0, i * 240))
        dst = qa / 'comparison.jpg'
        sheet.save(dst, quality=95)
        report['comparison'] = str(dst)
    print(json.dumps(report, ensure_ascii=False))
