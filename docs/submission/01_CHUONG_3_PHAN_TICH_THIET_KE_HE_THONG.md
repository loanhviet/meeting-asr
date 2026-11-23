# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Bài toán và phạm vi hệ thống

Hệ thống Trợ lý biên bản họp hỗ trợ chuyển bản ghi cuộc họp tiếng Việt thành bản chép lời có nhãn người nói và mốc thời gian. Bên cạnh nhận dạng, hệ thống đánh dấu các lượt nói cần kiểm tra để người sử dụng ưu tiên nghe lại, sửa nội dung và xuất kết quả. Mục tiêu của thiết kế là kết nối xử lý tự động với bước soát của con người, đồng thời giữ được kết quả gốc để đối chiếu.

Đầu vào là tệp WAV, MP3 hoặc M4A. Phạm vi đề tài hướng tới cuộc họp 2–6 người nói, khoảng 3–30 phút, xử lý sau khi đã có bản ghi. Âm thanh được chuẩn hóa về mono 16 kHz trước khi nhận dạng. Nhãn SPEAKER_XX biểu diễn các giọng nói phân biệt được trong bản ghi; tên hiển thị do người dùng đặt không phải kết quả nhận diện danh tính thật.

Hệ chính sử dụng DiariZen kết hợp DiCoW; hệ đối chứng sử dụng Pyannote hoặc ECAPA-TDNN kết hợp PhoWhisper. Chức năng tóm tắt, trích quyết định và việc cần làm bằng mô hình ngôn ngữ lớn (LLM) được thiết kế như phần mở rộng theo mô tả đăng ký. Transcript vẫn được xem, sửa và xuất khi không sử dụng LLM.

Hai nhóm tác nhân được xác định theo công việc: người sử dụng làm việc với ghi âm và kết quả trên website; người thực hiện nghiên cứu chuẩn bị dữ liệu và chạy đánh giá bằng công cụ dòng lệnh. Một thành viên có thể đảm nhiệm cả hai vai trò. Phiên bản demo hiện tại không có tài khoản hoặc cơ chế phân quyền tương ứng với các vai trò này.

Phạm vi thiết kế không bao gồm nhận dạng thời gian thực, nhận diện danh tính thật, huấn luyện lại mô hình hoặc quản lý nhiều tổ chức. Các chức năng hỏi đáp và đề xuất sửa tự động có trong mã nguồn mở rộng được tách khỏi luồng phân tích chính để giữ trọng tâm vào phân người nói, phiên âm và đánh dấu đoạn cần soát.

## 3.2. Phân tích yêu cầu

### 3.2.1. Yêu cầu chức năng

Bảng 3.1 trình bày các yêu cầu theo nhóm hành vi. ID YC được dùng trong chương để truy vết từ nhu cầu đến ca sử dụng và tiêu chí kiểm tra; chức năng tóm tắt được phân biệt với các chức năng cốt lõi.

Bảng 3.1. Yêu cầu chức năng của hệ thống

| ID | Yêu cầu | Điều kiện đáp ứng |
|---|---|---|
| YC01 | Tiếp nhận ghi âm và theo dõi xử lý | Nhận tệp hợp lệ; cấp mã phiên; hiển thị trạng thái, tiến trình hoặc lỗi |
| YC02 | Phân người nói và phiên âm | Kết quả có nội dung, nhãn người nói và thời gian từng lượt |
| YC03 | Đánh dấu đoạn cần soát | Có điểm heuristic, cờ và lý do để hỗ trợ ưu tiên nghe lại |
| YC04 | Nghe và soát sửa | Lưu được nội dung sửa, trạng thái đã soát và thông tin người nói; giữ kết quả gốc |
| YC05 | Tạo tóm tắt và việc cần làm, thuộc phần mở rộng | Khi bật LLM, sinh kết quả có mã lượt nguồn và phiên bản transcript tương ứng |
| YC06 | Xuất kết quả | Markdown, SRT và PDF phản ánh bản đã sửa theo nội dung phù hợp từng định dạng |
| YC07 | Chuẩn bị dữ liệu nghiên cứu | Có dữ liệu, tham chiếu, nguồn gốc và cấu hình tạo dữ liệu |
| YC08 | Đánh giá hệ thống | Tính thước đo theo bộ tham chiếu, cấu hình và quy ước chấm xác định |

### 3.2.2. Yêu cầu phi chức năng

Bảng 3.2. Yêu cầu phi chức năng và cách kiểm chứng

