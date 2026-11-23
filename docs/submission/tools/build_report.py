"""Assemble chapters 1-5 into the full report and publish Word + PDF with the TLU template."""
import re
import subprocess

from build import DEFAULT_TEMPLATE, ROOT, make_document

STEM = 'BAO_CAO_DO_AN'
SOURCES = [
    '02_CHUONG_1_2_TONG_QUAN_CO_SO.md',
    '01_CHUONG_3_PHAN_TICH_THIET_KE_HE_THONG.md',
    '03_CHUONG_4_5_TRIEN_KHAI_DANH_GIA_KET_LUAN.md',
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
assert headings[:5] == [f'CHƯƠNG {i}' + h.split(f'CHƯƠNG {i}', 1)[1] for i, h in enumerate(headings[:5], 1)], headings
path = make_document(DEFAULT_TEMPLATE, source_stem=STEM, cover_title='BÁO CÁO ĐỒ ÁN')
subprocess.run(['/usr/bin/python3', str(ROOT / 'tools/update_office.py'), str(path)], check=True, timeout=300)
pdf = path.with_suffix('.pdf')
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True).stdout
print(path.name, pdf.name, re.search(r'^Pages:\s*(\d+)', info, re.M).group(0), headings)
