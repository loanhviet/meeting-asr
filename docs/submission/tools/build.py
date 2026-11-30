"""Render canonical PlantUML sources and build the outline using the supplied TLU template."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
DEFAULT_TEMPLATE = Path('/home/viet/Documents/TLU/MẪU VIẾT ĐỒ ÁN TN ĐẠI HỌC/Huong dan trinh bay DATN (26-2-2020).docx')
STEM = 'DE_CUONG_PHAN_TICH_THIET_KE'
TEAM = json.loads((ROOT / 'team.json').read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render(source, jar):
    for fmt in ('svg', 'png'):
        result = subprocess.run(
            ['java', '-Djava.awt.headless=true', '-jar', str(jar), '-charset', 'UTF-8',
             '-failfast2', '-pipe', f'-t{fmt}'],
            input=source.read_bytes(), capture_output=True, timeout=120,
        )
        if result.returncode:
            raise RuntimeError(f'{source.name}: {result.stderr.decode(errors="replace")}')
        source.with_suffix('.' + fmt).write_bytes(result.stdout)
    print('Rendered', source.stem, flush=True)


def gallery():
    figures = re.findall(r'!\[(.*?)\]\(diagrams/(.*?)\.png\)', (ROOT / f'{STEM}.md').read_text())
    cards = []
    for caption, stem in figures:
        cards.append(f'<figure><a href="{stem}.svg"><img src="{stem}.svg" alt="{html.escape(caption)}"></a>'
            f'<figcaption>{html.escape(caption)}</figcaption><p><a href="{stem}.svg">SVG</a> · '
            f'<a href="{stem}.png">PNG</a> · <a href="{stem}.puml">Nguồn PlantUML</a></p></figure>')
    (ROOT / 'diagrams/index.html').write_text('''<!doctype html><html lang="vi"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>8 sơ đồ phân tích thiết kế</title>
<style>body{font:16px/1.6 system-ui,sans-serif;color:#172033;background:#f1f5f9;margin:0 auto;padding:24px;max-width:1100px}h1{font-size:26px}a{color:#164c99}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:20px}figure{margin:0;padding:20px;background:white;border:1px solid #cbd5e1;border-radius:8px}img{width:100%;height:440px;object-fit:contain}figcaption{font-weight:600}figure p{margin-bottom:0}</style>
<h1>Phân tích và thiết kế — 8 sơ đồ chính</h1><p>Nhấn vào hình để xem SVG đầy đủ. Mỗi hình có nguồn chỉnh sửa và bản PNG.</p>
<p><a href="../DE_CUONG_PHAN_TICH_THIET_KE.pdf">Outline PDF</a> · <a href="../DE_CUONG_PHAN_TICH_THIET_KE.docx">Outline Word</a></p><main>'''
        + '\n'.join(cards) + '</main></html>', encoding='utf-8')


def field(p, instruction, placeholder='Cập nhật trường trong Word để hiển thị danh mục.'):
    begin, code, separate, text, end = [OxmlElement(x) for x in
        ('w:fldChar', 'w:instrText', 'w:fldChar', 'w:t', 'w:fldChar')]
    begin.set(qn('w:fldCharType'), 'begin')
    code.set(qn('xml:space'), 'preserve')
    code.text = instruction
    separate.set(qn('w:fldCharType'), 'separate')
    text.text = placeholder
    end.set(qn('w:fldCharType'), 'end')
    for element in (begin, code, separate, text, end):
        p.add_run()._r.append(element)


def page_number(section, fmt):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    for part in (section.header, section.footer):
        for p in list(part._element):
            part._element.remove(p)
    p = section.footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field(p, ' PAGE ', '1')
    num = section._sectPr.find(qn('w:pgNumType'))
    if num is None:
        num = OxmlElement('w:pgNumType')
        section._sectPr.append(num)
    num.set(qn('w:fmt'), fmt)
    num.set(qn('w:start'), '1')


def text(p, value):
    # Only simple emphasis is needed by this deliberately plain outline.
    p.add_run(value.replace('**', '').replace('`', ''))


PANDOC = PROJECT / '.cache/submission-tools/pandoc/pypandoc/files/pandoc'
MATH_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'


def equation(doc, latex, number):
    # Pandoc turns LaTeX into a native Word equation (OMML); keep it editable in Word.
    import tempfile
    import zipfile
    from lxml import etree
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / 'eq.docx'
        subprocess.run([str(PANDOC), '-f', 'markdown', '-o', str(out)],
                       input=f'$${latex}$$', text=True, check=True)
        xml = etree.fromstring(zipfile.ZipFile(out).read('word/document.xml'))
    math = xml.find(f'.//{{{MATH_NS}}}oMath')
    assert math is not None, f'pandoc produced no equation for {latex!r}'
    p = doc.add_paragraph(style='Content')
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    stops = p.paragraph_format.tab_stops
    stops.add_tab_stop(Cm(8), WD_TAB_ALIGNMENT.CENTER)
    stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT)
    p.add_run('\t')
    p._p.append(math)
    if number:
        p.add_run(f'\t({number})')


def make_document(template, source_stem=STEM, standalone_chapter=False, cover_title=None):
    # cover_title: title line for a full report; keeps the lecturer line and skips outline instructions.
    doc = Document(template)
    for item in list(doc._element.body):
        if item.tag != qn('w:sectPr'):
            doc._element.body.remove(item)
    # Keep the supplied template's styles, but use explicit chapter numbering in the source.
    for style in doc.styles:
        if style.name.startswith('Heading'):
            prop = style.element.find(qn('w:pPr'))
            if prop is not None:
                for element in list(prop.findall(qn('w:numPr'))):
                    prop.remove(element)
    settings = doc.settings.element
    update = settings.find(qn('w:updateFields'))
    if update is None:
        update = OxmlElement('w:updateFields')
        settings.append(update)
    update.set(qn('w:val'), 'true')
    # Template instructions: A4, top/bottom 2.5 cm, left 3 cm, right 2 cm.
    def setup(section):
        section.page_width, section.page_height = Cm(21), Cm(29.7)
        section.top_margin = section.bottom_margin = Cm(2.5)
        section.left_margin, section.right_margin = Cm(3), Cm(2)
        section.footer_distance = Cm(0.5)
        section.different_first_page_header_footer = False
    setup(doc.sections[0])
    for name in ('Normal', 'Content', 'Heading 1', 'Heading 2', 'Heading 3', 'Heading 4', 'Caption', 'Bullet'):
        style = doc.styles[name]
        style.font.name = 'Times New Roman'
        style.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), 'Times New Roman')
        style.font.size = Pt(13)
        style.paragraph_format.first_line_indent = Cm(0)
    body = doc.styles['Content']
    body.paragraph_format.line_spacing = 1.5
    body.paragraph_format.space_before, body.paragraph_format.space_after = Pt(10), Pt(0)
    body.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name, size, before, after in [('Heading 1', 14, 24, 24), ('Heading 2', 13, 6, 12), ('Heading 3', 13, 6, 12)]:
        style = doc.styles[name]
        style.font.size, style.font.bold = Pt(size), True
        style.font.italic = name == 'Heading 3'
        style.paragraph_format.line_spacing = 1
        style.paragraph_format.space_before, style.paragraph_format.space_after = Pt(before), Pt(after)
        style.paragraph_format.keep_with_next = True
    cap = doc.styles['Caption']
    cap.font.size, cap.font.italic = Pt(12), True
    cap.paragraph_format.line_spacing = 1
    cap.paragraph_format.space_before = cap.paragraph_format.space_after = Pt(6)
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for name, base in [('Front Title', 'Heading 1'), ('Table Caption', 'Caption')]:
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        doc.styles[name].base_style = doc.styles[base]
        if name == 'Front Title':
            level = OxmlElement('w:outlineLvl')
            level.set(qn('w:val'), '9')
            doc.styles[name].element.get_or_add_pPr().append(level)
    bullet = doc.styles['Bullet']
    bullet.paragraph_format.line_spacing = 1.5
    bullet.paragraph_format.space_before = bullet.paragraph_format.space_after = Pt(0)
    if standalone_chapter or cover_title:
        for style in doc.styles:
            if style.name.lower().startswith('toc '):
                style.font.name, style.font.size = 'Times New Roman', Pt(13)
                style.paragraph_format.line_spacing = 1
                style.paragraph_format.space_before = style.paragraph_format.space_after = Pt(0)

    cover = doc.sections[0]
    for part in (cover.header, cover.footer):
        part.is_linked_to_previous = False
        for item in list(part._element):
            part._element.remove(item)
    for value, size, bold, before in [
        ('TRƯỜNG ĐẠI HỌC THỦY LỢI', 14, True, 12),
        ('ĐỒ ÁN CUỐI KỲ — CSE457', 14, True, 42),
        ('TRỢ LÝ BIÊN BẢN HỌP TIẾNG VIỆT', 18, True, 30),
        ('Phân người nói, phiên âm và đánh dấu đoạn cần soát', 14, False, 6),
        (cover_title or ('CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG' if standalone_chapter else 'KHUNG ĐỀ CƯƠNG VÀ SƠ ĐỒ PHÂN TÍCH THIẾT KẾ'), 14, True, 24),
        ('NHÓM SINH VIÊN THỰC HIỆN', 13, True, 30),
        *[(f'{member["name"]} — MSSV: {member["student_id"]}', 13, False, 6) for member in TEAM['members']],
        *([] if standalone_chapter else [('Giảng viên hướng dẫn: [Bổ sung]', 13, False, 8)]),
        ('HÀ NỘI, NĂM 2026', 13, False, 70),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(before)
        run = p.add_run(value)
        run.font.name, run.font.size, run.font.bold = 'Times New Roman', Pt(size), bold

    front = doc.add_section(WD_SECTION_START.NEW_PAGE)
    setup(front)
    page_number(front, 'lowerRoman')
    if not standalone_chapter and not cover_title:
        doc.add_paragraph('HƯỚNG DẪN SỬ DỤNG KHUNG ĐỀ CƯƠNG', 'Front Title')
        doc.add_paragraph('Đây là khung nội dung để phát triển đồ án cuối kỳ, chưa phải báo cáo kết quả hoàn chỉnh. Các gạch đầu dòng ghi nội dung cần viết; tám sơ đồ đã được dựng để dùng trong chương phân tích và thiết kế.', 'Content')
        doc.add_paragraph('Bố cục và định dạng tham khảo “Hướng dẫn trình bày ĐATN (26-2-2020)” do người học cung cấp. Tên loại báo cáo được đổi thành đồ án cuối kỳ. Không sao chép phần nội dung minh họa, lời cam đoan hoặc thông tin cơ quan trên bìa mẫu cũ.', 'Content')
        doc.add_paragraph('Khi hoàn thiện phần đầu: bổ sung bìa phụ nếu cần, lời cam đoan, lời cảm ơn và nhiệm vụ đồ án nếu môn học yêu cầu. Chỉ đưa thông tin đã xác nhận; không ký hoặc điền thay người hướng dẫn.', 'Content')
        doc.add_paragraph('Định dạng áp dụng: A4; lề trên/dưới 2,5 cm, trái 3 cm, phải 2 cm; nội dung Times New Roman 13, giãn dòng 1,5; hình đánh số theo chương và có chú thích bên dưới. Phần đầu dùng số La Mã, nội dung bắt đầu lại từ trang 1.', 'Content')
        doc.add_page_break()
    doc.add_paragraph('MỤC LỤC', 'Front Title')
    field(doc.add_paragraph(), ' TOC \\o "1-3" \\h \\z \\u ')
    doc.add_page_break()
    doc.add_paragraph('DANH MỤC HÌNH ẢNH', 'Front Title')
    field(doc.add_paragraph(), ' TOC \\h \\z \\t "Caption,1" ')
    doc.add_paragraph('DANH MỤC BẢNG BIỂU', 'Front Title')
    field(doc.add_paragraph(), ' TOC \\h \\z \\t "Table Caption,1" ')
    doc.add_paragraph('DANH MỤC TỪ VIẾT TẮT', 'Front Title')
    for value in ['API: Giao diện lập trình ứng dụng.', 'ASR: Nhận dạng tiếng nói tự động.', 'cpWER: Tỷ lệ lỗi từ sau khi ghép và hoán vị nhãn người nói.', 'DER: Tỷ lệ lỗi phân người nói.', 'LLM: Mô hình ngôn ngữ lớn.', 'RTF: Tỷ số thời gian xử lý trên thời lượng âm thanh.', 'SNR: Tỷ số tín hiệu trên nhiễu.', 'WER: Tỷ lệ lỗi từ.']:
        doc.add_paragraph(value, 'Normal')

    content = doc.add_section(WD_SECTION_START.NEW_PAGE)
    setup(content)
    page_number(content, 'decimal')
    lines = (ROOT / f'{source_stem}.md').read_text().splitlines()
    i, first_chapter = 0, True
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                parts = [v.strip() for v in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', v) for v in parts):
                    rows.append(parts)
                i += 1
            table = doc.add_table(rows=0, cols=len(rows[0]))
            table.style = 'Table Grid'
            for n, values in enumerate(rows):
                row = table.add_row()
                for cell, value in zip(row.cells, values):
                    p = cell.paragraphs[0]
                    p.paragraph_format.line_spacing = 1
                    p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(3)
                    if standalone_chapter or cover_title:
                        p.paragraph_format.keep_with_next = n < len(rows) - 1
                    run = p.add_run(value)
                    run.font.name, run.font.size, run.bold = 'Times New Roman', Pt(10), n == 0
                prop = row._tr.get_or_add_trPr()
                prop.append(OxmlElement('w:cantSplit'))
                if n == 0:
                    prop.append(OxmlElement('w:tblHeader'))
            continue
        image = re.fullmatch(r'!\[(.*?)\]\((.*?)\)', line)
        math = re.fullmatch(r'\$\$(.+)\$\$\s*(?:\((\d+\.\d+)\))?', line)
        if math:
            equation(doc, *math.groups())
        elif image:
            caption, relative = image.groups()
            path = ROOT / relative
            with Image.open(path) as pic:
                width, height = pic.size
            max_height = 20.5 if path.stem in ('02-activity', '05-sequence-processing') else 16.8
            scale = min(16 / width, max_height / height)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.line_spacing = 1
            p.add_run().add_picture(str(path), width=Cm(width * scale), height=Cm(height * scale))
            p = doc.add_paragraph(style='Caption')
            prefix = re.match(r'Hình (\d+)\.(\d+)\. (.*)', caption)
            if prefix:
                chapter, number, name = prefix.groups()
                p.add_run(f'Hình {chapter}.')
                field(p, f' SEQ Hinh{chapter} \\* ARABIC ', number)
                p.add_run('. ' + name)
            else:
                p.add_run(caption)
        elif line.startswith('# '):
            if not first_chapter:
                doc.add_page_break()
            first_chapter = False
            doc.add_paragraph(line[2:], 'Heading 1')
        elif line.startswith('### '):
            doc.add_paragraph(line[4:], 'Heading 3')
        elif line.startswith('## '):
            doc.add_paragraph(line[3:], 'Heading 2')
        elif line.startswith('- '):
            text(doc.add_paragraph(style='Bullet'), line[2:])
        elif re.match(r'^Bảng \d+\.\d+\. ', line):
            # A separate style prevents tables from entering the list of figures.
            p = doc.add_paragraph(style='Table Caption')
            p.paragraph_format.keep_with_next = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            prefix = re.match(r'Bảng (\d+)\.(\d+)\. (.*)', line)
            if prefix:
                chapter, number, name = prefix.groups()
                p.add_run(f'Bảng {chapter}.')
                field(p, f' SEQ Bang{chapter} \\* ARABIC ', number)
                p.add_run('. ' + name)
            else:
                p.add_run(line)
        else:
            text(doc.add_paragraph(style='Content'), line)
        i += 1
    doc.core_properties.title = (cover_title.capitalize() if cover_title else 'Chương 3. Phân tích và thiết kế hệ thống' if standalone_chapter else 'Khung đề cương') + ' — Trợ lý biên bản họp tiếng Việt'
    doc.core_properties.author = '; '.join(member['name'] for member in TEAM['members'])
    doc.core_properties.subject = 'CSE457 — Phân tích và thiết kế hệ thống'
    path = ROOT / f'{source_stem}.docx'
    doc.save(path)
    return path


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--jar', type=Path, default=PROJECT / '.cache/submission-tools/plantuml.jar')
    parser.add_argument('--template', type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument('--reuse-diagrams', action='store_true', help='Reuse exports only if all 24 source/export hashes match the previous successful build')
    args = parser.parse_args()
    sources = sorted((ROOT / 'diagrams').glob('*.puml'))
    assert len(sources) == 8, 'Expected exactly the eight approved diagrams'
    if args.reuse_diagrams:
        previous = json.loads((ROOT / 'build-provenance.json').read_text())['diagrams']
        assert len(previous) == 24 and all(sha(ROOT / name) == digest for name, digest in previous.items()), 'Diagram sources/exports changed; render them again without --reuse-diagrams'
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(lambda source: render(source, args.jar), sources))
    gallery()
    path = make_document(args.template)
    # Refresh actual indexes in Word as well as PDF, using a private office profile.
    result = subprocess.run(['/usr/bin/python3', str(ROOT / 'tools/update_office.py'), str(path)],
        capture_output=True, text=True, timeout=120)
    print(result.stdout, result.stderr)
    if result.returncode or not path.with_suffix('.pdf').exists():
        raise RuntimeError('Word index update or PDF export failed')
    (ROOT / 'build-provenance.json').write_text(json.dumps({
        'template_name': args.template.name, 'template_sha256': sha(args.template),
        'plantuml_jar_sha256': sha(args.jar),
        'source': f'{STEM}.md', 'source_sha256': sha(ROOT / f'{STEM}.md'),
        'team_sha256': sha(ROOT / 'team.json'),
        'diagrams': {str(p.relative_to(ROOT)): sha(p) for p in sorted((ROOT / 'diagrams').iterdir())
                     if p.suffix in ('.puml', '.svg', '.png')},
        'outputs': {p.name: sha(p) for p in [path, path.with_suffix('.pdf')]},
    }, ensure_ascii=False, indent=2) + '\n')
    print('Built Word and PDF outline', flush=True)
