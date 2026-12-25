---
title: Những phân tử quay
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/04-the-turning-molecule.md
source_hash: cd14c277
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử trong chất khí còn làm thêm một việc nữa. Nó quay, như một cái que mà ai đó vừa ném đi. Lúc này ta hãy quên sự rung và coi phân tử là một cái que có độ dài cố định $R$. Mô hình này là **quay tử cứng**.

Hai nguyên tử của nó quay quanh tâm chung của chúng. Cũng như với lò xo, đó là chuyển động của một khối lượng $m_\mathrm{r}$ trên một vòng tròn hay một quả cầu có bán kính $R$. Với một vật quay, cái đáng kể là *moment quán tính*
$$ I = m_\mathrm{r}R^2 . $$ {#eq:vib-inertia}
Trong chuyển động quay, nó đóng vai của khối lượng. Phân tử dài thì khó quay, phân tử nặng cũng vậy, nhưng độ dài được tính hai lần.

## Trước hết là trên một vòng tròn {#sec:vib-ring}

Hãy để phân tử chỉ quay trong một mặt phẳng. Khi đó hướng của nó là một góc, và sóng chạy quanh một vòng tròn. Chương 2 đã giải bài này. Sau một vòng, sóng phải gặp lại chính mình, nên trên vòng tròn có một số nguyên lần sóng, và năng lượng tỉ lệ với bình phương của số ấy.

Hãy viết lại cho chuyển động quay. Vòng tròn dài $2\pi R$, và khi có $M$ sóng trên đó thì động lượng là $h/\lambda = M\hbar/R$. Động lượng nhân với bán kính là **moment động lượng**:
$$ L_z = M\hbar, \qquad E = \frac{L_z^2}{2I} = \frac{M^2\hbar^2}{2I}, \qquad M = 0, \pm1, \pm2, \ldots $$ {#eq:vib-ring}
Dấu của $M$ nói phân tử quay theo chiều nào. Chỉ số $z$ chỉ trục đâm thẳng ra khỏi vòng tròn.

Vậy moment động lượng đến thành từng gói $\hbar$ nguyên vẹn. Hãy để ý xem ở đây thiếu gì. Mức thấp nhất, $M = 0$, *không có* năng lượng. Có phải như thế là phá vỡ quy tắc rằng không gì đứng yên được? Không. Ở trạng thái này, mọi hướng đều có xác suất như nhau. Hướng hoàn toàn không xác định, nên không phải trả gì cho nó. Một liên kết trong thung lũng của nó bị giữ ở gần một chỗ, và phải trả giá. Một phân tử tự do thì không bị giữ, và nó không trả gì.

## Rồi trên một quả cầu {#sec:vib-sphere}

Một phân tử thật quay được theo mọi hướng của không gian. Hướng của nó là một điểm trên một quả cầu, và sóng nằm trên cả mặt cầu. Đi quanh theo đường nào, nó cũng phải gặp lại chính mình (@fig:vib-ring-to-sphere).

::: figure fig:vib-ring-to-sphere {fig=q1-04-ring-to-sphere width=1}
Trên một vòng tròn, sóng phải khép lại sau một vòng. Trên một quả cầu, nó phải khép lại trên mọi vòng tròn lớn. Xanh lam là dương và cam là âm. Trên vòng tròn có hai sóng, còn quả cầu vẽ một trong các hàm có $J = 2$.
:::

Những hàm nào làm được điều này? Ta có thể đoán bằng các góc. Có một cách gọn hơn, chỉ cần $x$, $y$ và $z$.

::: derivation der:vib-sphere (Những sóng nào vừa với quả cầu)
Hãy lấy một hàm dựng từ $x$, $y$ và $z$, mỗi số hạng có $J$ chữ, chẳng hạn $z$, hay $xy$, hay $x^2 - y^2$. Đi ra xa tâm theo một hướng cố định thì hàm lớn lên như $r^J$. Vậy nó là $r^J$ nhân với một hàm $Y$ chỉ phụ thuộc vào hướng. Hàm $Y$ này nằm trên quả cầu, và nó tự khép lại.

Độ cong toàn phần trong không gian, $\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}$, có một phần dọc theo $r$ và một phần trên quả cầu. Dọc theo $r$ nó là $\frac{\partial^2}{\partial r^2} + \frac2r\frac{\partial}{\partial r}$, và từ $r^J$ nó làm ra
$$ \bigl(J(J-1) + 2J\bigr)\,r^{J-2} = J(J+1)\,r^{J-2} . $$
Bây giờ hãy chọn những hàm có độ cong toàn phần bằng không. Khi đó, trên quả cầu bán kính $r$, độ cong phải là số đối của số trên, tức là $-J(J+1)/r^2$ nhân với hàm. Trên quả cầu bán kính $R$, năng lượng chuyển động là $-\hbar^2/(2m_\mathrm{r})$ nhân với độ cong:
$$ E_J = \frac{\hbar^2}{2m_\mathrm{r}R^2}\,J(J+1) = \frac{\hbar^2}{2I}\,J(J+1) . $$ {#eq:vib-rotor}

*Có bao nhiêu hàm như thế?* Với $J$ chữ, bạn viết được $\tfrac12(J+1)(J+2)$ số hạng khác nhau. Độ cong toàn phần biến chúng thành những số hạng có $J - 2$ chữ, và số này có $\tfrac12(J-1)J$. Mỗi số hạng ấy phải bằng không. Đó là chừng ấy điều kiện, và mỗi điều kiện bớt đi một hàm. Còn lại
$$ \tfrac12(J+1)(J+2) - \tfrac12(J-1)J = 2J + 1 . $$
:::

Hãy thử với $J$ nhỏ. Với $J = 0$ có một hàm, là một hằng số. Với $J = 1$ có ba hàm, $x$, $y$ và $z$. Với $J = 2$ bạn viết được sáu số hạng, $x^2$, $y^2$, $z^2$, $xy$, $yz$ và $zx$. Tổng $x^2 + y^2 + z^2$ có độ cong 6 chứ không phải không, nên còn lại năm: $xy$, $yz$, $zx$, $x^2 - y^2$ và $3z^2 - r^2$. Nếu năm hàm này làm bạn nhớ đến các orbital d của P1 thì bạn nhớ đúng. Chúng là cùng những hàm ấy, và Chương 5 sẽ lấy chúng ra dùng lại.

::: law law:vib-rotor (Các mức của một phân tử quay) {evidence=lab:vib-co-and-its-lines lean="none: phần dẫn ra có trong bài"}
Một phân tử cứng gồm hai nguyên tử, có moment quán tính $I$, có các mức
$$ E_J = \frac{\hbar^2}{2I}\,J(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:vib-rotor-levels}
Mỗi mức có $2J + 1$ trạng thái, với $M = -J, \ldots, +J$.
:::

Các mức là 0, 2, 6, 12, 20 và tiếp nữa, nhân với một hằng số (@fig:vib-levels-of-a-rotor). Các bước giữa chúng là 2, 4, 6, 8. Mỗi lần chúng lớn thêm một lượng như nhau. Hãy nhớ điều này khi đến phần phổ.

::: figure fig:vib-levels-of-a-rotor {fig=q1-04-levels-of-a-rotor width=0.95}
Các mức của một phân tử quay, tính bằng đơn vị $\hbar^2/(2I)$. Mỗi vạch ngắn là một trạng thái. Các bước lớn dần, và số trạng thái cũng tăng dần.
:::

## Mũi tên không bao giờ chỉ thẳng lên {#sec:vib-arrow}

Hãy so quả cầu với vòng tròn. Trên vòng tròn, năng lượng là $L_z^2/(2I)$. Trên quả cầu, nó phải là $L^2/(2I)$, với toàn bộ moment động lượng. Vậy các năng lượng cho ta biết độ dài của nó.

::: law law:vib-angular-momentum (Độ dài và hình chiếu của moment động lượng) {evidence=lab:vib-co-and-its-lines lean="none: phần dẫn ra có trong bài"}
Ở trạng thái có các số $J$ và $M$, moment động lượng có độ dài
$$ L = \hbar\sqrt{J(J+1)}, $$ {#eq:vib-length-of-l}
và hình chiếu của nó lên một trục đã chọn là $M\hbar$, với $M$ từ $-J$ đến $J$.
:::

Điều này lạ. Hình chiếu lớn nhất lên trục là $J\hbar$, mà độ dài thì lớn hơn số ấy một chút. Vậy mũi tên không bao giờ nằm đúng trên trục được (@fig:vib-arrow-on-a-cone). Với $J = 1$, độ dài là $1{,}41\hbar$ và hình chiếu lớn nhất là $1\hbar$. Mũi tên lệch khỏi trục ít nhất 45°.

::: figure fig:vib-arrow-on-a-cone {fig=q1-04-arrow-on-a-cone width=1}
Các trạng thái có $J = 2$. Mũi tên dài $2{,}45\hbar$, và hình chiếu của nó lên trục là một trong năm con số. Hình nón có nghĩa là: phần này cố định, còn hai phần kia không xác định.
:::

Vì sao không được? Nếu mũi tên đứng đúng trên trục, hai phần kia của nó sẽ bằng không, và xác định. Phân tử sẽ quay trong đúng một mặt phẳng. Các nguyên tử của nó sẽ có một vị trí xác định, là nằm trong mặt phẳng, và một động lượng xác định theo hướng ra khỏi mặt phẳng, là bằng không. Chương 3 cấm cặp đôi này.

Một con đường thứ hai đến độ dài cho thấy con số kì lạ $J(J + 1)$ không phải là chuyện tình cờ. Trong không gian, không hướng nào hơn hướng nào. Vậy trung bình của $L_z^2$ trên $2J + 1$ trạng thái của một mức bằng một phần ba của $L^2$. Với $J = 1$, các số $M^2$ là 1, 0 và 1, có trung bình 2/3. Ba lần số ấy là 2, và đó là $1 \times 2$. Với $J = 2$, trung bình của 4, 1, 0, 1, 4 là 2, và ba lần 2 là 6, tức $2 \times 3$. Với $J$ nào cũng đúng.

Trong @fig:vib-turn-the-ball, bạn thấy chính các hàm ấy với vài $J$ và $M$. Con số $J$ đếm mọi đường mà trên đó hàm bằng không. Trong số ấy, $M$ đường đi qua hai cực, còn các đường khác chạy vòng quanh như các vĩ tuyến.

::: figure fig:vib-turn-the-ball {fig=q1-04-turn-the-ball interactive=turn-the-ball width=1}
Các hàm trên quả cầu với $J$ = 1, 2 và 3. Xanh lam là dương, cam là âm, và màu đậm hay nhạt là độ cao của hàm. Với $M$ khác không, hình vẽ dạng thực có cosin. Trong bản web, bạn có thể chọn $J$ và $M$ và xoay quả cầu.
:::

## Carbon monoxide quay nhanh đến đâu? {#sec:vib-co-turns}

::: example ex:vib-co-levels (Các mức đầu tiên của CO)
Liên kết của $\ce{CO}$ dài 113 pm, và $m_\mathrm{r}$ là 6,856 u, tức là $\qty{1.1385e-26}{kg}$. Vậy
$$ I = \qty{1.1385e-26}{kg} \times (\qty{1.13e-10}{m})^2 = \qty{1.454e-46}{kg.m^2}. $$
Hằng số đứng trước các mức là
$$ \frac{\hbar^2}{2I} = \frac{(\qty{1.0546e-34}{J.s})^2}{2 \times \qty{1.454e-46}{kg.m^2}} = \qty{3.82e-23}{J}. $$
Đó là 1,92 cm⁻¹, hay 0,023 kJ/mol. Các mức đầu tiên nằm ở 0; 3,8; 11,5 và 23,1 cm⁻¹. Bước đầu tiên của sự rung là 2143 cm⁻¹, gấp chừng 550 lần bước đầu tiên của sự quay.
:::

Một căn phòng ấm có 207 cm⁻¹ để chia. Với sự rung của $\ce{CO}$, thế là gần như không có gì, còn với sự quay thì thừa thãi. Vậy trong không khí ấm, gần như mọi liên kết đều ở trạng thái thấp nhất, còn các phân tử thì cùng một lúc quay ở nhiều trạng thái khác nhau.

## Vì sao là bảy? {#sec:vib-why-seven}

Các phân tử chia nhau các mức thế nào? Có hai thứ kéo về hai phía ngược nhau. Xác suất của *một* trạng thái giảm theo năng lượng của nó, như $\mathrm{e}^{-E/(k_\mathrm{B}T)}$. Số trạng thái thì *tăng* theo $2J + 1$. Tích của chúng có một ngọn đồi (@fig:vib-why-j-of-seven).

::: figure fig:vib-why-j-of-seven {fig=q1-04-why-j-of-seven width=1}
Carbon monoxide ở 25 °C. Bên trái, số trạng thái của mỗi mức. Ở giữa, xác suất của một trạng thái. Bên phải, tỉ lệ phân tử ở mỗi mức, là tích của hai số kia. Đỉnh đồi ở $J = 7$.
:::

::: example ex:vib-most-frequent-turn (Mức quay đông nhất của CO)
Hãy coi $J$ là một số nhận được mọi giá trị, và tìm đỉnh của ngọn đồi. Trong @exr:vib-hill bạn sẽ tìm ra rằng nó nằm ở
$$ J_\mathrm{max} = \sqrt{\frac{k_\mathrm{B}T}{2\,\hbar^2/(2I)}} - \frac12 = \sqrt{\frac{\qty{207.2}{}}{2 \times \qty{1.9225}{}}} - \frac12 = \qty{6.84}{} . $$
Vậy $J = 7$ là mức đông nhất. Nó có 8,3 % số phân tử, nhỉnh hơn một chút so với $J = 6$ có 8,1 % và $J = 8$ có 8,1 %. Nó đứng đầu giữa nhiều mức chứ không chiếm đa số.
:::

Khí lạnh có ngọn đồi ở $J$ nhỏ, còn khí nóng có một ngọn đồi rộng ở xa ngoài kia (@fig:vib-warm-the-molecules). Vì thế hình dáng của dãy vạch là một nhiệt kế. Các nhà thiên văn dùng nó để đọc nhiệt độ của những đám mây khí mà sẽ không bao giờ có ai tới được.

::: figure fig:vib-warm-the-molecules {fig=q1-04-warm-the-molecules interactive=warm-the-molecules width=1}
Tỉ lệ của các mức của $\ce{CO}$ ở 10, 100, 298 và 1000 K. Ngọn đồi dời ra xa theo căn bậc hai của nhiệt độ, và nó thấp dần, vì có nhiều mức hơn chia nhau các phân tử. Trong bản web, bạn có thể chọn nhiệt độ.
:::

::: remark
*Hai hạt nhân giống nhau.* Với $\ce{H2}$, $\ce{N2}$ và $\ce{O2}$ còn có một quy tắc nữa. Hai hạt nhân giống hệt nhau, và đổi chỗ chúng thì không được sinh ra một trạng thái mới. Quy tắc này loại bỏ một số cách kết hợp giữa sự quay và spin hạt nhân. Các mức vẫn ở chỗ cũ, nhưng tỉ lệ của các $J$ chẵn và lẻ thì thay đổi. Ở đây chúng tôi dùng $\ce{CO}$, có hai đầu khác nhau.
:::

::: check chk:vib-turn
1. Mức $J = 4$ có bao nhiêu trạng thái? Nó cách mức $J = 3$ bao xa, tính bằng đơn vị $\hbar^2/(2I)$?
2. Trong @fig:vib-check-rotor, hai cái thang thuộc về $\ce{HCl}$ và $\ce{I2}$. Cái nào của chất nào?
3. Một phân tử ở trạng thái $J = 3$, $M = 3$. Góc giữa mũi tên và trục là bao nhiêu, ít ra là gần đúng?
4. Hai phân tử có cùng khối lượng, và liên kết của phân tử này dài gấp đôi liên kết của phân tử kia. Bước đầu tiên của chúng so với nhau thế nào?
:::

::: figure fig:vib-check-rotor {fig=q1-04-check-rotor width=0.9}
Dành cho câu hỏi thứ hai. Các mức của hai phân tử trên cùng một thang năng lượng.
:::
