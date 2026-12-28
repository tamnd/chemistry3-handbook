---
title: Một cái hố và một ngọn đồi
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/03-a-hole-and-a-hill.md
source_hash: 4ab2a0be
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một đường cong, $f(r)$, và bạn muốn có tổng của nó theo cả không gian quanh một nguyên tử. Đường cong có phần âm và phần dương. Rốt cuộc mọi chuyện chỉ còn là hai diện tích.

## Lớp ở xa có nhiều chỗ hơn {#sec:vir-shells}

Hãy cắt không gian quanh nguyên tử thành từng lớp, như củ hành. Một lớp ở giữa $r$ và $r + \mathrm{d}r$ có diện tích mặt $4\pi r^2$ và bề dày $\mathrm{d}r$. Vậy chỗ trong lớp là $4\pi r^2\,\mathrm{d}r$. @fig:vir-shells có hai lớp dày bằng nhau. Lớp ngoài ở xa gấp đôi và có nhiều chỗ gấp bốn.

::: figure fig:vir-shells {fig=p6-10-shells-count-more width=1}
Hai lớp quanh một nguyên tử, cắt mở ra. Chúng dày bằng nhau. Ở khoảng cách gấp đôi, có nhiều chỗ gấp bốn.
:::

Đó là lí do một lực hút yếu có thể thắng một bức tường cứng. Bức tường mạnh, nhưng nó ở gần, và ở đó có ít chỗ. Thung lũng nông, nhưng nó nằm ở xa hơn.

