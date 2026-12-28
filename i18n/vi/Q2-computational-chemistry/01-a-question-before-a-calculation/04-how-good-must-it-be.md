---
title: Phải tốt đến mức nào?
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/04-how-good-must-it-be.md
source_hash: "31613cf7"
translator: agent:vi-2026-12
reviewed_by: ""
---

"Càng tốt càng hay" không phải là câu trả lời, vì cái giá cứ tăng mãi không có giới hạn. Chính câu hỏi cho bạn biết con số phải tốt đến đâu. Trong mục này bạn học cách hỏi nó.

## Sai số biến thành một thừa số {#sec:pln-factor}

Giả sử một phép tính cho năng lượng Gibbs của một phản ứng, và nó sai $\delta$. Điều đó làm gì với hằng số cân bằng? Bạn đã biết cây cầu này từ Tập P3 (@sec:ext-factor): $K_p = \mathrm{e}^{-\Delta G^\circ/RT}$. Đặt giá trị sai vào, và sai số hiện ra thành một thừa số riêng:
$$ K_\text{tính} = \mathrm{e}^{-(\Delta G^\circ + \delta)/RT} = K_\text{thật} \times \mathrm{e}^{-\delta/RT}. $$ {#eq:pln-factor}

::: law law:pln-factor (Sai số tính bằng kilôjun là một thừa số trong hằng số) {lean="none: một dòng rút từ hệ thức giữa năng lượng Gibbs và hằng số, có chỗ ở trong Tập P3"}
Sai số cỡ $\vert\delta\vert$ trong năng lượng Gibbs làm hằng số cân bằng sai đi thừa số $f = \mathrm{e}^{\vert\delta\vert/RT}$, về phía lớn hoặc về phía nhỏ. Thừa số ấy không phụ thuộc vào việc hằng số lớn hay bé.
:::

Với tốc độ cũng vậy, vì độ cao của con đèo đứng trong số mũ theo đúng cách ấy.

::: example ex:pln-ten-times (Bao nhiêu kilôjun thì thành mười lần?)
*Ở 25 °C, hằng số sai đi bao nhiêu lần nếu năng lượng Gibbs lệch 1; 4; 5,7 hay 10 kJ/mol?*

*Số chia.* $RT = \qty{8.314}{J/(mol K)} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}$.

*Các thừa số.* Với 1 kJ/mol, thừa số là $\mathrm{e}^{1/2{,}479} = 1{,}5$. Với các giá trị khác:

| Sai số theo kJ/mol | 1 | 2 | 4 | 5,71 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| Thừa số | 1,5 | 2,2 | 5,0 | 10 | 56 | 3200 |

*Đi ngược lại.* Thừa số mười ứng với $\delta = RT \ln 10 = 2{,}479 \times 2{,}303 = \qty{5.71}{kJ/mol}$. Đó là con số trong câu hỏi thứ ba của phần "Bạn đã sẵn sàng chưa?".

*Nghĩa của nó.* Sai số 10 kJ/mol biến một giờ chờ đợi thành hơn hai ngày, hoặc thành một phút.
:::

::: figure fig:pln-error-factor {fig=q2-01-error-becomes-a-factor width=1}
Thừa số theo sai số ở 25 °C, trục đứng có mỗi nấc là mười lần. Cứ thêm 5,7 kJ/mol là mất thêm một thừa số mười.
:::

Nhiều bài báo đếm bằng kilocalorie. Một kcal/mol là 4,184 kJ/mol, và nó ứng với thừa số 5,4. Từ lâu, "đúng đến 1 kcal/mol" là đích ngắm của những người xây dựng phương pháp, và họ gọi đó là *độ chính xác hoá học*. Từ đây trở đi tập này chỉ dùng kJ/mol, và "khoảng 4 kJ/mol" là cách ta nói về một phép tính tốt.

## Khi nào thì 4 là đủ {#sec:pln-four-is-enough}

Sai số 4 kJ/mol có nhỏ không? Hãy hỏi hai câu hỏi của @sec:pln-two-runs.

::: figure fig:pln-four {fig=q2-01-when-four-is-enough width=1}
Hai khoảng chênh với cùng một dải ±4 kJ/mol quanh chúng. Dải trên nằm hẳn về một phía của số không. Dải dưới chứa số không bên trong, nên ngay cả dấu nó cũng không cho biết.
:::

*Ether so với ethanol.* Khoảng chênh là khoảng 50 kJ/mol. Với sai số 4, nó nằm từ 46 đến 54. Chất nào thấp hơn? Ethanol, không nghi ngờ gì. Nếu bạn chỉ hỏi "chất nào", một phương pháp dở hơn nhiều cũng đủ: sai 20 vẫn cho câu trả lời đúng.

*Dạng gập so với dạng thẳng.* Khoảng chênh là khoảng 0,5 kJ/mol. Với sai số 4, nó nằm từ −3,5 đến 4,5. Dạng nào thấp hơn? Bạn không nói được. Cùng một phương pháp, cùng một sai số, mà tốt cho câu hỏi thứ nhất và vô giá trị với câu thứ hai.

