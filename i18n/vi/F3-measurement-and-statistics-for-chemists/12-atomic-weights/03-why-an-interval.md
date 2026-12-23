---
title: Vì sao là một khoảng?
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/03-why-an-interval.md
source_hash: faceba2b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phòng thí nghiệm mua hydrogen trong một bình thép. Nguyên tử khối của nó là bao nhiêu? Bạn có thể nghĩ đến nước chuẩn, 1,00798. Nhưng phần lớn hydrogen bán trên thị trường chưa bao giờ là nước biển. Người ta làm nó từ khí thiên nhiên, và trên đường đi nó chỉ còn ít nguyên tử nặng. Bình nghèo nguyên tử nặng nhất trong một cuộc khảo sát các tài liệu đã công bố có $\delta = -813$ ‰ [@usgsranges2002, table 3]. Theo @der:awt-from-delta, đó là nguyên tử khối 1,007854.

Hãy so với hai cốc nước. Giữa nước cam và nước máy, ta vật lộn vì 0,000005. Từ nước chuẩn đến bình khí là 0,000127, gấp 25 lần. Mà không ai làm nhầm cả. Biển có con số của biển, bình khí có con số khác, và mỗi số được biết đến sáu chữ số thập phân hoặc hơn.

@fig:awt-interval-of-hydrogen cho thấy cuộc khảo sát ấy tìm được gì ở tám nhóm vật liệu.

::: figure fig:awt-interval-of-hydrogen {fig=f3-12-interval-of-hydrogen width=1}
Nguyên tử khối của hydrogen trong tám nhóm vật liệu, từ giá trị thấp nhất đến giá trị cao nhất mà cuộc khảo sát tìm được. Tính từ các delta trong [@usgsranges2002, table 3].
:::

Trong bảng chỉ có một ô cho hydrogen. Năm 1999 ô ấy ghi 1,00794(7) [@usgsranges2002, p. 4]. Đó là cách viết gọn của $1{,}00794 \pm 0{,}00007$, tức là từ 1,00787 đến 1,00801. Bình khí của chúng ta còn không nằm trong đó. Nhưng một dấu ± rộng hơn cũng không chữa được ô này, vì chính dấu ấy kể sai câu chuyện. Ta đã học đọc nó như sau: có một giá trị thật, ước lượng tốt nhất nằm ở giữa, và phần còn lại là điều ta chưa chắc. Ở đây không có một giá trị như thế, cũng không có điều chưa chắc như thế. Hydrogen từ biển và hydrogen từ bình khí là hai thứ khác nhau.

Vì vậy ngày nay trong ô có hai con số, [1,00784; 1,00811]. Đó là hai đầu của khoảng mà vật chất thông thường trải ra, và không con số nào ở giữa hơn những con số khác.

::: definition def:awt-standard (Bảng hứa điều gì) {lean="none: một quy ước cho bảng số, không có gì để chứng minh"}
**Nguyên tử khối chuẩn** của một nguyên tố thuộc về mọi *vật liệu bình thường* của nó chứ không thuộc về một mẫu. Khi nó là một khoảng, nó nói: hãy lấy một vật liệu bình thường, và nguyên tử khối của nguyên tố trong đó nằm giữa hai đầu này.

Nó không phải là độ không đảm bảo của một phép đo. Nó không có giá trị tốt nhất ở giữa. Và nó không hứa gì về những vật liệu đã bị thay đổi do chủ ý, hay do một tình cờ hiếm có của tự nhiên.
:::

Thế nào là bình thường? Uỷ ban lập ra bảng này có một câu cho điều đó. Vật liệu bình thường đến từ Trái Đất và là một nguồn mà thương mại, công nghiệp hay khoa học có thể dùng thật, để lấy nguyên tố ấy hoặc hợp chất của nó. Người ta không nghiên cứu nó vì một điều khác thường nào. Và các đồng vị của nó không bị thay đổi nhiều trong một thời gian ngắn, tính theo thước đo của địa chất [@possolo2015, example E33]. Nước biển là bình thường, nước cam và khí trong bình cũng vậy. Nước nặng từ nhà máy thì không. Không bảng nào che chở được bạn trước một cái chai mà ai đó đã phân loại từng nguyên tử.

