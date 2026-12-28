---
title: Một gel đã được đo
source: content/M1-polymer-chemistry/06-networks-and-gels/04-a-measured-gel.md
source_hash: 6fe27c6b
translator: agent:vi-2026-12
reviewed_by: ""
---

Đếm trên giấy thì rẻ. Một hỗn hợp thật có biến thành gel đúng ở chỗ mà phép đếm nói không?

## Một hỗn hợp, 111 phút {#sec:gel-one-measured}

Một nhóm ở Praha và Clermont-Ferrand [@strachota2019] đã trộn hai loại phân tử. Loại thứ nhất có các cánh tay ở đầu những mạch dài và mềm dẻo. Theo thiết kế nó có bốn. Nhưng phép tổng hợp chỉ đi đến 95 phần trăm, nên một số phân tử thiếu mất một cánh tay. Trung bình theo khối lượng thì nó có 3,84 cánh tay. Bạn của nó có hai cánh tay, và hai loại cân đối với nhau.

Họ đặt hỗn hợp giữa hai cái đĩa ở 70 °C. Một đĩa xoay qua xoay lại một chút, mỗi giây một lần. Cùng lúc ấy họ theo dõi độ chuyển hoá bằng ánh sáng hồng ngoại. Lúc đầu hỗn hợp đáp lại như một chất lỏng. Sau 111 phút, phần đàn hồi của sự đáp lại vượt qua phần lỏng. Lúc ấy độ chuyển hoá là 0,66 (@fig:gel-strachota-2019).

::: figure fig:gel-strachota-2019 {fig=m1-06-strachota-2019 width=1}
Cái đã được đo, vẽ phác: hai cái đĩa, một đĩa xoay qua xoay lại, và hai phần của sự đáp lại. Chúng cắt nhau sau 111 phút, ở độ chuyển hoá 0,66. Các con số là số đo [@strachota2019]. Hình dạng của hai đường cong thì vẽ tự do.
:::

Phép đếm nói gì? Với đúng bốn cánh tay và một bạn, nó là $1/\sqrt3 = 0{,}577$. Với 3,84 cánh tay của vật liệu thật, nó là $1/\sqrt{2{,}84} = 0{,}593$. Vậy phép đếm có hai con số, và con số thứ hai thuộc về hỗn hợp này. Thí nghiệm đến muộn hơn cả hai.

## Một phép ước lượng cũ hơn {#sec:gel-older-estimate}

Trước khi có phép đếm trên cái cây, người ta có một cách khác để nói trước một gel. Cách ấy dùng trung bình số. Một phân tử không có giới hạn phải làm cho kích thước *trung bình* thành vô tận, nên người ta hỏi khi nào $X_\mathrm{n}$ không còn giới hạn. Hãy đếm như trong @der:gel-mass-average: $N_0$ phân tử có $N_0f_\mathrm{av}$ cánh tay, và có $\tfrac12N_0f_\mathrm{av}\,p$ liên kết nối. Vậy $X_\mathrm{n} = 1/(1 - \tfrac12f_\mathrm{av}\,p)$.

