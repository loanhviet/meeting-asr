# Luồng sản phẩm và dự án thực tế — Meeting ASR

> Tài liệu lịch sử/ý tưởng, giữ nguyên bản gốc và các vùng đề xuất. Bộ sơ đồ kỹ thuật đối chiếu code ngày 30/10/2026 nằm ở [docs/architecture](../../docs/architecture/README.md); bản Excalidraw này không thuộc 17 sơ đồ đã chuẩn hóa và render lại.

[Mở bản cập nhật trên Excalidraw](https://excalidraw.com/#json=jfklMYorjMJWUvicva_U9,nJz9sfcRpGCSKqyKaVehIA)

Bản cập nhật ngày 29/10/2026 gồm **17 vùng, 15 flowchart chi tiết, 180 khối nội
dung và 841 phần tử vector/text chỉnh sửa được**. Giữ nguyên 7 vùng của bản
vẽ sản phẩm trước, thêm một vùng tổng quan và 9 flowchart cho dự án thực tế.

## Cách đọc

**Bên trái — chức năng sản phẩm đang có:** tổng quan và các vùng 01–06.

- 01: nhận file, kiểm tra, xếp hàng, tiến độ, lỗi và thử lại.
- 02: nghe, lọc, soát/sửa chữ và người nói, tên/gộp nhóm, revision và lịch sử.
- 03: tạo/tạo lại biên bản, DeepSeek không thinking, nguồn và phiên bản cũ.
- 04: tìm ngữ cảnh, hỏi đáp có/không có bằng chứng, cache và kiểm tra revision.
- 05: xuất Markdown/PDF/SRT; tránh xuất biên bản đã cũ như kết quả hiện tại.
- 06: xử lý M1–M6, audio gốc/bản sửa, cache và phạm vi hiện tại.

**Bên phải — hoàn thiện để vận hành dự án thực tế:** tổng quan và các vùng 07–15.

- 07: tài khoản, phiên đăng nhập, workspace, vai trò và quyền từng tài nguyên.
- 08: vòng đời cuộc họp: xử lý, soát, duyệt, chốt, chia sẻ, lưu trữ/xóa.
- 09: hàng đợi, chống trùng request, nhận job, retry có giới hạn, hủy và xử lý lỗi.
- 10: luồng dữ liệu, nội dung gửi LLM, quyền truy cập và file tải xuống.
- 11: snapshot/backup nhất quán, restore kiểm thử, thời hạn giữ và xóa theo phạm vi.
- 12: metrics, cảnh báo, phân loại sự cố, khôi phục và cập nhật người dùng.
- 13: CI, review, đóng gói phiên bản, staging/canary, rollout/rollback.
- 14: dữ liệu đã soát, dev/test, đo ASR/diarization/LLM và cổng chất lượng phát hành.
- 15: tiêu chí UAT, chạy họp thật, xử lý lỗi, xác nhận và bàn giao vận hành.

Trong vùng 07–15, **viền liền + “Có trong repo”** chỉ cơ chế hiện đã có;
**viền nét đứt + “Đề xuất”** là thiết kế cần triển khai. Có 71 khối đề xuất.
Việc bổ sung bản vẽ không triển khai các chức năng đó vào ứng dụng.

Màu xanh dương: người dùng; tím: hệ thống; xanh ngọc: mô hình;
vàng: điều kiện; đỏ: lỗi; xanh lá: đầu ra. Nét đứt ở mũi tên biểu thị
quay lại/thử lại, khác với trạng thái viền của khối.

Trên Excalidraw, chọn tên vùng rồi nhấn **Shift+2** để phóng to vùng đó;
**Shift+1** để xem toàn bộ. Link là snapshot mới; link bản cũ giữ nguyên.
Có thể sửa rồi lưu bản riêng, hoặc mở file `.excalidraw` bằng menu Open/kéo thả.

## File đi kèm

- [File Excalidraw cập nhật](meeting-asr-product-flow.excalidraw).
- [Tổng quan sản phẩm PNG](meeting-asr-product-overview.png).
- [Tổng quan dự án thực tế PNG](meeting-asr-real-project-overview.png).
- [Toàn bộ sơ đồ SVG](meeting-asr-product-flow.svg).
- [Danh mục, trạng thái và giải thích flowchart mới](PROJECT_FLOWS.md).
- [Metadata frame và trạng thái từng khối](product-flow-index.json).
- [Kiểm tra mở lại link chia sẻ](excalidraw-validation.json).
- [File v1 được giữ lại](meeting-asr-product-flow-v1.excalidraw).

## Đối chiếu với implementation

Các flow sản phẩm dựa trên `web/components/`, `src/meeting_asr/api.py`,
`jobs.py`, `pipeline.py`, `ask.py`, `summarize.py` và `export.py`.
Phần có sẵn của CI dựa trên `.github/workflows/ci.yml`; triển khai đóng gói
hiện tại đối chiếu `compose.yaml` / `compose.gpu.yaml`. Công cụ và giới hạn
nghiệm thu đối chiếu `src/meeting_asr/evaluation/`, `ACCEPTANCE.md` và các
báo cáo trong `document/`. Xem [PROJECT_FLOWS.md](PROJECT_FLOWS.md) để phân
biệt chi tiết phần đã có và phần còn thiếu.

Đã nạp bản vẽ vào Excalidraw thật, kiểm tra các vùng quyền truy cập, backup và
phát hành; sau khi xuất link, mở lại bằng browser context sạch và xác nhận
đủ 17 frame, 841 phần tử, 446 nhãn chữ, 71 khối đề xuất và 0 phần tử ảnh.