::: example ex:awt-ends (Ở hai đầu có gì?)
Khoảng của hydrogen đi từ 1,00784 đến 1,00811. Ở mỗi đầu, trong một triệu nguyên tử có bao nhiêu nguyên tử nặng, và các delta là bao nhiêu?

*Giải.* Hãy đi ngược @der:awt-from-delta. Phần của nguyên tử nặng là $x = (A_\mathrm{r} - 1{,}0078250)/1{,}0062768$, như trong @eq:awt-share. Tỉ số là $x/(1-x)$, và @eq:awt-delta cho delta.

| | Đầu dưới | Nước chuẩn | Đầu trên |
| -------- | ----- | ----- | ----- |
| $A_\mathrm{r}$ | 1,00784 | 1,0079817 | 1,00811 |
| Số nguyên tử nặng trong một triệu | khoảng 15 | 156 | khoảng 283 |
| $\delta$ | khoảng $-900$ ‰ | 0 | khoảng $+820$ ‰ |

*Nhìn lại.* Các delta này chỉ có thể là số tròn. Hai đầu được in với năm chữ số thập phân, và nửa đơn vị của chữ số cuối đã là 32 ‰. Từ đầu này sang đầu kia, số nguyên tử nặng tăng gần 20 lần, còn nguyên tử khối tăng 0,03 phần trăm. Cả hai điều đều đúng. Nguyên tử nặng ít đến nỗi ngay cả như thế cũng hầu như không làm trung bình nhúc nhích. @fig:awt-heavy-atoms-at-the-ends cho thấy cả hai điều.

*Một chỗ trống mà chúng tôi để ngỏ.* Ở một phía, cuộc khảo sát năm 2002 dừng lại ở $-836$ ‰, gần đầu dưới. Ở phía kia, bảng của nó kết thúc với $+180$ ‰, trong hydrogen của không khí, và như thế mới là 1,00801. Trong bài, cuộc khảo sát còn kể về một thứ nước lạ từ một giếng ở một mỏ khí của Pháp, với $+375$ ‰, và ngay cả nó cũng chỉ là 1,00804 [@usgsranges2002, p. 5]. Vậy phải có một vật liệu gần đầu trên được tìm ra sau đó. Chúng tôi không tìm thấy trang nào mở cho mọi người mà nêu tên nó.
:::

::: figure fig:awt-heavy-atoms-at-the-ends {fig=f3-12-heavy-atoms-at-the-ends width=1}
Các nguyên tử nặng trong một triệu nguyên tử hydrogen, ở hai đầu của khoảng và trong nước chuẩn. Các nguyên tử khác không được vẽ. Các thanh bên dưới cho biết ba nguyên tử khối. Chúng có khác nhau, nhưng khác ít hơn bề dày đường viền của một thanh.
:::

## Đo rất tốt, mà vẫn rộng {#sec:awt-measure-or-nature}

Thấy [1,00784; 1,00811], bạn có thể nghĩ rằng hydrogen khó đo. Sự thật thì ngược lại. Khoảng này rộng chính vì các phép đo tốt đến thế. Một dụng cụ thô sẽ không thấy bình khí khác với biển, và khi ấy một con số kèm dấu ± là đủ.

@fig:awt-measure-or-nature so sánh hai bề rộng cho bảy nguyên tố. Với hydrogen, khoảng của tự nhiên rộng gấp 1700 lần độ phân tán thường gặp của một phép đo. Nếu khoảng này là một con đường dài một kilômét, thì một phép đo tìm được chỗ của bạn trên đó chính xác đến 60 xentimét.

::: figure fig:awt-measure-or-nature {fig=f3-12-measure-or-nature width=0.85}
Độ phân tán thường gặp của một phép đo, và bề rộng của khoảng trong bảng. Mỗi bước sang phải là gấp 10 lần. Độ phân tán của các delta lấy từ [@usgsranges2002], rồi tính thành nguyên tử khối như trong @der:awt-from-delta.
:::

Ngày nay mười bốn nguyên tố có một khoảng (@fig:awt-interval-elements). Trong đó có trật tự nào không? Nhiều nguyên tố trong số ấy là nhẹ, từ hydrogen đến chlorine. Với một nguyên tử nhẹ, thêm một neutron là khối lượng khác đi nhiều, nên quá trình nào phân loại theo khối lượng cũng làm việc dễ dàng. Sự sống, mưa và đá phân loại hydrogen, carbon, nitơ và oxygen mỗi ngày. Ba nguyên tố nặng cũng có khoảng, và với chì thì lí do lại khác. Mục sau sẽ nói về nó.

