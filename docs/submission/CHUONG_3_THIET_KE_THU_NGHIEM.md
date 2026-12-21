# CHƯƠNG 3. THIẾT KẾ HỆ THỐNG VÀ THỬ NGHIỆM

Chương này trình bày việc xây dựng sản phẩm từ giải pháp ở Chương 2, gồm yêu cầu, thiết kế, giao diện, triển khai, kiểm thử và kết quả thực nghiệm.

## 3.1. Yêu cầu của sản phẩm

### 3.1.1. User story

Người dùng của sản phẩm là người cần biên bản sau một cuộc họp nhóm: thư ký, trưởng nhóm hoặc một thành viên được giao ghi chép. Họ không quan tâm mô hình nào được dùng, mà cần biết ai đã nói gì, nhóm đã quyết định gì, ai nhận việc gì, và đoạn nào nên nghe lại trước khi gửi biên bản. Yêu cầu được viết thành user story theo mẫu "Là …, tôi muốn …, để …", mỗi story kèm tiêu chí chấp nhận dùng để kiểm thử ở Mục 3.5. Bảng 3.1 liệt kê chín user story của sản phẩm.

Bảng 3.1. User story và tiêu chí chấp nhận

| ID | User story | Tiêu chí chấp nhận | Ưu tiên |
|---|---|---|---|
| US01 | Là người ghi biên bản, tôi muốn tải bản ghi cuộc họp lên và biết khi nào xử lý xong, để không phải ngồi chờ trước màn hình. | Nhận WAV, MP3, M4A đến 200 MB; từ chối tệp khác kèm lý do. Hiển thị bước đang chạy, phần trăm và thời gian còn lại. Khi lỗi, báo lý do và cho thử lại. | Bắt buộc |
| US02 | Là người ghi biên bản, tôi muốn đọc bản chép lời theo người nói và bấm vào một lượt để nghe lại, để đối chiếu lời với âm thanh. | Mỗi lượt có người nói, mốc thời gian và nội dung. Bấm lượt thì phát đúng đoạn đó; lượt đang phát được tô nổi bật. Tìm được lượt theo từ khóa. | Bắt buộc |
| US03 | Là người ghi biên bản, tôi muốn hệ thống chỉ ra những đoạn có khả năng sai, để chỉ nghe lại một phần thay vì cả cuộc họp. | Lượt cần soát được đánh dấu kèm lý do. Chế độ soát đi lần lượt qua các đoạn mà biên bản dựa vào, phát kèm 1 giây trước và sau, cho chọn "Đúng rồi", "Sửa lời" hoặc "Bỏ qua". | Bắt buộc |
| US04 | Là người ghi biên bản, tôi muốn sửa lời và gán lại người nói của một lượt, để bản chép lời đúng trước khi gửi đi. | Lưu được nội dung và người nói mới; vẫn xem được bản ban đầu của mô hình. Nếu người khác đã sửa trước, hệ thống báo xung đột thay vì ghi đè. | Bắt buộc |
| US05 | Là người ghi biên bản, tôi muốn nghe thử từng giọng rồi đặt tên, và gộp hai giọng của cùng một người, để biên bản ghi đúng tên người nhận việc thay vì "SPEAKER_00". | Mỗi giọng có mẫu nghe thử, tỷ lệ thời lượng nói và câu tiêu biểu. Đổi tên áp dụng cho mọi lượt; gộp giọng chuyển toàn bộ lượt sang người được chọn và ghi vào lịch sử. | Bắt buộc |
| US06 | Là trưởng nhóm, tôi muốn có biên bản gồm quyết định, việc cần làm và tóm tắt, mỗi ý có dẫn chứng tới lời nói gốc, để kiểm tra nhanh biên bản có đúng không. | Mỗi ý kèm mốc thời gian nguồn; bấm mốc thì nhảy tới lượt và phát âm thanh. Nguồn chưa được soát mang nhãn "Nguồn chưa rõ". Khi bản chép lời đổi sau khi tạo, biên bản bị báo là cũ và tạo lại được theo mẫu họp dự án, standup hoặc họp khách hàng. | Bắt buộc |
| US07 | Là trưởng nhóm, tôi muốn gán người làm, hạn chót, đánh dấu hoàn thành cho từng việc và chốt biên bản, để cả nhóm có một danh sách việc thống nhất. | Sửa được người làm và hạn chót; người làm hoặc hạn chót không được nêu trong cuộc họp thì để trống, không đoán. Biên bản đã chốt hiển thị trạng thái "Đã chốt" trong thư viện. | Nên có |
| US08 | Là thành viên vắng họp, tôi muốn hỏi bằng câu tự nhiên về nội dung cuộc họp và nhận câu trả lời có trích dẫn, để không phải nghe lại toàn bộ. | Câu trả lời kèm lượt nguồn nghe lại được. Khi không có bằng chứng, hệ thống nói không tìm thấy thay vì bịa. Câu trả lời cũ được đánh dấu khi bản chép lời đã thay đổi. | Nên có |
| US09 | Là người ghi biên bản, tôi muốn xuất kết quả ra PDF, Markdown hoặc phụ đề SRT, để gửi cho nhóm hoặc gắn vào video. | Tệp xuất phản ánh bản đã sửa. Biên bản cũ không được xuất như nội dung hiện hành. Sao chép được danh sách việc cần làm. | Bắt buộc |

