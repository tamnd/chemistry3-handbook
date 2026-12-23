---
title: Đọc ngược
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/05-reading-back.md
source_hash: 695d8681
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, ta biết các $x$ và đọc các $y$. Với nhãn của C05, ta cần con đường ngược lại. Máy đã cho tỉ số 0,9918, và ta hỏi phần mol ứng với nó.

Các nhà hoá học làm việc này hằng ngày. Phần lớn máy đo không đếm hạt. Chúng cho một điện áp, một màu, một khối lượng hay một thời gian, và phải có gì đó đổi tín hiệu này thành một lượng. Vậy bạn lấy vài mẫu mà bạn biết lượng. Chúng được gọi là mẫu chuẩn. Bạn đọc chúng, bạn tìm đường thẳng, rồi bạn đọc mẫu chưa biết (@fig:fit-three-views-line). Cả công việc này gọi là [hiệu chuẩn]{.idx}, và tập P2 đã làm một lần với điện thoại và những cốc màu xanh (@sec:sol-known-glasses).

::: figure fig:fit-three-views-line {fig=f3-09-three-views-line width=1}
Một phép hiệu chuẩn theo ba cách nhìn. Các cốc đậm dần, vì cùng một thể tích chứa nhiều hạt màu hơn. Bốn cốc đã biết cho bốn điểm, và các điểm cho hai con số $A$ và $B$. Số hạt chỉ là để vẽ; một cốc thật có nhiều hạt hơn rất nhiều.
:::

## Đi ngang rồi đi xuống {#sec:fit-across}

Trước hết là đường thẳng. Ta có năm trung bình và năm phần mol, và các phần dư đã qua phép thử của mục trước.

::: example ex:fit-sulfur-dioxide (Nhãn của C05)
**Đường thẳng.** Với năm mẫu chuẩn, $\bar{x} = 49{,}998$ và $S_{xx} = 260{,}1$, cả hai tính theo micrômol trên mol, và
$$ y = \qty{-0.0068}{} + \qty{0.020165}{}\,x, \qquad u = \qty{0.00072}{}. $$

**Đi ngang.** Trung bình của 21 số đọc của C05 là $y_0 = 0{,}99179$. Từ độ cao này, hãy đi ngang đến đường thẳng (@fig:fit-sulfur-dioxide-line).

**Đi xuống.** Giải phương trình đường thẳng theo $x$:
$$ x_0 = \frac{y_0 - A}{B} = \frac{\qty{0.99179}{} + \qty{0.0068}{}}{\qty{0.020165}{}} = \qty{49.52}{}. $$
C05 chứa 49,52 µmol sulfur dioxide trong một mol khí.

**Có hợp lí không?** Tỉ số của C05 thấp hơn một chút so với tỉ số của S113, bình có 50,18. Câu trả lời cũng thấp hơn 50,18 một chút.
:::

::: figure fig:fit-sulfur-dioxide-line {fig=f3-09-sulfur-dioxide-line width=0.9}
Năm khí chuẩn, đường thẳng tốt nhất của chúng, và con đường ngược lại cho C05. Dữ liệu: [@possolo2015, example E18].
:::

Ba người ở phần mở đầu có 49,54, rồi 49,54, và bây giờ là 49,52. Đây có phải là một chênh lệch không? Bạn chỉ nói được khi biết 49,52 tốt đến đâu.

## Hai phần nghi ngờ {#sec:fit-two-doubts}

Có hai thứ có thể sai. Số đọc của C05 phân tán, nên bạn xuất phát ở một độ cao sai. Và chính đường thẳng cũng không được biết đúng hẳn, nên bạn đi xuống ở một chỗ sai. Ở @fig:fit-read-back, mỗi thứ là một dải.

::: figure fig:fit-read-back {fig=f3-09-read-back width=0.9}
Giao điểm của hình trước, phóng to lên nhiều. Mỗi dải vươn một độ không đảm bảo về hai phía. Các đường nét gạch cho thấy cả hai phần nghi ngờ gộp lại. Dữ liệu: [@possolo2015, example E18].
:::

