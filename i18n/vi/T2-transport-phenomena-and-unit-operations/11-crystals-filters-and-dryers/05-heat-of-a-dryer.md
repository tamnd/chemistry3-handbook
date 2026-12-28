---
title: Nhiệt của một máy sấy
source: content/T2-transport-phenomena-and-unit-operations/11-crystals-filters-and-dryers/05-heat-of-a-dryer.md
source_hash: 652a1840
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm phút vắt trong lồng quay lấy đi phần lớn nước của một cái khăn. Cái máy sấy đứng bên cạnh cần một giờ cho phần còn lại, và nó nóng lên. Vì sao máy thứ hai lại tốn hơn máy thứ nhất nhiều đến thế, mà lấy được ít nước hơn?

## Một lít nước, hai cách {#sec:scd-one-litre}

::: example ex:scd-one-litre (Đẩy ra hay làm bay hơi)
*Câu hỏi.* 1 L nước nằm trong một bánh lọc. Đẩy nó ra với 5 bar thì tốn bao nhiêu, và làm nó bay hơi thì tốn bao nhiêu?

*Đẩy.* Công là áp suất nhân với thể tích:
$$ \qty{5.0e5}{Pa}\times\qty{1.0e-3}{m^3} = \qty{500}{J} . $$

*Bay hơi.* Ở 25 °C, một kilôgam nước cần 2,44 MJ để thành hơi, như bạn đã biết từ T1 (@sec:vap-boiling). Đó là 0,68 kWh.

*So sánh.* Cách thứ hai tốn năng lượng gấp khoảng 5000 lần.

*Nhìn lại.* Đẩy là dời các phân tử từ chỗ này sang chỗ kia. Bay hơi là giật từng phân tử ra khỏi mọi láng giềng của nó. Máy nào cũng phí một phần công của mình, nhưng dù thế thì khoảng cách vẫn là cỡ một nghìn lần.
:::

::: figure fig:scd-three-ways-out {fig=t2-11-three-ways-out width=1}
Năng lượng cho một kilôgam nước, trên một trục chia theo từng nấc mười lần. Thanh đầu là công của một máy ép không mất mát gì. Ba thanh kia là nhiệt.
:::

Vậy quy tắc của cả dây chuyền là: *ép trước, đun sau*. Kilôgam nào ra được dưới dạng chất lỏng là một món quà. Chỉ phần mà không áp suất nào đẩy nổi nữa mới đến máy sấy.

## Cuốn sổ {#sec:scd-heat-account}

Máy sấy đun nóng không khí rồi cho nó thổi qua chất rắn ướt. Không khí mang nhiệt vào, và nó mang hơi ra. Cả hai việc đều tốn kém.

::: example ex:scd-heat-account (Nhiệt của máy sấy đi đâu)
*Câu hỏi.* Không khí 20 °C với độ ẩm tương đối 50 phần trăm được đun lên 80 °C. Nó đi qua chất rắn ướt và ra ở 45 °C. Thành máy được bọc kĩ và không mất nhiệt, còn chất rắn ướt đi vào ở 20 °C. Cần đưa vào bao nhiêu nhiệt cho mỗi kilôgam nước?

*Mốc tính.* 1 kg không khí khô, và mọi năng lượng đều tính như ở T1. Lượng nước mà chỗ không khí ấy mang theo, ta viết là $Y$. T1 gọi nó là dung ẩm $\omega$ (@def:vap-humidity-ratio), nhưng trong chương này chữ ấy là của cái thùng quay.

*Đi vào.* Không khí đến với $Y = 0{,}0073$ kg nước. Muốn làm nó ấm thêm 60 K thì cần
$$ (\qty{1.006}{} + \qty{0.0073}{}\times \qty{1.86}{})\,\frac{\mathrm{kJ}}{\mathrm{K}}\times\qty{60}{K} = \qty{61.2}{kJ} . $$

*Trong máy sấy,* không khí nguội đi 35 K, và lấy chỗ nhiệt ấy trả cho hơi. Phép cân bằng năng lượng cho $Y = 0{,}0215$ ở lối ra. Vậy 1 kg không khí mang theo 0,0143 kg nước, và 1 kg nước cần 70 kg không khí.

*Cái giá.*
$$ \frac{\qty{61.2}{kJ}}{\qty{0.0143}{kg}} = \qty{4.3}{MJ/kg} . $$

*Nhìn lại.* Làm bay hơi 1 kg nước ở 20 °C cần 2,45 MJ. Đó là 57 phần trăm. 43 phần trăm còn lại đi ra ống dưới dạng không khí ấm.
:::

