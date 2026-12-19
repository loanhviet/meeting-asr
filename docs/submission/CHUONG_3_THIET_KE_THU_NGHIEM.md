# CHƯƠNG 3. THIẾT KẾ HỆ THỐNG VÀ THỬ NGHIỆM

Chương 2 đã trình bày giải pháp nhận dạng: phân người nói bằng DiariZen, phiên âm theo người nói mục tiêu bằng DiCoW và chọn lượt cần soát theo điểm tin cậy. Chương này đưa giải pháp đó vào một sản phẩm dùng được. Mục 3.1 xác định yêu cầu dưới dạng user story; Mục 3.2–3.3 trình bày thiết kế và giao diện; Mục 3.4 mô tả cách đóng gói và triển khai; Mục 3.5–3.9 trình bày kiểm thử và kết quả thực nghiệm.

## 3.1. Yêu cầu của sản phẩm

### 3.1.1. User story

Người dùng của sản phẩm là người cần biên bản sau một cuộc họp nhóm: thư ký, trưởng nhóm hoặc một thành viên được giao ghi chép. Họ không quan tâm mô hình nào được dùng, mà cần biết ai đã nói gì, nhóm đã quyết định gì, ai nhận việc gì, và đoạn nào nên nghe lại trước khi gửi biên bản. Yêu cầu được viết thành user story theo mẫu "Là …, tôi muốn …, để …", mỗi story kèm tiêu chí chấp nhận dùng để kiểm thử ở Mục 3.5.

Bảng 3.1. User story và tiêu chí chấp nhận

| ID | User story | Tiêu chí chấp nhận | Ưu tiên |
|---|---|---|---|
| US01 | Là người ghi biên bản, tôi muốn tải bản ghi cuộc họp lên và biết khi nào xử lý xong, để không phải ngồi chờ trước màn hình. | Nhận WAV, MP3, M4A đến 200 MB; từ chối tệp khác kèm lý do. Hiển thị bước đang chạy, phần trăm và thời gian còn lại. Khi lỗi, báo lý do và cho thử lại. | Bắt buộc |
| US02 | Là người ghi biên bản, tôi muốn đọc transcript theo người nói và bấm vào một lượt để nghe lại, để đối chiếu lời với âm thanh. | Mỗi lượt có người nói, mốc thời gian và nội dung. Bấm lượt thì phát đúng đoạn đó; lượt đang phát được tô nổi bật. Tìm được lượt theo từ khóa. | Bắt buộc |
| US03 | Là người ghi biên bản, tôi muốn hệ thống chỉ ra những đoạn có khả năng sai, để chỉ nghe lại một phần thay vì cả cuộc họp. | Lượt cần soát được đánh dấu kèm lý do. Chế độ soát đi lần lượt qua các đoạn mà biên bản dựa vào, phát kèm 1 giây trước và sau, cho chọn "Đúng rồi", "Sửa lời" hoặc "Bỏ qua". | Bắt buộc |
| US04 | Là người ghi biên bản, tôi muốn sửa lời và gán lại người nói của một lượt, để transcript đúng trước khi gửi đi. | Lưu được nội dung và người nói mới; vẫn xem được bản ban đầu của mô hình. Nếu người khác đã sửa trước, hệ thống báo xung đột thay vì ghi đè. | Bắt buộc |
| US05 | Là người ghi biên bản, tôi muốn nghe thử từng giọng rồi đặt tên, và gộp hai giọng của cùng một người, để biên bản ghi đúng tên người nhận việc thay vì "SPEAKER_00". | Mỗi giọng có mẫu nghe thử, tỷ lệ thời lượng nói và câu tiêu biểu. Đổi tên áp dụng cho mọi lượt; gộp giọng chuyển toàn bộ lượt sang người được chọn và ghi vào lịch sử. | Bắt buộc |
| US06 | Là trưởng nhóm, tôi muốn có biên bản gồm quyết định, việc cần làm và tóm tắt, mỗi ý có dẫn chứng tới lời nói gốc, để kiểm tra nhanh biên bản có đúng không. | Mỗi ý kèm mốc thời gian nguồn; bấm mốc thì nhảy tới lượt và phát âm thanh. Nguồn chưa được soát mang nhãn "Nguồn chưa rõ". Khi transcript đổi sau khi tạo, biên bản bị báo là cũ và tạo lại được theo mẫu họp dự án, standup hoặc họp khách hàng. | Bắt buộc |
| US07 | Là trưởng nhóm, tôi muốn gán người làm, hạn chót, đánh dấu hoàn thành cho từng việc và chốt biên bản, để cả nhóm có một danh sách việc thống nhất. | Sửa được người làm và hạn chót; người làm hoặc hạn chót không được nêu trong cuộc họp thì để trống, không đoán. Biên bản đã chốt hiển thị trạng thái "Đã chốt" trong thư viện. | Nên có |
| US08 | Là thành viên vắng họp, tôi muốn hỏi bằng câu tự nhiên về nội dung cuộc họp và nhận câu trả lời có trích dẫn, để không phải nghe lại toàn bộ. | Câu trả lời kèm lượt nguồn nghe lại được. Khi không có bằng chứng, hệ thống nói không tìm thấy thay vì bịa. Câu trả lời cũ được đánh dấu khi transcript đã thay đổi. | Nên có |
| US09 | Là người ghi biên bản, tôi muốn xuất kết quả ra PDF, Markdown hoặc phụ đề SRT, để gửi cho nhóm hoặc gắn vào video. | Tệp xuất phản ánh bản đã sửa. Biên bản cũ không được xuất như nội dung hiện hành. Sao chép được danh sách việc cần làm. | Bắt buộc |

