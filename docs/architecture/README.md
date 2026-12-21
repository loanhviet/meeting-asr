# Meeting Minutes ASR Architecture

**Đối với bài nộp:** dùng [khung outline và 8 sơ đồ đã thu gọn](../submission/README.md). Bộ 17 hình bên dưới là tài liệu kỹ thuật chi tiết theo snapshot 30/10/2026; một số API/cột đã thay đổi sau mốc này. Xem [audit phạm vi mới](../submission/AUDIT.md).

Bộ tài liệu kiến trúc được đối chiếu với mã nguồn hiện có ngày **30/10/2026**. Có **17 sơ đồ**, mỗi sơ đồ có nguồn Mermaid/PlantUML, SVG, PNG, giải thích tiếng Việt và liên kết tới mã nguồn. Nhãn và tiêu đề trong hình dùng tiếng Anh.

- [Danh mục toàn bộ sơ đồ](DIAGRAM_CATALOG.md)
- [Báo cáo kiểm toán và mức sẵn sàng](ARCHITECTURE_AUDIT_VI.md)
- [Hướng dẫn đọc kiến trúc](vietnamese-guide.md)
- [API và quyền truy cập](api-reference.md)
- [Schema SQLite và lưu trữ file](database-schema.md)
- [Đánh giá kiến trúc, giới hạn và đề xuất](architecture-review-vi.md)
- [Câu hỏi bảo vệ đồ án](defense-questions-vi.md)
- [Quy ước, render và kiểm tra lại](diagram-conventions.md)
- [Thư viện xem/phóng to sơ đồ](diagram-gallery.html)

## Implemented Architecture

Next.js phục vụ giao diện React; FastAPI nhận file, quản lý job và trả edited view. JobWorker là một thread trong backend, xử lý tuần tự với file lock theo store root. SQLite WAL giữ metadata, bản sửa và câu trả lời; audio/JSON/RTTM lưu trên filesystem.

Luồng mặc định là **DiariZen → STNO/FDDT → DiCoW**, chạy trong subprocess với Python runtime riêng. Pyannote/ECAPA → PhoWhisper chỉ được chọn bằng cấu hình baseline tường minh. M1–M5 chuẩn bị bản chữ và cờ soát; M6 tóm tắt tùy cấu hình. Q&A dùng BM25 và gọi LLM trực tiếp trong request API, không chạy qua JobWorker.

Không có auth/ownership hoặc ASR streaming trong triển khai hiện tại. Các hướng mở rộng chỉ xuất hiện trong phần đề xuất của bài đánh giá; không đưa vào 17 hình mô tả hệ thống đã có. Kết quả render và test phần mềm không thay thế nghiệm thu chất lượng model.

## Package Layout

```text
docs/architecture/
  README.md
  DIAGRAM_CATALOG.md
  ARCHITECTURE_AUDIT_VI.md
  views/                  # explanation and code references per diagram
  diagrams/
    mermaid/              # 12 editable sources
    plantuml/             # 5 editable sources
    svg/                  # 17 vector exports
    png/                  # 17 raster exports
    manifest.json         # canonical names, types and references
  tools/                  # render, contract and link/asset checks
  validation/             # schema, API, tests and review evidence
  archive/                # original package and inventory before edits
```

Ưu tiên SVG khi chèn vào báo cáo hoặc PowerPoint để phóng lớn rõ nét; dùng PNG khi phần mềm không hỗ trợ SVG. Nguồn và hai bản xuất có cùng basename đánh số `01`–`17`. Ba tên README.md, DIAGRAM_CATALOG.md, ARCHITECTURE_AUDIT_VI.md được giữ theo yêu cầu; các tài liệu còn lại dùng lowercase kebab-case.

Bản gốc gồm 29 khối sơ đồ Markdown và 3 nguồn Mermaid rời (32 biểu diễn nguồn, có nội dung lặp), 3 SVG và không có PNG. [Gói lưu trữ](archive/architecture-before-standardization.tar.gz) giữ nguyên các tệp cũ; [inventory](archive/original-inventory.json) ghi hash từng tệp. Chỉ rút các bản cũ khỏi cây tài liệu hoạt động sau khi bản thay thế đã render thành công.
