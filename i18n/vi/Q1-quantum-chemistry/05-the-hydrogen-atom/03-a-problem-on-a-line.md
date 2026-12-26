---
title: Một bài toán trên đường thẳng
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/03-a-problem-on-a-line.md
source_hash: 3d16ec63
translator: agent:vi-2026-12
reviewed_by: ""
---

Hướng đã xong. Bây giờ đến khoảng cách. Ta có một phương trình cho $R(r)$, và trong nó có một số hạng khó chịu là $\frac2rR'$. Đổi chữ một lần là nó biến mất.

## Hạt nhân là một bức tường {#sec:hat-nucleus-as-a-wall}

Hãy viết $u(r) = r\,R(r)$. Độ dốc của $u$ là $R + rR'$, và độ cong của nó là $2R' + rR''$. Đó là $r$ nhân với $R'' + \frac2rR'$. Vậy hãy nhân @eq:hat-radial với $r$, và nó thành
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\,u'' + \left[-\frac{Ze^2}{4\pi\varepsilon_0\,r} + \frac{\hbar^2\,\ell(\ell+1)}{2m_\mathrm{e}r^2}\right]u = E\,u. $$ {#eq:hat-line}

Hãy nhìn nó. Đó là phương trình sóng của Chương 2, một độ cong và một thế năng, trên một đường thẳng bắt đầu ở $r = 0$. Ở đó $u$ phải bằng không, vì $u$ là $r$ nhân với $R$, mà $R$ có độ cao hữu hạn. Vậy với $u$, hạt nhân đóng vai một bức tường cứng. Ở phía bên kia thì không có bức tường nào. Thế năng lên gần số không rất chậm và không bao giờ tới.

Viết bằng số, với eV và nm, phương trình là
$$ \text{độ cong của } u = \qty{26.25}{}\,\bigl(V_\ell(r) - E\bigr)\,u, \qquad V_\ell(r) = -\frac{\qty{1.440}{}\,Z}{r} + \frac{\qty{0.0381}{}\,\ell(\ell+1)}{r^2}. $$ {#eq:hat-line-numbers}

Bình phương của $u$ cũng có ý nghĩa. Xác suất tìm thấy electron giữa hai khoảng cách $r$ và $r + \mathrm{d}r$ là $u^2\,\mathrm{d}r$. Thừa số $r^2$ trong đó là chỗ mà lớp vỏ có. Vậy diện tích dưới $u^2$ phải bằng một, như trong cái hộp.

## Bức tường do chuyển động quay dựng lên {#sec:hat-extra-wall}

Với $\ell = 0$ chỉ có lực hút. Với $\ell = 1$ có thêm số hạng thứ hai, và về phía hạt nhân thì nó đi *lên*. Ở gần tâm, $1/r^2$ thắng $1/r$, dù lực hút mạnh đến đâu (@fig:hat-wall-from-turning).

::: figure fig:hat-wall-from-turning {fig=q1-05-wall-from-turning width=1}
Thế năng trên đường thẳng, $V_\ell(r)$, với một proton. Lực hút vẽ nét đứt, năng lượng của chuyển động vòng quanh vẽ chấm chấm, và nét liền là tổng của chúng. Với $\ell = 1$, đáy nằm ở 106 pm, với $\ell = 2$ thì ở 318 pm.
:::

Hãy tính ở một chỗ. Ở 0,05 nm, lực hút cho $-1{,}440/0{,}05 = -28{,}8$ eV. Với $\ell = 1$, số hạng thứ hai là $0{,}0381 \times 2/0{,}0025 = 30{,}5$ eV. Tổng là +1,7 eV, và một electron có năng lượng âm, nếu nó là một quả bóng, thì không thể ở đó. Ở 0,106 nm, tổng xuống thấp nhất, −6,8 eV.

Cái gì đẩy electron ra? Không có gì cả. Người trượt băng thu tay vào thì quay nhanh hơn, và phải trả năng lượng cho việc ấy, vì moment động lượng giữ nguyên. Một electron có moment động lượng cũng sẽ phải chạy vòng quanh càng lúc càng nhanh trên đường đi vào hạt nhân. Việc này tốn nhiều hơn số mà lực hút trả lại. Bức tường chỉ là như thế. Và đó là lí do hầu như không bao giờ gặp electron p và d ở gần hạt nhân, điều quyết định phần lớn bảng tuần hoàn.

## Thử hàm của 1s {#sec:hat-test-one-s}

P1 cho bạn biết rằng hàm thấp nhất của hydrogen là $\mathrm{e}^{-r/a_0}$ (@eq:orb-one-s). Khi ấy bạn phải tin. Bây giờ bạn kiểm tra được, và cùng lúc đó tìm ra luôn $a_0$.

::: derivation der:hat-one-s (Hàm của 1s và năng lượng của nó) {lean="none: một hàm được đặt vào một phương trình vi phân"}
Lấy $\ell = 0$ và thử $u = r\,\mathrm{e}^{-r/a}$ với một độ dài $a$ mà ta chưa biết. Độ dốc của nó là $\left(1 - \frac ra\right)\mathrm{e}^{-r/a}$, và độ cong của nó là
$$ u'' = \left(-\frac2a + \frac{r}{a^2}\right)\mathrm{e}^{-r/a} = \left(-\frac{2}{ar} + \frac{1}{a^2}\right)u. $$
Đặt vào @eq:hat-line rồi chia cho $u$:
$$ \frac{\hbar^2}{m_\mathrm{e}a}\cdot\frac1r - \frac{\hbar^2}{2m_\mathrm{e}a^2} - \frac{Ze^2}{4\pi\varepsilon_0}\cdot\frac1r = E. $$ {#eq:hat-three-terms}
Vế phải là một con số. Vậy vế trái phải như nhau ở mọi khoảng cách. Điều đó chỉ xảy ra khi hai số hạng có $1/r$ triệt tiêu nhau:
$$ a = \frac{4\pi\varepsilon_0\hbar^2}{Z\,m_\mathrm{e}e^2} = \frac{a_0}{Z}. $$ {#eq:hat-bohr-radius}
Còn lại là năng lượng, $E = -\hbar^2/2m_\mathrm{e}a^2$.
:::

Độ dài $a_0 = 4\pi\varepsilon_0\hbar^2/m_\mathrm{e}e^2$ là **bán kính Bohr**. Từ lực hút của một proton, khối lượng của electron và $\hbar$, bạn chỉ dựng được đúng một độ dài, là nó. Vì vậy nó buộc phải hiện ra.

::: example ex:hat-test-one-s (Ba số hạng bằng con số)
Lấy $Z = 1$. Tính bằng eV và nm, ta có $\hbar^2/m_\mathrm{e} = 0{,}076200$ eV nm² và $e^2/4\pi\varepsilon_0 = 1{,}439964$ eV nm. Vậy
$$ a_0 = \frac{\qty{0.076200}{}}{\qty{1.439964}{}} = \qty{0.052918}{nm}, \qquad E = -\frac{\qty{0.076200}{}}{2 \times \qty{0.052918}{}^2} = -\qty{13.606}{eV}. $$
Bây giờ hãy kiểm tra tổng ba số hạng của @eq:hat-three-terms ở vài khoảng cách, tính bằng eV:

| $r$, pm | Từ độ cong, $+1/r$ | Từ độ cong, hằng số | Lực hút | Tổng |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 72,00 | −13,61 | −72,00 | −13,61 |
| 53 | 27,17 | −13,61 | −27,17 | −13,61 |
| 100 | 14,40 | −13,61 | −14,40 | −13,61 |
| 300 | 4,80 | −13,61 | −4,80 | −13,61 |

Hai cột đầu cộng lại là năng lượng chuyển động ở chỗ ấy. Ở sát hạt nhân, electron có rất nhiều năng lượng này, và nó trả cho độ sâu của lực hút, đúng đến chữ số cuối cùng, ở mọi khoảng cách.
:::

::: figure fig:hat-fit-one-s {fig=q1-05-fit-one-s width=0.9}
Năng lượng chuyển động và lực hút của $\mathrm{e}^{-r/a_0}$, ở mỗi khoảng cách. Về phía hạt nhân, cả hai chạy vọt đi, và tổng của chúng là một đường nằm ngang. Với một độ dài $a$ sai, tổng không nằm ngang, và hàm ấy không phải là một trạng thái.
:::

Con số −13,606 eV, đổi dấu, là cái giá để lấy electron ra. Cái giá đo được là 13,598 eV [@kramida2024]. Ta cao hơn 7 phần nghìn eV, và @sec:the-test-with-light sẽ tìm ra vì sao.

## Bút chì cũng tìm ra {#sec:hat-pencil}

Có phải ta cần biết trước hàm $\mathrm{e}^{-r/a_0}$ không? Không. Quy tắc của bút chì ở Chương 2 cũng dùng được trên đường thẳng này, và nó không cần một ý nghĩ nào. Hãy bắt đầu ở hạt nhân với độ cao bằng không. Đi từng bước 10 pm với một năng lượng thử. Độ cong ở mỗi bước thì @eq:hat-line-numbers cho biết.

::: figure fig:hat-pencil-for-hydrogen {fig=q1-05-pencil-for-hydrogen width=0.95 interactive=pencil-for-hydrogen}
Các đường cong của $u$ với ba năng lượng thử, vẽ bằng những bước 10 pm. Thấp quá thì đường cong chạy vọt lên trên. Cao quá thì nó chạy vọt xuống dưới. Trên trang web, bạn tự chọn năng lượng.
:::

Với −14,0 eV, đường cong leo lên một ngọn đồi ở gần 55 pm, đi xuống, rồi quay lên trở lại trước khi tới trục. Với −13,0 eV, nó cắt trục ở 210 pm và mất hút xuống dưới. Ở giữa, tại −13,49 eV, nó nằm xuống. Giá trị chính xác là −13,61 eV, nên bút chì sai 1 %, và với bước ngắn bằng một nửa thì nó sai 0,2 %. Một năng lượng thứ hai, có một nút, chờ ở gần −3,4 eV. Và cứ thế tiếp tục.

## Mọi mức từ hai đòi hỏi {#sec:hat-all-levels}

Bút chì tìm ra từng mức một. Có một cách lấy được tất cả trong nửa trang. Nó chỉ hỏi hai điều: ở sát hạt nhân thì $u$ làm gì, và ở rất xa thì $u$ làm gì?

::: derivation der:hat-levels (Mọi mức của một electron) {lean="none: so sánh các luỹ thừa trong một phương trình vi phân"}
*Ở sát hạt nhân*, số hạng có $1/r^2$ lớn hơn các số hạng khác. Vậy $u'' = \ell(\ell+1)\,u/r^2$. Một luỹ thừa $r^p$ làm được điều này khi $p(p-1) = \ell(\ell+1)$, tức là $p = \ell + 1$. Hàm bắt đầu như $r^{\ell+1}$.

*Ở rất xa*, chỉ còn lại $u'' = -\frac{2m_\mathrm{e}E}{\hbar^2}u$. Đó là cái đuôi ở trong tường, $\mathrm{e}^{-\kappa r}$ với $E = -\hbar^2\kappa^2/2m_\mathrm{e}$.

*Ở giữa*, hãy cho $u$ là một tổng các luỹ thừa nhân với cái đuôi ấy. Luỹ thừa thấp nhất là $\ell + 1$. Gọi luỹ thừa cao nhất là $n$, nên $u = (\ldots + c\,r^n)\,\mathrm{e}^{-\kappa r}$. Bây giờ chỉ nhìn vào hai luỹ thừa cao nhất trong phương trình. Độ cong của $r^n\mathrm{e}^{-\kappa r}$ bắt đầu bằng $\kappa^2r^n - 2n\kappa\,r^{n-1}$. Các số hạng có $r^n$ triệt tiêu nhau, do cách ta chọn $\kappa$. Các số hạng có $r^{n-1}$ cũng phải triệt tiêu nhau:
$$ \frac{\hbar^2}{2m_\mathrm{e}}\cdot2n\kappa = \frac{Ze^2}{4\pi\varepsilon_0}, \qquad\text{nên}\qquad \kappa = \frac{Z}{n\,a_0}. $$ {#eq:hat-kappa}
Các luỹ thừa thấp hơn của $u$ không cho $r^{n-1}$ thêm gì mà chưa bị triệt tiêu. Vậy chỉ riêng luỹ thừa cao nhất đã quyết định năng lượng.
:::

Một tổng không bao giờ dừng thì có được phép không? Phương trình có những nghiệm như thế, mỗi năng lượng khác có một nghiệm. Ở đoạn cuối, chúng lớn lên như $\mathrm{e}^{+\kappa r}$. Đó chính là những đường cong chạy vọt đi.

::: law law:hat-levels (Các mức của một electron và một hạt nhân) {evidence=lab:hat-the-heavy-line lean="none: phần dẫn ra có trong bài"}
Một electron quanh một hạt nhân đứng yên có số điện tích $Z$ thì có các năng lượng
$$ E_n = -\frac{m_\mathrm{e}e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\cdot\frac{Z^2}{n^2} = -\qty{13.606}{eV}\times\frac{Z^2}{n^2}, \qquad n = 1, 2, 3, \ldots $$ {#eq:hat-levels}
Với mỗi $n$, số $\ell$ đi từ 0 đến $n - 1$. Năng lượng không phụ thuộc vào $\ell$ và cũng không phụ thuộc vào $m_\ell$.
:::

Đây là ba quy tắc mà P1 bảo bạn học thuộc. Số $n$ là luỹ thừa cao nhất. Luỹ thừa thấp nhất là $\ell + 1$, và nó không thể cao hơn luỹ thừa cao nhất. Vì thế $\ell$ dừng ở $n - 1$, và không có 1p, cũng không có 2d.

::: example ex:hat-two-s (Hàm của 2s, chỉ thêm một dòng)
Với 2s, các luỹ thừa là 1 và 2, nên $u = (r + c\,r^2)\,\mathrm{e}^{-r/2a_0}$, và chỉ còn $c$ là chưa biết. Hãy nhìn phương trình ở sát hạt nhân, nơi $r$ gần như bằng không. Độ cong của $u$ ở đó là $2c - \frac{1}{a_0}$. Phương trình đòi $-\frac{2}{a_0}$, do lực hút. Vậy $2c = -1/a_0$, và
$$ R_{2\mathrm{s}} \sim \left(1 - \frac{r}{2a_0}\right)\mathrm{e}^{-r/2a_0}. $$
Cái ngoặc bằng không ở $2a_0$, tức là 106 pm. Đó là vành trống của 2s trong P1, và bây giờ ta biết nó từ đâu ra. Năng lượng là $-13{,}606/4 = -3{,}40$ eV.
:::

Theo cách ấy, bạn tìm được mọi hàm của hydrogen bằng bút chì. Đây là sáu hàm đầu tiên, với thừa số làm cho diện tích dưới $u^2$ bằng một. Chữ $x$ thay cho $Zr/a_0$, và mỗi hàm còn phải nhân với $(Z/a_0)^{3/2}$.

| Trạng thái | $R(r)$ |
| --- | --- |
| 1s | $2\,\mathrm{e}^{-x}$ |
| 2s | $(1/\sqrt2)\,(1 - x/2)\,\mathrm{e}^{-x/2}$ |
| 2p | $(1/2\sqrt6)\,x\,\mathrm{e}^{-x/2}$ |
| 3s | $(2/3\sqrt3)\,(1 - 2x/3 + 2x^2/27)\,\mathrm{e}^{-x/3}$ |
| 3p | $(8/27\sqrt6)\,(x - x^2/6)\,\mathrm{e}^{-x/3}$ |
| 3d | $(4/81\sqrt{30})\,x^2\,\mathrm{e}^{-x/3}$ |

::: figure fig:hat-radial-functions {fig=q1-05-radial-functions width=1}
Sáu hàm $R(r)$ của bảng, với một proton, mỗi hàm có thang riêng. Hàm s bắt đầu ở hạt nhân bằng một đỉnh nhọn, và độ dốc của nó ở đó khác không. Hàm p bắt đầu từ số không, còn hàm d bắt đầu từ số không và nằm ngang.
:::

## Ba cái thang {#sec:hat-three-ladders}

Bây giờ bạn biết ba cái thang, và mỗi cái có các bước riêng (@fig:hat-box-against-coulomb). Trong cái hộp, các bước lớn dần, vì tường cứng không nhường. Trên lò xo, chúng bằng nhau. Trong nguyên tử, chúng nhỏ dần. Mức cao hơn ra xa hơn, đến nơi lực hút yếu, và có nhiều chỗ hơn hẳn mức bên dưới. Các mức chen nhau bên dưới số không của năng lượng, và không có mức cuối cùng. Trên số không, năng lượng nào cũng được phép, và electron tự do.

::: figure fig:hat-box-against-coulomb {fig=q1-05-box-against-coulomb width=0.95}
Cái sàn và các mức của một cái hộp, một lò xo và một nguyên tử. Mỗi cái thang có thang đo riêng.
:::

Trong nguyên tử, mọi trạng thái có cùng $n$ nằm ở một độ cao (@fig:hat-levels-of-hydrogen). Với $m_\ell$ thì không có gì bất ngờ, vì nguyên tử nhìn từ phía nào cũng như nhau. Với $\ell$ thì *đúng là* bất ngờ. Hàm của 2s có một nút tròn và không quay, hàm của 2p quay và không có nút tròn nào, vậy mà hai năng lượng khớp nhau đến chữ số cuối cùng. Lí do nằm trong phần dẫn ra: năng lượng chỉ hỏi luỹ thừa cao nhất, và mọi $\ell$ nhỏ hơn $n$ đều có thể có cùng luỹ thừa cao nhất. Chỉ một lực hút với đúng $1/r$ mới đặt tất cả chúng ở một độ cao. Trong mọi nguyên tử có nhiều electron hơn, các electron bên trong làm hỏng dạng $1/r$, và 2s xuống dưới 2p. Bảng tuần hoàn dựng trên sự khác biệt này.

::: figure fig:hat-levels-of-hydrogen {fig=q1-05-levels-of-hydrogen width=0.9}
Các mức của hydrogen xếp thành cột cho s, p và d. Con số ở mỗi vạch là số trạng thái. Các trạng thái ở cùng một hàng có cùng năng lượng. Hàng $n = 4$ còn có bảy trạng thái f, không có cột trong hình này.
:::

::: check chk:hat-line
1. Đường cong nào của @fig:hat-check-extra-wall thuộc về một electron có $\ell = 1$? Đường nào có hạt nhân mạnh hơn?
2. Với một trạng thái s, hàm $u$ bằng không ở hạt nhân. $\psi$ có bằng không ở đó không?
3. Năng lượng thử −5 eV cho một đường cong $u$ với $\ell = 0$, có một nút và chạy vọt xuống dưới. Nó nằm giữa hai mức nào?
4. Lấy electron cuối cùng ra khỏi $\ce{He+}$ tốn bao nhiêu năng lượng? Còn electron cuối cùng của $\ce{Li^{2+}}$?
:::

::: figure fig:hat-check-extra-wall {fig=q1-05-check-extra-wall width=0.85}
Dành cho câu hỏi thứ nhất. Ba đường cong của $V_\ell(r)$.
:::
