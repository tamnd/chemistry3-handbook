---
title: Không khí cũng tham gia
source: content/M2-solid-state-chemistry/10-formulas-that-are-not-whole/03-air-as-a-partner.md
source_hash: 36e0ea53
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong muối, tinh thể ở một mình. Nó tạo các chỗ trống theo cặp, và nhiệt độ quyết định có bao nhiêu cặp. Với một oxide thì có thêm một bên ở bên ngoài: không khí. Oxide có thể lấy oxygen từ đó, hoặc trả oxygen lại. Vì vậy công thức của một oxide đang nóng không cố định. Nó là câu trả lời cho một câu hỏi mà chất khí đặt ra.

## Thêm một phân tử đáp xuống {#sec:fex-layer}

Hãy đi theo một phân tử oxygen trong @fig:fex-layer. Nó đáp xuống bề mặt của một tinh thể sắt oxide và tách thành hai nguyên tử. Mỗi nguyên tử cần hai electron để thành một ion oxide. Ai cho chúng? Các ion sắt cho, và mỗi ion cho được một electron. Vậy ứng với một *nguyên tử* oxygen, hai $\ce{Fe^2+}$ thành $\ce{Fe^3+}$.

Bây giờ các ion oxide mới nằm trên bề mặt, và ở đó chúng cần các ion sắt làm hàng xóm. Không có sắt nào đến cùng chất khí. Vì vậy các ion sắt đi từ bên trong ra, và mỗi ion để lại sau lưng một chỗ trống. Tinh thể đã lớn thêm một mảnh của một lớp mới. Oxygen không đi vào trong nó. Oxygen xây *lên trên* nó, còn các chỗ trống thì ở bên trong.

::: figure fig:fex-layer {fig=m2-10-oxygen-builds-a-layer width=1 interactive=oxygen-builds-a-layer}
Một phân tử oxygen trở thành một phần của tinh thể. Trong hình động, bạn đi từng bước, và cuối cùng bạn đếm các ion.
:::

Chúng tôi vẽ các bước lần lượt cho dễ thấy. Từ hình này, không ai biết chúng xảy ra theo thứ tự nào, hay bước nào chậm. Với cân bằng thì điều đó không quan trọng, vì phép đếm vẫn như nhau.

## Phương trình của chỗ trống {#sec:fex-equation}

