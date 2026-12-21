# CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI

## 1.1. Lý do chọn đề tài

- Trình bày khó khăn khi nghe lại và ghi biên bản cuộc họp tiếng Việt nhiều người tham gia.
- Làm rõ nhu cầu biết ai nói, nói vào thời điểm nào và đoạn nào cần kiểm tra lại.
- Nêu vai trò hỗ trợ của tóm tắt và trích xuất việc cần làm; người dùng vẫn soát lại kết quả.

## 1.2. Mục tiêu đề tài

- Xây dựng hệ thống phiên âm ghi âm cuộc họp tiếng Việt, gắn nhãn người nói và mốc thời gian.
- Thiết kế cơ chế đánh dấu các lượt nói cần soát, kèm lý do; đây là nội dung đóng góp riêng cần giữ trong báo cáo.
- Xây dựng website hỗ trợ tải tệp, theo dõi xử lý, nghe lại, sửa nội dung và xuất kết quả.
- Mở rộng chức năng tạo tóm tắt, quyết định và việc cần làm bằng mô hình ngôn ngữ lớn (LLM).
- Đánh giá nhận dạng và cơ chế chọn đoạn cần soát trên dữ liệu có tham chiếu.

## 1.3. Đối tượng và phạm vi

- Đối tượng: bản ghi cuộc họp tiếng Việt nhiều người nói; xử lý sau khi có tệp ghi âm.
- Phạm vi nghiên cứu dự kiến: 2–6 người nói, khoảng 3–30 phút; WAV, MP3, M4A; chuẩn hóa về mono 16 kHz.
- Không đặt mục tiêu xử lý trực tiếp thời gian thực, nhận diện danh tính thật, huấn luyện lại mô hình hoặc quản lý tài khoản nhiều người dùng.
- Giải thích rằng 30 phút là phạm vi đề tài và mốc cấu hình cảnh báo; không mô tả như giới hạn upload bắt buộc đã được API thực thi.

## 1.4. Phương pháp và câu hỏi nghiên cứu

- RQ1: Chất lượng phân người nói và phiên âm thay đổi thế nào khi tăng nhiễu và chồng lấn? Dùng DER, WER, cpWER.
- RQ2: Lỗi phân người nói ảnh hưởng bao nhiêu đến kết quả phiên âm? So sánh cpWER khi dùng nhãn người nói tham chiếu và nhãn dự đoán trên cấu hình baseline phù hợp.
- RQ3: Kết hợp tín hiệu ASR và diarization có giúp chọn đúng đoạn cần soát hơn chỉ dùng tín hiệu ASR? Dùng Precision, Recall, F1 và đường rủi ro theo tỷ lệ soát.
- Nêu phương pháp dùng mô hình pretrained, thiết kế heuristic, xây dựng ứng dụng và thực nghiệm đối chứng.

## 1.5. Cấu trúc báo cáo

- Chương 1: Tổng quan. Chương 2: Cơ sở lý thuyết và công nghệ. Chương 3: Phân tích và thiết kế. Chương 4: Triển khai và đánh giá. Chương 5: Kết luận và hướng phát triển.

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ

## 2.1. Phân đoạn và phân người nói

- Giải thích bài toán “ai nói khi nào”, nhãn SPEAKER_XX, lượt nói và chồng lấn; phân biệt với nhận diện danh tính thật.
- Trình bày ngắn VAD, embedding và clustering để hiểu baseline; giới thiệu DiariZen dùng trong cấu hình hiện tại.

## 2.2. Nhận dạng tiếng nói tiếng Việt

- Giới thiệu ASR, Whisper/PhoWhisper và ảnh hưởng của nhiễu, chồng lấn, tiếng Anh xen kẽ.
- Giới thiệu DiCoW và việc điều kiện hóa theo người nói ở mức ý tưởng; dành chi tiết nội bộ mô hình cho phụ lục nếu cần.
- Ghi rõ thay đổi so với đặc tả ban đầu: hệ mặc định hiện là DiariZen + DiCoW; ECAPA/Pyannote + PhoWhisper được giữ làm baseline, không tự ý đổi hệ chính thành baseline trong hình.