::: figure fig:scd-heat-of-a-dryer {fig=t2-11-heat-of-a-dryer width=1}
Nhiệt trong @ex:scd-heat-account vẽ thành các dải, cho 1 kg nước.
:::

Không khí ra đi còn ấm, và mới đầy có 35 phần trăm. Như thế là phí. Sao không cho nó đi thêm một vòng?

Nếu hơn một nửa không khí ở lối ra quay về bộ phận đun thì cũng chỗ không khí ấy đi qua chất rắn nhiều lần. Nó ra đi với nhiều hơi hơn, 0,040 kg cho mỗi kilôgam, và đầy 64 phần trăm. Khi ấy mỗi kilôgam nước chỉ cần 31 kg không khí mới, và cái giá giảm còn 3,3 MJ. Bạn biết mẹo này rồi, đó là dòng tuần hoàn (@def:rec-recycle).

Nhưng chẳng có gì cho không. Không khí ẩm hơn thì sấy chậm hơn, vì nó ít chênh hơn so với mặt ướt. Và độ ẩm cân bằng cũng tăng theo. Một máy sấy dùng lại không khí quá nhiều lần thì tiết kiệm nhiệt, và không bao giờ xong việc.

## Một ý, năm hình dạng {#sec:scd-five-dryers}

::: figure fig:scd-five-dryers {fig=t2-11-five-dryers width=1}
Mô hình năm loại máy sấy: khay, thùng quay, băng tải, tháp phun, và một tầng hạt nổi trên không khí. Mũi tên đỏ là không khí ấm.
:::

Các máy sấy trong @fig:scd-five-dryers đều trả lời hai câu hỏi giống nhau. Làm sao cho nhiều bề mặt gặp nhiều không khí? Và chất rắn được ở lại bao lâu? Khay thì chậm và nhẹ nhàng. Thùng quay nâng hạt lên rồi thả cho rơi qua không khí. Băng tải chở lá hoặc lát. Tháp phun làm ra những giọt nhỏ đến mức mỗi giọt đi hết quãng đường của mình trong vài giây. Trong tầng hạt nổi, không khí đi từ dưới lên và nâng các hạt, nên hạt nào cũng có không khí bao quanh.

Có một lời cảnh báo cho tất cả. Chất rắn khô sinh ra bụi, và bụi đường, bụi bột mì hay bụi gỗ lơ lửng trong không khí có thể cháy bùng cùng một lúc. T1 kể về một tai nạn như thế (@sec:mbl-port-wentworth).

## Bốn bước, kèm hoá đơn {#sec:scd-the-bill}

Bây giờ bạn trả lời được câu hỏi ở trang đầu. Lấy 1000 kg nước mía có 150 kg đường. Các nồi cô đặc làm nó thành si-rô 65 phần trăm, nồi nấu đi tiếp đến 90 phần trăm, và một nửa số đường đã thành tinh thể. Thùng quay để lại trên tinh thể 1 phần trăm nước, và máy sấy thì để lại gần như không còn gì.

| Bước | Nước đi ra, kg | Năng lượng, MJ | MJ cho mỗi kg |
| --- | ---: | ---: | ---: |
| năm nồi thành một hàng | 769 | 350 | 0,45 |
| nồi nấu | 64 | 150 | 2,4 |
| thùng quay | 16 | 0,5 | 0,03 |
| máy sấy | 0,7 | 3 | 4,3 |

Đây là số tròn của chúng tôi. Các nồi dùng hơi của mình năm lần, và không mất mát gì. Thùng quay có bán kính 0,6 m, quay với 1000 lần trọng lượng, và ta tính phần công làm cho khối lượng ấy chuyển động.

Vậy các nồi lấy đi nhiều nước nhất, và cũng tốn nhiều nhiệt nhất. Nhưng hãy nhìn cột cuối. Tính cho *một kilôgam* nước thì máy sấy đắt nhất trong bốn máy, đắt gấp mười lần các nồi. Thùng quay thì gần như cho không. Đó là toàn bộ lí do của thứ tự các bước. Nhà máy giao cho cái máy đắt nhất phần việc nhỏ nhất.

::: check chk:heat-of-a-dryer
1. Một bánh lọc giữ 100 kg nước. Trước máy sấy, một máy ép lấy ra 60 kg. Việc ấy tiết kiệm bao nhiêu phần nhiệt?
2. Không khí rời máy sấy ở 45 °C và gần như khô. Hãy nêu hai cách để bớt phí.
3. Vì sao nhà máy đường không dùng máy sấy để đi từ nước mía đến si-rô?
:::
