#!/usr/bin/env python3
"""Render 1920x1080 broadcast-grade Finance & Tech/AI charts and VS comparison cards (pure Pillow).

Zero matplotlib/numpy dependencies. Enforces verifiable source & as_of_date metadata, dark editorial
aesthetic, verified SC CJK font loading, and a strictly clean bottom 15% safe zone for EXE subtitles.

Supported chart_type values:
- "timeline" | "kpi_grid": 3-5 milestones or 3-4 metrics
- "line" | "bar" | "grouped_bar" | "dual_line" : classic financial/trend data charts
- "hbar"    : horizontal tech/AI benchmark, speed, or pricing comparison bars
- "vs_card" : two-column tech/product/architecture VS comparison card

VS card spec example:
{
  "chart_type": "vs_card",
  "title": "AI 接管电脑正面交锋：成本与能力对比",
  "subtitle": "同一天发布的两条产品路线",
  "source": "OpenAI / Google 官方发布说明",
  "as_of_date": "2026-12-15",
  "left":  {"name": "OpenAI 语音接管", "highlight": "$42 / 小时", "color": "#38BDF8", "points": ["按小时计费面向重度专业场景", "主打端到端语音控制桌面", "API 与算力门槛较高"]},
  "right": {"name": "Google 免费方案", "highlight": "$0 免费开放", "color": "#F59E0B", "points": ["零付费门槛直接拉新", "深度集成浏览器与生态", "主打高频轻任务普及"]}
}
"""
import math
import re
from decimal import Decimal
from functools import lru_cache
from visual_common import cjk, cli
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
SAFE_BOT_Y = int(H * 0.84)  # Strictly above bottom 15% EXE subtitle zone

PALETTE = ["#38BDF8", "#F59E0B", "#34D399", "#F87171", "#A78BFA"]
BG = (10, 15, 28)
PANEL = (17, 25, 44)
CARD = (20, 30, 52)
GRID = (36, 50, 78)
TXT = (248, 250, 252)
MUTED = (148, 163, 184)


def hex_rgb(c: str) -> tuple[int, int, int]:
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def fmt_num(value):
    text = format(Decimal(str(value)), ',f')
    return text.rstrip('0').rstrip('.') if '.' in text else text


@lru_cache(maxsize=64)
def font(face, size):
    return ImageFont.truetype(face[0], round(2*size), index=face[1])


def width(text, f):
    box = f.getbbox(str(text))
    return max(box[2]-box[0],f.getlength(str(text)))/2


def wrap_text(text, f, limit):
    lines, line = [], ''
    for part in re.findall(r'[!-~]+|.', str(text)):
        if width(part,f) > limit:
            return []
        if width(line+part,f) > limit:
            lines.append(line.rstrip())
            line = ''
        line += part if line else part.lstrip()
    return lines+[line] if line else lines


