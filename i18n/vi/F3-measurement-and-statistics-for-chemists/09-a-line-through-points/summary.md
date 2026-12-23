---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/summary.md
source_hash: 36de3780
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm bình khí đã biết cho con số của bình thứ sáu. @fig:fit-summary-map có cả con đường trong một hình.

::: figure fig:fit-summary-map {fig=f3-09-summary-map width=1}
Nhãn của C05 trong ba bước. (a) Các mẫu chuẩn cho đường thẳng. (b) Những gì còn lại thử đường thẳng và cho độ phân tán của nó. (c) Đường thẳng đưa số đọc của C05 trở về một phần mol, với hai phần nghi ngờ. Dữ liệu: [@possolo2015, example E18].
:::

- *Phần dư.* Đó là điều đường thẳng để lại ở một điểm, đo thẳng lên trên, theo đơn vị của $y$ (@def:fit-residual). Vậy đại lượng mà bạn biết rõ thuộc về trục $x$.
- *Đường thẳng tốt nhất.* Nó làm cho tổng bình phương các phần dư nhỏ nhất (@def:fit-best-line). Có đúng một đường như thế, nó đi qua điểm trung bình, và bạn tìm được nó bằng một cây bút chì (@thm:fit-line).
- *Độ dốc và độ không đảm bảo của nó.* Độ dốc là một tổng các lá phiếu, và các điểm xa trung bình có lá phiếu lớn nhất. Độ không đảm bảo của nó là độ phân tán chia cho bề rộng của các điểm. Ít phân tán hơn, nhiều điểm hơn hoặc khoảng rộng hơn đều làm nó nhỏ đi.
- *Những gì còn lại.* Một hình cung, một hình quạt, một điểm lạc hay một trật tự theo thời gian hiện ra trong các phần dư, và không hiện ra trong con số nào khác. Hãy vẽ chúng trước khi bạn tin đường thẳng.
- *Đọc ngược.* Phần nghi ngờ của một mẫu chưa biết có hai phần, số đọc của chính nó và đường thẳng. Nó nhỏ nhất ở trung bình của các mẫu chuẩn. Ngoài mẫu chuẩn cuối cùng, không có gì thử đường thẳng.
- *Con số $r^2$.* Nó so đường thẳng với việc không có đường thẳng nào (@def:fit-r2). Nó không nói gì về hình dạng, và nó lớn lên khi bạn kéo dài khoảng đo.
- *Đặt các điểm ở đâu.* Ở hai đầu, nếu muốn có độ dốc tốt, nhưng khi ấy không điểm nào cho thấy được một hình cung. Khi vài điểm được biết rõ hơn các điểm khác, mỗi điểm nhận trọng số $1/u_i^2$ (@eq:fit-weights).
- *Hai cái sai của một dụng cụ.* Một bước số sai nằm trong độ dốc, và một lượng mất đi mỗi lần dùng nằm trong hằng số. Một số đọc không phân biệt được chúng, còn một đường thẳng thì được (@lab:fit-syringe).

