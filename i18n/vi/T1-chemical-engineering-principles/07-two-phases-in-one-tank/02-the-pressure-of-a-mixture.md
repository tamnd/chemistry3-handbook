---
title: Áp suất của một hỗn hợp
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/02-the-pressure-of-a-mixture.md
source_hash: 44bf1e0b
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 20 °C, propane tinh khiết có 8,36 bar và butane tinh khiết có 2,08 bar. Với hỗn hợp nửa này nửa kia thì áp kế chỉ bao nhiêu? Có thể bạn nói 5,22 bar, con số ở giữa. Có thể bạn nói 8,36, vì chất mạnh hơn thắng. Hoặc tổng của hai số, 10,4. Ngồi nghĩ thì không ai biết được. Phải có người đo.

## Mười bảy hỗn hợp của năm 1900 {#sec:fls-measured-line}

Năm 1900, Jan von Zawidzki đo rất cẩn thận áp suất phía trên hỗn hợp của hai chất lỏng, hết cặp này đến cặp khác [@zawidzki1900]. Một cặp là dibromopropane và dibromoethane, hai phân tử gần như sinh đôi. Các điểm đo của ông nằm trong @fig:fls-straight-line-of-pressure.

::: figure fig:fls-straight-line-of-pressure {fig=t1-07-straight-line-of-pressure width=1}
Áp suất phía trên mười bảy hỗn hợp ở 85,05 °C, đo năm 1900, và đường thẳng nối hai chất lỏng tinh khiết. Không điểm nào cách đường thẳng quá 1,2 mmHg.
:::

Đáp án là con số ở giữa. Hơn thế nữa, hỗn hợp nào cũng nằm đúng chỗ mà *đường thẳng* chỉ. Một hỗn hợp có một phần tư chất kia thì đã đi được một phần tư quãng đường. Chỗ lệch lớn nhất là 0,8 phần trăm.

