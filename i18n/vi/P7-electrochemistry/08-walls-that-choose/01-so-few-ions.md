---
title: Chỉ vài ion thôi
source: content/P7-electrochemistry/08-walls-that-choose/01-so-few-ions.md
source_hash: 97ff5046
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập P3 để ion potassium dừng lại ở −86 mV. Tập ấy cho bạn biết ion dừng *ở đâu*. Nó không nói đến lúc ấy đã có bao nhiêu ion rời tế bào. Hãy đoán trước khi đọc tiếp. Một phần mười số ion chăng? Hay một phần trăm?

## Bức tường là một tụ điện {#sec:wal-capacitor}

Hãy bắt đầu với một bức tường giữa hai chỗ nước mặn, chưa có điện áp. Bên trong có nhiều ion potassium, bên ngoài có ít. Bây giờ hãy mở trong tường những cánh cửa chỉ vừa cho ion potassium.

Ion đập vào tường từ cả hai bên, không lúc nào ngừng. Bên nào đông hơn thì có nhiều ion gặp cửa hơn. Vì thế, lúc đầu ion potassium đi ra nhiều hơn đi vào. Bạn đồng hành của nó, một ion âm, phải ở lại. Mỗi ion ra đi làm bên trong âm thêm một chút và bên ngoài dương thêm một chút. Điều này kéo những ion sau trở lại. Ở −86 mV, số đi vào bằng số đi ra, và dòng tổng cộng dừng lại.

::: figure fig:wal-three-views-wall {fig=p7-08-three-views-wall width=1}
Bức tường của một tế bào, nhìn theo ba cách. Cái bạn thấy: một sợi thần kinh trong nước mặn. Các hạt: những cánh cửa cho ion potassium, vài điện tích dương dư ở bên ngoài và cũng chừng ấy điện tích âm ở bên trong. Kí hiệu: điện thế nằm ngang trong cả hai chỗ nước và thay đổi ở trong tường. Kích thước không vẽ đúng tỉ lệ.
:::

Các điện tích dư không toả ra khắp nước. Điện tích âm ở trong và điện tích dương ở ngoài kéo nhau, nên cả hai nằm sát tường. Hai đám đông trái dấu với một lớp mỏng ở giữa: đó là một [tụ điện]{.idx}. @sec:sit-few-electrons đã gặp một tụ điện như thế ở mặt kim loại.

::: figure fig:wal-wall-is-a-capacitor {fig=p7-08-wall-is-a-capacitor width=1}
Hai chỗ nước mặn dẫn điện, còn bức tường béo ở giữa thì không. Vậy bức tường là lớp cách điện của một tụ điện, và hai chỗ nước là hai tấm của nó. Hình vẽ không theo tỉ lệ.
:::

Ta cần một quy ước về dấu, và ta chọn quy ước mà người ta dùng cho tế bào.

