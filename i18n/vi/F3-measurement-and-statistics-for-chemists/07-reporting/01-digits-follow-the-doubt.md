---
title: Chữ số đi theo độ không đảm bảo
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/01-digits-follow-the-doubt.md
source_hash: c0f85db1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy gõ bốn khối lượng của Rayleigh vào một bảng tính và hỏi trung bình. Nó trả lời 2,3000775 g. Hỏi tiếp độ lệch chuẩn rồi chia cho hai, bạn được 0,000909619 g. Máy không sai. Nó không hề biết các con số dùng để làm gì, nên in ra đủ số chữ số mà ô chứa được.

Chương 1 có hai quy tắc cho việc cần làm lúc này: viết độ không đảm bảo với một chữ số, hoặc với hai chữ số nếu chữ số đầu là 1 hay 2, và cho giá trị dừng ở cùng hàng thập phân. Khi đó bạn phải tin mà làm theo. Giờ ta xem chúng từ đâu ra, và phá quy tắc thì mất gì.

## Độ không đảm bảo có mấy chữ số? {#sec:rep-digits-of-the-doubt}

Phải làm tròn độ không đảm bảo trước, vì giá trị theo nó. Trong các chữ số 909619, bao nhiêu chữ số có ý nghĩa?

Số 0,0009 đến từ bốn số đọc, mà độ lệch chuẩn từ bốn số đọc thì không được biết rõ. Theo @eq:sca-s-of-s, nó lệch cỡ $1/\sqrt{2 \times 3} = 0{,}41$ lần chính nó. Vậy độ không đảm bảo đo chuẩn của trung bình cũng có thể là 0,0005 g hay 0,0013 g. Chữ số đầu, số 9, chỉ là một chỉ dẫn thô. Năm chữ số sau nó là phép tính của bảng tính.

Thế sao không luôn lấy một chữ số? Vì làm tròn đến một chữ số cũng gây hại theo cách riêng, và hại nhiều hay ít tuỳ ở chữ số đầu. Làm tròn 0,0014 thành 0,001 thì gần một phần ba độ không đảm bảo mất đi. Làm tròn 0,0094 thành 0,009 thì bạn chỉ mất một phần 24. @fig:rep-one-digit-or-two cho thấy mức thay đổi với mọi số từ 1 đến 10.

::: figure fig:rep-one-digit-or-two {fig=f3-07-one-digit-or-two width=0.85}
Độ không đảm bảo có thể thay đổi bao nhiêu khi bạn làm tròn nó. Đường mảnh là khi lấy một chữ số. Tệ nhất là khi chữ số đầu là 1 hoặc 2. Đường đậm là theo quy tắc của sách này, lấy hai chữ số ở chỗ ấy.
:::

Với một chữ số, một độ không đảm bảo bắt đầu bằng 1 có thể thay đổi một phần ba, và bắt đầu bằng 2 thì một phần năm. Thêm chữ số thứ hai ở hai chỗ này, nó không bao giờ thay đổi quá chừng 14 phần trăm. Khi có không quá 25 số đọc, mức ấy còn nhỏ hơn phần ta vốn không biết về nó. Đó là lí do của quy tắc, và lí do này thuộc về thói quen cũng nhiều như về lôgic. Có phòng thí nghiệm luôn viết hai chữ số. Bản hướng dẫn mà các phòng thí nghiệm dùng chung nói "nhiều nhất hai chữ số có nghĩa" và để phần còn lại cho óc phán đoán [@jcgm2008, 7.2.6]. Nó nói thêm rằng bạn có thể làm tròn lên một độ không đảm bảo ở sát bên: 10,47 có thể thành 11.

## Giá trị dừng ở đâu? {#sec:rep-where-the-value-ends}

Trung bình của Rayleigh có độ không đảm bảo 0,0009 g, nên giá trị dừng ở chữ số thập phân thứ tư: 2,3001 g. Chương 1 gọi các chữ số sau chỗ ấy là mực không có ý nghĩa. Giờ ta nói được chúng ít ý nghĩa đến mức nào.