## 2.3. Độ tin cậy và chọn đoạn cần soát

- Giới thiệu các nhóm tín hiệu: xác suất ASR khi có, nghi lặp, tỷ lệ chồng lấn, độ phân biệt người nói khi có và thời lượng.
- Mô tả tính điểm từ tín hiệu khả dụng và chọn theo ngân sách thời lượng; tín hiệu thiếu không được coi là giá trị 0.
- Cấu hình hiện tại đặt tỷ lệ soát mục tiêu 20% tổng thời lượng các lượt nói, có thể vượt mục tiêu khi bắt buộc gắn cờ đoạn nghi lặp hoặc ảo giác.
- Giải thích điểm heuristic không phải xác suất đúng đã được hiệu chỉnh. DiCoW thiếu một số tín hiệu so với baseline; RQ3 phải báo cáo riêng và kiểm chứng bằng dữ liệu.

## 2.4. Tóm tắt và trích xuất việc cần làm

- Trình bày đầu vào là transcript, đầu ra có cấu trúc gồm ý chính, quyết định, việc cần làm và mã lượt nói nguồn.
- Giải thích kiểm tra mã nguồn chỉ bảo đảm tham chiếu tồn tại; cần người đánh giá mức độ đúng về nghĩa.

## 2.5. Thước đo và công nghệ sử dụng

- Giải thích DER, WER, cpWER, Precision/Recall/F1 và RTF; nêu đơn vị, chiều tốt/xấu và cách dùng khi viết kết quả.
- Giới thiệu vai trò của Python, FastAPI, Next.js, SQLite và kho tệp; chỉ giải thích công nghệ có liên quan tới quyết định thiết kế.
- Bổ sung trích dẫn IEEE từ tài liệu gốc cho thuật toán, mô hình và thước đo khi viết hoàn chỉnh.

# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Bài toán, tác nhân và ranh giới hệ thống

- Người sử dụng: tải ghi âm, soát sửa và lấy biên bản. Người thực hiện nghiên cứu: chuẩn bị dữ liệu và chạy đánh giá bằng công cụ CLI.
- Hai tác nhân mô tả vai trò công việc, không có nghĩa ứng dụng đã triển khai phân quyền tài khoản.
- Luồng website và luồng nghiên cứu cùng sử dụng các chức năng pipeline; các thí nghiệm không bắt buộc có màn hình web.

## 3.2. Yêu cầu hệ thống

### 3.2.1. Yêu cầu chức năng

Bảng 3.1. Nhóm yêu cầu cốt lõi và truy vết về đặc tả đăng ký

| Nhóm | Nội dung cần đáp ứng | Đặc tả gốc | Ca sử dụng |
|---|---|---|---|
| YC01 | Nhận tệp; chuẩn hóa; theo dõi xử lý | FR-01, FR-09 | UC01 |
| YC02 | Phân người nói; phiên âm; gắn thời gian | FR-02, FR-03, FR-06 | UC01, UC02 |
| YC03 | Tính độ tin cậy; đánh dấu kèm lý do | FR-04, FR-05 | UC01, UC02 |
| YC04 | Nghe, xem và sửa; có thể đổi tên người nói | FR-10, FR-12 | UC02 |
| YC05 | Tóm tắt; trích xuất việc cần làm (mở rộng) | FR-11 | UC03 |
| YC06 | Xuất transcript và biên bản | FR-06, FR-13 | UC04 |
| YC07 | Chuẩn bị hội thoại mô phỏng có tham chiếu | FR-08 | UC05 |
| YC08 | Đánh giá nhận dạng và chọn đoạn cần soát | FR-07, RQ1–RQ3 | UC06 |

- Các ID YC là nhóm trình bày trong báo cáo; không thay thế định nghĩa FR trong đặc tả gốc. Theo mô tả đăng ký cập nhật, chức năng LLM được trình bày là phần mở rộng; hệ thống chính tập trung vào phân người nói, phiên âm và đánh dấu đoạn cần soát.
- Hỏi đáp theo cuộc họp, sửa tự động bằng LLM và so sánh backend trên web là phần mở rộng; không đưa vào bộ ca sử dụng cốt lõi.

