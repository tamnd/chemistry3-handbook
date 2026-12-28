---
title: Người biết quay lại
source: content/T3-green-chemistry/05-catalysts-before-reagents/02-the-one-that-comes-back.md
source_hash: d210f4ad
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc xe buýt chở năm mươi người đi làm rồi lại trống. Không ai nói rằng những người của một buổi sáng đã dùng hết một chiếc xe buýt. Nhưng xe buýt không chạy mãi. Câu hỏi đúng về nó là gì? Không phải "bao nhiêu xe buýt cho một người?" mà là "bao nhiêu chuyến trước khi nó hỏng?" Với một chất xúc tác cũng là câu hỏi ấy.

## Đi hết một vòng {#sec:cbr-round}

::: figure fig:cbr-three-views {fig=t3-05-three-views-a-turn width=1}
Một vòng, nhìn theo ba cách: những hạt xám trong một cái ống, một phân tử trên một hạt vụn kim loại, và một máy đếm tăng thêm một.
:::

Hãy nhìn một chỗ trên một hạt vụn kim loại. Một phân tử đáp xuống đó. Kim loại lấy hai nguyên tử hydrogen, và phân tử đã đổi khác bay đi. Bây giờ oxygen đến và mang hydrogen đi dưới dạng nước. Chỗ ấy lại trống, như lúc trước. Đó là một *vòng*.

::: figure fig:cbr-cycle {fig=t3-05-cycle-with-a-hole width=1}
Bốn bước làm nên một vòng. Nhưng có một cửa phụ. Sau cánh cửa ấy, kim loại nằm ở một dạng mà không phân tử nào đánh thức được.
:::

Bốn bước làm thành một vòng tròn, và vì thế mũi tên của một chất xúc tác thì cong tròn. Nhưng trong một cái bình thật, không vòng tròn nào kín hẳn. Ở mỗi vòng có một khả năng nhỏ là kim loại rời khỏi đó. Các hạt của nó lớn dính vào nhau, hoặc một nguyên tử lưu huỳnh ngồi xuống đúng chỗ ấy rồi ở lại, hoặc kim loại bị rửa trôi mất. Bạn đã gặp ba kết cục này dưới cái tên "mòn hết sức", ở @sec:cat-worn-out.

Nếu khả năng đi qua cửa phụ là một phần nghìn cho mỗi vòng thì một nguyên tử đi được bao nhiêu vòng? Trung bình khoảng một nghìn. Đó là tổng của vòng tuần hoàn từ @thm:svt-turns: thứ gì quay lại 99,9 phần trăm số lần thì làm việc $1/0{,}001$ lần.

## Một con số cho cả đời {#sec:cbr-number-for-a-life}