::: derivation der:rep-rounding (Làm tròn một giá trị thì mất gì) {lean="none: quy tắc cộng bình phương và bước số được suy ra ở chỗ khác, phần còn lại là phép tính số học"}
Một giá trị có độ không đảm bảo đo chuẩn $u$. Bạn làm tròn nó đến từng bước $d$.

1. Làm tròn một giá trị cũng giống như một cái cân làm tròn. Theo @eq:val-step, việc đó thêm một độ không đảm bảo $d/\sqrt{12}$.
2. Ta không biết gì về chỗ của giá trị giữa hai bước. Vậy sai số của phép đo và sai số làm tròn không biết gì về nhau, và các bình phương của chúng cộng lại (@eq:sca-squares-add):
$$ u_\mathrm{total} = \sqrt{u^2 + \frac{d^2}{12}} = u\,\sqrt{1 + \frac{1}{12}\left(\frac{d}{u}\right)^2}. $$ {#eq:rep-rounding}
3. Lấy $d = u/10$. Biểu thức dưới căn là $1 + 0{,}01/12 = 1{,}00083$, và căn là 1,0004. Độ không đảm bảo tăng 0,04 phần trăm.
4. Lấy $d = u$. Căn là 1,041, vậy độ không đảm bảo tăng 4 phần trăm.
5. Lấy $d = 10\,u$. Căn là 3,06. Giờ thì sai số làm tròn lớn hơn cả phép đo.
:::

Với trung bình của Rayleigh, $d = 0{,}0001$ g và $u = 0{,}00091$ g, nên trường hợp này gần với bước 3. Dừng ở chữ số thập phân thứ tư thì không mất gì. Chữ số thứ năm chỉ giữ lại được năm phần vạn của một độ không đảm bảo mà chính nó còn lệch cỡ 41 phần trăm. @fig:rep-cost-of-rounding có cả đường cong.

::: figure fig:rep-cost-of-rounding {fig=f3-07-cost-of-rounding width=0.85}
Độ không đảm bảo tăng thế nào khi một giá trị được làm tròn đến từng bước $d$. Cho đến khi bước lớn bằng $u$, hầu như không có gì xảy ra. Qua chỗ ấy thì việc làm tròn chiếm phần chính. Các chấm là trung bình của Rayleigh với hai, ba, bốn và năm chữ số thập phân. Trục $d/u$ là trục logarit.
:::

Hãy xem đường cong bắt đầu đi lên ở đâu. Với ba chữ số thập phân, 2,300 g, độ không đảm bảo chỉ tăng 5 phần trăm. Vậy quy tắc giữ thừa một chữ số so với mức cần cho một lần đọc kết quả. Đó là chút dự phòng cho người sau, người sẽ tính tiếp với con số của bạn rồi lại làm tròn. Thừa một chữ số thì ít hại. Có hại là thiếu một chữ số, hoặc có một chữ số không ai đánh giá được vì thiếu độ không đảm bảo.

Còn chính Rayleigh làm thế nào? Trong bài báo năm 1894, trung bình được in là 2,30008 g [@rayleigh1894, page 106 of the Scientific Papers]. Trong bài sau, một năm về sau, ông và William Ramsay đưa nó vào một danh sách cùng các số khác, và ở đó nó là 2,3001 g [@rayleighramsay1895, pages 130 and 132 of the Scientific Papers]. Không trang nào trong hai trang ấy cho độ không đảm bảo.

## Bạn tin được những chữ số nào? {#sec:rep-digits-in-grey}

Có một câu hỏi trông đơn giản. Ta viết 2,3001 g. Chữ số cuối, số 1, có đúng không?

Nhiều khả năng là không. Điều ta biết có thể vẽ thành một hình chuông, giữa ở trung bình và rộng 0,0009 g. Nếu làm tròn giá trị thật đến bốn chữ số thập phân thì bao nhiêu lần được 2,3001? Câu trả lời là 4 lần trong 100. Chữ số đứng trước nó còn kém hơn trò tung đồng xu một chút: giá trị thật làm tròn thành 2,300 trong 42 trên 100 trường hợp. Phần 2,30 thì chắc. @fig:rep-digits-in-grey in mỗi chữ số đậm nhạt theo khả năng đúng của nó.

::: figure fig:rep-digits-in-grey {fig=f3-07-digits-in-grey interactive=digits-in-grey width=1}
Trung bình của bốn lần cân đúng như bảng tính in ra, và tin được nó đến đâu. Số dưới mỗi chữ số là khả năng để giá trị thật và trung bình bằng nhau khi cả hai được làm tròn ở hàng ấy. Số này tính cho một hình chuông với $u = 0{,}0009$ g.
:::

Vậy sao ta viết một chữ số mà 96 lần trong 100 là sai? Vì các chữ số của một kết quả không phải là danh sách những chữ số chắc chắn. Chúng cho biết điểm giữa của một khoảng nằm ở đâu. Nếu bạn cắt số 1 vì nó không chắc, rồi cắt số không thứ ba vì nó chỉ như trò tung đồng xu, bạn còn lại 2,30 g. Ở đây may mắn là điểm giữa không dời đi mấy. Với 2,3047 ± 0,0009 g, điểm giữa sẽ dời đi năm lần độ không đảm bảo. Điều chưa chắc phải nằm trong độ không đảm bảo, còn giá trị ở yên chỗ các số đọc đã đặt nó (@fig:rep-cut-to-the-safe-digits).

::: figure fig:rep-cut-to-the-safe-digits {fig=f3-07-cut-to-the-safe-digits width=0.85}
Hai giá trị có cùng độ không đảm bảo đo chuẩn 0,0009 g, và chỗ mà việc cắt còn 2,30 g đặt chúng vào. Giá trị thứ nhất dời một phần mười thanh của nó. Giá trị thứ hai dời năm thanh. Chỉ giá trị thứ nhất là của Rayleigh.
:::

::: example ex:rep-three-ends (Ba cách kết thúc cho một trung bình)
Hãy viết trung bình 2,3000775 g kèm độ phân tán của một lần cân, kèm độ không đảm bảo đo chuẩn của trung bình, và kèm khoảng rộng của nhà hoá học thứ ba. Máy cho ba số 0,0018192; 0,00090962 và 0,0028944 g.

Số thứ nhất bắt đầu bằng 1 và số thứ ba bắt đầu bằng 2, nên cả hai giữ hai chữ số. Số thứ hai bắt đầu bằng 9 nên giữ một. Cả ba dừng ở chữ số thập phân thứ tư:
$$ \qty{0.0018}{g}, \qquad \qty{0.0009}{g}, \qquad \qty{0.0029}{g}, \qquad \text{và giá trị là } \qty{2.3001}{g}. $$
Viết gọn như ở Chương 1, kết quả thứ hai là 2,3001(9) g. Dấu ngoặc chứa độ không đảm bảo, tính theo đơn vị của chữ số cuối. Việc làm tròn đã dời giá trị bao nhiêu? Đã dời 0,00002 g, một phần bốn mươi độ không đảm bảo.
:::

## Quy tắc ở trường {#sec:rep-school-rule}

Có thể bạn đã học một quy tắc khác, không cần đến độ không đảm bảo. Quy tắc ấy đếm chữ số.

::: definition def:rep-significant-digits (Chữ số có nghĩa) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chữ số có nghĩa** của một số là tất cả các chữ số của nó, từ chữ số đầu tiên khác không đến chữ số cuối cùng được viết ra.
:::

Vậy 0,0775 có ba, và 2,3001 có năm. Các số không ở đầu chỉ cho biết dấu phẩy ở đâu, và chúng biến mất khi bạn đổi đơn vị. Các số không ở cuối thì được tính, vì có người viết chúng ra là có lí do: 2,30 g khẳng định nhiều hơn 2,3 g. Với một số nguyên như 2300 thì không thể biết, và khi đó một luỹ thừa của mười giúp được. $2{,}30 \times 10^3$ có ba.

Quy tắc ở trường nói: tích hoặc thương có số chữ số có nghĩa bằng thừa số có ít chữ số có nghĩa nhất. Đó là cách nhanh để đi theo độ không đảm bảo khi không ai viết nó ra. Quy tắc coi chữ số cuối của mỗi số là chữ số chưa chắc. Nó tốt đến đâu?

::: example ex:rep-school-rule (Một viên gạch men và quy tắc ở trường)
Một viên gạch men rộng 9,9 cm và dài 10,1 cm, mỗi chiều có độ không đảm bảo đo chuẩn 0,1 cm. Diện tích của nó là bao nhiêu?

*Theo quy tắc.* Chiều rộng có hai chữ số có nghĩa, chiều dài có ba. Tích 99,99 được hai:
$$ \qty{1.0}{} \times 10^2\ \mathrm{cm^2}. $$
*Theo độ không đảm bảo.* Cả hai chiều đều chưa chắc 1 phần trăm. Chiều rộng sai 1 phần trăm thì diện tích đổi 1 phần trăm, và với chiều dài cũng vậy. Hai sai số không biết gì về nhau, nên các bình phương cộng lại, và diện tích chưa chắc $\sqrt{1{,}01^2 + 0{,}99^2} = 1{,}41$ phần trăm. Từ đó
$$ \qty{100.0}{cm^2} \pm \qty{1.4}{cm^2}. $$
Chữ số cuối của $1{,}0 \times 10^2$ đáng giá 10 cm². Vậy quy tắc làm tròn đến một bước bằng bảy lần độ không đảm bảo. Nếu hai chiều là 9,8 và 10,4 cm thì diện tích là 101,9 cm², và quy tắc sẽ dời nó đi hơn một lần độ không đảm bảo.
:::

Sao lại sai nhiều đến thế? Quy tắc đếm chữ số, mà "hai chữ số có nghĩa" là một lời hứa lỏng lẻo. Với 9,9, một bước của chữ số cuối là 1 phần trăm con số. Với 1,1 thì là 9 phần trăm. Cả hai đều có hai chữ số. Vậy quy tắc có thể lệch mười lần, và tệ nhất là với các số nằm hai bên một luỹ thừa của mười, như 9,9 và 10,1 (@fig:rep-school-rule-fails).

::: figure fig:rep-school-rule-fails {fig=f3-07-school-rule-fails width=1}
(a) Một bước của chữ số cuối, tính theo phần của con số, cho mọi số có hai chữ số có nghĩa. (b) Diện tích viên gạch men với độ không đảm bảo của nó, và các vạch mà quy tắc ở trường có thể đặt nó vào. Cho đến 100, các vạch cách nhau 1 cm², còn vạch tiếp theo ở 110.
:::

Hãy dùng quy tắc ở trường khi bạn không có gì tốt hơn, để tính một hoá đơn hay kiểm tra nhanh. Nếu còn tính tiếp, hãy viết thêm một chữ số so với mức nó cho phép. Khi đã biết độ không đảm bảo, bạn không cần nó nữa.

::: check chk:digits-follow-the-doubt
1. Viết các kết quả sau đúng cách báo cáo: 4,18369 J với độ không đảm bảo đo chuẩn 0,0467 J; 1013,27 hPa với 1,38 hPa; và 0,0061492 mol với 0,0000271 mol.
2. Một đồng nghiệp viết 25,4 ± 0,03 mL. Sai ở đâu, và bạn không sửa được điều gì?
3. Các số 0,00820; 1,0040 và 600 có bao nhiêu chữ số có nghĩa?
4. Nếu số hiện không có bước thì các số đọc của một cái cân sẽ phân tán 0,5 g. Nó có bước 1 g. Một số đọc có độ không đảm bảo bao nhiêu, và bao nhiêu trong đó là do số hiện?
:::

Giờ trung bình của Rayleigh có đúng số chữ số, dù bạn viết độ không đảm bảo nào sau nó. Nhưng vẫn còn ba độ không đảm bảo khác nhau đứng sau cùng một dấu. Dấu ± nghĩa là gì?
