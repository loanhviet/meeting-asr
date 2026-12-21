"""Assemble Mở đầu, chapters 1-3 and Kết luận into the full report; publish Word + PDF with the TLU template."""
import re
import subprocess

from build import DEFAULT_TEMPLATE, ROOT, make_document

STEM = 'BAO_CAO_DO_AN'
SOURCES = [
    'MO_DAU.md',
    'CHUONG_1_CO_SO_LY_THUYET.md',
    'CHUONG_2_GIAI_PHAP.md',
    'CHUONG_3_THIET_KE_THU_NGHIEM.md',
    'KET_LUAN.md',
]
REFERENCES = '# TÀI LIỆU THAM KHẢO'

body, references = [], ''
for name in SOURCES:
    text = (ROOT / name).read_text()
    if REFERENCES in text:
        text, references = text.split(REFERENCES, 1)
    body.append(text.strip())
assert references.strip(), 'reference list missing'
(ROOT / f'{STEM}.md').write_text('\n\n'.join(body + [REFERENCES + references.rstrip()]) + '\n')
headings = re.findall(r'^# (.*)$', (ROOT / f'{STEM}.md').read_text(), re.M)
assert [h.split('.')[0] for h in headings] == ['MỞ ĐẦU', 'CHƯƠNG 1', 'CHƯƠNG 2', 'CHƯƠNG 3', 'KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN', 'TÀI LIỆU THAM KHẢO'], headings
path = make_document(DEFAULT_TEMPLATE, source_stem=STEM, cover_title='BÁO CÁO BÀI TẬP LỚN MÔN HỌC')
subprocess.run(['/usr/bin/python3', str(ROOT / 'tools/update_office.py'), str(path)], check=True, timeout=300)
pdf = path.with_suffix('.pdf')
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
print(path.name, pdf.name, re.search(r'^Pages:\s*(\d+)', info, re.M).group(0), headings)
