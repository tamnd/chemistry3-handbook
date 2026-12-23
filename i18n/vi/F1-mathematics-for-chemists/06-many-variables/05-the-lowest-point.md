---
title: Điểm thấp nhất
source: content/F1-mathematics-for-chemists/06-many-variables/05-the-lowest-point.md
source_hash: dd048b12
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đi trên một cánh đồng nhấp nhô trong sương mù dày đặc. Bạn tìm chỗ thấp nhất, nhưng chỉ nhìn thấy đôi giày của mình. Bàn chân có thể cho bạn biết gì? Chúng cảm thấy độ dốc phía trước và độ dốc sang bên. Nếu một trong hai khác không thì ngay cạnh bạn có chỗ thấp hơn, nên bạn đi tiếp. Khi cả hai đều bằng không, bạn dừng lại.

## Hai độ dốc, đều bằng không {#sec:var-flat-point}

Hãy cắt cánh đồng qua điểm thấp nhất. Nhát cắt là một đường cong có một đầu vào, và nó thấp nhất ở đúng chỗ ấy. Với một đường cong như vậy, @thm:slo-flat của Chương 4 đã có sẵn câu trả lời.

::: theorem thm:var-flat-point (Điểm thấp nhất thì phẳng theo cả hai hướng) {lean="none: một quy tắc của phép tính vi phân mà thư viện Mathlib đã có, và các chứng minh của tập này dùng nó"}
Một đại lượng $f$ phụ thuộc vào $x$ và $y$. Nó đạt giá trị nhỏ nhất tại một điểm nằm bên trong miền của nó, và ở đó nó có cả hai đạo hàm riêng. Khi đó cả hai bằng không:
$$ \left(\frac{\partial f}{\partial x}\right)_y = 0, \qquad \left(\frac{\partial f}{\partial y}\right)_x = 0. $$ {#eq:var-flat-point}
Với giá trị lớn nhất cũng vậy.
:::

::: proof
Hãy giữ $y$ ở giá trị của nó tại điểm thấp nhất, và chỉ cho $x$ thay đổi. Đây là một đường cong có một đầu vào. Không điểm nào của nó nằm thấp hơn điểm của ta, vì trên cả mặt cũng không có điểm nào như thế. Theo @thm:slo-flat, độ dốc của nó ở đó bằng không. Sau đó hãy giữ $x$ và làm như vậy với $y$.
:::

Còn những hướng nằm giữa phía trước và sang bên? Nếu có một viên gạch phẳng thì độ cao của nó chỉ được dựng từ hai độ dốc, như trong @eq:var-total. Khi cả hai bằng không, nó nằm ngang theo mọi hướng, nên hai độ dốc là đủ.

Nhưng quy tắc chỉ đi một chiều, cũng như quy tắc cũ. Viên gạch nằm ngang có thể ở đáy một cái bát hoặc trên một đỉnh đồi. Với hai đầu vào còn có chỗ thứ ba, mà không đường cong nào có. Hãy nhìn hình bên phải của @fig:var-flat-points trước khi đọc tiếp. Đó là chỗ gì?

::: figure fig:var-flat-points {fig=f1-06-flat-points width=1}
Ba chỗ có cả hai độ dốc bằng không. Hai đường trên mỗi mặt là hai nhát cắt đi qua điểm ấy.
:::

## Trở lại đường thẳng tốt nhất {#sec:var-best-line}

Trong Chương 9 của Tập F3 có năm điểm và một đường thẳng cần khớp với chúng tốt nhất (@sec:fit-by-hand). Các điểm là của chiếc đồng hồ vitamin C: $x$ là khối lượng vitamin C tính bằng miligam, còn $y$ là thời gian tính bằng giây cho đến lúc màu xanh hiện ra [@kerr2019, Table 1]. Đường tốt nhất có tổng các bình phương nhỏ nhất. Tập F3 tìm nó bằng cách tách ra các bình phương, không cần độ dốc nào, và chỉ ra rằng chỉ có một đường như thế. Bây giờ hãy làm việc ấy bằng đôi chân của bạn.

Trước hết bạn phải nghĩ ngược lại. Trên cánh đồng này, $x$ và $y$ không phải là các hướng. Chúng là mười con số cố định trong một cuốn sổ ghi chép. Các hướng là $A$ và $B$, số hạng không đổi và độ dốc của đường thẳng. Mỗi chỗ trên cánh đồng là một đường thẳng, và độ cao ở chỗ ấy là tổng các bình phương của nó:
$$ Q(A, B) = \sum_i (y_i - A - Bx_i)^2. $$ {#eq:var-sum}

::: derivation der:var-least-squares (Hai điều kiện của đường thẳng tốt nhất)
1. Giữ $B$ và lấy độ dốc theo $A$. Theo @eq:slo-chain, mỗi bình phương cho hai lần dấu ngoặc của nó nhân với độ dốc của dấu ngoặc ấy, và dấu ngoặc giảm 1 khi $A$ tăng 1:
$$ \left(\frac{\partial Q}{\partial A}\right)_B = -2\sum_i (y_i - A - Bx_i). $$
2. Giữ $A$ và lấy độ dốc theo $B$. Lần này dấu ngoặc giảm $x_i$:
$$ \left(\frac{\partial Q}{\partial B}\right)_A = -2\sum_i x_i\,(y_i - A - Bx_i). $$
3. Ở điểm thấp nhất, cả hai bằng không. Hãy sắp xếp lại các tổng, với $N$ là số điểm:
$$ \begin{aligned} N A + B\sum_i x_i &= \sum_i y_i, \\ A\sum_i x_i + B\sum_i x_i^2 &= \sum_i x_i y_i. \end{aligned} $$ {#eq:var-normal}
:::

::: lean der:var-least-squares
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng một đường thẳng thoả mãn @eq:var-normal đúng khi không đường thẳng nào khác có tổng các bình phương nhỏ hơn. Vậy điểm phẳng của mặt này luôn là điểm thấp nhất của nó. Khi các điểm không cùng nằm ở một giá trị $x$ thì có đúng một đường như thế, không có đường thứ hai. Còn đường thẳng có phải là bức tranh đúng cho các số liệu hay không thì chứng minh này không trả lời.
:::

Điều kiện thứ nhất nói rằng các khoảng cách từ các điểm đến đường thẳng cộng lại bằng không. Điều kiện thứ hai cũng nói như vậy, sau khi mỗi khoảng cách đã được nhân với $x$ của nó, như trong @fig:var-balance. Đưa các bình phương vào, ta nhận được hai phương trình thuộc loại đơn giản nhất. Đó là một lí do tốt để bình phương các khoảng cách. Nếu dùng luỹ thừa bậc bốn, bạn sẽ được các luỹ thừa bậc ba, và hai phương trình sẽ khó giải hơn nhiều.

::: figure fig:var-balance {fig=f1-06-balance width=1}
Hai điều kiện cho chiếc đồng hồ. Bên trái: mỗi điểm nằm cao hơn hay thấp hơn đường tốt nhất bao nhiêu. Bên phải: vẫn các con số ấy, mỗi số nhân với $x$ của nó. Ở cả hai đồ thị, các cột cộng lại bằng không. Số liệu: [@kerr2019, Table 1], đã làm tròn.
:::

::: example ex:var-line (Hai phương trình cho chiếc đồng hồ)
Với năm điểm, $\sum x_i = 459$, $\sum y_i = 626$, $\sum x_i^2 = 51\,999$ và $\sum x_i y_i = 71\,704$. Hai điều kiện là
$$ \begin{aligned} 5A + 459B &= 626, \\ 459A + 51999B &= \qty{71704}{}. \end{aligned} $$
Nhân điều kiện thứ nhất với $459/5 = 91{,}8$. Nó thành $459A + 42\,136{,}2B = 57\,466{,}8$. Lấy điều kiện thứ hai trừ đi nó, và $A$ biến mất:
$$ \qty{9862.8}{}\,B = \qty{14237.2}{}, \qquad B = \qty{1.4435}{s/mg}. $$
Khi đó điều kiện thứ nhất cho $A = (626 - 459 \times 1{,}4435)/5 = \qty{-7.3}{s}$. Đó chính là đường thẳng của Tập F3, và ngay cả các con số 9862,8 và 14 237,2 cũng là những con số trong bảng của tập ấy.
:::

## Một thung lũng nằm chéo {#sec:var-aslant}

Bây giờ hãy đi thử thật sự. Bắt đầu từ đường $y = 1{,}4x$, tức là $A = 0$ và $B = 1{,}4$. Bàn chân bạn nói
$$ \left(\frac{\partial Q}{\partial A}\right)_B = 2(5 \times 0 + 459 \times \qty{1.4}{} - 626) = \qty{33.2}{s}, \qquad \left(\frac{\partial Q}{\partial B}\right)_A = 2(\qty{51999}{} \times \qty{1.4}{} - \qty{71704}{}) = \qty{2189}{mg.s}. $$

Đừng so sánh hai con số với nhau, vì đơn vị của chúng khác nhau. Nhưng cả hai đều dương. Cánh đồng cao lên khi $A$ tăng, và cũng cao lên khi $B$ tăng. Vậy bạn nên cho $A$ nhỏ đi và cho $B$ nhỏ đi. Thế mà $B$ tốt nhất là 1,4435, và số ấy *lớn hơn* 1,4. Bàn chân bạn nói dối chăng? Hãy nhìn bản đồ bên trái của @fig:var-valley-maps.

::: figure fig:var-valley-maps {fig=f1-06-valley-maps width=1}
Vẫn các tổng bình phương ấy trên hai bản đồ, với những đường có tổng bằng nhau. Người đi thay đổi một con số cho đến khi thấy phẳng, rồi đến con số kia. Bên trái: với số hạng không đổi $A$, tức là độ cao của đường thẳng tại $x = 0$. Bên phải: với độ cao $C$ tại giá trị trung bình của các $x$. Số liệu: [@kerr2019, Table 1], đã làm tròn.
:::

Chúng không nói dối. Độ dốc theo $B$ cho bạn biết nên làm gì với $B$ *trong khi $A$ được giữ nguyên*. Nhưng thung lũng thì dài, hẹp và nằm chéo. Người đi mỗi lần chỉ thay đổi một con số thì xuống lòng thung lũng rất nhanh, rồi nhích dọc theo nó bằng những bước tí hon. Trên bản đồ bên trái, người ấy xuất phát ở $A = 38$ s và $B = 1{,}4$. Sau bảy vòng, tổng các bình phương của người ấy vẫn còn cao hơn tổng tốt nhất 127 s².

Chuyện này không chỉ xảy ra với các đường thẳng. Trong @fig:var-one-at-a-time, một nhà hoá học giữ thời gian ở một giờ và tìm ra rằng 65 °C là tốt nhất. Sau đó cô giữ 65 °C và tìm ra rằng hai giờ là tốt nhất. Cô đã thử cả hai, nên cô dừng lại. Nhưng 65 °C là nhiệt độ tốt nhất *cho một giờ*. Với hai giờ, nó là 57,5 °C, và đỉnh còn nằm xa hơn nữa. Cô phải đi thêm một vòng, hoặc thay đổi cả hai cùng lúc.

::: figure fig:var-one-at-a-time {fig=f1-06-one-at-a-time width=0.8}
Những đường có hiệu suất bằng nhau, tính bằng phần trăm, trong một mô hình với các con số tự đặt ra. Một vòng thử nghiệm dừng lại ở bên cạnh đỉnh.
:::

Với đường thẳng, cách chữa là chọn một cặp đầu vào tốt hơn. Thay cho độ cao tại $x = 0$, hãy cho độ cao $C$ của đường thẳng tại giá trị trung bình của các $x$, là 91,8 mg. Tập F3 cũng làm như vậy. Khi đó
$$ \left(\frac{\partial Q}{\partial C}\right)_B = 10\,(C - \qty{125.2}{}), \qquad \left(\frac{\partial Q}{\partial B}\right)_C = \qty{19725.6}{}\,(B - \qty{1.4435}{}). $$

Trong biểu thức thứ nhất không có $B$, và trong biểu thức thứ hai không có $C$. Giờ đây mỗi bàn chân nói đúng con số của riêng mình, và hai bước là đủ. @fig:var-bowl cho thấy cánh đồng theo $C$ và $B$.

::: figure fig:var-bowl {fig=f1-06-bowl width=0.72 interactive=walk-the-bowl}
Tổng các bình phương của mọi đường thẳng ở gần đường tốt nhất. Hai nhát cắt đi qua đường thẳng có $C = \qty{125.2}{s}$ và $B = \qty{1.4435}{s/mg}$. Ở đó tổng là 223 s², và không ở đâu nhỏ hơn.
:::

## Cái bát hay con đèo? {#sec:var-pass}

Chỗ thứ ba trong @fig:var-flat-points là một con đèo, như trên núi. Đi dọc theo con đường thì đó là điểm cao nhất, còn đi từ sườn núi này sang sườn núi kia thì đó là điểm thấp nhất. Bàn chân bạn cảm thấy hai số không, và không phân biệt được nó với đáy của một cái bát. Làm sao bạn biết mình đang ở đâu?

Hãy xem các độ dốc thay đổi thế nào, tức là các độ cong của Chương 4. Ở gần một điểm phẳng, gọi hai bước nhỏ là $h$ và $k$. Một mặt trơn ở đó trông như
$$ f = f_0 + \tfrac{1}{2}\left(a h^2 + 2b\,hk + c k^2\right). $$ {#eq:var-near-flat}
Các số $a$ và $c$ là độ cong của hai nhát cắt. Số $b$ là độ cong hỗn hợp của @thm:var-schwarz. Nó cho biết độ dốc phía trước thay đổi bao nhiêu khi bạn bước sang bên.

::: theorem thm:var-bowl-or-pass (Cái bát hay con đèo) {lean="none: chứng minh chỉ là tách ra một bình phương, không cần trợ giúp"}
Cho $a > 0$ trong @eq:var-near-flat. Nếu $ac > b^2$ thì điểm phẳng là đáy của một cái bát. Nếu $ac < b^2$ thì nó là một con đèo.
:::

::: proof
Hãy tách ra một bình phương có chứa $h$:
$$ a h^2 + 2b\,hk + c k^2 = a\left(h + \frac{b}{a}k\right)^2 + \frac{ac - b^2}{a}\,k^2. $$
Nếu $ac > b^2$ thì cả hai phần đều dương hoặc bằng không, và chúng chỉ cùng bằng không khi $h = k = 0$. Vậy mọi bước đều đi lên. Nếu $ac < b^2$ thì bước có $k = 0$ đi lên, nhưng trên đường $h = -bk/a$, phần thứ nhất bằng không còn phần thứ hai âm. Đường này đi xuống.
:::

Nếu $a < 0$, hãy lật ngược cả mặt. Khi đó $ac > b^2$ cho đỉnh của một quả đồi, còn $ac < b^2$ lại là một con đèo. Nếu $ac = b^2$ thì ba con số này không quyết định được, và bạn phải nhìn vào chính cái mặt ấy.

Với tổng các bình phương theo $A$ và $B$, bước 1 cho $a = 2N = 10$. Hai số kia là $c = 2 \times 51\,999 = 103\,998$ và $b = 2 \times 459 = 918$. Vậy $ac = 1{,}040 \times 10^6$ và $b^2 = 0{,}843 \times 10^6$. Đó là một cái bát, nhưng $b^2$ không nhỏ hơn bao nhiêu, và đấy chính là thung lũng hẹp. Khi dùng $C$ thay cho $A$, độ cong hỗn hợp bằng không.

Ở đây có một cái bẫy. Bạn có thể nghĩ rằng chỉ cần cả hai nhát cắt đều cong lên là đủ. Hãy lấy $f = x^2 + y^2 - 3xy$. Với $y = 0$, nó là $x^2$, và với $x = 0$, nó là $y^2$: hai thung lũng tử tế. Nhưng hãy đi theo đường chéo, $x = y$, và $f = -x^2$. Bạn rơi xuống. Ở đây $a = c = 2$ và $b = -3$, nên $ac = 4$ nhỏ hơn $b^2 = 9$ (@fig:var-trap).

::: figure fig:var-trap {fig=f1-06-trap width=1}
Mặt $f = x^2 + y^2 - 3xy$. Bên trái: bản đồ của nó, với những đường có cùng độ cao. Bên phải: độ cao dọc theo các đường xanh lá và dọc theo đường nâu đỏ.
:::

Hoá học cũng có cánh đồng trong sương mù của mình. Hãy dịch các nguyên tử đi một chút, và năng lượng của chúng thay đổi. Một phân tử nằm trong một chỗ trũng. Một phản ứng là con đường từ chỗ trũng này sang chỗ trũng khác, và trong mọi con đường, đường thấp nhất đi qua một con đèo, như trong @fig:var-saddle. Đỉnh của ngọn đồi trong Chương 7 của Tập P2 chính là độ cao của con đèo ấy. Các nhà hoá học tính toán phản ứng đi tìm đúng một điểm như thế: mọi độ dốc bằng không, đi xuống theo một đường và đi lên theo mọi đường còn lại.

::: figure fig:var-saddle {fig=f1-06-saddle width=0.75}
Hai chỗ trũng và một con đèo, trên một mặt mô hình không có thang đo. Dọc theo đường xanh lá, đèo là điểm cao nhất. Dọc theo nhát cắt màu tím, nó là điểm thấp nhất.
:::

::: check chk:the-lowest-point
1. Hãy tìm điểm mà ở đó cả hai độ dốc của $f = x^2 + y^2 - 4x + 2y$ bằng không. Đó là cái bát hay con đèo?
2. Cũng hỏi như vậy cho $f = xy$. Đường nào đi xuống?
3. Trong điều kiện thứ nhất của @eq:var-normal, bạn được gì cho đường thẳng nếu biết rằng $B = 0$? Điều ấy có nghĩa là gì?
4. Một đồng nghiệp được hiệu suất tốt nhất ở 60 °C khi anh ấy chờ 2 h, và ở 60 °C không có thời gian nào tốt hơn 2 h. Anh ấy đã tìm ra hiệu suất tốt nhất chưa?
5. Áp suất thấp nhất trong bảng của chất khí ở @sec:a-surface-and-its-cuts nằm ở một góc. Ở đó cả hai độ dốc có bằng không không? Điều này có trái với @thm:var-flat-point không?
:::
