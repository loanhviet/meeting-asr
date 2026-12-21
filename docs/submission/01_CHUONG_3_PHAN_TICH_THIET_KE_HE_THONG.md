# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Bài toán và phạm vi hệ thống

Hệ thống chuyển bản ghi cuộc họp tiếng Việt thành bản chép lời có nhãn người nói và mốc thời gian, đánh dấu các lượt nói cần kiểm tra, cho người dùng nghe lại, sửa và xuất kết quả. Kết quả gốc của mô hình luôn được giữ riêng với bản sửa để đối chiếu.

Đầu vào là tệp WAV, MP3 hoặc M4A của cuộc họp 2–6 người, dài khoảng 3–30 phút, được chuẩn hóa về mono 16 kHz. Hệ chính dùng DiariZen + DiCoW; hệ đối chứng dùng ECAPA-TDNN hoặc Pyannote kết hợp PhoWhisper. Tóm tắt và trích việc cần làm bằng LLM là phần mở rộng: transcript vẫn xem, sửa và xuất được khi tắt LLM. Nhãn SPEAKER_XX chỉ phân biệt các giọng trong một bản ghi; tên hiển thị do người dùng đặt.

Hệ thống có hai nhóm tác nhân: người sử dụng làm việc trên website, và người nghiên cứu chuẩn bị dữ liệu, chạy đánh giá bằng công cụ dòng lệnh. Bản demo không có tài khoản hay phân quyền.

## 3.2. Phân tích yêu cầu

### 3.2.1. Yêu cầu chức năng

Bảng 3.1. Yêu cầu chức năng của hệ thống

| ID | Yêu cầu | Điều kiện đáp ứng |
|---|---|---|
| YC01 | Tiếp nhận ghi âm và theo dõi xử lý | Nhận tệp hợp lệ; cấp mã phiên; hiển thị trạng thái, tiến trình hoặc lỗi |
| YC02 | Phân người nói và phiên âm | Kết quả có nội dung, nhãn người nói và thời gian từng lượt |
| YC03 | Đánh dấu đoạn cần soát | Có điểm tin cậy, cờ và lý do để ưu tiên nghe lại |
| YC04 | Nghe và soát sửa | Lưu nội dung sửa, trạng thái đã soát và người nói; giữ kết quả gốc |
| YC05 | Tạo tóm tắt và việc cần làm (mở rộng) | Khi bật LLM, sinh kết quả có mã lượt nguồn và phiên bản transcript tương ứng |
| YC06 | Xuất kết quả | Markdown, SRT và PDF phản ánh bản đã sửa |
| YC07 | Chuẩn bị dữ liệu nghiên cứu | Có dữ liệu, tham chiếu, nguồn gốc và cấu hình sinh dữ liệu |
| YC08 | Đánh giá hệ thống | Tính thước đo theo bộ tham chiếu, cấu hình và quy ước chấm xác định |

### 3.2.2. Yêu cầu phi chức năng

Bảng 3.2. Yêu cầu phi chức năng và cách kiểm chứng

| Nhóm | Yêu cầu thiết kế | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | RTF không quá 2; bộ nhớ GPU không quá 15 GB | Đo thời gian xử lý và bộ nhớ đỉnh trên phần cứng thử nghiệm (Mục 4.8) |
| Khả năng sử dụng | Đọc được người nói, thời gian, cờ và lý do; nghe lại trước khi sửa | Thực hiện kịch bản soát một đoạn và xuất bản sửa |
| Bền vững dữ liệu | Trạng thái và bản sửa được lưu; kết quả gốc tách riêng | Khởi động lại ứng dụng, đọc lại phiên |
| Nhất quán | Phát hiện cập nhật dựa trên phiên bản cũ; nhận biết tóm tắt lỗi thời | Gửi hai bản sửa cùng phiên bản; sửa transcript sau khi tạo tóm tắt |
| Tái lập | Ghi cấu hình, phiên bản mô hình, nguồn dữ liệu; tách tập hiệu chỉnh và tập kiểm tra | Đối chiếu manifest và kết quả chạy |
| Bảo trì | Cùng pipeline chạy được bằng CLI và qua API | Kiểm tra cùng hợp đồng dữ liệu ở pipeline, API và lớp xuất |

