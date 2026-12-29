"""Generate the existing Gemini Raw entry point from the local guide and scripts."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ['qa_gate', 'assemble_slide', 'render_finance_chart', 'render_thumbnail', 'visual_common']


def build():
    text = (ROOT/'GUIDE.md').read_text(encoding='utf8').rstrip()+'\n'
    for letter,name in zip('ABCDE',SCRIPTS):
        path = ROOT/'scripts'/f'{name}.py'
        code = path.read_text(encoding='utf8').rstrip()+'\n'
        compile(code,str(path),'exec')
        digest = hashlib.sha256(code.encode()).hexdigest()
        text += f'\n## 附录 {letter} · `scripts/{name}.py`\n\nSHA-256 `{digest}`\n\n```python\n{code}```\n'
    return text.encode()


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    dest = ROOT/'SKILL.md'
    if parser.parse_args().check:
        if dest.read_text(encoding='utf8').encode()!=build():
            raise SystemExit('SKILL.md stale. Run python build_skill.py')
    else:
        dest.write_bytes(build())
