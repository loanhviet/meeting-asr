# Architecture Audit Report

Ngày đối chiếu: **30/10/2026**. Phạm vi: mã nguồn Python/React, cấu hình, Docker/Compose, CI, test, tài liệu kiến trúc hiện có và các bản vẽ lịch sử trong repository. Không thay đổi mã ứng dụng, API hoặc schema. Chỉ bổ sung ngoại lệ `.gitignore` cho docs/architecture để bộ tài liệu có thể được quản lý bằng Git; các tài liệu khác trong docs vẫn giữ quy tắc ignore cũ.

## Inventory and Counting

Trong `docs/architecture/` trước chuẩn hóa có **29 sơ đồ nhúng Markdown + 3 nguồn Mermaid rời = 32 biểu diễn nguồn**, nằm trong 36 tệp gồm tài liệu/cấu hình/export; chỉ **3 SVG, 0 PNG**. Các biểu diễn này có nội dung chồng lặp, không phải 32 mô hình kiến trúc độc lập. [Inventory gốc](archive/original-inventory.json) ghi từng tệp/hash/số diagram block.

Bộ hoàn chỉnh có **17 sơ đồ độc lập**, **12 Mermaid + 5 PlantUML**, **17 SVG + 17 PNG**, 17 trang giải thích và liên kết mã nguồn. Số thứ tự liên tục 01–17, basename đồng nhất giữa các định dạng. Xem [danh mục](DIAGRAM_CATALOG.md).

Ngoài thư mục này, `ARCHITECTURE.md` có một flowchart tổng quan, báo cáo khả thi LLM ngày 19/10 có một flowchart nghiên cứu/đề xuất, và `document/diagrams` có hai canvas Excalidraw (17 frame bản hiện tại, 7 frame bản v1; nội dung lặp và có đề xuất). Không cộng các frame đó vào số sơ đồ kỹ thuật của package. Các bản lịch sử được giữ; đường dẫn tổng quan được trỏ về bộ chuẩn và ghi rõ phạm vi lịch sử.

## Findings and Corrections

| Vấn đề trong bộ cũ | Điều chỉnh và bằng chứng |
|---|---|
| Flowchart gọi là Use Case/Activity/Component/Deployment UML | Dùng PlantUML với actor/use case, initial/final/decision, component và node/artifact; giữ pipeline là Processing Flowchart; quy ước ghi rõ cách biểu diễn C4/DFD |
| Thiếu chuẩn basename/numbering, nguồn rời và embedded không đồng bộ; thiếu PNG | 17 basename chuẩn; một nguồn canonical mỗi hình, các trang chỉ dẫn tới nguồn/export; có công cụ render và hash |
| Báo cáo validation cũ nói hầu như không có lỗi nhưng chưa chứng minh mọi diagram render được | Thay bằng log render từng hình, đối chiếu schema/API, kiểm link và review trực quan có phạm vi rõ |
| ERD coi ARTIFACTS là bảng và đánh dấu job_id là FK thực thi | Chỉ giữ đúng 6 bảng; không gán FK vì DDL không khai báo; file/turn trong JSON được giải thích riêng |
| Class diagram nói mọi lớp ở models.py; composition dễ hàm ý sở hữu độc quyền | Chỉ ra DiarizationResult ở diarization.py, sửa nullability/property và dùng association với multiplicity |
| Sơ đồ component có Export→io không phải import; mô tả preprocess có librosa | Loại phụ thuộc không tồn tại; ghi FFmpeg/soxr và module thực tế; bổ sung component frontend |
| Runtime Python tác giả bị đặt như container/dịch vụ độc lập ngoài backend | Tách cấp C4 logical container và Docker deployment; DiCoW là child process trong api service |
| C4 context coi local filesystem là hệ thống ngoài và cố định giao thức LLM HTTPS | Kho nội bộ ở L2; LLM là endpoint cấu hình HTTP/HTTPS, có HTTP-compatible và Claude adapter |
| Activity có cạnh M6→failed chung, không thể hiện lỗi được bắt | Phân biệt nhóm ValueError/RuntimeError/KeyError/TypeError của initial M6 với ngoại lệ không được bắt; lỗi ghi file vẫn có thể failed |
| State machine bắt đầu M1 cho mọi job; retry bị ghi chỉ cho pipeline | State chỉ có queued/running/complete/failed; kind=summary chỉ M6; retry giữ kind, nhận mọi failed; thêm recover running và regenerate từ failed có result |
| Sequence upload vẽ polling kết thúc trước worker; một số response đi Store→UI bỏ API | Dùng par cho xử lý nền và polling; response đi đúng lifeline HTTP; ghi UI tiếp tục poll khi còn chọn job |
| AskMeeting bị ghép chung vào M6/background pipeline | Tách sequence Q&A; BM25, source context, cache DB, kiểm revision trước/sau và 409/502 đúng code |
| DiCoW sequence đặt preprocess trong loop speaker và bridge trả TranscriptDocument | Preprocess một lần khi có speaker; loop target slicing/_forward/postprocess_text; bridge trả tuple, pipeline mới tạo document |
| Sơ đồ audio inference dùng output file như kênh event tiến độ | Ghi đúng stdout MEETING_DICOW_EVENT cho progress và JSON file cho kết quả |
| Mô tả summary dài dễ hàm ý LLM reduction hoặc retry mọi lỗi | Chunk giữ ID; ghép item bằng code, không gọi model reduce; tối đa hai lần chỉ khi sai JSON/ID, lỗi mạng/provider không tự retry ở vòng này |
| Quy tắc revision dễ bị hiểu là mọi edit làm summary stale hoặc PATCH bắt buộc revision | Review-only giữ summary đang current bằng cách tăng summary_revision; không hồi sinh stale summary; API PATCH cho phép thiếu revision, UI gửi revision |
| “Giữ 20 câu hỏi” bị hiểu là giới hạn lưu DB | Chỉ GET/history query LIMIT 20; DB không xóa dòng cũ theo giới hạn đó |
| Journey gán điểm cảm xúc không có dữ liệu đo | Bỏ hình journey khỏi bộ kỹ thuật, giữ workflow thật trong guide/use case/sequence |
| Một số mô tả đồng nhất CORS với auth, health với model readiness hoặc YAML với cấu hình runtime | Ghi đúng không auth/ownership, CORS hai local origins; health chỉ cấu hình; .env có thể override YAML |
| Sơ đồ nghiên cứu/product proposal có login/workspace/cancel/backup/CD | Giữ bản lịch sử, tách rõ đề xuất khỏi 17 hình triển khai; không vẽ chức năng đó như đã có |

