---
title: Tìm đường thẳng bằng cách thêm bớt thành bình phương
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/02-the-line-by-completing-squares.md
source_hash: 37936b8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Có hai con số chưa biết, hằng số $A$ và độ dốc $B$. Thay đổi số này thì giá trị tốt nhất của số kia cũng đổi theo. Chỉ có điều đó làm cho việc tìm kiếm dài dòng. Một mẹo nhỏ sẽ gỡ nó đi.

## Dời vào giữa {#sec:fit-move-to-the-middle}

Hãy nhìn phần bên trái của @fig:fit-move-to-the-middle. Hằng số $A$ là độ cao của đường thẳng tại $x = 0$, tận bên trái mọi điểm. Nếu bạn xoay đường thẳng một chút quanh điểm giữa của nó thì $A$ nhảy đi xa. Bây giờ hãy dời trục đứng vào giữa các điểm. Ta đo mỗi $x$ từ trung bình,
$$ X_i = x_i - \bar{x}, $$ {#eq:fit-shift}
và viết $C$ cho độ cao của đường thẳng ở đó. Xoay đường thẳng quanh điểm này thì $C$ ở yên.

::: figure fig:fit-move-to-the-middle {fig=f3-09-move-to-the-middle width=1}
Cũng các điểm ấy và đường thẳng ấy. Trái: hằng số $A$ thuộc về $x = 0$, nơi không có điểm nào. Phải: trục đứng ở trung bình của các $x$, là 91,8. Độ cao $C$ ở đó không phụ thuộc vào độ dốc. Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

Có một điều cần biết về các $X_i$, và nó làm hết mọi việc: chúng cộng lại bằng 0, như các khoảng cách đến một trung bình luôn luôn thế. Đó là @eq:sca-sum-of-distances.

::: derivation der:fit-line (Đường thẳng tốt nhất)
Ta tìm $C$ và $B$ của đường thẳng $y = C + BX$ sao cho tổng các bình phương nhỏ nhất.

1. Tổng là $\sum (y_i - C - B X_i)^2$.
2. Viết mỗi ngoặc thành $(y_i - C) - B X_i$ rồi nhân ra:
$$ \sum (y_i - C)^2 - 2B \sum X_i (y_i - C) + B^2 \sum X_i^2. $$
3. Trong số hạng ở giữa, $\sum X_i (y_i - C) = \sum X_i y_i - C \sum X_i$. Tổng cuối cùng bằng 0. Vậy $C$ rời khỏi số hạng này, và cái còn lại là một con số do các điểm cho ta. Ta gọi nó là $S_{xy} = \sum X_i y_i$. Cũng như thế, ta viết $S_{xx} = \sum X_i^2$. Cả tổng bây giờ là
$$ \sum (y_i - C)^2 + S_{xx} B^2 - 2 S_{xy} B. $$
Phần đầu chỉ có $C$, phần còn lại chỉ có $B$. Ta giải quyết được từng phần một.
4. Phần đầu là tổng các bình phương của khoảng cách từ các $y_i$ đến một số $C$. Nó nhỏ nhất khi $C$ là trung bình của chúng, $C = \bar{y}$.
5. Ở phần còn lại, ta thêm bớt để thành bình phương:
$$ S_{xx} B^2 - 2 S_{xy} B = S_{xx}\left(B - \frac{S_{xy}}{S_{xx}}\right)^2 - \frac{S_{xy}^2}{S_{xx}}. $$
Bình phương không bao giờ âm. Vậy giá trị nhỏ nhất đến khi ngoặc bằng 0, tức là tại $B = S_{xy}/S_{xx}$.
6. Trở lại trục cũ. Tại $x = \bar{x}$ đường thẳng có độ cao $\bar{y}$, nên $\bar{y} = A + B\bar{x}$.
:::

::: theorem thm:fit-line (Đường bình phương tối thiểu)
Cho $N$ điểm $(x_i, y_i)$ có các $x_i$ không bằng nhau tất cả, và đặt $X_i = x_i - \bar{x}$. Có đúng một đường thẳng tốt nhất $y = A + Bx$, và nó có
$$ B = \frac{S_{xy}}{S_{xx}} = \frac{\sum X_i\,y_i}{\sum X_i^2}, \qquad A = \bar{y} - B\bar{x}. $$ {#eq:fit-slope}
:::

::: lean thm:fit-line
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra định lí cho số điểm bất kì. Đường nào có tổng bình phương nhỏ nhất thì là đường này, và đường này có tổng ấy. Nó cũng đã kiểm tra mọi đường khác kém hơn bao nhiêu: tổng của chúng lớn hơn hai bình phương, một cho độ cao tại $\bar{x}$ và một cho độ dốc. Không có gì về các điểm được đưa vào, ngoài việc các $x_i$ không bằng nhau tất cả. Vậy chứng minh này không nói rằng đường thẳng là dạng đúng cho chúng.
:::

Nếu mọi $x_i$ bằng nhau thì $S_{xx}$ bằng 0 và công thức đòi chia cho không. Nó từ chối là phải. Những điểm nằm chồng theo chiều đứng không nói gì về độ dốc.

Không bước nào dùng đến hình chuông, và không bước nào hỏi các điểm có đến từ một đường thẳng hay không. Bạn có thể đưa bất cứ đám mây điểm nào vào @eq:fit-slope và nhận về một độ dốc. Độ dốc ấy đáng giá bao nhiêu là việc của các mục sau.

## Năm điểm bằng tay {#sec:fit-by-hand}

::: example ex:fit-by-hand (Đồng hồ, tính bằng tay)
Năm điểm của đồng hồ vitamin C có các tổng $\sum x_i = 459$ và $\sum y_i = 626$, nên $\bar{x} = 91{,}8$ và $\bar{y} = 125{,}2$. Hãy lập bảng, mỗi điểm một hàng.

| $x_i$ | $y_i$ | $X_i$ | $X_i^2$ | $X_i\,y_i$ |
| --- | --- | --- | --- | --- |
| 42 | 46 | $-49{,}8$ | 2480,04 | $-2290{,}8$ |
| 56 | 72 | $-35{,}8$ | 1281,64 | $-2577{,}6$ |
| 83 | 120 | $-8{,}8$ | 77,44 | $-1056{,}0$ |
| 111 | 161 | 19,2 | 368,64 | 3091,2 |
| 167 | 227 | 75,2 | 5655,04 | 17 070,4 |
| **tổng** | | 0 | 9862,8 | 14 237,2 |

Cột thứ ba cộng lại bằng 0. Nếu cột của bạn không thế, hãy tìm chỗ nhầm ở đó trước khi đi tiếp. Rồi
$$ B = \frac{\qty{14237.2}{}}{\qty{9862.8}{}} = \qty{1.4435}{}, \qquad A = \qty{125.2}{} - \qty{1.4435}{} \times \qty{91.8}{} = \qty{-7.3}{}. $$
Đường thẳng tốt nhất là $y = -7{,}3 + 1{,}444\,x$. Đó là đường (c) của mục trước. Cứ thêm một miligam vitamin C thì màu xanh đến muộn hơn 1,44 s.

Có hợp lí không? Đường qua điểm đầu và điểm cuối có độ dốc 1,448, vậy ta ở gần nó. Tại $x = 91{,}8$, đường thẳng có độ cao $-7{,}3 + 132{,}5 = 125{,}2$, đúng như phải thế.
:::

Hãy giữ các chữ số của $B$ cho đến cuối. Với $B = 1{,}4$, hằng số sẽ ra $-3{,}3$ thay cho $-7{,}3$, vì sai số của $B$ bị nhân với 91,8.

Bạn cũng có thể nhìn thấy công thức. Hãy vẽ một hình chữ nhật từ điểm trung bình đến từng điểm. Chiều rộng của nó là $X_i$, chiều cao là $y_i - \bar{y}$. Năm diện tích cộng lại thành $S_{xy}$, vì $\bar{y}$ không góp gì: nó bị nhân với $\sum X_i = 0$. Rồi vẽ một hình vuông trên mỗi chiều rộng. Độ dốc là tất cả các hình chữ nhật chia cho tất cả các hình vuông, như ở @fig:fit-rectangles-and-squares.

::: figure fig:fit-rectangles-and-squares {fig=f3-09-rectangles-and-squares width=0.9}
Độ dốc là một diện tích chia cho một diện tích khác. Trái: mỗi điểm có một hình chữ nhật từ điểm trung bình đến nó. Phải: một hình vuông trên cùng chiều rộng. Các hình chữ nhật có tổng cộng 14 237 đơn vị diện tích và các hình vuông có 9863, nên độ dốc là 1,44. Điểm cuối góp hơn một nửa của cả hai.
:::

Hình này cho thấy ai có tiếng nói. Điểm cuối cách giữa 75 đơn vị và góp hơn một nửa diện tích. Điểm ở 83 chỉ cách giữa 9 đơn vị và hầu như không góp gì. Với độ dốc, hai đầu mới là quan trọng.

## Đường tốt nhất nào cũng qua điểm trung bình {#sec:fit-mean-point}

Đặt $x = \bar{x}$ vào @eq:fit-slope thì được $y = \bar{y}$. Vậy với bộ điểm nào, đường thẳng tốt nhất cũng đi qua điểm $(\bar{x}, \bar{y})$. Điểm này hoạt động như cái trục của đòn cân. @fig:fit-through-the-mean-point cho thấy hai thí nghiệm với nó.

::: figure fig:fit-through-the-mean-point {fig=f3-09-through-the-mean-point width=1 interactive=far-point-pulls}
Một điểm đi lên 40 s. Trái: đó là điểm gần giữa, và đường thẳng lên 8 s mà gần như giữ độ dốc cũ. Phải: đó là điểm cuối, đường thẳng cũng lên 8 s ở giữa nhưng còn xoay, từ độ dốc 1,44 thành 1,75. Dấu chữ thập là điểm trung bình của bộ mới. Nét gạch: đường cũ.
:::

Trong cả hai trường hợp, trung bình của các $y$ tăng một phần năm của 40 s, nên đường thẳng được nâng 8 s tại trục. Khác nhau là ở chỗ xoay. Đẩy vào đầu một đòn bẩy thì nó xoay, còn đẩy sát trục thì không.

Từ đó cũng suy ra rằng các phần dư của đường thẳng tốt nhất cộng lại bằng 0. Tại trung bình của các $x$, trung bình của các $y$ nằm trên đường thẳng, nên phía trên hụt bao nhiêu thì phía dưới có bấy nhiêu. Hãy kiểm tra bằng các phần dư của (c): $-7{,}3 - 1{,}5 + 7{,}5 + 8{,}1 - 6{,}8 = 0$. Hãy nhớ điều này để thử bài làm của mình. Trong tất cả các đường qua điểm trung bình, chỉ có một đường tốt nhất, nhưng một đường mà các phần dư không cộng lại bằng 0 thì chắc chắn không phải đường ấy.

## Cũng việc ấy, bằng máy {#sec:fit-by-machine}

Với năm điểm thì bút chì là đủ. Với năm mươi điểm thì không, và bảng tính làm cùng những phép cộng ấy. Trong một bảng tính như LibreOffice Calc hay Excel, hãy đặt các $x$ vào A1 đến A5 và các $y$ vào B1 đến B5. Khi đó `SLOPE(B1:B5; A1:A5)` cho $B$ và `INTERCEPT(B1:B5; A1:A5)` cho $A$. Hãy để ý thứ tự: các $y$ đứng trước. Nếu bạn đổi chỗ chúng, bảng tính cho bạn một đường khác mà không cảnh báo gì.

Đưa cho nó các con số của bảng như chúng vốn có, 41,667 mg và 45,84 s và cứ thế, thì máy tìm được
$$ B = \qty{1.448}{}\ \mathrm{s/mg}, \qquad A = \qty{-7.7}{}\ \mathrm{s}. $$
Tính bằng tay với các số đã làm tròn, ta có 1,444 và $-7{,}3$. Hai độ dốc khác nhau 0,3 phần trăm. Làm tròn như thế có sai không? Còn tuỳ năm điểm biết độ dốc rõ đến đâu. Nếu chúng biết nó đến 5 phần trăm thì 0,3 phần trăm chẳng là gì.

::: check chk:the-line-by-completing-squares
1. Hãy tìm bằng tay đường thẳng tốt nhất qua (0; 1), (1; 2), (2; 6) và (3; 7).
2. Trong trường hợp nào thì đường thẳng tốt nhất và đường qua điểm đầu và điểm cuối là một?
3. Mọi $y_i$ được đổi từ giây sang phút. $B$ và $A$ thay đổi thế nào?
4. Bạn thêm điểm thứ sáu nằm đúng vào điểm trung bình. Đường thẳng thay đổi thế nào?
:::

Vậy năm điểm biết độ dốc rõ đến đâu? Để trả lời, ta trở lại với các phần dư. Đường thẳng tốt nhất đã làm chúng nhỏ hết mức có thể, và những gì còn lại là độ phân tán.