## 3.3. Mô hình ca sử dụng

Hình 3.1 thể hiện sáu ca sử dụng. Phân người nói, nhận dạng và tính độ tin cậy là các bước nội bộ của UC01, người dùng không gọi riêng. UC03 là phần mở rộng LLM; UC05 và UC06 thuộc công cụ nghiên cứu.

![Hình 3.1. Biểu đồ ca sử dụng tổng quát](diagrams/01-use-case.png)

### 3.3.1. UC01 — Tải ghi âm và theo dõi xử lý

Tác nhân: người sử dụng. Mục tiêu: nhận bản chép lời có người nói, thời gian và cờ cần soát.

- Bước 1: Người dùng chọn tệp; giao diện gửi tệp đến API.
- Bước 2: API kiểm tra định dạng và kích thước, lưu tệp, tạo phiên ở trạng thái queued và trả mã phiên.
- Bước 3: Worker chuyển phiên sang running và chạy tiền xử lý, phân người nói, phiên âm, gộp lượt, tính cờ cần soát.
- Bước 4: Giao diện theo dõi tiến trình; khi xong thì hiển thị transcript để soát.

Ngoại lệ: tệp sai định dạng, rỗng hoặc quá lớn bị từ chối ngay. Lỗi xảy ra sau khi đã tạo phiên (audio hỏng, lỗi suy luận) chuyển phiên sang failed kèm thông báo; người dùng có thể thử lại.

### 3.3.2. UC02 — Xem, nghe và soát sửa transcript

Tác nhân: người sử dụng. Tiền điều kiện: phiên đã có kết quả.

- Bước 1: Mở kết quả, xem nhãn người nói, thời gian, nội dung và lý do cần soát.
- Bước 2: Chọn lượt nói và nghe đoạn ghi âm tương ứng.
- Bước 3: Sửa văn bản, đổi tên hoặc gán lại người nói, hoặc xác nhận lượt đã soát.
- Bước 4: Giao diện gửi bản sửa kèm số phiên bản đang xem; backend kiểm tra, lưu, tăng phiên bản và trả kết quả mới.

Ngoại lệ: nếu phiên bản gửi lên đã cũ, hệ thống báo xung đột và yêu cầu tải lại. Nhãn người nói không tồn tại hoặc dữ liệu sửa không hợp lệ bị từ chối. Chỉ xác nhận đã soát không làm biên bản trở thành lỗi thời.

### 3.3.3. UC03 — Tạo tóm tắt và việc cần làm

Tác nhân: người sử dụng; dịch vụ LLM hỗ trợ. Tiền điều kiện: phiên có transcript và LLM đã được cấu hình.

- Bước 1: Người dùng yêu cầu tạo lại biên bản; API đưa công việc summary vào hàng chờ.
- Bước 2: Worker đọc transcript đã hợp nhất bản sửa và ghi nhận phiên bản nguồn.
- Bước 3: Bộ tóm tắt gửi nội dung kèm mã lượt nói tới LLM để trích ý chính, quyết định và việc cần làm.
- Bước 4: Hệ thống kiểm tra cấu trúc và mã lượt nguồn, lưu biên bản kèm phiên bản nguồn.

Người phụ trách hoặc thời hạn không được nêu trong cuộc họp được để trống, không suy đoán. Lỗi của LLM không làm mất transcript. Nếu transcript thay đổi trong lúc tạo, biên bản được đánh dấu lỗi thời.

### 3.3.4. UC04 — Xuất kết quả

Người dùng chọn định dạng; API trả tệp dựng từ kết quả đã hợp nhất bản sửa. Markdown và PDF gồm transcript cùng biên bản nếu còn hiện hành; SRT gồm các đoạn phụ đề theo thời gian và người nói. Biên bản lỗi thời không được xuất như nội dung hiện hành.

### 3.3.5. UC05 — Chuẩn bị dữ liệu đánh giá

