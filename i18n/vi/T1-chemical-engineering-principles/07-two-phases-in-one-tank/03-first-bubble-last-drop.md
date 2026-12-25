---
title: Bọt đầu tiên, giọt cuối cùng
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/03-first-bubble-last-drop.md
source_hash: 6502f979
translator: agent:vi-2026-12
reviewed_by: ""
---

Dưới một áp suất, nước tinh khiết sôi ở một nhiệt độ. Nó có một điểm sôi. Hỗn hợp thì không có một điểm. Nó có một *quãng*: bọt đầu tiên xuất hiện ở một áp suất, giọt cuối cùng biến mất ở một áp suất khác, và ở giữa thì hai lớp sống cùng nhau.

Hãy tưởng tượng một cái bồn có nắp di chuyển được, tức là một pít-tông. Trong bồn là một chất khí, nửa propane nửa butane, và thành bồn giữ nó ở 20 °C. Pít-tông hạ xuống chậm chậm. Đây là thí nghiệm trong đầu, hoặc cho một nhà máy với những người đã được đào tạo. Không ai nén những khí như thế ở nhà.

::: figure fig:fls-five-pictures-of-one-squeeze {fig=t1-07-five-pictures-of-one-squeeze width=1}
Một cái bồn ở năm áp suất, lúc nào cũng có đúng 24 phân tử. Màu đỏ là propane, màu xám là butane. Hãy đếm propane trong chất lỏng và trong hơi của bồn thứ ba.
:::

## Năm thời điểm {#sec:fls-five-moments}

- *Ở 2,5 bar,* tất cả là khí. Kim áp kế đi lên khi pít-tông hạ xuống.
- *Ở 3,33 bar,* giọt đầu tiên xuất hiện trên thành bồn. Nó không phải nửa này nửa kia. Nó có 80 phần trăm butane, vì butane là chất thích ở trong chất lỏng.
- *Ở 4,2 bar,* đã có một lớp chất lỏng, và hơi trở nên giàu propane hơn, vì bao nhiêu butane đã rời nó.
- *Ở 5,22 bar,* bọt cuối cùng treo dưới nắp. Nó có 80 phần trăm propane, còn chất lỏng bây giờ là nửa này nửa kia.
- *Cao hơn nữa* thì tất cả là chất lỏng, và kim áp kế nhảy vọt lên, vì chất lỏng hầu như không chịu lùi.

Ở một chất tinh khiết, tất cả những việc này xảy ra ở *một* áp suất. Ở đây nó trải từ 3,33 đến 5,22 bar. Và ở mỗi thời điểm trong quãng ấy, *cả hai* lớp đều có thành phần riêng, và cả hai thành phần đều thay đổi.