| Nhóm | Yêu cầu thiết kế | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | Mục tiêu RTF không quá 2 trên T4; GPU không quá 15 GB | Đo trên phần cứng và dữ liệu công bố, ghi cấu hình; đây là mục tiêu, chưa phải kết quả đạt được |
| Khả năng sử dụng | Đọc được người nói, thời gian, cờ và lý do; nghe lại trước khi sửa | Thực hiện kịch bản soát một đoạn và xuất bản sửa |
| Bền vững dữ liệu | Trạng thái và bản sửa được lưu; kết quả gốc được tách riêng | Khởi động lại ứng dụng, đọc lại phiên và đối chiếu artifact |
| Nhất quán | Phát hiện cập nhật dựa trên phiên bản cũ; nhận biết tóm tắt lỗi thời | Gửi hai bản sửa cùng phiên bản; sửa transcript sau khi tạo tóm tắt |
| Tái lập | Ghi cấu hình, phiên bản mô hình và nguồn dữ liệu; tách tập hiệu chỉnh với tập kiểm tra | Đối chiếu manifest và kết quả chạy; kiểm tra cách chia dữ liệu |
| Bảo trì | Pipeline có thể chạy bằng CLI và được gọi qua API | Kiểm tra cùng hợp đồng dữ liệu ở pipeline, API và lớp xuất |

API giới hạn một tệp upload ở mức 200 MiB và kiểm tra đuôi tệp, kích thước rỗng. Nội dung âm thanh tiếp tục được kiểm tra khi tiền xử lý. Mốc 30 phút là phạm vi nghiên cứu và mốc cảnh báo cấu hình, không được coi là giới hạn upload cứng đã được API thực thi. Việc tách hai loại ràng buộc giúp giao diện thông báo đúng nguyên nhân khi tiếp nhận hoặc xử lý thất bại.

## 3.3. Mô hình ca sử dụng

Hình 3.1 thể hiện sáu ca sử dụng ở mức mục tiêu của tác nhân. Phân người nói, nhận dạng và tính độ tin cậy là các bước nội bộ của xử lý ghi âm. Người sử dụng không cần gọi riêng từng mô hình. UC03 thể hiện phần mở rộng LLM, còn UC05 và UC06 thuộc công cụ phục vụ nghiên cứu.

![Hình 3.1. Biểu đồ ca sử dụng tổng quát](diagrams/01-use-case.png)

### 3.3.1. UC01 — Tải ghi âm và theo dõi xử lý

Tác nhân chính là người sử dụng. Mục tiêu là gửi một bản ghi để nhận bản chép lời có người nói, thời gian và cờ cần soát. Tiền điều kiện là ứng dụng hoạt động và môi trường inference được chuẩn bị; hệ thống không yêu cầu người dùng đăng nhập trong phạm vi demo.

- Bước 1: Người sử dụng chọn tệp ghi âm; giao diện gửi tệp đến API.
- Bước 2: API kiểm tra điều kiện upload, lưu tệp và tạo phiên có trạng thái queued; trả mã phiên cho giao diện.
- Bước 3: Worker nhận phiên, chuyển sang running và thực hiện tiền xử lý, phân người nói, phiên âm, gộp lượt và tính cờ cần soát.
- Bước 4: Giao diện đọc trạng thái trong thời gian xử lý. Khi kết quả sẵn sàng, hệ thống hiển thị transcript để soát.

Nếu sai định dạng, rỗng hoặc vượt kích thước, yêu cầu bị từ chối với lý do phù hợp. Nếu nội dung audio hỏng hoặc inference gặp lỗi sau khi đã tạo phiên, phiên chuyển failed và lưu thông báo lỗi. Người sử dụng có thể thử lại phiên failed sau khi nguyên nhân được khắc phục. Hậu điều kiện thành công là kết quả gốc được lưu và có thể mở để kiểm tra; thành công về xử lý không đồng nghĩa nội dung nhận dạng đã đúng hoàn toàn.

### 3.3.2. UC02 — Xem, nghe và soát sửa transcript

Tác nhân chính là người sử dụng. Tiền điều kiện là phiên đã có kết quả nhận dạng. Mục tiêu là kiểm tra nội dung, đặc biệt các đoạn được gắn cờ, và lưu bản sửa có thể dùng lại khi xuất hoặc tạo biên bản.

- Bước 1: Mở kết quả của phiên, xem nhãn người nói, thời gian, nội dung và các lý do cần soát.
- Bước 2: Chọn lượt nói và nghe đoạn ghi âm tương ứng; có thể kiểm tra cả lượt chưa bị đánh dấu.
- Bước 3: Sửa văn bản, đổi tên hiển thị, gán lại nhãn người nói hợp lệ hoặc xác nhận lượt đã được soát.
- Bước 4: Giao diện gửi bản sửa cùng phiên bản nội dung đang xem. Backend kiểm tra và lưu các thay đổi, tăng revision rồi trả kết quả hợp nhất.

Nếu phiên bản gửi lên đã cũ, hệ thống báo xung đột và yêu cầu tải lại trước khi sửa tiếp. Nếu nhãn người nói không tồn tại trong kết quả gốc hoặc dữ liệu sửa không hợp lệ, yêu cầu bị từ chối. Bản gốc được giữ riêng; kết quả hiển thị được ghép từ bản gốc và các thay đổi trong SQLite. Chỉ xác nhận đã soát được phân biệt với thay đổi nội dung, để không làm tóm tắt đang phù hợp trở thành lỗi thời một cách không cần thiết.

