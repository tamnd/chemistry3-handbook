---
title: Một tấm thẻ đầy số
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/04-a-card-of-numbers.md
source_hash: 04e9243c
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều người gặp đề tài này dưới dạng một trang đầy những tổng theo bốn chỉ số, và gấp sách lại. Vậy hãy đếm trước đã. Một phân tử có hai hàm cần bao nhiêu con số khác nhau cho tất cả các lực đẩy của nó? Câu trả lời là sáu, và chúng nằm vừa trên một tấm thẻ.

## Ba hình chuông cho mỗi hàm {#sec:scf-three-bells}

::: definition def:scf-basis-set (Bộ hàm cơ sở) {concept=basis-set lean="none: một từ để gọi một danh sách các hàm"}
Các hàm cố định mà mọi orbital của một phép tính được trộn ra từ đó là **bộ hàm cơ sở** của phép tính ấy.
:::

Bộ của chúng ta thuộc loại nhỏ nhất. Mỗi nguyên tử được một hàm, và mỗi hàm là một cách trộn ba hình chuông để bắt chước $\mathrm{e}^{-\zeta r}$. Các trọng số lấy từ một phép khớp, làm một lần cho $\zeta = 1$. John Pople là người đầu tiên đề xuất phương pháp của họ bộ hàm này, và bộ có ba hình chuông mang tên STO-3G [@wikipediastong2026].

| Hình chuông | Số mũ khi $\zeta$ = 1 | Trọng số |
| --- | --- | --- |
| hẹp | 2,22766 | 0,154329 |
| vừa | 0,405771 | 0,535328 |
| rộng | 0,109818 | 0,444635 |

Còn với một $\zeta$ khác? Làm cho hàm hẹp đi $\zeta$ lần thì mỗi hình chuông cũng hẹp đi bấy nhiêu lần. Vậy mỗi số mũ được nhân với $\zeta^2$, còn các trọng số giữ nguyên. Một phép khớp dùng được cho mọi nguyên tử.

Trong phân tử, $\zeta$ tốt nhất lớn hơn một chút so với trong nguyên tử riêng lẻ, vì liên kết kéo đám mây co lại. Với hydrogen trong phân tử, người ta lấy $\zeta$ = 1,24 thay cho 1. Với helium của ta, chúng tôi lấy 1,6875 của Chương 8, cũng nhân với 1,24, được 2,0925. Hãy nhớ lựa chọn này. Đó là một trong hai chỗ mà chúng tôi chọn một con số và đã có thể chọn số khác. Lựa chọn này không phải do chúng tôi nghĩ ra. Ion này, với hai con số này và ba hình chuông cho mỗi hàm, là ví dụ giải sẵn nổi tiếng trong giáo trình *Modern Quantum Chemistry* của Attila Szabo và Neil Ostlund. Chúng tôi không mở cuốn sách ấy, và đã tính lại từ đầu mọi con số của ví dụ.

## Mười sáu lực đẩy, sáu con số {#sec:scf-six-numbers}

Hãy đánh số các hàm: hàm 1 ở helium và hàm 2 ở hydrogen. Một lực đẩy cần bốn chỗ, $(\mu\nu|\lambda\sigma)$, và mỗi chỗ có thể là 1 hoặc 2. Như vậy có $2^4 = 16$ tích phân. Nhưng nhiều tích phân trong số đó chỉ là một, mang tên khác nhau.

- $\phi_1\phi_2$ cũng là tích $\phi_2\phi_1$. Bạn được đổi chỗ hai chữ đứng trước vạch, hoặc hai chữ đứng sau vạch.
- Lực đẩy của đám mây A lên đám mây B cũng là lực đẩy của B lên A. Bạn được đổi chỗ hai bên của vạch.

::: figure fig:scf-symmetry-of-indices {fig=q1-13-symmetry-of-indices width=1}
Ba phép đổi chỗ không làm thay đổi gì: bên trong cặp trái, bên trong cặp phải, và đổi cả hai cặp cho nhau. Vì vậy tích phân $(12|11)$ có bốn tên.
:::

Với hai hàm thì có ba đám mây khác nhau: 11, 22 và 12. Số lực đẩy là số cặp tạo từ ba đám mây ấy, kể cả mỗi đám mây ghép với chính nó: $3 + 2 + 1 = 6$ (@fig:scf-six-numbers).

::: figure fig:scf-six-numbers {fig=q1-13-six-numbers-for-heh width=1}
Tất cả mười sáu lực đẩy của $\ce{HeH+}$ trong một ô vuông bốn nhân bốn. Hàng là đám mây của electron 1, cột là đám mây của electron 2. Màu giống nhau là số bằng nhau, và có sáu màu.
:::

Sáu số này là gì, nói bằng lời? $(11|11)$ và $(22|22)$ là hai electron trong cùng một hàm. $(11|22)$ là mỗi nguyên tử một electron. $(12|12)$ là đám mây ở giữa hai nguyên tử với chính nó, còn $(11|12)$ và $(22|12)$ là đám mây ở giữa ấy với một trong hai nguyên tử. Trong @ex:scf-one-of-each, bạn đã tính mỗi loại một số.