US06 và US08 cần một dịch vụ LLM. Khi LLM chưa được cấu hình, US01–US05 và US09 vẫn hoạt động đầy đủ trên transcript. Hình 3.1 tổng hợp các user story dưới dạng biểu đồ ca sử dụng.

![Hình 3.1. Tổng quan chức năng theo user story](diagrams/01-use-case.png)

### 3.1.2. Yêu cầu phi chức năng

Bảng 3.2. Yêu cầu phi chức năng

| Nhóm | Yêu cầu | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | Xử lý nhanh hơn thời gian thực (RTF < 1) trên GPU 4 GB; bộ nhớ GPU vừa 4 GB | Đo thời gian và bộ nhớ đỉnh trên cuộc họp thật (Mục 3.9) |
| Toàn vẹn dữ liệu | Kết quả gốc của mô hình không bị ghi đè; mọi sửa đổi có lịch sử | Sửa, tải lại trang, khởi động lại ứng dụng rồi đối chiếu bản gốc |
| Dễ dùng | Người dùng biết nên nghe lại đoạn nào và vì sao; hoạt động được trên điện thoại | Kịch bản soát trên giao diện máy tính và điện thoại (Mục 3.5) |
| Triển khai | Chạy được bằng một lệnh trên máy có Docker, có bản CPU và GPU | Dựng và kiểm tra Docker Compose (Mục 3.4) |

## 3.2. Thiết kế hệ thống

### 3.2.1. Luồng sử dụng

Hình 3.2 mô tả hành trình của người dùng từ khi tải bản ghi đến khi xuất biên bản. Sau khi hệ thống xử lý xong, người dùng đặt tên người nói trước, vì tên được dùng trong biên bản và danh sách việc. Tiếp theo là vòng soát: hệ thống đưa ra từng đoạn cần nghe lại, người dùng xác nhận hoặc sửa. Nếu transcript thay đổi sau khi biên bản đã được tạo, người dùng tạo lại biên bản từ bản đã sửa rồi mới chốt và xuất.

![Hình 3.2. Luồng sử dụng sản phẩm](diagrams/02-activity.png)

### 3.2.2. Kiến trúc

Hình 3.3 thể hiện kiến trúc của hệ thống. Giao diện Next.js gọi API FastAPI qua HTTP. API nhận tệp, trả mã phiên ngay và đưa phiên vào hàng chờ; worker chạy nền lấy từng phiên và xử lý tuần tự qua sáu khối M1–M6 đã trình bày ở Chương 2. Việc xử lý tuần tự giúp chỉ một mô hình nằm trên GPU tại một thời điểm, phù hợp với GPU 4 GB.

