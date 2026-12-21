"""Publish only the standalone analysis/design chapter, reusing approved diagrams."""
import json
import re
import subprocess
from xml.etree import ElementTree as ET

from docx import Document

from build import DEFAULT_TEMPLATE, ROOT, TEAM, make_document, sha

STEM = '01_CHUONG_3_PHAN_TICH_THIET_KE_HE_THONG'
source = ROOT / f'{STEM}.md'
prior = json.loads((ROOT / 'build-provenance.json').read_text())
assert len(prior['diagrams']) == 24 and all(sha(ROOT / name) == digest for name, digest in prior['diagrams'].items()), 'Approved diagram sources/exports changed; rebuild before publishing chapter'
path = make_document(DEFAULT_TEMPLATE, source_stem=STEM, standalone_chapter=True)
subprocess.run(['/usr/bin/python3', str(ROOT / 'tools/update_office.py'), str(path)], check=True, timeout=120)

doc = Document(path)
pdf = path.with_suffix('.pdf')
pdf_text = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True, check=True).stdout
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
pages = int(re.search(r'^Pages:\s*(\d+)', info, re.M).group(1))
checks = {}
checks['Exactly one chapter'] = [p.text for p in doc.paragraphs if p.style.name == 'Heading 1'] == ['CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG']
checks['Both team members'] = all(m['name'] in pdf_text and m['student_id'] in pdf_text for m in TEAM['members'])
checks['All eight figures'] = len(doc.inline_shapes) == 8 and all(f'Hình 3.{i}.' in pdf_text for i in range(1, 9))
checks['All eleven tables'] = len(doc.tables) == 11 and all(f'Bảng 3.{i}.' in pdf_text for i in range(1, 12))
checks['Exactly eleven table captions'] = len([p for p in doc.paragraphs if p.style.name == 'Table Caption']) == 11
checks['No outline instructions or empty placeholders'] = not any(t in pdf_text for t in [
    'Nội dung cần viết', 'Khi viết hoàn chỉnh', 'HƯỚNG DẪN SỬ DỤNG KHUNG', '[Bổ sung]',
    'Cập nhật trường trong Word', 'CHƯƠNG 1.', 'CHƯƠNG 2.', 'CHƯƠNG 4.', 'CHƯƠNG 5.'])
checks['Body font and spacing'] = doc.styles['Content'].font.name == 'Times New Roman' and doc.styles['Content'].font.size.pt == 13 and doc.styles['Content'].paragraph_format.line_spacing == 1.5
checks['A4 and template margins'] = all(all(abs(a.cm - b) < .03 for a, b in [
    (s.page_width, 21), (s.page_height, 29.7), (s.left_margin, 3), (s.right_margin, 2),
    (s.top_margin, 2.5), (s.bottom_margin, 2.5)]) for s in doc.sections)
diagram_fonts = []
for src, shape in zip(sorted((ROOT / 'diagrams').glob('*.svg')), doc.inline_shapes):
    root = ET.parse(src).getroot()
    width = float(root.attrib['viewBox'].split()[2])
    fonts = [float(e.attrib['font-size']) for e in root.iter() if 'font-size' in e.attrib]
    diagram_fonts.append({'diagram': src.stem, 'minimum_font_pt': round(min(fonts) * shape.width.pt / width, 2)})
checks['Diagram text at least approximately 9 pt'] = all(d['minimum_font_pt'] >= 8.95 for d in diagram_fonts)
report = {'passed': all(checks.values()), 'checks': checks, 'pdf_pages': pages,
    'source_sha256': sha(source), 'team': TEAM, 'template_sha256': sha(DEFAULT_TEMPLATE),
    'outputs': {p.name: sha(p) for p in (path, pdf)}, 'diagrams': prior['diagrams'],
    'diagram_fonts': diagram_fonts,
    'scope': 'Document/layout checks; implementation contracts remain recorded in validation.json; no new model/provider quality claim'}
(ROOT / 'chapter-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
for name, passed in checks.items():
    print('PASS' if passed else 'FAIL', name)
assert report['passed'], 'Chapter document validation failed'
print(f'Standalone chapter ready: {pages} pages, 8 diagrams, 11 tables')
