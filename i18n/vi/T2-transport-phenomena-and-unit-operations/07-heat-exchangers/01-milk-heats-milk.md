---
title: Sữa đun nóng sữa
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/01-milk-heats-milk.md
source_hash: b0102f77
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai dòng lớn bằng nhau đứng ở hai bên một bức vách. Dòng nóng có 60 °C, dòng lạnh 20 °C. Trước khi có gì chảy, bạn được chọn một điều: chúng bắt đầu ở cùng một đầu hay ở hai đầu đối nhau?

## Cùng chiều {#sec:hxr-together}

Hãy cho chúng bắt đầu ở cùng một đầu. Cách này gọi là *chảy cùng chiều*. Ở cửa vào, độ chênh giữa chúng là 40 K, và nhiều nhiệt đi qua. Dòng nóng nguội đi, dòng lạnh ấm lên. Vì thế cứ mỗi mét, độ chênh lại nhỏ đi. Sau vài mét, một dòng có 45 °C và dòng kia 35 °C. Sau nhiều mét, cả hai đều 40 °C, và không còn gì xảy ra nữa.

::: figure fig:hxr-two-ways-through-one-pipe {fig=t2-07-two-ways-through-one-pipe width=1}
Hai dòng bằng nhau, 60 và 20 °C, dọc theo cùng một bức vách. Trái: chúng xuất phát cùng nhau và gặp nhau ở 40 °C. Phải: chúng chạy ngược chiều, và dòng lạnh đi ra còn ấm hơn dòng nóng lúc đi ra. Tính cho một bức vách có ba đơn vị truyền (@sec:hxr-units).
:::

Đó là mức giữa mà ai cũng nghĩ đến. Nửa trái của @fig:hxr-two-ways-through-one-pipe cho thấy điều này. Vách dài hơn cũng chẳng giúp gì, vì những mét cuối không còn độ chênh nào.

## Ngược chiều {#sec:hxr-against}

Bây giờ hãy quay một trong hai dòng lại. Nước lạnh đi vào ở chỗ nước nóng đi ra.

::: definition def:hxr-counter-flow (Dòng ngược chiều) {lean="none: một định nghĩa"}
Hai dòng là **dòng ngược chiều** khi chúng chạy dọc hai mặt của cùng một bức vách theo hai hướng đối nhau. Chúng tôi nói gọn là *ngược chiều*.
:::

Hãy đi theo nước lạnh. Lúc vào, nó gặp thứ nước nóng đã gần cạn nhiệt. Nước này có thể chỉ còn 30 °C, nhưng 30 vẫn hơn 20, nên nước lạnh ấm lên. Đi thêm một mét, nó có 25 °C và gặp nước 35 °C. Mỗi mét đưa nó đến chỗ nước nóng hơn. Ở cửa ra, nó gặp dòng nóng còn mới nguyên 60 °C. Vì thế nó có thể đi ra với 50 °C, trong khi dòng nóng đi ra với 30 °C (@fig:hxr-two-ways-through-one-pipe, bên phải).

*Dòng lạnh đi ra nóng hơn dòng nóng đi ra.* Không có quy luật nào bị phá vỡ. Ở từng chỗ một, nhiệt vẫn đi từ nước nóng hơn sang nước lạnh hơn. Hai cửa ra không ở cùng một chỗ, nên chẳng ai so chúng với nhau ở đó.

Đây là câu trả lời cho câu hỏi ở trang đầu. Với vách dài hơn, nước lạnh đạt 56 °C, rồi 58 °C, và cứ thế. Bạn chịu trả bao nhiêu thì nó đến gần 60 °C bấy nhiêu, nhưng không bao giờ vượt qua. Không có chỗ nào cho nó bước nốt bước cuối, vì ở đó không có gì nóng hơn 60 °C.