Vậy câu "Phương pháp này tốt đến đâu?" tự nó không có câu trả lời. Một phương pháp chỉ đủ tốt *cho một câu hỏi*, và phép thử chỉ dài một dòng: **câu trả lời có đổi ở đâu đó bên trong dải không?**

::: figure fig:pln-slide {fig=q2-01-slide-the-error width=1 interactive=slide-the-error}
Một khoảng chênh và dải của nó. Trên màn hình, bạn nới dải rộng ra và xem khi nào nó chạm số không, và tỉ lệ của dạng nằm trên thay đổi ra sao.
:::

## Hai hình dạng và phần của mỗi dạng {#sec:pln-shares}

"Dạng nào thấp hơn" là câu hỏi có hai câu trả lời. "Mỗi dạng bao nhiêu" thì có rất nhiều, và khó chiều hơn.

::: example ex:pln-two-shapes (Bao nhiêu phần butane ở dạng gập?)
*Butane, một chất khí dễ bắt lửa [@cameobutane2026], có một dạng thẳng và hai dạng gập, là ảnh trong gương của nhau. Trong Tập O1, các dạng gập nằm cao hơn 2,8 kJ/mol. Trong nhiều sách giáo khoa, con số ấy là 3,8. Bao nhiêu phần ở dạng gập khi nhiệt độ là 25 °C, và chỗ khác nhau ấy có đáng kể không?*

*Trọng số.* Dạng thẳng có trọng số 1. Mỗi dạng gập có trọng số $\mathrm{e}^{-\Delta/RT}$, và có hai dạng như thế (@eq:trn-share).

*Với 2,8 kJ/mol.* $2\,\mathrm{e}^{-2{,}8/2{,}479} = 0{,}646$. Phần gập là $0{,}646/1{,}646 = 39\,\%$.

*Với 3,8 kJ/mol.* $2\,\mathrm{e}^{-3{,}8/2{,}479} = 0{,}432$. Phần gập là $0{,}432/1{,}432 = 30\,\%$.

*So sánh.* Một kilôjun chuyển chín phân tử trong một trăm sang hình dạng khác. Nếu bạn hỏi "phần lớn có thẳng không?" thì cả hai lần câu trả lời là có. Nếu bạn cần con số ấy cho một phép tính tiếp theo thì 30 và 39 là hai thế giới khác nhau.

*Còn với sai số 4 thì sao?* Một phép tính cho 2,8 ± 4 cho phép mọi giá trị từ −1,2 đến 6,8, tức là phần gập từ 76 % đến 11 %. Thế thì gần như không phải là câu trả lời.
:::

::: figure fig:pln-shares {fig=q2-01-shares-of-butane width=1}
Phần gập của butane ở 25 °C theo khoảng chênh. Đường cong dốc ở chỗ khoảng chênh gần bằng $RT$. Ở đó một sai số nhỏ gây hại nhiều nhất.
:::

Hãy nhìn đường cong của @fig:pln-shares. Với khoảng chênh 20 kJ/mol thì nó phẳng: dù là 16 hay 24, gần như chẳng có dạng gập nào. Với khoảng chênh gần số không thì nó dốc. Vậy những câu hỏi gây đau đầu là những câu mà chính thiên nhiên cũng chưa ngả hẳn về bên nào.

Giờ là tin vui, và đó là lí do phép tính có ích. Nhiều sai số không rơi như xúc xắc. Nếu một phương pháp làm mọi hàng rào cùng loại thấp đi 15 kJ/mol thì *thứ tự* của năm phản ứng giống nhau vẫn có thể đúng. Sai số triệt tiêu thêm lần nữa, ở tầng trên. Nhưng bạn chỉ được trông cậy vào điều đó khi đã thấy nó xảy ra, với những phản ứng đã biết đáp án. Đó là chủ đề của Chương 12.

::: check chk:pln-is-it-enough
1. @fig:pln-is-it-enough có ba khoảng chênh với các dải của chúng. Với khoảng nào thì bạn nói được phía nào thấp hơn?
2. Một phản ứng có $\Delta G^\circ = \qty{-80}{kJ/mol}$ ở 25 °C, tính với sai số 10 kJ/mol. Nó có chạy đến cùng không? Sai số có quan trọng không?
3. Với một hỗn hợp hai sản phẩm là ảnh trong gương của nhau, bạn muốn đoán trước tỉ lệ 95 với 5. Sai số 4 kJ/mol có đủ tốt không?
4. Một người bạn nói: "Mình dùng phương pháp tốt nhất hiện có, nên không cần thanh sai số." Bạn hỏi lại câu gì?
:::

::: figure fig:pln-is-it-enough {fig=q2-01-check-is-it-enough width=1}
Dành cho câu 1 của @chk:pln-is-it-enough.
:::