### 3.3.3. UC03 — Tạo tóm tắt và việc cần làm

Tác nhân chính là người sử dụng; dịch vụ LLM hỗ trợ xử lý. Tiền điều kiện là phiên có transcript, LLM đã bật và được cấu hình, đồng thời phiên không đang chạy một công việc khác. Mục tiêu là tạo biên bản dựa trên bản chép lời hiện hành.

- Bước 1: Người sử dụng yêu cầu tạo hoặc tạo lại tóm tắt; API đưa công việc loại summary vào hàng chờ.
- Bước 2: Worker đọc transcript đã hợp nhất với các bản sửa và ghi nhận revision nguồn.
- Bước 3: Bộ tóm tắt gửi nội dung cùng mã lượt nói tới LLM để trích ý chính, quyết định và công việc.
- Bước 4: Hệ thống kiểm tra cấu trúc kết quả và mã lượt nguồn, lưu biên bản kèm summary_revision; giao diện đọc và hiển thị kết quả.

Người phụ trách hoặc thời hạn chưa được nêu phải được thể hiện là chưa rõ, thay vì tự bổ sung như một thông tin chắc chắn. Nếu cấu hình LLM thiếu, yêu cầu không được tiếp nhận. Nếu lỗi provider hoặc dữ liệu đầu ra không hợp lệ, hệ thống báo lỗi và giữ transcript. Nếu transcript đổi trong khi tạo tóm tắt, revision nguồn cho phép nhận biết kết quả cần cập nhật. Kiểm tra mã nguồn bảo đảm tham chiếu tồn tại, còn tính đúng về nghĩa cần được người sử dụng kiểm tra.

Ngoài thao tác chủ động này, pipeline có thể tạo tóm tắt ban đầu khi LLM được bật. Luồng tạo lại được tách riêng vì nó phải dùng nội dung đã sửa thay cho bản nhận dạng ban đầu.

### 3.3.4. UC04 — Xuất kết quả

Tác nhân chính là người sử dụng; tiền điều kiện là có kết quả nhận dạng. Người dùng chọn định dạng, API lấy kết quả đã hợp nhất với bản sửa và trả tệp tải xuống. Markdown và PDF trình bày transcript, cùng tóm tắt và công việc khi có kết quả phù hợp; SRT trình bày các đoạn phụ đề theo thời gian và nhãn người nói.

Nếu tóm tắt đã lỗi thời, Markdown/PDF có cảnh báo và không trình bày phần tóm tắt cũ như kết quả hiện hành. Nếu định dạng không được hỗ trợ hoặc kết quả chưa sẵn sàng, hệ thống trả thông báo phù hợp. Hậu điều kiện là nội dung xuất phản ánh bản sửa đã lưu, không chỉ đầu ra thô của mô hình.

### 3.3.5. UC05 — Chuẩn bị dữ liệu đánh giá

Tác nhân là người thực hiện nghiên cứu. Đầu vào gồm clip tiếng nói hoặc bản ghi có thông tin nguồn và quyền sử dụng phù hợp. Tác nhân chuẩn bị lời và nhãn người nói tham chiếu, sinh hội thoại theo cấu hình, kiểm tra âm thanh và nhãn, rồi chia tập phát triển với tập kiểm tra. Các điều kiện mô phỏng thay đổi chồng lấn và nhiễu nhưng giữ được thông tin đối chiếu giữa các cấu hình.

Kết quả gồm tệp audio, nhãn tham chiếu và metadata nguồn, seed, điều kiện tạo. Dữ liệu có nhãn tự động chưa được nghe soát phải giữ trạng thái đó, không được trình bày như nhãn chuẩn đã xác nhận. Dữ liệu thiếu tham chiếu phù hợp không được dùng để tính các thước đo yêu cầu nhãn đó.

### 3.3.6. UC06 — Đánh giá hệ thống

Tác nhân là người thực hiện nghiên cứu. Tiền điều kiện là có đầu ra dự đoán và bộ tham chiếu tương ứng. Tác nhân chọn cấu hình, chạy hệ chính hoặc đối chứng, tính thước đo và tổng hợp theo điều kiện dữ liệu. DER đánh giá phân người nói; WER/cpWER đánh giá phiên âm; Precision, Recall, F1 và mức lỗi theo tỷ lệ soát đánh giá cơ chế đánh dấu.

Đầu ra là bảng kết quả gắn với dữ liệu, phiên bản cấu hình và quy ước chấm. Mục tiêu thiết kế là cho phép phân tích ảnh hưởng của nhiễu/chồng lấn, ảnh hưởng lỗi phân người nói lên ASR và hiệu quả kết hợp tín hiệu độ tin cậy. Việc so sánh được thực hiện trên cùng dữ liệu, có phân biệt tín hiệu khả dụng của mỗi hệ.

