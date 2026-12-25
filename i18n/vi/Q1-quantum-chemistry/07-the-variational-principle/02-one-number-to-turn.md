---
title: Một con số để vặn
source: content/Q1-quantum-chemistry/07-the-variational-principle/02-one-number-to-turn.md
source_hash: 3db96d69
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái radio chỉ có một núm thì dễ dò đài. Bạn vặn cho đến khi tiếng nghe rõ nhất, và quá chỗ ấy thì tiếng lại xấu đi. Ta sẽ dựng một hàm thử có một cái núm. Khi ấy nguyên lí của mục trước cho bạn biết lúc nào nên dừng.

## Một hình chuông cho một nguyên tử {#sec:gue-bell}

Ta lấy nguyên tử hydrogen. Chương 5 đã có đáp án đúng của nó, −0,5 $E_\mathrm{h}$, và hàm đúng $\mathrm{e}^{-r/a_0}$. Hãy quên cả hai trong chốc lát. Ta chỉ biết rằng electron ở đâu đó gần hạt nhân, và không có chỗ nào đặc biệt. Vậy hãy đoán một hình chuông:
$$ \phi = \mathrm{e}^{-g r^2}, $$ {#eq:gue-bell}
với khoảng cách $r$ đến hạt nhân tính bằng bohr. Con số $g$ là cái núm. $g$ lớn làm hình chuông hẹp, $g$ nhỏ làm hình chuông rộng.

Vì sao lại là hình chuông? Đó là một phỏng đoán sai, và ta sẽ thấy nó sai ở đâu. Nhưng hai hình chuông nhân với nhau lại cho một hình chuông, và nhờ vậy các diện tích dễ tính. Chỉ vì lí do ấy mà gần như mọi chương trình cho phân tử đều dựng các hàm của mình từ hình chuông (Chương 13).

Hình chuông phải trả giá hai lần. Hình chuông hẹp thì dốc, nên tốn năng lượng chuyển động. Hình chuông rộng thì nằm xa hạt nhân, nên mất lực hút. Đó là hai khoản của Chương 1, và bây giờ ta tính được cả hai mà không phải đoán một thừa số nào.

::: derivation der:gue-one-gaussian (Hai khoản của một hình chuông)
Ta tính bằng hartree và bohr. Đám mây là một quả cầu, nên ta cộng theo từng lớp vỏ: lớp vỏ ở khoảng cách $r$ có thể tích $4\pi r^2\,\mathrm{d}r$ (Chương 5). Bình phương của hình chuông là $\mathrm{e}^{-ar^2}$ với $a = 2g$.

*Bước 1. Ba diện tích.* Ta cần $\mathrm{e}^{-ar^2}$ nhân với $r$, $r^2$ và $r^4$, từ 0 ra đến rất xa. Hãy lấy chúng từ các độ dốc, như F1 làm (@eq:are-ends).

- Độ dốc của $\mathrm{e}^{-ar^2}$ là $-2ar\,\mathrm{e}^{-ar^2}$. Đường cong giảm từ 1 xuống 0. Vậy diện tích có $r$ là $I_1 = 1/(2a)$.
- Diện tích có $r^0$ là nửa diện tích của cả hình chuông, $I_0 = \tfrac12\sqrt{\pi/a}$ (@eq:are-gauss).
- Đường cong $r\,\mathrm{e}^{-ar^2}$ bằng 0 ở cả hai đầu, nên độ dốc của nó có diện tích bằng 0: $I_0 - 2a I_2 = 0$, và $I_2 = I_0/(2a)$.
- Cũng như thế, $r^3\,\mathrm{e}^{-ar^2}$ cho $3I_2 - 2aI_4 = 0$, và $I_4 = 3I_2/(2a)$.

*Bước 2. Chuyển động.* Như trong @der:gue-slope-form, năng lượng chuyển động là một nửa diện tích dưới bình phương của độ dốc, bây giờ lấy trên các lớp vỏ. Độ dốc của hình chuông là $-2gr$ nhân với hình chuông. Vậy
$$ \frac{E_\mathrm{k}}{E_\mathrm{h}} = \frac12\cdot 4g^2\cdot\frac{I_4}{I_2} = 2g^2\cdot\frac{3}{4g} = \frac32\,g. $$

*Bước 3. Lực hút.* Năng lượng của lực hút là $-1/r$, lấy trung bình trên các lớp vỏ:
$$ \frac{E_\mathrm{p}}{E_\mathrm{h}} = -\frac{I_1}{I_2} = -\frac{1}{I_0} = -2\sqrt{\frac{2g}{\pi}}. $$

*Bước 4. Tổng* là
$$ \frac{E(g)}{E_\mathrm{h}} = \frac32\,g - 2\sqrt{\frac{2g}{\pi}}. $$ {#eq:gue-bell-energy}
:::

@fig:gue-width vẽ hai khoản và tổng của chúng. Khoản của chuyển động là một đường thẳng theo $g$. Phần lợi từ lực hút chỉ tăng theo căn bậc hai. Vì vậy khi $g$ nhỏ thì lực hút thắng, khi $g$ lớn thì chuyển động thắng, và ở giữa, tổng có một chỗ thấp nhất.

::: figure fig:gue-width {fig=q1-07-width-of-the-bell width=1 interactive=width-of-the-bell}
Hình chuông và hai khoản của nó. Ở trên: hình chuông với số mũ $g$ và hàm đúng. Ở dưới: năng lượng chuyển động, năng lượng của lực hút và tổng của chúng, theo $g$. Hãy vặn núm cho đến khi tổng thấp nhất.
:::

::: example ex:gue-one-bell (Hình chuông đơn tốt nhất cho hydrogen)
*Chỗ thấp nhất ở đâu?* Ở đó, độ dốc của @eq:gue-bell-energy bằng 0. Độ dốc của $2\sqrt{2g/\pi}$ là $\sqrt{2/(\pi g)}$. Vậy
$$ \frac32 = \sqrt{\frac{2}{\pi g}}, \qquad g = \frac{8}{9\pi} = \qty{0.283}{}. $$

*Năng lượng.* Chuyển động tốn $\tfrac32 g = 4/(3\pi) = 0{,}424$. Lực hút cho lại gấp đôi, $-8/(3\pi) = -0{,}849$. Tổng là
$$ \frac{E}{E_\mathrm{h}} = -\frac{4}{3\pi} = -\qty{0.4244}{}. $$

*Theo đơn vị của cái đèn*, đó là $-0{,}4244 \times 27{,}2114 = -11{,}55$ eV. Giá trị đúng là −13,61 eV. Hình chuông còn cách 2,06 eV, tức là 15 phần trăm.
:::

Có hai điều đáng nhìn lại. Thứ nhất, nguyên lí vẫn đúng: −0,4244 nằm cao hơn −0,5. Thứ hai, lực hút cho lại đúng gấp đôi cái giá của chuyển động. Bạn đã thấy tỉ số này ở Chương 1. Nó xuất hiện với mọi hàm thử của một nguyên tử mà *kích thước* đã được vặn cho tốt nhất, dù hình dạng có tệ đến đâu. Chương 10 nói vì sao.

## Hình chuông sai ở đâu? {#sec:gue-bell-wrong}

Sai số 15 phần trăm là lớn. Trong hoá học thì nó làm hỏng hết: 2 eV là 198 kJ/mol, khoảng một nửa một liên kết mạnh. @fig:gue-bell-for-atom cho thấy sai số ấy từ đâu ra.

::: figure fig:gue-bell-for-atom {fig=q1-07-bell-for-an-atom width=1}
Hình chuông tốt nhất và hàm đúng của hydrogen, cả hai đã chuẩn hoá. Bên trái: hai hàm, cắt qua hạt nhân. Hàm đúng có một đỉnh nhọn, còn hình chuông có đỉnh tròn. Bên phải: tỉ số của hai mật độ ở từng khoảng cách. Ở 2 bohr, hình chuông có quá nhiều; ở hạt nhân và ở rất xa, nó có quá ít.
:::

*Ở hạt nhân*, hàm đúng có một đỉnh nhọn. Lực hút ở đó sâu không đáy, và chỉ một đỉnh nhọn mới cân được với nó. Hình chuông thì tròn, và mật độ của nó ở hạt nhân chỉ bằng một phần tư mật độ đúng.

*Ở rất xa*, mật độ đúng giảm đi cùng một số lần sau mỗi bohr. Hình chuông thì giảm mỗi lúc một nhanh. Ở 4 bohr, nó có 8 phần trăm mật độ đúng, và ở 6 bohr thì gần như không còn gì.

*Ở giữa*, hình chuông phải nhét vào đây những gì nó đã bỏ sót ở hai đầu. Vì vậy ở 2 bohr nó thừa một phần ba.

Vặn núm thế nào cũng không chữa được chỗ này. Hình chuông có bề rộng khác thì vẫn là hình chuông. Cái núm tìm ra thành viên tốt nhất của họ, và trong họ không có thành viên nào có đỉnh nhọn.

Nếu trong họ có đúng thành viên cần tìm thì sao? Hãy thử $\phi = \mathrm{e}^{-\zeta r}$, với cái núm $\zeta$ (chữ zeta của tiếng Hi Lạp).

::: example ex:gue-right-family (Một họ hàm có đáp án đúng ở trong)
*Các diện tích* trên các lớp vỏ là $\int r\,\mathrm{e}^{-br}\,\mathrm{d}r = 1/b^2$ và $\int r^2\,\mathrm{e}^{-br}\,\mathrm{d}r = 2/b^3$, ở đây với $b = 2\zeta$. Bạn lấy chúng từ các độ dốc như lúc trước.

*Chuyển động.* Độ dốc của $\phi$ là $-\zeta\phi$, nên khoản này là $\tfrac12\zeta^2$.

*Lực hút.* Nó là $-\frac{1/b^2}{2/b^3} = -\frac{b}{2} = -\zeta$.

*Tổng* là $E/E_\mathrm{h} = \tfrac12\zeta^2 - \zeta$. Độ dốc của tổng là $\zeta - 1$. Vậy chỗ thấp nhất là $\zeta = 1$, và năng lượng ở đó là −0,5.
:::

Đây là hàm đúng và năng lượng đúng. Phương pháp không hề biết rằng họ này là họ tốt. Nó tìm ra thành viên tốt nhất, và thành viên tốt nhất chính là sự thật. Vậy quy tắc là: phương pháp tốt bằng họ hàm, và không bao giờ tốt hơn. Ta còn cần họ này ở Chương 8, khi một nguyên tử helium vặn cái núm.

Cách làm lúc nào cũng như nhau, và viết vừa trên một tấm thẻ.

::: algorithm alg:gue-one-knob (Một phỏng đoán có một con số để vặn)
1. Chọn một hàm có một con số ở trong. Kiểm tra xem nó có theo các quy tắc không: không có chỗ nhảy, bằng 0 ở nơi phải bằng 0, và diện tích dưới bình phương của nó là hữu hạn.
2. Tính năng lượng trung bình thành một công thức có con số ấy.
3. Lấy độ dốc, cho nó bằng 0, rồi giải ra con số.
4. Nhìn đường cong: đó có phải là chỗ thấp nhất, chứ không phải đỉnh không?
5. Thay con số vào. Năng lượng nhận được là một giới hạn trên: năng lượng thấp nhất đúng bằng nó hoặc thấp hơn.
:::

## Nhiều hình chuông hơn {#sec:gue-more-bells}

Một hình chuông không có đỉnh nhọn. Vài hình chuông có làm ra được không? Hãy đặt một hình chuông hẹp lên một hình chuông rộng, rồi một cái hẹp hơn nữa lên trên, như các tầng của một cái bánh. Mỗi hình chuông có bề rộng riêng và độ cao riêng, và tất cả những con số ấy đều là núm. Một máy tính đã vặn chúng cho ta. Chương trình nằm cùng chỗ với số liệu của cuốn này.

| Số hình chuông | Các số mũ $g$ | Năng lượng, $E_\mathrm{h}$ | Còn cao hơn, eV | Mật độ ở hạt nhân, so với mật độ đúng |
| --- | --- | --- | --- | --- |
| 1 | 0,283 | −0,42441 | 2,057 | 0,24 |
| 2 | 0,202; 1,333 | −0,48581 | 0,386 | 0,55 |
| 3 | 0,151; 0,681; 4,500 | −0,49698 | 0,082 | 0,74 |
| 4 | 0,122; 0,445; 1,962; 13,01 | −0,49928 | 0,020 | 0,84 |

::: figure fig:gue-three-ways {fig=q1-07-three-ways-for-one-atom width=1}
Hydrogen từ một, hai, ba và bốn hình chuông. Bên trái: các hàm ở gần hạt nhân, hàm đúng vẽ bằng nét đứt. Bên phải: các năng lượng đi xuống gần vạch −0,5 hartree và không bao giờ vượt qua vạch.
:::

Mỗi hình chuông mới lấy đi khoảng bốn phần năm sai số còn lại. Với bốn hình chuông, năng lượng chỉ còn cách 0,02 eV. Trong @fig:gue-three-ways, hàm cũng bò dần lên phía đỉnh nhọn, nhưng nó thong thả. Cột cuối của bảng chậm hơn năng lượng nhiều, và ta sẽ trở lại chuyện này ở @sec:gue-what-energy-hides.

Nhưng hãy xem máy tính đã phải làm gì. Với bốn hình chuông, nó vặn bảy cái núm cùng một lúc: bốn bề rộng và ba tỉ số của các độ cao. Các bề rộng khó vặn, vì chúng nằm trong số mũ. Các độ cao thì dễ, và bạn sẽ thấy rằng chúng chẳng cần vặn chút nào. Với chúng có một cách làm trực tiếp.

::: check chk:gue-knob
1. Có người dùng một hình chuông với $g$ = 1 cho hydrogen. Hãy tính cả hai khoản và tổng. Khoản nào trong hai khoản quá lớn?
2. @fig:gue-too-narrow có hai khoản cho ba hình chuông. Hình chuông nào quá hẹp, hình nào quá rộng, và hình nào tốt nhất? Không cần xem tổng, bạn thấy điều đó bằng cách nào?
3. Lấy $\phi = \mathrm{e}^{-\zeta r}$ với $\zeta$ = 1,1. Năng lượng cao hơn mức đúng bao nhiêu phần trăm? So với 10 phần trăm của $\zeta$ thì sao?
4. Một người bạn tìm được một họ hàm mà thành viên tốt nhất cho hydrogen có năng lượng −0,5000 $E_\mathrm{h}$. Bạn ấy nói được gì về thành viên này?
:::

::: figure fig:gue-too-narrow {fig=q1-07-check-too-narrow width=1}
Cho câu 2 của phần tự kiểm tra. Năng lượng chuyển động và năng lượng của lực hút cho ba hình chuông quanh một proton. Các thanh của mỗi hình chuông đứng cạnh nhau, và tổng được để trống.
:::