US06 và US08 cần một dịch vụ LLM. Khi LLM chưa được cấu hình, US01–US05 và US09 vẫn hoạt động đầy đủ trên bản chép lời. Hình 3.1 tổng hợp các user story dưới dạng biểu đồ ca sử dụng.

![Hình 3.1. Các chức năng chính của sản phẩm](diagrams/01-use-case.png)

Hình 3.1 cho thấy chín chức năng của người dùng, ứng với các user story US01–US09; dịch vụ LLM bên ngoài tham gia tạo biên bản và hỏi đáp.

### 3.1.2. Yêu cầu phi chức năng

Ngoài chức năng, sản phẩm phải đáp ứng bốn nhóm yêu cầu phi chức năng ở Bảng 3.2; cột cuối nêu cách kiểm chứng từng yêu cầu.

Bảng 3.2. Yêu cầu phi chức năng

| Nhóm | Yêu cầu | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | Xử lý nhanh hơn thời gian thực (RTF < 1) trên GPU 4 GB; bộ nhớ GPU vừa 4 GB | Đo thời gian và bộ nhớ đỉnh trên cuộc họp thật (Mục 3.9) |
| Toàn vẹn dữ liệu | Kết quả gốc của mô hình không bị ghi đè; mọi sửa đổi có lịch sử | Sửa, tải lại trang, khởi động lại ứng dụng rồi đối chiếu bản gốc |
| Dễ dùng | Người dùng biết nên nghe lại đoạn nào và vì sao; hoạt động được trên điện thoại | Kịch bản soát trên giao diện máy tính và điện thoại (Mục 3.5) |
| Triển khai | Chạy được bằng một lệnh trên máy có Docker, có bản CPU và GPU | Dựng và kiểm tra Docker Compose (Mục 3.4) |

## 3.2. Thiết kế hệ thống

### 3.2.1. Luồng sử dụng

Hình 3.2 thể hiện các bước người dùng đi qua, từ khi tải bản ghi đến khi xuất biên bản.

![Hình 3.2. Luồng sử dụng sản phẩm](figures/3-2-luong-su-dung.png)

Sau khi tải bản ghi lên và chờ hệ thống xử lý, người dùng đặt tên cho từng người nói trước, vì tên này được dùng trong biên bản và danh sách việc. Tiếp theo là vòng soát: hệ thống lần lượt đưa ra các đoạn cần nghe lại để người dùng xác nhận hoặc sửa. Nếu bản chép lời thay đổi sau khi biên bản đã được tạo, người dùng tạo lại biên bản từ bản đã sửa rồi mới chốt và xuất.

### 3.2.2. Kiến trúc

Kiến trúc của hệ thống được thể hiện ở Hình 3.3.

![Hình 3.3. Kiến trúc hệ thống](diagrams/03-components.png)

Hệ thống gồm ba phần chính. Giao diện web viết bằng Next.js gọi tới API viết bằng FastAPI. Khi nhận tệp, API trả về mã phiên ngay rồi đưa phiên vào hàng chờ, còn một worker chạy nền lần lượt lấy từng phiên ra xử lý qua các bước ở Mục 2.2. Vì mỗi lúc chỉ xử lý một phiên, GPU chỉ phải chứa một mô hình lớn tại một thời điểm, phù hợp với GPU 4 GB của máy thử nghiệm.