Người nghiên cứu chuẩn bị clip có lời và nhãn người nói tham chiếu, sinh hội thoại theo cấu hình chồng tiếng và nhiễu, kiểm tra âm thanh và nhãn, rồi chia tập dev và tập kiểm tra. Đầu ra gồm audio, nhãn tham chiếu và metadata nguồn, hạt giống, điều kiện sinh. Nhãn tự động chưa được nghe soát giữ nguyên trạng thái đó.

### 3.3.6. UC06 — Đánh giá hệ thống

Người nghiên cứu chọn cấu hình, chạy hệ chính hoặc hệ đối chứng trên cùng dữ liệu, tính DER, WER, cpWER cho nhận dạng và Precision, Recall, F1, đường rủi ro cho cơ chế đánh dấu. Đầu ra là bảng kết quả gắn với dữ liệu, cấu hình và quy ước chấm.

## 3.4. Quy trình nghiệp vụ

Hình 3.2 mô tả hành trình từ tải ghi âm đến xuất kết quả. Sau khi có transcript, người dùng xem các đoạn được đánh dấu, nghe lại và sửa; cờ chỉ định hướng sự chú ý, không khóa việc sửa các đoạn khác. Tạo biên bản là bước tùy chọn sau soát sửa; nếu bước này lỗi, transcript và bản sửa vẫn dùng và xuất được.

![Hình 3.2. Biểu đồ hoạt động của quy trình sử dụng](diagrams/02-activity.png)

## 3.5. Thiết kế kiến trúc tổng thể

Hình 3.3 chia ứng dụng thành bốn khối: giao diện Next.js, API FastAPI, worker xử lý nền và lưu trữ. Upload được tách khỏi suy luận: API trả mã phiên ngay, worker xử lý sau, giao diện theo dõi tiến trình. Worker là một luồng trong backend, lấy các phiên queued theo thứ tự và xử lý tuần tự, phù hợp với GPU 4 GB của bản demo.

![Hình 3.3. Kiến trúc tổng thể của ứng dụng](diagrams/03-components.png)

SQLite lưu trạng thái, phiên bản và các thay đổi; kho tệp lưu ghi âm và đầu ra gốc của mô hình. LLM chỉ được gọi khi bật phần mở rộng. Công cụ dòng lệnh dùng lại cùng pipeline nên việc đánh giá không phụ thuộc website. Bảng 3.3 mô tả các khối xử lý.

Bảng 3.3. Trách nhiệm và đầu ra của các khối xử lý

| Khối | Trách nhiệm | Đầu ra chính |
|---|---|---|
| M1 | Đọc và chuẩn hóa âm thanh | Audio mono 16 kHz và thông tin nguồn |
| M2–M3 | Phân người nói và phiên âm bằng engine được cấu hình | Phân đoạn, lời nhận dạng và tín hiệu tin cậy |
| M4 | Gộp các đoạn thành lượt nói | Lượt có ID, thời gian, người nói, nội dung |
| M5 | Tính độ tin cậy, chọn lượt cần soát | Điểm, cờ, lý do và tỷ lệ soát thực tế |
| M6 | Tạo tóm tắt và việc cần làm khi bật LLM | Biên bản có tham chiếu tới lượt nguồn |

M2 và M3 được gộp thành một khối vì DiCoW dùng kết quả phân người nói để điều kiện hóa nhận dạng, trong khi hệ đối chứng cắt âm thanh theo phân đoạn. Cả hai engine trả cùng một định dạng đầu ra nên các khối sau và website không phụ thuộc engine.

## 3.6. Mô hình lớp phân tích

Hình 3.4 gồm năm đối tượng nghiệp vụ: phiên xử lý, bản chép lời, lượt nói, biên bản và việc cần làm. Một phiên có không hoặc một bản chép lời (phiên đang chờ hoặc lỗi chưa có). Bản chép lời gồm nhiều lượt nói; từ đó tạo ra một biên bản hiện hành chứa không hoặc nhiều việc cần làm.

![Hình 3.4. Mô hình lớp ở mức phân tích](diagrams/04-domain.png)

Ví dụ, khi tải "Họp nhóm.wav", hệ thống tạo một phiên xử lý. Kết quả có lượt "[00:12–00:18] SPEAKER_00: Việt làm phần giao diện". Biên bản trích việc cần làm "Việt làm phần giao diện" và giữ mã lượt này làm nguồn.

