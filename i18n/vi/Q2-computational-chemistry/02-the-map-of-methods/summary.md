---
title: Tóm tắt
source: content/Q2-computational-chemistry/02-the-map-of-methods/summary.md
source_hash: "2ca89a38"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con số tính ra có một chỗ trên tấm bản đồ có hai hướng: các electron cảm nhận nhau ra sao, và các orbital được làm từ những hàm nào (@fig:lev-summary).

::: figure fig:lev-summary {fig=q2-02-summary-map width=1}
Tấm bản đồ với sáu chỗ: chúng nằm ở đâu, một phân tử lớn gấp đôi tốn bao nhiêu, chúng đã sai bao nhiêu, và chúng tốt cho việc gì.
:::

- *Cái tên.* Phương pháp, dấu gạch chéo, bộ hàm. Hai dấu gạch chéo nghĩa là "ở cấu trúc của" (@def:lev-level).
- *Một định thức.* HF đi vòng cho đến khi không còn gì thay đổi, 15 vòng với nước trong bộ hàm nhỏ nhất (@ex:lev-water-rounds). Nó bỏ sót cách các electron tránh nhau.
- *Các hằng số được khớp.* Một phương pháp bán thực nghiệm bỏ đi phần lớn các tích phân. Nó rẻ, và chỉ an toàn ở gần những phân tử đã dùng để khớp nó (@def:lev-semiempirical).
- *Con đường hàm sóng.* MP2 cộng bình phương của mối ghép chia cho khoảng chênh, cho mỗi cặp được nâng (@eq:lev-small-tie). CCSD để các cú nâng biết về nhau, và "(T)" thêm các cú nâng ba bằng một công thức ở cuối.
- *Con đường mật độ.* Một phiếm hàm biến mật độ thành năng lượng (@def:lev-functional). Phiếm hàm chính xác có tồn tại, và không ai biết nó. Một phiếm hàm lai lấy một phần của trao đổi từ HF.
- *Lực hút tầm xa.* HF, LDA, PBE và B3LYP không có nó trong công thức. Một hiệu chỉnh như D4 thêm nó vào mà gần như không tốn thời gian.
- *Cái giá.* Thời gian tăng như $K^p$, với $p$ gần 3, 4, 5 và 7 (@law:lev-scaling). Kích thước gấp đôi thì tốn thời gian gấp 8, 16, 32 hoặc 128 lần.
- *Các sai số.* Với mười lăm phản ứng của chúng ta, độ lớn trung bình đi từ 8,5 kJ/mol của MP2/cc-pVTZ đến 135 của HF/STO-3G. Một phương pháp đắt trong một bộ hàm nhỏ thì tệ hơn một phương pháp rẻ hơn trong một bộ hàm tốt. Các phản ứng có khí oxygen là trường hợp xấu.
- *Sự lựa chọn.* Câu hỏi trước, phương pháp sau. Mọi vế của một hiệu số đều như nhau (@law:lev-same-for-both).
- *Giới hạn.* Mọi phương pháp này đều bắt đầu bằng một định thức. Với một liên kết bị kéo ra rất xa và với nhiều kim loại, khởi đầu ấy là sai (@law:lev-one-determinant).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $E \approx E_1 - K_{12}^2/(E_2 - E_1)$ | @eq:lev-small-tie | mối ghép nhỏ so với khoảng chênh |
| $t = c\,K^p$ | @eq:lev-scaling | phân tử lớn, một phương pháp, một loại bộ hàm, đủ bộ nhớ |
| $P(P+1)/2$ với $P = K(K+1)/2$ | @ex:lev-integrals | mọi lực đẩy khác nhau của $K$ hàm, không bỏ qua cái nào |