Các nhà hoá học làm việc với kim loại đếm số vòng của cả một đời. Họ gọi nó là số vòng xúc tác, và viết là TON:
$$ \mathrm{TON} = \frac{\text{số mol sản phẩm làm ra}}{\text{số mol chất xúc tác cho vào}}. $$ {#eq:cbr-ton}

Hãy cẩn thận, cùng một cái tên có hai nghĩa. Trong hoá sinh của các enzyme, số vòng xúc tác là một *tốc độ*, số vòng của một enzyme trong một giây (@def:mmk-turnover-number). Người làm việc với kim loại gọi tốc độ này là *tần số* vòng xúc tác, TOF, và tính cho một giờ. Trong chương này, TON luôn là số đếm của cả một đời và không có đơn vị.

Một cái máy nhanh chưa phải là một cái máy bền. Một chất xúc tác có 10 000 vòng trong một giờ mà chết sau sáu phút thì đã đi 1000 vòng. Một chất có 10 vòng trong một giờ mà sống một năm thì đã đi 87 600 vòng. Xưởng muốn chất nào? Chất thứ nhất cần một cái bình nhỏ hơn, chất thứ hai cần ít kim loại hơn.

## Từ số vòng ra số gam {#sec:cbr-turns-into-grams}

Bây giờ chúng ta có thể đổi số đếm thành một thứ đặt được lên cân.

::: theorem thm:cbr-metal-per-kilogram (Kim loại cho một kilôgam) {lean="none: hai dòng đếm theo mol, và phần chữ chứng minh điều đó"}
Giả sử mỗi nguyên tử kim loại làm ra $\mathrm{TON}$ phân tử sản phẩm, và tất cả đều vào đến chai. Khi ấy một kilôgam sản phẩm lấy khối lượng kim loại sau:
$$ m_\text{kim loại} = 1\ \mathrm{kg} \times \frac{M_\text{kim loại}}{M_\text{sản phẩm} \cdot \mathrm{TON}}. $$ {#eq:cbr-metal}
:::

::: proof
Một kilôgam sản phẩm là $1\ \mathrm{kg}/M_\text{sản phẩm}$ mol. Theo @eq:cbr-ton, số mol chất xúc tác cần có ít hơn $\mathrm{TON}$ lần, tức là $1\ \mathrm{kg}/(M_\text{sản phẩm} \cdot \mathrm{TON})$. Mỗi mol kim loại nặng $M_\text{kim loại}$. Tích của hai số là công thức trên. Nếu một phần sản phẩm mất trên đường đến chai thì cần nhiều kim loại hơn, và @exr:cbr-derive-with-return đưa điều này vào.
:::

::: example ex:cbr-turns-to-grams (Từ số vòng đến số gam)
Kim loại là palladium (palađi), 106,42 g một mol, và sản phẩm nặng 150 g một mol. Bao nhiêu kim loại đi vào cho một kilôgam?

Ở 100 vòng:
$$ m = 1000\ \mathrm{g} \times \frac{\qty{106.42}{}}{150 \times 100} = \qty{7.1}{}\ \mathrm{g}. $$
Đây là câu trả lời cho câu hỏi ở đầu chương: khoảng bằng một đồng xu một euro. Phần còn lại tự đi theo, vì số vòng đứng dưới vạch phân số. Số vòng gấp mười thì kim loại còn một phần mười:

| Số vòng | Palladium cho 1 kg sản phẩm |
| -----: | ---------------: |
| 10 | 71 g |
| 100 | 7,1 g |
| 1000 | 0,71 g |
| 10 000 | 0,071 g |

*Nhìn lại.* Một cách thứ hai: 1 kg là $1000/150 = 6{,}67$ mol. Ở 100 vòng, chừng ấy cần 0,0667 mol kim loại, và đó là 7,1 g. Một sản phẩm nặng hơn cần *ít* kim loại hơn cho một kilôgam, vì một kilôgam của nó chứa ít phân tử hơn.
:::

::: figure fig:cbr-turns-to-grams {fig=t3-05-cbr-turns-to-grams width=1 interactive=cbr-turns-to-grams}
Palladium cho một kilôgam sản phẩm, theo số vòng. Cả hai thang đi lên theo từng bước mười lần. Trên màn hình, bạn dịch số vòng và khối lượng của phân tử.
:::

Trên giấy có thang như vậy, công thức là một đường thẳng đi xuống. Từ 10 lên 100 vòng bạn tiết kiệm được 64 g. Từ 1000 lên 10 000 bạn chỉ tiết kiệm được 0,64 g, và bước này thường khó hơn. Có đáng công không? Điều đó tuỳ vào giá của một gam, và không chỉ tính bằng tiền. Chúng ta sẽ nói đến ở mục sau.

## Vì sao nó không cần một ngọn đồi của riêng mình {#sec:cbr-hills}

Làm sao một hạt vụn làm được nhiều đến thế? Cách cũ có một ngọn đồi cao, và số ít phân tử lên tới đỉnh phải có nhiều năng lượng cùng một lúc. Chất xúc tác mở một con đường khác. Đường ấy có nhiều đồi hơn, và ngọn nào cũng thấp.

::: figure fig:cbr-hills {fig=t3-05-hill-with-and-without width=1}
Một con đường qua một ngọn đồi cao, và một con đường qua ba ngọn thấp. Hai đầu thì giống nhau. Các độ cao là tự nghĩ ra, và hình không nói gì về một phản ứng có thật.
:::

Cả hai con đường bắt đầu ở cùng độ cao và kết thúc ở cùng độ cao. Vậy đống chất thải của @ex:cbr-two-ways-to-oxidise không nhỏ lại vì một ngọn đồi thấp hơn. Nó nhỏ lại vì qua những ngọn đồi thấp, ta dùng được một *người chở nhẹ hơn*. Trên giấy, oxygen lúc nào cũng là tác nhân tốt hơn. Chất xúc tác để nó làm trong một giờ điều mà nó không làm nổi trong một năm.

## Nó chết dần {#sec:cbr-dies-slowly}

Một nhà máy không dùng chất xúc tác của mình một lần. Nó nạp đầy bình, tháo ra, lại nạp đầy, và chính những hạt ấy ở lại bên trong. Sau mỗi mẻ, số hạt còn làm việc ít đi một chút.

::: figure fig:cbr-dies-slowly {fig=t3-05-it-dies-slowly width=1}
Phần chất xúc tác còn làm việc, nếu mỗi mẻ lấy đi 1 phần trăm hoặc 5 phần trăm của nó. Các điểm ở mức một nửa nằm ở 69 và 13,5 mẻ.
:::

Hãy nhìn hai con số, 1 và 5. Chúng nhỏ, và cả hai nghe đều vô hại. Sau 69 mẻ, chất xúc tác thứ nhất đã mất một nửa sức làm việc, còn chất thứ hai thì chỉ sau 14 mẻ. Một nhà máy chạy ba mẻ mỗi ngày sẽ gọi xe tải chở chất xúc tác mới đến sau ba tuần trong trường hợp này, và sau năm ngày trong trường hợp kia.

::: remark rem:cbr-not-used-up ("Không bị dùng hết" nghĩa là gì) {lean="none: một câu về từ ngữ"}
"Chất xúc tác không bị dùng hết" là một câu về *một vòng*. Nó không nói gì về một năm. Trong phương trình của một vòng, chất xúc tác triệt tiêu. Trong bảng cân đối của nhà máy, nó là một dòng như mọi dòng khác: bao nhiêu gam đã mua, bao nhiêu gam đã gửi trả, bao nhiêu gam đã mất.
:::

::: figure fig:cbr-check-count {fig=t3-05-check-count-the-turns width=1}
Hai lượng từ nhật kí của một xưởng tự nghĩ ra, cho một lần nạp bình. Thanh trên là kim loại, thanh dưới là sản phẩm.
:::

::: check chk:cbr-count (Tự kiểm tra)
1. Hãy đọc hai lượng trong @fig:cbr-check-count. Mỗi nguyên tử kim loại đã đi bao nhiêu vòng?
2. Sản phẩm nặng 200 g một mol, và kim loại là palladium. Bao nhiêu gam kim loại đã đi vào cho một kilôgam?
3. Một người bán hàng nói: "Chất xúc tác của chúng tôi đi 5000 vòng *trong một giờ*." Bạn còn cần biết gì nữa trước khi nói được phải mua bao nhiêu gam?
4. Một chất xúc tác mất 2 phần trăm ở mỗi mẻ. Có phải sau 25 mẻ thì mất một nửa không?
:::
