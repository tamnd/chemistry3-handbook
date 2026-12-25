---
title: Một cái vách và một cái van
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/04-a-wall-and-a-valve.md
source_hash: 8db018a9
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nhà máy nào cũng có hai thứ trông như chẳng làm gì cả. Một là cái vách có hai dòng chảy ở hai bên. Hai là cái van: một cái ống hơi hẹp lại ở một chỗ. Thứ thứ nhất có thể tiết kiệm nhiều năng lượng hơn hầu hết các máy móc trong nhà máy. Thứ thứ hai làm một dòng thay đổi hẳn, mà cuốn sổ thứ hai của nó thì trống trơn.

## Hai dòng không bao giờ chạm nhau {#sec:enf-exchanger}

Một nhà máy sữa đun nóng sữa, giữ nóng một lúc ngắn để diệt vi khuẩn, rồi làm lạnh lại. Vậy là trước thì cần nóng, sau thì cần lạnh. Bạn có thấy ở đây làm được gì không?

::: figure fig:enf-two-streams-one-wall {fig=t1-08-two-streams-one-wall width=1}
Một bộ trao đổi nhiệt. Hai dòng chảy qua nhau, ở giữa có một cái vách. Nếu đường bao đi quanh tất cả thì không có nhiệt nào đi qua đường bao. Nếu nó đi quanh một dòng thì nhiệt qua vách cũng đi qua nó.
:::