Bảng 3.4. Ý nghĩa và ánh xạ của các đối tượng nghiệp vụ

| Đối tượng | Dữ liệu quan trọng | Biểu diễn trong triển khai |
|---|---|---|
| Phiên xử lý | ID, tệp nguồn, trạng thái, phiên bản | Bảng jobs |
| Bản chép lời | Thời lượng, số người nói, danh sách lượt | Tệp JSON kết quả gốc |
| Lượt nói | ID, bắt đầu/kết thúc, người nói, nội dung, cờ | Phần tử trong JSON; bản sửa trong SQLite |
| Biên bản | Ý tóm tắt, quyết định, phiên bản nguồn | Cột summary_json của jobs |
| Việc cần làm | Nội dung, người phụ trách, thời hạn, nguồn | Phần tử action_items trong biên bản |

Lượt nói là một lớp nghiệp vụ nhưng không có bảng riêng trong cơ sở dữ liệu: lượt nằm trong JSON kết quả gốc, còn bản sửa của lượt nằm trong SQLite (Mục 3.8).

## 3.7. Thiết kế tương tác

### 3.7.1. Tiếp nhận và xử lý ghi âm

Hình 3.5 mô tả luồng thành công giữa giao diện, API, kho dữ liệu và worker. Sau khi API lưu tệp và tạo phiên, hai hoạt động diễn ra song song: worker nhận dạng và ghi kết quả, giao diện đọc tiến trình qua API. Khi xong, API trả kết quả gốc đã hợp nhất với các thay đổi.

![Hình 3.5. Biểu đồ tuần tự tải và xử lý ghi âm](diagrams/05-sequence-processing.png)

### 3.7.2. Soát sửa và kiểm tra phiên bản

Hình 3.6 mô tả việc lưu chỉnh sửa với kiểm tra phiên bản lạc quan (optimistic concurrency). Giao diện gửi nội dung kèm expected_revision; backend so với phiên bản hiện tại trong cùng giao dịch. Ví dụ, hai người cùng mở phiên bản 4: người đầu lưu thành công và phiên lên phiên bản 5; người thứ hai vẫn gửi 4 nên nhận thông báo xung đột thay vì ghi đè âm thầm.

![Hình 3.6. Biểu đồ tuần tự soát sửa bản chép lời](diagrams/06-sequence-review.png)

### 3.7.3. Tạo lại biên bản từ bản đã sửa

Hình 3.7 mô tả công việc tóm tắt. API nhận yêu cầu và trả phản hồi ngay; worker đọc transcript hiện hành cùng phiên bản, gọi LLM, kiểm tra kết quả và lưu biên bản gắn với phiên bản nguồn. Nếu biên bản tạo từ phiên bản 5 mà transcript đã lên 6, biên bản được nhận biết là lỗi thời, kể cả khi thay đổi xảy ra trong lúc LLM đang trả lời.

![Hình 3.7. Biểu đồ tuần tự tạo lại biên bản](diagrams/07-sequence-summary.png)

## 3.8. Thiết kế dữ liệu và lưu trữ

### 3.8.1. Mô hình lưu trữ

Hình 3.8 thể hiện bốn bảng phục vụ luồng xử lý và soát sửa. Tệp minutes.json giữ đầu ra gốc của pipeline. Khi đọc kết quả, hệ thống hợp nhất bản gốc với các bảng edits, speaker_assignments, speakers và biên bản trong jobs, nên thao tác soát không bao giờ ghi đè kết quả nhận dạng gốc. Khóa turn_id trong các bảng sửa trỏ tới lượt nói trong JSON.

![Hình 3.8. Mô hình dữ liệu lưu trữ phục vụ luồng chính](diagrams/08-data.png)

### 3.8.2. Từ điển dữ liệu phục vụ luồng chính

Bảng 3.5. Các nhóm thuộc tính của bảng jobs

