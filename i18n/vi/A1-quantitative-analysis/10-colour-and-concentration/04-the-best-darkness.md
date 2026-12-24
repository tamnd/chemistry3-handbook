---
title: Độ tối tốt nhất
source: content/A1-quantitative-analysis/10-colour-and-concentration/04-the-best-darkness.md
source_hash: e12ded69
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có đúng ánh sáng, một khe hẹp và một mẫu trắng tốt. Trong cuvette là mẫu của bạn. Nó nên tối đến đâu? Tối hết mức, để có nhiều cái mà đo? Hay trong hết mức, để có nhiều ánh sáng đến nơi?

## Quá trong và quá tối {#sec:bee-valley}

Hãy nhìn ba mẫu trong @fig:bee-too-clear. Lần nào cũng là cùng một cái máy, và kim của nó run một chút, cũng chừng ấy: nửa phần trăm của toàn bộ ánh sáng.

::: figure fig:bee-too-clear {fig=a1-10-too-clear-too-dark width=1}
Ba mẫu, bên cạnh mỗi mẫu là một mẫu có ít chất màu hơn 10 phần trăm, và một cái máy mà ánh sáng rung 0,5 phần trăm của toàn bộ ánh sáng. Bên trái: cả hai ánh sáng đều gần 100, và sự rung che mất khác biệt. Bên phải: cả hai đều gần 0, và nó lại che mất. Ở giữa thì hai cái đứng cách nhau rõ ràng.
:::

Trong mẫu *trong*, gần như toàn bộ ánh sáng đi qua. 10 phần trăm chất màu bị thiếu làm ánh sáng đổi từ 89,1 thành 90,2. Đó là một khác biệt bằng một giữa hai con số lớn, và sự rung nuốt mất nó.

Trong mẫu *tối*, gần như không có ánh sáng đi qua. 10 phần trăm bị thiếu làm ánh sáng đổi từ 1,0 thành 1,6. Trong một căn phòng tối, mỗi lỗi nhỏ là một phần lớn của những gì bạn thấy.

Giữa hai cái phải có một chỗ tốt nhất. Bạn có thể tìm ra nó mà không cần lí thuyết nào. Hãy lấy một cái máy sai 0,5 trong 100 phần ánh sáng, và cho nó nhìn hết độ hấp thụ này đến độ hấp thụ khác.

::: example ex:bee-best-range (Giá của nửa phần trăm)
*Ở $A = 1$.* Ánh sáng là 10,0 phần trăm. Nếu máy nói 9,5 thì chúng ta tính ra 1,022, và nếu nó nói 10,5 thì được 0,979. Vậy chúng ta sai 0,022, và đó là 2,2 phần trăm của lượng chất.

*Ở $A = 0{,}05$.* Ánh sáng là 89,1 phần trăm. Từ 88,6 và 89,6 chúng ta tính ra 0,0525 và 0,0476. Như thế chỉ sai 0,0024. Nhưng 0,0024 là 4,9 phần trăm của 0,05.

*Ở $A = 2$.* Ánh sáng là 1,0 phần trăm. Từ 1,5 và 0,5 chúng ta tính ra 1,82 và 2,30. Với một bước nhỏ, quy tắc ở dưới cho 10,9 phần trăm, còn ở đây bước ấy không còn nhỏ nữa: hai bên lệch 9 và 15 phần trăm.

*Ở $A = 0{,}434$.* Ánh sáng là 36,8 phần trăm, sai số là 0,0059, và đó là 1,36 phần trăm. Không chỗ nào khác có sai số nhỏ hơn.
:::

Hãy nối các điểm lại, và bạn có một thung lũng (@fig:bee-valley). Đáy của nó rộng và bằng phẳng. Từ $A = 0{,}2$ đến $A = 0{,}8$ cái giá dưới 1,8 phần trăm, và từ 0,1 đến 1 thì dưới 2,8 phần trăm. Bên ngoài, các vách dựng đứng. Vì thế có quy tắc cũ: *giữ độ hấp thụ trong khoảng từ 0,1 đến 1.*

::: figure fig:bee-valley {fig=a1-10-best-darkness width=1}
Sai số tương đối của nồng độ, khi ánh sáng sai 0,5 phần trăm của toàn bộ ánh sáng. Điểm thấp nhất ở $A = 0{,}434$. Phía dưới là cũng điều ấy cho một cái máy tốt hơn, với 0,28 phần trăm. Thung lũng nằm sâu hơn và có đáy ở cùng một chỗ. Được tính ra.
:::

Công thức đằng sau đường cong thì ngắn. Nếu ánh sáng có sai số $\Delta T$ thì với những sai số nhỏ

