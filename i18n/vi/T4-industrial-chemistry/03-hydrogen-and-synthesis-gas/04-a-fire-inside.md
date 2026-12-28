---
title: Ngọn lửa ở bên trong
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/04-a-fire-inside.md
source_hash: 10dde8d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong cái lò của Mục 3.2, lửa ở ngoài và khí ở trong, giữa hai bên là một thành thép nóng. Thành ống là chỗ yếu. Vậy sao không bỏ nó đi và đốt lửa ngay *trong* khí?

## Tổng của hai lượng nhiệt {#sec:rfm-sum}

::: figure fig:rfm-fire-inside {fig=t4-03-fire-inside width=0.95}
Một cái bình có ngọn lửa ở trên và một tầng nickel ở dưới. Lớp lót dày giữ nhiệt không đến được vỏ thép. Hình chỉ cho thấy ý tưởng và không theo tỉ lệ.
:::

Methane, hơi nước và một ít oxygen vào ở phía trên (@fig:rfm-fire-inside). Một phần methane cháy. Khí nhờ thế mà nóng lên. Dưới ngọn lửa, trong tầng xúc tác, phần methane còn lại phản ứng với hơi nước và nhận lại chỗ nhiệt ấy. Khi ra khỏi bình, khí vẫn còn 950 đến 1100 °C [@wikipediasteamreforming2026], nóng hơn mức một cái ống thép chịu được. Cái bình cũng có thành, nhưng không có nhiệt nào phải đi qua đó. Vì thế thành bình được phép dày, và bên trong lót đá.

::: definition def:rfm-autothermal-operation (Vận hành tự cấp nhiệt) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
*Vận hành tự cấp nhiệt* là **cách vận hành tự nuôi mình bằng nhiệt của mình**: một phản ứng toả nhiệt và một phản ứng nhận nhiệt chạy trong cùng một bình, phản ứng thứ nhất trả tiền cho phản ứng thứ hai, nên không cần nhiệt từ bên ngoài.
:::

Tiếng Anh gọi là *autothermal*: *auto* nghĩa là "tự mình", và *thermal* nghĩa là "bằng nhiệt". Nó tự làm nóng mình.