## 3.4. Quy trình nghiệp vụ

Hình 3.2 mô tả hành trình từ tải ghi âm đến xuất kết quả. Kiểm tra tệp và lỗi xử lý được đặt ở các nhánh riêng. Phần tạo biên bản là một lựa chọn sau bước soát sửa, vì kết quả nhận dạng vẫn có thể sử dụng độc lập với LLM.

![Hình 3.2. Biểu đồ hoạt động của quy trình sử dụng](diagrams/02-activity.png)

Sau khi có transcript, người sử dụng xem các đoạn được đánh dấu và nghe lại trước khi sửa. Việc đánh dấu nhằm phân bổ sự chú ý, không khóa quyền sửa các đoạn khác. Khi đã lưu bản sửa, người dùng có thể xuất ngay hoặc yêu cầu tạo lại biên bản. Nếu tóm tắt thất bại, dữ liệu nhận dạng và bản sửa vẫn phục vụ quá trình soát và xuất. Các thao tác thử lại bắt đầu một lần xử lý phù hợp với trạng thái phiên, không tự tạo vòng lặp gọi mô hình không giới hạn.

## 3.5. Thiết kế kiến trúc tổng thể

Hình 3.3 phân chia ứng dụng thành giao diện, API, xử lý nền và lưu trữ. Đây là kiến trúc logic: worker là thread trong backend; khối xử lý nền không biểu diễn một dịch vụ triển khai độc lập.

![Hình 3.3. Kiến trúc tổng thể của ứng dụng](diagrams/03-components.png)

Giao diện Next.js tiếp nhận thao tác và hiển thị trạng thái, transcript, bản sửa và biên bản. FastAPI là điểm truy cập dữ liệu và chức năng của website: nhận tệp, trả trạng thái/kết quả, lưu chỉnh sửa và xuất tệp. Tách yêu cầu upload khỏi inference giúp trình duyệt nhận mã phiên sớm và tiếp tục theo dõi công việc nền.

JobWorker lấy phiên queued trong SQLite theo thứ tự tạo và thực hiện tuần tự. Pipeline đảm nhiệm các bước nhận dạng và đánh dấu; công việc summary chỉ thực hiện tóm tắt từ transcript đã sửa. Chọn một worker phù hợp với demo có tài nguyên suy luận hạn chế. File lock bảo đảm quyền chạy worker theo thư mục lưu trữ; thiết kế hiện tại chưa đặt mục tiêu điều phối nhiều worker phân tán.

SQLite lưu trạng thái, phiên bản và các thay đổi có cấu trúc. Kho tệp lưu ghi âm và đầu ra nhận dạng gốc. Cách tách này giữ được dữ liệu đối chiếu mà không đưa toàn bộ transcript vào một mô hình bảng mới. Dịch vụ LLM chỉ tham gia khi chức năng mở rộng được bật. Công cụ CLI sử dụng lại pipeline cho nghiên cứu, nên quá trình đánh giá không phụ thuộc vào thao tác trên website.

Bảng 3.3. Trách nhiệm và đầu ra của các khối xử lý

| Khối | Trách nhiệm | Đầu ra chính |
|---|---|---|
| M1 | Đọc và chuẩn hóa âm thanh | Audio mono 16 kHz và thông tin nguồn |
| M2–M3 | Phân người nói và phiên âm bằng engine được cấu hình | Phân đoạn, lời nhận dạng và tín hiệu khả dụng |
| M4 | Gộp, tổ chức các đoạn thành lượt nói | Lượt có ID, thời gian, người nói, nội dung |
| M5 | Tổng hợp độ tin cậy, chọn lượt cần soát | Điểm, cờ, lý do và tỷ lệ soát thực tế |
| M6 | Tạo tóm tắt và công việc khi bật LLM | Biên bản có tham chiếu tới lượt nguồn |

M2–M3 được nhóm ở mức trách nhiệm vì hệ DiCoW sử dụng thông tin phân người nói để điều kiện hóa nhận dạng. Thiết kế không áp đặt việc cắt audio giống nhau cho hệ chính và hệ đối chứng. Sự khác nhau về engine được giữ trong cấu hình và hợp đồng đầu ra, giúp phần website sử dụng kết quả thống nhất.

## 3.6. Mô hình lớp phân tích

Mô hình lớp phân tích thể hiện những đối tượng nghiệp vụ hệ thống quản lý và quan hệ của chúng. Hình 3.4 gồm năm đối tượng: phiên xử lý, bản chép lời, lượt nói, biên bản và việc cần làm. Các lớp được dùng để giải thích dữ liệu và hành vi; chúng không bắt buộc ánh xạ một-một với bảng SQLite.

![Hình 3.4. Mô hình lớp ở mức phân tích](diagrams/04-domain.png)

