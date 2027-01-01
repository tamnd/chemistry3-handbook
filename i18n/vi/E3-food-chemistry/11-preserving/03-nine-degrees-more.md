---
title: Thêm chín độ
source: content/E3-food-chemistry/11-preserving/03-nine-degrees-more.md
source_hash: f0900948
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong mẻ sữa đông, *Salmonella* có $D = \qty{16}{min}$ ở 54 °C và 0,80 phút ở 70 °C. Thêm mười sáu độ, và thời gian ngắn đi hai mươi lần. Không phản ứng bình thường nào trong cốc làm được thế. Trong đó có quy tắc nào không?

## Đường thẳng thứ hai {#sec:hur-second-line}

Hãy vẽ logarit của $D$ theo nhiệt độ. @fig:hur-d-against-temperature cho thấy mười giá trị của mục trước. Chúng nằm gần hai đường thẳng, mỗi loài vi khuẩn một đường.

::: figure fig:hur-d-against-temperature {fig=e3-11-d-against-temperature width=1}
$D$ trong sữa đông theo nhiệt độ, trên thang luỹ thừa của mười. Chấm: số đo [@marquezgonzalez2022]. Đường: chúng tôi vẽ khớp qua cả năm giá trị.
:::

Vậy cùng một chuyện xảy ra hai lần. Theo thời gian, cứ những bước bằng nhau thì *số tế bào* còn một phần mười. Theo nhiệt độ, cứ những bước bằng nhau thì *thời gian $D$* còn một phần mười. Bước thứ nhất đã có tên là $D$, và bước thứ hai cũng có tên.

::: definition def:hur-z-value (Giá trị z)
**Giá trị z**, kí hiệu $z$, của một vi sinh vật là số độ nhiệt độ phải tăng thêm để $D$ của nó nhỏ đi mười lần.
:::

Đừng lẫn hai thứ ấy. $D$ là một *thời gian* và gắn với một nhiệt độ. $z$ là một *hiệu của hai nhiệt độ* và không gắn với nhiệt độ nào cả. Từ các đường của chúng tôi đọc được $z = 10{,}7$ °C cho *Salmonella* và 10,8 °C cho *Listeria*. Các tác giả ghi 11,3 °C cho *Listeria*. Ở @lab:hur-line-of-the-dead bạn tự vẽ các đường ấy và đi tìm lí do.

Như thế là dốc đến mức nào? Một phản ứng có năng lượng hoạt hoá 50 kJ/mol nhanh lên 1,7 lần khi đi từ 60 đến 70 °C. Còn $z$ bằng 10,7 °C nghĩa là nhanh lên 8,6 lần cũng trong mười độ ấy. Nó hợp với một năng lượng hoạt hoá gần 200 kJ/mol. Nhiệt không đốt cháy tế bào. Nhiệt làm mở ra những phân tử lớn, và một phân tử lớn phải buông ra ở nhiều chỗ cùng một lúc (@def:fld-denaturation).

## Những cách xử lí tương đương {#sec:hur-equal}

Bây giờ ta có thể đổi thời gian lấy nhiệt độ. Nếu với $z = 10$ °C, thêm mười độ làm $D$ nhỏ đi mười lần, thì một phần mười thời gian làm được cùng công việc.

::: law law:hur-equal-treatments (Những cách xử lí tương đương) {lean="none: suy ra từ hai đường khớp với số liệu, và chúng chỉ đúng ở gần số liệu" evidence=lab:hur-line-of-the-dead}
Thời gian $t_1$ ở nhiệt độ $T_1$ và thời gian $t_2$ ở $T_2$ để lại cùng một phần của một vi sinh vật nếu

