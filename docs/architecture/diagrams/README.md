# Diagram Assets

Có 17 sơ đồ hoạt động, đánh số 01–17. [Manifest](manifest.json) là danh sách nguồn chuẩn; [catalog](../DIAGRAM_CATALOG.md) liên kết từng source/SVG/PNG và trang giải thích.

- `mermaid/`: 12 nguồn Mermaid, bao gồm C4/DFD/pipeline được biểu diễn bằng flowchart có vai trò rõ ràng và các sơ đồ UML sequence/class/state.
- `plantuml/`: 5 nguồn UML use case/activity/component/deployment.
- `svg/`: 17 bản vector nền trắng, có tiêu đề English.
- `png/`: 17 bản tương thích phần mềm văn phòng.

Nguồn/export/trang views dùng cùng basename. Không sửa trực tiếp SVG/PNG: sửa nguồn rồi chạy [render-diagrams.py](../tools/render-diagrams.py). Cách cài tool và kiểm lại nằm ở [diagram-conventions.md](../diagram-conventions.md).

Các nguồn không đánh số và SVG cũ đã được lưu nguyên byte trong [archive](../archive/architecture-before-standardization.tar.gz); không trộn với bản hoàn chỉnh. Dùng [gallery](../diagram-gallery.html) để xem/phóng to.
