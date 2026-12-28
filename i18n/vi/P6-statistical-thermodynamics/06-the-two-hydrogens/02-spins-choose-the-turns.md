---
title: Spin chọn cách quay
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/02-spins-choose-the-turns.md
source_hash: 2c0fd8aa
translator: agent:vi-2026-12
reviewed_by: ""
---

Phân tử hydrogen có hai electron và hai proton. Hai electron làm nên liên kết. Đến đây, phần lớn sách vở quên luôn hai proton, vì chúng chỉ ngồi ở hai đầu. Nhưng proton là hạt có spin, cũng như electron, và thiên nhiên có một quy tắc cho các hạt giống nhau.

## Tráo tức là quay {#sec:oph-exchange}

Với hai electron, quy tắc ấy là @law:spi-antisymmetry: tráo chúng, thì cả hàm đổi dấu. Proton cũng có spin một phần hai, và theo cùng quy tắc đó. Làm sao tráo hai proton của một phân tử? Không cần dao kéo gì cả. Bạn chỉ việc quay phân tử nửa vòng (@fig:oph-exchange).

::: figure fig:oph-exchange {fig=p6-06-exchange-is-a-half-turn width=1}
Hai proton với hai spin khác nhau. Trái: lúc đầu. Ở giữa, phân tử đã quay nửa vòng, và spin nào đi theo proton nấy. Phải: hai spin cũng được tráo, và bây giờ hai proton đã đổi chỗ cho nhau về mọi mặt.
:::

Hình vẽ còn một bước thứ hai. Nửa vòng quay tráo hai *chỗ*. Các spin ngồi trên proton và đi theo proton. Vậy hàm của phân tử có hai phần chịu ảnh hưởng của phép tráo: phần cho chuyển động quay, và phần cho hai spin. *Tích hai dấu của chúng phải là dấu trừ.*

(Các electron và dao động cũng có phần của mình. Trong hydrogen, hai phần ấy giữ nguyên dấu, nên ta để chúng ra ngoài.)

Chuyển động quay thì làm gì? Ở Q1, bạn đã thấy các hàm của một phân tử quay. Hàm của $J = 0$ như nhau theo mọi hướng. Các hàm của $J = 1$ mang dấu cộng ở một phía và dấu trừ ở phía kia. Quay chúng nửa vòng, thì dấu cộng đứng vào chỗ của dấu trừ. Các hàm của $J = 2$ có cùng một dấu ở hai phía đối nhau, và nửa vòng quay chẳng thay đổi gì (@fig:oph-signs). Cứ thế mà đi tiếp. *$J$ chẵn thì giữ nguyên dấu, $J$ lẻ thì đổi dấu.*

::: figure fig:oph-signs {fig=p6-06-sign-of-even-and-odd width=1 interactive=sign-of-even-and-odd}
Mỗi giá trị $J$ = 0, 1 và 2 một hàm, trước và sau nửa vòng quay. Màu xanh lam với đường liền là dấu cộng, màu đỏ với đường gạch là dấu trừ. Trong hình động, bạn tự tay quay.
:::

## Bốn trạng thái của hai spin {#sec:oph-four-spins}

Bây giờ đến các spin. Hai mũi tên có thể đứng theo bốn cách: ↑↑, ↓↓, ↑↓ và ↓↑. Q1 đã làm từ đó ra bốn hàm. Khi tráo hai spin, ba hàm giữ nguyên dấu và một hàm đổi dấu (@def:spi-singlet-triplet). Trong ba hàm kia, hai spin đi cùng nhau. Trong hàm còn lại, chúng triệt tiêu nhau.

::: figure fig:oph-four-spins {fig=p6-06-four-states-of-two-spins width=1}
Bốn trạng thái của hai proton. Ba trạng thái giữ nguyên dấu, một trạng thái đổi dấu. Dấu ở cuối mỗi dòng là điều mà phép tráo gây ra.
:::

Phần nào đi với phần nào? Tích phải là dấu trừ.

- *Một* trạng thái spin kia đem đến dấu trừ. Vậy chuyển động quay phải giữ nguyên dấu, và chỉ có $J$ = 0, 2, 4, ... được phép.
- *Ba* trạng thái spin còn lại đem đến dấu cộng. Vậy chuyển động quay phải đem đến dấu trừ, và chỉ có $J$ = 1, 3, 5, ... được phép.

