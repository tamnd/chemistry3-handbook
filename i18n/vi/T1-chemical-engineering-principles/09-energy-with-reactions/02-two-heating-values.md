---
title: Hai nhiệt trị
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/02-two-heating-values.md
source_hash: 5b18a316
translator: agent:vi-2026-12
reviewed_by: ""
---

Tờ quảng cáo của một nồi hơi viết: "Hiệu suất 108 phần trăm!" Đó là nói dối, là phép màu hay là in nhầm?

Không phải cái nào trong ba cái ấy. Đó là một phép chia cho số nhỏ hơn trong hai số. Bạn đã thấy cả hai số ấy ở @ex:enr-methane.

## Nước ra đi thế nào? {#sec:enr-how-water-leaves}

Khi methane cháy, cứ mỗi phân tử methane thì sinh ra hai phân tử nước. Chúng sinh ra ở thể hơi, trong một chất khí nóng. Sau đó chúng thành gì thì không phải việc của ngọn lửa. Điều đó tuỳ vào khói nguội đến đâu.

::: figure fig:enr-two-ends-of-the-water {fig=t1-09-two-ends-of-the-water width=1}
Cùng một ngọn lửa và hai đoạn kết. Bên trái, nước ra đi ở thể hơi. Bên phải, phần lớn nước đã thành giọt, và mỗi phân tử nhập vào một giọt đều đã nhả ra nhiệt.
:::

Nếu khói đi ra còn nóng thì nước vẫn là hơi và mang theo nhiệt hoá hơi của nó. Nếu khói đủ nguội thì nước thành chất lỏng, và phần nhiệt này ở lại trong nhà (@fig:enr-two-ends-of-the-water). Vậy cùng một chất khí có hai con số đều trung thực.

::: definition def:enr-heating-value (Nhiệt trị) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Nhiệt trị** của một nhiên liệu là lượng nhiệt toả ra khi một đơn vị nhiên liệu cháy hoàn toàn với oxygen, trước và sau tất cả đều ở 25 °C. Nó được tính là số dương. Với nhiệt trị *thấp*, toàn bộ nước ở cuối là hơi. Với nhiệt trị *cao*, toàn bộ nước ở cuối là chất lỏng.
:::

Bậc chênh giữa hai giá trị là nhiệt của phần nước hoá lỏng, 44,0 kJ cho mỗi mol, hay 2,44 MJ cho mỗi kilôgam nước. Vậy khoảng chênh ấy đếm lượng *hydrogen* trong nhiên liệu. Carbon tinh khiết không sinh ra nước, nên nó chỉ có một nhiệt trị.

::: figure fig:enr-heating-values-of-five-fuels {fig=t1-09-heating-values-of-five-fuels width=1}
Năm nhiên liệu, tính theo khối lượng. Phần đậm của thanh là nhiệt trị thấp, và phần nhạt ở trên là phần nước cho thêm khi hoá lỏng. Bốn chất đầu tính từ nhiệt tạo thành, còn gỗ là số đo.
:::

@fig:enr-heating-values-of-five-fuels đặt chúng cạnh nhau. Phần nhạt bằng 18 phần trăm giá trị thấp với hydrogen, 11 phần trăm với methane, và 7,5 phần trăm với gỗ khô. Bốn chất đầu tính từ nhiệt tạo thành [@nistheats2026; @nistmethane2026; @nistpropaneheat2026], riêng số của ethanol lấy từ bảng của Tập P2 (@sec:hea-the-table). Với gỗ, người ta đã đốt những mẫu nhỏ gỗ vân sam khô trong một bình thép kín, và ở đó nước lại hoá lỏng. Vậy con số đo được 18,7 MJ/kg [@xu2022] là giá trị *cao*. Gỗ có 6 phần trăm hydrogen [@wikipediawood2026], nên ta được giá trị thấp là 17,4 MJ/kg. Bảng trong chính bài báo ấy cũng cho giá trị thấp, và nó cũng là 17,4.

> *Làm sao có số này?* 1 kg gỗ khô có 0,06 kg hydrogen. Nó sinh ra $0{,}06 \times 18{,}0/2{,}016 = 0{,}54$ kg nước. Nước này cho $0{,}54 \times 2{,}44 = 1{,}3$ MJ. Và $18{,}7 - 1{,}3 = 17{,}4$.

Gỗ dính mưa lại là chuyện khác. Nước trong đó không do cháy mà ra, thế nhưng vẫn phải làm nó bay hơi (@exr:enr-wet-wood).

## Một mét khối và một kilôoát giờ {#sec:enr-bill}

Đồng hồ khí đốt đếm mét khối. Hoá đơn đếm kilôoát giờ. Giữa hai con số có một hệ số, và bạn tính được nó.