::: derivation der:fit-read-back (Độ không đảm bảo của một giá trị đọc ngược)
1. Đường thẳng đi qua điểm trung bình, nên $y_0 = \bar{y} + B(x_0 - \bar{x})$. Giải theo $x_0$:
$$ x_0 = \bar{x} + \frac{y_0 - \bar{y}}{B}. $$
2. Bên phải có ba con số đo được. Một sai số của $y_0$ đến được $x_0$ sau khi chia cho $B$. Vậy số đọc góp phần $u(y_0)/B$.
3. Trung bình $\bar{y}$ có độ không đảm bảo $u/\sqrt{N}$, và nó góp $u/(B\sqrt{N})$.
4. Nếu độ dốc quá lớn một phần trăm thì khoảng cách $x_0 - \bar{x}$ ra quá nhỏ một phần trăm. Vậy độ dốc góp phần $(x_0 - \bar{x})\,u_B/B$, và theo @eq:fit-slope-error thì đó là $\dfrac{u}{B}\cdot\dfrac{x_0 - \bar{x}}{\sqrt{S_{xx}}}$.
5. Số đọc của mẫu chưa biết không biết gì về các mẫu chuẩn, và sai số của $\bar{y}$ và của $B$ là riêng rẽ, như ta đã thấy với hằng số. Vậy các bình phương cộng lại.
:::