![Hình 3.3. Kiến trúc hệ thống và các khối xử lý](diagrams/03-components.png)

Dữ liệu được chia làm hai phần. Kho tệp giữ bản ghi và kết quả gốc của mô hình (transcript, RTTM, biên bản). SQLite giữ trạng thái phiên, các bản sửa, tên người nói và lịch sử chỉnh sửa. Khi hiển thị, hệ thống ghép kết quả gốc với các bản sửa, nên thao tác của người dùng không bao giờ ghi đè đầu ra của mô hình. Mỗi lần sửa nội dung hoặc người nói làm tăng số phiên bản của transcript. Biên bản và câu trả lời hỏi đáp lưu số phiên bản mà chúng được tạo ra; nếu số này nhỏ hơn phiên bản hiện tại thì kết quả bị báo là cũ. Cùng cơ chế này dùng để phát hiện hai người cùng sửa một lượt: bản sửa gửi kèm phiên bản đang xem, và bị từ chối nếu phiên bản đó đã cũ.

### 3.2.3. Luồng xử lý một bản ghi

Hình 3.4 mô tả trình tự xử lý một bản ghi. Giao diện hỏi trạng thái định kỳ và hiển thị bước đang chạy, giúp người dùng có thể rời trang trong lúc chờ. Bên trong worker, M2 tạo RTTM, M3 dựng mặt nạ STNO từ RTTM rồi giải mã DiCoW lần lượt cho từng người nói; M5 chấm điểm tin cậy và chọn lượt cần soát; M6 chỉ chạy khi LLM được bật.

![Hình 3.4. Trình tự xử lý một bản ghi](diagrams/05-sequence-processing.png)

## 3.3. Giao diện sản phẩm

Giao diện được thiết kế quanh một câu hỏi: người dùng còn phải làm gì với cuộc họp này. Các hình dưới đây chụp từ ứng dụng, chạy với một cuộc họp mẫu dài 2 phút gồm ba giọng.

Màn hình đầu (Hình 3.5) là thư viện cuộc họp và vùng kéo thả tệp, kèm ba bước người dùng sẽ đi qua. Trong lúc xử lý (Hình 3.6), thanh tiến trình hiển thị sáu bước tương ứng M1–M6 và thời gian còn lại ước tính (US01).

![Hình 3.5. Thư viện cuộc họp và tải bản ghi (US01)](figures/3-ui-01-upload.png)

![Hình 3.6. Tiến trình xử lý theo từng bước (US01)](figures/3-ui-02-processing.png)

Hình 3.7 là màn hình làm việc chính. Bên trái là biên bản, gồm quyết định và việc cần làm; mỗi ý có mốc thời gian nguồn để bấm nghe lại, nguồn chưa được soát mang nhãn "Nguồn chưa rõ" (US06, US07). Bên phải là transcript theo người nói; lượt cần soát được gạch chân chấm (US02, US03). Dưới cùng là trình phát có dải màu thể hiện ai nói lúc nào. Băng thông báo phía trên cho biết bao nhiêu mục của biên bản dựa trên đoạn nghe chưa rõ.

![Hình 3.7. Màn hình làm việc: biên bản có dẫn chứng và transcript (US02, US06, US07)](figures/3-ui-03-workspace.png)

Bấm "Soát ngay" mở chế độ soát (Hình 3.8). Thay vì đi qua mọi lượt bị gắn cờ, chế độ này ưu tiên các đoạn mà biên bản dựa vào và cho biết đoạn đó ảnh hưởng tới mục nào của biên bản. Đoạn được phát kèm 1 giây trước và sau, có câu liền trước và liền sau để người dùng nắm ngữ cảnh. Mỗi đoạn chỉ cần một phím: Enter để xác nhận, E để sửa (US03).

![Hình 3.8. Chế độ soát các đoạn cần nghe lại (US03)](figures/3-ui-04-review.png)

Hình 3.9 là thao tác sửa một lượt ngay trong transcript, có thể đổi cả nội dung lẫn người nói (US04). Hình 3.10 là bước đặt tên người nói: mỗi giọng có nút nghe thử, tỷ lệ thời lượng nói và một câu tiêu biểu; giọng bị tách nhầm thành hai người được gộp lại bằng mục "Cùng một người với giọng khác?" (US05).

