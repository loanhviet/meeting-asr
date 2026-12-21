# Manual Diagram Review

Đã xem ảnh render cho cả 17 hình theo nhóm và mở lại những hình đổi bố cục/cấu hình. Đối chiếu thủ công với source implementation và giải thích trong views. Đây là review tài liệu, không phải nghiệm thu model hoặc xác nhận bởi hội đồng/giảng viên.

Đã phát hiện và sửa: C4 native đè chữ/thiếu title, DFD quá rộng, component/deployment quá ngang, caption loop dài, nhãn HTML trong SVG và browser loopback đặt ngoài host. Sau đó render lại; kiểm viewport/XML/PNG được ghi ở svg-layout.json và package-validation.json.

| Số | Kết quả quan sát | Hash nguồn đã review |
|---:|---|---|
| 01 | Actor và use case nằm đúng system boundary; không dùng association để chỉ thứ tự. | `ed1ac485f5cb6e51952dc0cdddfdeb2067cd8995dbad91f78977a10954ac9814` |
| 02 | Partition API/worker/browser, nhánh lỗi và merge đọc được; hình dài cần một trang riêng. | `7bd0cce416a666e8989ba2f3315f3115664305076e9f15e60ee39ce5e718b054` |
| 03 | Hai person, một system, hai external system; title và giao thức đã rõ; bỏ bố cục C4 đè nhãn. | `6552e8ef1353b4c4747340ba193799b981f136cfd530237e28ab79ae7a991673` |
| 04 | System boundary, ứng dụng và data store rõ; backend thread/subprocess không bị vẽ thành Docker service. | `e9e35f244f883f0504d867c8add64c7e46ec593d17ade5cf3da6f300663fb69c` |
| 05 | Đổi bố cục đứng để giảm độ rộng; API, worker, store, pipeline và các nhánh đọc được. | `69df8dc480de50bb3823eaff48447857493c5618af899f6119c093defd292922` |
| 06 | Thu phạm vi về pipeline ban đầu; đổi bố cục đứng; từng cạnh có tên dữ liệu, không có cạnh control-flow. | `4aa8f30b7fd2c9813523d367d973c8fce3050df2ea90688961bb6aa6ed4831fb` |
| 07 | Có par worker/polling và response qua API; hiển thị progress callback qua worker. | `145109fb427b67368b570eca24d315bc38967931bfa6fed5873a75c9b97c2575` |
| 08 | Tách summary-only, cache/chunk/repair; rút ngắn nhãn loop để không tràn; giải thích lỗi ban đầu khác regeneration. | `e15f31a48978e0e161965ac76211828d9555521d032a162506faf865d3e49112` |
| 09 | BM25, no-context, cached answer, kiểm revision hai lần và 409/502; rút ngắn loop caption. | `ed580523668ad199c00322ea6052dfd946c4b85a17ad554a6cf381ec8c69a2c8` |
| 10 | Đủ sáu bảng/cột/PK, không có bảng artifact hay FK SQL giả; cần mở toàn hình để đọc schema. | `fb940566678f1152d1c47070c90fe1f37f47ef17e56274765db055cf4993c156` |
| 11 | Hai engine và full audio/cuts phân biệt; là flowchart, không giả UML; hình dọc nên phóng to theo stage trên slide. | `8496848ab17d984dbac04ba8229321d7deea542543cc79a7927031e2040f6be3` |
| 12 | Browser local nằm trong developer host cùng Compose; web/api, runtime bên trong api, bind mounts và loopback rõ. | `ebac6489ddf47d226e1ad324778dcbe7a72ee5947ee84515320b06bdcae45d95` |
| 13 | Các class/property/nullability và multiplicity đọc được; inheritance Segment/Utterance đúng, không gán composition sai. | `8cddac370fd64a4ea716b7fbe74572a8caf51efb1df711375b0dd0690393a129` |
| 14 | Bốn status, retry giữ kind, recover running và regenerate từ failed/complete; stage không lẫn vào state. | `d00e2739cfe9b6de6bd5b0ea6a5e6b2211165a43baba6b8390900b571af8074b` |
| 15 | Alt xung đột/current và review-only/content change rõ; original artifact không bị ghi đè bởi edit. | `73d5076ebac6c2c2a48e6822a1c0861a422f68ba925942adca9dab45dbe9f54f` |
| 16 | Preprocess một lần, loop từng target, progress qua stdout và result qua file; return tuple đúng adapter. | `c0d792fcf744ec9d0a6c6785ff62360a3906a6ba8dd7bd74899a89564179119d` |
| 17 | Các module UI và client API đọc được; audio thuộc Player, export thuộc MeetingApp. | `5bc2e6c6030b46191d5f77ecfa07899517045b74191efee83a05e07c857adafd` |

Không phát hiện nhãn bị cắt hoặc đè nhau đến mức không đọc được ở các bản cuối đã xem. Các cạnh có thể giao nhau trong diagram dependency/DFD; không đồng nghĩa có node giao tiếp tại điểm giao. Không dùng kết quả này để khẳng định không còn mọi lỗi bố cục trong tất cả trình xem.

Các sơ đồ chi tiết có nhiều bước và không phù hợp thu nhỏ toàn bộ vào một slide. Dùng SVG và phóng lớn từng phần hoặc đưa vào phụ lục; bộ tổng quan dùng 01/03/04/05/12/17. Chưa mở trực tiếp Microsoft PowerPoint/Word trong môi trường này.
