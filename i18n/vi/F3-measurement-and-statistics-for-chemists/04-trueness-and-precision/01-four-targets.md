---
title: Bốn tấm bia
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/01-four-targets.md
source_hash: d86881f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có bốn cái cân, và có người cho bạn mượn một quả cân chuẩn 100,0 g. Bạn đặt nó lên mỗi cân năm lần. (Các con số do chúng tôi đặt ra, để trường hợp này được rõ.)

| Cân | Năm số đọc, g | Trung bình | $s$ |
| ---- | ---------------- | --- | --- |
| A | 100,3; 99,7; 100,1; 100,3; 99,6 | 100,0 | 0,3 |
| B | 102,4; 101,8; 102,1; 101,6; 102,1 | 102,0 | 0,3 |
| C | 98,4; 101,5; 100,9; 99,0; 100,2 | 100,0 | 1,3 |
| D | 103,5; 100,9; 100,4; 102,2; 103,0 | 102,0 | 1,3 |

Cái cân nào tốt? Cân A, không còn nghi ngờ gì. Nhưng ba cân kia dở theo những kiểu khác nhau. Cân C hay nhảy. Mỗi lần nó nói một con số mới, vậy mà trung bình của nó vẫn đúng. Cân B thì đứng yên và lúc nào cũng sai. Cân D có cả hai tật.

@fig:tru-four-targets vẽ lại bốn trường hợp ấy như những lỗ thủng trên tấm bia, với tâm là giá trị thật. Với mỗi tấm bia có hai câu hỏi. Các lỗ nằm gần nhau đến đâu? Và chỗ giữa của chúng nằm gần tâm đến đâu? Hai câu trả lời không phụ thuộc vào nhau, nên có bốn trường hợp, và cả bốn đều xảy ra.

::: figure fig:tru-four-targets {fig=f3-04-four-targets width=1}
Gần nhau và gần tâm là hai chuyện khác nhau. Mỗi tấm bia thuộc về một trong bốn cái cân. Bên dưới là năm số đọc của cân ấy trên một trục từ 98 đến 104 g, và đường đứt là giá trị thật, 100,0 g.
:::

Hoá học có một từ riêng cho mỗi câu hỏi.

::: definition def:tru-precision (Độ chụm) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Độ chụm** của một phép đo cho biết các số đọc lặp lại của cùng một thứ nằm gần nhau đến đâu. Con số dùng cho nó là độ lệch chuẩn $s$. Độ lệch chuẩn $s$ nhỏ nghĩa là độ chụm cao.
:::

