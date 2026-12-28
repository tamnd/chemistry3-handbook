---
title: Nhiều cách nhất
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/04-the-largest-number-of-ways.md
source_hash: 6f09d17f
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái kho là một người giúp việc rất tiện. Nhưng nếu không có kho thì sao? Hãy lấy một đám đông phân tử cô lập, có năng lượng cố định. Phân bố nào có nhiều cách nhất? Chương 1 đã nói rằng chỉ cần phân bố ấy là đủ (@sec:thr-largest-term). Nếu hình ảnh của ta đúng, ta phải gặp lại đúng thừa số ấy, mà lần này không có ai trả cả.

Ta leo lên đỉnh của $W$ mà không cần công thức nào cho cái đỉnh. Ta chuyển đi một chút, rồi xem $W$ có tăng không.

## Hai phân tử chuyển chỗ {#sec:bol-two-moves}

Hãy lấy cái thang 0, 1, 2 có các bậc bằng nhau. Một phân tử đơn lẻ không chuyển được, vì năng lượng đã cố định. Nhưng hai phân tử thì được. Một phân tử từ mức 1 lên mức 2, còn một phân tử khác từ mức 1 xuống mức 0. Năng lượng vẫn như trước (@fig:bol-move-two).

::: figure fig:bol-move-two {fig=p6-02-move-two-molecules width=1}
Hai phân tử rời mức giữa. Một phân tử đi lên và một phân tử đi xuống, nên năng lượng không đổi. Số cách thay đổi theo một thừa số mà bạn đọc được từ ba con số.
:::