Nếu mẫu chưa biết được đọc $M$ lần, và mỗi số đọc tốt bằng một điểm của đường thẳng, thì $u(y_0) = u/\sqrt{M}$, và
$$ u(x_0) = \frac{u}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}. $$ {#eq:fit-read-back}
Với $M = 1$, đây là công thức mà tập P2 đã dùng cho cốc xanh của mình (@eq:sol-read-back).

::: lean der:fit-read-back
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra những sai số nhỏ của $y_0$, $\bar{y}$ và $B$ dời $x_0$ đi thế nào, và kiểm tra rằng bình phương của các phần ấy cộng lại thành @eq:fit-read-back. Những điều sau được đưa vào nguyên như thế, không qua kiểm tra: các $x$ của mẫu chuẩn không có sai số, mọi số đọc có cùng độ không đảm bảo $u$, và không có hai số đọc nào phụ thuộc vào nhau. Công thức dành cho sai số nhỏ. Nếu chính độ dốc cũng hầu như chưa biết thì công thức quá dễ dãi, và phát biểu này không nói gì về trường hợp ấy.
:::

Với C05, ta lấy từng phần một, vì 21 số đọc của nó có độ phân tán riêng, là 0,0015.

- *Số đọc.* $u(y_0) = 0{,}0015/\sqrt{21} = 0{,}00033$, và chia cho $B$ thì được 0,016 µmol/mol.
- *Đường thẳng.* C05 chỉ cách trung bình của các mẫu chuẩn 0,48, nên số hạng cuối gần như bằng 0. Còn lại là $0{,}00072/(0{,}020165\sqrt{5}) = 0{,}016$ µmol/mol.

Hai phần tình cờ bằng nhau. Gộp lại, chúng cho $\sqrt{0{,}016^2 + 0{,}016^2} = 0{,}023$. Vậy kết quả là
$$ x_0 = \qty{49.521}{} \pm \qty{0.023}{}\ \mu\mathrm{mol/mol}. $$

Bây giờ ba người có thể so sánh. Cách lấy hai điểm bên cạnh cho 49,54, và số này ở cách chưa đến một độ không đảm bảo. Con số của họ không sai. Nhưng họ không thể biết nó tốt đến đâu, còn người dùng cả năm mẫu chuẩn thì biết.

## Chỗ tốt nhất là ở giữa {#sec:fit-trumpet}

Số hạng cuối trong @eq:fit-read-back lớn dần theo khoảng cách đến trung bình của các mẫu chuẩn. Bạn thấy tác dụng của nó ở @fig:fit-read-back-trumpet.

::: figure fig:fit-read-back-trumpet {fig=f3-09-read-back-trumpet width=0.9}
Độ không đảm bảo của một giá trị đọc ngược, theo chỗ của nó. Các số $u$, $B$ và $S_{xx}$ là của các khí chuẩn. "Một số đọc" là một số đọc tốt bằng trung bình của mười lần đo. Tính bằng @eq:fit-read-back.
:::

Ở giữa, đường thẳng góp một nghi ngờ 0,016, ở các mẫu chuẩn ngoài cùng là 0,027, còn ở 30 hay 70 thì là 0,047. Bên ngoài mẫu chuẩn cuối cùng còn có mối nguy thứ hai, và không công thức nào cho thấy nó. Không điểm nào cho bạn biết đường thẳng có còn đi thẳng ở đó hay không. Các cốc xanh của P2 thì không: từ một độ đậm nào đó trở lên, đường ấy cong đi (@sec:sol-too-dark). Vậy hãy đặt các mẫu chuẩn ở cả hai phía của mẫu chưa biết. Nếu mẫu chưa biết quá đậm thì hãy pha loãng rồi đọc lại.

## Thêm một mẫu chuẩn, hay thêm một số đọc? {#sec:fit-one-more}

Bạn còn nửa giờ. Bạn làm thêm mẫu chuẩn, hay đọc lại mẫu chưa biết? @eq:fit-read-back trả lời, và @fig:fit-more-standards-or-more-readings cho thấy các phần.

::: figure fig:fit-more-standards-or-more-readings {fig=f3-09-more-standards-or-more-readings width=1}
Cái đứng dưới dấu căn của @eq:fit-read-back trong bốn kế hoạch. Các mẫu chuẩn cách đều nhau. Mẫu chưa biết nằm ở giữa chúng, và trong kế hoạch cuối thì ở mẫu chuẩn ngoài cùng. Con số sau mỗi thanh là căn của độ dài thanh.
:::

Người có năm mẫu chuẩn và đọc mẫu chưa biết một lần có $1 + \frac{1}{5}$ dưới dấu căn. Thêm năm mẫu chuẩn thì thành $1 + \frac{1}{10}$, và độ không đảm bảo chỉ giảm 4 phần trăm. Thêm năm số đọc của mẫu chưa biết thì thành $\frac{1}{6} + \frac{1}{5}$, và nó giảm 45 phần trăm. Phần lớn nhất là phần đáng làm nhất. Đây là quy tắc cho các bình phương cộng lại, và bạn biết nó từ @sec:sca-squares-add.

Nhưng đừng đọc mãi. Khi một mẫu ở giữa đã được đọc nhiều lần bằng số mẫu chuẩn thì hai phần bằng nhau, và đọc thêm càng lúc càng ít giúp ích. Và có những sai số mà không số đọc nào cho thấy.

## Nhãn nói gì {#sec:fit-label}

Nhãn của C05 ghi 49,52 µmol/mol, cùng con số với ta. Nhưng NIST cho nó một khoảng từ 49,13 đến 49,91, cho 95 trường hợp trong 100 [@possolo2015, example E18]. Đó là 0,39 về mỗi phía, mà hai độ không đảm bảo của ta chỉ là 0,046. Ta có nhầm không?

Ta đã trả lời một câu hỏi nhỏ hơn. Số 0,023 của ta nói rằng tỉ số của tuần ấy đã được đọc ngược tốt đến đâu trên đường thẳng ấy. Còn nhãn thì phải đúng trong nhiều năm. Khí trong bình thay đổi chậm, và theo kinh nghiệm, NIST cho điều này một độ không đảm bảo đo chuẩn 0,19 µmol/mol. Đó là phần lớn nhất, hơn hẳn các phần kia (@fig:fit-pieces-of-the-label). Không số đọc nào của tuần ấy cho thấy nó, và không công thức nào của chương này biết về nó.

::: figure fig:fit-pieces-of-the-label {fig=f3-09-pieces-of-the-label width=1}
Các phần nghi ngờ của C05, mỗi phần là một độ không đảm bảo đo chuẩn. Các bình phương cộng lại, nên hai phần nhỏ gần như mất hút bên cạnh phần lớn. Phần của thời gian để trên kệ: [@possolo2015, example E18].
:::

Vậy người thứ ba viết 49,52 lên nhãn, và phần lớn của số $\pm 0{,}40$ bên cạnh đến từ thời gian để trên kệ chứ không từ đường thẳng.

::: check chk:reading-back
1. Đường thẳng của một máy đo màu là $y = 0{,}02 + 0{,}10\,x$, với $x$ tính bằng mg/L. Một mẫu chưa biết cho $y_0 = 0{,}42$ với $u(y_0) = 0{,}005$. Hãy tìm $x_0$ và phần độ không đảm bảo của nó đến từ số đọc.
2. Năm mẫu chuẩn đứng ở 2, 4, 6, 8 và 10 mg/L, với $u = 0{,}01$ và $B = 0{,}05$ L/mg. Hãy tìm $u(x_0)$ cho một số đọc của một mẫu chưa biết ở 6 mg/L, và ở 12 mg/L. Còn điều gì khác chống lại trường hợp thứ hai?
3. Bạn đọc mẫu chưa biết một trăm lần. Phần nghi ngờ nào còn lại?
4. Mẫu chưa biết của bạn cho tín hiệu cao hơn mẫu chuẩn cao nhất. Bạn làm gì?
:::

Nhiều người hẳn đã hỏi một con số khác trước. Bảng tính viết nó bên cạnh đường thẳng mà không cần ai hỏi: $r^2$.
