---
title: Phân tử quay
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/02-a-molecule-that-turns.md
source_hash: 0f1970b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu với carbon monoxide. Hai đầu của phân tử này khác nhau, nhờ vậy ta để dành được một chuyện rắc rối cho mục sau.

## Các mức, một lần nữa {#sec:stp-levels}

Q1 đã tìm ra các mức của phân tử quay (@law:vib-rotor). Mức $J$ có năng lượng $J(J+1)\,k\theta_\mathrm{r}$, và chứa $2J+1$ trạng thái. Với CO, các mức nằm ở 0; 5,5; 16,6 và 33,2 K, với 1, 3, 5 và 7 trạng thái (@fig:stp-co-levels).

::: figure fig:stp-co-levels {fig=p6-05-co-levels-with-numbers width=1}
Sáu mức quay đầu tiên của phân tử CO, tính bằng kelvin. Mỗi vạch ngắn là một trạng thái. Mức càng cao thì càng nhiều trạng thái, và mức kế tiếp càng xa.
:::

Cái tổng có một số hạng cho mỗi mức. Số trạng thái đứng trước thừa số Boltzmann:
$$ q_\mathrm{rot} = \sum_{J=0}^{\infty}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}. $$ {#eq:stp-rot-sum}

## Bảy số hạng trên một trang giấy {#sec:stp-seven-terms}

**Đếm trước đã.** Trong một đám mây lạnh ở 10 K, bảy số hạng là đủ.

::: example ex:stp-co-cold (Carbon monoxide ở 10 K)
Ở đây $\theta_\mathrm{r}/T = 0{,}2766$. Mức $J = 1$ có thừa số $\mathrm{e}^{-2\times0{,}2766} = 0{,}5751$ và ba trạng thái, nên số hạng của nó là 1,7253. Mức $J = 2$ có $5\times\mathrm{e}^{-6\times0{,}2766} = 0{,}9511$. Và cứ thế:
$$ q_\mathrm{rot} = 1 + \qty{1.7253}{} + \qty{0.9511}{} + \qty{0.2533}{} + \qty{0.0356}{} + \qty{0.0027}{} + \qty{0.0001}{} = \qty{3.9681}{}. $$
Phần của một mức là số hạng của nó chia cho cái tổng. $J = 1$ giữ $1{,}7253/3{,}9681 = 43{,}5$ %, còn $J = 0$ chỉ giữ 25,2 %.

*Nhìn lại.* Một phân tử trong đám mây lạnh có chừng bốn trạng thái mở cửa cho nó. $J = 0$ có phải là mức hay gặp nhất không? Không. Đó là *trạng thái* hay gặp nhất, nhưng mức ngay trên có đến ba trạng thái.
:::

::: figure fig:stp-co-terms {fig=p6-05-co-term-by-term width=1}
Tổng của CO ở 10 K, từng dòng một: số trạng thái, năng lượng, thừa số, số hạng, và phần của các phân tử. Các thanh bên phải vẽ các số hạng.
:::

## Trạng thái nào cũng mất, mà mức thì thắng {#sec:stp-two-tendencies}

Chỗ này đáng nhìn thêm một lần, vì một hình dung sai nằm ngay bên cạnh. Khi đi lên, có hai điều xảy ra. Mỗi trạng thái đơn luôn vắng dần đi. Nhưng mỗi mức lại có nhiều trạng thái hơn. @fig:stp-two-tendencies vẽ cả hai điều trong một hình, cho CO ở 100 K.

::: figure fig:stp-two-tendencies {fig=p6-05-two-tendencies width=1}
Carbon monoxide ở 100 K. Mỗi cột mảnh là một trạng thái, và chiều cao của cột là thừa số Boltzmann. Từ mức này sang mức sau, các cột thấp dần và các nhóm rộng dần. Con số trên mỗi nhóm là phần phân tử của nhóm ấy.
:::

Các cột thấp dần từ nhóm này sang nhóm kia, vậy mà nhóm $J = 4$ có diện tích lớn nhất. Nhóm ấy giữ 14,2 % số phân tử, còn $J = 0$ giữ 2,7 %. Q1 đã tìm ra chỗ của đỉnh và chiều cao của đỉnh bằng đạo hàm (@exr:vib-hill). Viết bằng kí hiệu của ta thì:

::: law law:stp-common-j (Mức quay hay gặp nhất) {lean="none: đỉnh của một đường cong, tìm ở Q1 bằng đạo hàm; các mức là số nguyên, nên đây là một chỉ dẫn"}
Trong một chất khí ấm gồm các phân tử quay, mức có nhiều phân tử nhất nằm gần
$$ J_\mathrm{top} = \sqrt{\frac{T}{2\theta_\mathrm{r}}} - \frac12, $$ {#eq:stp-common-j}
và giữ chừng $\sqrt{2\theta_\mathrm{r}/(\mathrm{e}\,T)}$ số phân tử.
:::

Với CO, con số này là 3,75 ở 100 K, và 6,84 ở 298 K. Đỉnh thì bẹt. Ở 298 K, các mức 6, 7 và 8 giữ 8,14; 8,25 và 8,06 %. Vậy đừng bao giờ hỏi phân tử quay ở mức *nào*. Hãy hỏi có bao nhiêu mức chia nhau đám đông.

::: figure fig:stp-co-below {fig=p6-05-co-three-temperatures width=1}
Phần các phân tử CO quay với $J$ ấy hoặc nhỏ hơn, ở 10, 100 và 300 K. Đường gạch đánh dấu một nửa số phân tử.
:::

@fig:stp-co-below hỏi câu ấy theo cách này. Ở 10 K, hai mức đã giữ hơn nửa số phân tử. Ở 100 K thì cần năm mức, còn ở 300 K thì cần chín.

## Từ cái tổng đến một công thức ngắn {#sec:stp-short}

Ở 298,15 K bạn cần chừng bốn mươi số hạng. Một chương trình đã cộng chúng và được 108,125. Nhưng hãy nhìn các số hạng: chúng tăng rồi giảm êm đến nỗi lấp đầy một diện tích. Ta đã gặp chuyện này ở @sec:mon-sum-area. Ở đây diện tích còn đơn giản hơn nữa.

::: derivation der:stp-rotation (Diện tích dưới các số hạng) {lean="none: một cái tổng được thay bằng một diện tích; các con số sau đó thử lại kết quả"}
1. Vẽ mỗi số hạng của @eq:stp-rot-sum thành một cột rộng 1, rồi thay các cột bằng diện tích dưới đường cong:
$$ q_\mathrm{rot} \approx \int_0^\infty (2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}\,\mathrm{d}J. $$
2. Đặt $y = J(J+1) = J^2 + J$. Độ dốc của nó là $2J+1$. Vậy $(2J+1)\,\mathrm{d}J$ chính là $\mathrm{d}y$. *Số trạng thái tăng lên và khoảng cách các mức tăng lên triệt tiêu nhau.*
3. Còn lại một đường cong đi xuống đơn giản:
$$ q_\mathrm{rot} \approx \int_0^\infty \mathrm{e}^{-y\,\theta_\mathrm{r}/T}\,\mathrm{d}y = \frac{T}{\theta_\mathrm{r}}. $$ {#eq:stp-rot-short}
:::

Bước 2 có một hình ảnh. Cho đến mức $J$, phân tử có $1 + 3 + 5 + \dots + (2J+1) = (J+1)^2$ trạng thái. Năng lượng của chúng cũng tăng theo $J^2$. Vậy các trạng thái của phân tử quay trải đều theo năng lượng: cứ mỗi $k\theta_\mathrm{r}$ có một trạng thái. Và có bao nhiêu trạng thái mở cửa? Đúng bằng số lần $\theta_\mathrm{r}$ nằm gọn trong $T$.

::: example ex:stp-co (Carbon monoxide vào một ngày ấm)
Công thức ngắn cho
$$ \frac{T}{\theta_\mathrm{r}} = \frac{\qty{298.15}{K}}{\qty{2.766}{K}} = \qty{107.79}{}, $$
còn cái tổng đầy đủ là 108,125. Công thức ngắn thấp hơn 0,3 %. Phần của mười mức đầu tiên, tính từ cái tổng đầy đủ, là

| $J$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| phần, % | 0,92 | 2,72 | 4,37 | 5,79 | 6,91 | 7,70 | 8,14 | 8,25 | 8,06 | 7,62 |

Table: Phần của các mức của CO ở 298,15 K. 39,5 % còn lại quay nhanh hơn.

*Nhìn lại.* Mỗi phân tử có một trăm trạng thái quay mở cửa. Đó là lí do phổ của CO ấm có nhiều vạch đến thế.
:::

Ở mọi nhiệt độ không quá thấp, cái tổng lớn hơn diện tích chừng một phần ba trạng thái. Ở 100 K, hai con số là 36,49 và 36,15. Ở 10 K, chúng là 3,97 và 3,62, và ở đó một phần ba là đáng kể.

::: figure fig:stp-short-formula {fig=p6-05-sum-against-short-formula width=1}
Cái tổng đầy đủ và công thức ngắn, vẽ theo $T/\theta_\mathrm{r}$. Trái: từ 0 đến 3, nơi công thức ngắn bị sai. Phải: sai số của công thức ngắn, tính bằng phần trăm, đến 100.
:::

::: pitfall pit:stp-cold-formula (Nửa trạng thái)
Công thức ngắn không biết rằng có một mức thấp nhất. Ở $T = 0{,}2\,\theta_\mathrm{r}$, nó bảo có 0,2 trạng thái mở cửa. Nhưng phân tử lúc nào cũng ở *một* trạng thái nào đó, nên $q$ không bao giờ nhỏ hơn 1. Hãy dùng công thức ngắn khi $T$ ít nhất gấp mười $\theta_\mathrm{r}$. Khi ấy nó thấp hơn nhiều nhất 3,3 %. Dưới đó, hãy cộng các số hạng. Khi lạnh thì chỉ có vài số hạng thôi.
:::

## Chuyển động quay tốn bao nhiêu nhiệt {#sec:stp-turning-heat}

Năng lượng là $kT^2$ nhân với độ dốc của $\ln q$. Với $q = T/\theta_\mathrm{r}$, logarit là $\ln T$ và một con số, và độ dốc là $1/T$. Vậy năng lượng quay là $kT$ cho mỗi phân tử, và nhiệt dung là $R$ cho một mol. *Đây là bậc cầu thang thứ hai.* Mọi phân tử có hai nguyên tử đều có bậc này cao như nhau, vì $\theta_\mathrm{r}$ biến mất.

::: law law:stp-rotation (Một phân tử thẳng quay) {lean="none: diện tích của cái tổng theo các mức, được thử trong bài với cái tổng đầy đủ"}
Lấy một phân tử có các nguyên tử nằm trên một đường thẳng và có hai đầu khác nhau. Chuyển động quay của nó có nhiệt độ $\theta_\mathrm{r}$. Khi $T$ lớn hơn $\theta_\mathrm{r}$ rất nhiều,
$$ q_\mathrm{rot} = \frac{T}{\theta_\mathrm{r}}, \qquad U_\mathrm{rot} = NkT, \qquad C_\mathrm{rot} = R. $$ {#eq:stp-rotation}
:::

Còn chuyển động quay tỉnh dậy thế nào? Để biết điều này, ta lại cần cái tổng đầy đủ. @fig:stp-turning-heat có một điều bất ngờ.

::: figure fig:stp-turning-heat {fig=p6-05-heat-of-turning width=1}
Nhiệt dung của một phân tử thẳng đang quay, tính từ cái tổng đầy đủ. Chuyển động quay tỉnh dậy trong khoảng từ 0,2 đến 0,6 $\theta_\mathrm{r}$. Rồi nhiệt dung *vượt quá* một $R$ và quay về từ phía trên.
:::

Ở $T = 0{,}2\,\theta_\mathrm{r}$, chuyển động quay nhận 0,014 $R$; ở $0{,}5\,\theta_\mathrm{r}$, nó nhận 0,79 $R$; còn ở $0{,}81\,\theta_\mathrm{r}$, nó có 1,10 $R$. Vì sao lại nhiều hơn cả phần trọn vẹn? Mức đầu tiên có ba trạng thái, và cả ba mở cửa ở gần cùng một nhiệt độ. Điều này tạo ra một cái bướu nhỏ, như trong @eq:prt-hump. Mức kế tiếp nằm xa, và trong khoảng trống ấy cái bướu hạ xuống. Từ $2\theta_\mathrm{r}$ trở lên, bạn hầu như không còn thấy nó.

Bạn sẽ tìm cái bướu này ở đâu? Với nitơ, nó nằm ở 2,3 K, và ở đó không còn chất khí nào. Bạn cần các nguyên tử nhẹ, và với HD thì nó nằm ở 52 K. Hydrogen đáng lẽ có nó ở 69 K. Nhưng ở đó nhiệt dung của hydrogen tăng chậm và không có cái bướu nào. Lí do kì lạ đến nỗi chiếm trọn Chương 6.

::: figure fig:stp-heat-the-rotor {fig=p6-05-heat-the-rotor width=1 interactive=heat-the-rotor}
Các số hạng của cái tổng ở $T = 5\,\theta_\mathrm{r}$, và công thức ngắn. Trong hình động, bạn chọn nhiệt độ. Hãy xem các cột lan ra ngoài thế nào, và khi nào công thức ngắn trở nên tốt.
:::

::: check chk:stp-hi
@fig:stp-check-j vẽ phần của các mức của bốn phân tử ở 300 K: HI, CO, $\ce{Cl2}$ và HD. Cả bốn đều vẽ như thể hai đầu khác nhau. Phân tử nào là HI? Hãy dùng $\theta_\mathrm{r}$ = 9,25 K, và tìm cái đỉnh trước khi nhìn.
:::

::: figure fig:stp-check-j {fig=p6-05-check-most-common-j width=1}
Phần của các mức của bốn phân tử ở 300 K, không ghi tên.
:::