::: remark rem:fls-line (Phân tử giống nhau cho một đường thẳng)
Với hai chất có phân tử giống nhau, áp suất phía trên hỗn hợp lỏng nằm trên đường thẳng nối hai áp suất hơi của chất tinh khiết:
$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + x_\mathrm{B}\,p_\mathrm{B}^* . $$ {#eq:fls-line}
Mỗi chất góp phần riêng của mình: phần của nó trong chất lỏng nhân với áp suất hơi của chính nó. Ở đây đường thẳng này là kết quả đo. Tập P3 giải thích nó (@law:mix-raoult).
:::

Hai số hạng trong @eq:fls-line là hai áp suất mà bạn có thể nghĩ đến từng cái một. @fig:fls-two-parts-of-the-pressure vẽ chúng cho propane và butane.

::: figure fig:fls-two-parts-of-the-pressure {fig=t1-07-two-parts-of-the-pressure width=1}
Propane và butane ở 20 °C. Phần của propane đi lên từ trái sang phải, phần của butane đi xuống, và tổng là đường trên cùng. Ở chỗ đánh dấu, chất lỏng là nửa này nửa kia.
:::

Ở chỗ đánh dấu, propane góp $0{,}50 \times 8{,}36 = 4{,}18$ bar, còn butane góp $0{,}50 \times 2{,}08 = 1{,}04$ bar. Cộng lại là 5,22 bar. Bây giờ hãy nhìn hơi. Trong một chất khí loãng, áp suất chia phần thế nào thì số phân tử chia phần thế ấy. Vậy phần của propane trong hơi là $4{,}18/5{,}22 = 0{,}80$. Đó chính là "cứ năm thì có bốn" lúc trước.

Vậy bạn không phải lấy mẫu hơi nữa. Hãy lấy phần áp suất của J chia cho áp suất toàn phần, rồi chia tiếp cho $x_\mathrm{J}$:
$$ y_\mathrm{J} = \frac{x_\mathrm{J}\,p_\mathrm{J}^*}{p}, \qquad K_\mathrm{J} = \frac{p_\mathrm{J}^*}{p} . $$ {#eq:fls-k-line}
Trên đường thẳng, tỉ số $K$ là áp suất hơi của chất tinh khiết chia cho áp suất trong bồn. Nó thậm chí không phụ thuộc vào thành phần của hỗn hợp.

## Đường thẳng tốt đến đâu? {#sec:fls-how-good}

Propane và butane là anh em họ, không phải sinh đôi, và ở 5 bar hơi của chúng không loãng đến mức quy tắc của chúng ta đòi hỏi. Chúng tôi đã so đường thẳng với một phương trình đầy đủ hơn, phương trình có tính đến việc các phân tử hút nhau trong khí và trong chất lỏng. Với mọi hỗn hợp ở 20 °C, đường thẳng cao hơn nhiều nhất là 2,5 phần trăm, còn ở 0 °C thì nhiều nhất là 1,4 phần trăm. Với hơi phía trên chất lỏng nửa này nửa kia, phương trình ấy cho 0,77 propane thay vì 0,80. Đây là so sánh hai phép tính, không phải một phép đo. Với một bình gas thì thế là đủ tốt. Người xây nhà máy thì dùng phương trình đầy đủ hơn.

Còn nếu các phân tử *không* giống nhau? Khi ấy đường thẳng cong đi, và đôi khi cong rất nhiều.

::: figure fig:fls-when-the-line-bends {fig=t1-07-when-the-line-bends width=1}
Carbon disulfide và acetone ở 35,17 °C, đo năm 1900 [@zawidzki1900]. Ở chỗ tệ nhất, đường thẳng cho 403 mmHg trong khi áp kế chỉ 622. Ở vòng tròn, chất lỏng và hơi có cùng một thành phần.
:::

Trong @fig:fls-when-the-line-bends, hai loại phân tử giữ nhau yếu hơn là mỗi loại giữ đồng loại của mình. Vì thế cả hai đều dễ rời đi hơn so với khi ở trong chất lỏng tinh khiết, và áp suất lên cao hơn đường thẳng rất nhiều. Ở một chỗ nó lên đến đỉnh, và tại đó hơi có cùng thành phần với chất lỏng. Ở chỗ ấy không bồn nào tách được chúng. Cồn và nước cũng có một chỗ như vậy, và vì thế chỉ đun sôi đơn giản thì không bao giờ thu được cồn tinh khiết. Tập P3 kể câu chuyện này (@sec:mix-azeotrope). Trong chương này bạn ở lại với những anh em họ, và nhớ một quy tắc: *trước hết hãy hỏi xem đã có ai đo chưa.*

::: figure fig:fls-check-pressure {fig=t1-07-check-pressure width=1}
Cho câu hỏi 1 và 2. Áp suất phía trên propane và butane ở 0 °C.
:::

## Một bình gas cạn dần {#sec:fls-empties}

Bây giờ bạn nói được chuyện gì đã xảy ra trong tuyết. Hơi đi ra nhiều propane hơn chất lỏng ở lại. Vậy cứ sau mỗi cốc trà, chất lỏng lại nghèo propane đi. Điểm của nó đi xuống dọc theo đường thẳng, về phía butane.

::: example ex:fls-cold-cartridge (Bốn phần năm về sau)
*Câu hỏi.* Chất lỏng trong một bình gas có 30 phần trăm propane và 70 phần trăm butane. Bình được giữ ở 0 °C, và khí đi ra chậm chậm ở phía trên. Áp suất lúc đầu là bao nhiêu, và khi còn một phần năm thì là bao nhiêu?

*Lúc đầu:*
$$ p = \qty{0.30}{} \times \qty{4.74}{} + \qty{0.70}{} \times \qty{1.03}{} = \qty{2.14}{bar} . $$
Phần của propane trong hơi là $0{,}30 \times 4{,}74/2{,}14 = 0{,}66$. Cứ ba phân tử rời đi thì có hai propane, dù trong chất lỏng chưa đến một trên ba.

*Về sau.* Mỗi chút khí rời đi mang theo hai phần propane cho một phần butane, rồi ít hơn một chút, và cứ thế. Bạn có thể theo dõi điều này trên giấy, từng bước một, và @lab:fls-cartridge làm việc đó. Với những bước rất nhỏ, chương trình của chúng tôi thấy rằng khi vẫn còn một phần năm chất lỏng thì propane chỉ còn nửa phần trăm. Áp suất đã xuống 1,05 bar.

*Còn bên ngoài?* Không khí có 1,01 bar. Khí trong bình gần như không còn sức đẩy, và ngọn lửa tắt. Trong bình vẫn còn một phần năm nhiên liệu, gần như là butane tinh khiết.

*Nhìn lại.* Đây là câu trả lời cho phần "Dự đoán": một phần mười cuối cùng nghèo propane hơn nhiều. Ví dụ này giữ nguyên 0 °C. Một bình gas thật thì lạnh đi khi nó cho khí, vì bay hơi lấy nhiệt, nên ngọn lửa của nó tắt sớm hơn.
:::

::: figure fig:fls-cartridge-empties {fig=t1-07-cartridge-empties width=1}
Áp suất ở 0 °C trong khi một bình gas cạn dần. Đường cong ứng với những bước rất nhỏ, còn các chấm là sáu bước lớn của thí nghiệm trên giấy. Dưới đường gạch đứt, ở mực nước biển không có khí nào ra nữa.
:::

Bí ẩn về hai bình gas cũng đã được giải. Cả hai đều còn đầy một nửa, và nặng bằng nhau. Nhưng bình thứ nhất đã được *dùng* trong mùa hè: phần lớn propane của nó đã đi mất. Nếu lúc đầu nó có 30 phần trăm propane và mùa hè lấy đi một nửa chất lỏng ở 20 °C, thì propane còn 10 phần trăm. Ở −10 °C chất lỏng này có $0{,}10 \times 3{,}45 + 0{,}90 \times 0{,}696 = 0{,}97$ bar, thấp hơn không khí. Bình kia được nạp một hỗn hợp khác. Với isobutane thay cho butane, và cũng đã dùng đúng ngần ấy, nó vẫn còn 1,4 bar. Cái cân không thấy được sự khác nhau này, áp kế thì thấy.

::: check chk:fls-pressure
1. Hãy đọc trên @fig:fls-check-pressure: ở 0 °C, chất lỏng có 60 phần trăm propane có áp suất bao nhiêu? Chất lỏng nào có 2,0 bar?
2. Trong hơi phía trên chất lỏng có 2,0 bar, phần của propane là bao nhiêu?
3. Một bình gas đã cạn một nửa. Áp suất của nó có bằng một nửa lúc đầu không? Hãy dùng @fig:fls-cartridge-empties.
4. Hỗn hợp của hai chất lỏng có áp suất *cao hơn* cả hai chất tinh khiết. Bạn biết gì về các phân tử, và bạn có được dùng @eq:fls-k-line không?
:::