![Hình 3.9. Sửa nội dung và người nói của một lượt (US04)](figures/3-ui-05-edit.png)

![Hình 3.10. Đặt tên và gộp người nói (US05)](figures/3-ui-06-speakers.png)

Hình 3.11 là khung hỏi đáp: câu trả lời mang nhãn "Cần xác nhận" khi nguồn chưa được soát và kèm lượt nguồn bấm nghe được (US08). Hình 3.12 là menu xuất PDF, Markdown, SRT, sao chép danh sách việc, chọn mẫu và tạo lại biên bản (US06, US09).

![Hình 3.11. Hỏi đáp về cuộc họp có trích dẫn (US08)](figures/3-ui-07-ask.png)

![Hình 3.12. Xuất kết quả và tạo lại biên bản (US06, US09)](figures/3-ui-08-export.png)

## 3.4. Đóng gói và triển khai

### 3.4.1. Cơ sở

**Container.** Một container đóng gói ứng dụng cùng toàn bộ thư viện và cấu hình nó cần, chạy như một tiến trình cô lập trên nhân hệ điều hành của máy chủ [11]. Khác với máy ảo, container không mang theo hệ điều hành riêng nên khởi động nhanh và nhẹ. Container được tạo từ image, gồm nhiều lớp (layer) xếp chồng, mỗi lớp ứng với một lệnh trong Dockerfile. Lớp không đổi được dùng lại từ bộ nhớ đệm, nên đặt các bước ít thay đổi (cài thư viện) trước các bước hay thay đổi (chép mã nguồn) giúp dựng lại nhanh. Dựng nhiều giai đoạn (multi-stage build) cho phép biên dịch ở một image rồi chỉ chép kết quả sang image chạy, giảm kích thước và bề mặt tấn công.

**Docker Compose.** Compose mô tả một ứng dụng nhiều container trong một tệp YAML [12]: mỗi dịch vụ có image, biến môi trường, cổng và ổ dữ liệu (volume). Các dịch vụ nằm chung một mạng nội bộ và gọi nhau bằng tên dịch vụ. Kiểm tra sức khỏe (healthcheck) cho phép một dịch vụ chỉ khởi động khi dịch vụ nó phụ thuộc đã sẵn sàng; chính sách khởi động lại giúp dịch vụ tự chạy lại khi lỗi hoặc khi máy chủ khởi động lại.

**GPU trong container.** Container mặc định không thấy GPU. NVIDIA Container Toolkit [13] gắn trình điều khiển và thiết bị GPU của máy chủ vào container khi khai báo `gpus: all`, nên image chỉ cần chứa thư viện CUDA ở mức người dùng.

**Reverse proxy.** Khi đưa ra Internet, ứng dụng không mở cổng trực tiếp mà đứng sau một reverse proxy. Proxy nhận kết nối HTTPS ở cổng 443, giữ chứng chỉ TLS và chuyển tiếp yêu cầu tới cổng nội bộ của ứng dụng. Caddy [14] tự xin và gia hạn chứng chỉ Let's Encrypt cho tên miền được cấu hình.

### 3.4.2. Đóng gói của hệ thống

Hệ thống gồm hai dịch vụ (Bảng 3.3, Hình 3.13). Image `api` dựng từ `python:3.12-slim`, cài FFmpeg, thư viện Python, và một môi trường Python riêng cho DiCoW với phiên bản thư viện được ghim. Dockerfile có hai đích dựng: `cpu` dùng PyTorch bản CPU, `gpu` dùng PyTorch CUDA 12.8; tệp `compose.gpu.yaml` chọn đích `gpu` và khai báo GPU. Image `web` dựng Next.js ở chế độ standalone trong giai đoạn đầu, rồi chỉ chép kết quả sang image chạy với người dùng không có quyền root.

Bảng 3.3. Các dịch vụ trong Docker Compose