::: example ex:enr-cubic-metre (Một mét khối khí đốt)
*Câu hỏi.* Trong một mét khối methane ở 15 °C và 1 atm có bao nhiêu nhiệt?

*Bao nhiêu mol?* Theo định luật chất khí (@eq:gas-ideal) và 288,15 K:
$$ n = \frac{pV}{RT} = \frac{\qty{101325}{Pa}\times\qty{1}{m^3}}{\qty{8.314}{J/(mol.K)}\times\qty{288.15}{K}} = \qty{42.3}{mol} . $$

*Bao nhiêu nhiệt?* Giá trị thấp là $42{,}3 \times 0{,}8023 = 33{,}9$ MJ, và giá trị cao là $42{,}3 \times 0{,}8903 = 37{,}7$ MJ.

*Tính bằng kilôoát giờ?* Một kilôoát giờ là 3,6 MJ. Vậy một mét khối có 9,4 kWh hoặc 10,5 kWh, tuỳ theo đoạn kết của nước.

*Nhìn lại.* Khoảng mười kilôoát giờ cho một mét khối: hãy giữ lấy con số này. Nó dễ nhớ, và với giá trị nào nó cũng chỉ lệch trong khoảng 6 phần trăm.
:::

::: figure fig:enr-bill-in-kilowatt-hours {fig=t1-09-bill-in-kilowatt-hours width=1}
Từ đồng hồ đến hoá đơn. Số mét khối được nhân với một hệ số, và hệ số ấy thuộc về một trong hai nhiệt trị.
:::

Nếu nhà bạn sưởi hay nấu bằng khí đốt dẫn theo ống thì trên hoá đơn cũng có một hệ số như thế (@fig:enr-bill-in-kilowatt-hours). Hãy tìm nó. Nếu nó gần 9,4 thì người ta đã lấy giá trị thấp, còn nếu gần 10,5 thì lấy giá trị cao. Khí trong ống không phải methane tinh khiết, nên hệ số của bạn sẽ hơi khác cả hai số ấy. Hoá đơn nào chỉ ghi "nhiệt trị" thì mới cho bạn biết một nửa.

## Hơn 100 phần trăm? {#sec:enr-over-hundred}

Hiệu suất của nồi hơi là nhiệt mà nước nhận được chia cho nhiệt mà nhiên liệu mang vào. Tử số của phân số này đo được. Còn mẫu số thì phải có người chọn một trong hai giá trị.

Lấy 100 kWh khí đốt, tính theo giá trị *thấp*. Cũng lượng khí ấy là 111 kWh nếu tính theo giá trị *cao*. Một nồi hơi tốt làm khói nguội đến mức phần lớn nước hoá lỏng, và nó cho ngôi nhà 105 kWh. Theo mẫu số thứ nhất thì được 105 phần trăm. Theo mẫu số thứ hai thì được $105/111 = 95$ phần trăm. Vẫn là một nồi hơi ấy trong cùng một ngày (@fig:enr-over-hundred-percent).

::: figure fig:enr-over-hundred-percent {fig=t1-09-over-hundred-percent width=1}
Một nồi hơi và hai cái thước. Lượng nhiệt nó cho ra vẫn dài như thế. Nó dài hơn cái thước ngắn và ngắn hơn cái thước dài.
:::

Chẳng có gì tự nhiên sinh ra cả. Người bán đã tính nhiệt của các giọt nước ở tử số mà bỏ nó ra khỏi mẫu số. Tính theo giá trị *cao* thì không nồi hơi nào vượt quá 100 phần trăm (@mis:enr-more-than-hundred).

*Một quy tắc khi đọc.* Đứng trước mỗi nhiệt trị và mỗi hiệu suất, hãy hỏi: "nước là hơi hay là chất lỏng?" Nếu không ai trả lời được thì hãy tính cả hai đầu. Với khí thiên nhiên, chúng cách nhau 11 phần trăm.

::: figure fig:enr-check-which-value {fig=t1-09-check-which-value width=1}
Câu hỏi tự kiểm tra. Bốn câu lấy từ một hoá đơn, một tờ quảng cáo và một phòng thí nghiệm. Câu nào nói về nhiệt trị cao, câu nào nói về nhiệt trị thấp?
:::

::: check chk:enr-values
1. Trả lời câu hỏi của @fig:enr-check-which-value.
2. Carbon monoxide cháy theo $\ce{2CO + O2 -> 2CO2}$. Hai nhiệt trị của nó cách nhau bao nhiêu?
3. Một nồi hơi có hiệu suất 88 phần trăm tính theo giá trị cao của methane. Tính theo giá trị thấp thì là bao nhiêu?
4. Một lần tắm bồn cần 6 kWh nhiệt. Với một nồi hơi không mất chút nhiệt nào thì đó là khoảng bao nhiêu mét khối khí đốt?
:::