Dữ liệu được lưu ở hai nơi. Bản ghi và kết quả gốc của mô hình nằm trong kho tệp, còn trạng thái phiên, các bản sửa, tên người nói và lịch sử chỉnh sửa nằm trong SQLite. Khi hiển thị, hệ thống ghép kết quả gốc với các bản sửa, nên thao tác của người dùng không ghi đè lên đầu ra của mô hình. Mỗi lần người dùng sửa, bản chép lời được tăng số phiên bản. Biên bản và câu trả lời hỏi đáp ghi lại phiên bản mà chúng dựa vào, nhờ đó hệ thống biết khi nào chúng đã cũ. Cách này cũng giúp phát hiện hai người cùng sửa một lượt: bản sửa gửi lên từ một phiên bản đã cũ sẽ bị từ chối thay vì ghi đè.

### 3.2.3. Luồng xử lý một bản ghi

Hình 3.4 thể hiện trình tự xử lý một bản ghi, từ khi tải lên đến khi có biên bản.

![Hình 3.4. Trình tự xử lý một bản ghi](diagrams/05-sequence-processing.png)

Sau khi tải lên, giao diện định kỳ hỏi API về trạng thái phiên và hiển thị bước đang chạy, nên người dùng có thể rời trang trong lúc chờ. Trong worker, bước phân người nói tạo ra khoảng thời gian nói của từng người; bước phiên âm dựa vào đó dựng mặt nạ và cho DiCoW chép lời lần lượt từng người; bước đánh dấu chấm điểm và chọn lượt cần soát; bước tạo biên bản chỉ chạy khi có cấu hình LLM.

## 3.3. Giao diện sản phẩm

Các hình dưới đây được chụp từ ứng dụng khi xử lý một cuộc họp mẫu dài 2 phút có ba người nói. Hình 3.5 và Hình 3.6 là hai màn hình người dùng gặp đầu tiên.

![Hình 3.5. Màn hình tải bản ghi](figures/3-ui-01-upload.png)

Màn hình đầu liệt kê các cuộc họp đã xử lý và có vùng kéo thả để tải bản ghi mới, kèm ba bước người dùng sẽ đi qua.

![Hình 3.6. Màn hình theo dõi tiến trình xử lý](figures/3-ui-02-processing.png)

Trong lúc xử lý, thanh tiến trình cho biết bước nào đang chạy và thời gian còn lại ước tính (US01).

Sau khi xử lý xong, người dùng làm việc chủ yếu trên màn hình ở Hình 3.7.

![Hình 3.7. Màn hình làm việc chính](figures/3-ui-03-workspace.png)

Bên trái là biên bản, gồm quyết định và việc cần làm. Mỗi ý có mốc thời gian nguồn để bấm nghe lại, và ý nào dựa trên đoạn chưa soát thì mang nhãn "Nguồn chưa rõ" (US06, US07). Bên phải là bản chép lời theo người nói, trong đó lượt cần soát được gạch chân chấm (US02, US03). Phía dưới là trình phát có dải màu cho biết ai nói lúc nào.

Bấm "Soát ngay" sẽ mở chế độ soát ở Hình 3.8.

![Hình 3.8. Chế độ soát các đoạn cần nghe lại](figures/3-ui-04-review.png)

Chế độ soát lần lượt hiện từng đoạn được đánh dấu, ưu tiên những đoạn mà biên bản dựa vào, và cho biết đoạn đó ảnh hưởng tới mục nào của biên bản. Đoạn được phát kèm một chút âm thanh trước và sau cùng câu liền kề để người dùng nắm ngữ cảnh. Người dùng xác nhận hoặc sửa chỉ bằng một phím (US03).

Hình 3.9 và Hình 3.10 là hai thao tác chỉnh sửa.

![Hình 3.9. Sửa một lượt nói](figures/3-ui-05-edit.png)

Người dùng sửa chữ hoặc đổi người nói của một lượt ngay trong bản chép lời (US04).

![Hình 3.10. Đặt tên và gộp người nói](figures/3-ui-06-speakers.png)

Ở bước đặt tên, mỗi giọng có nút nghe thử, tỷ lệ thời lượng nói và một câu tiêu biểu để người dùng nhận ra. Nếu một người bị tách nhầm thành hai giọng, người dùng gộp lại bằng mục "Cùng một người với giọng khác?" (US05).

