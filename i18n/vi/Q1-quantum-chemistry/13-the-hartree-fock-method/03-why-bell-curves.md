---
title: Vì sao dùng đường cong hình chuông
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/03-why-bell-curves.md
source_hash: bb744b85
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong các công thức có những chữ cái chỉ diện tích: độ xen phủ, giá của chuyển động, lực hút, lực đẩy. Với một phân tử có hai hạt nhân, đó là các tích phân trên toàn không gian, và lực đẩy chạy qua chỗ của *hai* electron cùng một lúc, tất cả là sáu toạ độ. Với hàm $\mathrm{e}^{-\zeta r}$, những tích phân như thế rất nặng nhọc. Một mẹo có từ năm 1950 làm chúng ngắn lại. Học xong mục này, bạn tính được mỗi loại một tích phân bằng máy tính bỏ túi.

## Hai hình chuông làm thành một {#sec:scf-two-bells}

Đường cong hình chuông là $\mathrm{e}^{-gr^2}$. Bạn đã gặp nó dưới dạng đỉnh của một sắc kí đồ (@eq:are-gauss), và ở Chương 7 dưới dạng một phỏng đoán cho nguyên tử hydrogen. Làm hàm của một nguyên tử thì nó không tốt. Nhưng nó có một tính chất bù lại cho điều đó.

::: figure fig:scf-two-bells-make-one {fig=q1-13-two-bells-make-one width=1}
Hai hình chuông có tâm khác nhau và bề rộng khác nhau, và tích của chúng. Tích lại là một hình chuông. Nó hẹp hơn cả hai, đứng ở giữa chúng, và thấp hơn.
:::