Với các kí hiệu của Chương 9, câu chuyện này là một dòng. Ứng với một nguyên tử oxygen, tức nửa phân tử:
$$ 2\,\mathrm{Fe_{Fe}^{\times}} + \tfrac12\,\mathrm{O_2} \rightarrow 2\,\mathrm{Fe_{Fe}^{\bullet}} + \mathrm{V_{Fe}^{\prime\prime}} + \mathrm{O_{O}^{\times}} . $$ {#eq:fex-iron}

::: figure fig:fex-equation {fig=m2-10-equation-with-three-balances width=1}
Phương trình này, được kiểm tra về chỗ, khối lượng và điện tích.
:::

*Chỗ.* Bên trái có hai chỗ cho sắt. Bên phải có ba chỗ cho sắt và một chỗ cho oxygen. Vậy mỗi loại có thêm một chỗ, đúng như trong công thức. *Khối lượng.* Hai sắt và một oxygen ở cả hai bên. *Điện tích.* Bên trái là 0, bên phải là $+2 - 2 = 0$.

Bạn có thấy ở đây có một chỗ trống, mà không ai lấy sắt đi không? Không có chút sắt nào rời khỏi tinh thể. Tinh thể vẫn có từng ấy sắt, và có nhiều chỗ hơn. "Thiếu sắt" ở đây có nghĩa là như vậy.

## Căn bậc sáu {#sec:fex-sixth-root}

::: definition def:fex-defect-equilibrium (Cân bằng khuyết tật) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cân bằng khuyết tật** là một cân bằng mà trong phương trình của nó, các khuyết tật của tinh thể đứng như thể chúng là những hạt. Hằng số của nó chứa tỉ lệ của các khuyết tật, và chứa áp suất nếu có một chất khí tham gia.
:::

Khi các khuyết tật ít, chúng cư xử như các hạt đã tan. Khi ấy định luật tác dụng khối lượng (@law:far-mass-action) đúng cho tỉ lệ của chúng. Nó nói gì về các chỗ trống?

::: derivation der:fex-sixth-root (Căn bậc sáu) {lean="none: phép tính đại số với một hằng số cân bằng và một phép cân bằng điện tích"}
*Ta cần:* @eq:fex-iron, định luật tác dụng khối lượng, và phép cân bằng điện tích.

1. Viết hằng số ra. Các ion oxide và ion sắt của tinh thể gần như đều ở nhà, nên tỉ lệ của chúng gần bằng 1. Với $p$ là áp suất oxygen tính bằng bar,
$$ K = \frac{[\mathrm{Fe_{Fe}^{\bullet}}]^2\,[\mathrm{V_{Fe}^{\prime\prime}}]}{p^{1/2}} . $$
2. Tinh thể trung hoà về điện, nên $[\mathrm{Fe_{Fe}^{\bullet}}] = 2\,[\mathrm{V_{Fe}^{\prime\prime}}]$ @eq:fex-neutral.
3. Đặt dòng thứ hai vào dòng thứ nhất:
$$ K = \frac{4\,[\mathrm{V_{Fe}^{\prime\prime}}]^3}{p^{1/2}} . $$
4. Giải ra tỉ lệ chỗ trống:
$$ [\mathrm{V_{Fe}^{\prime\prime}}] = \left(\frac{K}{4}\right)^{1/3} p^{1/6} . $$ {#eq:fex-sixth}

*Nhìn lại.* Số 6 có hai cha mẹ. Số 3 đếm các hạt mà phản ứng tạo ra trong tinh thể: một chỗ trống và hai ion sắt $+3$. Số 2 đến từ phân tử oxygen, vì nó có hai nguyên tử.
:::

Căn bậc sáu là một hàm số lười. Cho áp suất lớn lên 64 lần, và tỉ lệ chỉ gấp đôi. Hãy nhìn nó trong @fig:fex-root, và cho áp suất đi qua nhiều luỹ thừa của mười.

::: figure fig:fex-root {fig=m2-10-sixth-root width=1 interactive=sixth-root}
Một oxide mô hình trên giấy logarit. Tỉ lệ được đặt là 0,001 ở $10^{-6}$ bar. Trong hình động, bạn chọn áp suất, và cả điện tích của chỗ trống.
:::

::: example ex:fex-pressure (Oxygen ít đi một nghìn lần)
*Một oxide đi theo @eq:fex-sixth, và cứ 1000 ion kim loại của nó thì có một chỗ trống. Áp suất oxygen giảm còn một phần nghìn. Bây giờ có bao nhiêu chỗ trống?*

*Thừa số.* $1000^{1/6} = 10^{3/6} = \sqrt{10} = 3{,}16$.

*Tỉ lệ.* $0{,}001/3{,}16 = 3{,}2 \times 10^{-4}$.

*Nhìn lại.* Oxygen ít đi một nghìn lần, mà vẫn còn một phần ba số chỗ trống. Nếu bạn muốn chỉ còn một phần mười, oxygen phải ít đi một triệu lần.
:::

Đây là tin vui cho ai đi đo. Trên giấy logarit, người ta đọc được một số mũ từ đồ thị, và số mũ $1/6$ là một lời nhắn: ứng với mỗi chỗ trống, *hai* electron đã bị lấy khỏi tinh thể, và chỗ ấy được tính là $-2$.

## Độ dốc nói ra điện tích {#sec:fex-slopes}

Nếu chỗ trống không giữ hai điện tích của nó tách rời thì sao? Một trong các $\ce{Fe^3+}$ có thể nằm sát bên chỗ trống và thuộc về nó. Khi ấy chỗ trống cùng với ion này được tính là $-1$, và phép cân bằng có những con số khác. Cũng những bước ấy cho $1/4$ thay cho $1/6$, và với một chỗ trống không có điện tích nào thì cho $1/2$. Bài 11 để bạn tự suy ra điều này.

::: figure fig:fex-slopes {fig=m2-10-slopes-tell-the-charge width=1}
Ba độ dốc, ba điện tích. Trên giấy logarit, số mũ chính là độ dốc.
:::

| Chỗ trống được tính là | Số hạt sinh ra cho một O | Tỉ lệ tăng theo |
| --- | ---: | --- |
| $-2$ | 3 | $p^{1/6}$ |
| $-1$ | 2 | $p^{1/4}$ |
| 0 | 1 | $p^{1/2}$ |

Vì vậy các nhà hoá học đặt một oxide vào những chất khí có áp suất oxygen khác nhau, và theo dõi một thứ đi cùng với các khuyết tật. Đó có thể là khối lượng, hoặc độ dẫn điện, vì trong các oxide như thế điện tích nhảy từ một ion $+3$ sang một ion $+2$. Trong manganese oxide, độ dẫn điện đi theo căn bậc sáu [@hed1967]. Trong cobalt oxide, nó đi theo căn bậc sáu ở một khoảng, và theo căn bậc bốn ở một khoảng khác [@fisher1966]. Hãy đọc điều này cùng với bảng: lúc đầu các chỗ trống mang điện tích kép, và khi có nhiều oxygen hơn thì mang điện tích đơn.

## Còn wüstite thì sao? {#sec:fex-not-lonely}

Tinh thể trong viện bảo tàng có đi theo căn bậc sáu không? Một bài tổng quan gom các phép đo ở 1000 °C. Ở đó, áp suất oxygen lúc cân bằng nhỏ vô cùng, giữa $10^{-15}$ và $10^{-12}$ bar. Trong giới hạn này, tỉ lệ chỗ trống đi từ 0,05 đến 0,15 [@gavarri2018]. Giữa $10^{-15}$ và $10^{-13}$ bar nó tăng 2,3 lần, còn căn bậc sáu của 100 là 2,15. Trông có vẻ tốt.

Nhưng hãy nhìn kĩ hơn. Trong cùng bài tổng quan ấy, khoảng này chia làm ba phần, và các số mũ là khoảng $1/4{,}9$; $1/6{,}7$ và $1/8{,}9$. Không điện tích đơn giản nào cho $1/9$. Mô hình đã hỏng, và nó đã nói trước với chúng ta vì sao: nó chỉ dành cho *ít* khuyết tật, như một định luật cho dung dịch loãng. Trong wüstite, cứ mười chỗ thì một chỗ trống. Quanh mỗi chỗ trống có những chỗ trống khác, và chúng không làm ngơ nhau. Mục 10.6 cho thấy chúng làm gì.

Vậy hãy dùng @eq:fex-sixth ở nơi mà điều kiện của nó đúng. Nickel oxide có ít khuyết tật, và nó đi theo căn bậc sáu trong cả khoảng đã được đo [@stoklosa2012].

Từ việc có không khí tham gia còn suy ra một điều nữa. Khi cân bằng với một chất khí, mỗi áp suất oxygen ứng với một $x$. Nếu bạn tìm thấy một mảnh wüstite trong ngăn kéo, thì $x$ của nó là một kí ức. Nó kể về chất khí và nhiệt độ mà ở đó chất rắn này cân bằng lần cuối cùng. Dưới khoảng 570 °C, wüstite không còn là một chất rắn bền nữa [@gavarri2018]. Nó vẫn còn đó, vì ở nhiệt độ phòng các ion của nó hầu như không dời chỗ.

::: figure fig:fex-check-slope {fig=m2-10-check-slope width=0.8}
Những điểm bịa ra cho tỉ lệ chỗ trống của một oxide.
:::

::: check chk:fex-slope
1. Hãy đọc độ dốc trong @fig:fex-check-slope. Chỗ trống có điện tích nào?
2. Một oxide có các chỗ trống mang điện tích kép đi từ không khí, có 0,2 bar oxygen, sang oxygen tinh khiết ở 1 bar. Số chỗ trống tăng bao nhiêu phần trăm?
3. Trong $\mathrm{CeO_{2-x}}$, các chỗ của oxygen trống. Khi áp suất oxygen tăng thì $x$ tăng hay giảm? Hãy trả lời mà không dùng công thức.
4. Vì sao bạn không nên dùng căn bậc sáu cho $\mathrm{Fe_{0.90}O}$?
:::