::: definition def:fls-bubble-point (Điểm sôi bọt và điểm sương của một hỗn hợp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy lấy một hỗn hợp ở một nhiệt độ cố định. Áp suất mà tại đó chất lỏng của nó sinh ra bọt đầu tiên là **điểm sôi bọt** của hỗn hợp. Áp suất mà tại đó hơi của nó sinh ra giọt đầu tiên là *điểm sương*. Ở một áp suất cố định, hai từ này cũng chỉ một nhiệt độ, theo cùng cách ấy.
:::

Bạn đã biết điểm sương qua không khí ẩm (Chương 6). Ở đây cũng là ý ấy: giọt đầu tiên. Trong không khí, chỉ có nước mới thành giọt được. Ở đây cả hai chất cùng góp mặt, và giọt có thành phần của nó.

## Hai áp suất từ hai tổng {#sec:fls-two-sums}

*Bọt đầu tiên.* Hầu như tất cả vẫn là chất lỏng. Vậy chất lỏng có thành phần của nguyên liệu, và bạn có thể đặt $z$ vào chỗ của $x$ trong đường thẳng:
$$ p_\mathrm{bubble} = z_\mathrm{A}\,p_\mathrm{A}^* + z_\mathrm{B}\,p_\mathrm{B}^* . $$ {#eq:fls-bubble}

*Giọt cuối cùng.* Bây giờ hầu như tất cả là hơi, vậy $y = z$. Trong giọt thì $x_\mathrm{J} = z_\mathrm{J}\,p/p_\mathrm{J}^*$. Bạn chưa biết áp suất. Nhưng bạn biết rằng các phần trong giọt cộng lại bằng 1:
$$ \frac{z_\mathrm{A}\,p}{p_\mathrm{A}^*} + \frac{z_\mathrm{B}\,p}{p_\mathrm{B}^*} = 1, \qquad\text{vậy}\qquad \frac{1}{p_\mathrm{dew}} = \frac{z_\mathrm{A}}{p_\mathrm{A}^*} + \frac{z_\mathrm{B}}{p_\mathrm{B}^*} . $$ {#eq:fls-dew}

Trong hai kí hiệu này, *bubble* là bọt và *dew* là sương.

::: example ex:fls-lens (Nửa propane, nửa butane, 20 °C)
*Bọt đầu tiên:* $p = 0{,}50 \times 8{,}36 + 0{,}50 \times 2{,}08 = \qty{5.22}{bar}$. Trong bọt, phần của propane là $0{,}50 \times 8{,}36/5{,}22 = 0{,}80$.

*Giọt cuối cùng:* $1/p = 0{,}50/8{,}36 + 0{,}50/2{,}08 = 0{,}300$, vậy $p = \qty{3.33}{bar}$. Trong giọt, phần của propane là $0{,}50 \times 3{,}33/8{,}36 = 0{,}20$.

*Nhìn lại.* Bọt có 80 phần trăm propane, còn giọt có 80 phần trăm butane. Sự đối xứng này chỉ là tình cờ, do hỗn hợp nửa này nửa kia. Điểm sương không nằm giữa hai áp suất của chất tinh khiết. Nó thấp hơn, vì chỉ một lượng nhỏ butane đã đủ làm thành một giọt.
:::

## Thấu kính {#sec:fls-lens}

Hãy làm như vậy cho mọi hỗn hợp, từ butane tinh khiết đến propane tinh khiết, và vẽ cả hai áp suất theo phần của propane. Bạn được hai đường gặp nhau ở hai đầu. Đường trên thẳng, đường dưới võng xuống. Vùng ở giữa trông như một thấu kính, và người ta gọi nó bằng đúng tên ấy.

::: figure fig:fls-lens-of-pressure {fig=t1-07-lens-of-pressure width=1 interactive=fls-squeeze-the-mixture}
Thấu kính của propane và butane ở 20 °C. Phía trên nó tất cả là chất lỏng, phía dưới nó tất cả là hơi, và bên trong có hai lớp. Hãy kéo áp suất lên và nhìn các giọt xuất hiện. Trong bản in: con đường của năm thời điểm đi thẳng lên ở phần 0,50.
:::

Hãy đọc thấu kính từ dưới lên. Con đường trong @sec:fls-five-moments đi thẳng đứng, vì pít-tông không làm thay đổi những gì có trong bồn. Nó vào thấu kính ở đường dưới: giọt đầu tiên. Nó ra khỏi thấu kính ở đường trên: bọt cuối cùng.

> **Áp suất lên cao là chất lỏng.** Trong hình vẽ này, chất lỏng nằm ở *trên*. Đừng lẫn với cái bồn, nơi chất lỏng nằm dưới đáy. Trên và dưới trong hình không phải là trên và dưới của bồn. Chiều đi lên trong hình là chiều áp suất tăng.

## Một điểm, hai đầu, hai cánh tay {#sec:fls-two-arms}

Bây giờ đến phần hay nhất. Hãy đặt một điểm vào trong thấu kính: một cái bồn có $z = 0{,}50$ ở 4,2 bar. Hai lớp của nó có cùng áp suất. Vậy hãy đi ngang sang trái và ngang sang phải cho đến khi gặp hai đường.

::: figure fig:fls-read-the-lens {fig=t1-07-read-the-lens width=1}
Điểm là cả cái bồn. Đầu trái của đoạn thẳng là chất lỏng trong bồn, đầu phải là hơi. Cánh tay bên trái ngắn hơn cánh tay bên phải một chút, nên hơi ít hơn chất lỏng một chút.
:::

Ở đường trên bạn đọc được chất lỏng, $x = 0{,}34$. Ở đường dưới bạn đọc được hơi, $y = 0{,}67$. Nguyên liệu nằm giữa hai số ấy. Phải như thế thôi, vì nó là hỗn hợp của cả hai.

Vậy mỗi lớp có bao nhiêu? Hãy nghĩ đến một tấm ván kê trên một điểm tựa là nguyên liệu. Nếu chỉ có hơi, điểm sẽ nằm ở đầu của hơi. Nếu chỉ có chất lỏng, nó sẽ nằm ở đầu của chất lỏng. Từ đầu chất lỏng, điểm đã đi được đoạn $z - x$, trên cả quãng đường $y - x$. Vậy phần hơi là
$$ \beta = \frac{z - x}{y - x} . $$ {#eq:fls-arms}

Ở đây nó bằng $(0{,}500 - 0{,}338)/(0{,}672 - 0{,}338) = 0{,}49$. Gần một nửa số phân tử là hơi. Điều này không có gì mới. Đó là phép cân bằng của Chương 3 cho một chất, và @sec:fls-one-tank-three-streams làm lại nó với các dòng. Cánh tay nào thuộc về lớp nào? *Cánh tay ở phía đối diện mới tính.* Hơi ứng với cánh tay kết thúc ở chất lỏng. Khi không chắc, hãy đẩy điểm trong đầu bạn về phía đầu hơi, rồi hỏi cánh tay nào dài ra.

::: figure fig:fls-check-lens {fig=t1-07-check-lens width=1}
Cho các câu hỏi. Ba điểm trong một thấu kính, và ba cái bồn.
:::

::: check chk:fls-lens
1. Trong @fig:fls-check-lens, bồn nào ứng với điểm nào?
2. Một chất lỏng có 30 phần trăm propane đứng ở 20 °C dưới 7 bar. Áp suất hạ xuống chậm chậm. Bọt đầu tiên xuất hiện ở áp suất nào?
3. Điểm 2 trong @fig:fls-check-lens đi thẳng xuống mà vẫn ở trong thấu kính. *Chất lỏng* giàu propane thêm hay nghèo đi? Còn hơi thì sao?
4. Một cái bồn có điểm nằm trong thấu kính. Có người nói: "Chất lỏng có 34 phần trăm còn hơi có 67, vậy cả bồn có 50,5 phần trăm." Sai ở đâu?
:::