::: definition def:wal-membrane-potential (Thế màng) {lean="none: một định nghĩa"}
**Thế màng** là điện thế bên trong trừ điện thế bên ngoài:
$$ \Delta\varphi = \varphi_\mathrm{in} - \varphi_\mathrm{out}. $$ {#eq:wal-membrane-potential}
:::

Với một khối gel hay một bầu thuỷ tinh, ta cũng nói rõ bên nào là "trong". Tế bào khi nghỉ có $\Delta\varphi < 0$.

Bây giờ ta đếm. Một tụ điện có điện dung $C$ và điện áp $U$ giữ điện tích $Q = CU$ trên mỗi mặt. Tường của các tế bào khá giống nhau: chúng có khoảng 1 µF trên mỗi xentimét vuông, tức là 0,01 F/m² [@bionumbersvoltage2026].

::: example ex:wal-count (Cần bao nhiêu ion để có 90 mV?)
Một tế bào tròn có bán kính 10 µm, và nước của nó có 0,1 mol/L ion potassium. Bao nhiêu ion potassium phải ra đi để bên trong âm hơn 90 mV? Đó là phần nào của tất cả?

*Cho một xentimét vuông.* $Q = 1\ \text{µF} \times 0{,}090\ \text{V} = 9{,}0\times10^{-8}$ C. Một ion có $1{,}602\times10^{-19}$ C. Vậy ta cần $5{,}6\times10^{11}$ ion.

*Cho cả tế bào.* Bề mặt của nó là $4\pi r^2 = 1{,}26\times10^{-5}$ cm². Ta được $7{,}1\times10^6$ ion, bảy triệu.

*Toàn bộ ion potassium.* Thể tích là $\tfrac43\pi r^3 = 4{,}19\times10^{-12}$ L. Với 0,1 mol/L, trong đó có $4{,}19\times10^{-13}$ mol, tức là $2{,}5\times10^{11}$ ion.

*Phần ra đi.* $7{,}1\times10^6/2{,}5\times10^{11} = 2{,}8\times10^{-5}$. Cứ 100 000 ion potassium thì có ba ion đã đi.
:::

::: figure fig:wal-one-in-thirty-thousand {fig=p7-08-one-in-thirty-thousand width=1}
Mỗi chấm thay cho một ion potassium trong tế bào của @ex:wal-count. Có 36 000 chấm. Một chấm trong số đó, chấm to, đã ra ngoài, và thế là có 90 mV.
:::

Vậy câu trả lời cho câu hỏi đầu tiên của mục này là một ion trong 36 000. Không nhà hoá học nào tìm ra chỗ thiếu ấy bằng phép phân tích. Một phép phân tích cẩn thận cho bốn chữ số, mà ở đây chỉ chữ số thứ năm thay đổi. Nếu bạn phân tích nước bên trong thì nó trung hoà, trong chừng mực bạn đo được (@sec:mob-stays-neutral). Vậy mà điện áp vẫn có đó.

*Nồng độ thì tốn nhiều chất. Điện áp thì gần như không tốn gì.* Mục nào của chương này bạn cũng sẽ cần câu ấy.

## Kích thước có quan trọng không? {#sec:wal-size}

Hãy đếm lại bằng chữ. Điện tích trên tường đi theo bề mặt, $4\pi r^2$, còn kho ion đi theo thể tích, $\tfrac43\pi r^3$. Phần phải ra đi là
$$ \text{phần} = \frac{C\,|\Delta\varphi| \cdot 4\pi r^2}{F c\cdot\tfrac43\pi r^3} = \frac{3\,C\,|\Delta\varphi|}{F\,c\,r}. $$ {#eq:wal-part}
Tế bào lớn hơn cần phần nhỏ hơn. Tế bào nhỏ hơn cần phần lớn hơn, vì với mỗi giọt nước nó có nhiều tường hơn.

::: figure fig:wal-check-how-many {fig=p7-08-check-how-many width=1}
Cho câu hỏi 1. Ba tế bào tròn với 0,1 mol/L ion potassium và 90 mV. Bạn biết một phần, và bạn tìm hai phần còn lại.
:::

## Tường mỏng, điện trường mạnh {#sec:wal-field}

Chín mươi milivôn là ít. Một viên pin nhỏ có gần mười bảy lần nhiều hơn. Nhưng điện áp này nằm trên một bức tường dày chừng 5 nm. Hãy chia:
$$ \frac{\qty{0.090}{V}}{\qty{5e-9}{m}} = \qty{1.8e7}{V/m}. $$
Đó là 18 triệu vôn trên mỗi mét. Trong không khí khô, tia lửa nhảy qua khi điện trường đạt khoảng 3 triệu [@wikipediadielectric2026]. Điện trường trong tường của mỗi tế bào trong người bạn mạnh gấp sáu lần thế (@fig:wal-thin-wall-large-field).

::: figure fig:wal-thin-wall-large-field {fig=p7-08-thin-wall-large-field width=1}
Điện thế qua một bức tường 5 nm, tính cho 90 mV. Đường đứt nét là độ dốc lớn nhất mà không khí chịu được trước khi có tia lửa. Con số cho không khí lấy từ những khe rộng hơn nhiều, nên ở đây nó chỉ là một cái thước để so.
:::

Cánh cửa trong tường là một phân tử lớn, và có những phần của nó mang điện tích. Điện trường cỡ ấy xô đẩy những phần này. Vì thế, điện áp chỉ cần đổi một chút là cửa có thể mở hoặc đóng. @sec:wal-gate cần những cánh cửa như vậy.

::: check chk:so-few-ions
1. Hãy điền vào các chỗ trống của @fig:wal-check-how-many. Không dùng máy tính.
2. Một tế bào có $\Delta\varphi = -90$ mV. Bạn tăng gấp đôi ion potassium ở *cả hai* bên. Điện áp mà ở đó ion potassium dừng lại thay đổi thế nào? Số ion phải ra đi thay đổi thế nào?
3. Một người bạn nói: "Bên trong âm, vậy ở đó phải có nhiều ion âm hơn ion dương rất nhiều." Câu ấy đúng chỗ nào, sai chỗ nào?
4. Các ion dư nằm ở đâu: khắp nơi trong nước, hay ở sát tường? Hãy nêu lí do.
:::

Ở đây chỉ một loại ion qua được. Nếu muối qua được, cả hai ion của nó, còn một ion *khác* thì không, chuyện gì sẽ xảy ra? Khi ấy có một điều mới, và nó thậm chí không cần đến bức tường.