Còn cái nhãn? C05 có 49,52 µmol sulfur dioxide trong một mol khí. Đường thẳng và số đọc cho con số này độ không đảm bảo 0,02. Thời gian bình nằm trên kệ thêm vào 0,19, và đó là phần mà người mua phải biết.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó giữ được khi |
| ------------------------ | ------------ | ------------------------------ |
| $d_i = y_i - (A + Bx_i)$ | @eq:fit-residual | luôn luôn; đó là một định nghĩa |
| $B = \frac{S_{xy}}{S_{xx}},\ A = \bar{y} - B\bar{x}$ | @eq:fit-slope | các $x_i$ không bằng nhau tất cả; nó cho một đường thẳng với bất kì điểm nào |
| $u = \sqrt{\frac{\sum d_i^2}{N-2}}$ | @eq:fit-scatter | các điểm đến từ một đường thẳng và phân tán như nhau |
| $u_B = \frac{u}{\sqrt{S_{xx}}}$ | @eq:fit-slope-error | như trên, và không sai số nào biết về sai số khác |
| $u_A^2 = u^2\left(\frac{1}{N} + \frac{\bar{x}^2}{S_{xx}}\right)$ | @eq:fit-constant-error | như trên |
| $B \pm t_{95}\,u_B$ | @eq:fit-interval | như trên, và các sai số đến từ một hình chuông |
| $u(x_0) = \frac{u}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(x_0-\bar{x})^2}{S_{xx}}}$ | @eq:fit-read-back | như trên, mẫu chưa biết phân tán như các mẫu chuẩn, và $u_B$ nhỏ so với $B$ |
| $r^2 = 1 - \frac{\sum d_i^2}{\sum (y_i-\bar{y})^2}$ | @eq:fit-r2 | luôn luôn với một đường thẳng tốt nhất, nếu các $y_i$ không bằng nhau tất cả |
| $w_i = \frac{1}{u_i^2}$ | @eq:fit-weights | các $u_i$ đã biết trước khi bạn nhìn đường thẳng |

Trong mọi công thức này, các $x_i$ được biết rõ hơn nhiều so với các $y_i$. Không công thức nào trong bảng tự biết được điều kiện của nó có giữ được không. Đồ thị của các phần dư thì biết.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $A$, $B$ | hằng số và độ dốc của đường thẳng tốt nhất; đơn vị của $y$, và đơn vị của $y$ trên đơn vị của $x$ | @sec:what-best-means |
| $d_i$ | phần dư của điểm $i$, đơn vị của $y$ | @sec:what-best-means |
| $\bar{x}$, $\bar{y}$ | trung bình của các $x_i$ và của các $y_i$ | @sec:the-line-by-completing-squares |
| $X_i$ | khoảng cách từ $x_i$ đến trung bình, đơn vị của $x$ | @sec:the-line-by-completing-squares |
| $S_{xx}$, $S_{xy}$ | các tổng $\sum X_i^2$ và $\sum X_i\,y_i$ | @sec:the-line-by-completing-squares |
| $c_i$ | lá phiếu của điểm $i$ trong độ dốc | @sec:how-sure-is-the-slope |
| $u$ | độ phân tán của một điểm quanh đường thẳng, đơn vị của $y$ | @sec:how-sure-is-the-slope |
| $u_A$, $u_B$ | độ không đảm bảo đo chuẩn của $A$ và $B$ | @sec:how-sure-is-the-slope |
| $t_{95}$ | hệ số của Student cho 95 trên 100 trường hợp, không có đơn vị | @sec:how-sure-is-the-slope |
| $x_0$, $y_0$ | một mẫu chưa biết và tín hiệu của nó | @sec:reading-back |
| $M$ | số lượng số đọc của mẫu chưa biết | @sec:reading-back |
| $r^2$ | hệ số xác định, không có đơn vị | @sec:what-r-squared-says |
| $w_i$ | trọng số của điểm $i$ | @sec:where-to-put-the-points |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Vì sao chúng ta bình phương các phần dư, và vì sao đo chúng thẳng lên trên? (@sec:what-best-means)
2. Mọi đường thẳng tốt nhất đi qua điểm nào, và bạn thấy điều đó trong công thức ra sao? (@sec:the-line-by-completing-squares)
3. Vì sao bạn chia cho $N - 2$, và ba điểm cho bạn biết được gì? (@sec:how-sure-is-the-slope)
4. Bạn tìm bốn hình dạng nào trong các phần dư, và mỗi hình cho bạn biết điều gì? (@sec:look-at-what-is-left)
5. Bạn được đo thêm mười số đọc. Khi nào bạn dành chúng cho mẫu chưa biết, và khi nào cho các mẫu chuẩn? (@sec:reading-back)
6. Làm sao có được một đường thẳng tồi với $r^2 = 0{,}99$, và một đường thẳng trung thực với 0,67? (@sec:what-r-squared-says)