::: derivation der:bol-two-moves (Đỉnh cho ba mức cách đều) {lean="none: thương chính xác có ở bước 1, còn giới hạn của đám đông lớn được lấy ở bước 2"}
1. Hai phân tử rời mức có $n_1$ phân tử. Dùng @eq:thr-one-move hai lần, ta thấy số cách thay đổi theo thừa số
$$ \frac{n_1(n_1-1)}{(n_0+1)(n_2+1)}. $$
2. Nếu thừa số này lớn hơn một thì sự chuyển ấy tìm ra nhiều cách hơn, vậy ta chưa ở đỉnh. Nếu nó nhỏ hơn một thì sự chuyển ngược lại tìm ra nhiều cách hơn. Ở đỉnh thì không chiều nào được thêm, và với các con số lớn, điều đó nghĩa là
$$ n_1^2 = n_0\,n_2. $$ {#eq:bol-two-moves}
3. Chia cho $n_0n_1$:
$$ \frac{n_1}{n_0} = \frac{n_2}{n_1}. $$
Bậc thứ nhất và bậc thứ hai có cùng một thừa số.
:::

Không có kho, không có nhiệt độ, không có hàm mũ, vậy mà định luật về những phần bằng nhau vẫn hiện ra. Nó đến từ câu hỏi: một sự trao đổi nhỏ có mở thêm cách nào không?

::: example ex:bol-climb (Ba mươi phân tử leo dốc)
Đặt 30 phân tử với 30 đơn vị lên cái thang 0, 1, 2. Bắt đầu với tất cả ở mức 1. Chỉ có một cách như thế. Lần chuyển thứ nhất cho phân bố 1, 28, 1 và thừa số $30\times29/(1\times1) = 870$. Lần tiếp theo cho $28\times27/(2\times2) = 189$, rồi $26\times25/(3\times3) = 72$. Các thừa số giảm dần: 34,5; 18,5; 10,6 và cứ thế.

Bao giờ thì hết? Ở 9, 12, 9, thừa số là $12\times11/(10\times10) = 1{,}32$, nên chuyển thêm một lần nữa là tốt. Ở 10, 10, 10, nó là $10\times9/(11\times11) = 0{,}74$. Dừng. Đỉnh là 10, 10, 10, và $10^2 = 10\times10$.

*Nhìn lại.* Ở đỉnh mà ba mức đông như nhau sao? Đúng, với năng lượng này. Trung bình là một đơn vị, tức là chính giữa cái thang. Khi tiếp xúc với một cái kho, thang 0, 1, 2 nóng nhất cũng chỉ đến thế.
:::

## Cái thang có khoảng trống {#sec:bol-gap-top}

Bây giờ là các mức 0, 1 và 3. Trao đổi thế nào thì giữ được năng lượng? Một phân tử đi từ 1 lên 3 và cần hai đơn vị. Hai phân tử khác đi từ 1 xuống 0, mỗi phân tử cho một đơn vị. Vậy ba phân tử rời mức 1, và điều kiện cho cái đỉnh là
$$ n_1^3 = n_0^2\,n_3. $$

Trông nó khác @eq:bol-two-moves. Nhưng hãy viết $x$ cho tỉ lệ của một đơn vị. Với $n_1 = x\,n_0$ và $n_3 = x^3n_0$, cả hai vế đều là $x^3n_0^3$. Điều kiện này chính là phân bố Boltzmann mặc một chiếc áo khác.

::: figure fig:bol-climb {fig=p6-02-climb-to-the-top width=1}
Ba trăm phân tử với 300 đơn vị trên các mức 0, 1 và 3. Trái: logarit của số cách của từng phân bố, có một cái đỉnh bằng phẳng ở 130, 105 và 65 phân tử. Phải: thừa số mà số cách được nhân thêm sau một lần trao đổi nữa.
:::

Trong @fig:bol-climb, đỉnh nằm ở 130, 105 và 65 phân tử. Tỉ lệ cho một đơn vị là $105/130 = 0{,}81$ từ bậc thứ nhất và $\sqrt{65/105} = 0{,}79$ từ bậc thứ hai. Phép đếm đầy đủ ở mục trước cho 0,7937 với đám đông vô tận. Hai con đường, một thừa số.

Ở bên phải của @fig:bol-climb, thừa số đi qua số một. Ở đỉnh, một sự trao đổi nhỏ không mất gì mà cũng không được gì. Bạn đã biết điều này từ P3. Ở chỗ năng lượng Gibbs thấp nhất, một bước nhỏ của phản ứng cũng không làm thay đổi gì, và phản ứng đứng yên.

## Một đường thẳng, và độ dốc của nó {#sec:bol-slope}

Hãy lấy ba mức bất kì của một cái thang bất kì, và trao đổi các phân tử sao cho năng lượng không đổi. Ở đỉnh, việc ấy phải không đem lại gì. Khi viết các điều kiện ấy bằng logarit, điều kiện nào cũng nói một điều: các điểm $\ln n_i$ theo $\varepsilon_i$ nằm trên một *đường thẳng*. Một điểm nằm cao hơn đường ấy là một mức quá đông, và một sự trao đổi với các mức bên cạnh sẽ tìm ra thêm cách.

Đường thẳng thì có độ dốc. Độ dốc ấy là gì? Các sự trao đổi không nói được, vì chúng không bao giờ làm thay đổi năng lượng. Vậy hãy thay đổi năng lượng. Nâng một phân tử từ trạng thái $i$ lên trạng thái $j$, và đem năng lượng từ ngoài vào.

::: derivation der:bol-one-lift (Độ dốc của đường thẳng) {lean="none: một thay đổi nhỏ ở chỗ lớn nhất, với một đám đông lớn"}
1. Theo @eq:thr-one-move, việc nâng ấy nhân số cách với thừa số $n_i/(n_j+1)$. Với các con số lớn, logarit tăng thêm
$$ \ln n_i - \ln n_j. $$
2. Năng lượng của đám đông tăng thêm $\varepsilon_j - \varepsilon_i$. Vậy theo @eq:bol-temperature, logarit của số cách tăng thêm
$$ \frac{\varepsilon_j - \varepsilon_i}{kT}. $$
3. Ở đỉnh, trao đổi không đem lại gì. Vậy nâng phân tử nào cũng như nhau, và hai biểu thức là cùng một con số:
$$ \ln n_i - \ln n_j = \frac{\varepsilon_j - \varepsilon_i}{kT}. $$
Đây chính là @eq:bol-ratio.
:::

::: figure fig:bol-two-roads {fig=p6-02-two-roads-one-factor width=1}
Hai con đường đến thừa số Boltzmann. Trên con đường thứ nhất, một cái kho trả cho một phân tử. Trên con đường thứ hai, một đám đông cô lập tìm phân bố có nhiều cách nhất.
:::

Vì sao lại cần hai con đường? @fig:bol-two-roads cho thấy chúng xuất phát từ hai nơi khác nhau. Con đường có kho thì chính xác cho *một* phân tử, hoặc cho một vật lớn như một protein, miễn là kho lớn. Con đường qua cái đỉnh cần một *đám đông* lớn gồm những phân tử như nhau, và không cần kho nào cả. Phần lớn các mẫu có cả hai. Khi bạn không chắc về một con đường, hãy thử con đường kia.

::: check chk:bol-is-it-the-top
@fig:bol-check-top có ba phân bố trên cái thang 0, 1, 2. Hãy thử từng phân bố bằng một lần trao đổi. Phân bố nào ở đỉnh, với năng lượng của nó?
:::

::: figure fig:bol-check-top {fig=p6-02-check-is-it-the-top width=1}
Ba phân bố trên một cái thang có các bậc bằng nhau. Một trong ba có nhiều cách nhất cho năng lượng của nó.
:::
