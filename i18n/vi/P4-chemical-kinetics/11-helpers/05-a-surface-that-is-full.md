---
title: Một bề mặt đã đầy
source: content/P4-chemical-kinetics/11-helpers/05-a-surface-that-is-full.md
source_hash: a51b3545
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sợi dây nóng trong một chất khí cũng là một chất giúp việc. Các phân tử đáp xuống nó, ngồi vào các chỗ, phản ứng rồi rời đi. Sợi dây vẫn còn đó. Và một chỗ trên bề mặt rất giống một cái túi: nó trống, hoặc nó có một người khách.

## Nó đầy đến đâu? {#sec:hel-how-full}

Gọi $\theta$ là phần của những chỗ đã có khách. (Chữ này là chữ theta của tiếng Hi Lạp.) Các phân tử đáp xuống những chỗ trống, và trong khí càng có nhiều phân tử thì càng nhiều phân tử đáp xuống. Các phân tử rời khỏi những chỗ đầy, dù chất khí thế nào. Khi hai bên bằng nhau, $k_\mathrm{on}\,p\,(1-\theta) = k_\mathrm{off}\,\theta$. Hãy giải ra $\theta$.

::: law law:hel-filled-surface (Một bề mặt đầy lên) {lean="none: một cân bằng giữa đáp xuống và rời đi, được suy ra cùng các giới hạn của nó trong P8"}
Trên một bề mặt có các chỗ đều như nhau, mỗi chỗ một khách, và các khách không cảm thấy nhau, phần của những chỗ đầy là
$$ \theta = \frac{Kp}{1 + Kp}, \qquad K = \frac{k_\mathrm{on}}{k_\mathrm{off}}. $$ {#eq:hel-theta}
Nếu chỉ có các khách phản ứng, và phản ứng chậm, thì tốc độ của phản ứng là $r = k\theta$.
:::

Irving Langmuir lập ra định luật này. P8 sẽ tháo nó ra ở Chương 5 của mình, và nói ba giả thiết của nó tốt đến đâu. Ở đây ta dùng nó. Tích $Kp$ không có đơn vị, và nó nói hết mọi điều: ở $Kp$ = 0,1 có chín phần trăm số chỗ đầy, ở 1 là một nửa, ở 10 là chín mươi mốt phần trăm (@fig:hel-places-on-a-surface).

::: figure fig:hel-places-on-a-surface {fig=p4-11-places-on-a-surface width=1}
Cùng một mảnh bề mặt ở ba áp suất. Có 4, 22 và 40 trong 44 chỗ của nó đã có khách. Từ hình đầu đến hình cuối, áp suất tăng một trăm lần, còn số khách chỉ tăng mười lần.
:::

Bạn vừa thấy công thức này hai mươi phút trước. Hãy viết $p$ thay cho $[\mathrm{S}]$ và $1/K$ thay cho $K_\mathrm{M}$, và nó là định luật của enzyme (@fig:hel-enzyme-and-surface). *Một ý nghĩ dùng được cho cả hai.* Thời gian một vòng của một chỗ là thời gian nó chờ một người khách cộng với thời gian làm việc, và bậc là phần của việc chờ:
$$ \text{bậc theo chất khí} = 1 - \theta = \text{phần của những chỗ trống}. $$ {#eq:hel-surface-order}

::: figure fig:hel-enzyme-and-surface {fig=p4-11-enzyme-and-surface width=1}
Cái túi và cái chỗ cạnh nhau. Hãy đọc mỗi hàng từ trái sang phải. Hàng cuối là chỗ khác nhau: bạn có thể đếm enzyme bằng cách cân, còn số chỗ của một bề mặt thì bạn phải đo.
:::

## Ba chất khí trên một kim loại {#sec:hel-tungsten}

Trong những năm 1920, người ta đo nhiều phản ứng như vậy. Một sợi dây tungsten hoặc dây vàng treo trong một bầu thuỷ tinh, dòng điện làm nóng nó, và một áp kế theo dõi chất khí. C. N. Hinshelwood tập hợp các kết quả trong cuốn sách năm 1929 của ông [@hinshelwood1929]. Đây là ba phản ứng trong số đó, và chúng là toàn bộ định luật trong ba bức hình (@fig:hel-from-one-to-zero).

::: figure fig:hel-from-one-to-zero {fig=p4-11-from-one-to-zero width=1}
Ba chất khí tách ra trên một kim loại. Bên trái: nitrous oxide trên vàng, lần nào cũng hết một nửa sau cùng một thời gian. Ở giữa: stibine trên antimony, ở khoảng giữa. Bên phải: ammonia trên tungsten, một đường thẳng đi xuống. Các điểm lấy từ [@hinshelwood1929], trang 201 đến 205. Các đường là tính ra.
:::

**Nitrous oxide trên vàng, 900 °C.** Nửa đầu mất đi trong 53 phút nếu bạn bắt đầu với 200 mm thuỷ ngân, và trong 52 phút nếu bạn bắt đầu với 400. Chu kì bán huỷ không để ý đến điều đó, nên bậc bằng một (@eq:fad-order-from-halves). Vàng gần như trống. Phân tử nào đáp xuống cũng tìm được chỗ.

**Ammonia trên tungsten, 856 °C.** Trong 500 giây mất 59 mm, và trong 1000 giây mất 112. Đó gần như là một đường thẳng đi xuống. Các chu kì bán huỷ ở 50, 100 và 200 mm tỉ lệ với nhau như 1, 1,9 và 3,5. Với bậc 0 chúng sẽ như 1, 2 và 4. Tungsten gần như đầy, và chất khí ở phía trên nó chỉ là một hàng người chờ.

**Stibine trên antimony, 25 °C.** Stibine là một chất khí độc của antimony và hydrogen, và không ai nên muốn làm lại phản ứng này. Năm 1907, Alfred Stock và Max Bodenstein theo dõi nó trong 26 phút. Nó bắt đầu khi bề mặt đầy khoảng hai phần ba và kết thúc khi gần như trống, nên bậc của nó thay đổi *ngay trong lúc bạn nhìn*.

::: example ex:hel-surface (Vàng đã đầy đến đâu?)
Hydrogen iodide tách ra trên vàng. Khi áp suất đi từ 100 lên 400 mm, tốc độ chỉ tăng 45 phần trăm. Định luật nói gì về các chỗ?

*Bậc trung bình.* $\ln 1{,}45/\ln 4$ = 0,27. Vậy trung bình có khoảng 27 phần trăm số chỗ trống.

*Hằng số.* Gọi $x = Kp$ ở 100 mm. Tốc độ đi theo $\theta$, nên
$$ \frac{4x/(1+4x)}{x/(1+x)} = \frac{4(1+x)}{1+4x} = \qty{1.45}{}. $$
Từ đó $4 + 4x = 1{,}45 + 5{,}8x$, và $x = 1{,}42$.

*Các chỗ.* Ở 100 mm, $\theta = 1{,}42/2{,}42$ = 0,59. Ở 400 mm, $\theta = 5{,}67/6{,}67$ = 0,85. Phần trống giảm từ 0,41 xuống 0,15, và 0,27 ở giữa hai số ấy, như phải thế.

*Một điều nghi ngờ.* Hai điểm và một hằng số thì lúc nào cũng khớp. Cần có một áp suất thứ ba rồi bạn hãy tin.
:::

## Hai định luật mà không ai phân biệt được {#sec:hel-power-or-places}

Hãy nhìn bức hình ở giữa một lần nữa. Trong cuốn sách, stibine được mô tả bằng một *luỹ thừa*, $r = k\,p^{0{,}6}$. Định luật về các chỗ nói một điều khác, với $1+Kp$ ở dưới vạch phân số. Cái nào đúng?

Chúng tôi đã khớp cả hai với 27 số đọc. Định luật luỹ thừa lệch khỏi chúng nhiều nhất là 0,4 phần trăm của lượng ban đầu, còn định luật về các chỗ nhiều nhất là 0,8. Bậc một lệch 6 phần trăm, và bậc 0 lệch 11. Vậy các bậc đơn giản bị loại. Nhưng giữa hai định luật kia, các số liệu này khó phân xử được. Hinshelwood đã thấy điều đó: trong một khoảng nhỏ, hai định luật gần như là một.

Chuyện này hay gặp, và biết nó thì có ích. *Một bậc lẻ như 0,6 thường không phải là một định luật của tự nhiên. Nó là một mẩu của một đường cong, nhìn qua một khung cửa sổ nhỏ.* Hãy đi tiếp trên giấy đến một áp suất thấp hơn một trăm lần. Định luật luỹ thừa giữ nguyên 0,6 của nó, còn định luật về các chỗ đi đến một. Vậy một lần chạy ở áp suất thấp có thể phân xử điều mà 27 số đọc sát nhau không làm được. Trong @fig:hel-surface-fill-dial, bạn có thể dời khung cửa sổ ấy.

::: figure fig:hel-surface-fill-dial {fig=p4-11-surface-fill-dial width=1 interactive=surface-fill-dial}
Phần của những chỗ đầy, cả hai trục đi theo luỹ thừa của mười. Độ dốc ở mỗi điểm là bậc. Trên trang web, bạn dời áp suất qua bốn luỹ thừa của mười và đọc bậc.
:::

Và một lời cuối về nhiệt. Một người khách ngồi xuống vì như thế năng lượng thấp hơn, nên một sợi dây nóng hơn giữ được ít khách hơn. Khi nóng lên, bậc dời về phía một. Khi đó năng lượng hoạt hoá đo được có hai phần, cái rào của phản ứng và nhiệt của việc ngồi xuống. Chương 5 đã cảnh báo rằng một độ dốc không phải lúc nào cũng là một ngọn đồi, và đây là thêm một trường hợp.

::: check chk:a-surface-that-is-full
1. Một chất khí có $K$ = 0,10 mỗi kPa trên một kim loại nào đó. Phần của những chỗ đã có khách là bao nhiêu ở 1 kPa, ở 10 kPa và ở 100 kPa?
2. Bậc theo chất khí ở ba áp suất ấy là bao nhiêu?
3. Chu kì bán huỷ của một chất khí trên một sợi dây tăng gấp đôi khi bạn tăng gấp đôi áp suất lúc đầu. Sợi dây đầy hay trống?
4. @fig:hel-check-surface-order có tốc độ của hai chất khí theo áp suất. Chất nào bám vào kim loại mạnh hơn? Bậc của nó ở đầu bên trái và ở đầu bên phải là bao nhiêu?
:::

::: figure fig:hel-check-surface-order {fig=p4-11-check-surface-order width=0.8}
Dành cho câu hỏi 4 của phần tự kiểm tra. Hai chất khí tự đặt ra trên cùng một kim loại.
:::