::: definition def:tru-trueness (Độ đúng và độ chệch) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Độ đúng** của một cách đo cho biết trung bình của rất nhiều số đọc nằm gần giá trị thật đến đâu. Khoảng cách còn lại là **độ chệch**:
$$ b = \text{trung bình của rất nhiều số đọc} - \text{giá trị thật}. $$ {#eq:tru-bias}
Độ chệch có dấu. Nó dương khi các số đọc cao quá.
:::

Cân B có độ chệch $+2{,}0$ g, còn cân C không có, hay ít nhất là không có độ chệch nào mà năm số đọc cho thấy được. Vì sao định nghĩa đòi rất nhiều số đọc? Vì trung bình của năm số đọc cũng phân tán. Với cân C, nó phân tán $1{,}3/\sqrt{5} = 0{,}6$ g. Vậy cân C có thể có độ chệch nửa gam mà bảng này không nói ra.

Trong lời nói hằng ngày, "chính xác" dùng cho cả hai chuyện. Trong báo cáo của phòng thí nghiệm thì không. Từ điển quốc tế về đo lường [@jcgm2012, 2.13 to 2.15] dùng từ [độ chính xác]{.idx} cho mức độ một kết quả khớp với giá trị thật. Kết quả chính xác cần cả hai, độ phân tán nhỏ và độ chệch nhỏ. Nếu người bán gọi một cái cân là "chính xác đến 0,01 g", thường thì điều đó chỉ có nghĩa là cân lặp lại được chính nó. Nó không có nghĩa là cân đúng.

## Nhà hoá học không thấy các vòng {#sec:tru-no-rings}

Các tấm bia có một thứ mà phép đo thật hầu như không bao giờ có. Chúng cho thấy tâm. Bạn thấy các lỗ của B lệch đi, vì có người đã in sẵn các vòng. Trong công việc thật, bạn không biết giá trị thật. Nếu biết rồi thì đo làm gì?

Vậy hãy bỏ các vòng đi. @fig:tru-targets-without-the-middle có đúng các lỗ ấy trên giấy trắng, theo thứ tự đã đảo. Nhà hoá học chỉ được thấy chừng đó. Tờ nào thuộc về cân nào?

::: figure fig:tru-targets-without-the-middle {fig=f3-04-targets-without-the-middle width=1 interactive=targets-without-the-middle}
Lại các lỗ của bốn cái cân, không có vòng và theo thứ tự đã đảo. Các tờ giấy được cắt lại, nên mép giấy không nói gì về tâm.
:::

Tờ 2 và tờ 4 là của các cân đứng yên, tờ 1 và tờ 3 là của các cân hay nhảy. Đến đây còn dễ, và bạn còn cho được một con số, vì $s$ chỉ cần các số đọc. Nhưng trong hai tờ của cân đứng yên, tờ nào là A? Bạn không thể biết. (Đó là tờ 4, và tờ 1 là C.) Cứ nhìn năm số đọc của B bao lâu tuỳ thích, bạn cũng không thấy dấu hiệu nào của 2 g ấy. Nếu trong nhà chỉ có cân B, chủ nhà sẽ tin nó, và càng đọc thêm lại càng tin.

Vậy mười số đọc bằng nhau chỉ nói một điều: cân lặp lại được chính nó.

Hãy nhìn thanh kim loại theo cách này. Hai vòng phân tích là hai nhóm lỗ trên cùng một tờ giấy trắng. Tờ giấy không có vòng tròn nào, nên ta không nói được nhóm nào gần tâm hơn. Nhưng ta thấy hai nhóm cách nhau nhiều hơn hẳn mức độ phân tán của chúng cho phép, mà cả hai đều nhắm vào cùng 50 điểm. Không thể cả hai cùng đúng. Ít nhất một vòng có độ chệch, và có thể cả hai đều có.

Đây là ý hữu ích đầu tiên của chương. Một nhóm số đọc không bao giờ cho thấy độ chệch của chính nó. Một nhóm thứ hai, làm trong điều kiện khác, có thể cho thấy là có độ chệch. @sec:how-to-find-a-bias nói về cách chọn nhóm thứ hai cho khéo.

## Ba cách nhìn một độ chệch {#sec:tru-three-views}

@fig:tru-three-views-bias có một đồng xu 7,5 g nằm dưới tấm bìa trên đĩa cân. Cân đã ở số không trước khi có đồng xu, nên số hiện nào cũng cao hơn thật 7,5 g. Quả táo 150,0 g cho các số đọc quanh 157,5 g.

::: figure fig:tru-three-views-bias {fig=f3-04-three-views-bias width=1}
Độ chệch qua ba cách nhìn. Điều bạn thấy: một quả táo trên cân, cùng một đồng xu mà không ai nói cho bạn biết. Điều đám đông làm: mọi số đọc cùng dời đi. Mỗi chấm là một số đọc, không phải một hạt. Điều các kí hiệu nói: trung bình của nhiều số đọc là giá trị thật cộng với $b$.
:::

Đám đông đã dời đi nguyên khối, và bề rộng vẫn như cũ. Với trung bình và độ phân tán của nhiều số đọc, ta viết được
$$ \bar{x} \approx x_\mathrm{true} + b, \qquad s \text{ không chứa } b. $$ {#eq:tru-mean-and-bias}
Ta đã gặp nó ở @sec:sca-shared-push, đó là cái đẩy mà mọi số đọc có chung. Bây giờ nó có tên. (Chữ "true" ở chân $x$ nghĩa là "thật".)

## Sai mà đứng yên, hay đúng mà nhảy? {#sec:tru-calm-or-restless}

Bạn được giữ một trong hai cái đồng hồ. Một cái chạy đều, nhưng lúc nào cũng chậm mười phút. Cái kia tính trung bình thì đúng. Có lúc nó nhanh năm phút, có lúc chậm năm phút, và mỗi giờ một khác. Bạn lấy cái nào? @fig:tru-two-clocks cho xem một ngày của mỗi cái.

::: figure fig:tru-two-clocks {fig=f3-04-two-clocks width=0.85}
Sai số của hai đồng hồ ở mười hai thời điểm trong ngày. Đồng hồ chậm lần nào cũng sai đúng mười phút. Đồng hồ hay nhảy thì mỗi lần sai một khác. Các sai số là do chúng tôi đặt ra.
:::

Nếu bạn biết chuyện mười phút, hãy lấy cái thứ nhất. Cộng thêm mười là đúng đến từng phút. Với cái thứ hai bạn không làm thế được, vì không biết phải cộng bao nhiêu. Độ chệch mà bạn biết thì ít gây hại. Còn nếu không biết, cũng cái đồng hồ ấy làm bạn lỡ mọi chuyến tàu.

Nếu có độ chệch, bạn biết nó lớn chừng nào mà không biết dấu, nên không trừ đi được, thì sao? Khi ấy cả độ chệch lẫn độ phân tán đều làm kết quả bớt chắc chắn, và ta muốn một con số cho cả hai.

::: derivation der:tru-two-parts (Một số đọc cách giá trị thật bao xa?)
Một số đọc sai đi $e = b + r$. Ở đây $b$ là độ chệch, lần nào cũng như nhau, còn $r$ là phần phân tán, có trung bình 0 và độ lệch chuẩn $\sigma$.

1. Bình phương sai số: $e^2 = b^2 + 2\,b\,r + r^2$.
2. Lấy trung bình trên nhiều số đọc. Số hạng thứ nhất lần nào cũng là $b^2$, nên trung bình của nó là $b^2$.
3. Trong số hạng giữa, $2b$ là một số cố định, và trung bình của $r$ bằng không. Vậy trung bình của số hạng giữa bằng không.
4. Trung bình của $r^2$ là $\sigma^2$. Độ lệch chuẩn có nghĩa là như vậy.

Vậy trung bình của $e^2$ là $b^2 + \sigma^2$, và căn của nó là sai số điển hình của một số đọc. Với trung bình của $N$ số đọc, độ phân tán co lại thành $\sigma/\sqrt{N}$ theo @law:sca-mean-of-many, còn độ chệch ở nguyên:
$$ \text{sai số điển hình của trung bình} = \sqrt{b^2 + \frac{\sigma^2}{N}}. $$ {#eq:tru-typical-error}
:::

::: lean der:tru-two-parts
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:tru-typical-error cho số lượng số đọc bất kì. Lean lấy một độ chệch như nhau ở mọi số đọc, và các số đọc không phụ thuộc vào nhau từng đôi một. Độ chệch của phương pháp bạn dùng lớn bao nhiêu thì không chứng minh nào nói được.
:::

::: example ex:tru-which-method (Một phương pháp nhanh và một phương pháp thô)
Hai phương pháp tìm lượng acid trong giấm, tính bằng g trên 100 mL. Phương pháp P phân tán 0,1 và có độ chệch 0,3. Phương pháp Q phân tán 0,4 và không có độ chệch. Phương pháp nào tốt hơn?

Với một lần phân tích,
$$ \text{P: } \sqrt{(\qty{0.3}{g})^2 + (\qty{0.1}{g})^2} = \qty{0.32}{g}, \qquad \text{Q: } \qty{0.40}{g}. $$
P tốt hơn, dù nó có độ chệch. Với trung bình của bốn lần phân tích, Q phân tán \qty{0.20}{g}, và
$$ \text{P: } \sqrt{(\qty{0.3}{g})^2 + \frac{(\qty{0.1}{g})^2}{4}} = \qty{0.30}{g}. $$
Bây giờ Q tốt hơn, và cứ phân tích thêm là nó càng hơn, như @fig:tru-floor-of-the-bias cho thấy.
:::

::: figure fig:tru-floor-of-the-bias {fig=f3-04-floor-of-the-bias width=0.8}
Sai số điển hình của trung bình cho hai phương pháp ở @ex:tru-which-method. Lặp lại thì giúp được Q. Với P thì hầu như không, vì sai số của P tựa trên độ chệch 0,3 g trên 100 mL. Cả hai trục đều là trục logarit.
:::

Vậy câu hỏi "phương pháp nào tốt hơn" chưa có câu trả lời, chừng nào bạn chưa nói mình muốn đo bao nhiêu lần. Để xem nhanh thì độ phân tán nhỏ là quan trọng nhất. Khi bạn lặp lại được nhiều lần thì độ chệch quyết định. Lúc ấy nên dành thời gian đi tìm độ chệch, đừng dành để đọc thêm.

::: check chk:four-targets
1. Một nhiệt kế nằm trong hỗn hợp nước đá và nước, ở 0,0 °C. Nó chỉ 0,6; 0,6; 0,5; 0,6 và 0,7 °C. Bạn nói được gì về độ chụm và độ đúng của nó?
2. Vẫn nhiệt kế ấy, năm lần trong một chậu nước ấm: 36,9; 36,9; 36,8; 36,9 và 37,0 °C. Năm con số này cho bạn biết gì về độ đúng của nó?
3. Hai phòng thí nghiệm phân tích cùng một loại sữa. Cả hai đều báo $s$ nhỏ, và hai trung bình cách xa nhau. Có bao nhiêu phòng có độ chệch?
4. Trong @eq:tru-typical-error, $b = 0{,}05$ mL và $\sigma = 0{,}05$ mL. Cần bao nhiêu số đọc để sai số điển hình xuống còn 0,052 mL? Dùng thời gian của bạn vào việc gì thì hơn?
:::
