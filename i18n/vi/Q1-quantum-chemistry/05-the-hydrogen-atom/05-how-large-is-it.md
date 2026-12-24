---
title: Nó lớn bao nhiêu?
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/05-how-large-is-it.md
source_hash: 087e51ae
translator: agent:vi-2026-12
reviewed_by: ""
---

Đám mây không có rìa. Thế nhưng rồi sẽ có người hỏi bạn một nguyên tử hydrogen lớn bao nhiêu, và câu trả lời phải là một con số. Có vài con số tốt, và số lớn nhất gấp ba số nhỏ nhất. Mỗi con số trả lời một câu hỏi khác.

## Hai đường cong cho một đám mây {#sec:hat-two-curves}

Trong P1, bạn đã thấy chỗ dày đặc nhất và khoảng cách hay gặp nhất không phải là một (@sec:orb-dots-in-a-shell). Bây giờ ta nói được điều ấy bằng các hàm. *Mật độ* $\psi^2$ là xác suất cho mỗi mẩu không gian nhỏ có kích thước cố định. Với 1s, nó cao nhất ở hạt nhân và giảm theo $\mathrm{e}^{-2r/a_0}$. Đường cong kia chỉ hỏi về khoảng cách.

::: definition def:hat-radial-distribution (Phân bố xuyên tâm) {lean="none: một định nghĩa"}
**Phân bố xuyên tâm** của một trạng thái là hàm
$$ P(r) = r^2R(r)^2 = u(r)^2 . $$ {#eq:hat-radial-distribution}
Diện tích dưới $P(r)$ giữa hai khoảng cách là xác suất tìm thấy electron ở giữa hai khoảng cách ấy, theo bất cứ hướng nào.
:::

Thừa số $r^2$ là chỗ mà một lớp vỏ mỏng có (@fig:hat-room-in-each-shell). Ở chính giữa thì hầu như không có chỗ, dù đám mây dày đặc đến đâu. Vì thế $P(r)$ bằng không ở hạt nhân, với mọi trạng thái. Nó tăng theo chỗ, giảm theo mật độ, và ở khoảng giữa nó có một ngọn đồi.

::: figure fig:hat-room-in-each-shell {fig=q1-05-room-in-each-shell width=1}
Năm lớp vỏ dày như nhau. Bên dưới mỗi lớp: chỗ của nó, lấy quả cầu trong cùng làm đơn vị; mật độ trung bình của 1s trong đó (lấy ở hạt nhân là 100); và tỉ lệ của electron. Chỗ tăng, mật độ giảm, và tỉ lệ có một ngọn đồi.
:::

Với 1s, $P(r) = 4r^2\mathrm{e}^{-2r/a_0}/a_0^3$. Độ dốc của nó bằng không khi $2r - 2r^2/a_0 = 0$, tức là ở $r = a_0$. Quỹ đạo 53 pm của Bohr đã trở lại, lần này là đỉnh của một ngọn đồi (@fig:hat-density-and-radial).

::: figure fig:hat-density-and-radial {fig=q1-05-density-and-radial width=1}
Hai đường cong của trạng thái 1s. Bên trái, mật độ: cao nhất ở hạt nhân. Bên phải, phân bố xuyên tâm: cao nhất ở 53 pm, và bằng không ở hạt nhân. Đơn vị bên trái là một chia cho một thể tích, bên phải là một chia cho một độ dài.
:::

Mỗi khi gặp một đường cong có ngọn đồi với chữ "orbital" ở bên cạnh, hãy nhìn trục trước. Một chia cho một thể tích: đó là mật độ. Một chia cho một độ dài: đó là phân bố xuyên tâm. Trong chương này, không chỗ nào người ta nhầm nhiều hơn ở đây.

## Các tỉ lệ của đám mây {#sec:hat-shares}

::: example ex:hat-inside-one-bohr (Bên trong hay bên ngoài 53 pm?)
Bây giờ quay lại với điều bạn đoán. Ta cần diện tích dưới $4x^2\mathrm{e}^{-2x}$ từ 0 đến 1, với $x = r/a_0$. P1 cho sẵn diện tích ấy mà không nói lí do (@eq:orb-inside). Đây là cách thử lại. Lấy hàm $-\mathrm{e}^{-2x}(1 + 2x + 2x^2)$. Độ dốc của nó là
$$ 2\,\mathrm{e}^{-2x}(1 + 2x + 2x^2) - \mathrm{e}^{-2x}(2 + 4x) = 4x^2\,\mathrm{e}^{-2x}, $$
và đó chính là thứ ta cần. Vậy diện tích là hiệu các giá trị của nó ở hai đầu:
$$ 1 - \mathrm{e}^{-2}(1 + 2 + 2) = 1 - 5\,\mathrm{e}^{-2} = \qty{0.323}{} . $$
Trong 100 lần thì 32 lần electron ở bên trong quả cầu của Bohr, và 68 lần ở *bên ngoài*.
:::

Muốn có 90 lần trong 100 thì phải đi xa đến đâu? Cũng công thức ấy cho 141 pm. Trong @fig:hat-ball-that-holds-ninety, bạn có thể làm cho một quả cầu quanh hạt nhân lớn dần và đọc tỉ lệ.

::: figure fig:hat-ball-that-holds-ninety {fig=q1-05-ball-that-holds-ninety width=0.95 interactive=ball-that-holds-ninety}
Tỉ lệ của electron ở bên trong một quả cầu, với các trạng thái 1s, 2s và 2p. Trên trang web, bạn chọn trạng thái và bán kính.
:::

::: example ex:hat-near-the-nucleus (Ai đến gần hạt nhân?)
Hãy lấy một quả cầu bán kính 100 pm, tức là 1,89 bohr. Diện tích dưới $u^2$ cho đến khoảng cách ấy là:

| Trạng thái | 1s | 2s | 2p | 3s | 3p | 3d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tỉ lệ ở trong 100 pm | 72,8 % | 5,3 % | 4,3 % | 1,4 % | 1,4 % | 0,03 % |

Còn trong vòng 53 pm: 32,3 % với 1s, 3,4 % với 2s và 0,37 % với 2p. Vậy ở sát hạt nhân, ta gặp một electron 2s thường xuyên gấp chín lần một electron 2p. Bức tường thêm vào giữ hàm p ở ngoài. Trong một nguyên tử có nhiều electron hơn, chính tỉ lệ nhỏ này nhìn thấy trọn vẹn điện tích của hạt nhân.
:::

## Khoảng cách trung bình {#sec:hat-average-distance}

Muốn có trung bình, bạn nhân mỗi khoảng cách với xác suất của nó rồi cộng lại. Vậy $\langle r\rangle$ là diện tích dưới $r\,P(r)$. Mọi diện tích loại này có cùng một dạng, và một quy tắc làm được tất cả.

::: derivation der:hat-areas (Diện tích dưới một luỹ thừa nhân với một hàm mũ giảm) {lean="none: một quy tắc của giải tích"}
Gọi $I_k$ là diện tích dưới $x^k\mathrm{e}^{-cx}$ từ 0 đến vô cùng. Hàm $x^k\mathrm{e}^{-cx}$ có độ dốc $k\,x^{k-1}\mathrm{e}^{-cx} - c\,x^k\mathrm{e}^{-cx}$. Với $k$ từ 1 trở lên, hàm bắt đầu ở số không và kết thúc ở số không, nên diện tích dưới độ dốc của nó bằng không. Vì vậy $c\,I_k = k\,I_{k-1}$. Diện tích đầu tiên là $I_0 = 1/c$ (@eq:are-endless), và đi từng bước ta được
$$ \int_0^\infty x^k\,\mathrm{e}^{-cx}\,\mathrm{d}x = \frac{k!}{c^{k+1}}. $$ {#eq:hat-areas}
:::

::: example ex:hat-average-distances (Sáu khoảng cách trung bình)
Với 1s, tính bằng đơn vị $a_0$: $P = 4x^2\mathrm{e}^{-2x}$, nên $\langle x\rangle = 4 \times 3!/2^4 = 1{,}5$. Đó là 79,4 pm, xa hơn đỉnh đồi ở 52,9 pm, vì cái đuôi dài kéo trung bình ra ngoài.

Với 2p: $P = \frac{1}{24}x^4\mathrm{e}^{-x}$, nên $\langle x\rangle = \frac{1}{24} \times 5! = 5$, tức là 265 pm. Các trạng thái khác cũng tính như thế:

| Trạng thái | 1s | 2s | 2p | 3s | 3p | 3d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\langle r\rangle$, tính bằng $a_0$ | 1,5 | 6 | 5 | 13,5 | 12,5 | 10,5 |
| $\langle r\rangle$, pm | 79 | 318 | 265 | 714 | 661 | 556 |

Tất cả đều theo $\langle r\rangle = \frac{a_0}{2Z}\left[3n^2 - \ell(\ell + 1)\right]$. Chúng tôi đã thử công thức này cho sáu trạng thái, còn với các trạng thái khác thì chỉ kể lại.
:::

::: figure fig:hat-six-radial-distributions {fig=q1-05-six-radial-distributions width=1}
Phân bố xuyên tâm của sáu trạng thái, với ngọn đồi ngoài cùng (một vạch đứng trên trục) và khoảng cách trung bình (một hình tam giác). Ở mỗi mức, trạng thái s có trung bình ở xa nhất, và nó cũng là trạng thái có những ngọn đồi nhỏ ở sát hạt nhân.
:::

Hãy nhìn hàng số ấy lần nữa. Trong một mức, tính trung bình thì trạng thái s ở *xa hơn* trạng thái d, mà nó cũng đến *gần* hạt nhân *hơn*. Cả hai đều đúng. Electron s đi những chuyến dài và cũng hay về nhà.

::: example ex:hat-behind-the-limit (Nơi một quả bóng không thể đến)
Một quả bóng có năng lượng −13,6 eV phải quay lại ở chỗ mà riêng lực hút đã là −13,6 eV. Chỗ ấy ở $1{,}440/13{,}606 = 0{,}1058$ nm, tức là hai bán kính Bohr. Electron của 1s ở xa hơn thế thường xuyên đến đâu? Với $x = 2$ trong công thức của @ex:hat-inside-one-bohr, tỉ lệ ở ngoài là $\mathrm{e}^{-4}(1 + 4 + 8) = 0{,}238$.

Trong 100 lần thì 24 lần electron ở nơi mà quả bóng không đến được. Đó là cái đuôi ở trong tường của Chương 2, và nó không nhỏ. Với 2s là 19 %, còn với 3d là 5 %. (Giới hạn nằm ở $2n^2$ bán kính Bohr, nên lên mỗi mức thì nó lùi ra xa.)
:::

## Đơn vị của nghề này {#sec:hat-units}

Có hai con số cứ trở đi trở lại: độ dài $a_0$ và năng lượng 13,6 eV. Cả hoá học lượng tử được viết bằng những con số như thế, và từ chương sau, cuốn sách này cũng vậy.

::: definition def:hat-atomic-units (Đơn vị nguyên tử) {lean="none: một cách chọn đơn vị"}
Trong **đơn vị nguyên tử**, khối lượng của electron, điện tích của nó, $\hbar$ và $4\pi\varepsilon_0$ có giá trị 1. Đơn vị độ dài là *bohr*, $a_0$ = 52,918 pm. Đơn vị năng lượng là *hartree*, $E_\mathrm{h} = \hbar^2/m_\mathrm{e}a_0^2$ = 27,2114 eV = 2625,5 kJ/mol.
:::

Với các đơn vị này, @eq:hat-wave-equation không còn hằng số nào. Một nửa độ cong, lực hút $Z/r$, và thế là hết:
$$ -\tfrac12\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) - \frac Zr\psi = E\psi, \qquad E_n = -\frac{Z^2}{2n^2}\,E_\mathrm{h}. $$ {#eq:hat-atomic}

::: figure fig:hat-two-rulers {fig=q1-05-two-rulers width=1}
Hai cặp thước, một cho độ dài và một cho năng lượng. Đi lên hoặc đi xuống để đổi đơn vị.
:::

::: example ex:hat-change-units (Đổi theo cả hai chiều)
Một chương trình tính phân tử in ra độ dài liên kết 1,401 bohr. Tính bằng picômét, đó là $1{,}401 \times 52{,}918 = 74{,}1$ pm: liên kết của $\ce{H2}$. Nó in ra một chênh lệch năng lượng 0,1745 hartree. Đó là $0{,}1745 \times 27{,}2114 = 4{,}75$ eV, hay $0{,}1745 \times 2625{,}5 = 458$ kJ/mol: chừng bằng cái giá của liên kết này, khi chưa trừ phần dao động.

Theo chiều kia: một liên kết 154 pm có $154/52{,}918 = 2{,}91$ bohr. Sai số 4 kJ/mol của một nhà hoá học là 0,0015 hartree. Đó là một con số nhỏ, và chương trình phải đúng đến chữ số *thứ tư* sau dấu phẩy thì mới có ích.
:::

::: pitfall pit:hat-half-a-hartree (Nửa hartree)
Năng lượng của hydrogen là −0,5 hartree chứ không phải −1. Người ta chọn đơn vị sao cho *lực hút* ở một bohr là −1. Năng lượng chuyển động trong 1s là +0,5, năng lượng trung bình của lực hút là −1, và tổng là −0,5. Một đơn vị cũ hơn, rydberg, nhỏ bằng một nửa, 13,6 eV. Khi một con số lệch đúng gấp đôi hoặc đúng một nửa, hãy tìm ở đây trước.
:::

Các con số trong khung ấy là một ví dụ cho một quy tắc. Ở mọi trạng thái của hydrogen, trung bình của $1/r$ là $1/n^2$, tính bằng đơn vị nguyên tử. Vậy lực hút trung bình là $-1/n^2$, gấp đôi năng lượng toàn phần, và năng lượng chuyển động là $+1/2n^2$. Electron trả một nửa số mà lực hút cho. @exr:hat-half-rule nhờ bạn chứng tỏ điều này, còn vì sao thì Chương 1 đã kể.

::: check chk:hat-size
1. Hãy nhìn @fig:hat-check-share. Trong hai phần diện tích được tô, phần nào lớn hơn? Bạn gọi hai phần ấy là gì?
2. Tính trung bình thì electron ở xa hơn trong trạng thái nào, 3d hay 3s? Trạng thái nào thường xuyên có electron trong vòng 100 pm hơn?
3. Mật độ của 1s ở hạt nhân là $1/\pi a_0^3$. Vậy vì sao $P(0) = 0$?
4. Một hartree là bao nhiêu kJ/mol, và cần bao nhiêu hartree để lấy electron ra khỏi $\ce{He+}$?
:::

::: figure fig:hat-check-share {fig=q1-05-check-share width=0.8}
Dành cho câu hỏi thứ nhất. Phân bố xuyên tâm của 1s, cắt ở 53 pm.
:::
