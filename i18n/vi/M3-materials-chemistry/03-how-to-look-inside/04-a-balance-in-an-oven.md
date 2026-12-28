---
title: Cái cân trong lò
source: content/M3-materials-chemistry/03-how-to-look-inside/04-a-balance-in-an-oven.md
source_hash: 0c289871
translator: agent:vi-2026-12
reviewed_by: ""
---
## Một đường chẳng làm gì cả {#sec:lok-does-nothing}

Lá thư thứ ba trông như một trò đùa. Ai đó đặt vài miligam của cái tấm lên một cái cân tí hon, đun nóng chậm đến 1000 °C và ghi lại khối lượng suốt chặng đường. Khối lượng không đổi.

Đừng vứt lá thư này. "Chẳng có gì xảy ra" cũng là một câu trả lời, và nó gạch bỏ cả một đám đông. Trong cái tấm không có nước và không có hydroxide. Nó không phải là carbonate. Nó không chứa nhựa, cũng không chứa keo. Những thứ ấy đều đã phải mất bớt một phần trước khi đến 1000 °C.

::: definition def:lok-thermogravimetry (Phân tích nhiệt trọng lượng) {concept=thermogravimetry lean="none: tên của một phương pháp, không có gì để chứng minh"}
**Phân tích nhiệt trọng lượng** là phép đo khối lượng của một mẫu trong khi nhiệt độ của nó được thay đổi chậm, trong một chất khí đã biết. Kết quả là một đường cong của khối lượng theo nhiệt độ. Một bậc trên đường cong cho biết bao nhiêu đã rời đi hay đã đi vào, và trong khoảng nhiệt độ nào.
:::

Cũng trong ngăn kéo ấy, phía sau cái tấm, có một túi giấy đựng bột trắng. Chưa ai hỏi đến nó. Nó cũng được đặt lên cân, và đây là đường cong của nó.

::: figure fig:lok-mass {fig=m3-03-mass-goes-down width=1}
Khối lượng của cái tấm và của thứ bột trong khi chúng nóng lên. Mô hình: độ cao của các bậc được tính từ công thức, còn chỗ của chúng được chọn gần khoảng mà một nghiên cứu tìm thấy cho aluminium hydroxide, 243 đến 359 °C [@yang2025]. Hai vòng tròn là chỗ bạn đọc đường cong.
:::

Một phần ba thứ bột đã biến mất! Nó rời đi qua hai bậc nối liền vào nhau, và trên 400 °C thì không có gì xảy ra nữa. Các vạch tia X của nguyên tố cho thấy aluminium và oxygen, như ở cái tấm. Trong túi đựng gì?

## Từ một bậc đến công thức {#sec:lok-step-to-formula}

Thứ rời đi là một chất khí. Với hydroxide, đó là nước:

$$\ce{2 Al(OH)3 -> Al2O3 + 3 H2O}$$ {#eq:lok-hydroxide}

$$\ce{2 AlO(OH) -> Al2O3 + H2O}$$ {#eq:lok-oxide-hydroxide}

Cái cân không biết điều đó. Nó cho một con số, phần $x$ của khối lượng đã mất. Bạn mang đến ý tưởng, và con số thử ý tưởng ấy.

::: figure fig:lok-step-formula {fig=m3-03-step-to-formula width=1}
Từ một bậc đến công thức. Thanh bên trái là 100 g bột. Cái cân chia nó thành phần rời đi và phần ở lại, rồi khối lượng mol đổi cả hai phần thành số đếm.
:::

::: example ex:lok-lost-water (Trong túi đựng gì?)
*Thứ bột mất 34,6 phần trăm khối lượng. Phần ở lại là $\ce{Al2O3}$, phần rời đi là nước. Cứ một $\ce{Al2O3}$ thì có bao nhiêu phân tử nước?*

*Tính.* Lấy 100 g bột. 65,4 g ở lại, và 34,6 g rời đi.

$$\frac{\qty{65.4}{}}{\qty{101.96}{}} = \qty{0.6414}{} \qquad\qquad \frac{\qty{34.6}{}}{\qty{18.015}{}} = \qty{1.921}{}$$

Thương là $1{,}921/0{,}6414 = 2{,}99$. Vậy cứ một $\ce{Al2O3}$ có 3 nước. Gộp các nguyên tử lại: $\ce{Al2O3} + 3\,\ce{H2O}$ có đúng những nguyên tử của $2\,\ce{Al(OH)3}$. Đó là aluminium hydroxide.

*Đi ngược lại, với* $\ce{AlO(OH)}$: hai công thức này nặng 119,98 và mất một nước, 18,015. Tức là $18{,}015/119{,}98 = 15{,}0$ phần trăm.

*Nhìn lại.* Số phân tử nước phải ra gần một số nguyên, và 2,99 là như thế. Nếu ra 2,4 thì thứ bột là một hỗn hợp, hoặc còn ẩm, hoặc là một chất khác. Và hãy để ý: trong tinh thể $\ce{Al(OH)3}$ không có phân tử nước nào cả. Nó có các ion OH⁻, và nước được tạo ra khi nó vỡ ra.
:::

Hãy đọc đường cong thêm lần nữa. Có hai bậc, và những người đã đo một thứ bột như thế đưa ra lí do: ở giữa hai bậc là $\ce{AlO(OH)}$ [@yang2025]. Khi đó bậc thứ nhất là 23,1 phần trăm, và phần còn lại là 11,5 phần trăm khối lượng ban đầu. Trong hình, bậc thứ nhất lớn hơn, và đường cong gãy khúc ở chỗ còn 77 phần trăm.

Ở đây, một lời mách nước đáng giá hơn một công thức. *Hãy chia cho đúng khối lượng.* $\ce{AlO(OH)}$ mất 15,0 phần trăm khối lượng *của chính nó*. Tính theo thứ bột ban đầu thì cũng bậc ấy là 11,5 phần trăm. Cả hai đều đúng.

## Đường cong thứ hai {#sec:lok-second-curve}

Cái cân chỉ thấy thứ rời đi. Thạch anh đổi tinh thể ở 573 °C mà không mất gam nào (@sec:flp-turn). Muốn thấy điều đó, cái lò cần thêm một cái tai nữa. Nó so xem mẫu nhận bao nhiêu nhiệt và một cái khay trống bên cạnh nhận bao nhiêu. Bạn có thể đọc thêm về phương pháp này trong tập A3 (@def:pik-calorimetry).

::: figure fig:lok-two-curves {fig=m3-03-two-curves-one-oven width=1}
Khối lượng ở trên, nhiệt ở dưới, trong cùng một lần đun nóng. Bên trái là aluminium hydroxide: khối lượng giảm và nhiệt đi vào, ở cùng một chỗ. Bên phải là thạch anh: nhiệt đi vào ở 573 °C [@wikipediaquartzinversion2026], còn khối lượng thì không hay biết. Mô hình; cỡ của các ngọn đồi do chúng tôi chọn.
:::

Hai đường cong, bốn trường hợp. Cả hai cùng động: có thứ rời đi, và phần còn lại là một chất rắn mới. Chỉ nhiệt động: chất rắn tự biến đổi bên trong, hoặc nó đã chảy. Chỉ khối lượng động, một chút và ở nhiệt độ thấp: có lẽ một lớp nước mỏng đã khô đi. Không gì động: bạn đã biết điều gì không xảy ra.

## Điều mà bậc không nói {#sec:lok-step-silent}

Bậc không mang nhãn. Mất 15 phần trăm thì hợp với $\ce{AlO(OH)}$. Nó cũng hợp với một hỗn hợp gồm một phần ba calcium carbonate và hai phần ba một thứ cát chẳng làm gì, vì carbonate mất 44,0 phần trăm dưới dạng carbon dioxide, và $0{,}342 \times 44{,}0 = 15{,}0$. Cái cân không phân biệt được nước với carbon dioxide. Có phòng thí nghiệm dẫn tiếp chất khí sang một dụng cụ thứ hai phân biệt được.

Và nhiệt độ của một bậc không phải là hằng số của tự nhiên như nhiệt độ nóng chảy. Nó dời đi hàng chục độ khi bạn đun nhanh hơn, lấy hạt to hơn, hay cho một chất khí khác thổi qua mẫu. Vậy hãy dùng *độ cao* của bậc để tìm công thức, còn *chỗ* của nó chỉ là một gợi ý.

::: figure fig:lok-check-step {fig=m3-03-check-read-the-step width=1}
Dành cho @chk:lok-step. Hai thứ bột trắng trên cân. Mô hình tính từ công thức; chỗ của các bậc do chúng tôi chọn.
:::

::: check chk:lok-step
Cả hai thứ bột trong @fig:lok-check-step đều chứa aluminium và oxygen.

1. Đọc phần mất đi của mỗi thứ, làm tròn đến phần trăm.
2. Thứ nào là $\ce{AlO(OH)}$, thứ nào là $\ce{Al(OH)3}$?
3. Một thứ bột thứ ba có cùng các nguyên tố mất 30 phần trăm trong cùng khoảng ấy. Hãy nêu hai cách giải thích.
4. Một mẫu mất 2 phần trăm trước 120 °C rồi không mất gì nữa. Bạn ngờ điều gì trước tiên?
:::