@fig:oph-puzzle vẽ điều này thành trò chơi ghép hình. Có bốn mảnh, mà chỉ hai cặp ghép vừa.

::: figure fig:oph-puzzle {fig=p6-06-puzzle-of-signs width=1}
Dấu của chuyển động quay nhân với dấu của spin phải ra dấu trừ. Trong bốn cặp, hai cặp ghép vừa, còn hai cặp kia không có trong thiên nhiên.
:::

Mỗi cặp trong hai cặp ấy có một cái tên. Trong bài báo năm 1948, "ortho" là loại hay gặp hơn trong chất khí ấm.

::: definition def:oph-ortho-para (Ortho và para) {lean="none: hai cái tên, không có gì để chứng minh"}
**Hydrogen ortho và hydrogen para** là hai loại phân tử $\ce{H2}$. Trong hydrogen *para*, hai spin triệt tiêu nhau, và $J$ chẵn. Trong hydrogen *ortho*, hai spin đi cùng nhau, và $J$ lẻ. Hai loại như thế của một phân tử, cùng nguyên tử mà khác spin hạt nhân, gọi là **đồng phân spin hạt nhân**.
:::

## Hai cái thang và không có cầu {#sec:oph-two-ladders}

Hãy vẽ lại các mức, nhưng lần này thành hai cột (@fig:oph-ladders). Phân tử para có thể đi từ $J = 0$ lên 2 rồi lên 4. Phân tử ortho có thể đi từ 1 lên 3. Muốn bước từ 0 lên 1, một proton phải lật spin của mình đúng vào lúc ấy. Va chạm không làm được việc này. Nó xô đẩy phân tử, chứ không đụng đến những nam châm tí hon ở bên trong.

::: figure fig:oph-ladders {fig=p6-06-two-ladders-no-bridge width=1}
Hai cái thang của hydrogen. Mỗi vạch ngắn là một trạng thái, có đếm cả spin. Các mũi tên là những bậc mà va chạm làm được. Giữa hai thang không có bậc nào như thế.
:::

Đó là bậc bị thiếu ở @sec:oph-cold-gas. Mức $J = 1$ vẫn có đấy, và ánh sáng tìm thấy phân tử ở mức ấy. Nhưng phân tử para không lên được đến đó, và phân tử ortho không rời được mức ấy để xuống.

Bây giờ mỗi mức có bao nhiêu trạng thái? Hãy nhân $2J+1$ trạng thái của chuyển động quay với số trạng thái của spin, một cho mức chẵn và ba cho mức lẻ (@fig:oph-chairs).

::: figure fig:oph-chairs {fig=p6-06-weights-as-chairs width=1}
Các trạng thái của bốn mức đầu, có kể cả spin: $1\times1$, $3\times3$, $5\times1$ và $7\times3$. Thành ra 1, 9, 5 và 21.
:::

::: law law:oph-weights (Trọng số của hạt nhân) {lean="none: dấu của phép tráo là một định luật của thiên nhiên; bốn trạng thái spin được đếm trong bài"}
Trong hydrogen, mỗi trạng thái quay có $J$ chẵn đi với một trạng thái spin, và mỗi trạng thái quay có $J$ lẻ đi với ba:
$$ q = \sum_{J\text{ chẵn}}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T} + 3\sum_{J\text{ lẻ}}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}. $$ {#eq:oph-full-sum}
Từ đây ta viết $q_\mathrm{even}$ cho tổng chẵn và $q_\mathrm{odd}$ cho tổng lẻ.
:::

Ở đây, các spin không có năng lượng riêng. Các nam châm ấy yếu đến mức ↑↑ và ↑↓ có năng lượng như nhau. *Chúng tác động qua cái dấu, và chỉ qua cái dấu thôi.* Vậy mà chúng quyết định phân tử được quay thế nào.

::: check chk:oph-which-j
Một phân tử hydrogen có hai spin ngược nhau, tức là một singlet. Nó có được quay với $J = 3$ không? Với $J = 4$ thì sao? Còn phân tử HD, một proton và một deuteron (đơteron), có được quay với $J = 3$ không? @fig:oph-check-j vẽ ba trường hợp này.
:::

::: figure fig:oph-check-j {fig=p6-06-check-which-j width=1}
Ba phân tử, mỗi phân tử với một cách quay mà ai đó đòi hỏi.
:::
