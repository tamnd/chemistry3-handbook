---
title: Tốt nhất nghĩa là gì
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/01-what-best-means.md
source_hash: 214a849e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi dùng một đường thẳng cho nhãn của bình khí, ta hãy tập trên một bộ số nhỏ hơn, vừa trong một tờ giấy. Đó là một bộ thời gian.

Người ta trộn hai chất lỏng trong suốt trong một cái cốc. Trong một phút hoặc lâu hơn, không thấy gì. Rồi cả cốc chuyển sang xanh lam đậm trong một thoáng. Đây là một phản ứng đồng hồ, và có một loại chạy bằng vitamin C. Khi trong cốc còn vitamin C thì màu xanh không ở lại được. Khi vitamin C hết, màu xanh hiện ra. R. Kerr và hai đồng nghiệp đã làm chiếc đồng hồ này năm 2019 từ những thứ có ở hiệu thuốc và trong bếp. Họ lấy năm lượng vitamin C, làm mỗi lượng hai lần, và ghi lại thời gian cho đến lúc xanh [@kerr2019, Table 1].

| Vitamin C (mg) | 41,7 | 55,6 | 83,3 | 111,1 | 166,7 |
| --- | --- | --- | --- | --- | --- |
| Lần thứ nhất (s) | 48,12 | 68,72 | 116,86 | 153,03 | 243,67 |
| Lần thứ hai (s) | 43,56 | 74,32 | 122,34 | 168,08 | 210,94 |
| Trung bình (s) | 45,8 | 71,5 | 119,6 | 160,6 | 227,3 |

@fig:fit-clock-points cho thấy các thời gian này.

::: figure fig:fit-clock-points {fig=f3-09-clock-points width=0.9}
Càng nhiều vitamin C thì càng lâu. Các vòng nhỏ là hai lần làm của từng hỗn hợp, và chấm đặc là trung bình của chúng. Dữ liệu: [@kerr2019, Table 1].
:::

Chúng đi lên, và nằm gần như trên một đường thẳng, nhưng không đúng hẳn. Đặt thước lên đó thì bạn phải chọn: qua hai điểm này, hay giữa hai điểm kia. Thêm một miligam vitamin C thì đồng hồ chạy thêm bao nhiêu giây? Mỗi vị trí của thước cho một câu trả lời khác.

## Ba ứng viên {#sec:fit-three-candidates}

Để làm bằng tay, ta làm tròn đến số nguyên. Ta gọi số miligam là $x$ và số giây là $y$:

| $x$ | 42 | 56 | 83 | 111 | 167 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 46 | 72 | 120 | 161 | 227 |

@fig:fit-three-lines có ba đường thẳng. Hãy bỏ phiếu trước khi nhìn phần dưới của hình.

- *Đường (a)* đi đúng qua điểm đầu và điểm cuối. Độ dốc của nó là $(227 - 46)/(167 - 42) = 1{,}448$.
- *Đường (b)* bắt đầu từ số 0, vì không có vitamin C thì chẳng phải chờ gì. Nó có độ dốc 1,4.
- *Đường (c)* không đi qua điểm nào.

::: figure fig:fit-three-lines {fig=f3-09-three-lines width=1}
Ba đường thẳng cho cùng năm điểm. Các thanh ở dưới cho thấy mỗi điểm nằm trên hay dưới đường của nó bao nhiêu, tính bằng giây. Các con số dưới các thanh được giải thích trong bài. Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

Nhiều người thích đường (a), vì một đường trúng vài điểm trông đúng hơn một đường trượt tất cả. Stephanie Casey nhờ 33 học sinh khoảng mười bốn tuổi đặt một sợi dây thép thẳng lên những chấm như thế và nói vì sao em đặt ở đó. Lí do hay gặp nhất, của 13 em, là để đi qua càng nhiều điểm càng tốt [@casey2015, Table 1].

Nhưng hãy nhìn các thanh. Đường (a) hoàn hảo ở hai điểm và phải trả giá ở ba điểm còn lại. Cả ba đều nằm phía trên nó, hai điểm cách đến 15 giây. Trong các điểm có độ phân tán. Điểm đầu tiên tình cờ là 46 s, và với hai lần làm khác nó đã có thể là 43 hay 49. Không có lí do gì để tin trọn vẹn điểm này mà chẳng tin chút nào điểm ở giữa.

