---
title: Những hiệu số chung một sàn
source: content/P5-molecular-spectroscopy/05-shake-and-spin-together/02-differences-that-share-a-floor.md
source_hash: 8234a17b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có mười chín vạch và ba con số chưa biết: điểm giữa, $\tilde B_0$ và $\tilde B_1$. Ta có thể ném tất cả vào một phép làm khớp lớn. Nhưng có một cách khéo hơn. Hãy lấy hai vạch mà mũi tên của chúng có chung một đầu. Khi ấy một trong hai cái thang rơi ra khỏi phép tính.

## Hai mũi tên tới một trần nhà {#sec:hcl-one-ceiling}

Hãy nhìn R(0) và P(2). Phân tử thứ nhất đi từ $J$ = 0 lên $J$ = 1. Phân tử thứ hai đi từ $J$ = 2 xuống $J$ = 1. Cả hai kết thúc trên *cùng một* thanh ngang trên (@fig:hcl-ceiling).

::: figure fig:hcl-ceiling {fig=p5-05-pairs-with-one-ceiling width=1}
Hai mũi tên tới một thanh ngang trên. Độ dài của hai mũi tên khác nhau chỉ vì chúng xuất phát từ hai độ cao khác nhau. Hiệu của chúng là khoảng cách giữa hai thanh ngang của cái thang dưới.
:::

Hãy nghĩ đến hai người leo lên cùng một mái nhà, một người từ mặt đất và một người từ một bậc thềm cao hơn một chút. Mái nhà cao bao nhiêu cũng được. Hiệu hai quãng đường của họ là độ cao của bậc thềm.

Vậy hiệu của hai vạch không biết gì về cái thang trên, cũng không biết gì về điểm giữa của dải. Đó là một mẩu của cái thang *dưới*. Nói chung, R($J-1$) và P($J+1$) đều kết thúc ở $J$.