| Dịch vụ | Image và nội dung | Cổng | Dữ liệu và kiểm tra |
|---|---|---|---|
| api | python:3.12-slim; FastAPI, worker, DiariZen, DiCoW | 8000, chỉ trong mạng nội bộ | Volume `data/`, `results/`, `.cache/` (gồm mô hình đã tải); healthcheck `/api/health` mỗi 10 giây |
| web | node:24-bookworm-slim; Next.js standalone | 3000, chỉ mở trên 127.0.0.1 | Khởi động sau khi `api` báo khỏe; chuyển `/api` sang `http://api:8000` |

![Hình 3.13. Mô hình triển khai bằng Docker Compose](diagrams/09-deployment.png)

Mô hình DiariZen và DiCoW được tải từ Hugging Face Hub ở lần chạy đầu và lưu vào volume `.cache/`, nên các lần khởi động sau không tải lại. Khóa truy cập LLM và Hugging Face được đọc từ tệp `.env`, không đưa vào image. Cổng web chỉ mở trên địa chỉ 127.0.0.1, nên khi đưa ra Internet, mọi truy cập phải đi qua reverse proxy có HTTPS.

Bản CPU đã được dựng và chạy qua Docker Compose: kiểm tra sức khỏe API, proxy `/api` từ web và trang production đều đạt; lần kiểm tra này không chạy mô hình. Bản GPU chưa được nghiệm thu trong container; các số đo chất lượng và hiệu năng ở Mục 3.7–3.9 được lấy khi chạy trực tiếp trên máy phát triển.

### 3.4.3. Môi trường thử nghiệm

Hệ thống được phát triển và đo trên máy tính xách tay có GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, chạy Linux. Lõi xử lý dùng Python 3.12; DiCoW chạy trong môi trường riêng với transformers 4.42.4 và mã của tác giả ghim theo commit. LLM được gọi qua giao diện HTTP tương thích OpenAI, mặc định là `gemini-3-flash`.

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
| Python (pytest), 187 ca | Tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, M5, API, biên bản, hỏi đáp, xuất tệp | Tất cả | 184 đạt, 3 bỏ qua |
| Kiểm tra mã (Ruff, TypeScript) | Định dạng và kiểu | — | Đạt |

Tổng cộng 12 kịch bản giao diện đều đạt. Ba ca pytest bị bỏ qua vì cần môi trường chấm điểm riêng. Các kiểm thử dùng mô hình giả để kiểm tra luồng dữ liệu, không đo chất lượng nhận dạng; chất lượng được đánh giá ở các mục sau.

## 3.6. Thiết kế thực nghiệm

**Ba hệ được so sánh.** Hệ chính DiariZen + DiCoW; hệ cắt đoạn ECAPA + PhoWhisper do nhóm cài đặt; hệ cắt đoạn Pyannote + PhoWhisper. Cả ba dùng cấu hình mặc định, giải mã tham lam, tắt LLM, chạy trên cùng tệp âm thanh và chấm bằng cùng thước đo. Trong các bảng, "DiCoW" chỉ hệ DiariZen + DiCoW; "ECAPA" và "Pyannote" chỉ hai hệ cắt đoạn.

**Hội thoại ghép từ VIVOS.** Mỗi hội thoại gồm 18 câu đọc của ba người [9]. Lời tham chiếu lấy từ câu đọc gốc; khi ghép, script lưu người nói và vị trí của từng câu để tạo RTTM tham chiếu. Mức chồng tiếng được đặt ở 0%, 15%, 30% và mức nhiễu ở sạch, SNR 15 dB, SNR 5 dB, tạo thành 9 điều kiện trên cùng nội dung. Gọi P_s và P_v là công suất trung bình của tiếng nói và nhiễu; với SNR mục tiêu, nhiễu được nhân với hệ số

$$\alpha = \sqrt{\frac{P_s}{P_v \cdot 10^{\mathrm{SNR}/10}}}$$ (3.1)

Tập pilot gồm 36 câu của sáu người, ghép thành 2 hội thoại và 18 phiên; tập dev gồm 72 câu của ba người khác, ghép thành 4 hội thoại và 30 phiên, mỗi phiên dài 49–73 giây. Dev dùng để chọn cấu hình, pilot để đánh giá. Khoảng tin cậy được ước lượng bằng bootstrap theo hội thoại gốc, vì các điều kiện của cùng một hội thoại dùng chung nội dung.

