---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/summary.md
source_hash: f6c03ea7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cốc nước cam và một cốc nước máy có hydrogen nặng nhẹ khác nhau, và cả hai phép đo đều đúng. Chúng ta đã bắt đầu từ đó, và nó lấy hằng số ra khỏi bảng tuần hoàn rồi đặt một trung bình vào chỗ ấy. Một trung bình thì tuỳ vào ai bỏ phiếu.

- *Trung bình.* Nguyên tử khối là điểm thăng bằng của các đồng vị. Khối lượng của chúng cố định, còn phần của chúng thì không (@def:awt-isotopic-abundance).
- *Delta.* Không ai đếm trực tiếp 158 nguyên tử trong một triệu. Ta so sánh với một mẫu chuẩn trong cùng một máy, và thừa số chưa biết bị triệt tiêu (@def:awt-delta).
- *Khoảng.* Với 14 nguyên tố, bảng in hai đầu mút. Điều đó nói rằng các vật liệu bình thường khác nhau, chứ không phải có ai đo kém (@def:awt-standard).
- *Các chữ số.* Có một đồng vị thì không phải đếm, nên vàng có chín chữ số. Chì nhận thêm nguyên tử mới từ uranium và thorium, nên khối lượng của nó tuỳ vào mỏ.
- *Khối lượng mol.* Phần chưa chắc của nó thường ẩn sau buret và cái cân. Nó lộ ra với chì, argon, lithium và kẽm.
- *Món quà.* Mưa nhẹ dần trên đường đi, và vì thế một con sông mang nơi chốn của mình ở chữ số thập phân thứ năm.

Nếu bạn biết điều gì về mẫu của mình, hãy dùng nó. @fig:awt-summary-map cho thấy điều đó đáng giá bao nhiêu.

::: figure fig:awt-summary-map {fig=f3-12-summary-map width=1}
Hai con đường đến một nguyên tử khối của hydrogen. Một phép đo trên chính mẫu ấy cho một giá trị chắc hơn 300 lần so với điều bảng có thể cho.
:::

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\bar{m} = x_1 m_1 + x_2 m_2$ | @eq:awt-weight | luôn đúng; thêm đồng vị thì thêm số hạng |
| $x_2 = \frac{\bar{m} - m_1}{m_2 - m_1}$ | @eq:awt-share | chỉ có hai đồng vị |
| $\delta = \frac{R}{R_\mathrm{std}} - 1$ | @eq:awt-delta | luôn đúng; đây là một định nghĩa |
| $1{,}57\times 10^{-7}$ cho mỗi phần nghìn | @eq:awt-step | hydrogen ở gần nước chuẩn; chỗ cong nhỏ hơn nhiều so với mọi phép đo |
| $u = \frac{b - a}{\sqrt{12}}$ | @eq:awt-interval | bạn không biết gì về mẫu, chỉ biết nó bình thường |
| $m = u_m\,\frac{M}{u(M)}$ | @eq:awt-crossover | độ không đảm bảo của cân như nhau cho mọi khối lượng |
| $\frac{R'}{R} = \frac{1}{f + (1-f)/0{,}9}$ | @eq:awt-rain | đám mây giữ một nhiệt độ và không nhận thêm nước |

Dòng thứ ba có ích vượt xa hydrogen. Ở đâu máy có một thừa số chưa biết, ở đó tỉ số với một mẫu chuẩn an toàn hơn một giá trị.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $A_\mathrm{r}$ | nguyên tử khối, không có đơn vị | @sec:a-mean-with-weights |
| $\bar{m}$, $m_1$, $m_2$ | khối lượng trung bình của các nguyên tử, khối lượng của hai đồng vị, u | @sec:a-mean-with-weights |
| $x_1$, $x_2$ | phần của các đồng vị, không có đơn vị | @sec:a-mean-with-weights |
| $R$, $R_\mathrm{std}$ | số nguyên tử nặng cho mỗi nguyên tử nhẹ, trong mẫu và trong mẫu chuẩn, không có đơn vị | @sec:the-delta |
| $\delta$ | delta đồng vị, tính bằng ‰ | @sec:the-delta |
| $a$, $b$ | đầu dưới và đầu trên của một khoảng | @sec:awt-one-number |
| $M$, $u(M)$ | khối lượng mol và độ không đảm bảo của nó, g/mol | @sec:a-molar-mass-with-a-doubt |
| $u_m$ | độ không đảm bảo của một phép cân, g | @sec:awt-when-it-matters |
| $f$ | phần nước của một đám mây ở lại dạng hơi, không có đơn vị | @sec:awt-rain-out |

## Sáu câu hỏi cho ngày mai

Hãy thử vào ngày mai, không mở sách. Trong ngoặc là chỗ để xem lại sau đó.

1. Không nguyên tử chlorine nào có khối lượng 35,45 u. Vậy con số ấy cho bạn biết điều gì? (@sec:a-mean-with-weights)
2. Một cái máy cho mọi tỉ số cao hơn thật 9 phần trăm. Làm sao delta của nó vẫn đúng được? (@sec:the-delta)
3. [1,00784; 1,00811] hứa gì về chai của bạn, và không hứa gì? (@sec:why-an-interval)
4. Vì sao vàng có chín chữ số, còn chì chỉ có bốn? (@sec:the-sure-and-the-unsure)
5. Trong một phép chuẩn độ, những dòng nào của bảng thành phần lớn hơn khối lượng mol? Khi nào thì ngược lại? (@sec:a-molar-mass-with-a-doubt)
6. Trong hai con sông, một gần bờ biển ấm và một sau dãy núi cao, sông nào có nước nhẹ hơn, và vì sao? (@sec:water-tells-where-it-fell)
