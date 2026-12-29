#!/usr/bin/env python3
"""Build a silent CFR slide from planned shots. Requires FFmpeg and Pillow."""
import json
import math
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps
from visual_common import cjk, cli

FF = ['ffmpeg', '-nostdin', '-y', '-v', 'error', '-filter_threads', '2', '-filter_complex_threads', '2']


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stderr[-3000:])
    return result.stdout


def probe(path):
    data = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path]))
    videos = [s for s in data['streams'] if s['codec_type'] == 'video']
    if len(videos) != 1:
        raise ValueError('expected one video stream')
    v = videos[0]
    v['duration'] = float(v.get('duration', data['format'].get('duration', 0)))
    v['has_audio'] = any(s['codec_type'] == 'audio' for s in data['streams'])
    return v


def shot_input(shot, frames, root):
    src = Path(shot['path']).resolve()
    if not src.is_file():
        raise FileNotFoundError(src)
    color = ':flags=lanczos:out_color_matrix=bt709:out_range=tv'
    if shot['type'] == 'image':
        with Image.open(src) as original:
            im = ImageOps.exif_transpose(original).convert('RGB')
            w, h = im.size
            im.save(root / 'still.png')
        inputs = ['-i', root / 'still.png']
        motion = shot.get('motion', 'zoom_in')
        t = f'on/{frames-1}'
        zoom = {'zoom_in':f'1+0.08*{t}', 'zoom_out':f'1.08-0.08*{t}',
                'gentle_zoom':f'1+0.03*{t}', 'pan_left':'1.08', 'pan_right':'1.08'}
        if motion not in zoom:
            raise ValueError('unknown motion')
        x = {'pan_left':f'(iw-iw/zoom)*(1-{t})', 'pan_right':f'(iw-iw/zoom)*{t}'}.get(motion, '(iw-iw/zoom)/2')
        vf = (f"scale=3840:2160:force_original_aspect_ratio=increase{color},format=yuv444p,crop=3840:2160,"
              f"zoompan=z='{zoom[motion]}':x='{x}':y='(ih-ih/zoom)/2':d={frames}:s=1920x1080:fps=30")
    elif shot['type'] == 'video':
        v = probe(src)
        w, h = v['width'], v['height']
        if any(abs(d.get('rotation', 0)) % 180 == 90 for d in v.get('side_data_list', [])):
            w, h = h, w
        start = float(shot.get('start', 0))
        if not 0 <= start < v['duration'] or v['duration'] - start + .05 < frames / 30:
            raise ValueError('insufficient clip length')
        crop = float(shot.get('crop_bottom_pct', 0))
        if not 0 <= crop <= .10:
            raise ValueError('crop_bottom_pct outside 0..0.10')
        inputs = ['-ss', str(start), '-i', src]
        cut = f'crop=iw:trunc(ih*{1-crop}/2)*2:0:0,' if crop else ''
        vf = cut + f'scale=1920:1080:force_original_aspect_ratio=increase{color},crop=1920:1080,fps=30'
    else:
        raise ValueError('unknown shot type')
    if w < h and shot.get('allow_portrait_crop') is not True:
        raise ValueError('portrait source needs approved crop')
    vf += ',setsar=1,format=yuv420p'
    badge = shot.get('badge')
    if not badge:
        return inputs + ['-vf', vf]
    if badge not in ('场景重建', 'Reconstruction'):
        raise ValueError('invalid badge')
    path, index = cjk()
    font = ImageFont.truetype(path, 30, index=index)
    label = Image.new('RGBA', (round(font.getlength(badge))+36, 60), (0,0,0,150))
    ImageDraw.Draw(label).text((18,30), badge, font=font, anchor='lm', fill='white')
    label.save(root / 'badge.png')
    return inputs + ['-i', root / 'badge.png', '-filter_complex', f'[0:v]{vf}[base];[base][1:v]overlay=W-w-56:48']