$$ \frac{\Delta c}{c} = \frac{\Delta A}{A} = \frac{\qty{0.434}{}\,\Delta T}{T \cdot A} . $$ {#eq:bee-valley}

Hãy đọc phân số này như một câu. Tích $T \cdot A$ đứng ở dưới. Trong một mẫu trong thì $A$ nhỏ, và trong một mẫu tối thì $T$ nhỏ. Cả hai đều tai hại, và chỗ tốt nhất là chỗ mà tích của chúng lớn nhất. @exr:bee-best-darkness tìm ra nó bằng một đạo hàm.

## Chỗ tốt nhất ở đâu {#sec:bee-best-darkness}

Bạn sẽ đọc thấy "độ hấp thụ tốt nhất là 0,434" trong nhiều cuốn sách. Bây giờ bạn thấy được cái gì đứng sau câu ấy: một cái máy có sai số là *cùng một lượng ánh sáng* ở mọi độ tối. Một sai số như thế đến từ một thang đo mà có người đọc, hoặc từ nhiễu điện trong đầu dò. Đó là sai số chính của các máy ngày xưa, và ngày nay vẫn thế trong một máy đo quang rẻ tiền.

Trong một cái máy tốt, nhiễu ở chính ánh sáng thì lớn hơn. Ánh sáng đến theo từng photon, và một máy đếm chờ $N$ photon thì nhận được $N \pm \sqrt{N}$ photon. Trong bóng tối có ít photon, nhưng cũng ít nhiễu. Thung lũng dời sang bên phải. Harvey cho 0,96 làm đáy của nó, và từ 0,5 đến 2 thì ít thay đổi [@harveyac21spec].

Có một sai số thứ ba, và nó thường là lớn nhất. Bạn lấy cuvette ra rồi đặt lại. Nó đứng hơi lệch, hoặc trên nó có dấu tay. Điều này làm ánh sáng đổi đi cùng một *phần* ở mọi độ tối, và vì thế nó làm độ hấp thụ sai cùng một lượng. Nó làm hại các mẫu nhạt nhiều nhất, và một mẫu tối hơn thì che nó đi [@harveyac21spec].

Vậy con số 0,434 không phải là một định luật của tự nhiên. Nó là câu trả lời cho câu hỏi "máy của tôi có loại sai số nào?". Quy tắc "từ 0,1 đến 1" giữ cho bạn khỏi rắc rối với cả ba. Nếu máy của bạn có sai số thứ hai hoặc thứ ba thì nửa trên của khoảng này là nửa tốt hơn.

## Hai lối ra {#sec:bee-way-out}

Một mẫu quá tối: $A = 2{,}3$, và nửa phần trăm ánh sáng làm mất 19 phần trăm của kết quả. Bạn làm gì?

::: figure fig:bee-thin-or-short {fig=a1-10-thin-it-or-shorten-it width=1}
Hai lối ra khỏi bóng tối. Phía trên, một phần mẫu và bốn phần nước. Phía dưới, cũng mẫu ấy trong một cuvette 2 mm. Cả hai có độ hấp thụ 0,46. Chỉ cách thứ nhất thêm một bước với pipette.
:::

*Pha loãng nó.* Một phần mẫu và bốn phần nước cho một phần năm, và $A = 0{,}46$. Việc này tốn một cái pipette và một cái bình, chừng 0,2 phần trăm. *Hoặc rút ngắn quãng đường.* Một cuvette 2 mm cho cũng 0,46 ấy mà không thêm gì vào. Định luật ở @eq:bee-beer-lambert không quan tâm bạn làm thừa số nào nhỏ đi. Nhưng chất màu thì có thể quan tâm. Một số chất màu thay đổi khi bị pha loãng (@sec:bee-bends), và với chúng thì cuvette ngắn là cách trung thực.

Còn một mẫu quá trong, $A = 0{,}02$? Quãng đường cũng có thể dài hơn. Trong một cuvette 10 cm độ hấp thụ là 0,20, và cái giá giảm từ 11 xuống 1,7 phần trăm. Nếu không làm được như thế, bạn phải gom chất ấy lại: cho nước bay đi, hoặc bắt chất màu lên một cái gì đó. Chương 7 làm việc này bằng một cái lọc và Tập A2 bằng những công cụ khác.

::: figure fig:bee-where {fig=a1-10-where-am-i width=1}
Bốn mẫu trên thung lũng, với sai số 0,5 phần trăm của toàn bộ ánh sáng. A và D không nên đo như chúng đang có. B ở chỗ tốt nhất, và C thì tốt.
:::

Thói quen của một nhà phân tích giỏi là một thói quen nhỏ. Hãy nhìn độ hấp thụ *trước khi* bạn tin nồng độ. Một chương trình cho nồng độ với bốn chữ số ở $A = 0{,}35$, và ở $A = 3{,}5$ nó cũng làm thế.

::: check chk:bee-what-to-do
@fig:bee-check-todo cho thấy hai mẫu trên thang đo.

1. Mẫu thứ nhất có $A = 2{,}3$ trong một cuvette 1 cm. Bạn có nước, một pipette 5 mL, các bình 25 và 50 mL, và một cuvette 2 mm. Hãy nêu hai việc bạn có thể làm.
2. Mẫu thứ hai có $A = 0{,}02$. Một người bạn nói: "Pha loãng nó đi, thế thì dễ nhìn xuyên qua hơn." Bạn nói gì?
3. Một cái máy cho 0,434 với mọi mẫu bạn đặt vào. Bạn có tin nó không?
:::

::: figure fig:bee-check-todo {fig=a1-10-check-what-to-do width=1}
Dùng cho phần kiểm tra. Thanh rộng là khoảng từ 0,1 đến 1.
:::