### 3.2.2. Yêu cầu phi chức năng

- Hiệu năng: trình bày RTF ≤ 2 và bộ nhớ GPU ≤ 15 GB trên T4 là mục tiêu từ đặc tả; bổ sung cấu hình máy và số đo thực tế ở Chương 4.
- Lưu trữ: giữ transcript gốc riêng với bản sửa, có trạng thái công việc và thông báo lỗi.
- Nhất quán: phát hiện bản sửa dựa trên phiên bản cũ; biên bản có thể trở nên lỗi thời khi nội dung nguồn thay đổi.
- Khả năng tái lập: lưu cấu hình, phiên bản mô hình, nguồn dữ liệu và kết quả trung gian; đánh giá trên tập kiểm tra tách khỏi tập hiệu chỉnh.
- Khả năng sử dụng: đọc được người nói, thời gian, đoạn bị đánh dấu và lý do; có thể nghe lại trước khi sửa.

## 3.3. Mô hình ca sử dụng

Hình 3.1 xác định sáu ca sử dụng chính và hai vai trò con người. Các xử lý phân người nói, ASR và tính độ tin cậy nằm bên trong UC01, không phải thao tác người dùng phải gọi riêng.

![Hình 3.1. Biểu đồ ca sử dụng tổng quát](diagrams/01-use-case.png)

### 3.3.1. UC01 — Tải ghi âm và theo dõi xử lý

- Mục tiêu, tác nhân: người sử dụng gửi một tệp để nhận transcript có người nói, thời gian và cờ cần soát.
- Tiền điều kiện: backend và môi trường nhận dạng đã được chuẩn bị.
- Luồng chính: chọn tệp → kiểm tra upload → tạo phiên chờ → xử lý nền → cập nhật tiến trình → mở kết quả.
- Ngoại lệ: sai định dạng, tệp rỗng, quá 200 MiB; tệp âm thanh hỏng hoặc inference lỗi. Nêu rõ kiểm tra nội dung âm thanh thực hiện trong xử lý, không chỉ dựa vào đuôi tệp.
- Hậu điều kiện: có kết quả để soát hoặc trạng thái lỗi có thể xem và thử lại khi phù hợp.

### 3.3.2. UC02 — Xem, nghe và soát sửa bản chép lời

- Tiền điều kiện: phiên có kết quả nhận dạng.
- Luồng chính: mở transcript → chọn đoạn cần soát → nghe lại → sửa văn bản/nhãn người nói hoặc xác nhận đã soát → lưu.
- Ngoại lệ: phiên bản gửi lên đã cũ; yêu cầu tải lại trước khi tiếp tục sửa. Giao diện gửi phiên bản dù trường này là tùy chọn ở API.
- Hậu điều kiện: bản sửa được lưu riêng; nội dung mới hiển thị và được dùng khi xuất/tạo lại biên bản.

### 3.3.3. UC03 — Tạo tóm tắt và việc cần làm

- Tiền điều kiện: có transcript; LLM đã bật và cấu hình hợp lệ; phiên không đang được xử lý.
- Luồng chính: yêu cầu tạo biên bản → đưa công việc vào hàng chờ → đọc transcript đã sửa → gọi LLM → kiểm tra cấu trúc và mã lượt nguồn → lưu kết quả.
- Ngoại lệ: LLM không khả dụng, cấu trúc sai hoặc nguồn không hợp lệ; báo lỗi và giữ transcript để tiếp tục soát/xuất.
- Hậu điều kiện: biên bản lưu kèm phiên bản transcript nguồn. Nếu nội dung tiếp tục thay đổi, người dùng cần tạo lại.
- Tóm tắt ban đầu cũng có thể chạy tự động cuối pipeline khi LLM được bật; hình tuần tự riêng tập trung vào thao tác chủ động tạo lại.

### 3.3.4. UC04 — Xuất kết quả