Một đường tốt phải đối xử với cả năm điểm như nhau. Vậy ta cần một quy tắc nhìn mọi thanh cùng một lúc.

## Phần mà đường thẳng để lại {#sec:fit-residual}

Trước hết là một cái tên cho các thanh.

::: definition def:fit-residual (Phần dư) {lean="none: một định nghĩa, không có gì để chứng minh"}
Đường thẳng $y = A + Bx$ có độ dốc $B$ và hằng số $A$. **Phần dư** của điểm $(x_i, y_i)$ là phần mà đường thẳng để lại:
$$ d_i = y_i - (A + B x_i). $$ {#eq:fit-residual}
Nó dương khi điểm nằm trên đường thẳng và âm khi điểm nằm dưới. Nó có đơn vị của $y$.
:::

Bây giờ hãy cộng năm phần dư của đường (b): $-12{,}8 - 6{,}4 + 3{,}8 + 5{,}6 - 6{,}8 = -16{,}6$. Tổng các phần dư không dùng làm thước đo được, vì lí do bạn đã biết từ @sec:sca-distances. Cộng và trừ bù cho nhau. Một đường trượt nặng về cả hai phía vẫn có thể có tổng bằng 0.

Vậy ta làm như đã làm ở đó. Ta bình phương từng phần dư rồi cộng các bình phương lại.

| Đường | Các phần dư (s) | Tổng các bình phương (s²) |
| --- | --- | --- |
| (a) | $0;\ +5{,}7;\ +14{,}6;\ +15{,}1;\ 0$ | 475 |
| (b) | $-12{,}8;\ -6{,}4;\ +3{,}8;\ +5{,}6;\ -6{,}8$ | 297 |
| (c) | $-7{,}3;\ -1{,}5;\ +7{,}5;\ +8{,}1;\ -6{,}8$ | 223 |

Theo thước đo này, (c) thắng, còn đường trúng hai điểm đứng cuối. Từ đây ta lấy điều đó làm nghĩa của chữ "tốt nhất".

::: definition def:fit-best-line (Đường bình phương tối thiểu) {lean="none: một định nghĩa, không có gì để chứng minh"}
Đường thẳng tốt nhất qua $N$ điểm là đường làm cho tổng các bình phương của phần dư
$$ \sum_{i=1}^{N} d_i^2 = \sum_{i=1}^{N} (y_i - A - B x_i)^2 $$ {#eq:fit-sum-of-squares}
nhỏ hết mức có thể. Quy tắc này tên là **bình phương tối thiểu**.
:::

Đây có phải là định luật tự nhiên không? Đây là một lựa chọn, và còn những lựa chọn khác. Bạn có thể cộng các phần dư sau khi bỏ dấu. Cách ấy cũng được, và ít bị một điểm lạc làm rối hơn. Sau đây là lí do các nhà hoá học bắt đầu với bình phương.

- Một lần trượt lớn nặng hơn nhiều lần trượt nhỏ. Hai phần dư bằng 5 cho 50, nhưng một phần dư bằng 10 cho 100. Khi mọi điểm tốt như nhau, một đường trượt rất xa một điểm là đáng ngờ.
- Quy tắc này khớp với điều bạn vẫn làm. Giả sử cả năm điểm có cùng một $x$. Khi ấy đường thẳng chỉ còn chọn được độ cao, và độ cao có tổng bình phương nhỏ nhất chính là trung bình, như bạn đã thấy ở @fig:sca-sample-mean-is-too-near. Đường thẳng tốt nhất là một trung bình được phép nghiêng.
- Có đúng một đường tốt nhất, và bạn tính được nó bằng bút chì. Mục sau làm việc ấy.

@fig:fit-squares-on-a-line vẽ tổng này thành diện tích. Mỗi phần dư là cạnh của một hình vuông, và đường thẳng tốt nhất là đường tốn ít màu tím nhất.

::: figure fig:fit-squares-on-a-line {fig=f3-09-squares-on-a-line width=1 interactive=squares-on-a-line}
Mỗi hình vuông có cạnh là một phần dư. Trái: một đường gần với đường tốt nhất. Phải: cũng đường ấy, xoay quanh điểm giữa của nó cho đến khi độ dốc là 1,65. Hình vuông của điểm cuối lớn lên gần gấp mười về diện tích, và cả năm diện tích cộng lại gần gấp ba. Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

Bạn có thể đi tìm bằng những hình này. Xoay đường một chút, cộng các diện tích, rồi lại xoay. @fig:fit-sum-against-slope cho thấy kết quả nếu bạn thử mọi độ dốc. Tổng làm thành một thung lũng, và độ dốc tốt nhất nằm ở chỗ thấp nhất, tại 1,44 s cho mỗi miligam.

::: figure fig:fit-sum-against-slope {fig=f3-09-sum-against-slope width=0.8}
Tổng các bình phương cho những đường có độ dốc khác nhau. Mỗi đường có độ cao tốt nhất cho độ dốc của nó. Đáy thung lũng không ở số 0: đường tốt nhất vẫn để lại 223 s². Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

## Vì sao khoảng cách lại thẳng đứng {#sec:fit-why-vertical}

Đường ngắn nhất từ một điểm đến một đường thẳng không phải là đường thẳng đứng. Vậy vì sao ta đo lên và xuống? Có hai lí do.

Lí do thứ nhất là về hoá học. Lượng vitamin C được biết rõ: đó là một viên thuốc có khối lượng ghi sẵn, và một thể tích nước đã đong. Thời gian thì không rõ như vậy. Hai lần làm với nhiều vitamin C nhất cách nhau 33 giây. Vậy nếu một điểm lệch khỏi đường thẳng thì phần lớn là do thời gian lệch, mà thời gian được vẽ theo chiều lên. Phần dư là một phỏng đoán về sai số của $y$.

Lí do thứ hai là về tờ giấy. Giây và miligam là hai thứ khác nhau. Đường ngắn nhất đi một chút theo hướng này, một chút theo hướng kia, và trộn cả hai. Hãy vẽ đồ thị thấp đi một nửa, thì đường ngắn nhất kết thúc ở một điểm khác của đường thẳng, như ở @fig:fit-why-vertical. Câu trả lời sẽ phụ thuộc vào hình dạng tờ giấy.

::: figure fig:fit-why-vertical {fig=f3-09-why-vertical width=0.9}
Một điểm và một đường thẳng, vẽ cao và vẽ dẹt. Khoảng cách màu tím, thẳng xuống dưới, gặp đường thẳng ở cùng một $x$ trong cả hai hình. Khoảng cách nét gạch là đường ngắn nhất trên giấy, và nó gặp đường thẳng tại $x = 71$ trong hình thứ nhất và tại 64 trong hình thứ hai.
:::

Từ đó có một quy tắc cho công việc. Đặt đại lượng mà bạn biết rõ lên trục $x$, và đại lượng phân tán lên trục $y$. Nếu cả hai đều phân tán nhiều thì phương pháp này không còn đúng, và độ dốc tính ra sẽ quá nhỏ. Có những phương pháp cho trường hợp ấy, và NIST đã dùng một trong số đó cho các bình khí của mình. Ta sẽ trở lại chuyện này trong bài thực hành dữ liệu (@lab:fit-sulfur-dioxide).

::: check chk:what-best-means
1. Một đường có các phần dư $+2$, $-2$, $+2$ và $-2$. Một đường khác có $0$, $0$, $0$ và $+4$. Theo bình phương tối thiểu thì đường nào tốt hơn?
2. Tổng các bình phương của phần dư có thể bằng 0 được không? Khi ấy nó có nghĩa gì?
3. Bạn đo thể tích của một chất khí ở năm nhiệt độ. Nhiệt kế tốt đến 0,1 °C và thể tích tốt đến 2 phần trăm. Đại lượng nào đặt lên trục nào?
4. Có người nâng cả đường (c) lên 1 s và giữ nguyên độ dốc. Các phần dư của (c) là $-7{,}3$; $-1{,}5$; $+7{,}5$; $+8{,}1$ và $-6{,}8$. Tổng các bình phương tăng hay giảm, và khoảng bao nhiêu?
:::

Muốn thử mọi độ dốc thì phải có máy tính hoặc thật nhiều kiên nhẫn. Nhưng thung lũng ở @fig:fit-sum-against-slope có dạng parabol, và bạn biết cách tìm điểm thấp nhất của một parabol.
