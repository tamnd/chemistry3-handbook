---
title: Từ trung bình đi ngược lại
source: content/S13-atoms-and-the-periodic-table/04-atoms-on-a-scale/04-back-from-the-mean.md
source_hash: c9a69cda
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái bảng trên tường cho bạn trung bình. Giả sử bạn còn biết khối lượng của hai đồng vị. Bạn có tìm ra được mỗi loại có bao nhiêu nguyên tử, mà không cần máy nào không?

Được. Cái bập bênh dùng được theo cả hai chiều. Nếu bạn biết chân đỡ đứng ở đâu, bạn biết hai đống phải thế nào.

## Đi được bao xa trên con đường {#sec:iso-road}

Đồng có hai đồng vị, 62,930 u và 64,928 u. Bảng trên tường ghi 63,546. Trong @fig:iso-copper-back, hai khối lượng là hai đầu của một con đường, và trung bình là một lá cờ trên đó.

::: figure fig:iso-copper-back {fig=s13-04-copper-back width=1}
Con đường từ đồng-63 đến đồng-65. Lá cờ đã đi được 0,616 u trong 1,998 u.
:::

Hãy bắt đầu với toàn nguyên tử nhẹ. Lá cờ đứng ở đầu bên trái. Mỗi nguyên tử nặng thêm vào làm nó dịch sang phải. Khi mọi nguyên tử đều nặng, lá cờ ở đầu bên phải. Vậy chỗ của lá cờ cho biết tỉ lệ của đồng vị nặng.

::: example ex:iso-copper-back (Tỉ lệ của đồng-65)
Lá cờ đã đi được
$$ \qty{63.546}{} - \qty{62.930}{} = \qty{0.616}{} $$
và cả con đường là
$$ \qty{64.928}{} - \qty{62.930}{} = \qty{1.998}{}. $$
Vậy tỉ lệ của đồng vị nặng là
$$ x_2 = \frac{\qty{0.616}{}}{\qty{1.998}{}} = \qty{0.308}{}. $$
Đó là 30,8 phần trăm. Phần còn lại, 69,2 phần trăm, là đồng-63.

*Có khớp không?* Các tỉ lệ đo được là 69,15 và 30,85 phần trăm [@iaealivechart2026]. Đặt chúng vào @eq:iso-weighted-mean, bạn lại được 63,546.
:::

Ở đây khối lượng thật là quan trọng. Với các số nguyên 63 và 65, cùng thứ đồng ấy sẽ có trung bình 63,62 chứ không phải 63,55. Nếu bạn đi ngược từ 63,546 với các số nguyên, bạn được 27,3 phần trăm chứ không phải 30,8. Khối lượng chênh nhau một ít mà tỉ lệ chênh nhau nhiều.

## Ba đồng vị thì mất lối về {#sec:iso-many-mixtures}

Bây giờ hãy thử với magnesium (magie). Nó có ba đồng vị gần 24, 25 và 26 u, và bảng trên tường ghi 24,305. @fig:iso-mix-to-match cho thấy ba hỗn hợp. Cả ba đều có trung bình này.

::: figure fig:iso-mix-to-match {fig=s13-04-mix-to-match width=1 interactive=mix-to-match}
Ba hỗn hợp của các đồng vị magnesium có cùng một trung bình. Các con số là tỉ lệ tính bằng phần trăm. Chỉ có (b) là magnesium của thiên nhiên.
:::

Một con số không thể cho bạn biết hai tỉ lệ chưa biết. Hãy lấy ở mỗi đầu một nguyên tử và đặt hai nguyên tử vào giữa. Trung bình hầu như không dịch chuyển. Vậy cái bảng trên tường không biết đó là hỗn hợp nào. Với ba đồng vị trở lên thì bạn cần phổ khối lượng.

Chiều đi thì lúc nào cũng được: từ các tỉ lệ đến trung bình chỉ có một đáp số. Chiều về thì chỉ được khi có hai đồng vị.

::: lean law:iso-weighted-mean
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra chiều về. Với hai đồng vị có khối lượng khác nhau, không có hai hỗn hợp nào cùng một trung bình. Với ba đồng vị như thế, khi cả ba đều có mặt, lúc nào cũng còn một hỗn hợp khác có cùng trung bình.
:::

## Hai nguyên tử nối với nhau {#sec:iso-chlorine-molecule}

Khí chlorine gồm các phân tử $\ce{Cl2}$. Số 2 nhỏ nói rằng có hai nguyên tử nối với nhau. Những cặp ấy có khối lượng nào, và mỗi loại có bao nhiêu?