Cuối cùng là hỏi đáp và xuất kết quả (Hình 3.11 và Hình 3.12).

![Hình 3.11. Hỏi đáp về nội dung cuộc họp](figures/3-ui-07-ask.png)

Câu trả lời kèm các lượt nói nguồn có thể bấm để nghe lại; câu trả lời dựa trên đoạn chưa soát mang nhãn "Cần xác nhận" (US08).

![Hình 3.12. Xuất kết quả và tạo lại biên bản](figures/3-ui-08-export.png)

Menu cho phép xuất PDF, Markdown, phụ đề SRT, sao chép danh sách việc, chọn mẫu và tạo lại biên bản (US06, US09).

## 3.4. Đóng gói và triển khai

### 3.4.1. Cơ sở

Hệ thống được đóng gói bằng container. Mỗi container chứa ứng dụng cùng các thư viện nó cần và chạy như một tiến trình riêng, nhẹ hơn máy ảo vì dùng chung nhân hệ điều hành với máy chủ. Docker Compose cho phép mô tả nhiều container trong một tệp cấu hình và để chúng gọi nhau qua mạng nội bộ. Khi đưa ra Internet, ứng dụng đứng sau một reverse proxy (Caddy) lo việc kết nối HTTPS.

### 3.4.2. Đóng gói của hệ thống

Hệ thống được đóng gói thành hai dịch vụ (Bảng 3.3). Dịch vụ api chứa API, worker và các mô hình, cùng một môi trường Python riêng cho DiCoW để tránh xung đột thư viện; dịch vụ này có hai bản dựng, một cho máy chỉ có CPU và một dùng GPU. Dịch vụ web chứa giao diện Next.js.

Bảng 3.3. Các dịch vụ trong Docker Compose

| Dịch vụ | Nội dung | Cổng | Ghi chú |
|---|---|---|---|
| api | FastAPI, worker, DiariZen, DiCoW | 8000, chỉ trong mạng nội bộ | Lưu dữ liệu, kết quả và mô hình đã tải; tự kiểm tra trạng thái định kỳ |
| web | Giao diện Next.js | 3000, chỉ mở trong máy chủ | Chạy sau khi api sẵn sàng; chuyển các yêu cầu /api sang api |

Mô hình triển khai được thể hiện ở Hình 3.13.

![Hình 3.13. Mô hình triển khai bằng Docker Compose](diagrams/09-deployment.png)

Hai dịch vụ api và web chạy trong container và nối với nhau qua mạng nội bộ. Container api dùng được GPU của máy chủ, còn trình duyệt truy cập qua reverse proxy có HTTPS.

Ở lần chạy đầu, mô hình DiariZen và DiCoW được tải về và lưu lại, nên các lần sau không phải tải lại. Khóa truy cập dịch vụ ngoài được đọc từ tệp cấu hình riêng, không đóng gói vào image. Cổng web chỉ mở trong máy chủ, nên mọi truy cập từ Internet đều phải đi qua reverse proxy.

Bản CPU đã được dựng và chạy thử qua Docker Compose, với API, giao diện và trang triển khai đều hoạt động. Bản GPU chưa được kiểm tra trong container, nên các số đo ở Mục 3.7–3.9 được lấy khi chạy trực tiếp trên máy phát triển.

### 3.4.3. Môi trường thử nghiệm

Hệ thống được phát triển và đo trên máy tính xách tay có GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, chạy Linux. DiCoW chạy trong môi trường Python riêng, với mã nguồn của tác giả được giữ cố định ở một phiên bản. Bước tạo biên bản dùng mô hình gemini-3-flash qua giao diện tương thích OpenAI.

## 3.5. Kiểm thử chức năng

Bảng 3.4 liệt kê các bộ kiểm thử tự động và user story mà chúng kiểm tra. Kiểm thử giao diện chạy trên trình duyệt thật với API mô phỏng và tệp âm thanh mẫu, đi theo đúng các bước trong tiêu chí chấp nhận ở Bảng 3.1.

Bảng 3.4. Kết quả kiểm thử tự động (chạy ngày 30/11/2026)