- Tiền điều kiện: có kết quả nhận dạng.
- Luồng chính: chọn định dạng → hệ thống đọc bản đã sửa → trả tệp Markdown, SRT hoặc PDF.
- SRT phục vụ phụ đề theo thời gian; Markdown/PDF phục vụ đọc transcript và biên bản. Không đồng nhất nội dung của ba định dạng.
- Nếu tóm tắt lỗi thời, Markdown/PDF có cảnh báo và không trình bày tóm tắt cũ như kết quả hiện hành. Không cần thêm sequence riêng cho luồng ba bước này.

### 3.3.5. UC05 — Chuẩn bị dữ liệu đánh giá

- Tác nhân: người thực hiện nghiên cứu. Tiền điều kiện: có clip hoặc bản ghi được phép sử dụng và thông tin nguồn.
- Luồng chính: chuẩn bị lời/nhãn người nói tham chiếu → tạo các điều kiện mô phỏng → kiểm tra âm thanh và nhãn → tách tập hiệu chỉnh/kiểm tra.
- Hậu điều kiện: dữ liệu có nguồn gốc, cấu hình và trạng thái nhãn rõ ràng; không dùng nhãn tự động chưa soát như nhãn chuẩn đã xác nhận.

### 3.3.6. UC06 — Đánh giá hệ thống

- Tiền điều kiện: có kết quả dự đoán và bộ tham chiếu tương ứng.
- Luồng chính: chạy cấu hình cần so sánh → chấm nhận dạng/phân người nói → đánh giá chọn đoạn cần soát → tổng hợp bảng theo RQ1–RQ3.
- Hậu điều kiện: có bảng đo kèm dữ liệu, cấu hình, phạm vi và hạn chế; không suy luận chất lượng từ việc demo chạy thành công.

## 3.4. Quy trình nghiệp vụ

Hình 3.2 mô tả hành trình người sử dụng. Các bước bên trong mô hình nhận dạng và danh sách lỗi chi tiết đã được tách khỏi hình để giữ luồng chính dễ đọc.

![Hình 3.2. Biểu đồ hoạt động của quy trình sử dụng](diagrams/02-activity.png)

- Sau lỗi nhận dạng, người dùng có thể xem lỗi và thử lại; đường phục hồi chi tiết nằm trong đặc tả UC01.
- Tạo biên bản cần LLM và là nhánh lựa chọn. Transcript vẫn hữu ích khi chưa cấu hình LLM hoặc khi tóm tắt thất bại.

## 3.5. Kiến trúc tổng thể

Hình 3.3 thể hiện các thành phần ứng dụng và nơi lưu dữ liệu. Đây là góc nhìn kiến trúc logic, không mô tả mỗi khối như một container triển khai riêng.

![Hình 3.3. Kiến trúc tổng thể của ứng dụng](diagrams/03-components.png)

- Next.js: nhận thao tác, hiển thị tiến trình, transcript và biên bản.
- FastAPI: nhận tệp, cung cấp trạng thái/kết quả, lưu chỉnh sửa và xuất tệp.
- JobWorker và pipeline: xử lý công việc nền tuần tự. Worker là thread trong backend, lấy công việc từ SQLite; không có dịch vụ hàng đợi độc lập.
- SQLite: metadata, trạng thái, phiên bản và bản sửa. Kho tệp: audio, transcript và artifact gốc.
- LLM: dịch vụ bên ngoài được gọi khi tạo biên bản và đã cấu hình. Công cụ nghiên cứu CLI gọi lại pipeline, không cần đi qua giao diện web.

## 3.6. Mô hình lớp phân tích

Hình 3.4 tổ chức các đối tượng nghiệp vụ, không sao chép toàn bộ lớp Python hoặc mô hình hóa thành bảng SQL.

![Hình 3.4. Mô hình lớp ở mức phân tích](diagrams/04-domain.png)

- Một phiên có thể chưa có bản chép lời nếu đang chờ hoặc lỗi. Một bản chép lời gồm các lượt nói, và có thể chưa có biên bản.
- Mỗi lượt nói có nhãn người nói, nội dung, mốc thời gian, điểm và lý do cần soát. Một biên bản có thể không trích được việc cần làm.
- Người phụ trách và thời hạn có thể thiếu; không tự suy diễn khi transcript không nêu. Mỗi công việc giữ mã lượt nguồn để kiểm tra.
- Ánh xạ khi triển khai: phiên xử lý tương ứng metadata trong JobStore; bản chép lời/lượt nói tương ứng TranscriptDocument, MeetingMinutes và Turn; biên bản/công việc được lưu thành cấu trúc JSON.

