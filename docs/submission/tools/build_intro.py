"""Build the two-page introduction using the supplied TLU document template."""
import json
import re
import subprocess

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from build import DEFAULT_TEMPLATE, ROOT, TEAM, page_number, sha

STEM = '00_GIOI_THIEU_DE_TAI'
source = ROOT / f'{STEM}.md'
doc = Document(DEFAULT_TEMPLATE)
for element in list(doc._element.body):
    if element.tag != qn('w:sectPr'):
        doc._element.body.remove(element)
section = doc.sections[0]
section.page_width, section.page_height = Cm(21), Cm(29.7)
section.top_margin = section.bottom_margin = Cm(2.5)
section.left_margin, section.right_margin = Cm(3), Cm(2)
section.footer_distance = Cm(.5)
section.different_first_page_header_footer = False
page_number(section, 'decimal')
for name in ['Normal', 'Content', 'Heading 1', 'Heading 2', 'Bullet']:
    style = doc.styles[name]
    style.font.name, style.font.size = 'Times New Roman', Pt(13)
    style.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    fmt = style.paragraph_format
    fmt.first_line_indent = Cm(0)
    fmt.line_spacing = 1.5
    fmt.space_before, fmt.space_after = Pt(6), Pt(0)
    if name.startswith('Heading'):
        style.font.bold = True
        fmt.line_spacing = 1
        fmt.keep_with_next = True
        fmt.space_before, fmt.space_after = Pt(8), Pt(6)
        prop = style.element.find(qn('w:pPr'))
        if prop is not None:
            for num in list(prop.findall(qn('w:numPr'))):
                prop.remove(num)
doc.styles['Content'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
doc.styles['Heading 1'].font.size = Pt(14)
for line in source.read_text().splitlines():
    if not line.strip():
        continue
    if line == '<!-- PAGEBREAK -->':
        doc.add_page_break()
    elif line.startswith('# '):
        p = doc.add_paragraph(line[2:], 'Heading 1')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif line.startswith('## '):
        doc.add_paragraph(line[3:], 'Heading 2')
    elif line.startswith('- '):
        doc.add_paragraph(line[2:], 'Bullet')
    else:
        p = doc.add_paragraph(style='Content')
        run = p.add_run(line.replace('**', ''))
        if line.startswith('**'):
            run.bold = True
        if line.startswith('Tên tiếng Anh:'):
            run.italic = True
doc.core_properties.title = 'Giới thiệu đề tài 004 — Trợ lý biên bản họp'
doc.core_properties.author = '; '.join(m['name'] for m in TEAM['members'])
path = ROOT / f'{STEM}.docx'
doc.save(path)
subprocess.run(['/usr/bin/python3', str(ROOT / 'tools/update_office.py'), str(path)], check=True, timeout=120)
pdf = path.with_suffix('.pdf')
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
pages = int(re.search(r'^Pages:\s*(\d+)', info, re.M).group(1))
pdf_text = subprocess.run(['pdftotext', str(pdf), '-'], capture_output=True, text=True, check=True).stdout
assert pages == 2, f'Expected two pages, got {pages}'
assert all(m['name'] in pdf_text and m['student_id'] in pdf_text for m in TEAM['members'])
(ROOT / 'intro-provenance.json').write_text(json.dumps({
    'template_sha256': sha(DEFAULT_TEMPLATE), 'source_sha256': sha(source),
    'team': TEAM, 'pages': pages, 'outputs': {p.name: sha(p) for p in (path, pdf)},
}, ensure_ascii=False, indent=2) + '\n')
print('Introduction ready: two pages, both team members verified')