| Thuộc tính | Kiểu lưu trữ | Ý nghĩa |
|---|---|---|
| id | TEXT, khóa chính | Định danh phiên |
| filename, source | TEXT | Tên tệp và đường dẫn ghi âm |
| status, stage, kind | TEXT | Trạng thái, bước xử lý, loại công việc (pipeline/summary) |
| progress, error | REAL; TEXT | Mức tiến trình và thông báo lỗi |
| created, started, finished | REAL | Thời điểm tạo, bắt đầu, kết thúc |
| revision | INTEGER | Phiên bản nội dung hiện hành |
| summary_revision | INTEGER | Phiên bản transcript đã dùng để tạo biên bản |
| summary_json, summary_error, summary_template | TEXT | Biên bản, lỗi tóm tắt và mẫu tóm tắt |
| title, participants, duration | TEXT; TEXT (JSON); REAL | Tiêu đề, người tham dự, thời lượng |
| finalized_revision, action_state | INTEGER; TEXT (JSON) | Phiên bản đã chốt và trạng thái việc cần làm |

Bảng 3.6. Cấu trúc các bảng lưu bản sửa

| Bảng | Khóa chính | Thuộc tính còn lại và ý nghĩa |
|---|---|---|
| edits | (job_id, turn_id) | text: nội dung sửa; reviewed: đã soát |
| speaker_assignments | (job_id, turn_id) | speaker: nhãn người nói được gán lại |
| speakers | (job_id, speaker) | name: tên hiển thị do người dùng đặt |

Hai bảng phụ là edit_events, lưu lịch sử chỉnh sửa, và ask_answers, lưu kết quả hỏi đáp.

### 3.8.3. Dữ liệu lưu dạng tệp

Bảng 3.7. Dữ liệu gốc và artifact của phiên

| Nhóm tệp | Nội dung | Vai trò |
|---|---|---|
| audio.wav, audio.mp3 hoặc audio.m4a | Ghi âm đã tải lên | Đầu vào nhận dạng, nguồn để nghe lại |
| transcript.json, minutes.json | Kết quả nhận dạng và bản gốc theo lượt | Đối chiếu với bản sửa, dựng kết quả hiển thị |
| diarization.rttm | Phân đoạn người nói | Đánh giá phân người nói |
| run.json, summary_status.json | Thông tin lần chạy, trạng thái tóm tắt | Truy vết cấu hình và lỗi từng bước |

## 3.9. Quy tắc xử lý và tính nhất quán

### 3.9.1. Trạng thái công việc

Bảng 3.8. Trạng thái và chuyển tiếp chính

| Trạng thái | Ý nghĩa | Chuyển tiếp |
|---|---|---|
| queued | Đã tiếp nhận, chờ worker | running khi được nhận xử lý |
| running | Đang chạy pipeline hoặc tóm tắt | complete khi xong; failed khi lỗi |
| complete | Kết thúc thành công | queued khi yêu cầu tạo lại biên bản |
| failed | Lỗi, có thông báo | queued khi thử lại |

Khi worker khởi động lại, các phiên đang running được đưa về queued và tiếp tục từ bước đã lưu trong bộ nhớ đệm. Trạng thái complete chỉ nghĩa là xử lý xong, không phải transcript đã đúng.

### 3.9.2. Điểm tin cậy và ngân sách soát

M5 tính điểm tin cậy cho từng lượt theo công thức (2.17) từ các tín hiệu có mặt, xếp các lượt theo điểm tăng dần và chọn cho tới khi đạt 20% tổng thời lượng nói. Lượt đệm ngắn ("ừ", "dạ") không vào danh sách ứng viên; lượt nghi lặp luôn được đánh dấu nên tỷ lệ soát thực tế có thể vượt 20%. Mỗi cờ kèm lý do (xác suất thấp, chồng tiếng, nghi lặp…) để người dùng biết vì sao cần nghe lại.

### 3.9.3. Bản sửa, phiên bản và biên bản lỗi thời

Mỗi thay đổi nội dung hoặc người nói làm tăng revision và ghi một sự kiện vào lịch sử. Biên bản lưu summary_revision; khi summary_revision nhỏ hơn revision vì nội dung đã đổi, biên bản bị coi là lỗi thời và cần tạo lại. Xuất tệp và tạo biên bản đều dùng transcript đã hợp nhất bản sửa. Mã lượt nguồn trong biên bản cho phép tra lại thời gian, người nói và nội dung; người dùng vẫn cần kiểm tra kết luận có được nguồn hỗ trợ về nghĩa hay không.