Phiên xử lý định danh một yêu cầu và theo dõi trạng thái của yêu cầu đó. Quan hệ với bản chép lời có số lượng 0..1: phiên đang chờ hoặc lỗi có thể chưa tạo được transcript. Bản chép lời mô tả nội dung của bản ghi và gồm các lượt nói; số lượng 0..* cho phép biểu diễn kết quả không có lượt được nhận dạng. Từ bản chép lời có thể tạo một biên bản hiện hành; biên bản có thể có nhiều công việc hoặc không trích được công việc nào.

Ví dụ, khi tải “Họp nhóm.wav”, hệ thống tạo một phiên xử lý. Kết quả có lượt “[00:12–00:18] SPEAKER_00: Việt làm phần giao diện”. Khi tạo biên bản, hệ thống có thể trích công việc “Việt làm phần giao diện” và giữ mã lượt nói này làm nguồn. Bản chép lời là toàn bộ nội dung, lượt nói là một phần của nội dung, còn công việc là thông tin được trích ra từ nội dung đó.

Bảng 3.4. Ý nghĩa và ánh xạ của các đối tượng nghiệp vụ

| Đối tượng | Dữ liệu quan trọng | Biểu diễn trong triển khai |
|---|---|---|
| Phiên xử lý | ID, tệp nguồn, trạng thái, phiên bản | Metadata của JobStore và bảng jobs |
| Bản chép lời | Thời lượng, số người nói, danh sách lượt | TranscriptDocument, MeetingMinutes và JSON |
| Lượt nói | ID, bắt đầu/kết thúc, người nói, nội dung, cờ | Turn và dữ liệu JSON; bản sửa trong SQLite |
| Biên bản | Ý tóm tắt, quyết định, phiên bản nguồn | Cấu trúc kết quả tóm tắt và summary_json |
| Việc cần làm | Nội dung, người phụ trách, thời hạn, nguồn | Các phần tử action_items trong biên bản |

Người phụ trách và thời hạn của công việc có thể thiếu. Nhãn người nói trên lượt không tự khẳng định danh tính thật. Lớp Lượt nói tồn tại trong mô hình phân tích dù cơ sở dữ liệu hiện tại không có bảng turns; đây là sự khác biệt về mức mô tả giữa mô hình nghiệp vụ và thiết kế lưu trữ.

## 3.7. Thiết kế tương tác

### 3.7.1. Tiếp nhận và xử lý ghi âm

Hình 3.5 mô tả luồng thành công với bốn thành phần: giao diện, API, kho dữ liệu và worker/pipeline. Kho dữ liệu trong biểu đồ tuần tự gom SQLite và kho tệp để tập trung vào thứ tự trao đổi; cách tách lưu trữ đã thể hiện ở Hình 3.3.

![Hình 3.5. Biểu đồ tuần tự tải và xử lý ghi âm](diagrams/05-sequence-processing.png)

Sau khi API lưu tệp và phiên chờ, giao diện nhận mã phiên. Hai hoạt động diễn ra đồng thời: worker thực hiện nhận dạng và ghi kết quả; giao diện đọc tiến trình qua API. Khi nhận dạng hoàn thành, API lấy kết quả gốc và các thay đổi đã lưu để trả một kết quả thống nhất. Bước tóm tắt ban đầu nếu bật là chi tiết tùy cấu hình bên trong pipeline; không làm thay đổi hợp đồng nhận mã phiên và theo dõi trạng thái.

### 3.7.2. Soát sửa và kiểm tra phiên bản

Hình 3.6 tách riêng luồng lưu chỉnh sửa. Giao diện gửi nội dung và expected_revision; backend so sánh với revision hiện có trong giao dịch cập nhật. Hai nhánh biểu diễn chấp nhận bản sửa và từ chối cập nhật dựa trên nội dung cũ.

![Hình 3.6. Biểu đồ tuần tự soát sửa bản chép lời](diagrams/06-sequence-review.png)

Ví dụ, hai yêu cầu cùng đọc revision 4. Yêu cầu đầu lưu thành công và đưa phiên lên revision 5; yêu cầu thứ hai vẫn gửi 4 phải nhận xung đột thay vì ghi đè âm thầm. Sau khi tải lại, người sử dụng so sánh nội dung mới trước khi sửa tiếp. API hiện cho phép thiếu expected_revision, nhưng luồng giao diện gửi trường này để áp dụng kiểm tra xung đột.

### 3.7.3. Tạo lại biên bản từ bản đã sửa

Hình 3.7 mô tả công việc tóm tắt riêng. API tiếp nhận yêu cầu và trả phản hồi trước khi worker gọi LLM. Worker lấy transcript hiện hành cùng revision, kiểm tra dữ liệu trả về và lưu biên bản gắn với phiên bản nguồn.

![Hình 3.7. Biểu đồ tuần tự tạo lại biên bản](diagrams/07-sequence-summary.png)

