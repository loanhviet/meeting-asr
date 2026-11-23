# CHƯƠNG 4. TRIỂN KHAI VÀ ĐÁNH GIÁ

## 4.1. Môi trường triển khai

Hệ thống được phát triển và đo trên máy tính xách tay dùng GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, hệ điều hành Linux. Lõi xử lý dùng Python 3.12; DiCoW chạy trong môi trường Python riêng với transformers 4.42.4 và mã tác giả ghim theo commit. Máy chủ API dùng FastAPI và SQLite, giao diện dùng Next.js. Hệ thống đóng gói bằng Docker Compose với hai bản CPU và GPU. Mô hình ngôn ngữ lớn được gọi qua giao diện HTTP tương thích OpenAI, mặc định là `gemini-3-flash`.

Bảng 4.1. Thành phần mô hình của hệ chính và hệ đối chứng

| Bước | Hệ chính | Hệ đối chứng |
|---|---|---|
| Phân người nói | DiariZen (WavLM + EEND cục bộ + phân cụm) | pyannote.audio hoặc ECAPA-TDNN + phân cụm |
| Nhận dạng | DiCoW_v3_MLC (Whisper + STNO/FDDT), greedy, `no_repeat_ngram_size = 6` | PhoWhisper trên từng đoạn cắt |
| Biên bản, hỏi đáp | LLM qua HTTP, kiểm tra mã nguồn | Như hệ chính |

## 4.2. Triển khai các khối chức năng

Luồng xử lý gồm sáu bước M1–M6 như thiết kế ở Chương 3. M1 chuẩn hóa âm thanh về một kênh 16 kHz và kiểm tra tệp hỏng, im lặng hoặc quá ngắn. M2–M3 gọi DiariZen rồi DiCoW trong một tiến trình con; DiariZen được giải phóng khỏi GPU trước khi nạp DiCoW, và từng người nói được giải mã lần lượt để vừa 4 GB bộ nhớ GPU. M4 gộp các đoạn thành lượt nói; tiếng đệm ngắn ("ừ", "dạ") của người khác chen giữa lời một người được tách riêng, không cắt vụn lượt chính. M5 tính điểm tin cậy và chọn lượt cần soát. M6 gọi LLM tạo biên bản khi được bật.

Trong quá trình triển khai, nhóm bổ sung hai tín hiệu cho M5 để đánh giá được RQ3 trên hệ chính:

- **Logprob của DiCoW.** Mã tác giả chỉ trả về chuỗi token. Bộ chạy của đề tài giữ lại điểm của từng bước giải mã trong mỗi cửa sổ 30 giây, ghép với từng đoạn có mốc thời gian, rồi tính trung bình và giá trị nhỏ nhất của log-xác suất các token văn bản. Kiểm tra trên cùng một bản ghi cho thấy văn bản đầu ra giữ nguyên so với trước khi thêm.
- **Tín hiệu STNO.** DiariZen không có độ phân tách cụm như ECAPA. Thay vào đó, với mỗi lượt, hệ thống tính tỷ lệ thời gian mà RTTM xác nhận người nói đó đang nói, tương ứng trạng thái T hoặc O trong mặt nạ STNO mà DiCoW dùng.

Website cho phép tải tệp, hiển thị tiến độ và thời gian còn lại ước tính, thông báo khi xong. Trang cuộc họp đặt biên bản lên đầu; transcript hiển thị theo người nói, tô nổi bật lượt cần soát kèm lý do, cho nghe lại từng lượt, sửa chữ, đổi tên và gộp người nói. Mỗi lần sửa tăng số phiên bản transcript; biên bản tạo từ phiên bản cũ được đánh dấu lỗi thời. Việc cần làm sửa được người nhận và thời hạn. Kết quả xuất ra Markdown, SRT và PDF.

## 4.3. Kiểm thử chức năng

Bảng 4.2. Kết quả kiểm thử tự động

| Nhóm kiểm thử | Số ca | Kết quả |
|---|---|---|
| Kiểm thử Python (pytest): tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, M5, API, biên bản, hỏi đáp, xuất tệp | 186 | 183 đạt, 3 bỏ qua (cần mô hình/khóa API) |
| Kiểm thử giao diện (Playwright): tải tệp, mở cuộc họp, sửa, đổi tên, chốt biên bản, xuất, hỏi đáp, giao diện điện thoại, lỗi và thử lại | 12 | 12 đạt |
| Kiểm tra mã nguồn (Ruff, TypeScript) | — | Đạt |

Các kiểm thử Python dùng mô hình giả để kiểm tra luồng dữ liệu và hợp đồng định dạng; chúng không chứng minh chất lượng nhận dạng. Chất lượng được đánh giá riêng ở mục 4.4–4.7.

## 4.4. Thiết kế thực nghiệm

**Dữ liệu mô phỏng (RQ1, RQ2, RQ3).** Câu nói đơn lẻ có lời tham chiếu từ VIVOS được ghép thành hội thoại ba người. Mỗi hội thoại gốc sinh 9 phiên theo ma trận chồng tiếng {0%, 15%, 30%} × nhiễu {sạch, SNR 15 dB, SNR 5 dB}; cùng hạt giống thì cùng thứ tự lượt nói, chỉ đổi lịch chồng tiếng và nhiễu, nên các điều kiện so sánh ghép cặp được. Tập pilot gồm 2 hội thoại × 9 điều kiện, dùng làm tập kiểm tra; tập dev gồm 30 phiên từ 4 hội thoại khác, dùng để hiệu chỉnh. Hai tập không dùng chung người nói hay câu nói.

**Cuộc họp tổng hợp.** Ba kịch bản họp (lớp 3 người, sprint 4 người, đồ án 5 người) được đọc bằng Kokoro TTS tiếng Việt với giọng khác nhau cho mỗi vai, ở 4 điều kiện: sạch, chồng tiếng, nhiễu SNR 5 dB, chồng tiếng + nhiễu. Kịch bản có quyết định và giao việc nên kiểm tra được cả biên bản.

**Cuộc họp thật.** Tám bản ghi tiếng Việt công khai dài 10–47 phút: họp nhóm môn học, họp phụ huynh, phiên họp, hội thoại nhóm COSV. Chỉ bản COSV Đức–Ly 46,9 phút có transcript do người chép; các bản khác dùng chỉ số không cần đáp án.

Tất cả phép đo dùng cấu hình mặc định của hệ thống, LLM tắt khi đo nhận dạng. RQ2 dùng cùng mô hình với RTTM tham chiếu (oracle) thay cho RTTM dự đoán; với DiCoW, RTTM oracle thay luôn mặt nạ STNO.
