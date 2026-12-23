---
title: Một con số nhân với một đơn vị
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/01-a-number-times-a-unit.md
source_hash: 6b58a350
translator: agent:vi-2026-12
reviewed_by: ""
---

B. G. thật ra đã làm gì khi ghi 12,4 mm? Một cây thước là một hàng những mảnh bằng nhau. Mỗi mảnh dài một milimét, và người ta in chúng nối tiếp nhau. Em đặt hàng mảnh ấy bên cạnh xấp giấy rồi đếm. Có mười hai mảnh trọn vẹn, và thêm khoảng bốn phần mười của mảnh thứ mười ba.

Vậy là em đã so sánh hai độ dài, của xấp giấy và của một milimét, và hỏi độ dài thứ nhất gấp mấy lần độ dài thứ hai. Đằng sau phép đo nào cũng có một phép so sánh như thế, kể cả khi bạn không thấy hàng mảnh nào. Đồng hồ so thời gian của một cuộc chạy với những nhịp của một thứ dao động đều đặn. Cân nhà bếp so quả táo trên đĩa cân với một quả cân chuẩn đã từng đứng ở đó khi người ta chỉnh cân.

::: definition def:val-quantity-value (Giá trị của một đại lượng) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
Đại lượng là một tính chất có độ lớn của một vật: một độ dài, một khối lượng, một nhiệt độ. [Đơn vị]{.idx} là một đại lượng cùng loại mà mọi người đã thoả thuận dùng để so sánh. Giá trị của một đại lượng là một con số nhân với một đơn vị:
$$ \text{đại lượng} = \text{con số} \times \text{đơn vị}. $$ {#eq:val-number-times-unit}
:::

Dấu nhân ở đây là dấu nhân thật, dù không ai viết nó ra. Bề dày 12,4 mm là 12,4 lần một milimét. Nhờ vậy bạn có thể tính với đơn vị như tính với các chữ. Chia 12,4 mm cho 1 mm thì còn lại 12,4. Chia cho 160 tờ thì được 0,0775 mm cho mỗi tờ.

## Một hàng mảnh khác {#sec:val-another-row}

Nhiều cây thước ở Hoa Kỳ có một cạnh thứ hai, trên đó mỗi inch được chia thành 16 mảnh. Một inch dài đúng 25,4 mm, không sai một chút nào [@thompson2008, Appendix B.8]. Nếu đo bằng cạnh ấy thì B. G. đã đọc được số nào? @fig:val-count-of-pieces đặt cả hai cạnh bên xấp giấy của em.

::: figure fig:val-count-of-pieces {fig=f3-01-count-of-pieces width=1}
Một xấp giấy bên hai hàng mảnh. Mảnh lớn hơn thì xếp vào xấp giấy được ít lần hơn. Trong cả hai trường hợp, xấp giấy dày như nhau.
:::

::: example ex:val-sixteenths (Xấp giấy tính theo một phần mười sáu inch)
Một mảnh của cạnh thứ hai là
$$ \frac{\qty{25.4}{mm}}{16} = \qty{1.5875}{mm}. $$
Xấp giấy dày \qty{12.4}{mm}, vậy số mảnh là
$$ \frac{\qty{12.4}{mm}}{\qty{1.5875}{mm}} = \qty{7.8}{}. $$
Đơn vị lớn gấp 1,5875 lần milimét, nên con số bằng 12,4 chia cho 1,5875. Thử lại: $7{,}8 \times \qty{1.5875}{mm} = \qty{12.4}{mm}$.
:::

Ở đây con số mà thiếu đơn vị thì chẳng có giá trị gì. "Xấp giấy là 7,8" và "xấp giấy là 12,4" đều đúng, và đều vô dụng. Con số và đơn vị đi với nhau: cái này lớn lên bao nhiêu lần thì cái kia nhỏ đi bấy nhiêu lần. Tích của chúng là xấp giấy, và xấp giấy thì chẳng quan tâm bạn có cây thước nào.

Với các đơn vị quen thuộc, việc đổi còn dễ hơn, vì chúng hơn kém nhau những bậc mười. Các chữ số giữ nguyên, chỉ có dấu phẩy dời chỗ, như trong @fig:val-one-length-three-scales.

::: figure fig:val-one-length-three-scales {fig=f3-01-one-length-three-scales width=0.8}
Kết quả đầu tiên của B. G. cho một tờ giấy, trên ba thang đo. Ba giá trị bằng nhau. Dữ liệu: [@youden1984, Table 1].
:::

Bức hình này làm rõ một điều về các số không. Trong 0,00775 cm có ba số không đứng trước chữ số 7 đầu tiên, trong 0,0775 mm có hai, và trong 77,5 µm không có số nào. Từ số đầu đến số cuối, phép đo không hề tốt lên. Các số không ở phía trước chỉ cho biết dấu phẩy nằm ở đâu. Điều B. G. tìm ra là ba chữ số 7, 7 và 5, dù viết theo đơn vị nào, và chữ số 5 đáng ngờ đến đâu thì theo đơn vị nào cũng vậy. Viết một kết quả theo đơn vị nhỏ không làm nó tinh hơn.

## Mẹo với 160 tờ giấy {#sec:val-many-at-once}

Một cây thước chia milimét làm sao nói được gì về một tờ giấy mỏng hơn thế mười ba lần? Nếu bạn đặt một tờ duy nhất cạnh thước thì nó chịu. B. G. để 160 tờ nằm chồng lên nhau, và cây thước chỉ phải đo 12,4 mm. Đó là một độ dài vừa sức với nó. Phép chia đến sau, và phép chia ấy không chỉ chia bề dày. Nếu em đọc sai bề dày của xấp 0,2 mm thì phần sai của mỗi tờ chỉ là $\qty{0.2}{mm}/160 = \qty{0.0013}{mm}$.

Bạn sẽ còn gặp lại mẹo này. Muốn tìm khối lượng của một giọt nước, hãy cân một trăm giọt. Muốn tìm thời gian con lắc đung đưa một lần, hãy để nó đung đưa năm mươi lần.

Con số 160 cũng là một phép đo, loại đơn giản nhất. Đơn vị là một tờ, và bạn đếm. B. G. thậm chí không đếm từng tờ. Số trang đã đếm hộ em. Từ trang 67 đến trang 387 có 320 trang, và mỗi tờ có hai trang. Khi đếm thì không có phần lẻ của đơn vị, nhưng vẫn có thể đếm sai. Nếu ở đầu xấp có hai tờ dính vào nhau thì không ai nhận ra.

## Một kết quả gồm những gì {#sec:val-parts-of-a-result}

Một người bạn nói với bạn: "Giấy có 0,0770." Đó là trung bình của bốn kết quả của B. G., nhưng bạn chẳng dùng nó vào việc gì được. @fig:val-parts-of-a-result cho thấy còn thiếu gì.

::: figure fig:val-parts-of-a-result {fig=f3-01-parts-of-a-result width=1}
Một kết quả gồm năm phần. Bốn phần đã điền xong. Phần thứ năm là việc của chương này.
:::

Hai ô đầu cho biết con số nói về cái gì. @sec:what-exactly-do-you-mean sẽ cho thấy chúng quan trọng đến mức nào. Sau đó là con số và đơn vị. Ô cuối nói bạn được tin con số đến đâu, và nó vẫn còn trống. Trên phiếu, B. G. không viết gì về điều này, mà phiếu cũng không có chỗ để viết.

## Những con số không phải là phép đo {#sec:val-no-measurement}

Nước ở 20 °C có nóng gấp đôi nước ở 10 °C không? Nhìn con số thì có vẻ như vậy. Hãy đổi đơn vị, như ta đã làm với inch. Theo kelvin, hai nhiệt độ ấy là 293,15 K và 283,15 K, và tỉ số của chúng là 1,035. Cái "gấp đôi" đã biến mất (@fig:val-twice-as-warm).

::: figure fig:val-twice-as-warm {fig=f3-01-twice-as-warm width=0.85}
Hai nhiệt độ, vẽ từ số không của thang kelvin. Con số theo °C chỉ là đoạn cuối màu nâu đỏ ở bên phải đường đứt nét.
:::

Với độ dài thì chuyện này không thể xảy ra. Một xấp dày gấp đôi xấp khác thì tính theo inch cũng dày gấp đôi. Lí do nằm ở số không. Độ dài bằng không là không có độ dài nào cả, dù theo đơn vị nào. Nhưng 0 °C không có nghĩa là "không có nhiệt độ". Đó là một cái mốc mà con người đặt ở 273,15 K, gần điểm nóng chảy của nước đá [@sibrochure2019, Section 2.3.1]. Vậy nhiệt độ theo °C cho biết nó cách cái mốc ấy bao xa. @eq:val-number-times-unit đúng cho khoảng cách ấy chứ không đúng cho chính nhiệt độ. Với hiệu thì yên tâm: từ 10 lên 20 °C là nóng thêm 10 °C, và theo kelvin cũng là 10.

Có những con số còn nói được ít hơn nữa. Trên thang đo cơn đau từ 0 đến 5, mức 4 đau hơn mức 2. Không ai nói được rằng nó đau gấp đôi, vì không có đơn vị nào của cơn đau để đặt bên cạnh. Từ điển quốc tế về đo lường gọi con số như vậy là đại lượng thứ tự [@jcgm2012, 1.26]: nó chỉ cho biết cái nào hơn cái nào. Còn số điện thoại thì ngay cả thứ tự cũng không có ý nghĩa gì. Nó là một cái tên viết bằng chữ số.

Vậy gặp con số nào bạn cũng hãy hỏi hai câu. Đơn vị là gì? Và nếu con số gấp đôi thì thứ ấy có gấp đôi không?

::: check chk:number-times-unit
1. Xấp thứ ba của B. G. dày 20,0 mm. Tính theo xentimét và theo một phần mười sáu inch thì nó dày bao nhiêu?
2. Hai học sinh đo cùng một tờ giấy. Một người ghi 0,078 mm, người kia ghi 78 µm. Ai đo tốt hơn?
3. Những thứ nào sau đây là một con số nhân với một đơn vị? Chiều cao 1,72 m; điểm 2 môn hoá; nhiệt độ nóng chảy 80 °C; xe buýt mang số 17; 24 học sinh trong một lớp.
4. Một người bạn thấy 50 giọt nước có khối lượng 2,4 g. Một giọt có khối lượng bao nhiêu? Nếu cân sai 0,1 g thì kết quả cho một giọt sai bao nhiêu?
:::
