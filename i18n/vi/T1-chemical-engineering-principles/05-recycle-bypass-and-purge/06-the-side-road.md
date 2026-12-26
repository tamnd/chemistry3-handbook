---
title: Đường vòng bên cạnh
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/06-the-side-road.md
source_hash: 57ddbac6
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước vòi sen nóng quá. Bạn không chạy xuống tầng hầm để chỉnh nồi hơi. Bạn cho thêm chút nước lạnh, không qua nồi hơi, và nó gặp nước nóng ngay trước tay bạn. Bạn vừa làm gì vậy? Bạn vừa mở một đường vòng.

## Đi qua bên cạnh cái hộp {#sec:rec-past-the-box}

::: definition def:rec-bypass (Dòng đi tắt) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Dòng đi tắt** là phần của một dòng được dẫn qua bên cạnh một cái hộp, rồi trộn với thứ đi ra khỏi hộp ấy.
:::

::: figure fig:rec-side-road {fig=t1-05-side-road width=1}
Một dàn lạnh làm khô không khí, và một phần không khí đi vòng qua bên cạnh. Sau dàn lạnh, hai phần gặp nhau. Các con số là số gam nước cho mỗi kilôgam không khí khô.
:::

Đã xây một cái hộp cho một việc, sao lại có người cho dòng đi vòng qua nó? Vì phần lớn các hộp chỉ làm giỏi một điều. Dàn lạnh làm khô không khí đến mức mà độ lạnh của nó cho phép. Bạn bảo nó dừng ở nửa chừng thì nó không nghe. Nếu bạn cần không khí khô vừa phải, hãy để dàn lạnh làm trọn việc của nó với một phần không khí, rồi trộn phần kia vào (@fig:rec-side-road).

Cách này còn nhanh nữa. Van trên đường vòng có tác dụng trong một giây. Còn dàn lạnh, nồi hơi hay thiết bị phản ứng thì phải mất nhiều phút mới tìm được trạng thái dừng mới.

Bạn đã giải một nhà máy như thế rồi. Trong nhà máy nước quả của Chương 3, cứ 1000 kg thì có 124 kg đi vòng qua nồi cô đặc, và chúng mang theo mùi thơm của quả tươi. Khi ấy ta bắt đầu bằng đường bao quanh toàn bộ. Bây giờ ta làm được nhanh hơn.

## Đòn bẩy {#sec:rec-lever}

::: example ex:rec-air-side-road (Bao nhiêu không khí đi vòng qua dàn lạnh?)
*Câu hỏi.* Vào một ngày nóng ẩm, một căn phòng nhận không khí có 18,8 g nước cho mỗi kilôgam không khí khô. Dàn lạnh để lại trong đó 7,6 g. Căn phòng cần 12,0 g. Phần không khí đi vòng qua dàn lạnh là bao nhiêu? Các con số do chúng tôi chọn.

*Cơ sở tính toán:* 1 kg không khí khô. Không khí khô đi qua cả hai đường mà không đổi, nên ta đếm theo nó. Phần $b$ đi vòng qua dàn lạnh.

*Nước ở điểm trộn:*
$$ \qty{18.8}{}\,b + \qty{7.6}{}\,(1 - b) = \qty{12.0}{} . $$

*Giải ra:*
$$ b = \frac{\qty{12.0}{} - \qty{7.6}{}}{\qty{18.8}{} - \qty{7.6}{}} = \frac{\qty{4.4}{}}{\qty{11.2}{}} = \qty{0.393}{} . $$

*Kiểm tra bằng đường bao quanh toàn bộ,* mà ta chưa dùng đến. Từ mỗi kilôgam đi qua nó, dàn lạnh lấy ra $18{,}8 - 7{,}6 = 11{,}2$ g, và có 0,607 kg đi qua nó. Vậy là 6,8 g. Tính chung cả hai đường thì $18{,}8 - 12{,}0 = 6{,}8$ g đã mất đi. Khớp.
:::

