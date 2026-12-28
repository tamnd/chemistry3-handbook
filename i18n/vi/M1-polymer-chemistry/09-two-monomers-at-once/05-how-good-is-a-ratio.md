---
title: Một tỉ số tốt đến đâu?
source: content/M1-polymer-chemistry/09-two-monomers-at-once/05-how-good-is-a-ratio.md
source_hash: 15357b03
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai con số báo trước những mạch đầu tiên, sự trôi và thứ tự. Với hai con số thì thế là nhiều. Vậy hỏi xem ta biết chúng rõ đến đâu là điều công bằng.

## Một sai số lớn bằng chính con số {#sec:cop-large-error}

Năm 2020, năm nhà hoá học ở Ottawa nối methyl methacrylate với một styrene có năm nguyên tử fluorine (flo) trên vòng, pentafluorostyrene [@peltekoff2020]. (Chúng tôi cũng chưa mở một hồ sơ nguy hiểm nào của chất này. Nó thuộc về những bàn tay đã qua đào tạo.) Họ muốn có một lớp mỏng không dẫn điện, cho các transistor. Trên đường đi, họ đo bảy hỗn hợp và in ra hai tỉ số:

$$ r_1 = \qty{3.50}{} \pm \qty{0.70}{} , \qquad r_2 = \qty{0.20}{} \pm \qty{0.21}{} . $$

Hãy nhìn số thứ hai. Sai số lớn bằng chính con số. Bạn làm gì với một con số như thế? Bạn có thể bỏ sai số đi và tính với 0,20. Nhiều người làm vậy. Hoặc bạn mang sai số đi theo.

::: example ex:cop-error (Từ một sai số đến một dải)
Lấy một hỗn hợp có 0,10 fluorostyrene. Với 3,50 và 0,20, những mạch đầu tiên có
$$ F_1 = \frac{\qty{3.50}{} \times \qty{0.01}{} + \qty{0.09}{}}{\qty{3.50}{} \times \qty{0.01}{} + \qty{0.18}{} + \qty{0.20}{} \times \qty{0.81}{}} = \frac{\qty{0.125}{}}{\qty{0.377}{}} = \qty{0.33}{} . $$

*Bây giờ hãy cho* $r_2$ *di chuyển trong sai số của nó,* từ 0 đến 0,41. Số hạng cuối ở dưới đi từ 0 đến 0,332. Vậy $F_1$ đi từ 0,58 xuống 0,23.

*Và hãy cho* $r_1$ *di chuyển nữa,* từ 2,80 đến 4,20. Khi ấy hai đầu là 0,22 và 0,60.

Một phần ba, cặp số không kèm sai số nói thế. Đâu đó giữa một phần năm và ba phần năm, cặp số có kèm sai số nói thế.
:::

::: figure fig:cop-error-band {fig=m1-09-error-becomes-a-band width=1}
Đường cong của cặp số đã in, và dải của mọi cặp nằm trong hai sai số. Nếu $r_2$ bằng 0, dải sẽ bắt đầu ở 0,5: một đầu không bao giờ nhận loại của mình thì nhiều nhất cũng chỉ dựng được mạch luân phiên.
:::

Hãy vẽ như thế cho mọi hỗn hợp, và sai số trở thành một dải (@fig:cop-error-band). Ở bên phải, dải hẹp. Ở đó hầu như không có methyl methacrylate, nên tỉ số của nó không được hỏi đến. Ở bên trái, dải rộng. Vậy câu hỏi "cặp số này tốt đến đâu?" không có một câu trả lời duy nhất. Nó tuỳ vào *chỗ* bạn dùng nó.

Hãy nhớ cặp số này. Ở @sec:cop-data-lab bạn sẽ nhận được chính bảy điểm ấy, và bạn có thể hỏi chúng.

## Nhiệt độ có làm nó thay đổi không? {#sec:cop-warmth}

::: figure fig:cop-three-temperatures {fig=m1-09-three-temperatures width=1}
Styrene và methyl methacrylate ở ba nhiệt độ. Để thấy được gì đó, chúng tôi đã vẽ *hiệu số* giữa mạch và hỗn hợp. Tính từ các tỉ số của bài báo.
:::

Khi nóng lên, cả hai bước của một đầu đều nhanh hơn, và phần lớn là nhanh hơn gần như cùng một số lần. Tỉ số là một thương, nên thừa số ấy phần lớn triệt tiêu. Ở 70, 80 và 90 °C, bài báo năm 2026 cho 0,33 và 0,39; 0,44 và 0,44; 0,49 và 0,42 [@wakiuchi2026]. Từ nửa nọ nửa kia đi ra các mạch có 0,49; 0,50 và 0,51 styrene. Với người sản xuất thì đó là cùng một chất dẻo.