::: figure fig:awt-interval-elements {fig=f3-12-interval-elements width=1}
Các nguyên tố có nguyên tử khối chuẩn là một khoảng.
:::

Một nguyên tố cũng có thể chuyển từ nhóm này sang nhóm kia, khi có người tìm ra một vật liệu mà chưa ai để mắt tới. @fig:awt-table-changes cho thấy năm ô ngày trước là một giá trị kèm dấu ±. Lần nào con số cũ cũng nằm trong khoảng ngày nay. Ở argon bạn thấy một con số có thể mù đến mức nào. Con số 39,948(1) tốt cho argon của không khí. Trong một số loại đá và khí, argon khác đến nỗi khoảng ngày nay rộng gấp 85 lần.

::: figure fig:awt-table-changes {fig=f3-12-table-changes width=0.85}
Con số cũ, màu nâu, vẽ trên khoảng của ngày nay. Các số của hydrogen, carbon và chlorine lấy từ bảng năm 1999 [@usgsranges2002], của argon và chì lấy từ bài tổng kết năm 2013 [@nistisotopes2015].
:::

## Một con số rút ra từ một khoảng {#sec:awt-one-number}

Bạn vẫn cần một con số cho máy tính cầm tay. Nếu biết mẫu của mình, hãy lấy nguyên tử khối của chính nó. Nếu không biết gì, bạn ở đúng chỗ của chúng ta khi nói về bước số của cái cân (@sec:val-one-number-for-the-step): giá trị nằm giữa hai đầu, và không chỗ nào ở giữa hơn chỗ nào.

::: derivation der:awt-interval (Một giá trị và một độ không đảm bảo từ một khoảng) {lean="none: hình phẳng của der:val-step với những chữ cái khác"}
Cho khoảng đi từ $a$ đến $b$, và cho mọi chỗ trong đó có khả năng như nhau. Đây là hình phẳng của @der:val-step, và $b - a$ là bước số. Vậy hãy lấy điểm giữa, và
$$ A_\mathrm{r} = \frac{a + b}{2}, \qquad u(A_\mathrm{r}) = \frac{b - a}{\sqrt{12}}. $$ {#eq:awt-interval}
Với hydrogen ta được 1,007975 với $u = 0{,}00027/\sqrt{12} = 0{,}00008$.
:::

"Có khả năng như nhau" là điều ta chọn, vì ta không biết gì hơn. @fig:awt-interval-of-hydrogen cho thấy vật chất không trải đều như vậy: hydrogen trong biển nhiều hơn hẳn hydrogen trong mọi bình khí gộp lại. Vì thế nếu mẫu của bạn là nước, bạn có biết hơn. Mọi loại nước tự nhiên trong bảng của cuộc khảo sát nằm giữa 1,00790 và 1,00800, và @eq:awt-interval với hai đầu này cho độ không đảm bảo 0,00003.

Nhiều bảng in một con số ngắn bên cạnh khoảng, hoặc thay cho nó. Với hydrogen đó là 1,0080, với chlorine là 35,45. Những số này đủ tốt cho gần như mọi việc, và vì có khoảng nên chúng ít chữ số như vậy: thêm chữ số là hứa một điều về cái chai của bạn mà không ai biết.

::: check chk:why-an-interval
1. Một học sinh đọc [15,99903; 15,99977] cho oxygen và nói: "Họ đo nhiều lần và được các kết quả nằm giữa hai số này." Thật ra người ta đã tìm thấy gì?
2. Các con sông ở Hoa Kỳ có delta từ $-198$ đến $+12$ ‰. Chúng dùng tới phần nào của khoảng hydrogen?
3. Bạn mua boric acid mà người ta đã lấy đi đồng vị nhẹ của boron (bo) để dùng cho một lò phản ứng. Bạn có được dùng khoảng trong bảng không?
4. Điều nào cho bạn nhiều hơn: đo nguyên tử khối của hydrogen trong chai *của bạn*, hay đo khoảng trong bảng tốt hơn nữa?
:::
