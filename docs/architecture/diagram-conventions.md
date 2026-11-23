# Diagram Conventions and Validation

## Names and Notation

Tên chuẩn duy nhất nằm trong [manifest](diagrams/manifest.json). Mỗi diagram có basename `NN-descriptive-name`, English title và cùng tên cho source/SVG/PNG. Trang giải thích nằm ở views với cùng basename. Không nhúng một bản nguồn khác vào Markdown để tránh lệch phiên bản.

| Loại | Ký pháp được dùng |
|---|---|
| UML Use Case | PlantUML actor, ellipse, system boundary; association không mang nghĩa thứ tự workflow |
| UML Activity | PlantUML initial/final node, action, decision/merge và partition |
| UML Component | PlantUML component; mũi tên gọi hoặc dependency có nhãn |
| UML Deployment | PlantUML node, artifact, execution-environment stereotype và đường giao tiếp |
| UML Sequence | Mermaid sequenceDiagram; lời gọi/response qua đúng lifeline, alt/loop/par |
| UML State Machine | Mermaid stateDiagram-v2; trạng thái job tách khỏi stage |
| UML Class | Mermaid classDiagram; inheritance và association, không biến dataclass thành ORM |
| ERD | Mermaid erDiagram; bảng/cột/PK thực tế; quan hệ job_id ghi rõ do ứng dụng quản lý |
| C4 | Mermaid flowchart có explicit Person / Software System / Container / Data Store và system boundary ở level 2; dùng khái niệm C4, không tuyên bố là UML |
| DFD | Mermaid flowchart với external entity, process, data store; mũi tên đặt tên dữ liệu; không dùng như control flow |
| Processing Flowchart | Luồng xử lý M1–M6; không gắn nhãn UML Activity |

C4 có thể dùng nhiều cách biểu diễn. Bộ này dùng các ô có vai trò và công nghệ rõ ràng để tránh bố cục đè chữ của renderer C4 thử nghiệm. SQLite và filesystem là kho nội bộ; Python environment không được gọi là Docker service.

## Reproduce Exports

Chạy từ repository root. Toolchain đặt ở `.cache/architecture-tools`, độc lập với dependency ứng dụng. Bản export hiện có được tạo bằng Mermaid CLI **11.12.0**, Mermaid **11.17.2**, PlantUML **1.2025.2**, Java và Google Chrome có sẵn. Renderer PlantUML dùng Smetana nên không cần Graphviz. Máy khác cần chỉ định đường Chrome trong [puppeteer-config.json](tools/puppeteer-config.json).

```bash
PUPPETEER_SKIP_DOWNLOAD=true npm install --prefix .cache/architecture-tools --no-save @mermaid-js/mermaid-cli@11.12.0 mermaid@11.17.2
curl -fL -o .cache/architecture-tools/plantuml-1.2025.2.jar https://repo.maven.apache.org/maven2/net/sourceforge/plantuml/plantuml/1.2025.2/plantuml-1.2025.2.jar
python3 docs/architecture/tools/render-diagrams.py
.venv/bin/python docs/architecture/tools/inspect-implementation.py
python3 docs/architecture/tools/validate-package.py
node docs/architecture/tools/check-svg-layout.mjs
```

Có thể dùng biến `MMDC`, `PLANTUML_JAR` để đổi vị trí binary. Có thể render một hình bằng cách truyền basename cho render-diagrams.py. Script kiểm hash nguồn và export; sửa source phải render lại, kết quả cũ không được xem là còn hợp lệ.

PNG Mermaid được xuất scale 2, nền trắng; PlantUML dùng dpi 144. SVG không dùng HTML foreignObject để tăng khả năng tương thích Office. Mỗi export được kiểm cấu trúc, kích thước, chữ trong viewBox, title và lỗi renderer; rà bố cục bằng ảnh được ghi riêng. Các phép kiểm này không tự chứng minh ngữ nghĩa UML hoặc tính đúng nội dung; phần đó được đối chiếu mã nguồn và review thủ công.

## Report and Slide Use

Dùng 01, 03, 04, 05, 12, 17 để giới thiệu phạm vi, thành phần và triển khai. Với 02, 07–11, 13–16, nên dành trang riêng; các sequence dài nên trình bày phóng to từng phần trong slide, giữ nguyên SVG gốc cho báo cáo. Không thu nhỏ mọi sơ đồ chi tiết vào cùng một slide. Thư viện HTML cho phép mở từng SVG/PNG ở kích thước đầy đủ.

## Validation Scope

[render-validation.json](render-validation.json) ghi exit status và hash của từng nguồn/export. [Kết quả cấu trúc package](validation/package-validation.json), [kiểm tra layout SVG](validation/svg-layout.json), [review hình](validation/manual-review.md), [schema/API](validation/implementation-checks.json) và [59 test hiện có](validation/behavior-tests.txt) là các lớp bằng chứng riêng.

Đợt này không chạy Docker stack, không tải/chạy trọng số AI, không gọi provider LLM thật và không kiểm semantic nội dung trên họp thật. Các mô tả Docker/model được kiểm bằng code/config/adapter; không gán trạng thái nghiệm thu runtime cho chúng.