Các tác giả cũng hỏi các con số của họ xê dịch bao nhiêu khi lay nhẹ dữ liệu thô. Ở 70 °C, khi ấy tỉ số thứ nhất nằm giữa 0,32 và 0,41 trong chín trên mười lần thử. Vậy bước từ 0,33 lên 0,44 lớn hơn độ phân tán, nhưng không nhiều. Và các công trình cũ hơn ở 90 °C có 0,55 và 0,58, họ viết như thế. Chữ số thứ hai sau dấu phẩy thường chỉ là một điều ước.

## Một đường thẳng bẻ cong các sai số {#sec:cop-bent-errors}

Làm sao có được hai tỉ số từ một nhúm điểm? Trước khi có máy tính, người ta tìm một đường thẳng. Fineman và Ross đề nghị một đường như thế năm 1950 [@finemanross1950]. Gọi $x$ là thương trong hỗn hợp và $y$ là thương trong mạch. Khi đó @eq:cop-quotient biến đổi được thành

$$ \frac{x (y - 1)}{y} = r_1 \frac{x^2}{y} - r_2 . $$ {#eq:cop-line}

Gọi vế trái là $G$ và phân số ở vế phải là $H$. Vẽ $G$ theo $H$, đặt một cây thước qua các điểm, rồi đọc $r_1$ từ độ dốc và $r_2$ từ chỗ đường thẳng cắt trục. Gọn gàng, không cần chương trình nào, và nhiều thế hệ nhà hoá học đã làm như thế.

::: figure fig:cop-bent-errors {fig=m1-09-line-that-bends-errors width=1}
Bảy điểm của năm 2020 trên đường thẳng của năm 1950. Sáu điểm ngồi trong một góc. Điểm thứ bảy có phần 0,99 trong mạch. Nếu phần này sai 0,01 thì điểm ấy có thể ở bất cứ đâu trên thanh.
:::

Bây giờ hãy nhìn bảy điểm của ta trong hình vẽ này (@fig:cop-bent-errors). Một điểm trong đó có mạch với 0,99 fluorostyrene. $y$ của nó là bao nhiêu? Là $0{,}99/0{,}01 = 99$. Nếu phần đúng là 0,98 thì $y = 49$. Một sai số bé tí ở phần, một hệ số hai ở $y$. Và vì điểm này nằm rất xa các điểm khác, chính nó giữ cây thước.

Chúng tôi đã thử. Với 0,99, đường thẳng cho $r_1 = 5{,}4$. Với 0,98 nó cho 2,6, và với 0,995 nó cho 11. Ba câu trả lời từ một điểm chỉ xê dịch một sợi tóc.

Các điểm không có lỗi. *Hình vẽ* mới có lỗi. Nó lấy những điểm tốt có sai số nhỏ và bằng nhau, rồi kéo sai số của vài điểm trong đó ra quá mọi chừng mực. Đường cong trong hình vuông không làm thế, vì các trục của nó là chính cái đã đo. Vì vậy ngày nay người ta khớp đường cong. Tidwell và Mortimer đề nghị điều này năm 1965 [@tidwellmortimer1965]. Trong Tập F3, cũng lời cảnh báo ấy đứng bên mọi đường bị ép cho thẳng.

## Chúng có khác nhau không? {#sec:cop-are-they-different}

Hai phòng thí nghiệm, hai cặp số. Khi nào thì chúng mâu thuẫn? Bạn biết câu trả lời từ Tập F3: chỉ khi khoảng cách lớn hơn độ không chắc chắn (@law:two-gap).

::: check chk:cop-is-it-different
::: figure fig:cop-check-is-it-different {fig=m1-09-check-is-it-different width=1}
Dibutyl itaconate với hai bạn ghép. Mỗi dấu thập là một công trình, và các cánh của nó là các khoảng 95 %.
:::

@fig:cop-check-is-it-different cho thấy các tỉ số từ hai công trình cho mỗi cặp trong hai cặp [@gupta2025]. (Butyl acrylate (butyl acrylat), bạn ghép ở bên trái, cháy được và gây kích ứng da, mắt và đường thở [@pubchem2026].)

1. Hai công trình ở bên trái có mâu thuẫn với nhau không?
2. Còn hai công trình ở bên phải?
3. Các công trình ở bên phải dùng 70 °C và 50 °C. Bạn có nói rằng nhiệt độ giải thích được điều ấy không? Hãy nghĩ đến @fig:cop-three-temperatures.
:::

## Một bước đi lùi {#sec:cop-step-back}

::: figure fig:cop-itaconate {fig=m1-09-itaconate-2025 width=1}
Methyl methacrylate với dibutyl itaconate. Hai cặp tỉ số đã công bố, đặt vào phương trình đơn giản, cho hai đường cong.
:::

Hãy nhìn hai đường cong của methyl methacrylate và itaconate (@fig:cop-itaconate). Ở nửa nọ nửa kia, một đường nói 0,77 và đường kia nói 0,58. Đường nào đúng?

Đây là một thứ trông như lời giải thích. Một đầu có itaconate có thể *mất* lại đơn vị cuối cùng của nó [@gupta2025]. Sự lớn lên của nó chạy lùi một chút, như trong Chương 8. Nếu bạn không tính bước này, itaconate trông như thể các đầu không nhận nó, và tỉ số của nó có thể ra quá nhỏ. Khi ấy cái mà tỉ số cho thấy không chỉ là sự lựa chọn của đầu mạch, mà là sự lựa chọn và sự mất đi gộp lại. (Khi phép tính có bước ấy, một cặp không còn một đường cong duy nhất nữa. Đường cong khi đó tuỳ một chút vào lượng monomer có trong dung dịch. Số 0,77 của chúng tôi là từ phương trình đơn giản, không có bước ấy.)

Nó có khớp không? Hãy lấy butyl acrylate với itaconate, cặp ở bên trái của @fig:cop-check-is-it-different. Một công trình ở 50 °C không tính bước ấy và cho itaconate tỉ số 0,76. Một công trình khác, ở 60 và 80 °C, có tính và cho 1,26. Đó là chiều đúng.

Bây giờ đến hai đường cong của ta. Công trình không có bước ấy cho itaconate 0,71. Công trình có bước ấy cho nó 0,38. Đó là chiều *sai*. Bước lùi đáng lẽ phải làm con số lớn lên, thế mà nó lại nhỏ đi. Vậy bước lùi không giải thích được khoảng cách này. Các tác giả cũng xem xét nhiệt độ và lượng monomer, và những thứ ấy cũng không giải thích được. Họ chỉ viết rằng các tỉ số khác nhau, trong khi hỗn hợp trôi gần như theo cùng một cách ở cả hai công trình. Trong những gì chúng tôi đã đọc, chưa ai giải thích được điều này.

Và còn một điều nữa mà mọi người đọc bảng số nên biết. Để tính bước lùi, bạn cần một hằng số, và có hai hằng số đã công bố. Với một hằng số, các tác giả được 0,68 và 0,68 cho butyl acrylate và itaconate. Với hằng số kia, họ được 0,71 và 1,36. Họ viết rằng cả hai cách khớp đều tương đối tốt. Các điểm không phân biệt được hai cách.

Vậy cùng những điểm ấy đã cho hai cặp số, và gần như cùng một sự trôi ở hai phòng thí nghiệm cũng đã cho hai cặp số. Một tỉ số không phải là một tính chất nằm sẵn trong phân tử, như khối lượng của nó. Nó là cái đi ra khi ta cho *các điểm* đi qua một *bức tranh*. Hãy đổi bức tranh, và con số thay đổi, dù không điểm nào xê dịch.

## Cần ghi lại những gì {#sec:cop-what-to-write}

::: figure fig:cop-time-line {fig=m1-09-time-line-of-copolymers width=1}
Vài năm tháng của copolymer. Thang không đều.
:::

Sau tám mươi năm (@fig:cop-time-line), các tỉ số của cùng một cặp vẫn khác nhau từ sách này sang sách khác, và năm 2025 một bài tổng quan đã đi qua mọi cách tính chúng [@zapata2025]. Chúng tôi mới chỉ đọc nhan đề của nó. Nhưng bây giờ bạn tự lập được danh sách của mình. Khi bạn thấy một tỉ số trong bảng, hãy hỏi:

- Ở nhiệt độ nào, và trong dung môi nào?
- Đến độ chuyển hoá nào? Hỗn hợp khi ấy có còn là hỗn hợp đã ghi không?
- Các điểm được khớp trong hình vuông, hay trên một đường bị ép cho thẳng?
- Đằng sau nó là bức tranh nào: chỉ đơn vị cuối cùng, hai đơn vị cuối cùng, hay có một bước lùi?
- Và sai số là bao nhiêu, ở *cả hai* tỉ số?
