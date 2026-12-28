---
title: Hai căn phòng và hai lối ra
source: content/O3-physical-organic-chemistry/09-the-curtin-hammett-principle/01-two-rooms-and-two-exits.md
source_hash: b92f8a12
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi nói đến năng lượng, hãy đếm người. Lấy 100 vị khách, 90 người ở phòng A và 10 người ở phòng B. Mỗi phút, lối ra của phòng A cho ra 1 trong 100 người đang đứng trong phòng. Lối ra của phòng B cho ra 45 trong 100 người. Đây là các con số của một mô hình.

## Phần nhân với tốc độ {#sec:cuh-share-times-speed}

Phút đầu có bao nhiêu người ra? Từ phòng A là 1 % của 90, tức là 0,9 người. Từ phòng B là 45 % của 10, tức là 4,5 người. Vậy cứ một người ra qua A thì có năm người ra qua B, tuy chín trong mười vị khách đứng ở A.

::: figure fig:cuh-count-at-the-exits {fig=o3-09-count-at-the-exits width=1}
Mô hình, với một số khởi đầu cố định. Một nghìn vị khách, cửa mở rộng. Bên trái là hai phòng lúc đầu. Bên phải là sau một thời gian: trong phòng vẫn là chín trên một, còn bên ngoài là một trên năm.
:::

Còn phút thứ hai? Nếu cửa rộng, khách lại trộn đều với nhau trước khi có thêm người ra. Số người còn lại ít hơn, nhưng vẫn chín trong mười người ở A. Vậy số người ra lại là phần nhân với tốc độ, với đúng những phần ấy và những tốc độ ấy. Tỉ số bên ngoài là 1 trên 5 ở phút đầu, ở phút thứ hai và ở lúc cuối (@fig:cuh-count-at-the-exits). Đó là dấu hiệu của cánh cửa rộng: *tỉ số các sản phẩm không thay đổi trong suốt lần chạy.*

Bây giờ bạn thấy rằng không phải số đông nhất định thắng, mà người nhanh cũng không nhất định thắng. Tích của hai con số mới quyết định.

::: figure fig:cuh-many-slow-few-fast {fig=o3-09-many-slow-few-fast width=1}
Mô hình. Bốn cặp phòng có cửa mở rộng. Phần nhân với tốc độ của lối ra cho dòng người đi ra.
:::

Ở hàng đầu của @fig:cuh-many-slow-few-fast, hai lối ra như nhau, và phòng đầy thắng. Ở hàng thứ hai, lối ra của phòng trống nhanh gấp 99 lần, và kết quả là hoà. Ở hàng thứ ba, nó nhanh gấp một nghìn lần, và thắng mười trên một. Hàng thứ tư là ngôi nhà ở trên.

Hình dạng hiếm ở trang mở đầu phải nhanh đến đâu? Phần của nó là 0,5 %, và 95 % sản phẩm đến từ nó. Vậy phần nhân với tốc độ của nó gấp 19 lần của A:
$$ \frac{\qty{0.005}{} \times k_\mathrm{B}}{\qty{0.995}{} \times k_\mathrm{A}} = \frac{95}{5}, \qquad \frac{k_\mathrm{B}}{k_\mathrm{A}} = 19 \times 199 = 3781. $$
Một thừa số gần bốn nghìn nghe thật dữ dội. Mục sau sẽ cho bạn thấy đó chỉ là 20 kJ/mol chênh lệch giữa hai ngọn đồi, và đó là một con số bình thường.

## Từ căn phòng đến phân tử {#sec:cuh-rooms-to-molecules}

Bây giờ hãy thay các từ. Một căn phòng là một thung lũng, chẳng hạn một [[conformer|cấu dạng bền]] của một phân tử. Cánh cửa là ngọn đèo giữa hai cấu dạng. Lối ra là một phản ứng mà hình dạng này làm được, qua ngọn đèo của riêng nó. Đứng bên ngoài là các sản phẩm.

| Trong ngôi nhà | Trong cái bình |
| --- | --- |
| khách ở phòng A và ở phòng B | nồng độ của hai hình dạng A và B |
| cánh cửa | A ⇌ B, một lần xoay hoặc một lần lật |
| lối ra của A, lối ra của B | các hằng số $k_\mathrm{A}$ và $k_\mathrm{B}$ của hai phản ứng |
| những người ở ngoài, không quay lại | các sản phẩm, gọi là P~A~ và P~B~ |

Phải có ba điều đúng thì bạn mới được đếm như thế. Một, cánh cửa nhanh hơn nhiều so với cả hai lối ra. Khi ấy các hình dạng giữ được cân bằng trong suốt lần chạy. Hai, không ai quay vào, tức là sản phẩm đã tạo thành thì ở lại mãi. Ba, hai nhóm người ở ngoài phải khác nhau. Nếu cả hai lối ra cho cùng một sản phẩm, bạn không phân biệt được chúng.

Điều kiện thứ nhất có hiếm khi đúng không? Không, đó là trường hợp thông thường. Một liên kết đơn xoay nhiều tỉ lần trong một giây, vì ngọn đồi của nó chỉ cao 10 đến 20 kJ/mol. Một phản ứng mà bạn theo dõi được bằng đồng hồ thì mất nhiều giây hoặc nhiều giờ. Giữa hai hình dạng chỉ khác nhau một lần xoay, cánh cửa gần như lúc nào cũng mở rộng. Với những lần lật qua ngọn đồi cao thì khác, và với hai dạng của một chất xúc tác phải buông ra một thứ gì đó trước đã thì cũng khác. @sec:cuh-between nói về các trường hợp ấy.

Một lời cảnh báo về hình ảnh này. Khách có thể thích một căn phòng. Phân tử thì không thích và không chọn gì cả. Một phân tử lúc này ở hình dạng B và lát sau ở hình dạng A, vì nó bị va phải. Và không phân tử nào "đợi ở A cho đến lượt mình". Nếu bạn hỏi một phân tử của sản phẩm P~B~ xem trước đây nó ở đâu, câu trả lời là: phần lớn cuộc đời ở A, và khoảnh khắc cuối cùng ở B.

::: check chk:two-rooms-and-two-exits
@fig:cuh-check-who-leaves-where có ba ngôi nhà. Trong mỗi hình, phần của các phòng ghi ở trong phòng, và con số ở một lối ra cho biết mỗi phút có bao nhiêu trong 100 người của phòng ấy đi ra.

1. Lúc cuối, bạn tìm được tỉ số nào ở bên ngoài nhà X?
2. Ở nhà Y, chỗ cánh cửa là một bức tường. Khi mọi người đã ra hết, bạn tìm được tỉ số nào?
3. Ở nhà Z, hai lối ra như nhau. Tỉ số bên ngoài có cho bạn biết phần của hai phòng không?
4. Ở nhà X, bạn hỏi những người đứng ngoài lối ra của B: "Phần lớn buổi tối bạn ở phòng nào?" Họ trả lời thế nào?
:::

::: figure fig:cuh-check-who-leaves-where {fig=o3-09-check-who-leaves-where width=1}
Dành cho các câu tự kiểm tra. Nhà X và nhà Z có cửa rộng. Nhà Y có một bức tường.
:::