Nếu biên bản được tạo từ revision 5 nhưng transcript đã chuyển sang revision 6, kết quả tóm tắt phải được nhận biết là lỗi thời. Cơ chế này vẫn hữu ích khi thay đổi xảy ra trong thời gian LLM đang trả lời. Các lỗi provider hoặc đầu ra sai cấu trúc không được thể hiện thành nhiều nhánh trong hình; chúng được xử lý theo đặc tả UC03 và trạng thái lỗi của công việc.

## 3.8. Thiết kế dữ liệu và lưu trữ

### 3.8.1. Mô hình lưu trữ

Hình 3.8 thể hiện bốn bảng trực tiếp phục vụ luồng xử lý và soát sửa. Các cột chỉ giữ phần cần giải thích trên sơ đồ; nhóm cột bổ sung được mô tả trong từ điển dữ liệu. Quan hệ job_id do ứng dụng quản lý: DDL hiện tại không khai báo FOREIGN KEY hoặc xóa dây chuyền.

![Hình 3.8. Mô hình dữ liệu lưu trữ phục vụ luồng chính](diagrams/08-data.png)

Tệp minutes.json giữ đầu ra gốc của pipeline. Khi đọc kết quả, JobStore hợp nhất bản gốc với edits, speaker_assignments, speakers và phần tóm tắt mới trong jobs. Do đó, thao tác soát không ghi đè trực tiếp lên nội dung nhận dạng gốc. turn_id trong các bảng sửa trỏ đến lượt nói trong JSON, không trỏ đến một bảng turns trong SQLite.

### 3.8.2. Từ điển dữ liệu phục vụ luồng chính

Bảng 3.5. Các nhóm thuộc tính của bảng jobs

| Thuộc tính | Kiểu lưu trữ | Ý nghĩa |
|---|---|---|
| id | TEXT, khóa chính | Định danh duy nhất của phiên |
| filename, source | TEXT | Tên tệp và đường dẫn ghi âm |
| status, stage, kind | TEXT | Trạng thái, bước xử lý và loại pipeline/summary |
| progress, error | REAL; TEXT có thể thiếu | Mức tiến trình và thông báo lỗi |
| created, started, finished | REAL; hai mốc sau có thể thiếu | Thời điểm tạo, bắt đầu và kết thúc xử lý |
| revision | INTEGER | Phiên bản nội dung hiện hành |
| summary_revision | INTEGER có thể thiếu | Phiên bản transcript đã dùng để tạo tóm tắt |
| summary_json, summary_error, summary_template | TEXT có thể thiếu | Biên bản, lỗi tóm tắt và mẫu tóm tắt |
| title, participants, duration | TEXT; TEXT JSON; REAL | Tiêu đề, danh sách người tham gia nhập vào và thời lượng; có thể thiếu |
| finalized_revision, action_state | INTEGER; TEXT JSON | Phiên bản được chốt và thay đổi trạng thái công việc; có thể thiếu |

Bảng 3.6. Cấu trúc các bảng lưu bản sửa

| Bảng | Khóa chính | Thuộc tính còn lại và ý nghĩa |
|---|---|---|
| edits | (job_id, turn_id) | text là nội dung sửa có thể thiếu; reviewed biểu diễn đã soát |
| speaker_assignments | (job_id, turn_id) | speaker là nhãn được gán lại cho lượt |
| speakers | (job_id, speaker) | name là tên hiển thị do người dùng đặt |

Hai bảng phụ hỗ trợ các chức năng khác của triển khai. edit_events gồm id, job_id, revision, kind, created và changes để lưu lịch sử chỉnh sửa. ask_answers gồm id, job_id, revision, created, request_key và payload để lưu kết quả hỏi đáp; có ràng buộc duy nhất trên (job_id, request_key). Bảng hỏi đáp không mở rộng phạm vi ca sử dụng của chương này.

Các trường JSON ở trên là nội dung tuần tự hóa trong cột TEXT của SQLite, không phải kiểu cột JSON độc lập. Bảng speakers có thể chưa có bản ghi khi người dùng chưa đặt tên; gán người nói dựa trên nhãn trong kết quả gốc không đòi hỏi phải có tên hiển thị.

### 3.8.3. Dữ liệu lưu dạng tệp

Bảng 3.7. Dữ liệu gốc và artifact của phiên

| Nhóm tệp | Nội dung | Vai trò |
|---|---|---|
| audio.wav, audio.mp3 hoặc audio.m4a | Ghi âm đã tải lên | Đầu vào nhận dạng và nguồn để nghe lại |
| transcript.json, minutes.json | Kết quả nhận dạng và bản gốc tổ chức theo lượt | Đối chiếu với bản sửa và dựng kết quả hiển thị |
| diarization.rttm | Phân đoạn người nói | Đánh giá phân người nói và đối chiếu thời gian |
| run.json, summary_status.json | Thông tin lần chạy, trạng thái tóm tắt | Truy vết cấu hình và phân biệt lỗi của các bước |