## Replacement and Merge Map

Mỗi dòng xác định cách thay thế các diagram block của tệp cũ. Bản byte gốc nằm trong [archive](archive/architecture-before-standardization.tar.gz); các tệp cũ chỉ được rút khỏi cây hoạt động sau khi nguồn thay thế render thành công.

| Tệp cũ | Số hình | Xử lý / vị trí mới |
|---|---:|---|
| system-overview.md | 2 | Gộp mức hệ thống vào 03/04; nhánh engine vào 11 |
| requirements/use-cases.md | 1 | Thay bằng UML chuẩn 01 |
| requirements/activity-meeting-processing.md | 1 | Thay bằng UML chuẩn 02 |
| requirements/user-journey.md | 1 | Bỏ điểm cảm xúc không đo; workflow giữ ở guide, 01/07/15 |
| c4/system-context.md | 1 | Chuẩn hóa mức context 03 |
| c4/containers.md | 1 | Chuẩn hóa cấp container 04, tách deployment 12 |
| c4/components-backend.md | 1 | Gộp cùng module component thành 05 |
| uml/component-modules.md | 1 | Gộp 05; thêm frontend 17 |
| data-flow/dfd-level-0.md | 1 | Phạm vi ngoài dùng 03; không giữ thêm DFD context trùng |
| data-flow/dfd-level-1.md | 1 | Thay bằng DFD 06; review/Q&A ở các sequence riêng |
| uml/sequence-upload-processing.md | 1 | Sửa thành 07 |
| uml/sequence-summarization-qa.md | 4 | Tách 08/09; result/evidence tại 07/15 và schema guide |
| uml/sequence-asr-diarization.md | 2 | Chi tiết default vào 16; baseline ở 11/guide |
| uml/sequence-error-recovery.md | 1 | Gộp state 14 và error contract trong api-reference |
| uml/sequence-access-model.md | 2 | Không giữ OAuth đề xuất như sơ đồ triển khai; access model ghi trong api-reference/architecture-review |
| uml/class-diagram.md | 1 | Sửa thành 13 |
| uml/state-job-lifecycle.md | 1 | Sửa thành 14 |
| database/erd.md | 1 | Sửa thành 10 |
| database/schema.md | 1 | DDL/columns vào database-schema; hình trùng lược bỏ |
| ai-pipeline/end-to-end.md | 1 | Gộp pipeline 11, bỏ Q&A khỏi worker stages |
| ai-pipeline/audio-inference.md | 1 | Chi tiết runtime vào 16 và 12 |
| deployment/deployment-architecture.md | 2 | Hình Compose thành 12; dev topology ghi bằng lời |
| diagrams/mermaid/system-overview.mmd | 1 | Gộp 03/04/05 |
| diagrams/mermaid/e2e-ai.mmd | 1 | Gộp 11 |
| diagrams/mermaid/job-state.mmd | 1 | Gộp 14 |