| Nhóm kiểm thử | Nội dung chính | User story | Kết quả |
|---|---|---|---|
| Giao diện (Playwright) | Tải tệp, tệp sai định dạng, đang xử lý, lỗi và thử lại | US01 | Đạt |
| Giao diện (Playwright) | Nhảy tới lượt nguồn và phát, tìm kiếm, lặp đoạn, phím tắt | US02, US06 | Đạt |
| Giao diện (Playwright) | Chế độ soát: xác nhận, sửa, cập nhật biên bản theo bản sửa | US03, US06 | Đạt |
| Giao diện (Playwright) | Sửa lời và người nói, xung đột phiên bản, bản ban đầu | US04 | Đạt |
| Giao diện (Playwright) | Nghe thử giọng, đặt tên, gộp người nói, lịch sử | US05 | Đạt |
| Giao diện (Playwright) | Việc cần làm: hoàn thành, người làm, hạn chót; chốt biên bản | US07 | Đạt |
| Giao diện (Playwright) | Hỏi đáp có nguồn, không có bằng chứng, câu trả lời cũ, LLM tắt | US08 | Đạt |
| Giao diện (Playwright) | Xuất Markdown, sao chép danh sách việc; bố cục điện thoại | US09 | Đạt |
| Python (pytest), 187 ca | Tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, đánh dấu lượt cần soát, API, biên bản, hỏi đáp, xuất tệp | Tất cả | 184 đạt, 3 bỏ qua |
| Kiểm tra mã (Ruff, TypeScript) | Định dạng và kiểu | — | Đạt |

Tám nhóm kiểm thử giao diện gồm 12 kịch bản, tất cả đều đạt. Ba ca pytest bị bỏ qua vì cần môi trường chấm điểm riêng. Các kiểm thử dùng mô hình giả để kiểm tra luồng dữ liệu, không đo chất lượng nhận dạng; chất lượng được đánh giá ở các mục sau.

## 3.6. Thiết kế thực nghiệm

Thực nghiệm so sánh ba hệ: hệ chính DiariZen + DiCoW và hai hệ cắt đoạn cùng dùng PhoWhisper để chép lời, một hệ phân người nói bằng ECAPA tự cài đặt, một hệ dùng Pyannote. Cả ba chạy trên cùng tệp âm thanh, tắt bước tạo biên bản và được chấm bằng cùng thước đo. Trong các bảng, "DiCoW" chỉ hệ chính, "ECAPA" và "Pyannote" chỉ hai hệ cắt đoạn. Ràng buộc chống lặp của hai mô hình nhận dạng không hoàn toàn giống nhau, nên cần lưu ý điểm này khi so sánh chất lượng chép chữ.

Dữ liệu chính là các hội thoại ghép từ câu đọc của bộ VIVOS [10]. Mỗi hội thoại gồm 18 câu của ba người. Vì biết trước câu nào của ai và được đặt ở đâu, ta có sẵn cả lời tham chiếu lẫn nhãn người nói tham chiếu. Mỗi hội thoại được dựng ở ba mức chồng tiếng (0%, 15%, 30%) và ba mức nhiễu (sạch, SNR 15 dB, SNR 5 dB), tạo thành 9 điều kiện trên cùng một nội dung. Nhiễu được trộn theo công thức (1-1), trong đó công suất tiếng nói chỉ tính trên phần có tiếng để khoảng lặng không làm lệch mức nhiễu.

Dữ liệu ghép được chia thành hai tập với những người nói khác nhau. Tập pilot gồm 2 hội thoại (18 phiên). Tập dev gồm 4 hội thoại (30 phiên, do giới hạn thời gian chạy nên hội thoại cuối chỉ dựng ở 3 điều kiện). Mỗi phiên dài khoảng một phút. Tập dev chỉ dùng để chọn một tham số của hệ cắt đoạn và thử hiệu chỉnh trọng số đánh dấu, còn DiariZen và DiCoW giữ nguyên cấu hình gốc. Kết quả được báo cáo riêng cho từng tập. Khi so sánh ba hệ trên cả 6 hội thoại, khoảng tin cậy được ước lượng bằng bootstrap theo hội thoại, vì các điều kiện của cùng một hội thoại dùng chung nội dung.

Để kiểm tra trên dữ liệu gần với cuộc họp hơn, em dùng mô hình tổng hợp tiếng nói Kokoro [11] đọc ba kịch bản họp có từ ba đến năm người, mỗi kịch bản dựng ở bốn điều kiện: sạch, chồng tiếng, nhiễu SNR 5 dB và chồng tiếng kèm nhiễu. Ngoài ra còn có tám bản ghi cuộc họp thật dài 10–47 phút, trong đó một bản (ký hiệu COSV) có bản chép tay đầy đủ để tính WER. Các bản ghi thật chỉ dùng để đánh giá nội bộ, không công bố kèm báo cáo, và người nói được gọi bằng nhãn thay vì tên thật. Khi bật tạo biên bản, bản chép lời được gửi tới dịch vụ LLM bên ngoài, nên người dùng có thể tắt tính năng này hoặc thay bằng một mô hình chạy cục bộ.