class Canvas:
    """Lay out in output pixels and rasterize at twice the resolution."""
    def __init__(self):
        self.img = Image.new('RGB',(W*2,H*2),BG)
        self.draw = ImageDraw.Draw(self.img)
        self.bold, self.reg = cjk(), cjk(False)

    def box(self,x,y,r,b,color,radius=12):
        self.draw.rounded_rectangle((2*x,2*y,2*r,2*b),radius*2,fill=color)

    def line(self,points,color,weight=1):
        self.draw.line([(2*x,2*y) for x,y in points],fill=color,width=2*weight,joint='curve')

    def dot(self,x,y,r,color):
        self.draw.ellipse(((x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2),fill=color)

    def label(self,x,y,text,size,limit,color=TXT,align='l',bold=False,rows=1):
        text = ' '.join(str(text).split())
        if not text:
            raise ValueError('empty chart label')
        for pt in range(size,15,-1):
            f = font(self.bold if bold else self.reg,pt)
            lines = [text] if width(text,f)<=limit else wrap_text(text,f,limit) if rows>1 else []
            if lines and len(lines)<=rows:
                break
        else:
            raise ValueError(f'shorten label: {text[:40]}')
        for i,line in enumerate(lines):
            cy = y+(i-(len(lines)-1)/2)*pt*1.32
            pos = (2*x,2*cy)
            bounds = self.draw.textbbox(pos,line,font=f,anchor=align+'m')
            if bounds[0]<0 or bounds[2]>2*W or bounds[1]<0 or bounds[3]>2*SAFE_BOT_Y:
                raise ValueError('label outside safe area')
            self.draw.text(pos,line,font=f,anchor=align+'m',fill=color)


def nice_bounds(values,zero):
    lo,hi = min(values),max(values)
    if zero:
        lo,hi = min(lo,0),max(hi,0)
    if hi==lo:
        hi += abs(lo)*.2 or 1
    span = hi-lo
    if not math.isfinite(span) or span/5==0:
        raise ValueError('rescale data')
    mag = 10.0**math.floor(math.log10(span/5))
    step = next(m*mag for m in (1,2,2.5,5,10) if m*mag >= span/5)
    a,b = math.floor(lo/step),math.ceil(hi/step)
    ticks = [Decimal(str(step))*i for i in range(a,b+1)]
    return float(ticks[0]),float(ticks[-1]),ticks


def cards(c,spec):
    if spec['chart_type'].lower()=='vs_card':
        for i,key in enumerate(('left','right')):
            side = spec[key]
            x = 120+i*884
            color = hex_rgb(side.get('color') or PALETTE[i])
            c.box(x,180,x+796,836,CARD,22)
            c.box(x,180,x+796,192,color,6)
            c.label(x+42,245,side['name'],38,700,bold=True)
            top = 299
            if side.get('highlight') is not None:
                c.label(x+42,325,side['highlight'],54,700,color,bold=True)
                top = 384
            c.line([(x+40,top),(x+754,top)],GRID,2)
            points = side['points']
            if not isinstance(points,list) or not 1<=len(points)<=5:
                raise ValueError('expected 1-5 points')
            row = (812-top)/len(points)
            for j,point in enumerate(points):
                y = top+row*(j+.5)
                c.dot(x+46,y,7,color)
                c.label(x+72,y,point,28,660,rows=2)
        c.dot(960,508,52,PALETTE[0])
        c.dot(960,508,49,BG)
        c.label(960,508,'VS',36,90,align='m',bold=True)
        return
    timeline = spec['chart_type'].lower()=='timeline'
    items = spec['items']
    if not 3<=len(items)<=(5 if timeline else 4):
        raise ValueError('expected 3-5 steps or 3-4 metrics')
    step = 1680/len(items)
    if timeline:
        c.line([(120+step/2,463),(1800-step/2,463)],GRID,6)
    for i,item in enumerate(items):
        x = 120+(i+.5)*step
        color = PALETTE[i]
        if timeline:
            c.dot(x,463,18,color)
            c.label(x,360,item['date'],36,step-32,color,'m',True)
            c.label(x,570,item['label'],30,step-36,TXT,'m',rows=3)
        else:
            c.box(x-step/2+10,232,x+step/2-10,766,CARD,24)
            c.label(x,407,item['value'],72,step-60,color,'m',True)
            c.label(x,556,item['label'],32,step-60,TXT,'m',rows=2)


def hbar(c,spec):
    s = spec['series'][0]
    values = s['values']
    lo,hi,ticks = nice_bounds(values,True)
    row = 546/len(values)
    if row < 52:
        raise ValueError('split horizontal chart into fewer rows')
    c.box(120,180,1800,840,PANEL)
    def pos(v):
        return 618+808*(float(v)-lo)/(hi-lo)
    for t in ticks:
        x = pos(t)
        c.line([(x,204),(x,766)],MUTED if not t else GRID,2 if not t else 1)
        c.label(x,799,fmt_num(t),20,800/(len(ticks)-1)-8,MUTED,'m')
    for i,(label,v) in enumerate(zip(spec['labels'],values)):
        y = 210+row*(i+.5)
        colors = s.get('colors') or []
        color = colors[i] if i<len(colors) else PALETTE[i%5] if spec.get('color_by_row',True) else s.get('color') or PALETTE[0]
        c.label(586,y,label,min(28,int(row/2.7)),430,TXT,'r',True,2)
        a,b = sorted((pos(0),pos(v)))
        h = min(32,row*.23)
        if v:
            c.box(a,y-h,b,y+h,color,min(9,(b-a)/2))
        c.label(1766,y,fmt_num(v)+' '+spec.get('value_suffix',''),30,306,color,'r',True)


def cartesian(c,spec):
    kind = spec['chart_type'].lower()
    dual = kind=='dual_line'
    bars = kind in ('bar','grouped_bar')
    labels,series = spec['labels'],spec['series']
    n,k = len(labels),len(series)
    colors = [s.get('color') or PALETTE[i%5] for i,s in enumerate(series)]
    left,right = 202,1718 if dual else 1800
    c.box(left,182,right,793,PANEL)
    for i,s in enumerate(series):
        slot = (right-left-30)/k
        x = left+25+slot*i
        name = s.get('name','')
        if dual:
            name = ('左轴 ' if not i else '右轴 ')+name+' / '+s.get('unit',spec.get('unit',''))
        if name:
            c.dot(x+7,217,7,colors[i])
            c.label(x+26,217,name,22,slot-36,bold=True)
    axes = [nice_bounds(s['values'],False) for s in series] if dual else [
        nice_bounds([v for s in series for v in s['values']],bars)]
    def y(v,axis):
        lo,hi,_ = axes[axis]
        return 740-450*(float(v)-lo)/(hi-lo)
    for axis,(_,_,ticks) in enumerate(axes):
        for t in ticks:
            cy = y(t,axis)
            if axis==0:
                c.line([(left+8,cy),(right-8,cy)],GRID)
            c.label(right+15 if axis else left-15,cy,fmt_num(t),20,175,
                    colors[axis] if dual else MUTED,'l' if axis else 'r')
    highlight = not bars and spec.get('highlight_last',True)
    a,b = left+34,right-(226 if highlight else 34)
    slot = (b-a)/n
    xs = [a+slot*(i+.5) if bars or n==1 else a+(b-a)*i/(n-1) for i in range(n)]
    ends = []
    for j,s in enumerate(series):
        color = colors[j]
        pts = [(x,y(v,j if dual else 0)) for x,v in zip(xs,s['values'])]
        if bars:
            pitch = slot*.86/k
            if pitch<3:
                raise ValueError('too many bars')
            half = min(44,pitch*.42)
            for (x,cy),v in zip(pts,s['values']):
                cx = x+(j-(k-1)/2)*pitch
                top,bot = sorted((cy,y(0,0)))
                if v:
                    c.box(cx-half,top,cx+half,bot,color,min(6,half,(bot-top)/2))
                if n*k<=24 and width(fmt_num(v),font(c.bold,16))<=pitch-4:
                    c.label(cx,cy+21 if v<0 else cy-21,fmt_num(v),22,pitch-4,TXT,'m',True)
        else:
            if n>1:
                c.line(pts,color,5)
            for x,cy in pts:
                c.dot(x,cy,6,color)
            if highlight:
                ends.append((pts[-1][1],j))
    last = 225
    for i,(cy,j) in enumerate(sorted(ends)):
        yy = min(max(last+40,cy),750-40*(k-i-1))
        last = yy
        c.line([(xs[-1]+8,cy),(b+29,yy)],colors[j],2)
        c.label(b+38,yy,fmt_num(series[j]['values'][-1]),26,178,colors[j],bold=True)
    # Reserve the final tick before choosing earlier labels.
    prev = -1
    for i,x in enumerate(xs):
        if i<n-1 and (x-prev<175 or xs[-1]-x<175):
            continue
        c.label(x,824,labels[i],22,162,align='m')
        prev = x


def validate_spec(spec):
    kind = spec['chart_type'].lower()
    for key in ('title','source','as_of_date'):
        if not str(spec.get(key) or '').strip():
            raise ValueError('missing '+key)
    if kind in ('vs_card','timeline','kpi_grid'):
        return
    if kind not in ('bar','line','grouped_bar','dual_line','hbar'):
        raise ValueError('unknown chart type')
    series = spec['series']
    if not spec['labels'] or not series or len(series)>10:
        raise ValueError('expected labels and 1-10 series')
    if kind=='dual_line' and len(series)!=2 or kind=='hbar' and len(series)!=1:
        raise ValueError('incorrect series count')
    if not (spec.get('unit') or kind=='hbar' and spec.get('value_suffix') or
            kind=='dual_line' and all(s.get('unit') for s in series)):
        raise ValueError('missing unit')
    for s in series:
        vals = s['values']
        if len(vals)!=len(spec['labels']) or not all(type(v) in (int,float) and math.isfinite(v) for v in vals):
            raise ValueError('expected one finite numeric value per label')


def render_chart(spec,out_path):
    validate_spec(spec)
    c = Canvas()
    c.box(0,0,W,6,PALETTE[0],0)
    c.label(120,76,spec['title'],46,1680,bold=True)
    kind = spec['chart_type'].lower()
    sub = [spec.get('subtitle')]
    if spec.get('unit') and kind!='dual_line':
        sub.append('单位：'+spec['unit'])
    if any(sub):
        c.label(120,134,'   |   '.join(filter(None,sub)),24,1680,MUTED)
    c.label(120,882,f"数据来源：{spec['source']}    |    截至日期：{spec['as_of_date']}",20,1680,MUTED)
    if kind in ('vs_card','timeline','kpi_grid'):
        cards(c,spec)
    elif kind=='hbar':
        hbar(c,spec)
    else:
        cartesian(c,spec)
    out_path.parent.mkdir(parents=True,exist_ok=True)
    c.img.resize((W,H),Image.Resampling.LANCZOS).save(out_path,format='PNG')


if __name__=='__main__':
    cli('chart',render_chart)