**Cuộc họp tổng hợp.** Kokoro TTS đọc ba kịch bản họp lớp, họp sprint và họp đồ án với ba, bốn và năm người, mỗi kịch bản dựng ở bốn điều kiện: sạch, chồng tiếng, SNR 5 dB, chồng tiếng kèm SNR 5 dB.

**Bản ghi thật.** Tám bản ghi tiếng Việt dài 10–47 phút; một bản (COSV Đức–Ly) có bản chép tay đầy đủ để tính WER.

**Oracle (RQ2).** Mỗi phiên chạy hai lần với cùng mô hình nhận dạng: một lần với RTTM dự đoán, một lần với RTTM tham chiếu. Với hệ cắt đoạn, oracle là cắt âm thanh theo nhãn tham chiếu; với DiCoW, oracle là dựng mặt nạ STNO từ nhãn tham chiếu. Chênh lệch Δ cpWER = cpWER dự đoán − cpWER oracle cho biết phần lỗi gắn với khâu phân người nói.

## 3.7. Kết quả RQ1 và RQ2: so sánh hai hướng tiếp cận

Bảng 3.5. Kết quả trung bình của ba hệ trên dữ liệu ghép từ VIVOS

| Hệ | Tập | DER chặt | Gán nhầm | WER | cpWER | cpWER oracle | Δ cpWER | Đếm đúng người |
|---|---|---|---|---|---|---|---|---|
| DiCoW | pilot | 0,371 | 0,075 | 0,221 | 0,399 | 0,235 | +0,164 | 13/18 |
| ECAPA | pilot | 0,330 | 0,053 | 0,177 | 0,270 | 0,211 | +0,058 | 7/18 |
| Pyannote | pilot | 0,393 | 0,132 | 0,163 | 0,443 | 0,211 | +0,232 | 11/18 |
| DiCoW | dev | 0,290 | 0,127 | 0,253 | 0,488 | 0,243 | +0,244 | 29/30 |
| ECAPA | dev | 0,453 | 0,286 | 0,258 | 0,845 | 0,235 | +0,609 | 7/30 |
| Pyannote | dev | 0,501 | 0,362 | 0,247 | 0,928 | 0,235 | +0,693 | 5/30 |

![Hình 3.14. cpWER của ba hệ theo điều kiện chồng tiếng và nhiễu (pilot và dev gộp, 48 phiên)](figures/4-1-cpwer-dieu-kien.png)

**Nhận dạng nội dung: mỗi hướng có lợi thế ở một vùng.** Khi dùng nhãn oracle để loại lỗi phân người nói (Hình 3.15), PhoWhisper chép đúng hơn DiCoW ở hội thoại không chồng tiếng: cpWER 0,105 so với 0,195. PhoWhisper được tinh chỉnh riêng cho tiếng Việt, còn DiCoW là mô hình đa ngôn ngữ. Khi chồng tiếng tăng lên 30%, thứ tự đảo ngược: PhoWhisper tăng lên 0,367, DiCoW chỉ lên 0,292. Ở vùng chồng tiếng, đoạn cắt cho PhoWhisper chứa hai giọng, còn DiCoW nhận toàn bộ âm thanh cùng mặt nạ STNO nên vẫn tách được lời người mục tiêu. Kết quả này khớp với luận điểm của bài báo DiCoW [1], nay được kiểm chứng trên tiếng Việt.

![Hình 3.15. cpWER oracle theo tỷ lệ chồng tiếng: PhoWhisper cắt đoạn và DiCoW](figures/4-2-oracle-chong-tieng.png)

**Phân người nói: hai hệ cắt đoạn không ổn định.** Trên pilot, ECAPA đạt cpWER thấp nhất (0,270), nhưng trên dev cả hai hệ cắt đoạn sụp: ECAPA đếm đúng số người ở 7/30 phiên và gộp hai người thành một ở 13/30 phiên; Pyannote đếm đúng 5/30. cpWER tăng lên 0,85–0,93 trong khi WER vẫn khoảng 0,25, tức là lời được chép đúng nhưng gán sai người. ECAPA dùng cùng ngưỡng phân cụm τ = 0,7 trên hai tập, nên ngưỡng cố định không tổng quát giữa các tập người nói. DiariZen dự đoán trực tiếp hoạt động người nói bằng mạng đầu-cuối và đếm đúng 29/30 phiên dev. Gộp 6 hội thoại, cpWER của Pyannote cao hơn DiCoW 0,292 (khoảng tin cậy 95%: 0,133–0,452); ECAPA cao hơn DiCoW 0,175 nhưng khoảng tin cậy (−0,034 đến 0,361) chứa 0, nên chưa kết luận được với 6 hội thoại.