Các tài liệu hướng dẫn/đánh giá/Q&A tiếng Việt hữu ích được biên tập thành vietnamese-guide.md, architecture-review-vi.md, defense-questions-vi.md; đánh giá tiếng Anh trùng được gộp vào bài đánh giá. README và validation notes cũ được thay bằng README/catalog/audit và các bằng chứng máy đọc được. Không giữ tài liệu hoạt động hai tên mô tả cùng nội dung.

## Validation Evidence

- Render: [kết quả từng SVG/PNG](render-validation.json), có exit code, hash source và hash artifact. Chỉ phiên bản khớp hash được tính là đạt.
- Kiểm schema thực: JobStore tạo DB tạm, PRAGMA xác nhận 6 bảng, WAL, declared types/PK và UNIQUE(job_id, request_key); ERD được so từng cột. API app tạo với start_worker=False, trích 14 route và OpenAPI. [Bằng chứng](validation/implementation-checks.json).
- Hành vi phần mềm: chạy lại 9 tệp test có sẵn, **59 passed**, không skipped; một cảnh báo deprecation của dependency TestClient. [Log](validation/behavior-tests.txt). Các test provider/inference dùng mock ở chỗ tương ứng; không coi là test model thật.
- Gói tài liệu: **361 phép kiểm đạt, 337 tham chiếu nội bộ hợp lệ**, bao gồm số thứ tự, basename, title, source/export hash, source references, SVG XML/PNG header và link. Hash của **157 tệp ứng dụng/cấu hình có sẵn** giữ nguyên so với trước audit. [Kết quả](validation/package-validation.json).
- Bố cục: kiểm text trong SVG viewBox và không dùng HTML foreignObject; review ảnh từng hình và chỉnh layout sau lần render đầu. [Máy kiểm](validation/svg-layout.json), [review thủ công](validation/manual-review.md).

Lỗi cú pháp phát sinh trong lúc soạn sequence (dấu chấm phẩy) và deployment (tên execution environment) đã được sửa trước bản cuối; không che giấu bằng cách tính hình lỗi là đã xác nhận. Các nguồn/export cũ chỉ được thu gọn sau khi đủ bản thay thế đạt render.

## Unverified or Historical Material

Không chạy lại Docker CPU/GPU, inference DiariZen/DiCoW/PhoWhisper/ECAPA thật, provider LLM thật, notebook Colab hoặc UI E2E trong đợt audit. Không kiểm độc lập thuật toán FDDT/STNO bên trong upstream, chất lượng semantic, độ đúng WER/DER hay khả năng chịu tải. Sơ đồ adapter/deployment mô tả source/config, không tuyên bố các hệ đó đã vận hành thành công lần này.

Hai canvas Excalidraw và flowchart trong khảo sát LLM là tài liệu lịch sử/đề xuất, không được tính là sơ đồ đã chuẩn hóa hoặc vừa validate. Link chia sẻ Excalidraw ngoài repository không được mở/xác nhận lại. Bài báo PDF lưu trong docs là tài liệu tham khảo nghiên cứu, không dùng thay source để suy ra chức năng ứng dụng.

## Submission Readiness

Bộ **tài liệu mô tả kiến trúc triển khai hiện tại** sẵn sàng dùng cho chương thiết kế, báo cáo và phần trình bày kiến trúc, kèm các giới hạn nêu trên. Dùng SVG/PNG từ catalog; với sơ đồ sequence dài, nên phóng to từng phần trên slide và dùng bản đầy đủ trong phụ lục.

Điều này không có nghĩa đồ án đã qua nghiệm thu chất lượng nhận dạng/semantic hay ứng dụng sẵn sàng production. Những kết luận về chất lượng model cần dữ liệu và bằng chứng nghiệm thu riêng. Không có sơ đồ cuối nào mô tả OAuth/workspace/cancel/backup như chức năng đã triển khai.
