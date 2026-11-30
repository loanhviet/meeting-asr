# Hồ sơ phân tích và thiết kế để nộp

**Báo cáo đầy đủ 5 chương:** [PDF](BAO_CAO_DO_AN.pdf) · [Word](BAO_CAO_DO_AN.docx), dựng bằng `.venv/bin/python docs/submission/tools/build_report.py` từ `02_CHUONG_1_2_*.md`, `01_CHUONG_3_*.md`, `03_CHUONG_4_5_*.md`. Số liệu Chương 4: `document/RQ_DICOW_2026-11-23.md` và `document/BASELINE_CASCADED_2026-11-30.md`; hình Chương 4 dựng bằng `tools/build_figures.py`; công thức dựng bằng pandoc trong `.cache/submission-tools/pandoc` (`uv pip install --target .cache/submission-tools/pandoc pypandoc_binary`). Bìa còn trống tên giảng viên hướng dẫn; lời cam đoan/cảm ơn do nhóm tự viết.

**Bản gửi giảng viên ở giai đoạn hiện tại:** [Chương 3 — PDF](01_CHUONG_3_PHAN_TICH_THIET_KE_HE_THONG.pdf) · [Word](01_CHUONG_3_PHAN_TICH_THIET_KE_HE_THONG.docx). Đây là chương được biên soạn riêng, có nội dung cụ thể và đủ tám sơ đồ; không phải bản trích các ghi chú outline. File đề cương năm chương bên dưới được giữ để nhóm phát triển báo cáo tổng thể.

Đây là **khung outline chi tiết và bộ sơ đồ chính**, thay thế vai trò trình bày chính của bộ 17 sơ đồ kiến trúc kỹ thuật. Phạm vi bám đề tài CSE457-FP: phân người nói, phiên âm tiếng Việt, đánh dấu đoạn cần soát, sửa transcript và tạo biên bản. Đối chiếu mã nguồn ngày 12/11/2026.

- [Outline PDF](DE_CUONG_PHAN_TICH_THIET_KE.pdf) — bản đọc/in.
- [Outline Word](DE_CUONG_PHAN_TICH_THIET_KE.docx) — bản chỉnh sửa.
- [Nội dung Markdown](DE_CUONG_PHAN_TICH_THIET_KE.md) — nguồn nội dung.
- [Audit và quyết định thu gọn](AUDIT.md) — tài liệu làm việc, không cần đưa vào bài nộp.
- [Bằng chứng kiểm tra](validation.json) — kết quả kiểm tra của lần dựng gần nhất.
- [Xem toàn bộ 8 sơ đồ](diagrams/index.html) — mở hình đầy đủ và tải từng định dạng.
- [Giới thiệu đề tài — PDF](00_GIOI_THIEU_DE_TAI.pdf) · [Word](00_GIOI_THIEU_DE_TAI.docx) — bản giới thiệu hai trang để gửi cùng đề cương.

Nhóm đề tài 004: **Lỗ Anh Việt — 2351260695** và **Phan Anh — 2351260639**, theo ảnh đăng ký người dùng cung cấp. Bìa và metadata Word đã cập nhật nhóm hai sinh viên.

## Tám sơ đồ chính

| Hình | Nội dung | Nguồn | Ảnh |
|---|---|---|---|
| 1 | Ca sử dụng | [PlantUML](diagrams/01-use-case.puml) | [SVG](diagrams/01-use-case.svg) · [PNG](diagrams/01-use-case.png) |
| 2 | Hoạt động nghiệp vụ | [PlantUML](diagrams/02-activity.puml) | [SVG](diagrams/02-activity.svg) · [PNG](diagrams/02-activity.png) |
| 3 | Kiến trúc thành phần | [PlantUML](diagrams/03-components.puml) | [SVG](diagrams/03-components.svg) · [PNG](diagrams/03-components.png) |
| 4 | Mô hình lớp phân tích | [PlantUML](diagrams/04-domain.puml) | [SVG](diagrams/04-domain.svg) · [PNG](diagrams/04-domain.png) |
| 5 | Tuần tự xử lý ghi âm | [PlantUML](diagrams/05-sequence-processing.puml) | [SVG](diagrams/05-sequence-processing.svg) · [PNG](diagrams/05-sequence-processing.png) |
| 6 | Tuần tự soát sửa | [PlantUML](diagrams/06-sequence-review.puml) | [SVG](diagrams/06-sequence-review.svg) · [PNG](diagrams/06-sequence-review.png) |
| 7 | Tuần tự tạo lại biên bản | [PlantUML](diagrams/07-sequence-summary.puml) | [SVG](diagrams/07-sequence-summary.svg) · [PNG](diagrams/07-sequence-summary.png) |
| 8 | Mô hình dữ liệu lưu trữ | [PlantUML](diagrams/08-data.puml) | [SVG](diagrams/08-data.svg) · [PNG](diagrams/08-data.png) |