**Nhiễu.** Ở cả ba hệ, nhiễu SNR 5 dB làm WER tăng thêm 0,1–0,3 và làm khâu phân người nói gán nhầm nhiều hơn. DiariZen có xu hướng gộp người khi nhiễu; ECAPA có xu hướng tách thừa (5–6 cụm cho 3 người) vì embedding của cửa sổ nhiễu nằm xa các tâm cụm sạch.

**RQ2.** Trên 30 phiên dev, Δ cpWER của DiCoW là 0,244, của hai hệ cắt đoạn là 0,61–0,69; ở điều kiện sạch, Δ của DiCoW chỉ 0,05–0,09. Với cả ba hệ, phần lớn chênh lệch giữa bản chép lời theo người nói và bản chép đúng người đến từ khâu phân người nói, không phải từ khâu chép chữ. RTTM tham chiếu tính theo cả câu gồm khoảng lặng đầu và cuối, nên phần bỏ sót của DER gần như cố định (khoảng 0,18 trên dev); vì vậy DER chỉ dùng để so sánh tương đối, còn thành phần gán nhầm đáng tin cậy hơn.

**Cuộc họp tổng hợp.** Bảng 3.6 tóm tắt 12 phiên họp Kokoro.

Bảng 3.6. Kết quả trung bình trên cuộc họp tổng hợp (12 phiên)

| Hệ | Đếm đúng người | WER | cpWER | DER chặt |
|---|---|---|---|---|
| DiCoW | 4/12 | 0,139 | 0,551 | 0,258 |
| ECAPA | 3/12 | 0,118 | 0,930 | 0,507 |
| Pyannote | 2/12 | 0,124 | 0,681 | 0,367 |

Xu hướng giống dữ liệu VIVOS: PhoWhisper chép chữ tốt hơn, nhưng DiCoW có cpWER thấp nhất nhờ phân người nói tốt hơn. Ở điều kiện sạch, DiariZen đếm đúng người ở họp 3 và 4 người; khi thêm nhiễu SNR 5 dB, cả ba hệ đều đếm sai ở mọi cuộc họp và cpWER tăng lên 0,73–0,97.

## 3.8. Kết quả RQ3: đánh dấu lượt cần soát

Với ngân sách soát 20% thời lượng nói, một lượt được coi là sai khi WER của lượt vượt 0,3. Precision P là tỷ lệ lượt sai trong các lượt được chọn, Recall R là tỷ lệ lượt sai được chọn trong toàn bộ lượt sai:

$$F_1 = \frac{2PR}{P+R}$$ (3.2)

Bảng 3.7 so sánh bốn biến thể. Cột "còn sai" là tỷ lệ từ tham chiếu vẫn sai sau khi các lượt được chọn đã được sửa đúng.

Bảng 3.7. Chất lượng đánh dấu lượt cần soát ở ngân sách 20%

| Biến thể | DiCoW pilot F1 | DiCoW pilot còn sai | DiCoW họp tổng hợp F1 | DiCoW họp tổng hợp còn sai | ECAPA pilot F1 | Pyannote pilot F1 |
|---|---|---|---|---|---|---|
| Chọn ngẫu nhiên | 0,430 | 0,331 | 0,263 | 0,505 | 0,284 | 0,257 |
| Chỉ tín hiệu ASR | 0,514 | 0,305 | 0,398 | 0,491 | 0,523 | 0,525 |
| Không dùng tín hiệu người nói | 0,560 | 0,296 | 0,496 | 0,491 | 0,647 | 0,629 |
| Đầy đủ | 0,558 | 0,295 | 0,507 | 0,462 | 0,584 | 0,562 |