Vậy 39 phần trăm không khí đi đường vòng. Phân số ấy trông có quen không? Tử số là quãng từ không khí khô đến đích của bạn. Mẫu số là quãng từ không khí khô đến không khí ẩm.

::: figure fig:rec-side-road-as-a-lever {fig=t1-05-side-road-as-a-lever width=1}
Vẫn phép tính ấy, vẽ thành cái bập bênh. Không khí ẩm ngồi ở một đầu, không khí khô ở đầu kia, và đích là chỗ đỡ tấm ván. Bên nặng hơn có cánh tay ngắn hơn.
:::

Hãy nghĩ đến cái bập bênh ở sân chơi (@fig:rec-side-road-as-a-lever). Em bé nhẹ ngồi tận ngoài đầu, em nặng ngồi gần giữa, và tấm ván nằm ngang. Ở đây hai em bé là hai dòng. Đích nằm gần không khí khô hơn, nên cần nhiều không khí khô hơn. Quy tắc này dùng được mỗi khi hai dòng trộn vào nhau, dù bạn đếm thứ gì: đường, muối hay argon. Với nước ấm và nước lạnh thì nó dùng được cho nhiệt độ, miễn là cả hai cùng là một chất lỏng và không mất nhiệt ra ngoài.

Nó còn cho biết điều gì *không* làm được. Hỗn hợp luôn nằm giữa hai đầu. Nếu căn phòng cần 6 g thì chẳng đường vòng nào trên đời giúp được bạn. Bạn cần một dàn lạnh lạnh hơn.

## Quay về, đi vòng, đi luôn {#sec:rec-three-roads}

::: figure fig:rec-three-roads-compared {fig=t1-05-three-roads-compared width=1}
Ba chỗ rẽ nhánh trông giống nhau. Dòng tuần hoàn quay về, dòng đi tắt đi vòng qua bên cạnh, dòng xả đi luôn.
:::

Nhìn một chỗ ống rẽ nhánh, bạn không biết được nó để làm gì. Hãy lần theo mũi tên đến tận cuối (@fig:rec-three-roads-compared). Nó có trở về một điểm nằm *trước* cái hộp không? Thế thì đó là dòng tuần hoàn, và bạn hỏi thứ gì sẽ tích lại. Nó có gặp lại dòng chính ở *sau* cái hộp không? Thế thì đó là dòng đi tắt. Trong đó không có gì tích lại, vì không có gì đi vòng tròn. Bạn hỏi đến đòn bẩy. Nó có đi ra và không bao giờ trở lại không? Thế thì đó là dòng xả, và bạn hỏi thứ gì đi ra cùng nó.

Một dòng có thể mang hai trong ba cái tên ấy. Nếu dòng xả của nhà máy này là nguyên liệu của nhà máy kế bên thì tên nào đúng còn tuỳ bạn vẽ đường bao ở đâu.

::: figure fig:rec-check-lever {fig=t1-05-check-lever width=1}
Câu hỏi tự kiểm tra. Nước giếng mặn quá. Một bộ lọc mịn lấy đi gần hết muối, và một phần nước đi vòng qua nó. Bao nhiêu?
:::

::: check chk:rec-side-road
1. Đọc các con số trong @fig:rec-check-lever. Phần nước đi vòng qua bộ lọc là bao nhiêu?
2. Một phần tư nguyên liệu đi vòng qua một thiết bị phản ứng, và thiết bị này dùng 20 phần trăm lượng đi vào nó. Bao nhiêu phần của toàn bộ nguyên liệu được dùng?
3. Trong @ex:rec-air-side-road, đích là 9 g. Khi ấy không khí đi vòng qua dàn lạnh nhiều hơn hay ít hơn? Trả lời mà không tính, rồi mới tính.
4. Vì sao không sợ argon tích lại trong một dòng đi tắt?
:::