Để trả lời RQ2, mỗi phiên được chạy hai lần với cùng mô hình nhận dạng: một lần dùng nhãn người nói do hệ thống dự đoán, một lần dùng nhãn tham chiếu (gọi là oracle). Phần cpWER giảm đi khi chuyển sang nhãn tham chiếu, ký hiệu Δ cpWER, cho biết bao nhiêu lỗi đến từ khâu phân người nói.

## 3.7. Kết quả RQ1 và RQ2: so sánh hai hướng tiếp cận

Bảng 3.5 tổng hợp kết quả trung bình của ba hệ trên hai tập. Cột "Gán nhầm" là thành phần gán nhầm người nói của DER tính ở chế độ nới (dung sai 0,25 giây, bỏ vùng nói chồng). Hình 3.14 biểu diễn cpWER theo từng điều kiện, gộp cả hai tập.

Bảng 3.5. Kết quả trung bình của ba hệ trên dữ liệu ghép từ VIVOS

| Hệ | Tập | DER chặt | Gán nhầm (nới) | WER | cpWER | cpWER oracle | Δ cpWER | Đếm đúng người |
|---|---|---|---|---|---|---|---|---|
| DiCoW | pilot | 0,371 | 0,075 | 0,221 | 0,399 | 0,235 | +0,164 | 13/18 |
| ECAPA | pilot | 0,330 | 0,053 | 0,177 | 0,270 | 0,211 | +0,058 | 7/18 |
| Pyannote | pilot | 0,393 | 0,132 | 0,163 | 0,443 | 0,211 | +0,232 | 11/18 |
| DiCoW | dev | 0,290 | 0,127 | 0,253 | 0,488 | 0,243 | +0,244 | 29/30 |
| ECAPA | dev | 0,453 | 0,286 | 0,258 | 0,845 | 0,235 | +0,609 | 7/30 |
| Pyannote | dev | 0,501 | 0,362 | 0,247 | 0,928 | 0,235 | +0,693 | 5/30 |

Về chất lượng chép chữ, mỗi hướng mạnh ở một vùng. Khi dùng nhãn người nói tham chiếu để loại bỏ lỗi phân người nói (Hình 3.15), PhoWhisper chép đúng hơn DiCoW ở hội thoại không chồng tiếng, với cpWER 0,105 so với 0,195. Điều này hợp lý vì PhoWhisper được tinh chỉnh riêng cho tiếng Việt. Khi mức chồng tiếng tăng lên 30%, thứ tự đảo ngược: cpWER của PhoWhisper tăng lên 0,367, còn DiCoW chỉ lên 0,292. Nguyên nhân là đoạn cắt đưa cho PhoWhisper chứa cả hai giọng, trong khi DiCoW nghe toàn bộ âm thanh cùng mặt nạ nên vẫn tách được lời người mục tiêu. Kết quả này phù hợp với nhận định của bài báo DiCoW [1].

![Hình 3.14. cpWER của ba hệ ở 9 điều kiện chồng tiếng và nhiễu](figures/4-1-cpwer-dieu-kien.png)

Mỗi nhóm cột là một điều kiện, cột càng thấp càng tốt. DiCoW (xanh dương) thấp nhất ở 7/9 điều kiện; số liệu gộp 48 phiên của hai tập pilot và dev.

![Hình 3.15. cpWER khi biết đúng người nói, theo mức chồng tiếng](figures/4-2-oracle-chong-tieng.png)

Khi không chồng tiếng, PhoWhisper sai ít hơn; khi chồng tiếng 30%, DiCoW sai ít hơn.

