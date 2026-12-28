---
title: Cái cầu thang
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/01-the-staircase.md
source_hash: 2c79dc41
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong phòng thí nghiệm, người ta đun một chất khí trong bình kín. Áp suất tăng lên, và một cái bình yếu có thể vỡ, nên đây không phải là việc cho căn bếp. Không có pit-tông nào chuyển động, nên toàn bộ năng lượng ở lại với các phân tử. Năng lượng cho một mol và một độ là $C_V$. Con số này hỏi một câu đơn giản. *Trong một phân tử có bao nhiêu chỗ cho năng lượng đi vào?*

## Sáu mẫu {#sec:stp-six}

| Mẫu | Nhiệt độ | $C_V$, J/(K mol) | $C_V$, tính theo $R$ |
| -------------- | --------: | --------: | --------: |
| argon | 25 °C | 12,47 | 1,50 |
| hydrogen, lạnh | −219 °C | 12,54 | 1,51 |
| nitơ | 25 °C | 20,81 | 2,50 |
| oxygen | 25 °C | 21,06 | 2,53 |
| chlorine | 25 °C | 25,63 | 3,08 |
| iodine, hơi | 25 °C | 28,57 | 3,44 |

Table: Nhiệt dung đẳng tích. Các bảng số in $C_p$; chúng tôi đã bớt đi một $R$ (@eq:acc-cp-cv). Lấy từ [@janaf1998], còn hydrogen lạnh lấy từ [@webbook2026].

Hãy nhìn cột cuối. Cột ấy bắt đầu từ 1,5, và đó là chuyển động bay. Rồi đến 2,5 và gần 3,5. Không có gì ngồi ở 2,0. Mỗi chuyển động mới đem theo trọn một $R$, còn chlorine với 3,08 thì đang trên đường từ bậc này sang bậc kia.

Vậy phân tử nitơ làm được nhiều hơn nguyên tử argon một việc, và iodine nhiều hơn hai việc. Q1 đã cho biết đó là việc gì. Một phân tử có hai nguyên tử thì *quay* được, đầu này lộn sang đầu kia, và liên kết của nó *dao động* được. Cả hai chuyển động đều có mức. Các mức quay nằm sát nhau, còn các mức dao động nằm cách xa nhau.

## Mỗi bậc có một nhiệt độ {#sec:stp-theta}

Một chuyển động chỉ nhận năng lượng theo đúng bậc của nó. Bậc ấy cao hay thấp là so với $kT$. Vì thế thước đo tiện nhất cho một bậc là một nhiệt độ: lấy năng lượng chia cho $k$. Ta đã làm thế với iodine trong @ex:bol-iodine, và bây giờ ta đặt tên cho nó.

