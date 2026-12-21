# KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 1. Kết quả đạt được

Đề tài đã xây dựng được hệ thống phiên âm cuộc họp tiếng Việt theo người nói dựa trên DiariZen và DiCoW, có cơ chế đánh dấu lượt cần soát và giao diện web đáp ứng chín user story, từ tải bản ghi, soát sửa, đặt tên người nói đến tạo biên bản có dẫn chứng, hỏi đáp và xuất kết quả. Sản phẩm được đóng gói bằng Docker Compose và xử lý một cuộc họp 15 phút trong khoảng 4 phút trên GPU máy tính xách tay 4 GB. Để đánh giá, đề tài tự tạo bộ hội thoại tiếng Việt có đáp án và so sánh hệ chính với hai hệ cắt đoạn trên cùng dữ liệu. Ba câu hỏi nghiên cứu được trả lời như sau:

- RQ1. Khi biết đúng ai nói lúc nào, PhoWhisper chép tốt hơn DiCoW ở hội thoại không nói chồng, còn DiCoW tốt hơn khi mức nói chồng tăng lên. Điều này phù hợp với nhận định của bài báo DiCoW, nay được kiểm tra trên dữ liệu tiếng Việt mô phỏng. Nhiễu mạnh là điều kiện khó nhất với cả ba hệ.
- RQ2. Phân người nói là nguồn lỗi lớn nhất của bản chép lời theo người nói. DiariZen ổn định hơn hai hệ phân cụm, đếm đúng số người ở 42/48 phiên, trong khi hai hệ cắt đoạn kém hẳn khi chuyển sang tập người nói khác. DiCoW tốt nhất ở 7/9 điều kiện; chênh lệch so với Pyannote có ý nghĩa thống kê, còn so với ECAPA thì chưa khẳng định được.
- RQ3. Cơ chế đánh dấu chọn lượt cần soát tốt hơn chọn ngẫu nhiên ở cả ba hệ. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ từ còn sai từ 40,1% xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Tín hiệu khớp người nói do đề tài đề xuất không làm giảm chất lượng đánh dấu, nhưng chưa đạt tiêu chí đặt ra nên đóng góp riêng của nó chưa được khẳng định.

## 2. Hạn chế

- Dữ liệu có đáp án chủ yếu là hội thoại ghép và giọng tổng hợp, số hội thoại gốc ít nên khoảng tin cậy còn rộng.
- Câu đọc trong VIVOS gần với dữ liệu PhoWhisper được tinh chỉnh, nên lợi thế của PhoWhisper ở vùng không nói chồng có thể không giữ nguyên trên họp thật.
- Phân người nói còn đếm thiếu người khi nhiễu mạnh hoặc khi cuộc họp đông người, và DiCoW khó khôi phục lời mà bộ phân người nói bỏ sót.
- Mô hình chưa được tinh chỉnh cho tiếng Việt hội họp, nên tên riêng và thuật ngữ còn nhận sai.
- Chưa đo công sức soát sửa của người dùng thật; chất lượng biên bản mới được đánh giá định tính; ứng dụng chưa có tài khoản người dùng.

## 3. Hướng phát triển

- Thu thập dữ liệu họp tiếng Việt thật có nhãn để đánh giá lại các câu hỏi nghiên cứu ngoài dữ liệu mô phỏng.
- Tinh chỉnh DiCoW cho tiếng Việt, hoặc chọn bộ nhận dạng theo mức nói chồng để tận dụng điểm mạnh của cả hai hướng.
- Cho người dùng nhập trước số người dự họp, danh sách tên và thuật ngữ để giảm lỗi đếm người và nhận sai tên.
- Hiệu chỉnh trọng số đánh dấu trên dữ liệu thật và đo thời gian soát sửa khi có và không có đánh dấu.

# TÀI LIỆU THAM KHẢO

[1] A. Polok et al., "DiCoW: Diarization-conditioned Whisper for target speaker automatic speech recognition," *arXiv preprint arXiv:2501.00114*, 2024.

[2] X. Huang et al., *Spoken Language Processing: A Guide to Theory, Algorithm, and System Development*. Upper Saddle River, NJ: Prentice Hall, 2001.

[3] A. Radford et al., "Robust speech recognition via large-scale weak supervision," in *Proc. ICML*, 2023, pp. 28492–28518.

[4] T.-T. Le et al., "PhoWhisper: Automatic speech recognition for Vietnamese," *arXiv preprint arXiv:2406.02555*, 2024.

[5] B. Desplanques et al., "ECAPA-TDNN: Emphasized channel attention, propagation and aggregation in TDNN based speaker verification," in *Proc. Interspeech*, 2020, pp. 3830–3834.

[6] J. Han et al., "Leveraging self-supervised learning for speaker diarization," *arXiv preprint arXiv:2409.09408*, 2024.

[7] S. Watanabe et al., "CHiME-6 challenge: Tackling multispeaker speech recognition for unsegmented recordings," *arXiv preprint arXiv:2004.09249*, 2020.

[8] Silero Team, "Silero VAD: Pre-trained enterprise-grade voice activity detector," *GitHub repository*, 2024. [Online]. Available: https://github.com/snakers4/silero-vad. [Accessed: 30/11/2026].

[9] H. Bredin, "pyannote.audio 2.1 speaker diarization pipeline: principle, benchmark, and recipe," in *Proc. Interspeech*, 2023, pp. 1983–1987.

[10] H. T. Luong and H. Q. Vu, "A non-expert Kaldi recipe for Vietnamese speech recognition system," in *Proc. WLSI/OIAF4HLT*, 2016, pp. 51–55.

[11] hexgrad, "Kokoro-82M," *Hugging Face model card*, 2025. [Online]. Available: https://huggingface.co/hexgrad/Kokoro-82M. [Accessed: 30/11/2026].