Các artifact riêng của DiCoW và cache trung gian được quản lý trong khối pipeline. Chúng hỗ trợ tái lập và tối ưu chạy lại, không phải các thực thể nghiệp vụ mới cần thêm vào mô hình lớp hoặc ERD chính.

## 3.9. Quy tắc xử lý và tính nhất quán

### 3.9.1. Trạng thái công việc

Bảng 3.8. Trạng thái và chuyển tiếp chính

| Trạng thái | Ý nghĩa | Chuyển tiếp |
|---|---|---|
| queued | Đã tiếp nhận, chờ worker | running khi được nhận xử lý |
| running | Đang thực hiện pipeline hoặc tóm tắt | complete khi hoàn tất; failed khi lỗi |
| complete | Công việc kết thúc thành công | queued khi yêu cầu tạo lại biên bản hợp lệ |
| failed | Công việc lỗi, có thông báo | queued khi thử lại hoặc yêu cầu tạo lại biên bản nếu đã có kết quả phù hợp |

status biểu diễn vòng đời của công việc; stage và progress biểu diễn mức tiến triển bên trong. Khi worker khởi động lại, các phiên running được đưa về queued để có thể tiếp tục xử lý. Retry giữ loại công việc của phiên; việc sử dụng lại cache phụ thuộc dữ liệu, cấu hình và artifact hợp lệ.

complete không phải xác nhận độ đúng của transcript. Tóm tắt ban đầu có thể ghi lỗi riêng trong khi kết quả nhận dạng vẫn được giữ và phiên hoàn tất. Giao diện cần phân biệt lỗi xử lý chính, lỗi tóm tắt và trạng thái tóm tắt lỗi thời.

### 3.9.2. Điểm tin cậy và ngân sách soát

Điểm heuristic được tổng hợp từ các tín hiệu khả dụng: tín hiệu ASR khi engine cung cấp, dấu hiệu không có tiếng nói, lặp văn bản, chồng lấn, độ phân biệt người nói và thời lượng. Tín hiệu thiếu được loại khỏi phép tổng hợp và trọng số còn lại được chuẩn hóa. Điểm số dùng để xếp mức ưu tiên soát; nó không phải xác suất đúng đã được hiệu chỉnh.

Cấu hình hiện hành đặt ngân sách soát mục tiêu bằng 20% tổng thời lượng các lượt nói dự đoán. Các lượt được chọn theo điểm từ thấp đến cao trong ngân sách, loại trừ lượt backchannel khỏi danh sách ứng viên thông thường. Các lượt có dấu hiệu lặp hoặc cụm ảo giác đã biết có thể bị buộc đánh dấu, làm tỷ lệ soát thực tế vượt mục tiêu. Do đó, đánh giá phải ghi tỷ lệ thực tế và không khẳng định mọi tệp đều được chọn đúng 20%.

DiCoW không cung cấp đầy đủ cùng nhóm tín hiệu như baseline. Việc dùng chung hợp đồng đầu ra không làm cho điểm của hai engine tự động trở thành cùng một thang đã hiệu chỉnh. Kết quả nghiên cứu cần phân biệt cấu hình, tín hiệu khả dụng và tập hiệu chỉnh.

### 3.9.3. Bản sửa, phiên bản và biên bản lỗi thời

Thay đổi transcript hoặc trạng thái đã soát được lưu cùng việc tăng revision và lịch sử chỉnh sửa phù hợp. Khi nội dung hoặc thông tin người nói thay đổi, biên bản dựa trên phiên bản cũ cần được tạo lại. Khi chỉ xác nhận đã soát, hệ thống có thể đồng bộ summary_revision nếu tóm tắt đang phù hợp; thao tác này không được làm sống lại một tóm tắt vốn đã lỗi thời.

Kết quả xuất và yêu cầu tạo lại biên bản đều sử dụng transcript đã hợp nhất bản sửa. Các dẫn chiếu của tóm tắt gắn với mã lượt nguồn để tra lại thời gian, người nói và nội dung. Tính hợp lệ về cấu trúc và sự tồn tại của lượt nguồn là điều kiện cần; người dùng vẫn kiểm tra xem kết luận có được nội dung nguồn hỗ trợ hay không.

## 3.10. Thiết kế giao diện và hợp đồng API

### 3.10.1. Các khu vực giao diện

Giao diện được tổ chức theo ba nhóm công việc trong Bảng 3.9. Các nhóm này mô tả chức năng và dữ liệu cần hiển thị, không bắt buộc mỗi nhóm là một trang web riêng biệt.

Bảng 3.9. Chức năng của các khu vực giao diện

