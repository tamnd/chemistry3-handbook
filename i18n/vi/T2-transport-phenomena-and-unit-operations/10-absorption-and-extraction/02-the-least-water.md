---
title: Lượng nước ít nhất
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/02-the-least-water.md
source_hash: f58ab075
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước tốn tiền. Một cái bơm phải đưa nó lên đỉnh, và sau đó còn phải có người làm sạch nó. Vậy hãy vặn nhỏ vòi đi một chút, rồi một chút nữa. Bạn đi được đến đâu?

## Đường thẳng chạm vào đường cong {#sec:abx-touch}

Hai phần mol của khí đã định trước: 2 phần trăm đi vào, và chỉ được phép ra 0,1 phần trăm. Hãy vặn nhỏ vòi. Đường của @eq:abx-line giữ nguyên đầu ở đỉnh tháp, và nó nằm ngang dần, vì độ dốc của nó là $\dot n_\mathrm{L}/\dot n_\mathrm{G}$. Ở đáy tháp, nước đi ra mang theo ngày càng nhiều.

::: figure fig:abx-line-that-touches {fig=t2-10-line-that-touches width=1}
Bốn phép rửa với cùng một dòng khí và ngày càng ít nước. Đường thẳng quay quanh đầu trái của nó. Với 1,14 mol nước cho mỗi mol khí, nó chạm vào đường cong. Ít hơn nữa thì nó cắt qua. Do tính ra.
:::

Cuối cùng, đường thẳng gặp đường cong (@fig:abx-line-that-touches). Ở điểm ấy khí và nước đồng ý với nhau, và không còn gì đi sang nữa. Tháp nào đến gần điểm ấy thì cần thêm ngày càng nhiều chiều cao để được ngày càng ít. Nếu bạn đi xa hơn, đường thẳng cắt qua đường cong. Khi ấy khí ở đáy sẽ phải cho một thứ nước giàu hơn mức mà khí cho phép. Không cái tháp nào làm được điều đó, dù cao đến đâu.