::: figure fig:hxr-slide-the-area {fig=t2-07-hxr-slide-the-area width=1 interactive=hxr-slide-the-area}
Hai nhiệt độ dọc theo vách, cho cả hai cách chạy. Trên màn hình, một thanh trượt thay đổi diện tích vách và một thanh thay đổi lưu lượng nước lạnh. Hãy tìm một cách đặt để dòng cùng chiều thắng. Do tính ra.
:::

## Độ chênh không tắt {#sec:hxr-step}

Vì sao đổi chiều lại thay đổi nhiều đến thế? Hãy chỉ nhìn độ chênh, bỏ các nhiệt độ đi (@fig:hxr-step-stays-alive).

::: figure fig:hxr-step-stays-alive {fig=t2-07-step-stays-alive width=1}
Độ chênh giữa hai dòng dọc theo vách, cho cùng hai dòng ấy và cùng bức vách ấy. Khi cùng chiều, độ chênh bắt đầu ở 40 K rồi tắt dần. Khi ngược chiều, chỗ nào cũng là 10 K. Do tính ra.
:::

Khi cùng chiều, mét đầu tiên làm gần hết công việc, còn mét cuối chỉ là thép. Khi ngược chiều, mét nào cũng làm việc như nhau. Độ chênh nhỏ, nhưng từ đầu này đến đầu kia chỗ nào cũng có. Hình ảnh này sẽ trở lại trong nhiều chương. *Đừng tiêu hết cả độ chênh một lúc. Hãy trải nó ra.*

::: example ex:hxr-dairy (Ai trả tiền cho sữa nóng?)
Trong một nhà máy, mỗi giây có một kilôgam sữa đi từ 4 lên 74 °C. Nhiệt dung của sữa vào khoảng 3,9 kJ/(kg K). Nhà máy phải mua bao nhiêu nhiệt, nếu 80, 90 hay 95 % nhiệt quay về từ sữa nóng?

*Toàn bộ.* Sữa có $C = 1\times3{,}9 = 3{,}9$ kW/K, và lượng nhiệt là $3{,}9\times70 = 273$ kW.

*Có thiết bị trao đổi nhiệt.* Nếu 90 % quay về thì sữa lạnh ấm thêm $0{,}90\times70 = 63$ K, lên đến 67 °C. Bộ đun làm nốt 7 K cuối, và tốn $3{,}9\times7 = 27$ kW.

*Độ chênh.* Sữa nóng đến với 74 °C và gặp sữa 67 °C. Ở đầu kia, nó có $74 - 63 = 11$ °C và gặp sữa 4 °C. Vậy độ chênh là 7 K ở cả hai đầu, và ở mọi chỗ giữa hai đầu cũng là 7 K.

| Phần quay về | Phải mua, kW | Độ chênh, K |
| ---: | ---: | ---: |
| không | 273 | |
| 80 % | 55 | 14 |
| 90 % | 27 | 7 |
| 95 % | 14 | 3,5 |

*Nhìn lại.* Thứ mà nhà máy mua chính là độ chênh, nhân với 3,9 kW/K. Độ chênh còn một nửa thì hoá đơn còn một nửa. Nhưng sức đẩy của nhiệt cũng còn một nửa, nên các tấm phải lớn hơn. Lớn hơn bao nhiêu thì @sec:hxr-units sẽ nói. Sữa nóng đi ra với 11 °C chứ không phải 4 °C, nên nhà máy còn phải mua 27 kW ấy thêm một lần nữa, dưới dạng lạnh.
:::

Đây là các con số cho một cỗ máy có đồng hồ đo và có quy định của nó. Một nhà máy giữ sữa ở 72 đến 75 °C trong 15 đến 20 giây [@tetrapakheat2026]. Các con số của chương này không nói gì về việc xử lí sữa ở nhà.

## Máu sưởi ấm máu {#sec:hxr-leg}

Một con chim cánh cụt đứng trên băng. Bàn chân nó cần máu, và máu đến từ một cơ thể phải giữ ấm. Nếu máu đi thẳng xuống rồi quay về với nhiệt độ của băng, con chim sẽ sưởi ấm mặt đất Nam Cực.

