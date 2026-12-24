---
title: Một bài toán thành hai
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/01-one-problem-becomes-two.md
source_hash: 6ef5ceb8
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái hộp của Chương 2 có một hướng. Nguyên tử có ba. Electron có thể đi sang trái, đi lên và đi ra xa bạn, và sóng của nó cong theo từng hướng ấy. Vì thế phương trình sóng có ba độ cong thay cho một:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) + V\psi = E\psi, \qquad V = -\frac{Z e^2}{4\pi\varepsilon_0\,r}. $$ {#eq:hat-wave-equation}

Phần thứ nhất là năng lượng chuyển động. Phần thứ hai là lực hút của một hạt nhân có $Z$ proton. Với một electron và một proton thì phần này dễ tính: $e^2/4\pi\varepsilon_0 = 1{,}440$ eV nm, nên ở khoảng cách 0,1 nm, thế năng là −14,40 eV.

Tạm thời, hạt nhân đứng yên. Nó nặng gấp 1836 lần electron, nên điều này gần đúng. Ở @sec:the-test-with-light chúng ta sẽ sửa lại, và chỗ sửa ấy hoá ra là một phát hiện.

## Một hướng và một khoảng cách {#sec:hat-direction-and-distance}

Các chữ $x$, $y$ và $z$ không hợp với bài toán này. Về một chỗ, lực hút chỉ biết một điều: chỗ ấy cách hạt nhân bao xa. Vậy hãy mô tả một chỗ theo cách của người đang chỉ vào một con chim. Cánh tay cho một hướng, rồi ta nói con chim ở cách bao xa (@fig:hat-direction-and-distance).

::: figure fig:hat-direction-and-distance {fig=q1-05-direction-and-distance width=0.8}
Một chỗ, cho bằng hai góc và một khoảng cách. Góc $\theta$ tính từ trục $z$ và đi từ 0 đến 180°. Góc $\varphi$ đi một vòng quanh trục ấy, từ 0 đến 360°.
:::

Hai góc là đủ cho một hướng. Quả địa cầu cũng làm như vậy với vĩ độ và kinh độ, chỉ khác là nó tính góc thứ nhất từ xích đạo. Đổi về các chữ cũ thì được
$$ x = r\sin\theta\cos\varphi, \qquad y = r\sin\theta\sin\varphi, \qquad z = r\cos\theta. $$ {#eq:hat-angles}

Ta được lợi gì? Hãy cầm nguyên tử trong tay và xoay nó. Không có gì thay đổi: hướng nào trông cũng như hướng nào (@fig:hat-pull-to-one-point). Lực hút kiểu này có một hệ quả lâu đời hơn mọi lí thuyết lượng tử. Nó luôn chỉ về cùng một tâm, nên nó làm được cho electron nhanh lên hay chậm đi, nhưng không vặn được nó, tức là không cho nó thêm và cũng không lấy bớt của nó chút chuyển động quay nào. Electron có bao nhiêu *chuyển động quay* thì giữ nguyên bấy nhiêu. Trái Đất giữ chuyển động quay của nó quanh Mặt Trời cũng vì lí do ấy.

::: figure fig:hat-pull-to-one-point {fig=q1-05-pull-to-one-point width=0.8}
Lực hút của một hạt nhân. Ở mọi chỗ trên một vòng tròn, nó mạnh như nhau và chỉ vào tâm. Xoay hình đi, bạn không thấy gì khác.
:::

## Năng lượng chuyển động có hai phần {#sec:hat-two-parts}

Hãy nghĩ đến một quả bóng buộc vào một sợi dây chun dài mà ai đó đang quay thành vòng, một vòng không thật tròn. Vào mỗi lúc, vận tốc của quả bóng có một phần dọc theo dây và một phần vuông góc với dây. Năng lượng chuyển động là tổng của hai phần. Với phần vuông góc, moment động lượng $L$ là từ hợp hơn tốc độ, vì $L$ là thứ giữ nguyên:
$$ E_\mathrm{k} = \tfrac12 m_\mathrm{e}v_r^2 + \frac{L^2}{2m_\mathrm{e}r^2}. $$ {#eq:hat-classical}

Bây giờ đến sóng. Độ cong của nó cũng tách ra như thế. Có một độ cong dọc theo $r$ và một độ cong trên quả cầu bán kính $r$. Phần thứ hai thì bạn đã biết. Ở Chương 4, một phân tử quay, và sóng của nó nằm trên một quả cầu. Các sóng khép lại được trên quả cầu có độ cong bằng $-\ell(\ell+1)/r^2$ nhân với chính độ cao của chúng, với $\ell$ là 0, 1, 2 và tiếp nữa. Ở đó con số này tên là $J$. Trong nguyên tử nó tên là $\ell$, còn lại không có gì khác. Moment động lượng có độ dài $\hbar\sqrt{\ell(\ell+1)}$.

Bây giờ hãy đoán rằng sóng của electron là một tích:
$$ \psi(r, \theta, \varphi) = R(r)\;Y(\theta, \varphi). $$ {#eq:hat-product}
Thừa số thứ nhất chỉ biết khoảng cách, thừa số thứ hai chỉ biết hướng.

::: derivation der:hat-two-problems (Phần khoảng cách và phần hướng) {lean="none: một tích được đặt vào một phương trình vi phân"}
Trên một quả cầu, hàm $Y$ có độ cong bằng $-\ell(\ell+1)/r^2$ nhân với chính nó, còn $R$ thì như nhau ở mọi chỗ trên quả cầu. Dọc theo một hướng cố định, $Y$ giữ nguyên, và độ cong của $R$ là $R'' + \frac2rR'$, như Chương 4 đã chỉ ra cho một luỹ thừa của $r$. (Dấu phẩy trên chữ là độ dốc theo $r$.) Vậy @eq:hat-wave-equation thành ra
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(R'' + \frac2r R' - \frac{\ell(\ell+1)}{r^2}R\right)Y + V(r)\,R\,Y = E\,R\,Y. $$
Số hạng nào cũng có cùng thừa số $Y$. Hãy chia cho nó:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(R'' + \frac2r R'\right) + \left[V(r) + \frac{\hbar^2\,\ell(\ell+1)}{2m_\mathrm{e}r^2}\right]R = E\,R. $$ {#eq:hat-radial}
Không còn góc nào. Điều ta đoán là tốt, vì hướng đã biến khỏi phương trình.
:::

Hãy so cái ngoặc với @eq:hat-classical. Số hạng mới là $L^2/(2m_\mathrm{e}r^2)$ với $L^2 = \hbar^2\ell(\ell+1)$. Đó là năng lượng của chuyển động vòng quanh, và đó là điều duy nhất về hướng mà khoảng cách nghe thấy.

Một bài toán có ba chữ đã thành hai bài toán, và không bài nào là mới. Hướng là phân tử quay của Chương 4. Khoảng cách là một bài toán trên một đường thẳng, như ở Chương 2, với một cái sàn kì lạ. Hai mục tiếp theo lần lượt giải từng bài.

Có nghiệm nào *không phải* là một tích không? Có. Bạn có thể cộng các tích có cùng năng lượng, và tổng ấy cũng là một nghiệm. Nhưng chỉ có thế. Nghiệm nào cũng là một tổng của các tích như vậy. Chúng tôi kể điều này chứ không chứng minh.

## Mẹo này hết dùng được ở đâu {#sec:hat-trick-ends}

Hãy đặt một hạt nhân thứ hai bên cạnh hạt nhân thứ nhất (@fig:hat-two-nuclei-break-it). Bây giờ các hướng không giống nhau nữa. Đi sang phải, lực hút còn mạnh trên một quãng dài; đi sang trái, nó yếu đi nhanh chóng. Thế năng phụ thuộc vào khoảng cách *và* vào góc, buộc chặt với nhau. Bạn không chia cho $Y$ được, vì $V$ giữ góc ở trong nó.

::: figure fig:hat-two-nuclei-break-it {fig=q1-05-two-nuclei-break-it width=0.85}
Các đường có cùng thế năng, quanh một proton và quanh hai proton. Ở bên phải, đi một vòng tròn quanh proton bên trái thì lúc lên lúc xuống, nên biết khoảng cách chưa phải là biết năng lượng.
:::

Một electron thứ hai cũng gây hại y như thế. Lực đẩy của nó tuỳ vào chỗ nó đang ở, mà nó không bao giờ ở tâm. Vậy mẹo này dùng được cho một electron và một hạt nhân: cho $\ce{H}$, $\ce{He+}$, $\ce{Li^{2+}}$ và tiếp nữa. Mọi thứ khác trong hoá học cần một ý khác, và phần lớn cuốn sách này nói về những ý ấy. Tất cả đều dựa vào cái nguyên tử giải được.

::: check chk:hat-one-problem
1. Một chỗ có $\theta = 90°$, $\varphi = 90°$ và khoảng cách 100 pm. $x$, $y$ và $z$ của nó là bao nhiêu?
2. Hãy gọi tên bằng lời ba số hạng trong @eq:hat-radial có $R$ hoặc độ dốc của nó: mỗi số hạng là năng lượng nào?
3. Trong các bài toán sau, bài nào tách được thành khoảng cách và hướng: một electron trong một quả cầu rỗng có tường cứng; một electron giữa hai proton; một electron quanh một hạt nhân uranium (urani) đã mất hết các electron khác?
4. Một electron có $\ell = 2$. Moment động lượng của nó dài bao nhiêu? Ở khoảng cách nào thì năng lượng của chuyển động vòng quanh là 1 eV? Hãy dùng $\hbar^2/2m_\mathrm{e} = 0{,}0381$ eV nm².
:::