Về phân người nói, DiCoW ổn định nhất giữa hai tập. Trên pilot, ECAPA có cpWER thấp nhất (0,270). Sang tập dev, cả hai hệ cắt đoạn đều kém hẳn: ECAPA chỉ đếm đúng số người ở 7/30 phiên và thường gộp hai người thành một, Pyannote đếm đúng 5/30 phiên. Lúc này WER vẫn khoảng 0,25 nhưng cpWER lên tới 0,85–0,93, nghĩa là lời được chép đúng nhưng bị gán sai người. ECAPA dùng cùng một ngưỡng phân cụm cho cả hai tập, cho thấy ngưỡng cố định khó dùng chung cho những nhóm người nói khác nhau. DiariZen không phụ thuộc ngưỡng phân cụm và đếm đúng số người ở 42/48 phiên.

Xét theo từng điều kiện (Hình 3.14), DiCoW tốt nhất ở 7/9 điều kiện, hai ngoại lệ đều ở mức nhiễu SNR 5 dB. Gộp cả 6 hội thoại, DiCoW tốt hơn Pyannote một cách có ý nghĩa thống kê, với cpWER thấp hơn 0,292 (khoảng tin cậy 95% từ 0,133 đến 0,452). So với ECAPA, cpWER của DiCoW thấp hơn 0,175 nhưng khoảng tin cậy chứa 0, nên với 6 hội thoại chưa thể khẳng định DiCoW tốt hơn. Vì vậy, đề tài chọn DiCoW làm hệ chính vì kết quả ổn định giữa các nhóm người nói và xử lý nói chồng tốt hơn, chứ không phải vì nó tốt nhất ở mọi điều kiện.

Nhiễu mạnh là điểm yếu rõ nhất của cả ba hệ. Ở SNR 5 dB, WER tăng thêm 0,1–0,3 và khâu phân người nói gán nhầm nhiều hơn; cpWER của DiCoW tăng từ khoảng 0,25 ở điều kiện sạch lên 0,63–0,75. Khi có nhiễu, DiariZen hay gộp người, còn ECAPA lại hay tách một người thành nhiều cụm.

Với RQ2, trên tập dev, Δ cpWER của DiCoW là 0,244, còn của hai hệ cắt đoạn là 0,61–0,69. Như vậy ở cả ba hệ, phần lớn lỗi của bản chép lời theo người nói đến từ khâu phân người nói chứ không phải từ khâu chép chữ. Nhãn tham chiếu tính cả khoảng lặng đầu và cuối câu, nên DER luôn có một phần bỏ sót gần như cố định; vì vậy DER chỉ nên dùng để so sánh tương đối giữa các hệ.

Trên 12 phiên họp tổng hợp, xu hướng cũng tương tự (Bảng 3.6).

Bảng 3.6. Kết quả trung bình trên cuộc họp tổng hợp (12 phiên)

| Hệ | Đếm đúng người | WER | cpWER | DER chặt |
|---|---|---|---|---|
| DiCoW | 4/12 | 0,139 | 0,551 | 0,258 |
| ECAPA | 3/12 | 0,118 | 0,930 | 0,507 |
| Pyannote | 2/12 | 0,124 | 0,681 | 0,367 |

Xu hướng giống dữ liệu VIVOS: PhoWhisper chép chữ tốt hơn, nhưng DiCoW có cpWER thấp nhất nhờ phân người nói tốt hơn. Ở điều kiện sạch, DiariZen đếm đúng người ở họp 3 và 4 người; khi thêm nhiễu SNR 5 dB, cả ba hệ đều đếm sai ở mọi cuộc họp và cpWER tăng lên 0,73–0,97.

## 3.8. Kết quả RQ3: đánh dấu lượt cần soát

Với ngân sách soát 20% thời lượng nói, một lượt được coi là sai khi WER của lượt vượt 0,3. Precision P là tỷ lệ lượt sai trong các lượt được chọn, Recall R là tỷ lệ lượt sai được chọn trong toàn bộ lượt sai:

$$F_1 = \frac{2PR}{P+R}$$ (3-1)

Bảng 3.7 so sánh bốn biến thể. Cột "còn sai" là tỷ lệ từ tham chiếu vẫn sai sau khi các lượt được chọn đã được sửa đúng.

Bảng 3.7. Chất lượng đánh dấu lượt cần soát ở ngân sách 20%