$$ t_2 = t_1 \cdot 10^{(T_1 - T_2)/z} $$ {#eq:hur-equal}

Điều này đúng cho một vi sinh vật trong một thức ăn, trong khoảng nhiệt độ mà phép đo cho thấy $\log_{10} D$ là đường thẳng. Nó không nói gì về một vi sinh vật khác, và nó bỏ qua thời gian mà thức ăn cần để ấm lên.
:::

::: figure fig:hur-equal {fig=e3-11-equal-treatments width=1}
Mọi cặp thời gian và nhiệt độ lấy đi sáu bậc mười của *Salmonella* trong mẻ sữa đông này, theo đường khớp. Các chấm là sáu lần $D$ đo được. Đây là mô hình cho một thức ăn ở một phòng thí nghiệm. Không ai được đun nóng thức ăn theo nó.
:::

::: example ex:hur-nine-degrees (Trở lại hai quy định của nhà máy sữa)
**15 giây ở 72 °C có bằng 30 phút ở 63 °C không?** *Lấy $z = 7$ °C. Thời gian nào ở 72 °C tương đương với 30 phút ở 63 °C? Với $z$ nào thì hai quy định tương đương nhau?*

*Lời giải.* Chênh lệch là 9 °C, nên $t_2 = \qty{30}{min} \times 10^{-9/7} = 30 \times 0{,}0518 = \qty{1.55}{min}$, tức 93 giây. Quy định nói 15 giây. Như vậy là ít hơn sáu lần.

Hai quy định tương đương nếu $10^{9/z} = 1800/15 = 120$. Khi ấy $9/z = \log_{10} 120 = 2{,}08$ và $z = 4{,}3$ °C.

*Kiểm tra.* Vậy con số trong phần dự đoán của bạn là 120 lần. Và theo mô hình này hai cách xử lí không giết như nhau: cách chậm giết nhiều hơn, trừ khi $z$ nhỏ đến 4,3 °C.

*Đây là phép tính về một mô hình. Không ai được đun sữa theo nó.*
:::

Vậy một trong hai quy định có sai không? Không. Hãy xem chúng phải làm gì. Cả hai phải lấy đi ít nhất năm bậc mười của *Coxiella burnetii*, một loài vi khuẩn khó giết có thể có trong sữa chưa đun. Một nhóm ở Đức đã đo $D$ của nó trong một nhà máy sữa nhỏ [@wittwer2022]. Với một chủng lấy từ bò, hai loạt đo cho $D_{65} = 7{,}0$ và 7,6 giây, với $z = 6{,}4$ và 9,9 °C. Theo @eq:hur-equal, 15 giây ở 72 °C khi ấy lấy đi từ 10 đến 27 bậc mười, còn 30 phút ở 63 °C lấy đi hơn một trăm. Đó là ước tính chứ không phải số đếm. Nhóm đo trong khoảng từ 60 đến 65 °C, nên 72 °C nằm ngoài khoảng ấy, và chưa ai từng đếm được một lần giảm đến một trăm bậc mười.

Vậy theo ước tính này, cả hai quy định đều vượt xa điều được đòi hỏi, và chúng không cần phải tương đương nhau. Người ta không làm ra chúng bằng cách đổi cái này thành cái kia trên giấy. Chúng dựa trên các thử nghiệm với cả nhà máy, và trên luật. Quy định của châu Âu nêu cả hai, và cho phép mọi cách xử lí khác có tác dụng ngang bằng. Nhưng nó đòi một bằng chứng ở chính trong sữa: sau khi đun nóng, một enzyme nào đó của sữa phải được thấy là đã hết hoạt động [@efsa2021milk].

::: figure fig:hur-milk-line {fig=e3-11-milk-on-the-line width=1}
Hai quy định của các nhà máy sữa, vẽ thành hai điểm. Đường liền đi qua điểm thứ nhất với $z = 7$ °C. Đường đứt đi qua cả hai và có $z = 4{,}3$ °C. Dải màu cho thấy năm bậc mười của một chủng *Coxiella*, từ hai loạt đo của [@wittwer2022].
:::

Các con số của nhóm ấy cho ta một bài học. Cùng một chủng trong cùng một nhà máy cho $z$ bằng 6,4 ở loạt này và 9,9 °C ở loạt sau. Một chủng lấy từ dê cho 4,9 °C trong một loạt mà các tác giả bỏ ra vì coi là giá trị lạc. Hai con số từ cùng một phòng thí nghiệm có thể khác nhau đến thế. Người lấy một giá trị $z$ trong bảng rồi dùng nó tính ra một thời gian ngắn hơn có thể sai rất nhiều, và cái sai ấy không lộ ra.

## Một con số cho cả lon {#sec:hur-cans}

Một lon đồ hộp từ nhà máy phải để được nhiều năm mà không cần lạnh. Kẻ địch của nó là bào tử. Một số vi khuẩn, trong đó có *Clostridium botulinum*, biết tự gói mình thành một dạng khô và cứng. Bào tử không ăn và không chia đôi. Nó chờ, và nó chịu được thứ nhiệt giết mọi tế bào đang lớn. Trong lon không có không khí, và điều này rất hợp với nó.

Trước hết là câu phải đứng cạnh mọi lon đồ hộp. *Không mở, không nếm và không ngửi một lon hay lọ bị phồng, bị rò hoặc phun ra. Lời khuyên của cơ quan quản lí thực phẩm của nước bạn nói phải làm gì với nó.*

Để so sánh đủ loại cách xử lí, ngành công nghiệp đổi mỗi cách thành số phút ở một nhiệt độ cố định. Với đồ hộp, đó là 121 °C.

::: definition def:hur-f-value (Giá trị F)
**Giá trị F** của một cách xử lí là thời gian ở một nhiệt độ cố định sẽ có cùng tác dụng lên một vi sinh vật đã chọn, với $z$ cho trước. Với đồ hộp, nhiệt độ cố định là 121 °C (chính xác là 121,1 °C) và $z = 10$ °C.
:::

::: example ex:hur-cans (Mười hai bậc mười)
**Con số 2,5 từ đâu mà có?** *Một nghiên cứu lấy $D_{121} = \qty{0.21}{min}$ cho bào tử* Clostridium botulinum *[@munir2023]. Mười hai bậc mười mất bao lâu ở 121 °C?*

*Lời giải.* $12 \times 0{,}21 = \qty{2.5}{min}$.

*Kiểm tra.* Rất nhiều sách và bài viết ghi 2,5 đến 3 phút cho việc này. Nước sôi ở 100 °C, và 121 °C cần hơi nước có áp suất. Với $z = 10$ °C, cứ bớt mười độ thì thời gian dài ra 10 lần. Trong nước sôi, cũng cách xử lí ấy sẽ lâu đến mức không nhà máy nào làm. *Vì thế các nhà máy dùng áp suất. Không ai được đóng hộp thức ăn ở nhà theo phép tính này.*
:::

Mười hai bậc mười nghe có vẻ quá nhiều. Nếu lúc đầu mỗi lon có một bào tử thì trong một triệu triệu lon sẽ có một lon còn bào tử sống. Đó là khoảng dư mà người ta muốn có ở nơi một sai lầm có thể giết người.

Cái lon không nhảy ngay lên 121 °C. Nó ấm dần từ ngoài vào, và chính giữa ấm sau cùng. Vậy nên người ta cộng từng khoảng nhỏ. Một phút ở 111 °C tính là 0,1 phút, một phút ở 121 °C tính là 1, và một phút ở 131 °C tính là 10. Bạn sẽ làm một phép cộng như thế ở @exr:hur-can-record.

## Nóng mà nhanh, hay ấm mà lâu? {#sec:hur-hot-and-short}

Nhiệt không chỉ lấy đi vi sinh vật. Nó lấy cả vitamin, màu và vị. Nhưng nó không lấy mọi thứ với cùng độ dốc, và ở đây là mẹo nằm sau hộp sữa ở kệ ấm.

Một bài tổng quan đã gom những con số như thế [@aamir2013]. Sự mất vitamin C trong nấm, giữa 110 và 140 °C, có năng lượng hoạt hoá từ 46 đến 50 kJ/mol. Thêm mười độ thì sự mất ấy nhanh lên khoảng 1,4 lần. Cũng mười độ ấy làm bào tử có $z = 10$ °C chết nhanh gấp mười lần.

::: figure fig:hur-heat-takes {fig=e3-11-what-the-heat-takes-too width=1}
Hai chuyện nhanh lên bao nhiêu khi nóng hơn, cả hai lấy bằng 1 ở 120 °C. Một bào tử có $z = 10$ °C, và sự mất vitamin C trong nấm với 48 kJ/mol [@aamir2013]. Tính ra.
:::

Hãy đi từ 120 lên 140 °C. Bào tử chết nhanh hơn 100 lần, nên một phần trăm thời gian là đủ. Trong một phần trăm thời gian ấy vitamin mất nhanh hơn 2,0 lần. Vậy lượng vitamin mất đi chỉ còn khoảng 2 phần trăm so với trước. *Nóng hơn và ngắn hơn thì nhẹ nhàng hơn*, chừng nào độ dốc của thứ bạn muốn giết còn lớn hơn độ dốc của thứ bạn muốn giữ.

Sữa ở kệ ấm được làm như thế. Người ta đun nó đến khoảng 135 °C trong vài giây, làm lạnh ngay rồi rót vào hộp sạch, không để vi trùng nào từ không khí lọt vào [@wikipediapasteurization2026]. Một nhóm khác tính ra rằng 10 giây ở 135 °C lấy đi chín bậc mười bào tử của những vi khuẩn ưa nóng [@deeth2017]. Hộp sữa thứ nhất ở phần mở đầu được xử lí nhẹ hơn, và trong đó vẫn còn vài bào tử và vài tế bào khó giết. Cái lạnh phải giữ chúng lại.

::: figure fig:hur-check-warmer {fig=e3-11-check-warmer-shorter width=1}
Dùng cho câu tự kiểm tra 2. Ba cách xử lí cùng một vi sinh vật có $z = 10$ °C. Số liệu tự nghĩ ra.
:::

::: check chk:nine-degrees-more
1. Một vi sinh vật có $D_{60} = \qty{8}{min}$ và $z = 5$ °C. $D_{70}$ lớn bao nhiêu?
2. Trong @fig:hur-check-warmer, hãy đổi ba cách xử lí thành số phút ở 70 °C. Cách nào mạnh nhất?
3. Vì sao một phép tính theo @eq:hur-equal không nói gì về một miếng thức ăn dày đã ở trong nước nóng suốt thời gian ấy?
4. Với một enzyme trong rau thì $z$ là 30 °C, còn với vi sinh vật là 10 °C. Có người chuyển từ "ấm mà lâu" sang "nóng mà nhanh", giết được như nhau. Chuyện gì xảy ra với enzyme?
:::