| Khu vực | Thông tin hiển thị | Thao tác chính |
|---|---|---|
| Danh sách và tải ghi âm | Tệp, tiêu đề, trạng thái, tiến trình, lỗi | Chọn tệp, tải lên, chọn phiên, thử lại khi phù hợp |
| Transcript và soát sửa | Audio, thời gian, người nói, nội dung, cờ và lý do | Nghe, sửa, đặt tên/gán người nói, xác nhận đã soát, lưu |
| Biên bản và xuất | Ý chính, quyết định, công việc, nguồn, trạng thái cập nhật | Tạo lại khi bật LLM, kiểm tra nguồn, chọn định dạng xuất |

Thông báo trạng thái cần hướng tới thao tác tiếp theo: chọn tệp khác khi upload không hợp lệ, tải lại khi xung đột phiên bản, tạo lại khi biên bản lỗi thời. Mã kỹ thuật nội bộ của runtime hoặc callback tiến trình không cần trở thành thao tác mà người sử dụng phải hiểu để hoàn thành công việc.

### 3.10.2. Các API phục vụ luồng chính

Bảng 3.10. Hợp đồng API ở mức chức năng

| Phương thức và đường dẫn | Trách nhiệm | Ca sử dụng |
|---|---|---|
| POST /api/jobs | Nhận tệp multipart và trả mã phiên | UC01 |
| GET /api/jobs | Đọc danh sách phiên | UC01, UC02 |
| GET /api/jobs/{id} | Đọc trạng thái và tiến trình | UC01 |
| GET /api/jobs/{id}/result | Đọc kết quả hợp nhất và phiên bản | UC02, UC03 |
| GET /api/jobs/{id}/audio | Phục vụ ghi âm để nghe lại | UC02 |
| PATCH /api/jobs/{id}/turns/{turn_id} | Lưu văn bản, trạng thái soát hoặc người nói | UC02 |
| POST /api/jobs/{id}/summary | Đưa yêu cầu tạo biên bản vào hàng chờ | UC03 |
| GET /api/jobs/{id}/export | Xuất tệp theo tham số fmt | UC04 |
| POST /api/jobs/{id}/retry | Đưa phiên failed về hàng chờ khi hợp lệ | UC01 |

Upload và yêu cầu tạo lại tóm tắt trả HTTP 202 khi được tiếp nhận. Các trường hợp chưa có kết quả hoặc xung đột trả phản hồi phù hợp để giao diện yêu cầu chờ/tải lại. Danh mục trên chỉ giữ API liên quan luồng chính; các route metadata, lịch sử, gộp người nói và hỏi đáp bổ trợ không làm tăng số ca sử dụng tổng quát. UC05–UC06 sử dụng công cụ dòng lệnh và đầu ra dữ liệu nghiên cứu.

## 3.11. Truy vết yêu cầu và tiêu chí kiểm tra thiết kế

Bảng 3.11 liên kết yêu cầu với mô hình và kịch bản kiểm tra. Các kịch bản là tiêu chí xác nhận thiết kế khi kiểm thử; bảng không thay thế kết quả chạy thực tế hoặc khẳng định các chỉ tiêu chất lượng đã đạt.

Bảng 3.11. Truy vết yêu cầu, thiết kế và kiểm tra

| Yêu cầu | Mô hình liên quan | Kịch bản kiểm tra |
|---|---|---|
| YC01 | UC01, Hình 3.2, 3.3, 3.5 | Tệp hợp lệ/rỗng/sai định dạng/quá giới hạn; lỗi xử lý; thử lại |
| YC02 | Lượt nói, M2–M4, Hình 3.4–3.5 | Kết quả có ID, người nói, thời gian và nội dung; đánh giá bằng tham chiếu |
| YC03 | M5, thuộc tính cờ trên lượt | Có lý do; xử lý tín hiệu thiếu; ghi tỷ lệ soát thực tế |
| YC04 | UC02, Hình 3.6, 3.8 | Sửa và đọc lại; xung đột phiên bản; giữ bản gốc |
| YC05 | UC03, Hình 3.7 | Dùng bản đã sửa; lỗi LLM; nguồn không hợp lệ; kết quả lỗi thời |
| YC06 | UC04, hợp đồng xuất | Xuất sau sửa; khác biệt SRT với biên bản; cảnh báo tóm tắt lỗi thời |
| YC07 | UC05, dữ liệu nghiên cứu | Có nguồn, nhãn phù hợp, cấu hình sinh và chia tập |
| YC08 | UC06, thước đo nghiên cứu | Đúng quy ước chấm; so sánh cùng dữ liệu và phân biệt engine |

Thiết kế tập trung vào một luồng làm việc có thể theo dõi và kiểm tra: nhận ghi âm, tạo transcript, ưu tiên đoạn cần soát, lưu sửa và xuất kết quả. Tám sơ đồ trình bày các góc nhìn bổ sung cho nhau; các trường dữ liệu, điều kiện lỗi và quy tắc nhất quán được mô tả trong văn bản để sơ đồ giữ được độ rõ ràng khi đưa vào báo cáo.
