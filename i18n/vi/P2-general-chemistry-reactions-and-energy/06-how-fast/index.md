---
title: Nhanh đến mức nào?
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/index.md
source_hash: 3ffa2e81
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fas-opening {fig=p2-06-opening width=1}
Hai chất lỏng trong và một đồng hồ bấm giờ. Sau 116 giây cốc vẫn trong, hai giây sau nó đã xanh lam đậm. Đây là hình vẽ, không phải ảnh chụp. Thời gian lấy từ một lần làm năm 2019, khi đồng hồ dừng ở 117 s [@kerr2019, Table 1].
:::

Trên bàn có hai cái cốc. Một cốc chứa vitamin C và một ít iodine (iốt) trong nước. Cốc kia chứa tinh bột trong nước và hydrogen peroxide, tức nước oxy già mua ở hiệu thuốc. Cả hai đều không màu. Có người rót cốc này vào cốc kia, như trong @fig:fas-opening, rồi bấm đồng hồ.

Không có gì xảy ra. Một phút sau vẫn không có gì, và bạn bắt đầu nghĩ là mình đã làm sai. Rồi cả cốc chuyển sang màu xanh lam đậm, chỉ trong khoảng một giây.

Năm 2019, ba tác giả ở một khoa toán pha cùng những lượng ấy hai lần. Đồng hồ dừng ở 117 s và ở 122 s [@kerr2019, Table 1]. Vậy thời gian chờ không phải là ngẫu nhiên. Có thứ gì đó trong cốc giữ nhịp, và ở hai lần này nó chỉ sai lệch vài phần trăm.

Điều gì diễn ra trong cốc suốt hai phút ấy? Hãy bỏ phiếu, dù chỉ có một mình bạn:

1. Không có gì. Hai chất lỏng cần hai phút rồi mới bắt đầu.
2. Màu xanh lam hình thành ngay từ giây đầu tiên. Lúc đầu nó quá nhạt nên không nhìn thấy.
3. Có một phản ứng chạy ngay từ giây đầu tiên, và có thứ khác xoá đi kết quả của nó.

Mắt bạn không quyết định được. Trong cả ba trường hợp, cốc trông như nhau. Muốn quyết định, bạn phải hỏi phản ứng nhanh đến mức nào, và trả lời bằng một con số. Chương này cho thấy cách tìm con số đó, nó phụ thuộc thế nào vào những gì bạn rót vào, và nó cho biết gì về các phân tử. Đến cuối chương, bạn có thể nói trước khi nào một cốc mới sẽ chuyển sang màu xanh lam, ngay khi chưa pha nó, và có thể sai bao nhiêu.

## Mục tiêu

Sau chương này bạn có thể:

- đọc tốc độ của một phản ứng từ bảng và từ đồ thị, kèm đơn vị;
- tìm bậc của một phản ứng từ các thời gian đo được hoặc từ dạng của một đường cong, và nói mình chắc chắn đến đâu;
- nói trước thời gian của một đồng hồ iodine mà chưa ai pha;
- giải thích vì sao mười độ làm tốc độ thay đổi nhiều đến thế, và năng lượng hoạt hoá có vai trò gì;
- tìm năng lượng hoạt hoá từ các hằng số tốc độ, và nói trước tốc độ ở một nhiệt độ mà chưa ai đo;
- kiểm tra một cơ chế bằng một phương trình tốc độ phản ứng đo được, và nói giai đoạn nào quyết định nhịp chung.

## Bạn đã sẵn sàng chưa?

1. Bạn cho \qty{5.0}{mL} một chất lỏng có \qty{0.0400}{mol/L} vitamin C vào cốc rồi thêm nước đến \qty{25}{mL}. Bây giờ nồng độ là bao nhiêu? Chương 2 có sự pha loãng.
2. Một đường thẳng đi qua hai điểm $(2, 10)$ và $(6, 4)$. Độ dốc của nó là bao nhiêu? Độ dốc của đồ thị nằm ở tập S14 của bộ sách phổ thông.
3. Hydrogen peroxide, $\ce{H2O2}$, biến ion iodide, $\ce{I-}$, thành iodine, $\ce{I2}$. Ion hydrogen, $\ce{H+}$, tham gia phản ứng, và nước được tạo thành. Hãy viết phương trình sao cho số nguyên tử và điện tích cân bằng. Chương 1 của tập này chỉ cách làm.
4. Đạo hàm của $f(t) = 10 - 3t$ là gì, và nó cho biết gì về đồ thị? Nếu cần, hãy đọc math3:N1, Chương 7.
5. Với $x$ nào thì $e^x = \frac{1}{2}$? Dùng phím $\ln$ trên máy tính bỏ túi. Logarit nằm ở math3:N1, Chương 16.

Đáp án là \qty{0.0080}{mol/L}; $-1{,}5$; $\ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O}$; $-3$, độ dốc của đường thẳng tại mọi điểm; $x = -\ln 2 = -0{,}693$.

## Dự đoán

Trước khi đọc tiếp, hãy viết câu trả lời của bạn cho hai câu hỏi sau, mỗi câu kèm một lí do. Bạn pha lại cốc ấy với lượng vitamin C gấp đôi. Thời gian chờ còn một nửa, giữ nguyên hay dài gấp đôi? Sau đó bạn trở về công thức đầu và lấy lượng iodine gấp đôi. Thời gian chờ giữ nguyên, còn một nửa hay còn một phần tư? @sec:how-an-order-is-found trả lời cả hai câu bằng những thời gian đo được.