::: derivation der:scf-product-of-bells (Tích của hai hình chuông) {lean="none: viết thành một bình phương đủ; một mệnh đề cho giai đoạn Lean của tập này"}
Lấy một hình chuông ở chỗ $A$ với số mũ $g$ và một hình chuông ở $B$ với số mũ $g'$, trên một đường thẳng. Tích có số mũ $-g(x-A)^2 - g'(x-B)^2$. Đây là một hàm bậc hai của $x$, với $-(g + g')$ đứng trước $x^2$. Vậy hãy viết nó thành một bình phương và một phần dư. Với
$$ p = g + g', \qquad P = \frac{gA + g'B}{p}, \qquad \mu = \frac{gg'}{p} $$ {#eq:scf-product-letters}
bạn kiểm tra được, bằng cách nhân ra, rằng
$$ g(x-A)^2 + g'(x-B)^2 = p(x-P)^2 + \mu(A-B)^2. $$ {#eq:scf-one-square}
Số hạng cuối không có $x$. Trong không gian, điều này cũng đúng với $y$ và $z$, và các bình phương cộng lại thành bình phương của khoảng cách. Vậy
$$ \mathrm{e}^{-gr_A^2}\,\mathrm{e}^{-g'r_B^2} = \mathrm{e}^{-\mu R^2}\,\mathrm{e}^{-pr_P^2}, $$ {#eq:scf-product}
trong đó $R$ là khoảng cách giữa hai tâm và $r_P$ là khoảng cách tính từ tâm mới.
:::

Nói bằng lời: số mũ mới là *tổng*, tâm mới là *trung bình* với các số mũ làm trọng số, và hằng số đứng trước giảm theo khoảng cách giữa hai tâm. Tâm mới nằm gần hình chuông hẹp hơn. Bạn đã biết kiểu trung bình này từ khối tâm của hai vật.

Vì sao điều này giúp được nhiều đến thế? Một tích phân có các hàm ở hai nguyên tử trở thành tích phân của *một* hàm ở một chỗ. Lực đẩy giữa hai tích, với các hàm nằm ở tối đa bốn nguyên tử, trở thành lực đẩy giữa hai hình chuông tròn. Và hai hình chuông tròn thì chỉ biết một khoảng cách. Hãy di chuyển chúng trong @fig:scf-move-the-bells và quan sát.

::: figure fig:scf-move-the-bells {fig=q1-13-move-the-bells width=1 interactive=move-the-bells}
Hai hình chuông và tích của chúng ở ba khoảng cách. Tích giữ nguyên bề rộng và mất dần chiều cao. Trên màn hình, bạn di chuyển các hình chuông, thay đổi số mũ của chúng, và đọc độ xen phủ.
:::

## Bốn loại tích phân {#sec:scf-four-kinds}

Có bốn loại, và mỗi loại hỏi một điều khác về cùng hai hình chuông ấy (@fig:scf-four-kinds-of-integrals).

::: figure fig:scf-four-kinds-of-integrals {fig=q1-13-four-kinds-of-integrals width=1}
Bốn loại. Xen phủ: hai hàm có chung nhau bao nhiêu? Chuyển động: chúng cong mạnh đến đâu? Lực hút: tích của chúng gần một hạt nhân đến đâu? Lực đẩy: hai tích gần nhau đến đâu?
:::

Trước hết hãy chuẩn hoá hình chuông. Tích phân của $\mathrm{e}^{-pr^2}$ trong không gian bằng ba tích phân giống nhau trên đường thẳng nhân với nhau, tức $(\pi/p)^{3/2}$. Bình phương của một hình chuông có $p = 2g$. Vậy hệ số $(2g/\pi)^{3/4}$ làm cho tích phân của bình phương bằng 1. Từ đây trở đi, cả hai hình chuông đều có hệ số này, và để các công thức được ngắn, cả hai có *cùng* số mũ $g$, nên $p = 2g$ và $\mu = g/2$.

**Xen phủ.** Tích là một hình chuông có hằng số $\mathrm{e}^{-\mu R^2}$ đứng trước, và phần còn lại cho 1:
$$ S = \mathrm{e}^{-\mu R^2}. $$ {#eq:scf-overlap}

**Chuyển động.** Ở Chương 7, động năng đến từ độ cong của hàm. Với một hình chuông, lấy đạo hàm hai lần thì lại được chính hình chuông ấy với một biểu thức bậc hai đứng trước, và tích phân là
$$ T = \mu\left(3 - 2\mu R^2\right)S. $$ {#eq:scf-kinetic}
Trên cùng một nguyên tử thì $R = 0$ và $T = 3\mu = \tfrac32 g$: hình chuông hẹp tốn nhiều hơn.

**Lực hút.** Bây giờ có một khó khăn mới: khoảng cách đến hạt nhân nằm ở mẫu số, dưới dạng $1/r$. Mẹo ở đây là viết cả $1/r$ thành một tổng các hình chuông.

::: derivation der:scf-pull (Lực hút lên một hình chuông) {lean="none: tích phân của một tích các hình chuông; dự định cho giai đoạn Lean"}
Diện tích dưới $\mathrm{e}^{-r^2u^2}$ từ $u = 0$ đến vô cùng là $\sqrt\pi/(2r)$, theo @eq:are-gauss. Vậy
$$ \frac1r = \frac{2}{\sqrt\pi}\int_0^\infty\mathrm{e}^{-r^2u^2}\,\mathrm{d}u. $$ {#eq:scf-one-over-r}
Hãy đọc $u^2$ như một số mũ. Với mỗi $u$, đây là một hình chuông đặt ở hạt nhân. Gọi $d$ là khoảng cách từ hạt nhân đến tâm của hình chuông $\mathrm{e}^{-pr_P^2}$ của ta. Theo @eq:scf-product, tích của hai hình chuông có hệ số $\mathrm{e}^{-pu^2d^2/(p+u^2)}$ và tích phân $(\pi/(p + u^2))^{3/2}$. Bây giờ đặt $t = u/\sqrt{p + u^2}$. Khi đó $t$ chạy từ 0 đến 1, $\mathrm{d}t = p\,\mathrm{d}u/(p + u^2)^{3/2}$, và
$$ \int\frac{\mathrm{e}^{-pr_P^2}}{r}\,\mathrm{d}\tau = \frac{2\pi}{p}\int_0^1\mathrm{e}^{-pd^2t^2}\,\mathrm{d}t. $$
:::

Một tích phân trên toàn không gian đã trở thành một diện tích trên đoạn từ 0 đến 1. Nó có tên riêng, vì mọi lực hút và mọi lực đẩy đều cần đến nó:
$$ F_0(t) = \int_0^1\mathrm{e}^{-tu^2}\,\mathrm{d}u. $$ {#eq:scf-f0}
Không có công thức nào ngắn hơn cho nó. Nhưng nó là một hàm trơn của một con số, và một bảng dùng được cho mọi phân tử (@fig:scf-function-of-the-error). Ở $t = 0$ nó bằng 1. Khi $t$ lớn, nó bằng $\tfrac12\sqrt{\pi/t}$, và lúc ấy công thức nói rằng một đám mây ở xa hút như một điểm.

::: figure fig:scf-function-of-the-error {fig=q1-13-function-of-the-error width=1}
Hàm duy nhất cần đến một bảng số. Nét liền: $F_0(t)$. Nét đứt: quy luật khi $t$ lớn. Các chấm là những giá trị mà chương này dùng. Nó có họ hàng với hàm sai số của thống kê.
:::

| $t$ | 0 | 0,25 | 0,5 | 1 | 1,5 | 2 | 3 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $F_0(t)$ | 1 | 0,9226 | 0,8556 | 0,7468 | 0,6634 | 0,5981 | 0,5043 | 0,4410 | 0,3616 | 0,3133 |

Với các hệ số của hình chuông, lực hút của một hạt nhân có số điện tích $Z$ là
$$ V = -2Z\sqrt{\frac p\pi}\;S\;F_0(pd^2). $$ {#eq:scf-pull}

**Lực đẩy.** Dùng mẹo ấy thêm một lần, cho khoảng cách giữa hai electron, ta được lực đẩy giữa một tích có $p$ và một tích có $p'$, với hai tâm cách nhau $d$:
$$ (ab|cd) = 2\sqrt{\frac q\pi}\;S_{ab}S_{cd}\;F_0(qd^2), \qquad q = \frac{pp'}{p + p'}. $$ {#eq:scf-push}

Francis Boys đề xuất các hàm này năm 1950, trong bài báo đầu tiên của một loạt bài về phép tính cho phân tử [@boys1950]. Ngày nay phần lớn các chương trình tính cho phân tử đều dùng chúng.

::: example ex:scf-one-of-each (Mỗi loại một tích phân)
*Hai hình chuông có $g$ = 0,5 đứng cách nhau 2 bohr, mỗi hình chuông ở trên một proton. Bốn tích phân giữa chúng là bao nhiêu?*

*Các chữ cái.* $p = 1$ và $\mu = 0{,}25$. Tâm của tích ở chính giữa, cách mỗi proton 1 bohr. Cho lực đẩy thì $q = \tfrac12$.

*Xen phủ.* $\mu R^2 = 0{,}25 \cdot 4 = 1$, và $S = \mathrm{e}^{-1} = 0{,}3679$.

*Chuyển động.* $T = 0{,}25 \cdot (3 - 2) \cdot 0{,}3679 = 0{,}0920$ $E_\mathrm{h}$. Trên cùng một nguyên tử, nó là 0,7500.

*Lực hút.* Với một trong hai proton, $pd^2 = 1$. Vậy $V = -2 \cdot 0{,}5642 \cdot 0{,}3679 \cdot 0{,}7468 = -0{,}3100$. Proton kia cũng ở xa như vậy và cho cùng một số. Hình chuông ở nguyên tử 1 nhận −1,1284 từ proton của chính nó, nơi $F_0(0) = 1$, và nhận $-1{,}1284 \cdot F_0(4) = -0{,}4977$ từ proton kia.

*Lực đẩy.* Hệ số $2\sqrt{q/\pi}$ là 0,7979, và đó là lực đẩy của hai electron trong cùng một hình chuông. Khi mỗi nguyên tử có một electron, $qd^2 = 2$ và $(11|22) = 0{,}7979 \cdot 0{,}5981 = 0{,}4772$. Với tích và chính nó, $(12|12) = 0{,}7979 \cdot 0{,}3679^2 = 0{,}1080$. Còn với tích và một trong hai hình chuông, $d$ = 1, nên $(11|12) = 0{,}7979 \cdot 0{,}3679 \cdot 0{,}8556 = 0{,}2511$.

*Kiểm tra.* Chúng tôi đã cộng chính các tích phân này trên một lưới điểm, và hai cách khớp nhau đến 0,0002 $E_\mathrm{h}$.
:::

Đó là *tất cả* các tích phân mà hydrogen với hai hình chuông cần đến. Bạn có thể tính xong phân tử ngay tại chỗ. Ở một hình chuông, $H_{11} = 0{,}7500 - 1{,}1284 - 0{,}4977 = -0{,}8761$, và giữa hai hình chuông, $H_{12} = 0{,}0920 - 2 \cdot 0{,}3100 = -0{,}5280$. Như ở Chương 11, orbital là tổng của cả hai, và năng lượng là −0,89 $E_\mathrm{h}$, kể cả lực đẩy giữa hai proton. Số này nằm *cao hơn* hai nguyên tử tách rời, ở −1. Phép tính thì đúng. Các hàm thì quá nghèo, và bạn làm được điều gì đó để sửa.

## Chưa phải hàm đúng {#sec:scf-not-the-right-function}

Hình chuông sai ở chỗ nào? Hãy nhìn hai đầu của nó (@fig:scf-why-not-the-right-function). Ở hạt nhân, hàm đúng của hydrogen có một đỉnh nhọn, còn hình chuông thì phẳng ở đó. Ở xa, hàm đúng giảm như $\mathrm{e}^{-r}$, còn hình chuông giảm nhanh hơn nhiều. Một hình chuông cho nguyên tử hydrogen −0,424 $E_\mathrm{h}$ thay vì −0,500, như bạn đã thấy ở Chương 7.

::: figure fig:scf-why-not-the-right-function {fig=q1-13-why-not-the-right-function width=1}
Hàm của nguyên tử hydrogen, hình chuông đơn tốt nhất, và một cách trộn cố định của ba hình chuông. Từ 0,3 bohr trở ra, hàm trộn đi theo hàm đúng. Còn đỉnh ở hạt nhân thì vẫn tròn.
:::

Câu trả lời là trộn. Hãy lấy một hình chuông hẹp cho phần trong, một hình chuông vừa, và một hình chuông rộng cho phần ngoài, cộng chúng với những trọng số *cố định*, rồi gọi tổng ấy là một hàm. Chỉ ba hình chuông đã cho nguyên tử hydrogen −0,495. Tích của hai tổng như thế là tổng của chín tích, và mỗi tích lại là một hình chuông. Vậy trộn các hình chuông thì tốn thêm phép tính, nhưng không cần ý tưởng nào mới. Đó là việc cho máy, và vì vậy bạn sẽ nhận một tấm thẻ in sẵn.

::: check chk:scf-bells
1. Một hình chuông có $g$ = 1,5 đứng ở 0, và một hình chuông có $g$ = 0,5 đứng ở 2 bohr (@fig:scf-check-product). Tâm của tích ở đâu, và số mũ của nó là bao nhiêu?
2. Hai hình chuông chuyển từ cách nhau 2 bohr sang cách nhau 4 bohr. Độ xen phủ trong @ex:scf-one-of-each giảm bao nhiêu lần?
3. Trong bốn loại tích phân, loại nào có thể âm?
4. Hãy tính lực đẩy của hai electron trong cùng một hình chuông có $g$ = 2. So với $g$ = 0,5. Tỉ số ấy nói gì với bạn về những đám mây hẹp?
:::

::: figure fig:scf-check-product {fig=q1-13-check-product width=0.95}
Cho câu hỏi 1 của @chk:scf-bells. Một hình chuông hẹp ở 0 và một hình chuông rộng ở 2 bohr. Có ba chỗ được đánh dấu. Chỗ nào là tâm của tích?
:::