Mọi chỗ trong một lớp có cùng $f(r)$. Vậy phần chỗ thêm của một cặp là
$$ v_\mathrm{x} = \int_0^\infty f(r)\,4\pi r^2\,\mathrm{d}r. $$ {#eq:vir-extra-room}

::: derivation der:vir-b-of-t (Từ một cặp đến chất khí) {lean="none: một đạo hàm của logarit và một phép so với chuỗi virial"}
1. Lấy @eq:vir-ln-z và dùng $Q$ của @eq:vir-q-from-z. Chỉ có $Z$ phụ thuộc vào thể tích:
$$ \ln Q = N\ln V + \frac{N^2v_\mathrm{x}}{2V} + \text{các số hạng không có } V. $$
2. Áp suất bằng $kT$ nhân với độ dốc theo $V$:
$$ p = kT\left(\frac NV - \frac{N^2v_\mathrm{x}}{2V^2}\right). $$
3. Với một mol, hãy chia cho $RT/V_\mathrm{m}$ và so với @eq:fug-virial:
$$ B(T) = -\tfrac12N_\mathrm{A}v_\mathrm{x}. $$ {#eq:vir-b-from-room}

*Kiểm tra.* Quả cầu cứng có $v_\mathrm{x} = -\tfrac43\pi d^3$. Điều này cho $\tfrac23\pi N_\mathrm{A}d^3$, như trong @law:vir-hard-balls.
:::

Hãy để ý các dấu. Phần chỗ thêm dương làm áp suất giảm. Vì sao? Nén chất khí lại thì có thêm nhiều cặp vào thung lũng. Vậy nén nó tốn ít hơn so với nén các điểm.

::: law law:vir-b-of-t (Hệ số virial thứ hai từ một cặp) {lean="none: phần dẫn ra ở ngay trước, cho một khí loãng gồm các phân tử tròn"}
Các phân tử có thế tương tác cặp $u(r)$ có
$$ B(T) = -2\pi N_\mathrm{A}\int_0^\infty\left(\mathrm{e}^{-u(r)/(kT)} - 1\right)r^2\,\mathrm{d}r. $$ {#eq:vir-b-of-t}
:::

Tập P3 đã dùng công thức này và hứa rằng nó sẽ được dẫn ra ở đây (@eq:fug-b-pair). Hãy đọc nó cùng với @fig:vir-hole-hill. Đường cong trong hình là $f(r)\,r^2$ chứ không phải $f(r)$, vì lớp ở xa có nhiều chỗ hơn. Diện tích của cái hố là phần mà kích thước của nguyên tử chiếm lấy. Diện tích của ngọn đồi là phần mà lực hút cho. Ở 300 K, cái hố có 46,0 cm³/mol và ngọn đồi có 61,6, cả hai đều đã nhân với $2\pi N_\mathrm{A}$. Vậy với đường cong này, $B(T)$ là $46{,}0 - 61{,}6 = -15{,}6$ cm³/mol.

::: figure fig:vir-hole-hill {fig=p6-10-hole-and-hill width=1}
Argon ở 300 K, với đường cong của cặp trong @fig:vir-pair-curve. Đường vẽ là $f(r)\,r^2$. Dưới vạch số không là cái hố, trên vạch là ngọn đồi. Mỗi diện tích được ghi sau khi nhân với $2\pi N_\mathrm{A}$.
:::

## Hãy làm nó nóng lên {#sec:vir-warm}

Nhiệt làm gì với hai diện tích? Bức tường dốc đến mức cái hố hầu như không đổi. Ngọn đồi thì thấp đi, vì một cặp nóng ít để ý đến thung lũng hơn. Trong @fig:vir-warm, bạn tự làm được điều này.

::: figure fig:vir-warm {fig=p6-10-warm-the-pair width=1 interactive=warm-the-pair}
Cái hố và ngọn đồi ở 200 K, cùng giá trị của $B(T)$. Trong hình động, bạn thay đổi nhiệt độ và xem ở đâu hai bên bằng nhau.
:::

@fig:vir-three-areas đặt ba nhiệt độ cạnh nhau. Ở 100 K, ngọn đồi lớn hơn cái hố rất nhiều. Ở 403 K, chúng bằng nhau. Ở 700 K, cái hố thắng. Đó chính là chỗ đổi dấu.

::: figure fig:vir-three-areas {fig=p6-10-three-temperatures-three-areas width=1}
Cùng một cặp nguyên tử ở 100, 403 và 700 K: ngọn đồi thắng, hai bên bằng nhau, cái hố thắng. Cả ba hình có cùng tỉ lệ.
:::

Nó cũng cho biết vì sao đường $B(T)$ dốc khi lạnh và thoải khi nóng. Độ cao của ngọn đồi là $\mathrm{e}^{\varepsilon/(kT)} - 1$. Khi lạnh, nó tăng mỗi lúc một nhanh. Khi nóng, nó chậm rãi đi về không, còn cái hố vẫn ở đó. *Khi nóng, chỉ còn lại kích thước của các nguyên tử.*

## Một thung lũng vách thẳng {#sec:vir-square-well}

Muốn cộng đường cong của @fig:vir-hole-hill, bạn cần một chương trình hoặc giấy kẻ ô. Bài thực hành của chương này dùng giấy. Nhưng có một mẹo, và với nó bạn chỉ cần bút chì. Hãy thay thung lũng thật bằng một thung lũng có vách thẳng, như trong @fig:vir-square-well. Nó có ba con số.

- $d$, đường kính: không tâm nào vào gần hơn $d$.
- $\lambda$, tầm với: thung lũng kéo dài từ $d$ đến $\lambda d$. Đó là một con số không có đơn vị.
- $\varepsilon$, độ sâu của thung lũng, viết thành một số dương.

::: figure fig:vir-square-well {fig=p6-10-square-well width=1}
Một thung lũng vách thẳng. Đó là một mô hình. Năng lượng của một cặp nguyên tử không bao giờ có góc.
:::

Bây giờ $f(r)$ chỉ có ba giá trị: $-1$ ở trong, $\mathrm{e}^{\varepsilon/(kT)} - 1$ ở thung lũng, và 0 ở ngoài. @fig:vir-two-blocks vẽ hai khối ấy.

::: figure fig:vir-two-blocks {fig=p6-10-area-as-two-blocks width=1}
Cái tổng trở thành hai khối. Trái: quả cầu có bán kính $d$, nơi mỗi chỗ mất một. Phải: lớp từ $d$ đến $\lambda d$, nơi mỗi chỗ được thêm một chút. Ở 300 K, lớp này có nhiều chỗ gấp 3,9 lần quả cầu, và mỗi chỗ trong đó được thêm 0,36.
:::

::: derivation der:vir-square-well (Hai khối) {lean="none: thể tích của một quả cầu và của một lớp, mỗi cái nhân với một hằng số"}
1. Quả cầu có bán kính $d$ có thể tích $\tfrac43\pi d^3$. Mỗi chỗ được tính là $-1$.
2. Lớp có thể tích $\tfrac43\pi(\lambda d)^3 - \tfrac43\pi d^3$. Đó là thể tích của quả cầu nhân với $\lambda^3 - 1$. Mỗi chỗ được tính là $\mathrm{e}^{\varepsilon/(kT)} - 1$.
3. Cộng hai phần và nhân với $-\tfrac12N_\mathrm{A}$ (@eq:vir-b-from-room). Thể tích của quả cầu trở thành $b = \tfrac23\pi N_\mathrm{A}d^3$, và nó đứng trước cả hai phần.
:::

::: law law:vir-square-well (Thung lũng vách thẳng) {lean="none: phần dẫn ra ở ngay trước"}
Với ba con số $d$, $\lambda$ và $\varepsilon$
$$ B(T) = b\left[1 - (\lambda^3 - 1)\left(\mathrm{e}^{\varepsilon/(kT)} - 1\right)\right], \qquad b = \tfrac23\pi N_\mathrm{A}d^3. $$ {#eq:vir-square-well}
:::

::: example ex:vir-argon-300 (Argon ở 300 K với một cây bút chì)
Ba con số của argon là $d = 0{,}307$ nm, $\lambda = 1{,}70$ và $\varepsilon/k = 93$ K. (Mục sau sẽ tìm ra chúng.)

*Chỗ trong lớp:* $1{,}70^3 - 1 = 3{,}913$ lần chỗ trong quả cầu.

*Mỗi chỗ trong đó được thêm:* $\mathrm{e}^{93/300} - 1 = 0{,}3634$.

*Ngọn đồi chia cho cái hố:* $3{,}913\times0{,}3634 = 1{,}422$. Vậy lực hút thắng, và thắng 42 %.

*Với $b$* của @ex:vir-hard-balls:
$$ B = \qty{36.49}{cm^3/mol}\times(1 - \qty{1.422}{}) = \qty{-15.4}{cm^3/mol}. $$
Bảng số ghi −15,2.

*Nhìn lại.* Câu trả lời là hiệu nhỏ của hai con số lớn, 36,5 và 51,9. Sai một phần trăm ở ngọn đồi làm $B(T)$ lệch nửa đơn vị. Đó là lí do các chất khí kể được nhiều đến thế về nguyên tử của chúng.
:::

::: example ex:vir-boyle (Nơi đổi dấu)
$B(T)$ bằng không khi ngọn đồi lớn bằng cái hố. Khi ấy $(\lambda^3 - 1)(\mathrm{e}^{\varepsilon/(kT)} - 1) = 1$. Hãy tìm thừa số: $\mathrm{e}^{\varepsilon/(kT)} = 1 + 1/3{,}913 = 1{,}2556$. Logarit của nó là 0,2276, và
$$ T = \frac{\qty{93}{K}}{\ln(1 + 1/\qty{3.913}{})} = \qty{409}{K}. $$
Tập P3 gọi đó là *nhiệt độ Boyle* (@sec:fug-boyle). Bảng số có −0,8 ở 400 K, nên chỗ bằng không thật nằm cao hơn một chút. *Kích thước $d$ không có trong công thức này.* Một cặp kể kích thước và lực hút của mình trên hai trang khác nhau.
:::

::: check chk:vir-areas
1. @fig:vir-check-order có ba cặp diện tích, A, B và C. Hãy xếp chúng theo thứ tự, từ $B(T)$ thấp nhất đến cao nhất.
2. Cả ba là của cùng một chất khí. Hãy xếp chúng theo nhiệt độ.
3. Một thung lũng được dời ra xa hơn, giữ nguyên độ sâu và bề rộng tính bằng nm. $B(T)$ thay đổi thế nào?
:::

::: figure fig:vir-check-order {fig=p6-10-check-order-the-areas width=1}
Ba lần một cái hố và một ngọn đồi, của một chất khí ở ba nhiệt độ.
:::

Bạn đã biết đường đi từ một cặp đến chất khí. Cái bình thì hỏi đường đi ngược lại.