::: definition def:stp-theta (Nhiệt độ của một bậc) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nhiệt độ đặc trưng** của một chuyển động là bậc của chuyển động ấy chia cho $k$. Với liên kết dao động có số sóng $\tilde\nu$ và với phân tử quay có hằng số $\tilde B$, đó là
$$ \theta_\mathrm{v} = \frac{hc\tilde\nu}{k}, \qquad \theta_\mathrm{r} = \frac{hc\tilde B}{k}. $$ {#eq:stp-theta}
:::

Một đơn vị số sóng, 1 cm⁻¹, ứng với 1,4388 K. Carbon monoxide có bậc dao động đầu tiên ở 2143 cm⁻¹, tức là 3084 K. Hằng số quay của nó là 1,9225 cm⁻¹, nên $\theta_\mathrm{r}$ là 2,766 K. Một lời dặn: $\theta_\mathrm{r}$ không phải là bậc quay đầu tiên. Các mức nằm ở $J(J+1)\,\theta_\mathrm{r}$, nên bậc đầu tiên là $2\theta_\mathrm{r}$.

::: figure fig:stp-step-too-high {fig=p6-05-step-too-high width=1}
Ba bậc cho cùng một người khách. Người khách cao $kT$ ở 25 °C. Với phân tử CO, bậc của chuyển động bay chẳng là gì, bậc quay là một tờ giấy, còn bậc dao động là một bức tường.
:::

@fig:stp-step-too-high vẽ ba bậc của CO bên cạnh $kT$. Bậc bay đầu tiên trong một cái hộp 1 cm là $10^{-17}\,kT$. Bậc quay đầu tiên là 0,019 $kT$. Bậc dao động đầu tiên là 10,3 $kT$, và trong một trăm nghìn phân tử chỉ có ba phân tử lên được đó. Vậy dao động gần như không nhận gì. *Không phải vì nó yếu hay lười. Bậc đầu tiên của nó quá cao.*

| Phân tử | $\theta_\mathrm{r}$, K | $\theta_\mathrm{v}$, K |
| -------- | ------: | ------: |
| $\ce{H2}$ | 85,35 | 5983 |
| $\ce{HD}$ | 64,26 | 5223 |
| $\ce{D2}$ | 43,03 | 4305 |
| $\ce{HI}$ | 9,247 | 3208 |
| $\ce{N2}$ | 2,863 | 3352 |
| $\ce{CO}$ | 2,766 | 3084 |
| $\ce{O2}$ | 2,068 | 2239 |
| $\ce{Cl2}$ | 0,350 | 798 |
| $\ce{I2}$ | 0,0537 | 307 |

Table: Hai nhiệt độ của chín phân tử, tính từ phổ của chúng [@huberherzberg2026]. Với $\theta_\mathrm{v}$, chúng tôi lấy bậc đầu tiên của liên kết.

::: figure fig:stp-ruler {fig=p6-05-theta-ruler width=1}
Cũng chín phân tử ấy trên một cái thước nhiệt độ. Bên trái là quay, bên phải là dao động. Mỗi vạch trên thước gấp mười vạch trước. Vạch ở 298 K là một ngày ấm.
:::

Trên cái thước của @fig:stp-ruler, hai chuyển động không lẫn vào nhau. Mọi nhiệt độ quay nằm dưới 100 K, và mọi nhiệt độ dao động nằm trên 300 K. Một ngày ấm nằm trong khoảng trống ở giữa. Vì thế có rất nhiều khí nhỏ có $\tfrac52R$ ở nhiệt độ phòng: chúng quay, và chúng chưa dao động.

## Những chuyển động không làm phiền nhau {#sec:stp-product}

Chuyển động quay có biết đến dao động không? Có một chút. Phân tử đang dao động thì dài hơn một chút, nên quay chậm hơn một chút. Lúc này ta bỏ qua điều đó, và đến mục thứ năm ta sẽ tính xem phải trả giá bao nhiêu. Khi ấy năng lượng của phân tử là một tổng, mỗi chuyển động một số hạng, và Chương 3 đã nói điều gì theo sau (@law:prt-product).

::: law law:stp-product (Mỗi chuyển động một thừa số) {lean="none: quy tắc nhân của Chương 3, cho những chuyển động không làm phiền nhau"}
Khi các chuyển động của phân tử không làm phiền nhau, [[partition-function|tổng thống kê]] của phân tử là một tích:
$$ q = q_\mathrm{tr}\;q_\mathrm{rot}\;q_\mathrm{vib}\;q_\mathrm{el}. $$ {#eq:stp-product}
Năng lượng, nhiệt dung và entropy của các chuyển động thì *cộng lại*.
:::

Bốn thừa số ấy thuộc về chuyển động bay, quay, dao động và các electron. Với hầu hết phân tử, thừa số cuối bằng 1, vì trạng thái kế tiếp của các electron nằm ngoài tầm với. Oxygen là một ngoại lệ, và ta gặp nó ở mục thứ sáu. Mọi năng lượng đều tính từ mức thấp nhất của phân tử. Ở đây mức ấy là không, dù liên kết không bao giờ đứng yên (@def:vib-zero-point-energy).

Vậy ta có thể xét từng chuyển động một. $N!$ đi với chuyển động bay, vì nó đến từ chất khí chứ không phải từ phân tử (@law:mon-no-names). Các thừa số khác thuộc về từng phân tử riêng.

## Ai đang thức? {#sec:stp-awake}

Ta nói một chuyển động *đang ngủ* khi $T$ thấp hơn $\theta$ của nó rất nhiều. Khi ấy gần như mọi phân tử ở mức thấp nhất, và chuyển động ấy không nhận nhiệt. Ta nói nó *đang thức* khi $T$ cao hơn rất nhiều. Ở khoảng giữa, nó đang tỉnh dậy. Các mục sau sẽ nói "rất nhiều" là bao nhiêu. Lúc này, một thừa số mười là đủ.

::: figure fig:stp-awake {fig=p6-05-what-is-awake width=1}
Những chuyển động nào đang thức? Năm phân tử ở 30, 300 và 3000 K. Ô đầy là đang thức, ô trống là đang ngủ. Ô đầy một nửa là đang tỉnh dậy.
:::

Hãy đọc @fig:stp-awake dọc theo dòng của hydrogen. Ở 30 K, hydrogen chỉ bay, và cư xử như argon. Ở 300 K, nó còn quay. Ở 3000 K, liên kết của nó đã bắt đầu dao động. Vậy hydrogen leo lên cầu thang, và câu hỏi mở đầu đã có một nửa câu trả lời. Hydrogen có các nguyên tử nhẹ nhất, nên các bậc của nó cao nhất. Vì thế ta nhìn thấy được nó leo. Nitơ cũng làm như vậy, nhưng ở nhiệt độ thấp hơn 30 lần, và ở đó nó không còn là chất khí.

::: check chk:stp-five-gases
Hãy đặt năm khí lên các bậc của @fig:stp-check-stairs: helium ở 300 K, hydrogen iodide ở 300 K, hydrogen ở 40 K, nitơ ở 3000 K, và chlorine ở 1000 K.
:::

::: figure fig:stp-check-stairs {fig=p6-05-check-order-five-gases width=1}
Ba bậc trống với nhiệt dung của chúng, và năm tấm thẻ. Thẻ nào thuộc về bậc nào?
:::