::: theorem thm:abx-least-solvent (Dung môi ít nhất) {lean="none: một phép cân bằng trên mô hình của một cái tháp, không phải một mệnh đề chỉ thuộc toán học"}
Một chất khí loãng được rửa ngược chiều từ $y_\mathrm{in}$ xuống $y_\mathrm{out}$, và đường cân bằng là đường thẳng $y^* = Kx$. Khi ấy tháp nào cũng cần nhiều chất lỏng hơn
$$ \left(\frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\right)_\mathrm{min} = \frac{y_\mathrm{in} - y_\mathrm{out}}{y_\mathrm{in}/K - x_\mathrm{in}} . $$ {#eq:abx-least-solvent}
:::

::: derivation der:abx-least-solvent (Nước đầy đến hết mức) {for=thm:abx-least-solvent lean="none: các bước là những cân bằng của một mô hình"}
1. Chất lỏng đi ra ở đáy, nơi khí đi vào. Nhiều nhất là nó cân bằng với khí này: $x_\mathrm{out} = y_\mathrm{in}/K$. Nó không giữ được nhiều hơn.
2. Cân bằng của cả tháp: khí mất bao nhiêu thì chất lỏng được bấy nhiêu. Vậy $\dot n_\mathrm{G}\,(y_\mathrm{in} - y_\mathrm{out}) = \dot n_\mathrm{L}\,(x_\mathrm{out} - x_\mathrm{in})$.
3. Đặt $x_\mathrm{out}$ lớn nhất vào phép cân bằng rồi chia. Ít chất lỏng hơn thì nó phải giữ nhiều hơn sức của nó.
:::

Đây cũng là giới hạn như hồi lưu nhỏ nhất ở Chương 9. Ở đó, đường thẳng chạm vào đường cong nghĩa là một cái tháp cao vô tận, và ở đây cũng thế. Hãy để ý một chữ trong định lí: đường cân bằng phải thẳng. Nếu nó cong thì đường làm việc có thể chạm vào nó ở giữa tháp, và khi ấy bạn phải nhìn hình.

## Đếm số bậc {#sec:abx-stages}

Bây giờ hãy lấy một cái tháp có mâm. Trên mỗi mâm, khí và nước đi đến chỗ đồng ý rồi chia tay. Phép rửa này cần bao nhiêu mâm?

Bạn đã làm việc này rồi, với những cái áo. Áo mang nước bẩn từ chậu này sang chậu khác, và nước sạch đi ngược lại. Khí chính là cái áo. Nó mang chất ấy lên, từ mâm này sang mâm khác. Có một điều mới: nước không nhận chất ấy theo tỉ lệ một đổi một. Vậy hãy so xem hai dòng *giữ được* bao nhiêu. Cứ mỗi mol khí đến với phần $y$ thì chất lỏng mang đến $\dot n_\mathrm{L}/\dot n_\mathrm{G}$ mol, và mỗi mol giữ được $y/K$. Tỉ số của hai bên là *hệ số rửa*
$$ \Phi = \frac{\dot n_\mathrm{L}}{K\,\dot n_\mathrm{G}} . $$ {#eq:abx-wash-factor}
Nó là một con số thuần tuý. Trên hình, nó là độ dốc của đường làm việc chia cho độ dốc của đường cân bằng. Nếu $\Phi$ lớn hơn 1 thì nước giữ được hết những gì đi đến. Nếu nhỏ hơn 1 thì không. Nhiều sách gọi nó là hệ số hấp thụ.

::: theorem thm:abx-kremser (Số bậc của một phép rửa) {lean="none: các cân bằng của một mô hình, cộng lại bằng tay"}
Một chất khí loãng được rửa bằng chất lỏng sạch trong $N$ bậc cân bằng ngược chiều, với $y^* = Kx$. Khi ấy phần của chất ấy còn lại trong khí là
$$ \frac{y_\mathrm{out}}{y_\mathrm{in}} = \frac{1}{1 + \Phi + \Phi^2 + \dots + \Phi^N} = \frac{\Phi - 1}{\Phi^{N+1} - 1} . $$ {#eq:abx-kremser}
Dạng thứ hai đúng khi $\Phi$ khác 1. Lật ngược lại, nó cho số bậc:
$$ N = \frac{\ln\!\left[\left(1 - \dfrac{1}{\Phi}\right)\dfrac{y_\mathrm{in}}{y_\mathrm{out}} + \dfrac{1}{\Phi}\right]}{\ln \Phi} . $$ {#eq:abx-stages}
:::

::: derivation der:abx-kremser (Những độ giảm lớn dần theo hệ số Φ) {for=thm:abx-kremser lean="none: các bước là những cân bằng của một mô hình"}
1. Đánh số các mâm từ trên xuống. Khí rời mâm $i$ có phần $y_i$, và chất lỏng rời mâm ấy đồng ý với nó: $x_i = y_i/K$.
2. Cân bằng của mâm $i$. Từ dưới đi lên là khí có $y_{i+1}$, từ trên đi xuống là chất lỏng có $x_{i-1}$. Vậy $\dot n_\mathrm{G}\,(y_{i+1} - y_i) = \dot n_\mathrm{L}\,(x_i - x_{i-1})$.
3. Đặt $x = y/K$ vào rồi chia cho $\dot n_\mathrm{G}$: $y_{i+1} - y_i = \Phi\,(y_i - y_{i-1})$. *Mỗi độ giảm lớn gấp $\Phi$ lần độ giảm ở ngay trên nó.*
4. Chất lỏng ở đỉnh là sạch, nên độ giảm đầu tiên chính là $y_1$. Đó là $y_\mathrm{out}$. Các độ giảm tiếp theo là $\Phi\,y_\mathrm{out}$, $\Phi^2y_\mathrm{out}$, và cứ thế đến $\Phi^Ny_\mathrm{out}$.
5. Mọi độ giảm cộng lại dẫn lên $y_\mathrm{in} = y_\mathrm{out}\,(1 + \Phi + \dots + \Phi^N)$. Đó là dạng thứ nhất. Cộng cái dãy ấy lại thì bạn có dạng thứ hai. Dùng logarit để giải ra $N$ thì bạn có dạng thứ ba.
:::

Đây cũng là cái tổng trong @thm:eqs-counter-wash, với $\Phi$ ở chỗ của $r$. Công thức này là một *mô hình*: khí loãng, một nhiệt độ, đường cân bằng thẳng và các bậc hoàn hảo. Các sách gọi nó là công thức Kremser.

::: figure fig:abx-kremser-chart {fig=t2-10-kremser-chart width=1}
Phần còn lại trong khí sau 1 đến 10 bậc, với năm hệ số rửa. Mỗi nấc của thang đo thẳng đứng là gấp mười. Với hệ số nhỏ hơn 1, các điểm dừng lại. Do tính ra.
:::

Hãy nhìn @fig:abx-kremser-chart. Với $\Phi$ = 2, mỗi bậc thêm vào làm phần còn lại giảm gần một nửa. Với $\Phi$ = 1 thì chậm: mười bậc vẫn để lại 9 phần trăm. Và với $\Phi$ = 0,5 thì các điểm dừng ở 50 phần trăm. Một nửa chất ấy không có chỗ trong nước, và bao nhiêu mâm cũng không làm ra chỗ. *Nếu nước không giữ nổi thì thêm mâm không giúp gì.*

## Một dòng khí, sáu lượng nước {#sec:abx-six}

::: example ex:abx-wash (Từ 2 phần trăm xuống 0,1 phần trăm)
Một dòng khí có 2 phần trăm một chất, và chỉ được phép còn 0,1 phần trăm. Nước thì sạch, và $K$ = 1,2. Cần bao nhiêu nước, và bao nhiêu bậc?

*Lượng nước ít nhất.*
$$ \left(\frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\right)_\mathrm{min} = \frac{\qty{0.020}{} - \qty{0.001}{}}{\qty{0.020}{}/\qty{1.2}{} - 0} = \qty{1.14}{} . $$

*Tính trọn một lượng.* Lấy gấp 1,5 lần lượng ít nhất, tức 1,71 mol cho mỗi mol khí. Khi ấy $\Phi = 1{,}71/1{,}2 = 1{,}425$. Khí phải giảm 20 lần:
$$ N = \frac{\ln(\qty{0.298}{}\times20 + \qty{0.702}{})}{\ln \qty{1.425}{}} = \frac{\qty{1.90}{}}{\qty{0.354}{}} = \qty{5.4}{} . $$

*Các lượng khác* cũng tính như thế.

| Nước, tính theo lượng ít nhất | 1,05 | 1,1 | 1,2 | 1,5 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\Phi$ | 1,00 | 1,05 | 1,14 | 1,43 | 1,90 | 2,85 |
| số bậc $N$ | 19,5 | 13,6 | 9,2 | 5,4 | 3,6 | 2,5 |
| $x_\mathrm{out}$, phần trăm | 1,59 | 1,52 | 1,39 | 1,11 | 0,83 | 0,56 |

*Nhìn lại.* Từ 1,1 đến 1,5 lần lượng nước ít nhất, tháp bớt được hơn nửa số bậc. Từ 2 đến 3 lần, nó bớt được một bậc, và nước thì loãng dần. Đếm ra 5,4 nghĩa là năm bậc thì thiếu. Nhà máy lấy sáu, hoặc nhiều hơn, vì không mâm nào hoàn hảo.
:::

::: figure fig:abx-stages-against-solvent {fig=t2-10-stages-against-solvent width=1}
Số bậc theo lượng nước, cho dòng khí của @ex:abx-wash. Bên trái là giới hạn, nơi tháp cao vô tận. Bên phải thì đường cong nằm ngang, và thêm nước chẳng được bao nhiêu. Do tính ra.
:::

Đường cong trong @fig:abx-stages-against-solvent có một bên dốc và một bên thoải, ở giữa là một chỗ uốn. Bạn đã gặp đúng hình dạng này với hồi lưu. Chỗ tốt nằm ở gần chỗ uốn, còn đúng ở đâu thì giá cả sẽ nói. Trong chương này, chúng ta thường lấy gấp 1,5 lần lượng ít nhất, như một số tròn của chúng tôi. @exr:abx-best-water đặt giá cho cả hai bên và tính một trường hợp.

::: figure fig:abx-steps-in-a-wash {fig=t2-10-steps-in-a-wash width=1}
Cũng phép rửa ấy với lượng nước gấp 1,5 lần ít nhất, vẽ thành các bước. Ở giữa hai mâm, bạn nằm trên đường thẳng, và trên một mâm thì bạn nằm trên đường cong. Năm bước thì chưa đủ, và bước thứ sáu thì quá. Do tính ra.
:::

Bạn cũng có thể vẽ nó ra, và khi đường cân bằng bị cong thì bạn phải vẽ (@fig:abx-steps-in-a-wash). Hãy bắt đầu ở đỉnh tháp, tức là ở góc dưới bên trái. Khí đi ra có 0,1 phần trăm. Đi ngang đến đường cong: đó là nước rời mâm thứ nhất, 0,083 phần trăm. Đi lên đến đường thẳng: đó là khí đến từ mâm thứ hai, 0,24 phần trăm. Rồi 0,45; 0,74; 1,15 và 1,73 phần trăm. Bước thứ sáu vượt quá 2 phần trăm, nên phép rửa cần hơn năm bậc và chưa đến sáu. Công thức và hình vẽ khớp nhau, đúng như phải thế.

Hãy nhìn cả *chiều cao* của các bước. Chúng lớn dần từ đỉnh xuống đáy, bước sau cao gấp 1,425 lần bước trước. Các mâm ở dưới làm phần lớn công việc, còn các mâm ở trên lo phần làm sạch cuối cùng.

::: check chk:the-least-water
1. Một dòng khí đi từ 5 xuống 0,5 phần trăm, chất lỏng đi vào thì sạch, và $K$ = 0,5. Lưu lượng chất lỏng ít nhất cho mỗi mol khí là bao nhiêu?
2. Một phép rửa có $\Phi$ = 0,8 và hai mươi mâm. @fig:abx-kremser-chart nói gì về phần còn lại? Thay đổi nào giúp được?
3. Một phép rửa có $\Phi$ = 2 được lắp thêm một mâm. Phần còn lại giảm khoảng mấy lần?
4. Có người vặn nhỏ nước cho đến khi $x_\mathrm{out}$ lớn hết mức. Cái tháp khi ấy trông thế nào?
:::