::: remark rem:scf-two-orders (Hai cách viết một lực đẩy)
Trong tập này, hai chữ trước vạch thuộc về electron 1, còn hai chữ sau vạch thuộc về electron 2. Đó là thứ tự của các nhà hoá học. Các nhà vật lí viết $\langle ac|bd\rangle$, trong đó hai *hàm của vế trái* đứng trước. Cùng một con số là $(ab|cd)$ trong sách này và $\langle ac|bd\rangle$ trong sách kia. Hãy nhìn xem cuốn sách dùng loại ngoặc nào trước khi chép một công thức.
:::

## Tấm thẻ {#sec:scf-the-card}

Đây là tấm thẻ cho phân tử của ta. Khoảng cách là 1,4632 bohr, tức 77,4 pm. Sau mỗi lực đẩy là $3^4 = 81$ tích phân trên bốn hình chuông đơn, tích phân nào cũng thuộc loại bạn đã tính bằng tay. Một chương trình đã cộng chúng lại.

::: figure fig:scf-card-of-heh {fig=q1-13-card-of-heh width=1}
Tấm thẻ của $\ce{HeH+}$. Hàm 1 ở helium, với $\zeta$ = 2,0925. Hàm 2 ở hydrogen, với $\zeta$ = 1,24. Mọi năng lượng tính bằng $E_\mathrm{h}$.
:::

Ma trận đầu tiên có năng lượng của một electron với hai hạt nhân và không có ai khác. Nó là tổng của ba loại đầu.

::: example ex:scf-heh-first-matrix (Ma trận đầu tiên)
*$H_{11}$, $H_{12}$ và $H_{22}$ của tấm thẻ từ đâu ra?*

*Ở helium.* Chuyển động tốn 2,1643 $E_\mathrm{h}$. Lực hút của hạt nhân tại chỗ, với số điện tích 2, cho −4,1398, và lực hút của proton cho −0,6772.
$$ H_{11} = \qty{2.1643}{} - \qty{4.1398}{} - \qty{0.6772}{} = -\qty{2.6527}{} $$

*Giữa hai nguyên tử.* Chuyển động là 0,1670, và các lực hút là −1,1029 từ helium và −0,4113 từ proton.
$$ H_{12} = \qty{0.1670}{} - \qty{1.1029}{} - \qty{0.4113}{} = -\qty{1.3472}{} $$

*Ở hydrogen.*
$$ H_{22} = \qty{0.7600}{} - \qty{1.2266}{} - \qty{1.2652}{} = -\qty{1.7318}{} $$

*Kiểm tra.* Dòng cuối có một điều bất ngờ. Lực hút của hạt nhân helium lên một electron ở *hydrogen*, −1,2652, lớn hơn lực hút của chính proton tại đó, −1,2266. Helium ở xa hơn, nhưng có điện tích gấp đôi. Vậy ngay cả khi chỉ có một electron, nó cũng nằm thấp hơn ở phía helium: $H_{11}$ là số thấp nhất trong ba số.
:::

Tấm thẻ của $\ce{H2}$ ngắn hơn. Hai nguyên tử giống nhau, nên 1 và 2 cũng đổi chỗ được cho nhau, và sáu lực đẩy còn bốn (@fig:scf-card-of-h2).

::: figure fig:scf-card-of-h2 {fig=q1-13-card-of-h2 width=1}
Tấm thẻ của $\ce{H2}$ ở 1,4 bohr, tức 74,1 pm. Cả hai hàm có $\zeta$ = 1,24. Mọi năng lượng tính bằng $E_\mathrm{h}$.
:::

Khi nhận một tấm thẻ từ người khác, có một thói quen tốt là nhìn kĩ nó trước khi dùng. Độ xen phủ phải nằm giữa 0 và 1. Với các hàm của ta, cả sáu lực đẩy đều dương. $(12|12)$ nhỏ hơn $(11|22)$, vì đám mây ở giữa hai nguyên tử chứa ít hơn. Và hàm càng hẹp thì lực đẩy trên cùng một nguyên tử càng lớn: ở đây là 1,3072 ở helium và 0,7746 ở hydrogen, theo đúng tỉ số của hai $\zeta$. Một chỗ chép sai mà vi phạm một trong các quy tắc này thì lộ ra ngay.

::: check chk:scf-card
1. Hãy dùng @fig:scf-check-card. $(21|22)$ là số nào? $(22|11)$ là số nào? $(21|12)$ là số nào?
2. Trong mười sáu tích phân, có bao nhiêu tích phân bằng $(11|12)$?
3. Bạn làm cho cả hai hàm của $\ce{H2}$ hẹp đi 2 lần, và khoảng cách cũng ngắn đi bấy nhiêu lần. Điều gì xảy ra với $S$? Điều gì xảy ra với $(11|11)$?
4. Một phân tử có ba hàm. Có bao nhiêu tích $\phi_\mu\phi_\nu$ khác nhau, và bao nhiêu lực đẩy khác nhau?
:::

::: figure fig:scf-check-card {fig=q1-13-check-card width=0.95}
Cho câu hỏi 1 của @chk:scf-card. Sáu lực đẩy của $\ce{HeH+}$, mỗi số chỉ ghi một dạng tên.
:::
