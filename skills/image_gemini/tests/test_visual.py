"""Synthetic regression tests. Run with python -m unittest discover -s tests."""
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import qa_gate as gate
import render_finance_chart as chart
import render_thumbnail as covers
from assemble_slide import assemble


class VisualTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.bg = self.root/'bg.jpg'
        Image.new('RGB',(1920,1080),'#246899').save(self.bg)
        self.source = self.root/'source.zip'
        self.candidate = self.root/'candidate.zip'
        self.ep = dict(id='001',source=str(self.source),expected_title='真实标题',
                       expected_slides=1,candidate=str(self.candidate),mode='static',
                       changes={'cover.jpg':'thumbnail.jpg'})
        self.core = {'narration.txt':'真实标题\nSlide 1\n正文内容',
                     'metadata.json':json.dumps(dict(long=dict(title='Test',description='Desc')))}
        with zipfile.ZipFile(self.source,'w') as z:
            for key,value in self.core.items():
                z.writestr(key,value)
            z.write(self.bg,'cover.jpg')
        self.review = dict(slides_passed=[1],cover_passed=True,metadata_passed=True,license_passed=True)

    def candidate_zip(self,video=None,extra=None):
        other = self.root/'cover.jpg'
        Image.new('RGB',(1920,1080),'orange').save(other)
        with zipfile.ZipFile(self.candidate,'w') as z:
            for key,value in {**self.core,**(extra or {})}.items():
                z.writestr(key,value)
            z.write(other,'thumbnail.jpg')
            z.write(video or self.bg,'slide1.mp4' if video else 'slide1.jpg')
            z.writestr('fish_pronunciation.json','{"slides":{"1":[{"original":"A","spoken":"a"}]}}')

    def invoke(self,mode,ok):
        plan = self.root/'plan.json'
        plan.write_text(json.dumps(dict(expected_ids=['001'],episodes=[self.ep])),encoding='utf8')
        cmd = [sys.executable,gate.__file__,mode,'--plan',plan,'--report',self.root/'qa'/mode,
               '--state',self.root/'state'/'snapshot.json']
        if mode=='release':
            cmd += ['--output',self.root/'out.zip']
        result = subprocess.run(cmd,capture_output=True)
        report = json.loads((self.root/'qa'/mode).read_bytes())
        self.assertEqual(result.returncode,0 if ok else 2,report)
        self.assertEqual(report['ok'],ok)
        self.assertEqual((self.root/'out.zip').exists(),mode=='release' and ok)
        return report['episodes'][0].get('error','')

    def test_dynamic(self):
        dst = self.root/'single.mp4'
        plan = dict(target_duration=1.55,shots=[dict(type='image',path=str(self.bg),duration=1.55)])
        result = assemble(plan,dst,self.root/'qa',True,False)
        self.assertEqual(len(result['qa_frames']),4)
        self.ep.update(mode='dynamic',target_durations=[1.55])
        self.invoke('preflight',True)
        self.ep['visual_qa'] = self.review
        self.candidate_zip(dst)
        self.invoke('release',True)
        self.assertEqual((self.root/'out.zip').read_bytes(),self.candidate.read_bytes())

    def test_static(self):
        self.invoke('preflight',True)
        self.ep['visual_qa'] = self.review
        self.candidate_zip()
        self.invoke('release',True)

    def test_repair(self):
        self.ep['mode']='repair'
        self.invoke('preflight',True)
        self.ep['visual_qa']=self.review
        self.candidate_zip()
        self.assertIn('changed bytes',self.invoke('release',False))

    def test_protected(self):
        self.ep['visual_qa']=self.review
        baseline = gate.preflight(self.ep)
        for extra,err in [({'narration.txt':'tampered'},'PROTECTED'),({'other.txt':'extra'},'unexpected')]:
            self.candidate_zip(extra=extra)
            with self.assertRaisesRegex(ValueError,err):
                gate.final_check(self.ep,baseline,self.candidate,[])

    def test_early_review(self):
        self.ep['visual_qa']=self.review
        self.assertIn('visual_qa',self.invoke('preflight',False))

    def test_heading(self):
        with self.assertRaises(ValueError):
            gate.narration('标题示例\nSlide 1\n正文\n【Slide 2】开场\n正文'.encode())

    def test_faststart(self):
        path = self.root/'bad.mp4'
        path.write_bytes(bytes([0,0,0,8])+b'mdat'+bytes([0,0,0,8])+b'moov')
        with self.assertRaisesRegex(ValueError,'faststart'):
            gate.check_faststart(path)

    def test_timing(self):
        for d in [1,10]:
            with self.assertRaisesRegex(ValueError,'target tolerance'):
                assemble(dict(target_duration=3,shots=[dict(duration=d)]),self.root/'test.mp4',None,False,False)

    def test_rate(self):
        gate.check_rate(dict(avg_frame_rate='900000/30001'))
        for rate in ('0/0','30000/1001','N/A',None):
            with self.assertRaises(ValueError):
                gate.check_rate(dict(avg_frame_rate=rate))

    def test_chart(self):
        self.assertEqual(chart.fmt_num(.00005),'0.00005')
        self.assertEqual(chart.fmt_num(1234567.5),'1,234,567.5')
        spec = dict(chart_type='hbar',title='T',source='S',as_of_date='D',value_suffix='tokens/s',
                    labels=['a','b'],series=[dict(values=[-1,2])])
        chart.render_chart(spec,self.root/'chart.png')
        spec['series'][0]['values'][0]=True
        with self.assertRaises(ValueError):
            chart.validate_spec(spec)

    def test_covers(self):
        for layout in ['left','right','vs','bottom','magazine']:
            spec = dict(bg_image=str(self.bg),layout=layout,headline='*芯片*对决',headline_line2='性能测试')
            result = covers.render_thumbnail(spec,self.root/(layout+'.jpg'))
            x,y,r,b = result['bounds']
            self.assertTrue(r+34<=1306 or b+34<=810)
            if layout=='right':
                self.assertGreater(x,900)
        with self.assertRaises(ValueError):
            covers.render_thumbnail(dict(spec,tag='标签'*30),self.root/'bad.jpg')


if __name__=='__main__':
    unittest.main()