Các hình thể hiện các góc nhìn khác nhau; lớp phân tích không phải bảng SQLite. Hình 8 chỉ thể hiện bốn bảng phục vụ luồng chính; hai bảng phụ được giải thích trong báo cáo. Chi tiết đầy đủ vẫn có trong [tài liệu kỹ thuật](../architecture/README.md).

## Dựng lại

Cần Java, PlantUML 1.2025.2 và Python có `python-docx`, `Pillow`; LibreOffice cùng `python3-uno` của Python hệ thống để cập nhật mục lục và xuất PDF. Các thư viện soạn tài liệu không phải dependency chạy ứng dụng.

```bash
.venv/bin/python docs/submission/tools/build.py --jar .cache/submission-tools/plantuml.jar
.venv/bin/python docs/submission/tools/build_intro.py
.venv/bin/python docs/submission/tools/build_chapter.py
.venv/bin/python docs/submission/tools/verify.py
```

Lần đầu có thể cài thư viện bằng `uv pip install --python .venv/bin/python python-docx`. Nếu đổi nội dung hoặc nguồn hình, dựng và kiểm tra lại trước khi dùng bản Word/PDF. Báo cáo không chứa kết quả thực nghiệm tự đặt; các chỉ tiêu chất lượng được ghi là mục tiêu cần đo.

## Bố cục và định dạng

Outline gồm năm chương: tổng quan; cơ sở lý thuyết/công nghệ; phân tích và thiết kế; triển khai và đánh giá; kết luận/hướng phát triển. Tám hình nằm ở Chương 3, đánh số 3.1–3.8. Mỗi mục có nội dung cần phát triển; kết quả thực nghiệm và tài liệu tham khảo đầy đủ được để ở dạng hướng dẫn bổ sung.

Nguồn mẫu: `Huong dan trinh bay DATN (26-2-2020).docx` trong thư mục người dùng cung cấp. Dùng styles của tệp mẫu và áp dụng A4, lề trên/dưới 2,5 cm, trái 3 cm, phải 2 cm; Times New Roman 13, giãn dòng 1,5 cho nội dung; đề mục 14/13; chú thích hình 12 nghiêng. Phần đầu đánh số La Mã; nội dung bắt đầu từ 1; số trang ở chân trang giữa, cách mép dưới 0,5 cm. Không dùng header. Các bảng nhiều nội dung dùng cỡ 10 theo hướng dẫn.

Bìa đổi tên thành đồ án cuối kỳ. Lời cam đoan/cảm ơn và nhiệm vụ đồ án được ghi là phần cần bổ sung khi viết hoàn chỉnh, không điền sẵn lời xác nhận. Mục lục và danh mục hình đã được cập nhật; khi thay đổi Word, cập nhật lại các trường. Chưa cần nộp kèm audit và validation nếu giảng viên chỉ cần outline.

Các `.puml` là nguồn sơ đồ duy nhất. Chỉnh nguồn rồi chạy build; không sửa riêng PNG/SVG. `build-provenance.json` ghi hash nguồn mẫu và đầu ra của lần dựng. Nếu máy khác đặt mẫu ở chỗ khác, truyền `--template '/đường/dẫn/mẫu.docx'`.