## 3.7. Thiết kế tương tác

### 3.7.1. Tải và xử lý ghi âm

Hình 3.5 phân biệt nhận tệp qua API với xử lý nền. Giao diện hỏi trạng thái trong khi worker xử lý; không chờ toàn bộ inference trong một yêu cầu upload.

![Hình 3.5. Biểu đồ tuần tự tải và xử lý ghi âm](diagrams/05-sequence-processing.png)

- “Kho dữ liệu” trong các sequence gom SQLite và kho tệp ở mức tương tác; cách tách vật lý đã thể hiện ở Hình 3.3.
- Hình mô tả luồng thành công. Lỗi upload/inference và thử lại đã được liệt kê trong UC01. Lời gọi tóm tắt ban đầu chỉ là bước tùy cấu hình.

### 3.7.2. Soát sửa bản chép lời

Hình 3.6 tập trung vào việc lưu bản sửa và kiểm tra phiên bản; không ghép thêm quá trình gọi LLM hoặc xuất file.

![Hình 3.6. Biểu đồ tuần tự soát sửa bản chép lời](diagrams/06-sequence-review.png)

- Giữ transcript gốc và bản sửa riêng. Thay đổi nội dung có thể làm biên bản cũ lỗi thời; thao tác chỉ xác nhận đã soát được phân biệt với thay đổi nội dung.

### 3.7.3. Tạo hoặc tạo lại biên bản

Hình 3.7 mô tả luồng thành công khi LLM đã được cấu hình. Worker đọc bản chép lời đã sửa để tạo kết quả và lưu phiên bản nguồn.

![Hình 3.7. Biểu đồ tuần tự tạo lại biên bản](diagrams/07-sequence-summary.png)

- Lỗi mạng, kết quả sai cấu trúc hoặc mã lượt không hợp lệ được mô tả ở UC03, không mở thêm nhiều nhánh trong hình.
- Nếu transcript thay đổi trong thời gian tóm tắt, phiên bản nguồn giúp phát hiện biên bản cần cập nhật.

## 3.8. Thiết kế dữ liệu

Hình 3.8 chỉ thể hiện bốn bảng phục vụ luồng chính và các cột cần giải thích. Các đường liên kết diễn tả quan hệ do ứng dụng quản lý; DDL hiện tại không khai báo FOREIGN KEY.

![Hình 3.8. Mô hình dữ liệu lưu trữ phục vụ luồng chính](diagrams/08-data.png)

- jobs: định danh phiên, đường dẫn audio, trạng thái, tiến độ, phiên bản và tóm tắt. Các cột metadata như tiêu đề, thời lượng và thời điểm xử lý sẽ liệt kê trong bảng từ điển dữ liệu khi viết đầy đủ.
- edits: văn bản sửa và trạng thái đã soát theo khóa ghép (job_id, turn_id).
- speakers: tên hiển thị do người dùng đặt theo khóa ghép (job_id, speaker).
- speaker_assignments: gán lại người nói cho lượt, khóa ghép (job_id, turn_id).
- Hai bảng phụ vẫn tồn tại trong triển khai: edit_events lưu lịch sử chỉnh sửa; ask_answers lưu kết quả hỏi đáp mở rộng. Không vẽ vào hình chính để tránh kéo rộng phạm vi.
- Transcript gốc, các lượt nói và RTTM nằm trong kho tệp. turn_id trong bảng sửa tham chiếu lượt trong JSON; không có bảng turns hoặc bảng artifacts trong SQLite.

## 3.9. Các quy tắc xử lý và trạng thái

Bảng 3.2. Trạng thái công việc và chuyển trạng thái chính