def review(video, dest, stem, ends):
    dest.mkdir(parents=True, exist_ok=True)
    times = [('first', 0), ('mid', ends[-1]//2), ('last', ends[-1]-1)]
    times.extend((f'shot{i:02}', (a+b)//2) for i,(a,b) in enumerate(zip([0]+ends,ends),1))
    sheet = Image.new('RGB', (1200, 250*math.ceil(len(times)/3)), '#111722')
    paths = []
    for i,(name,frame) in enumerate(times):
        dst = dest / f'{stem}_{name}.jpg'
        dst.unlink(missing_ok=True)
        run(FF + ['-ss', str(frame/30), '-i', video, '-frames:v','1','-q:v','3',dst])
        x,y = i%3*400,i//3*250
        with Image.open(dst) as im:
            sheet.paste(im.resize((400,225),Image.Resampling.LANCZOS),(x,y))
        ImageDraw.Draw(sheet).text((x+8,y+230),f'{name}  {frame/30:.2f}s',fill='white')
        paths.append(str(dst))
    dst = dest / f'{stem}_qa_sheet.jpg'
    sheet.save(dst,quality=95)
    return paths,str(dst)


def assemble(plan,out,qa,compact,high):
    if out.exists():
        raise FileExistsError(out)
    target = float(plan['target_duration'])
    shots = plan['shots']
    ends, elapsed = [], 0
    for shot in shots:
        d = float(shot['duration'])
        if not math.isfinite(d) or d < 1:
            raise ValueError('invalid duration')
        elapsed += d
        ends.append(round(elapsed*30))
    if not shots or not 0 < target <= 7200 or not target-.05 <= ends[-1]/30 <= min(7200,target+5):
        raise ValueError('shot total outside target tolerance')
    out.parent.mkdir(parents=True,exist_ok=True)
    flags = ['-c:v','libx264','-preset','veryfast' if compact else 'fast',
             '-crf','24' if compact else '20' if high else '21','-profile:v','high','-level:v','4.1',
             '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
             '-r','30','-video_track_timescale','30000','-pix_fmt','yuv420p','-an','-threads','2']
    if compact:
        flags += ['-maxrate','1350k','-bufsize','2700k']
    with tempfile.TemporaryDirectory(dir=out.parent) as td:
        root = Path(td)
        listing = root / 'concat.txt'
        with listing.open('w',encoding='ascii') as stream:
            for i,shot in enumerate(shots):
                frames = ends[i] - (ends[i-1] if i else 0)
                seg = root / f'{i}.mp4'
                run(FF + shot_input(shot,frames,root) + ['-frames:v',str(frames)] + flags + [seg])
                if int(probe(seg)['nb_frames']) != frames:
                    raise ValueError(f'short shot {i+1}')
                stream.write(f"file '{seg.name}'\nduration {frames/30:.9f}\n")
        temp = root / 'final.mp4'
        run(FF + ['-f','concat','-i',listing,'-c','copy','-an','-movflags','+faststart',temp])
        q = probe(temp)
        expected = dict(width=1920,height=1080,codec_name='h264',pix_fmt='yuv420p',
                        sample_aspect_ratio='1:1',avg_frame_rate='30/1',has_audio=False,nb_frames=str(ends[-1]))
        if any(q.get(k)!=v for k,v in expected.items()) or abs(q['duration']-ends[-1]/30)>.001:
            raise ValueError('final media QA failed')
        paths,sheet = review(temp,qa,out.stem,ends) if qa else ([],None)
        if out.exists():
            raise FileExistsError(out)
        os.replace(temp,out)
    return dict(ok=True,output=str(out),slide_id=plan.get('slide_id',out.stem),target_duration=target,
                actual_duration=q['duration'],width=1920,height=1080,has_audio=False,shot_count=len(shots),
                size_bytes=out.stat().st_size,qa_frames=paths,qa_sheet=sheet)


if __name__ == '__main__':
    cli('slide',assemble)