::: law law:gel-carothers-too-late (Trung bình số lên tiếng quá muộn) {lean="none: so sánh hai công thức của chương này"}
Trung bình số không còn giới hạn ở
$$ p = \frac{2}{f_\mathrm{av}}. $$ {#eq:gel-older}
Với những đơn vị có từ ba cánh tay trở lên, giá trị này nằm trên điểm gel của cái cây. Đó là độ chuyển hoá mà ở đó gel phải có từ trước rồi, chứ không phải độ chuyển hoá mà gel xuất hiện.
:::

Lí do nằm trong @sec:gel-stand-on-a-unit. Ở điểm gel, trung bình số vẫn còn nhỏ, vì vô số phân tử nhỏ kéo nó xuống.

::: example ex:gel-two-estimates (Ba con số cho một hỗn hợp)
Một đơn vị có bốn cánh tay và một bạn có hai cánh tay cân đối với nhau. Hãy tính cả hai phép ước lượng rồi so với phép đo.

*Cái cây.* $p_\mathrm{c} = 1/\sqrt3 = 0{,}58$, và với 3,84 cánh tay thật thì là 0,59.

*Phép ước lượng cũ.* Một phân tử có bốn cánh tay cần hai bạn. Ba phân tử có tám cánh tay, vậy $f_\mathrm{av} = 8/3$ và $p = 0{,}75$.

*Thí nghiệm.* 0,66 nằm giữa hai con số ấy (@fig:gel-three-numbers-on-a-line).

*Cái nào sai?* Phép ước lượng cũ hỏi sai câu hỏi. Cái cây hỏi đúng, nhưng một trong các giả thiết của nó không được thoả mãn.
:::

::: figure fig:gel-three-numbers-on-a-line {fig=m1-06-three-numbers-on-a-line width=1}
Ba câu trả lời cho một hỗn hợp trên trục độ chuyển hoá. Giá trị 0,59 được tính cho 3,84 cánh tay của vật liệu thật, 0,66 là số đo, và 0,75 là phép ước lượng cũ cho bốn cánh tay.
:::

## Một vòng làm phí một liên kết nối {#sec:gel-ring-wastes}

Cái cây giả thiết rằng mỗi liên kết nối đi đến một đơn vị mới. Trong một hỗn hợp thật, hai cánh tay của *cùng một* phân tử có thể gặp nhau. Liên kết nối của chúng tạo thành một vòng (@fig:gel-a-ring-wastes-a-link). Nó dùng hết hai cánh tay mà phân tử không lớn hơn trước. Với con đường từ thành này sang thành kia thì liên kết nối ấy là phí.

::: figure fig:gel-a-ring-wastes-a-link {fig=m1-06-a-ring-wastes-a-link width=1}
Cùng sáu đơn vị với các liên kết nối theo hai cách. Bên trái: mỗi liên kết nối đi đến một đơn vị mới. Bên phải: một liên kết nối đóng một vòng, và một đơn vị bị bỏ lại bên ngoài. Số liên kết nối thì như nhau.
:::

Phải phí bao nhiêu liên kết nối thì mới giải thích được phép đo? Theo phép đếm, tấm lưới cần 59 trong 100 cánh tay nằm trong các liên kết nối có ích. Khi gel đến, 66 trong 100 cánh tay đã phản ứng. Vậy 7 cánh tay trong số đó đã đi vào các vòng, tức là khoảng một trong chín liên kết nối.

Các tác giả làm việc này với lí thuyết đầy đủ của họ. Khi 6 trong 100 cánh tay đóng vòng, lí thuyết cho một gel ở 0,65, còn với 11 thì cho 0,70 [@strachota2019]. Số đo 0,66 nằm trong khoảng ấy.

## Một phép thử có thể thất bại {#sec:gel-test}

Khi việc đã rồi thì gần như cái gì cũng giải thích được. Một lời giải thích tốt còn nói điều gì phải xảy ra trong một thí nghiệm *khác*. Nếu lí do là các vòng, thì một bạn không uốn ngược lại được phải đưa gel về đúng chỗ của phép đếm.

Cũng bài báo ấy có thí nghiệm này. Một bạn có một mạch ngắn và mềm dẻo giữa hai cánh tay của nó. Một bạn khác thì cứng, với các vòng benzene (benzen) ở giữa. Khi cánh tay thứ nhất của bạn cứng đã nằm trên một phân tử thì cánh tay thứ hai chĩa ra xa phân tử ấy. Cả hai tấm lưới trước tiên được mở ra bằng nhiệt, rồi chúng hình thành lại.

::: figure fig:gel-test-with-a-stiff-partner {fig=m1-06-test-with-a-stiff-partner width=1}
Độ chuyển hoá ở điểm gel với một bạn mềm dẻo và một bạn cứng. Vạch kẻ là phép đếm cho 3,84 cánh tay. Số đo [@strachota2019]. Trong bài báo, cả hai giá trị được cho với dấu "khoảng".
:::

Với bạn mềm dẻo, gel đến ở khoảng 0,65. Với bạn cứng, nó đến ở khoảng 0,59, đúng chỗ của phép đếm (@fig:gel-test-with-a-stiff-partner). Lời giải thích đã có thể thất bại ở đây, và nó đã không thất bại.

Còn một trường hợp thứ ba, nghe như một điều mâu thuẫn. Một bạn có mạch *dài* và mềm dẻo gần như không tạo vòng nào. Hãy nghĩ đến khoảng cách: cánh tay thứ hai ở xa cánh tay thứ nhất, và trên đường đi nó gặp nhiều kẻ lạ. Vậy một vòng dễ hình thành khi mạch vừa uốn được vừa ngắn.

Các hỗn hợp này còn một điều đặc biệt nữa. Các liên kết nối của chúng mở ra trở lại khi nóng. Các tác giả làm ra được tấm lưới, tháo nó ra ở trên nhiệt độ của gel, rồi lại làm ra nó.

::: check chk:gel-a-measured-gel
1. Vì sao mục này có hai con số cho phép đếm, 0,577 và 0,593?
2. Trong @fig:gel-check-why-later bạn thấy bốn hỗn hợp vào lúc chúng trở thành gel. Hỗn hợp nào làm phí phần lớn nhất các liên kết nối?
3. Một hỗn hợp được pha loãng đi nhiều bằng một dung môi. Bạn dự đoán sẽ có nhiều vòng hơn hay ít vòng hơn? Gel đến sớm hơn hay muộn hơn?
4. Có người đo được điểm gel 0,50 cho một hỗn hợp có bốn cánh tay và một bạn. Các vòng có giải thích được điều đó không?
:::

::: figure fig:gel-check-why-later {fig=m1-06-check-why-later width=1}
Độ chuyển hoá ở điểm gel của bốn hỗn hợp, theo phép đếm và trong thí nghiệm. Các con số do chúng tôi đặt ra.
:::