| Trạng thái | Ý nghĩa | Chuyển tiếp chính |
|---|---|---|
| queued | Đã tiếp nhận, đang chờ | running khi worker nhận việc |
| running | Đang thực hiện công việc | complete hoặc failed |
| complete | Công việc đã kết thúc thành công | queued khi yêu cầu tạo lại tóm tắt |
| failed | Công việc thất bại, có thông báo lỗi | queued khi thử lại hợp lệ |

- stage mô tả bước đang chạy, khác với status của công việc. Khi khởi động lại worker, công việc running được đưa về queued.
- complete không tự chứng minh chất lượng nhận dạng hoặc mọi chức năng LLM đã thành công. Tóm tắt ban đầu có thể có lỗi riêng trong khi transcript đã được lưu.
- Các điểm tin cậy là tín hiệu ưu tiên soát; không tự xóa hoặc tự thay thế văn bản gốc chỉ vì điểm thấp.

## 3.10. Định hướng thiết kế giao diện

- Màn hình danh sách/tải ghi âm: chọn tệp, danh sách phiên, trạng thái và lỗi. Khi viết hoàn chỉnh, chèn ảnh giao diện thật của ứng dụng.
- Màn hình transcript: phát audio, mốc thời gian, nhãn người nói, đoạn cần soát, lý do, sửa và lưu.
- Khu vực biên bản: tóm tắt, quyết định, việc cần làm, nguồn tham chiếu và thao tác tạo lại/xuất tệp.
- Chưa thêm wireframe hoặc sơ đồ điều hướng riêng ở giai đoạn outline; ba nhóm giao diện trên đủ để xác định phạm vi triển khai.

# CHƯƠNG 4. TRIỂN KHAI VÀ ĐÁNH GIÁ

## 4.1. Môi trường và tổ chức triển khai

- Điền phần cứng, hệ điều hành, phiên bản thư viện, cấu hình chạy và model revision thực tế; không ghi cấu hình mục tiêu như cấu hình đã đo.
- Mô tả chạy web/API local và triển khai bằng Compose ở mức cần để tái lập demo; runtime DiCoW là chi tiết triển khai của pipeline.

## 4.2. Triển khai các khối chức năng

Bảng 4.1. Nội dung cần trình bày cho từng khối

| Khối | Nội dung cần viết | Nguồn triển khai |
|---|---|---|
| M1 | Chuẩn hóa âm thanh mono 16 kHz | preprocess.py |
| M2–M3 | Phân người nói và phiên âm; hệ mặc định và baseline | pipeline.py, dicow.py, diarization.py, asr.py |
| M4 | Gộp lượt nói và chuẩn hóa | postprocess.py |
| M5 | Tính độ tin cậy, lý do và ngân sách soát | confidence.py |
| M6 | Tóm tắt và trích việc cần làm | summarize.py |
| Website/API | Tải, theo dõi, soát sửa, tạo lại và xuất | api.py, jobs.py, export.py, web/ |
| Công cụ nghiên cứu | Chuẩn bị dữ liệu và tính các thước đo | data_gen/, evaluation/, cli.py |

## 4.3. Thiết kế thực nghiệm

- Mô tả bộ dữ liệu, quyền sử dụng, cách tạo nhãn, các tập hiệu chỉnh/kiểm tra và giới hạn tính đại diện.
- RQ1: ma trận 9 điều kiện gồm chồng lấn 0/15/30% kết hợp sạch, SNR 15 dB và SNR 5 dB; nêu rõ DER theo hai quy ước chấm trong đặc tả.
- RQ2: giữ cùng cấu hình ASR, so sánh nhãn người nói dự đoán với oracle; diễn giải chênh lệch cpWER và giới hạn suy luận.
- RQ3: so sánh chọn ngẫu nhiên, chỉ tín hiệu ASR, bỏ tín hiệu diarization và đầy đủ; giữ ngân sách soát tương đương, báo cáo tỷ lệ soát thực tế.
- Phân biệt kết quả baseline và DiCoW vì tín hiệu khả dụng khác nhau. Không gộp điểm confidence của hai hệ thành cùng một thang đã hiệu chỉnh.

## 4.4. Kiểm thử chức năng

