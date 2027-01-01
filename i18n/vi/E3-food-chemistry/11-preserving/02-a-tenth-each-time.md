---
title: Mỗi lần còn một phần mười
source: content/E3-food-chemistry/11-preserving/02-a-tenth-each-time.md
source_hash: a140c30d
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy một nghìn tế bào của một loài vi khuẩn trong nước ấm. Ở 60 °C chúng bắt đầu chết. Sau vài phút còn lại một trăm. Bao lâu nữa thì không còn tế bào nào? Ý nghĩ đầu tiên là thế này: trong thời gian ấy đã chết 900, vậy một trăm cuối cùng chỉ cần một phần chín thời gian đó. Số liệu lại nói khác.

## Mười lần, rồi lại mười lần {#sec:hur-ten-times}

Trong khoảng thời gian tiếp theo dài bằng thế, không phải cả một trăm tế bào cuối cùng chết, mà là 90. Còn lại mười. Rồi còn lại một. Thời gian mua được một *phần*, chứ không phải một con số.

::: figure fig:hur-tenth {fig=e3-11-a-tenth-each-time width=1}
Một nghìn ô vuông, một trăm, mười và một. Mỗi mũi tên ứng với cùng một khoảng thời gian.
:::

Bạn đã biết quy tắc này. Mẫu phóng xạ cũng làm như vậy, và mọi phản ứng bậc một cũng thế (@sec:fas-first-order). Tế bào nào cũng có một xác suất chết trong phút tiếp theo, và xác suất ấy không tuỳ vào việc còn bao nhiêu tế bào khác. Nhiệt làm mở ra những protein mà tế bào không thể thiếu. Khi đúng cái không được mất lại mất, tế bào ấy xong. Nó không nhớ gì về những phút trước đó.

Người làm việc với nguyên tử dùng chu kì bán rã. Người làm việc với thực phẩm dùng một phần mười.

::: definition def:hur-d-value (Thời gian giảm mười lần)
**Thời gian giảm mười lần** $D$ của một vi sinh vật là thời gian ở một nhiệt độ, sau đó còn lại một phần mười. Nhiệt độ được ghi ở chỉ số dưới: $D_{60}$ là thời gian ở 60 °C. Trong các văn bản của ngành thực phẩm, nó có tên là *giá trị D* (D value).
:::

Sau một $D$ còn lại 10 phần trăm, sau hai còn 1 phần trăm, sau ba còn 0,1 phần trăm. Nói chung, sau thời gian $t$ thì logarit của phần còn lại đã giảm $t/D$.

::: law law:hur-survivors (Những tế bào còn sống sau khi đun nóng) {lean="none: một đường thẳng khớp với số tế bào sống đã đếm, không phải một định lí" evidence=lab:hur-line-of-the-dead}
Ở nhiệt độ không đổi, số tế bào sống $N$ giảm từ $N_0$ theo thời gian $t$ như sau

