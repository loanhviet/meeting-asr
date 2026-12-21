# Architecture Review

Hệ thống phù hợp phạm vi demo local và nghiên cứu theo file. Việc rà tài liệu không chứng minh chất lượng nhận dạng hoặc mức sẵn sàng production. Bằng chứng đợt này nằm trong [báo cáo kiểm toán](ARCHITECTURE_AUDIT_VI.md) và [kết quả kiểm tra](validation/implementation-checks.json).

| Khía cạnh | Nhận xét có thể đối chiếu |
|---|---|
| Phân chia trách nhiệm | API nhận và đọc dữ liệu; JobWorker chạy pipeline; UI soát bản chữ; CLI dùng lại pipeline. Worker là thread của API, không phải service riêng |
| Cô lập dependency | DiCoW dùng interpreter/subprocess riêng với code commit được kiểm trong bridge; runner được spawn mỗi cache miss, không giữ model lâu dài |
| Lưu trữ | SQLite WAL cho metadata/overlays; JSON/RTTM/audio ở disk. DB không có FK; tính nhất quán tệp và DB dựa vào ứng dụng |
| Đồng thời | Một worker giữ file lock theo store root; job được xử lý tuần tự. Q&A đồng bộ có thể gọi provider ngoài worker. Không suy ra chỉ có một request LLM tại mọi thời điểm |
| Review | Text/assignment/name được overlay; revision hỗ trợ phát hiện xung đột. PATCH cho phép bỏ expected_revision ở API; UI hiện gửi revision |
| LLM | Kiểm schema, ID nguồn và dẫn chứng từ transcript; điều này chưa chứng minh ý nghĩa đúng. Tóm tắt dài ghép kết quả từng chunk bằng code |
| Confidence | Tín hiệu không có được bỏ khỏi trọng số hiệu dụng. DiCoW thiếu logprob/margin; màu/cờ không phải xác suất đúng đã hiệu chỉnh |
| Triển khai | Compose có web/api, mặc định chỉ publish web trên loopback; GPU dùng overlay. Health không load/check sâu model |
| Chất lượng tài liệu | Có source editable, SVG/PNG và mapping mã nguồn. Tài liệu lịch sử không dùng thay cấu hình hiện tại |

## Known Implementation Limits

Không có auth, ownership, streaming ASR, hủy job, lease cho nhiều worker, tự retry/backoff, phiên bản artifact đầy đủ hoặc backup/restore được triển khai. Startup đưa job running về queued; retry giữ nguyên kind. Các test đã chạy là test phần mềm với inference/provider được thay thế ở các điểm cần thiết, không phải nghiệm thu mô hình thật.

Các giới hạn dữ liệu, semantic LLM và WER/DER phải đọc trong [ACCEPTANCE.md](../../ACCEPTANCE.md), [so sánh DiCoW](../../DICOW_COMPARISON.md) và [đánh giá họp thông thường](../../document/GENERAL_MEETING_EVALUATION_2026-10-26.md). Không dùng các nhãn “SOTA”, “production ready” hoặc số đo ngoài đúng phạm vi bằng chứng.

## Proposed Improvements — Not Implemented

Các đề xuất cũ được giữ ở mức định hướng: xác thực và ownership khi mở rộng truy cập; hàng đợi có claim/lease khi có nhiều worker; model serving sống lâu để giảm cold start; thiết kế lưu trữ/backup nhất quán; đánh giá semantic trên họp Việt đã rà nhãn. Đây không phải thành phần của 17 sơ đồ triển khai hiện tại và không được triển khai trong đợt này.

Giữ bản vẽ ý tưởng [Excalidraw lịch sử](../../document/diagrams/README.md) để tham khảo. Các vùng 07–15 có nhiều phần đề xuất; không trình bày như chức năng đã có.