## 3.10. Thiết kế giao diện và hợp đồng API

### 3.10.1. Các khu vực giao diện

Bảng 3.9. Chức năng của các khu vực giao diện

| Khu vực | Thông tin hiển thị | Thao tác chính |
|---|---|---|
| Danh sách và tải ghi âm | Tệp, tiêu đề, trạng thái, tiến trình, lỗi | Chọn tệp, tải lên, mở phiên, thử lại |
| Transcript và soát sửa | Audio, thời gian, người nói, nội dung, cờ và lý do | Nghe, sửa, đặt tên/gán người nói, xác nhận đã soát |
| Biên bản và xuất | Ý chính, quyết định, việc cần làm, nguồn, trạng thái lỗi thời | Tạo lại khi bật LLM, mở lượt nguồn, xuất tệp |

Thông báo hướng tới thao tác tiếp theo: chọn tệp khác khi upload không hợp lệ, tải lại khi xung đột phiên bản, tạo lại khi biên bản lỗi thời.

### 3.10.2. Các API phục vụ luồng chính

Bảng 3.10. Hợp đồng API ở mức chức năng

| Phương thức và đường dẫn | Trách nhiệm | Ca sử dụng |
|---|---|---|
| POST /api/jobs | Nhận tệp và trả mã phiên (HTTP 202) | UC01 |
| GET /api/jobs | Đọc danh sách phiên | UC01, UC02 |
| GET /api/jobs/{id} | Đọc trạng thái và tiến trình | UC01 |
| GET /api/jobs/{id}/result | Đọc kết quả hợp nhất và phiên bản | UC02, UC03 |
| GET /api/jobs/{id}/audio | Phục vụ ghi âm để nghe lại | UC02 |
| PATCH /api/jobs/{id}/turns/{turn_id} | Lưu văn bản, trạng thái soát hoặc người nói | UC02 |
| POST /api/jobs/{id}/summary | Đưa yêu cầu tạo biên bản vào hàng chờ (HTTP 202) | UC03 |
| GET /api/jobs/{id}/export | Xuất tệp theo tham số fmt | UC04 |
| POST /api/jobs/{id}/retry | Đưa phiên failed về hàng chờ | UC01 |

Các API phụ trợ (lịch sử chỉnh sửa, gộp người nói, hỏi đáp) không được liệt kê. UC05 và UC06 dùng công cụ dòng lệnh.

## 3.11. Truy vết yêu cầu và tiêu chí kiểm tra thiết kế

Bảng 3.11 liên kết mỗi yêu cầu với mô hình thiết kế và kịch bản kiểm tra tương ứng; kết quả kiểm tra thực tế được trình bày ở Chương 4.

Bảng 3.11. Truy vết yêu cầu, thiết kế và kiểm tra

| Yêu cầu | Mô hình liên quan | Kịch bản kiểm tra |
|---|---|---|
| YC01 | UC01, Hình 3.2, 3.3, 3.5 | Tệp hợp lệ/rỗng/sai định dạng/quá giới hạn; lỗi xử lý; thử lại |
| YC02 | Lượt nói, M2–M4, Hình 3.4–3.5 | Kết quả có ID, người nói, thời gian, nội dung; đánh giá bằng tham chiếu |
| YC03 | M5, cờ trên lượt | Có lý do; xử lý tín hiệu thiếu; ghi tỷ lệ soát thực tế |
| YC04 | UC02, Hình 3.6, 3.8 | Sửa và đọc lại; xung đột phiên bản; giữ bản gốc |
| YC05 | UC03, Hình 3.7 | Dùng bản đã sửa; lỗi LLM; nguồn không hợp lệ; biên bản lỗi thời |
| YC06 | UC04 | Xuất sau sửa; cảnh báo biên bản lỗi thời |
| YC07 | UC05 | Có nguồn, nhãn, cấu hình sinh và chia tập |
| YC08 | UC06 | Đúng quy ước chấm; so sánh trên cùng dữ liệu |