$$ \log_{10} \frac{N}{N_0} = -\frac{t}{D} $$ {#eq:hur-survivors}

Định luật đúng chừng nào mọi tế bào đều khó giết như nhau và nhiệt độ ở khắp nơi như nhau. Số đếm thật thường hơi cong ở đầu hoặc ở cuối.
:::

Với hằng số $k$ của bậc một, đó là cùng một phương trình nhưng cơ số khác: $D = \ln 10 / k = 2{,}303/k$. Và một $D$ bằng 3,32 chu kì bán huỷ, vì $\log_2 10 = 3{,}32$.

Trong công nghiệp người ta nói "giảm sáu log" hoặc "6D". Nghĩa là trong một triệu tế bào còn lại một. Trong chương này chúng ta nói *sáu bậc mười*.

## Đếm trong một mẻ sữa đông {#sec:hur-counted}

Một nhóm ở Honduras và Costa Rica đã đo điều này trong sữa đông của *quesillo*, một loại phô mai tươi [@marquezgonzalez2022]. Họ trộn *Salmonella* và *Listeria* vào đó, khoảng mười triệu tế bào mỗi gam, làm ấm những mẫu nhỏ và dẹt đến một nhiệt độ cố định, rồi đếm xem sau những thời gian khác nhau còn gì sống.

::: figure fig:hur-survivors {fig=e3-11-survivors-four-temperatures width=1 interactive=slide-time-and-temperature}
Phần còn lại của *Salmonella* trong sữa đông ở bốn nhiệt độ. Các đường vẽ theo tốc độ đo được [@marquezgonzalez2022]. Chúng đi xa hơn các số đếm, vốn dừng sau 35 phút ở 54 °C, 14 phút ở 60 °C, 6 phút ở 65 °C và 2 phút ở 70 °C. Hãy kéo nhiệt độ và thời gian. Hình động lấy $D$ từ đường thẳng của @fig:hur-d-against-temperature, nên các con số của nó hơi khác trong bảng.
:::

Trên thang luỹ thừa của mười, mỗi nhiệt độ cho một đường thẳng. Ở 54 °C nó đi xuống chậm, còn ở 70 °C nó rơi như hòn đá. Đây là toàn bộ bảng.

| Nhiệt độ | 48 °C | 54 °C | 60 °C | 65 °C | 70 °C |
| ---------------------- | ----- | ----- | ----- | ----- | ----- |
| $D$ của *Salmonella*, phút | 91,74 | 16,05 | 4,50 | 1,62 | 0,80 |
| $D$ của *Listeria*, phút | 96,15 | 23,42 | 6,08 | 2,32 | 0,90 |

::: figure fig:hur-d-on-line {fig=e3-11-d-on-the-line width=1}
Cách đọc $D$ từ một đường. Đi xuống một bậc mười, rồi xem mất bao nhiêu thời gian.
:::

::: example ex:hur-curd (Sáu bậc mười)
**Bao lâu thì một triệu còn một?** *Ở mỗi nhiệt độ, mất bao lâu thì trong một triệu tế bào* Salmonella *của mẻ sữa đông này còn lại một?*

*Lời giải.* Sáu bậc mười mất $6D$. Đó là $6 \times 91{,}74 = \qty{550}{min}$ ở 48 °C, và cũng như thế 96 phút ở 54 °C, 27 phút ở 60 °C, 9,7 phút ở 65 °C và 4,8 phút ở 70 °C.

*Kiểm tra.* Con số đầu tiên đáng ngờ. Ở 48 °C nhóm chỉ theo dõi trong một giờ, và các tác giả viết rằng trong thời gian ấy họ không thấy số tế bào giảm. Độ dốc cho $60/91{,}74 = 0{,}65$ bậc mười, với sai số bằng một nửa con số ấy. Vậy 550 phút không phải là đo được. Đó là một đường mà chúng tôi đã kéo dài gấp chín lần số liệu của nó. Ở bốn nhiệt độ còn lại, người ta thấy số tế bào giảm, nhưng chỉ qua hai đến bốn bậc mười chứ không phải sáu. Ở 60 °C các số đếm dừng sau 14 phút, và $14/4{,}50 = 3{,}1$. Phần còn lại vẫn là đường kéo dài.

*Đây là phép đo trong một mẻ sữa đông ở một phòng thí nghiệm. Không ai được đun nóng thức ăn theo nó.*
:::

## Không có số 0 trong danh sách {#sec:hur-no-zero}

Bây giờ đến câu hỏi thứ hai của chương. Phải đun nóng bao lâu thì không còn tế bào nào?

@eq:hur-survivors không có câu trả lời. Số 0 không có logarit, và đường ấy không bao giờ đến được đó. Sau đủ thời gian, nó nói còn 0,01 tế bào. Một phần trăm tế bào là cái gì? Đó là một xác suất. Nếu bạn có một trăm gói như thế, thì trung bình một gói có một tế bào sống, còn 99 gói kia thì không.

Luật thực phẩm suy nghĩ như vậy. Nó không nói "không có". Nó nói phép xử lí phải lấy đi bao nhiêu bậc mười. Với sữa thanh trùng, yêu cầu thường gặp là năm bậc mười của loài vi khuẩn nguy hiểm khó giết nhất mà người ta nghĩ là có trong sữa [@wittwer2022]. Với đồ hộp để nhiều năm trong tủ bếp, không ướp lạnh, ngành công nghiệp lấy mười hai bậc mười của bào tử *Clostridium botulinum* (@sec:hur-cans). Con số ấy tuỳ vào lúc đầu có thể có gì và chuyện ấy tệ đến đâu.

::: pitfall pit:hur-start (Con số lúc đầu cũng đáng kể)
"Cách xử lí này giết 99,999 phần trăm." Như thế đã đủ chưa? Với 10 tế bào trong một gói thì còn 0,0001, vậy cứ mười nghìn gói lại có một gói còn một tế bào. Với mười triệu tế bào trong một gói thì còn 100, trong gói nào cũng vậy. Không biết con số lúc đầu thì phép xử lí không có câu trả lời. Vì thế làm việc sạch sẽ trước khi đun nóng không phải là chuyện cho đẹp mà là một nửa công việc.
:::

Đây là một quy tắc bạn dùng được ngay. Lúc đầu nhiều tế bào hơn mười lần thì cần thêm đúng một $D$, dù các con số là bao nhiêu. @fig:hur-check-start cho thấy điều đó.

::: figure fig:hur-check-start {fig=e3-11-check-start-with-more width=1}
Dùng cho câu tự kiểm tra 3. Cùng một thức ăn ở cùng một nhiệt độ, lúc đầu ở B có nhiều tế bào hơn mười lần. Số liệu tự nghĩ ra.
:::

::: check chk:a-tenth-each-time
1. Một loài vi khuẩn có $D_{60} = \qty{3}{min}$. Sau 12 phút ở 60 °C còn lại phần nào?
2. Chu kì bán huỷ của loài vi khuẩn này ở 60 °C dài bao nhiêu?
3. Trong @fig:hur-check-start, hãy đọc $D$ từ đường A. B cần thêm bao lâu để xuống còn 10 tế bào?
4. Một người bạn nói "nếu 5 phút giết 90 phần trăm thì 10 phút giết 180 phần trăm, vậy là tất cả". Nói thế nào mới đúng?
:::