Cần bao nhiêu oxygen? Cho $x$ mol oxygen đi cùng một mol methane. Khi cháy, mỗi methane cần hai oxygen,
$$ \ce{CH4 + 2 O2 -> CO2 + 2 H2O} , \qquad \Delta H^\circ = \qty{-802.3}{kJ/mol} , $$ {#eq:rfm-burning}
nên $x/2$ mol methane cháy, và $1 - x/2$ mol còn lại cho hơi nước. Lượng nhiệt đi vào khí là
$$ q(x) = \qty{206.1}{} \left(1 - \frac{x}{2}\right) - \qty{802.3}{} \cdot \frac{x}{2} \quad \text{tính bằng kJ} . $$ {#eq:rfm-sum}

::: figure fig:rfm-sum-of-two-heats {fig=t4-03-sum-of-two-heats width=1 interactive=rfm-sum-of-two-heats}
Hai lượng nhiệt và tổng của chúng, cho một mol methane. Ở chỗ tổng cắt số không thì không cần lửa bên ngoài. Trong bản chuyển động, bạn đặt lượng oxygen và xem cái gì đi ra.
:::

::: example ex:rfm-no-fire-outside (Không cần chút lửa nào bên ngoài)
*Câu hỏi.* Với bao nhiêu oxygen thì tổng bằng không?

*Phương trình.* $206{,}1 - 103{,}05\,x - 401{,}15\,x = 0$, nên $x = 206{,}1/504{,}2 = 0{,}409$ mol.

*Phần methane cháy.* Một nửa số đó, 0,204 mol. Một phần năm methane trả tiền cho bốn phần năm kia.

*Thử lại.* Bốn phần năm, 0,796 mol, nhận $0{,}796 \times 206{,}1 = 164$ kJ. Phần cháy cho $0{,}204 \times 802{,}3 = 164$ kJ. Khớp.

*Nhìn lại.* Đây là lượng nhỏ nhất. Trong sổ của chúng ta, mọi thứ đều ở 25 °C lúc đầu và lúc cuối. Khí thật còn phải được làm nóng lên, và nó ra khi còn nóng. Vì thế nhà máy thật lấy nhiều oxygen hơn.
:::

Giá phải trả là gì? Methane đã cháy thì không cho hydrogen nào của riêng nó. Hãy theo cuốn sổ đến cùng, với toàn bộ carbon monoxide đã chuyển hoá: một mol methane với hơi nước có thể cho 4 mol hydrogen, và mỗi mol oxygen lấy đi hai mol trong đó, vì nó biến chúng thành nước. Với 0,409 mol oxygen thì còn lại 3,18 mol.

Thế mà cách này hầu như không tệ hơn những cái ống giữa lửa. *Ở đó* cũng có khoảng một phần sáu methane bị đốt, chỉ là ở chỗ khác. Hai cách khác nhau ở những điều khác. Ống thì cần loại thép chịu được nhiệt. Lửa bên trong thì cần oxygen, và phải có người tách nó ra khỏi không khí trước. Đổi lại, toàn bộ carbon dioxide đi ra trong *một* ống, và không phần nào bay lên ống khói. Chúng ta sẽ trở lại chuyện này ở Mục 3.5.

Tỉ lệ cũng thay đổi. Các ống cho một thứ khí có tỉ lệ 3 trở lên. Với oxygen và hơi nước thì khoảng 2,5, còn với oxygen và carbon dioxide thì khoảng 1 [@wikipediasteamreforming2026]. Hãy nhìn cái thước trong @fig:rfm-ratio-ruler: như thế gần với methanol và các mạch dài hơn.

## Không khí thay cho oxygen {#sec:rfm-air}

Oxygen tinh khiết thì đắt, vì phải tách nó ra khỏi nitơ. Với một khách hàng, làm việc ấy còn là dại dột. Ammonia cần hydrogen *và* nitơ, ba phần và một phần.

::: figure fig:rfm-air-brings-nitrogen {fig=t4-03-air-brings-nitrogen width=1}
Khí cho ammonia. Đầu tiên là các ống, rồi đến ngọn lửa ở bên trong, và lửa này cháy bằng không khí. Nitơ của không khí ở đây không phải là gánh nặng.
:::

Vậy nhà máy đặt hai thiết bị phản ứng nối tiếp nhau (@fig:rfm-air-brings-nitrogen). Trong các ống, phần lớn methane phản ứng. Rồi không khí đi vào. Oxygen của nó cháy hết và cho nhiệt để phần methane còn lại phản ứng. Nitơ của nó đi xuyên qua và đã sẵn là bạn ghép cho Chương 4 [@schueth2026].

Cần bao nhiêu không khí? Lần này chính *nitơ* quyết định. Trong không khí, cứ mỗi oxygen thì có 3,73 nitơ (với 78,1 và 20,9 phần trăm). Nếu $x$ mol oxygen đi vào thì có $3{,}73\,x$ mol nitơ và $4 - 2x$ mol hydrogen, và tỉ lệ phải là 3:
$$ 4 - 2x = 3 \times \qty{3.73}{}\,x , \qquad x = \frac{4}{\qty{13.2}{}} = \qty{0.30}{} . $$
Đi kèm là 1,13 mol nitơ, và còn lại 3,40 mol hydrogen.

Như thế là ít oxygen hơn con số 0,41 của ví dụ. Vậy không khí không trả nổi toàn bộ chỗ nhiệt, và các ống ở phía trước phải lo phần còn lại. Vì thế nhà máy như vậy có cả hai.

Một thứ khí, hai công việc, không phải tách gì cả. Khi xem một sơ đồ công nghệ, hãy hỏi về từng dòng: nó có làm thêm việc thứ hai ở đâu đó không? Trong các nhà máy tốt, câu trả lời thường là có.

::: check chk:rfm-fire
1. Trong @fig:rfm-sum-of-two-heats, tổng ở 0,2 mol oxygen là bao nhiêu? Dấu của nó có ý nghĩa gì với nhà máy?
2. Vì sao cái bình có lửa bên trong được phép nóng hơn các ống?
3. Một nhà máy methanol và một nhà máy ammonia đều muốn có lửa bên trong. Nhà máy nào lấy không khí, nhà máy nào lấy oxygen, và vì sao?
4. Trong cái lò có các ống, phần methane bị đốt nằm ở chỗ nào của nhà máy?
:::