| Biến thể | DiCoW pilot F1 | DiCoW pilot còn sai | DiCoW họp tổng hợp F1 | DiCoW họp tổng hợp còn sai | ECAPA pilot F1 | Pyannote pilot F1 |
|---|---|---|---|---|---|---|
| Chọn ngẫu nhiên | 0,430 | 0,331 | 0,263 | 0,505 | 0,284 | 0,257 |
| Chỉ tín hiệu ASR | 0,514 | 0,305 | 0,398 | 0,491 | 0,523 | 0,525 |
| Không dùng tín hiệu người nói | 0,560 | 0,296 | 0,496 | 0,491 | 0,647 | 0,629 |
| Đầy đủ | 0,558 | 0,295 | 0,507 | 0,462 | 0,584 | 0,562 |

Trên pilot, trước khi soát có 40,1% từ tham chiếu bị sai. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ này xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Trên họp tổng hợp, tỷ lệ giảm từ 56,8% xuống 46,2%, so với 50,5% khi chọn ngẫu nhiên. Hình 3.16 biểu diễn kết quả theo ngân sách soát.

Xác suất từng từ mà em bổ sung cho DiCoW là tín hiệu giúp biến thể chỉ dùng ASR vượt rõ chọn ngẫu nhiên; trước khi bổ sung, hai biến thể này cho kết quả như nhau. Nhóm tín hiệu người nói thì cho kết quả khác nhau giữa hai hướng. Ở hệ cắt đoạn, thêm biên phân cụm làm F1 giảm (ECAPA từ 0,647 xuống 0,584), vì khi phân cụm sai thì biên cũng không phản ánh đúng lỗi. Ở DiCoW, tín hiệu lấy từ mặt nạ STNO không làm giảm F1 trên pilot và làm F1 tăng trên họp tổng hợp, nơi lỗi lọt lời và đếm thiếu người khá phổ biến. Tuy vậy, tiêu chí đặt ra từ đầu là bản đầy đủ phải tốt hơn rõ rệt bản chỉ dùng ASR ở ít nhất 6/9 điều kiện, và kết quả chỉ đạt ở 2/9 điều kiện. Thử hiệu chỉnh trọng số trên dev cũng không cải thiện kết quả, nên hệ thống giữ trọng số mặc định. Tóm lại, cơ chế đánh dấu chọn lượt cần soát tốt hơn rõ rệt so với chọn ngẫu nhiên ở cả ba hệ, còn đóng góp riêng của tín hiệu người nói cần thêm dữ liệu để khẳng định.

![Hình 3.16. Tỷ lệ từ còn sai theo phần thời lượng được soát](figures/4-3-rui-ro-ty-le-soat.png)

Trục ngang là phần thời lượng được nghe lại, trục dọc là tỷ lệ từ còn sai. Các đường chọn theo tín hiệu tin cậy nằm dưới đường chọn ngẫu nhiên, nhất là quanh mức 20%.

## 3.9. Cuộc họp thật, biên bản và hiệu năng

Trên bản ghi COSV dài 46,9 phút có bản chép tay, DiCoW đạt WER 29,17%, thấp hơn PhoWhisper chạy trên cùng nhãn người nói (36,48%). Với bảy cuộc họp thật còn lại, lỗi nghiêm trọng nhất là DiCoW lặp đi lặp lại một cụm từ hàng trăm lần, gặp ở 3/7 cuộc họp. Ràng buộc chống lặp nêu ở Mục 2.2 đã loại bỏ hiện tượng này mà gần như không làm tăng WER. Các lỗi còn lại là đếm thiếu người ở cuộc họp đông người và nhận sai tên riêng, thuật ngữ, ví dụ "phai" thay cho "file", "report" thay cho "repo". Đây cũng là lý do giao diện cho phép nhập trước danh sách người dự họp để gợi ý tên.

Biên bản được tạo bằng gemini-3-flash trên năm cuộc họp thật và được em đối chiếu thủ công với bản ghi. Các biên bản nắm được những quyết định và việc cần làm chính, và em không thấy trường hợp nào bịa ra người phụ trách hay thời hạn. Đây mới là đánh giá định tính, chưa có thang chấm. Lỗi trong biên bản chủ yếu bắt nguồn từ lỗi nhận dạng tên và thuật ngữ chứ không phải do LLM.

Về hiệu năng, trên RTX 3050 Laptop 4 GB, hệ chính xử lý một cuộc họp 15 phút trong khoảng 3,5–4 phút (RTF 0,22–0,26), trong đó phân người nói chiếm phần lớn thời gian. Bộ nhớ GPU dùng tối đa khoảng 2,2 GB. Cả hai chỉ số đều đạt yêu cầu ở Bảng 3.2.
