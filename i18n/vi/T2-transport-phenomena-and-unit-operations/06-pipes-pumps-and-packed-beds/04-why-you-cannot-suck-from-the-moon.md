---
title: Vì sao không thể đứng trên Mặt Trăng mà hút
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/04-why-you-cannot-suck-from-the-moon.md
source_hash: c9ca5085
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đứa trẻ uống nước bằng ống hút. Hãy làm ống hút dài thêm, rồi dài thêm nữa. Hãy đặt ở đầu trên một cái bơm thật mạnh, tốt nhất thế giới. Nước lên được cao đến đâu?

## Không khí đẩy {#sec:pum-air-pushes}

::: figure fig:pum-straw-of-ten-metres {fig=t2-06-straw-of-ten-metres width=1}
Một cái ống bịt kín đầu trên, bên trong chỉ có nước và hơi của nó. Không khí đè lên mặt nước để hở ở dưới. Nó đỡ được 10 m nước, không thêm được mét nào nữa.
:::

Bơm không kéo được nước. Nước trong ống chẳng có tay cầm. Tất cả những gì bơm làm được ở phía hút là lấy bớt áp suất đi. Khi ấy *không khí* bên ngoài, đang đè lên mặt nước với 101 kPa, đẩy nước lên theo ống. Bơm giỏi nhất cũng chỉ lấy đi được hết áp suất là cùng. Khi ấy không khí đỡ được độ cao
$$ \frac{p_\mathrm{air}}{\rho g} = \frac{\qty{1.01}{}\times10^5}{998\times\qty{9.81}{}}\ \text{m} = \qty{10.3}{m} . $$

Những người làm bơm cho giếng biết giới hạn này từ lâu, trước khi họ biết lí do. Khoảng năm 1640, các bơm hút chịu thua ở chừng mười mét, và Galileo nghĩ đến một lực của khoảng trống. Evangelista Torricelli nảy ra ý rằng chúng ta sống dưới đáy một biển không khí, và chính trọng lượng của biển ấy làm việc này. Năm 1643, ông lấy thuỷ ngân, nặng gấp mười ba lần nước, và được một cột cao 76 cm [@wikipediatorricelli2026]. Nhờ vậy ông chỉ cần một cái ống dài một mét chứ không cần cả một ngôi nhà.

Trên Mặt Trăng không có không khí. Ở đó, ống hút tốt nhất cũng không đưa được gì lên, dù chỉ một xentimét. Còn một ống hút từ đây lên Mặt Trăng thì sẽ có mười mét nước ở đầu dưới, và phía trên không có gì.

## Nước ấm cho ít hơn {#sec:pum-warm-water}

Khoảng trống phía trên cột nước không hề trống. Nước bay hơi vào đó cho đến khi đạt áp suất hơi của nó, và hơi này ép xuống. Vậy độ cao lớn nhất là
$$ z_\mathrm{max} = \frac{p_\mathrm{air} - p_\mathrm{vap}}{\rho g} . $$ {#eq:pum-suction}

::: figure fig:pum-suction-with-temperature {fig=t2-06-suction-with-temperature width=1}
Độ cao hút lớn nhất theo nhiệt độ của nước, khi không khí có áp suất bình thường. Tính bằng áp suất hơi của nước. Bên dưới là độ cao còn lại khi bơm cần 2,5 m và ống lấy 1 m.
:::

::: example ex:pum-suction (Bơm được đứng cao đến đâu?)
Áp suất hơi là 2,34; 19,9 và 47,4 kPa ở 20, 60 và 80 °C [@iapws2012], khối lượng riêng là 998, 983 và 972 kg/m³.

| Nước ở | $(p_\mathrm{air} - p_\mathrm{vap})/\rho g$ | còn lại cho bơm thật |
| ---: | ---: | ---: |
| 20 °C | 10,1 m | 6,6 m |
| 60 °C | 8,4 m | 4,9 m |
| 80 °C | 5,7 m | 2,2 m |
| 100 °C | 0 m | thấp hơn mặt nước |

Bơm thật cần một ít cột áp ở cửa vào, vì nước phải nhanh lên trên đường vào bánh xe. Nhà sản xuất ghi con số ấy, và nó được gọi là *cột áp hút dương thực*, viết tắt là NPSH [@wikipedianpsh2026]. Cái bơm ở Surat cần 1,2 m ở 20 m³/h và 3,9 m ở 100 m³/h [@baloni2025]. Cột cuối lấy 2,5 m cho bơm và 1 m cho ma sát trong ống. Hai số này là số tròn của chúng tôi.

*Nhìn lại.* Nước đang sôi thì hoàn toàn không hút được. Vì thế bơm của nó phải đứng *thấp hơn* bể (@fig:pum-pump-stands-below).
:::

::: figure fig:pum-pump-stands-below {fig=t2-06-pump-stands-below width=1}
Vì sao bơm của một bể nước nóng đứng dưới tầng hầm. Đặt cao hơn mặt nước thì nó chỉ quay trong hơi. Thấp hơn ba mét thì cột nước cho nó cái mà nó cần ở cửa vào.
:::

## Những cái bọt biết đánh {#sec:pum-cavitation}

Chuyện gì xảy ra khi có người đặt bơm cao quá? Ở phía hút của mỗi cánh, áp suất tụt xuống dưới áp suất hơi. Nước sôi ở đó, dù nó đang lạnh. Những bọt hơi nhỏ chạy theo nước, và vài xentimét sau, áp suất lại cao.

::: definition def:pum-cavitation (Sự xâm thực) {lean="none: tên của một hiện tượng trong chất lỏng"}
**Sự xâm thực** là như sau: trong một chất lỏng đang chảy, có chỗ áp suất tụt xuống dưới áp suất hơi, bọt hơi lớn lên ở đó, rồi sập lại ở nơi áp suất cao trở lại.
:::

::: figure fig:pum-bubbles-collapse {fig=t2-06-bubbles-collapse width=1}
Cuộc đời một cái bọt dọc theo cánh bơm: nó lớn lên ở nơi áp suất thấp, và sập lại ở nơi áp suất cao. Rất nhiều cú đánh nhỏ như thế khoét lỗ vào kim loại. Vẽ theo một bài mô tả.
:::

Một bọt hơi trong nước lạnh không co lại từ từ. Hơi biến thành nước, không còn gì giữ cho thành bọt cách nhau, và nước từ mọi phía ập vào. Nó đập vào chính nó, hoặc vào kim loại. Mỗi cú đập đều rất nhỏ. Nhưng chúng đến hàng nghìn cú ở cùng những chỗ ấy, và lâu ngày chúng khoét rỗ cả thép. Bơm kêu to, cột áp giảm, và bánh xe mòn đi [@wikipediacavitation2026]. Nếu bơm lạo xạo như có sỏi bên trong, trước hết phải xem phía hút: bộ lọc bị đầy, van khép một nửa, nước ấm quá.

::: check chk:why-you-cannot-suck-from-the-moon
1. Một người bán hàng chào một cái bơm hút được nước 20 °C từ giếng sâu 12 m, miễn là động cơ đủ mạnh. Bạn nói gì?
2. Người ta lấy nước từ một giếng 60 m bằng cách nào?
3. Một cái bơm chạy tốt vào mùa đông. Đến mùa hè, với nước 40 °C, nó kêu to. Không ai thay đổi gì cả. Hãy kể hai con số đã thay đổi. (Ở 40 °C, áp suất hơi là 7,4 kPa.)
:::
