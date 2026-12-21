"""Check the current outline and its diagram/data contracts without running AI models."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from xml.etree import ElementTree as ET

from docx import Document
from PIL import Image
import yaml

from meeting_asr.api import create_app

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
STEM = 'DE_CUONG_PHAN_TICH_THIET_KE'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


checks = []


def check(name, condition):
    checks.append({'name': name, 'passed': bool(condition)})


doc = Document(ROOT / f'{STEM}.docx')
team = json.loads((ROOT / 'team.json').read_text())
check('Both team members appear on the outline cover', all(
    any(m['name'] in p.text and m['student_id'] in p.text for p in doc.paragraphs[:15])
    for m in team['members']))
sources = sorted((ROOT / 'diagrams').glob('*.puml'))
check('Eight canonical diagram sources', len(sources) == 8)
check('Eight inline figures in Word', len(doc.inline_shapes) == 8)
check('Five chapter headings', len([p for p in doc.paragraphs if p.text.startswith('CHƯƠNG ') and p.style.name == 'Heading 1']) == 5)
for i, sec in enumerate(doc.sections):
    check(f'Section {i}: A4 and margins', all(abs(a.cm-b) < .03 for a, b in [
        (sec.page_width, 21), (sec.page_height, 29.7), (sec.top_margin, 2.5),
        (sec.bottom_margin, 2.5), (sec.left_margin, 3), (sec.right_margin, 2),
        (sec.footer_distance, .5)]))
check('Content style: Times New Roman 13 and spacing 1.5',
      doc.styles['Content'].font.name == 'Times New Roman' and
      abs(doc.styles['Content'].font.size.pt - 13) < .1 and
      abs(doc.styles['Content'].paragraph_format.line_spacing - 1.5) < .01)

diagrams = []
for source, shape in zip(sources, doc.inline_shapes):
    svg, png = source.with_suffix('.svg'), source.with_suffix('.png')
    root = ET.parse(svg).getroot()
    view = list(map(float, root.attrib['viewBox'].split()))
    text_nodes = [e for e in root.iter() if e.tag.endswith('}text')]
    fonts = [float(e.attrib['font-size']) for e in text_nodes if 'font-size' in e.attrib]
    min_pt = min(fonts) * shape.width.pt / view[2]
    svg_text = ' '.join(''.join(e.itertext()) for e in text_nodes)
    check(f'{source.stem}: SVG has no renderer error', not re.search(r'Syntax Error|An error has occurred', svg_text))
    check(f'{source.stem}: readable at >= 9 pt on A4', min_pt >= 8.95)
    check(f'{source.stem}: within printable width', shape.width.cm <= 16.03)
    with Image.open(png) as im:
        im.verify()
    diagrams.append({'stem': source.stem, 'min_font_pt_in_word': round(min_pt, 2),
        'width_cm': round(shape.width.cm, 2), 'height_cm': round(shape.height.cm, 2),
        'sha256': {p.suffix[1:]: sha(p) for p in (source, svg, png)}})

config = yaml.safe_load((PROJECT / 'configs/default.yaml').read_text())
with tempfile.TemporaryDirectory(prefix='outline-contract-') as folder:
    app = create_app(config=config, root=folder, start_worker=False)
    routes = [{'method': method, 'path': route.path} for route in app.routes
              if route.path.startswith('/api/') for method in sorted(route.methods)]
    with app.state.store.connect() as db:
        names = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        schema = {name: {'columns': [dict(row) for row in db.execute(f'PRAGMA table_info({name})')],
                         'foreign_keys': [dict(row) for row in db.execute(f'PRAGMA foreign_key_list({name})')]}
                  for name in names}
check('Six actual SQLite application tables', set(schema) == {'jobs', 'edits', 'speakers', 'speaker_assignments', 'edit_events', 'ask_answers'})
check('Application-managed relationships, no declared SQL FKs', not any(t['foreign_keys'] for t in schema.values()))
erd = (ROOT / 'diagrams/08-data.puml').read_text()
blocks = re.findall(r'entity "(\w+)\\n[^\"]+" as \w+ \{(.*?)\n\}', erd, re.S)
check('ERD shows exactly four core tables', {name for name, _ in blocks} == {'jobs', 'edits', 'speakers', 'speaker_assignments'})
for name, block in blocks:
    actual = {c['name']: c for c in schema[name]['columns']}
    for column, dtype, pk in re.findall(r'^\s*\*?\s*(\w+)\s*:\s*(\w+)\s*(<<PK>>)?\s*$', block, re.M):
        check(f'ERD {name}.{column}: actual type and PK',
              column in actual and actual[column]['type'] == dtype and bool(actual[column]['pk']) == bool(pk))
check('Default engine described accurately', config['asr']['engine'] == 'dicow' and config['diarization']['backend'] == 'diarizen')

for p in [ROOT / 'README.md', ROOT / 'AUDIT.md', ROOT / f'{STEM}.md']:
    for link in re.findall(r'\]\(([^)]+)\)', p.read_text()):
        if not re.match(r'https?://|#', link):
            target = p.parent / link.split('#')[0]
            if target == ROOT / 'validation.json':
                continue  # This run publishes that report after checks finish.
            check(f'Local link {p.name}: {link}', target.exists())

pdf = ROOT / f'{STEM}.pdf'
result = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True, check=True)
text = result.stdout
check('PDF Vietnamese text and final section', 'PHÂN TÍCH VÀ THIẾT KẾ' in text and 'PHỤ LỤC' in text)
check('PDF contains refreshed TOC, not placeholder', 'Cập nhật trường trong Word' not in text)
check('All eight figure captions in PDF', all(f'Hình 3.{n}.' in text for n in range(1, 9)))
check('Figure captions agree with numbering', len(re.findall(r'^Hình 3\.[1-8]\.', text, re.M)) >= 8)
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
pages = int(re.search(r'^Pages:\s*(\d+)', info, re.M).group(1))
provenance = json.loads((ROOT / 'build-provenance.json').read_text())
check('Artifacts match build provenance', all(sha(ROOT / name) == digest for name, digest in provenance['outputs'].items()))
check('Outline source matches build provenance', sha(ROOT / f'{STEM}.md') == provenance['source_sha256'])
check('Team matches build provenance', sha(ROOT / 'team.json') == provenance['team_sha256'])
check('Diagram sources and exports match build provenance',
      len(provenance.get('diagrams', {})) == 24 and all(sha(ROOT / name) == digest for name, digest in provenance.get('diagrams', {}).items()))
intro = json.loads((ROOT / 'intro-provenance.json').read_text())
check('Introduction has two pages and current team', intro['pages'] == 2 and intro['team'] == team)
check('Introduction source and artifacts match provenance',
      sha(ROOT / '00_GIOI_THIEU_DE_TAI.md') == intro['source_sha256'] and
      all(sha(ROOT / name) == digest for name, digest in intro['outputs'].items()))

report = {'generated_at': datetime.now(timezone.utc).isoformat(),
    'scope': 'Local document, rendered assets, temporary SQLite and in-process API; no model/provider inference',
    'passed': all(c['passed'] for c in checks), 'checks': checks, 'diagrams': diagrams,
    'pdf_pages': pages, 'runtime_schema': schema, 'api_routes': routes,
    'source_references': {str(p.relative_to(PROJECT)): sha(p) for p in [
        PROJECT / 'src/meeting_asr/api.py', PROJECT / 'src/meeting_asr/jobs.py',
        PROJECT / 'src/meeting_asr/pipeline.py', PROJECT / 'src/meeting_asr/models.py',
        PROJECT / 'src/meeting_asr/confidence.py', PROJECT / 'src/meeting_asr/export.py',
        PROJECT / 'src/meeting_asr/summarize.py', PROJECT / 'configs/default.yaml']}}
(ROOT / 'validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
for c in checks:
    if not c['passed']:
        print('FAIL:', c['name'])
print(f'{sum(c["passed"] for c in checks)}/{len(checks)} checks passed; {pages} PDF pages; {len(routes)} API operations')
raise SystemExit(0 if report['passed'] else 1)
