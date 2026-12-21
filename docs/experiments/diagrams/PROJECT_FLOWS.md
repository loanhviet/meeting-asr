# Các flowchart cho dự án thực tế — 29/10/2026

> Tài liệu lịch sử/ý tưởng, giữ nguyên bản gốc và các vùng đề xuất. Bộ sơ đồ kỹ thuật đối chiếu code ngày 30/10/2026 nằm ở [docs/architecture](../../docs/architecture/README.md); bản Excalidraw này không thuộc 17 sơ đồ đã chuẩn hóa và render lại.

Các vùng 07–15 bổ sung vào bảng Excalidraw hiện có. Chúng mô tả cách hoàn
thiện sản phẩm và tổ chức vận hành; việc vẽ sơ đồ không triển khai những
chức năng này vào ứng dụng.

- **Có trong repo / viền liền:** cơ chế xác minh được từ source hiện tại.
- **Đề xuất / viền nét đứt:** cần thiết kế chi tiết, triển khai và nghiệm thu.
- Màu của khối vẫn biểu thị người dùng, hệ thống, mô hình, điều kiện, lỗi và đầu ra.
- Nét đứt của **mũi tên** biểu thị quay lại/thử lại, khác với trạng thái viền của **khối**.

| Vùng | Flowchart bổ sung | Phần đã có | Phần cần bổ sung |
|---|---|---|---|
| 07 | Tài khoản và phân quyền | Demo local, chưa có auth/ownership | Danh tính, phiên, vai trò, workspace, quyền trên mọi tài nguyên |
| 08 | Vòng đời cuộc họp | Job queued/running/complete/failed, soát sửa và revision | Chờ duyệt, chốt phiên bản, chia sẻ có quyền, lưu trữ/xóa |
| 09 | Điều phối hàng đợi | SQLite bền vững, một worker có khóa process, cache và retry thủ công | Idempotency, claim bằng lease khi nhiều worker, hủy, backoff có giới hạn, hàng đợi lỗi |
| 10 | Luồng dữ liệu và ranh giới truy cập | Audio → API → worker → artifact/SQLite → LLM text → kết quả | Phân quyền xuyên các luồng đọc/tải, egress policy, URL tải có thời hạn khi cần |
| 11 | Sao lưu, phục hồi và xóa dữ liệu | File/DB local làm đầu vào cho quy trình | Snapshot nhất quán, bản sao tách vùng lỗi, restore kiểm thử, thời hạn giữ và xóa theo phạm vi |
| 12 | Giám sát và xử lý sự cố | Health, log lỗi, tiến độ, summary_error | Metrics tổng hợp, SLO, cảnh báo, phân loại, runbook, kiểm chứng khôi phục |
| 13 | CI, phát hành và rollback | GitHub Actions: Python/web/Docker checks và build | Review gate, release version, staging/canary, migration rehearsal, rollout/rollback |
| 14 | Đánh giá và chốt model/config | Công cụ dữ liệu, dev/test, tuning và scorer; các lượt đo đã lưu | Bộ họp thật có nhãn đã rà, ngưỡng nghiệm thu và cổng phát hành chất lượng |
| 15 | UAT và bàn giao | Có runner, tài liệu và các phép smoke chức năng | Bộ ca UAT đã thống nhất, người xác nhận, quản lý lỗi, đào tạo và trách nhiệm vận hành |

## Các quyết định cần chốt khi triển khai

1. **Vai trò và dữ liệu:** ai được xem, sửa, chia sẻ hoặc xóa; dữ liệu thuộc
   người dùng hay workspace; các nguồn audio và file xuất đi qua cùng kiểm tra quyền.
2. **Vòng đời:** trạng thái xử lý `complete` chỉ cho biết pipeline đã kết thúc;
   không đồng nghĩa bản chữ/biên bản được người dùng duyệt. Duyệt theo phiên bản.
3. **Công việc nền:** hiện một worker phù hợp demo. Khi tăng số worker, cần
   cơ chế nhận việc nguyên tử/lease và chống trùng trước khi tăng mức song song.
4. **Dữ liệu phục hồi:** backup đủ audio, DB, bản sửa và metadata phiên bản;
   không coi cache là bản sao của dữ liệu gốc. SQLite WAL cần backup/snapshot
   nhất quán. RPO/RTO và thời hạn giữ chưa được dự án chốt thành con số.
5. **Phát hành:** CI qua chưa đủ chứng minh chất lượng nội dung. Thay model,
   prompt hoặc decoder phải kèm bằng chứng, cấu hình đã pin và phương án quay lui.
6. **Nghiệm thu:** chấm riêng nhận chữ, gán người, biên bản và QA. Dùng bộ test
   giữ riêng, kiểm tra quyết định/người phụ trách/thời hạn và công nghe sửa.
7. **Sự cố:** lỗi LLM không buộc phải chạy lại ASR. Phân biệt lỗi dữ liệu,
   runtime/GPU, provider và lỗi nội dung để thử lại hoặc sửa đúng thành phần.

## Đối chiếu source

- `src/meeting_asr/api.py`: nhận file, result/audio, sửa, hỏi đáp, retry, summary và export.
- `src/meeting_asr/jobs.py`: SQLite, khóa worker, trạng thái job, khôi phục job khi startup, revision và lịch sử.
- `src/meeting_asr/pipeline.py`: stage, cache và xử lý lỗi biên bản lần đầu.
- `src/meeting_asr/ask.py`, `summarize.py`: truy xuất nguồn, JSON/ID, model và thinking.
- `.github/workflows/ci.yml`: phạm vi CI hiện có; chưa có CD.
- `compose.yaml`, `compose.gpu.yaml`: đóng gói local CPU/GPU, health và volume.
- `scripts/evaluate_general_meetings.py`, `scripts/tune_dicow_decoding.py`,
  `src/meeting_asr/evaluation/`: công cụ đánh giá đã có.
- `ACCEPTANCE.md`, `document/GENERAL_MEETING_PLAN_2026-10-26.md`: phần nghiệm thu còn mở.

Bản v1 gồm 7 vùng sản phẩm được giữ tại
`meeting-asr-product-flow-v1.excalidraw`; link cũ lưu ở `excalidraw-link-v1.txt`.
Bản cập nhật giữ các vùng đó và thêm tổng quan vận hành cùng 9 flowchart mới.
