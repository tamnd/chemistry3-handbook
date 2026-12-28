---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/summary.md
source_hash: ce6827cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Các phân tử ở bề mặt của một chất lỏng bị thiếu láng giềng. Điều đó tốn năng lượng, nên chất lỏng giữ cho bề mặt của mình nhỏ. Mọi thứ trong chương này suy ra từ một cái giá ấy. @fig:dro-summary-edge vẽ lại con đường.

::: figure fig:dro-summary-edge {fig=p8-01-summary-edge width=1}
Từ một láng giềng bị thiếu đến một giọt tròn, một vũng dẹt, một giọt đang rơi và một cái màng lạnh. Mỗi mũi tên là một mục.
:::

1. Một bề mặt mới tốn năng lượng vì các phân tử của nó có ít láng giềng hơn. Năng lượng bề mặt là năng lượng Gibbs trên mỗi mét vuông (@def:dro-surface-energy).
2. Bề mặt không phải là một lớp da. Các phân tử của nó đổi chỗ với bên trong, và nó không căng hơn khi rộng ra.
3. Lấy một phần sáu năng lượng giữ một phân tử, chia cho chỗ của nó, thì được đúng cỡ của sức căng, với những phân tử không xoay mình được.
4. Cũng con số ấy là lực dọc theo bề mặt trên mỗi mét chiều dài (@def:dro-surface-tension). Một cái màng có hai mặt, nên nó kéo gấp đôi.
5. Ứng với một thể tích cho trước, quả cầu có bề mặt nhỏ nhất. Khối lập phương có nhiều hơn 24 phần trăm.
6. Chất lỏng chia thành những giọt rộng $d$ có $6/d$ mét vuông cho mỗi mét khối. Giọt càng nhỏ thì càng tốn.
7. Nhỏ hơn độ dài mao dẫn thì giọt tròn, lớn hơn độ dài ấy thì giọt dẹt (@thm:dro-capillary-length). Với nước, độ dài này là 2,7 mm.
8. Một giọt rơi từ ống nặng bằng 0,59 đến 0,66 kết quả của phép tính đơn giản, vì phần kia ở lại (@law:dro-tate). Tỉ số của hai khối lượng cho gần đúng tỉ số của hai sức căng.
9. Bề mặt ấm thì rẻ hơn. Độ dốc của đường là entropy của bề mặt (@thm:dro-surface-entropy). Vì thế một bề mặt mới lấy nhiệt vào.
10. Ở điểm tới hạn, sức căng bằng 0, vì ở cả hai phía có những láng giềng như nhau.
11. Một chất lỏng loang ra trên chất lỏng khác khi hai bề mặt mới cộng lại rẻ hơn bề mặt cũ (@def:dro-spreading).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{d}G = \gamma\,\mathrm{d}A$ | @eq:dro-price-of-area | nhiệt độ, áp suất và lượng chất không đổi |
| $F = 2\gamma L$ | @eq:dro-wire | màng có hai mặt, đứng yên |
| $A/V = 6/d$ | @eq:dro-area-per-volume | những quả cầu cùng một bề rộng $d$ |
| $l_\mathrm{c} = \sqrt{\gamma/(\rho g)}$ | @eq:dro-capillary-length | so sánh kích thước, không phải ranh giới rõ nét |
| $mg = 2\pi r\gamma f$ | @eq:dro-tate | giọt rơi chậm, ống từ $0{,}6\,l_\mathrm{c}$ đến $2{,}4\,l_\mathrm{c}$ |
| $S_A = -\mathrm{d}\gamma/\mathrm{d}T$ | @eq:dro-surface-entropy | chất lỏng tinh khiết cùng hơi của nó |
| $U_A = \gamma + TS_A$ | @eq:dro-surface-total | như trên |
| $S = \gamma_\mathrm{w}-\gamma_\mathrm{o}-\gamma_\mathrm{ow}$ | @eq:dro-spreading | khoảnh khắc đầu, trước khi hai chất lỏng tan vào nhau |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\gamma$ | năng lượng bề mặt, J/m², và sức căng bề mặt, N/m | @sec:dro-cut-a-block |
| $A$ | diện tích bề mặt, m² | @sec:dro-cut-a-block |
| $l_\mathrm{c}$ | độ dài mao dẫn, m | @sec:dro-weight-wants-it-flat |
| $f$ | phần của khối lượng lí tưởng rơi xuống | @sec:dro-half-stays-behind |
| $S_A$ | entropy trên mỗi đơn vị bề mặt, J/(m² K) | @sec:dro-a-surface-takes-heat |
| $U_A$ | năng lượng trên mỗi đơn vị bề mặt, J/m² | @sec:dro-a-surface-takes-heat |
| $S$ | hệ số lan, N/m | @sec:dro-spread-or-lens |

## Những con số nên nhớ

| Đại lượng | Con số |
| -------------------------------------------- | ------------ |
| sức căng của nước ở 25 °C | 72 mN/m |
| phần lớn chất lỏng có phân tử nhỏ | 18 đến 30 mN/m |
| thuỷ ngân | 485 mN/m |
| mặt chung giữa nước và một loại dầu ăn | khoảng 20 đến 25 mN/m |
| độ dài mao dẫn của nước | 2,7 mm |
| chiều cao của một vũng rộng không làm ướt mặt bàn | 5,4 mm |
| bề mặt của một lít nước chia thành giọt 1 µm | 6000 m², giá 432 J |
| mức giảm sức căng của nước khi nóng lên | 0,15 mN/m cho mỗi kelvin |

## Gập sách lại

1. Hãy vẽ một phân tử bên trong và một phân tử ở rìa. Dùng hình ấy giải thích vì sao giọt nước tròn, mà không dùng chữ "da".
2. Vì sao lực trên mỗi mét và năng lượng trên mỗi mét vuông là một?
3. Một giọt 1 mm và một vũng 10 cm đều là nước. Độ dài nào phân biệt chúng, và nó từ đâu ra?
4. Bạn có một cái ống, một cái cân và một chai nước. Làm sao bạn tìm được sức căng của một chất lỏng lạ, và những sai số nào biến mất?
5. Bạn kéo rộng một cái màng thật chậm, rồi thật nhanh. Trong màng có gì khác nhau?
6. Một loại dầu thành váng trên bát canh, một loại khác loang ra trên nước sạch. Ba con số nào quyết định?