Trên pilot, trước khi soát có 40,1% từ tham chiếu bị sai. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ này xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Trên họp tổng hợp, tỷ lệ giảm từ 56,8% xuống 46,2%, so với 50,5% khi chọn ngẫu nhiên. Hình 3.16 biểu diễn kết quả theo ngân sách soát.

![Hình 3.16. Tỷ lệ từ còn sai theo tỷ lệ thời lượng được soát, hệ DiCoW trên tập pilot](figures/4-3-rui-ro-ty-le-soat.png)

Logprob mà nhóm bổ sung cho DiCoW giúp biến thể chỉ ASR vượt rõ chọn ngẫu nhiên; trước khi bổ sung, hai biến thể này cho kết quả như nhau vì mã gốc của DiCoW không trả về xác suất token. Nhóm tín hiệu người nói hành xử khác nhau giữa hai hướng. Ở hệ cắt đoạn, tín hiệu khớp người nói là biên phân cụm, và thêm nó làm F1 giảm (ECAPA 0,647 xuống 0,584): khi phân cụm sai, biên của nó không phản ánh lỗi. Ở DiCoW, tín hiệu lấy từ mặt nạ STNO không làm giảm F1 trên pilot và tăng F1 trên họp tổng hợp, nơi lỗi lọt lời và đếm thiếu người phổ biến. Tuy vậy, tiêu chí đặt ra ban đầu (bản đầy đủ tốt hơn rõ rệt bản chỉ ASR ở ít nhất 6/9 điều kiện) không đạt: với DiCoW, bản đầy đủ chỉ tốt hơn ở cả hai phiên trong 2/9 điều kiện. Thử hiệu chỉnh trọng số trên dev không cải thiện F1 trên pilot (0,547), nên hệ thống giữ trọng số mặc định.

## 3.9. Cuộc họp thật, biên bản và hiệu năng

**Cuộc họp thật.** Trên bản ghi COSV Đức–Ly dài 46,9 phút có bản chép tay, DiCoW đạt WER 29,17%, thấp hơn PhoWhisper chạy trên cùng RTTM (36,48%). Trên bảy cuộc họp thật khác, lỗi nghiêm trọng nhất là vòng lặp giải mã của DiCoW (một cụm từ lặp hàng trăm lần) ở 3/7 cuộc họp. Ràng buộc không lặp 6-gram loại bỏ hiện tượng này với chi phí tăng WER 0,15 điểm phần trăm; lượt nghi lặp luôn được đánh dấu cần soát. Các lỗi còn lại là đếm thiếu người nói ở nhóm 6–7 người và nhận sai tên riêng, thuật ngữ ("phai" thay cho file, "report" thay cho repo). Đây là lý do giao diện cho nhập danh sách người dự họp để gợi ý tên (Hình 3.10).

**Biên bản.** Biên bản do `gemini-3-flash` tạo trên năm cuộc họp thật, do một thành viên chấm, bắt đúng các quyết định và việc cần làm chính, không bịa người phụ trách hay thời hạn. Lỗi của biên bản chủ yếu bắt nguồn từ lỗi nhận dạng tên và thuật ngữ, không phải từ LLM.

**Hiệu năng.** Trên RTX 3050 Laptop 4 GB, hệ chính có RTF 0,22–0,26: cuộc họp 15 phút xử lý trong khoảng 3,5–4 phút, trong đó phân người nói chiếm 60–70% thời gian. Bộ nhớ GPU đỉnh khoảng 2,2 GB nhờ giải phóng DiariZen trước khi nạp DiCoW. Cả hai chỉ số đều đạt yêu cầu ở Bảng 3.2.

# TÀI LIỆU THAM KHẢO BỔ SUNG CHO CHƯƠNG 3

[11] Docker Inc., "What is a container?" và "Multi-stage builds," Docker Documentation. https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/ ; https://docs.docker.com/build/building/multi-stage/

[12] Docker Inc., "Compose file reference," Docker Documentation. https://docs.docker.com/reference/compose-file/

[13] NVIDIA Corporation, "NVIDIA Container Toolkit," NVIDIA Documentation. https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/

[14] Caddy, "Automatic HTTPS," Caddy Documentation. https://caddyserver.com/docs/automatic-https