::: figure fig:hxr-penguin-foot {fig=t2-07-penguin-foot width=1}
Chân chim như một thiết bị trao đổi nhiệt. Máu ấm đi xuống, máu lạnh đi lên ngay bên cạnh. Bàn chân vẫn lạnh, còn nhiệt ở lại trong cơ thể. Hình vẽ, với nhiệt độ bịa ra.
:::

Nhiều loài chim có cách khác. Trong chân chúng, các mạch đưa máu xuống nằm sát các mạch đưa máu về [@wikipediacountercurrent2026]. Máu trên đường xuống nhường nhiệt cho máu trên đường lên (@fig:hxr-penguin-foot). Bàn chân nhận máu mát, còn cơ thể lấy lại nhiệt của mình. Ở chim cánh cụt, một bó mạch tương tự nằm trong cánh. Bàn chân chỉ ấm hơn băng một chút, nên nó chẳng có bao nhiêu nhiệt để mất.

## Bốn hình dạng, một ý {#sec:hxr-shapes}

Trong nhà máy sữa, bức vách là một chồng tấm, với các khe từ 1,3 đến 1,5 mm [@wikipediaplateexchanger2026]. Năm 1923, Richard Seligman làm một thiết bị như thế mà các nhà máy sữa và nhà máy bia dùng được [@wikipediaplateexchanger2026]. Một bằng sáng chế của Đức về thiết bị dạng tấm thì cũ hơn, từ năm 1878 [@tetrapakheat2026].

::: figure fig:hxr-shell-and-tubes {fig=t2-07-shell-and-tubes width=1}
Thiết bị vỏ và ống, được cắt ra. Một dòng đi qua một bó ống. Dòng kia chạy quanh các ống ở trong vỏ. Các tấm chắn ngang vỏ bắt nó chạy qua chạy lại.
:::

Trong nhà máy hoá chất, phần lớn các bức vách là ống. Một bó ống nằm trong một cái vỏ rộng (@fig:hxr-shell-and-tubes). Ống chịu áp suất tốt hơn tấm phẳng, và ống nào rò thì có thể bịt hai đầu lại. Cái giá phải trả là chiều chảy. Trong vỏ, có đoạn dòng chạy cắt ngang các ống, nên nó không hoàn toàn ngược chiều, và mất đi một chút lợi.

::: figure fig:hxr-plates-shell-spiral {fig=t2-07-plates-shell-spiral width=1}
Bốn hình dạng với cùng một ý: hai ống lồng vào nhau, vỏ và ống, các tấm, và một đường xoắn ốc. Ở mỗi hình, hãy tìm bức vách trước, rồi tìm hai chiều chảy.
:::

Các hình dạng khác trong @fig:hxr-plates-shell-spiral làm cùng một việc với những bức vách khác. Khi thấy một hình dạng mới, hãy hỏi hai câu. Bức vách ở đâu? Và hai dòng chạy cùng chiều, ngược chiều hay cắt ngang nhau?

::: figure fig:hxr-check-which-direction {fig=t2-07-check-which-direction width=1}
Bốn cặp đường cong dọc theo một bức vách. Nhiệt đi từ dòng đỏ sang dòng xanh. Hai trong bốn cặp không thể có thật.
:::

::: check chk:milk-heats-milk
1. Hãy nhìn @fig:hxr-check-which-direction. Hai cặp nào không thể có, và vì sao? Trong các cặp có thể, cặp nào là cùng chiều?
2. Nước nóng vào với 80 °C, và nước lạnh có cùng lưu lượng vào với 10 °C. Nhiệt độ cao nhất của nước lạnh là bao nhiêu khi cùng chiều, và bao nhiêu khi ngược chiều?
3. Trong một nhà máy sữa, 95 % nhiệt quay về thay cho 90 %. Hoá đơn tiền nhiệt giảm bao nhiêu?
:::
