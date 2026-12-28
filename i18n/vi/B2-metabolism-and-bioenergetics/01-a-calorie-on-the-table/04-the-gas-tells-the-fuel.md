---
title: Khí nói tên nhiên liệu
source: content/B2-metabolism-and-bioenergetics/01-a-calorie-on-the-table/04-the-gas-tells-the-fuel.md
source_hash: 6e694baa
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một vào, một ra {#sec:nut-ratio}

Không khí rời khỏi cái hộp ở Connecticut được phân tích hết ngày này sang ngày khác. Tốn công như thế để làm gì? Nhiệt thì người ta đã có rồi. Nhưng không khí biết một điều mà nhiệt không biết: *cái gì* đang cháy.

Hãy trở lại hai phương trình. Với glucose, sáu phân tử oxygen đi vào và sáu phân tử carbon dioxide đi ra:

$$\ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O}$$

Với palmitic acid, 23 đi vào mà chỉ 16 đi ra:

$$\ce{C16H32O2 + 23 O2 -> 16 CO2 + 16 H2O}$$

*Các nguyên tử oxygen của bảy phân tử kia ở đâu?* Ở trong nước. Đường mang theo đủ oxygen cho toàn bộ hydrogen của mình. Trong chất béo, hydrogen cũng phải lấy oxygen từ không khí, và nó thành nước, thứ mà ở đây không ai tính là khí.

::: figure fig:nut-gases {fig=b2-01-gas-in-gas-out width=1}
Oxygen đi vào và carbon dioxide đi ra, đếm cho một phân tử glucose và cho một phân tử palmitic acid. Với glucose, hai hàng dài bằng nhau. Với palmitic acid, hàng dưới ngắn hơn.
:::

::: definition def:nut-respiratory-quotient (Hệ số hô hấp) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Hệ số hô hấp** RQ là số mol carbon dioxide thoát ra, chia cho số mol oxygen được dùng trong cùng khoảng thời gian ấy:

$$ \mathrm{RQ} = \frac{n(\ce{CO2})}{n(\ce{O2})} . $$ {#eq:nut-rq}
:::

Với glucose, tỉ số ấy là $6/6 = 1{,}00$. Với palmitic acid, tỉ số ấy là $16/23 = 0{,}70$. Với alanine, khi nitơ của nó thành urea, @fig:nut-urea cho $5/6 = 0{,}83$. Với protein trong thức ăn, sách vở cho khoảng 0,8 [@wikipediarespiratoryquotient2026]. Nhiệt của các nhiên liệu hoàn toàn không có mặt ở đây. Bạn chỉ đếm phân tử.

## Đọc một hỗn hợp {#sec:nut-mixture}

Một người sống gần như lúc nào cũng đốt một hỗn hợp. Giả sử trong đó chỉ có chất béo và đường, và hãy tạm quên protein. Gọi $x$ là phần *oxygen* dành cho đường. Phần còn lại, $1-x$, dành cho chất béo. Mỗi mol oxygen dành cho đường cho 1,00 mol carbon dioxide, và mỗi mol dành cho chất béo cho 0,70. Vậy

$$ \mathrm{RQ} = \qty{1.00}{}\,x + \qty{0.70}{}\,(1-x) \qquad\text{và}\qquad x = \frac{\mathrm{RQ} - \qty{0.70}{}}{\qty{0.30}{}} . $$ {#eq:nut-share}

::: example ex:nut-mixture (Nửa này nửa kia)
Không khí cho thấy RQ bằng 0,85. Cái gì đang cháy?

$x = (0{,}85-0{,}70)/0{,}30 = 0{,}50$. Một nửa oxygen dành cho đường, và một nửa dành cho chất béo.

*Nhiệt cũng nửa này nửa kia chứ?* Gần như thế. Nửa của đường cho $0{,}50 \times 468 = 234$ kJ, và nửa của chất béo cho $0{,}50 \times 434 = 217$ kJ. Vậy 52 phần trăm nhiệt đến từ đường. *Thế còn khối lượng?* Hoàn toàn không. Cứ mỗi mol oxygen thì có 15 g đường và 5,6 g chất béo. "Một nửa" là một từ cần có câu hỏi theo sau: một nửa của cái gì?
:::

::: figure fig:nut-ratio-line {fig=b2-01-ratio-line width=1}
Phần oxygen dành cho đường, đọc từ tỉ số của hai khí. Hình này đúng cho một hỗn hợp glucose và palmitic acid, và không đúng cho thứ gì khác. Tính bằng @eq:nut-share.
:::

::: figure fig:nut-fuel-mixer {fig=b2-01-ratio-line interactive=fuel-mixer width=1}
Hãy thay đổi phần oxygen dành cho đường. Hãy đọc tỉ số của hai khí, nhiệt cho một mol oxygen, và khối lượng của hai nhiên liệu.
:::

Đoạn thẳng này có một chỗ yếu, và bạn nên biết. Protein nằm ở giữa. Một người chỉ đốt protein sẽ cho khoảng 0,8, và với @eq:nut-share bạn sẽ đọc ra "một phần ba đường và hai phần ba chất béo". Một con số không phân biệt được ba nhiên liệu. Những người làm việc với cái hộp biết điều đó. Họ đo cả nitơ, tính xem bao nhiêu protein đã mất đi, rồi trừ các khí của nó khỏi tổng. Phần còn lại khi ấy có hai nhiên liệu.

Còn một chỗ yếu thứ hai. Tỉ số là điều *không khí* nói, mà không khí không phải lúc nào cũng nói kịp thời. Cơ thể có một kho carbon dioxide hoà tan, và có thể thả ra hay giữ lại một phần trong vài phút. Vậy một tỉ số lấy trong một quãng ngắn thì nói được ít.

## Từ khí đến nhiệt {#sec:nut-gas-and-heat}

Bây giờ phép tính ở @sec:nut-oxygen-counts trả công. Đường cho 468 kJ với mỗi mol oxygen, palmitic acid cho 434, và phần lớn thức ăn khác nằm giữa hai số ấy hoặc gần chúng. Nếu không biết gì về thức ăn và cứ lấy 460, bạn sai nhiều nhất 7 phần trăm với tất cả các nhiên liệu của chương này.

Vậy có hai cách để biết nhiệt của một cơ thể sống. Có thể dựng một căn phòng bắt lấy toàn bộ nhiệt. Hoặc có thể đo oxygen, nhân với 460 kJ, rồi về nhà. Cách thứ nhất gọi là phép đo nhiệt lượng *trực tiếp*, cách thứ hai là phép đo nhiệt lượng *gián tiếp*. Ngày nay gần như ai cũng làm theo cách thứ hai. Phải có người so nó với cách thứ nhất thì mới có ai tin được nó, và muốn vậy phải có một cái hộp làm được cả hai.

*Vì sao chúng tôi chọn 460, trong khi trung bình của chất béo và đường là 451?* Hai số lệch nhau 2 phần trăm, và không kết quả nào của chương này thay đổi nhiều hơn thế. Khi có RQ thì làm được tốt hơn: ở 0,85 hãy lấy 451. Một con số đúng đến vài phần trăm mà không đòi biết gì về thức ăn thì đáng có.

::: check chk:nut-ratio
@fig:nut-check-ratio cho thấy các khí của ba hỗn hợp tự đặt ra, tất cả chỉ gồm glucose và palmitic acid.

1. Hỗn hợp nào trong ba hỗn hợp chỉ đốt một nhiên liệu, và đó là nhiên liệu nào?
2. Ở hai hỗn hợp kia, phần oxygen dành cho đường lớn bao nhiêu?
3. Hỗn hợp nào cho ít nhiệt nhất với một mol oxygen?
:::

::: figure fig:nut-check-ratio {fig=b2-01-check-ratio width=0.9}
Cho @chk:nut-ratio. Oxygen được dùng và carbon dioxide thoát ra của ba hỗn hợp.
:::