*Bộ trao đổi nhiệt* là một cái hộp có vách ở trong. Dòng nóng cho vách nhiệt, dòng lạnh nhận lấy, và không một giọt nào lẫn vào nhau. Hãy nhìn đường bao trong @fig:enf-two-streams-one-wall. Quanh cả cái hộp thì $\dot Q$ bằng không, vì nhiệt ở lại bên trong. Vậy dòng này mất đi bao nhiêu thì dòng kia được thêm bấy nhiêu:
$$ \dot m_\mathrm{hot}\,(h_\mathrm{hot,in} - h_\mathrm{hot,out}) = \dot m_\mathrm{cold}\,(h_\mathrm{cold,out} - h_\mathrm{cold,in}) . $$ {#eq:enf-exchanger}

Đây vẫn là trò chơi cũ của Chương 3. Đường bao quanh tất cả không thấy chuyện gì xảy ra giữa các phần. Đường bao quanh một dòng thì thấy.

::: example ex:enf-milk (Sữa hâm sữa)
*Câu hỏi.* Sữa ở 4 °C phải lên đến 72 °C. Một kilôgam cần bao nhiêu nhiệt? Và cần bao nhiêu khi sữa đi ra trao lại chín phần mười? Nhiệt dung là 3,9 kJ/(kg K). Tất cả là số tròn của chúng tôi.

*Không có bộ trao đổi nhiệt:*
$$ \qty{3.9}{kJ/(kg.K)} \times \qty{68}{K} = \qty{265}{kJ/kg} . $$

*Có bộ trao đổi nhiệt.* Sữa lạnh chảy dọc theo vách trước, và ở phía bên kia là sữa nóng đã xong việc. Chín phần mười của 68 K là 61,2 K. Vậy sữa lạnh rời bộ trao đổi ở $4 + 61{,}2 = 65{,}2$ °C. Bộ đun chỉ phải làm phần còn lại, từ 65,2 lên 72 °C:
$$ \qty{3.9}{kJ/(kg.K)} \times \qty{6.8}{K} = \qty{26.5}{kJ/kg} . $$

*Kiểm tra* bằng dòng kia. Sữa nóng mất đúng bằng phần sữa lạnh nhận: nó đi ra ở $72 - 61{,}2 = 10{,}8$ °C.

*Nhìn lại.* Chỉ còn một phần mười lượng nhiệt phải trả tiền. Và sữa đã gần lạnh trở lại, nên việc làm lạnh cũng chỉ tốn một phần mười. Một cái vách đã bớt tiền ở cả hai hoá đơn.
:::

::: figure fig:enf-milk-warms-milk {fig=t1-08-milk-warms-milk width=1}
Nhà máy sữa của @ex:enf-milk. Dải đỏ rộng chạy vòng tròn bên trong nhà máy. Chỉ một dải mảnh đi vào từ bên ngoài.
:::

Sữa lạnh có thể ấm quá mức nửa đường không? Hai dòng lớn bằng nhau. Nếu nghĩ đến một hỗn hợp, bạn chờ đợi 38 °C, ở chính giữa 4 và 72. Nhưng hai dòng có trộn vào nhau đâu. Kết quả tuỳ ở chỗ chúng chảy theo chiều nào.

::: figure fig:enf-enthalpy-handed-over {fig=t1-08-enthalpy-handed-over width=1}
Nhiệt độ dọc theo vách khi hai dòng bằng nhau. Bên trái, cả hai chảy cùng chiều: khéo nhất thì chúng gặp nhau ở chính giữa. Bên phải, chúng chảy ngược chiều: ở chỗ nào dòng nóng cũng nóng hơn một chút, và dòng lạnh có thể đi ra gần nóng bằng lúc dòng nóng đi vào.
:::

Khi cả hai chảy cùng chiều (@fig:enf-enthalpy-handed-over, bên trái), hai nhiệt độ tiến lại gần nhau, và đến 38 °C là hết. Khi chúng chảy ngược chiều, trên đường đi sữa lạnh gặp sữa mỗi lúc một nóng hơn. Dọc suốt cái vách, lúc nào cũng còn một chênh lệch nhỏ để đẩy nhiệt đi. Vì vậy bộ trao đổi nhiệt có thể đạt đến 90 phần trăm và hơn nữa. Nó chỉ cần dài hơn. Dài bao nhiêu thì bạn sẽ học ở Tập T2.

Cơ thể sống cũng làm như vậy. Trong chân một con vịt đứng trên băng, máu ấm đi xuống chảy sát bên máu lạnh đi lên.

## Nhiệt đi vào mà không có gì đi ra {#sec:enf-houston}

::: figure fig:enf-exchanger-with-closed-doors {fig=t1-08-exchanger-with-closed-doors width=1}
Bộ trao đổi nhiệt ở Houston năm 2008, viết thành sổ. Hơi nước mang nhiệt vào. Hai lối ra ở phía bên kia đều đóng. Cuốn sổ thứ hai nói gì?
:::

Sáng ngày 11 tháng 6 năm 2008, trong một nhà máy cao su tổng hợp ở Houston, bang Texas, người ta cho hơi nước chạy qua các ống của một bộ trao đổi nhiệt để làm sạch ống. Ở phía bên kia của vách, trong phần vỏ, vẫn còn ammonia lỏng. Vì một việc sửa chữa hôm trước, lối từ phần vỏ đến van xả áp đã bị đóng lại, và chưa có ai mở ra. Một cái van thứ hai, trên đường đến chỗ điều chỉnh áp suất, cũng đang đóng [@csbgoodyear2011].

Hãy viết sổ của phần vỏ. Vào: nhiệt, hết phút này đến phút khác. Ra: không có gì. Vậy năng lượng tích lại bên trong tăng lên, kéo theo nhiệt độ và áp suất. Một cuốn sổ như thế không có trạng thái dừng. Phần vỏ nổ tung. Một công nhân thiệt mạng, sáu người khác bị thương.

Mũi tên của nhiệt có trên bản vẽ của tất cả mọi người. Cái thiếu là câu hỏi "vậy nó ra bằng lối nào?". Bản báo cáo kể ra nhiều chỗ đã hỏng: khi bàn giao ca, không ai nói rõ rằng lối ấy vẫn đang đóng, và việc đếm người thì sai. Người phụ nữ thiệt mạng được tìm thấy nhiều giờ sau khi mọi người đã được báo là an toàn [@csbgoodyear2011]. Bản báo cáo không chỉ vào riêng một người nào là có lỗi, và trang này cũng vậy.

Có hai bài học thuộc về chương này. *Nhiệt đi vào một cái hộp kín là nhiệt tích lại.* Và *một lối ra dùng để bảo vệ con người thì không bao giờ được đóng, nếu chưa có một lối khác đang mở và một người trông chừng nó.* Chương 10 sẽ trở lại với những cuốn sổ lớn dần theo thời gian.

## Cái van chẳng làm gì {#sec:enf-valve}

Hơi nước ở 10 bar đi đến một cái van gần như đóng. Phía sau van chỉ có áp suất của không khí. Hơi nước lách qua khe hẹp. Sang đến bên kia, nó thế nào: nóng hơn, nguội hơn, hay như cũ?

Hãy đặt đường bao quanh cái van. Có trục không? Không. Có nhiệt đi qua vách không? Gần như không, vì hơi nước đi qua chỉ trong nháy mắt. Một dòng vào, một dòng ra, số kilôgam bằng nhau. @eq:enf-flow cho
$$ 0 = \dot m\,(h_2 - h_1) , \qquad h_2 = h_1 . $$ {#eq:enf-valve}

::: figure fig:enf-valve-does-nothing {fig=t1-08-valve-does-nothing width=1}
Trước và sau cái van. Áp suất đã tụt xuống còn một phần mười, còn enthalpy vẫn như cũ. Ta nhìn vào những chỗ cách khe hẹp một quãng, nơi dòng đã chảy chậm lại.
:::

Cái van để enthalpy y nguyên. Cuốn sổ thứ hai chỉ nói có thế, và như thế là đủ.

::: example ex:enf-valve (Hai dòng qua cùng một cái van)
*Câu hỏi.* Hơi nước khô ở 10 bar (180 °C) đi qua một cái van, xuống áp suất của không khí. Khi ấy nhiệt độ của nó là bao nhiêu? Còn *nước* ở 180 °C đi qua cái van như thế thì thành ra sao?

*Hơi nước.* Trước van nó có 2777 kJ/kg, vậy sau van nó cũng có 2777 kJ/kg. Nhưng hơi nước khô ở 100 °C chỉ có 2676 kJ/kg. 101 kJ/kg còn lại phải nằm ở đâu đó, vậy hơi nước nóng hơn 100 °C. Gần 100 °C, hơi nước có $c_p = 2{,}0$ kJ/(kg K). Vậy nó nóng hơn
$$ \frac{\qty{101}{kJ/kg}}{\qty{2.0}{kJ/(kg.K)}} = \qty{50}{K} . $$
Nó ở 150 °C. Nó không còn đứng ở ranh giới nữa: nó có thể nguội đi 50 K rồi mới có giọt nước hiện ra.

*Nước.* Nó có 763 kJ/kg. Nước ở 100 °C chỉ giữ được 419. 344 kJ/kg còn lại biến một phần nước thành hơi. Gọi phần ấy là $x$,
$$ \qty{419}{} + x \times \qty{2257}{} = \qty{763}{} , \qquad x = \qty{0.15}{} . $$
Vậy 15 phần trăm nước hoá hơi ngay lập tức, phần còn lại là nước ở 100 °C.

*Nhìn lại.* Một cái van, một quy tắc, hai kết quả khác nhau: hơi nước thì khô thêm, còn nước thì thành hỗn hợp (@fig:enf-valve-on-the-steam-picture).
:::

::: figure fig:enf-valve-on-the-steam-picture {fig=t1-08-valve-on-the-steam-picture width=1}
Cả hai đường đi qua van đều chạy thẳng xuống, dọc theo trục nhiệt độ, vì $h$ không đổi. Hơi nước rơi xuống bên phải ranh giới, khô và nóng. Nước rơi xuống giữa hai ranh giới và là một hỗn hợp.
:::

Trường hợp thứ hai chính là cái bình của Chương 7, trong đó một phần chất lỏng biến thành hơi. Đó cũng là lí do khiến nước nóng bị nén rất nguy hiểm. Nếu một bình chứa nước ở 180 °C vỡ ra, một phần bảy số nước thành hơi trong nháy mắt, và hơi ấy cần chỗ rộng gấp hơn một nghìn lần.

Vì sao hơi nước nguội từ 180 xuống 150 °C, khi không có nhiệt nào đi ra? Trong hơi nước đặc, các phân tử ở gần nhau và hút nhau một chút. Sau cái van, chúng ở xa nhau. Rời xa nhau thì tốn năng lượng, và chúng lấy năng lượng ấy từ chính chuyển động của mình. Một chất khí mà các phân tử hoàn toàn không hút nhau sẽ giữ nguyên nhiệt độ. Không khí ở nhiệt độ phòng gần được như thế.

::: figure fig:enf-check-valve {fig=t1-08-check-valve width=1}
Câu hỏi tự kiểm tra. Một dòng đã đi qua một cái van. Trong năm câu, câu nào đúng với mọi dòng, câu nào đúng với một số dòng, và câu nào không đúng với dòng nào?
:::

::: check chk:enf-wall-and-valve
1. Hãy trả lời câu hỏi của @fig:enf-check-valve.
2. Trong một bộ trao đổi nhiệt ngược chiều, dòng nóng lớn gấp đôi dòng lạnh. Cả hai đều là nước. Dòng lạnh ấm lên 40 K. Dòng nóng nguội đi bao nhiêu?
3. Hãy viết sổ của phần vỏ ở Houston với bốn từ *tích lại*, *vào*, *ra* và *không*. Khi một lối ra được mở thì trong sổ có gì thay đổi?
4. Nước ở 150 °C dưới áp suất đi qua một cái van, xuống áp suất của không khí. Bao nhiêu phần của nó thành hơi?
:::