::: law law:hcl-same-upper (Hai vạch có cùng trạng thái trên) {evidence=lab:hcl-one-hundred-twenty-seven lean="none: cách suy ra là một bài tập của chương này"}
Với một phân tử cứng,
$$ \tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1) = 4\tilde B_0\,(J + \tfrac12), \qquad J = 1, 2, 3, \ldots $$ {#eq:hcl-lower-ladder}
Hiệu này chỉ thuộc về trạng thái $v$ = 0 và không thuộc về gì khác.
:::

::: example ex:hcl-lower-ladder (Cái thang dưới từ hai vạch)
R(0) đứng ở 2906,25 và P(2) ở 2843,63 cm⁻¹ [@plyler1960]. $\tilde B_0$ lớn bao nhiêu?

Trước hết là ước đoán. Các răng của dải cách nhau khoảng 20, và đó là $2\tilde B$. Vậy hằng số gần bằng 10.

Phép tính. Cả hai vạch kết thúc ở $J$ = 1, nên thừa số là $4 \times 1{,}5 = 6$:
$$ \tilde B_0 = \frac{\qty{2906.25}{} - \qty{2843.63}{}}{6} = \frac{\qty{62.62}{}}{6} = \qty{10.437}{}\ \mathrm{cm^{-1}}. $$

*Điều này nghĩa là:* hai vạch là đủ để biết trạng thái dưới quay ra sao, và bạn không cần biết điểm giữa ở đâu. Thừa số 6 là độ cao của thanh ngang $J$ = 2, vì $J(J+1)$ bằng 6 ở đó và bằng 0 ở mặt đất. Dùng mọi vạch và cả độ dãn thì hằng số là 10,441.
:::

## Hai mũi tên từ một sàn nhà {#sec:hcl-one-floor}

Bây giờ hãy lật ngược lại. R(1) và P(1) đều xuất phát từ $J$ = 1. Một mũi tên lên $J$ = 2, mũi tên kia xuống $J$ = 0. Cái còn lại trong hiệu là một mẩu của cái thang *trên* (@fig:hcl-floor).

::: figure fig:hcl-floor {fig=p5-05-pairs-with-one-floor width=1}
Hai mũi tên từ một thanh ngang dưới. Hiệu của chúng là khoảng cách giữa hai thanh ngang của cái thang trên.
:::

::: law law:hcl-same-lower (Hai vạch có cùng trạng thái dưới) {evidence=lab:hcl-one-hundred-twenty-seven lean="none: cách suy ra là một bài tập của chương này"}
Với một phân tử cứng,
$$ \tilde\nu_\mathrm{R}(J) - \tilde\nu_\mathrm{P}(J) = 4\tilde B_1\,(J + \tfrac12), \qquad J = 1, 2, 3, \ldots $$ {#eq:hcl-upper-ladder}
Hiệu này chỉ thuộc về trạng thái $v$ = 1 và không thuộc về gì khác.
:::

::: example ex:hcl-upper-ladder (Cái thang trên từ hai vạch)
R(1) đứng ở 2925,91 và P(1) ở 2865,10 cm⁻¹ [@plyler1960]. $\tilde B_1$ lớn bao nhiêu?

Trước hết là ước đoán. Ở trạng thái trên, liên kết dài hơn một chút. Vậy hằng số phải *nhỏ hơn* 10,437 một chút.

Phép tính:
$$ \tilde B_1 = \frac{\qty{2925.91}{} - \qty{2865.10}{}}{6} = \frac{\qty{60.81}{}}{6} = \qty{10.135}{}\ \mathrm{cm^{-1}}. $$

*Điều này nghĩa là:* hằng số nhỏ đi 3 phần trăm. Vậy moment quán tính lớn thêm 3 phần trăm, và liên kết dài thêm một phần trăm rưỡi. Bạn vừa đo được một liên kết dài ra bao nhiêu khi nó dao động thêm một bậc.
:::

Bạn phân biệt được hai quy tắc bằng một câu hỏi: *hai mũi tên có chung đầu nào?* Cái chúng có chung thì rơi ra. Cái chúng không có chung là cái bạn thấy. Hai mũi tên chung trần nhà thì bạn thấy sàn nhà. Chung sàn nhà thì bạn thấy trần nhà.

## Mọi cặp cùng lúc {#sec:hcl-all-pairs}

Một cặp dùng hai vạch và bỏ mặc mười bảy vạch kia. Hãy lấy mọi cặp. Định luật thứ nhất cho chín hiệu số, định luật thứ hai cho tám. Hãy vẽ chúng theo $J + \tfrac12$. Theo hai định luật, mỗi nhóm phải nằm trên một đường thẳng đi qua điểm 0, và độ dốc của nó bằng bốn lần hằng số (@fig:hcl-straight).

::: figure fig:hcl-straight {fig=p5-05-differences-on-a-line width=1}
Các hiệu số đo được của H³⁵Cl. Các điểm đặc thuộc về cái thang dưới, các điểm rỗng thuộc về cái thang trên. Hai đường thẳng có độ dốc $4\tilde B_0$ và $4\tilde B_1$. Mọi điểm đều lấy từ các vạch của năm 1960 [@plyler1960].
:::

Hai đường thẳng, hai độ dốc. Đường của cái thang dưới dốc hơn. Một bức hình như thế này là một phép thử nghiêm khắc. Nếu một vạch mang con số sai, điểm của nó nhảy ra xa 20 hay 40 cm⁻¹, và đứng ở cuối phòng bạn cũng thấy.

Nhưng đường ấy có thẳng không? Mắt bạn nói là có. Đừng hỏi mắt, hãy hỏi phần còn lại. Hãy lấy các điểm trừ đi đường thẳng $4\tilde B_0(J + \tfrac12)$ rồi phóng to phần còn lại (@fig:hcl-bend).

::: figure fig:hcl-bend {fig=p5-05-slopes-that-bend width=1}
Phần còn lại sau khi trừ đi đường thẳng. Nếu phân tử cứng, mọi điểm sẽ nằm ở 0. Chúng lại rơi xuống, lúc đầu chậm, sau đó nhanh. Đường cong là $-8\tilde D(J+\tfrac12)^3$.
:::

Các điểm cong xuống. Ở $J$ = 9, hiệu số bị hụt 3,6 cm⁻¹, trong khi các vạch chính xác đến 0,02. Đó là độ dãn của Chương 3: một phân tử quay nhanh bị kéo dài ra, nên các thanh ngang trên cao của nó nằm thấp hơn của một cây gậy cứng. Khi thêm số hạng của độ dãn, $-\tilde DJ^2(J+1)^2$, vào cả hai cái thang, hiệu số trở thành
$$ \tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1) = (4\tilde B_0 - 6\tilde D)(J + \tfrac12) - 8\tilde D\,(J+\tfrac12)^3 . $$ {#eq:hcl-bent}
Hãy chia cho $4(J + \tfrac12)$, và bạn lại có một đường thẳng, lần này vẽ theo $(J+\tfrac12)^2$. Ở chỗ nó bắt đầu, bạn đọc được $\tilde B_0$, trừ đi một phần rất nhỏ $\tfrac32\tilde D$, chưa tới 0,001 cm⁻¹. Từ độ dốc của nó, $-2\tilde D$, bạn đọc được độ dãn. Bài thực hành về dữ liệu làm việc này bằng bút chì.

Cả mười chín vạch cùng nhau, theo phương pháp bình phương tối thiểu, cho
$$ \tilde B_0 = \qty{10.441}{}, \quad \tilde B_1 = \qty{10.137}{}, \quad \tilde D = \qty{5.3e-4}{}, \quad \tilde\nu_0 = \qty{2885.98}{}\ \mathrm{cm^{-1}}. $$
Với bốn con số này, không vạch nào sai quá 0,006 cm⁻¹. Bốn con số thay cho mười chín: hiểu một dải nghĩa là như thế.

::: check chk:hcl-which-pair
@fig:hcl-check-pair cho thấy ba cặp vạch của hydrogen chloride.

1. Ở cặp nào hai mũi tên có chung một thanh ngang? Đó là thanh trên hay thanh dưới?
2. Hiệu của cặp này cho bạn biết gì, và nó bằng mấy lần $\tilde B$?
3. Bạn muốn biết cái thang *kia*. Khi ấy R(3) phải đi với vạch nào?
:::

::: figure fig:hcl-check-pair {fig=p5-05-check-which-pair width=1}
Cho @chk:hcl-which-pair. Ba cặp, vị trí và hiệu của chúng, tính bằng cm⁻¹. Các vị trí là số đo [@plyler1960].
:::