Bảng 4.2. Kịch bản kiểm thử cần có bằng chứng khi hoàn thiện báo cáo

| Ca | Kịch bản kiểm chứng | Kết quả mong đợi |
|---|---|---|
| UC01 | Tệp hợp lệ; rỗng; sai đuôi; quá giới hạn; inference lỗi | Nhận hoặc báo lỗi đúng; trạng thái theo dõi được |
| UC02 | Sửa, tải lại; đánh dấu đã soát; sửa từ phiên bản cũ | Bản sửa giữ được; phát hiện xung đột |
| UC03 | Tạo lại sau sửa; LLM lỗi; nguồn tham chiếu sai | Dùng bản sửa; lỗi rõ; giữ transcript |
| UC04 | Xuất các định dạng sau sửa; biên bản lỗi thời | Nội dung xuất đúng; cảnh báo phù hợp |
| UC05 | Dữ liệu và nhãn qua kiểm tra | Có provenance, tách tập và nhãn hợp lệ |
| UC06 | Chấm trên ví dụ có đáp án biết trước | Thước đo và bảng tổng hợp đúng quy ước |

## 4.5. Trình bày và phân tích kết quả

- Dành vị trí cho bảng DER/WER/cpWER theo điều kiện, bảng ablation RQ3, đồ thị rủi ro theo tỷ lệ soát và bảng RTF/bộ nhớ nếu đã đo.
- Bổ sung ảnh demo và ví dụ trước/sau soát sửa; kiểm tra các ý tóm tắt với đoạn nguồn.
- Chỉ điền số liệu có artifact và cấu hình đối chiếu. Các biểu đồ kết quả sẽ được tạo từ dữ liệu thực nghiệm, không nằm trong tám sơ đồ thiết kế của outline này.
- Thảo luận lỗi, hạn chế dữ liệu, tín hiệu thiếu và sự khác biệt giữa test có mock với inference/provider thật.

# CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết quả đạt được

- Khi viết hoàn chỉnh: đối chiếu từng mục tiêu ở 1.2 và yêu cầu ở 3.2 với bằng chứng triển khai, demo và đánh giá.

## 5.2. Hạn chế

- Trình bày hạn chế chất lượng nhận dạng, overlap, dữ liệu tiếng Việt, hiệu chỉnh độ tin cậy và kiểm chứng nội dung LLM dựa trên kết quả thực tế.

## 5.3. Hướng phát triển

- Chọn các hướng phù hợp với hạn chế đã đo: cải thiện dữ liệu, hiệu chỉnh heuristic, tối ưu inference và nâng khả năng kiểm tra biên bản.
- Realtime, nhiều tài khoản và nhận diện danh tính chỉ nêu như khả năng phát triển khi có nhu cầu; không mô tả như chức năng hiện có.

# TÀI LIỆU THAM KHẢO

- Khi viết hoàn chỉnh, lập danh mục IEEE theo thứ tự trích dẫn. Bổ sung đủ tác giả, tên công trình, nơi công bố, năm và URL/DOI đã kiểm tra.
- Nhóm nguồn cần tra cứu: bài báo DiCoW đã lưu trong docs/2501.00114v1.pdf; tài liệu gốc của Whisper/PhoWhisper, DiariZen/ECAPA; định nghĩa các thước đo; tài liệu công nghệ sử dụng.
- Đây là vị trí chuẩn bị danh mục, chưa phải danh sách trích dẫn hoàn chỉnh. Tám sơ đồ thiết kế do tác giả báo cáo xây dựng từ yêu cầu và mã nguồn của đề tài.

# PHỤ LỤC

- Phụ lục A: cấu hình, hướng dẫn chạy demo và danh sách API cần thiết.
- Phụ lục B: từ điển dữ liệu đầy đủ và ví dụ transcript/biên bản có nguồn tham chiếu.
- Phụ lục C: bộ ca kiểm thử, bảng kết quả chi tiết và thông tin nguồn dữ liệu.
- Chỉ chọn minh chứng hỗ trợ nội dung chính; theo mẫu hướng dẫn, phụ lục tối đa 30 trang khi hoàn thiện.