::: example ex:iso-chlorine-molecule (Ba đỉnh từ hai đồng vị)
Hãy lấy hai nguyên tử, lần lượt từng nguyên tử một. Nguyên tử thứ nhất nhẹ với tỉ lệ 0,758. Nguyên tử thứ hai cũng nhẹ với tỉ lệ ấy, dù nguyên tử thứ nhất là loại nào. Vậy cả hai cùng nhẹ trong
$$ \qty{0.758}{} \times \qty{0.758}{} = \qty{0.575}{} $$
số cặp. Cũng theo cách ấy, cả hai cùng nặng trong $0{,}242 \times 0{,}242 = 0{,}059$ số cặp. Mỗi loại một nguyên tử thì có hai cách xảy ra, nhẹ rồi nặng hoặc nặng rồi nhẹ:
$$ 2 \times \qty{0.758}{} \times \qty{0.242}{} = \qty{0.367}{}. $$
Vậy phổ của $\ce{Cl2}$ có ba đỉnh, ở 70, 72 và 74 u, với 57,5; 36,7 và 5,9 phần trăm.
:::

@fig:iso-chlorine-pairs vẽ các tích ấy thành những ô của một hình vuông. Ô lớn là cặp gồm hai nguyên tử nhẹ. Đỉnh ở 72 đến từ hai ô.

::: figure fig:iso-chlorine-pairs {fig=s13-04-chlorine-pairs width=1}
Các cặp của chlorine là những phần của một hình vuông, và ba đỉnh của chúng.
:::

Đây là bằng chứng thứ hai rằng con số trên tường là một trung bình. Nếu mọi nguyên tử chlorine đều có 35,45 u thì mọi cặp có 70,90 u, và chỉ có một đỉnh.

## Chì từ hai mỏ {#sec:iso-two-leads}

Từ đầu đến giờ chúng ta nói như thể tỉ lệ các đồng vị ở đâu cũng như nhau. Với phần lớn các nguyên tố thì điều đó gần đúng. Với chì thì không.

Năm 1914, phòng thí nghiệm của Theodore Richards ở Harvard cân hai loại chì. Chì thường cho 207,2. Chì từ một thứ quặng uranium (urani) ở Bohemia cho 206,6 [@richards1919]. Gần như cùng lúc ấy, Stefanie Horovitz và Otto Hönigschmid cũng tìm thấy một chênh lệch như thế. Cả hai loại đều là chì tinh khiết, và cả hai đều được cân cẩn thận. Làm sao một nguyên tố có hai con số?

@fig:iso-lead-from-two-mines cho câu trả lời. Bên trái là các tỉ lệ trong quặng của một mỏ ở Idaho [@usgsbelt1984]. Bên phải có nhiều chì-206 hơn, vì vậy chân đỡ của bập bênh đứng lệch hơn về bên trái.

::: figure fig:iso-lead-from-two-mines {fig=s13-04-lead-from-two-mines width=1}
Hai loại chì. Các thanh bên trái là số đo. Ở bên phải người ta chỉ đo trung bình, còn các thanh là một hỗn hợp có trung bình ấy. Chúng tôi đã tính ra nó.
:::

Phần chì-206 dư ra từ đâu đến? Uranium biến thành nó, rất chậm, qua hàng tỉ năm. Chương 12 kể việc ấy xảy ra thế nào.

## Chữ số cuối cùng {#sec:iso-last-figure}

Bây giờ hãy nhìn cái bảng trên tường một lần nữa. Vàng có 196,97 hoặc còn nhiều chữ số hơn. Chì chỉ có 207,2. Có ai đó cân chì ẩu chăng?

Không. Mỗi con số có đúng từng ấy chữ số mà thiên nhiên cho phép. @fig:iso-last-figure so sánh bốn nguyên tố. Cái dải cho biết trung bình có thể xê dịch bao xa từ mẫu này sang mẫu khác trong thiên nhiên [@ciaaw2026].

::: figure fig:iso-last-figure {fig=s13-04-last-figure width=1}
Bốn con số trong bảng và bề rộng dải của chúng. Có bao nhiêu chữ số là tuỳ theo cái dải.
:::

Vàng có một đồng vị. Không có gì để trộn, nên con số ấy là khối lượng của từng nguyên tử vàng, và nó có thể có nhiều chữ số. Chlorine có hai, và tỉ lệ của chúng ở mỗi nơi khác nhau một chút. Trung bình nằm giữa 35,446 và 35,457, và bảng trên tường in 35,45. Với chì, dải đi từ 206,14 đến 207,94. Ngay cả số 2 sau dấu phẩy cũng chỉ đúng với chì thường. Trong một số loại đá, trung bình lệch đi cả một đơn vị.

Vậy 35,45 là gì? Đó là khối lượng trung bình của những nguyên tử chlorine mà bạn gặp trên Trái Đất, so với một phần mười hai của một nguyên tử carbon-12. Nó đúng cho một đám đông và không đúng cho nguyên tử riêng lẻ nào. Và khi biết hai khối lượng, nó còn cho bạn biết cả đám đông ấy: trong một trăm nguyên tử có khoảng 76 nguyên tử nhẹ và 24 nguyên tử nặng.

::: check chk:back-from-the-mean
1. Một nguyên tố có hai đồng vị 20,0 u và 22,0 u. Trung bình là 20,5 u. Tỉ lệ của đồng vị nặng là bao nhiêu?
2. Vì sao cách ấy không dùng được cho magnesium?
3. Với nhôm, bảng trên tường in được nhiều chữ số, 26,982 và hơn nữa. Bạn kết luận gì về các đồng vị của nó?
:::
