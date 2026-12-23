---
title: r bình phương nói gì
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/06-what-r-squared-says.md
source_hash: f56e0a10
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhờ bảng tính vẽ một đường thẳng qua các điểm của bạn, và nó đề nghị viết một con số bên cạnh. Với đồng hồ và các số đã làm tròn, đó là $r^2 = 0{,}989$. Với các khí chuẩn, đó là 0,999985. Con số trông như một điểm thi, và điểm gần 1 trông như thi đỗ. Các báo cáo phòng thí nghiệm thường đưa nó ra và không đưa gì khác. Nó đo cái gì?

## Có đường thẳng hay không {#sec:fit-line-or-none}

Giả sử bạn biết năm thời gian của đồng hồ, nhưng không biết trong cốc có bao nhiêu vitamin C. Có người hỏi lần tới sẽ mất bao lâu. Điều tốt nhất bạn nói được là trung bình, 125 s. Bạn sẽ hay sai đến một phút hoặc hơn: bình phương của các khoảng cách đến trung bình cộng lại thành 20 775.

Bây giờ người ta cho bạn biết lượng vitamin C, và bạn dùng đường thẳng. Các bình phương còn lại cộng thành 223. Đường thẳng đã lấy đi gần hết (@fig:fit-total-and-rest).

::: figure fig:fit-total-and-rest {fig=f3-09-total-and-rest width=1}
Cùng năm điểm ấy, hai lần. Trái: khoảng cách của chúng đến trung bình của các $y$. Phải: khoảng cách của chúng đến đường thẳng tốt nhất. Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

::: definition def:fit-r2 (Hệ số xác định) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số xác định** của một đường thẳng tốt nhất là phần của tổng bình phương toàn bộ mà đường thẳng lấy đi:
$$ r^2 = 1 - \frac{\sum d_i^2}{\sum (y_i - \bar{y})^2}. $$ {#eq:fit-r2}
:::

Với đồng hồ, ta được $1 - 223/20\,775 = 0{,}989$. Con số này không bao giờ dưới không và không bao giờ trên một, và lí do nằm trong bình phương mà ta đã thêm bớt để có.

::: derivation der:fit-r2 (Toàn bộ là đường thẳng cộng với phần còn lại)
1. Trong @der:fit-line, đặt $C = \bar{y}$ và để độ dốc tự do. Tổng các bình phương cho độ dốc $b$ là $S_{xx}(b - B)^2$ cộng với một số không có $b$. Tại $b = B$, phần đầu bằng 0, nên số ấy là tổng nhỏ nhất, $\sum d_i^2$.
2. Một đường có độ dốc bằng 0 ở độ cao $\bar{y}$ thì coi như không có đường nào: với mỗi $x$ nó đều nói "trung bình". Thay $b = 0$:
$$ \sum (y_i - \bar{y})^2 = S_{xx} B^2 + \sum d_i^2. $$ {#eq:fit-total}
3. Cả hai phần đều bằng 0 hoặc dương. Vậy phần còn lại không bao giờ lớn hơn toàn bộ, và $r^2$ nằm giữa 0 và 1.
:::

Với đồng hồ, $S_{xx}B^2 = S_{xy}^2/S_{xx} = 14\,237{,}2^2/9862{,}8 = 20\,552$, và $20\,552 + 223 = 20\,775$.

::: lean der:fit-r2
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:fit-total cho số điểm bất kì, và kiểm tra rằng $r^2$ nằm giữa 0 và 1. Các $x$ không được bằng nhau tất cả, và các $y$ cũng không được bằng nhau tất cả, vì khi ấy $r^2$ là một phép chia cho không. Ngoài ra không có gì về các điểm được đưa vào. Vậy chứng minh này đúng cho đường cong cũng như cho đường thẳng, và nó không cho bạn biết bạn đang có đường nào trong hai loại.
:::

Riêng chữ $r$, không bình phương, là [hệ số tương quan]{.idx}. Nó có dấu của độ dốc. Với các điểm trên một đường thẳng, nó không cho bạn biết gì hơn $r^2$ và độ dốc cộng lại.

Vậy $r^2$ so sánh đường thẳng của bạn với trường hợp *không có đường thẳng*. Chỉ thế thôi. Giá trị gần 1 nói rằng đường thẳng đoán trước các $y$ tốt hơn nhiều so với trung bình của chúng. Nó không nói rằng đường thẳng là đúng, vì nó không bao giờ so sánh đường thẳng với một đường cong.

## Một đường thẳng tồi có con số đẹp {#sec:fit-good-r-bad-line}

Bạn có thể tự làm ra một đường như thế trong hai phút. Hãy viết các số từ 10 đến 20 vào bảng tính, và bên cạnh là bình phương của chúng: 100, 121, 144, đến 400. Ai cũng biết các bình phương không nằm trên một đường thẳng. @fig:fit-good-r-bad-line có chúng. Hãy hỏi bảng tính đường thẳng. Nó cho $y = 30x - 215$, và $r^2 = 0{,}991$. Con số này cao hơn 0,989 của đồng hồ.

::: figure fig:fit-good-r-bad-line {fig=f3-09-good-r-bad-line width=1}
Bình phương của các số từ 10 đến 20. Trái: một đường thẳng khớp với chúng, $r^2 = 0{,}991$. Phải: các phần dư. Trong những số này không có gì phân tán, chỉ có một hình cung.
:::

Hình vẽ cho thấy vì sao có thể như thế. Trên khoảng này, đường cong leo lên 300 và cong đi 25. Tổng toàn bộ tính phần leo, và bên cạnh phần leo thì phần cong là nhỏ. Nhưng đường thẳng sai 15 ở cả hai đầu, và tại $x = 9$ nó nói 55 thay cho 81.

Hoá học có nhiều đường cong như thế. Điện cực bạc ở @fig:fit-line-to-residual có $r^2 = 0{,}992$, và đường thẳng của nó sai đến một trăm lần độ không đảm bảo của một điểm. Con số không thấy được điều đó. Các phần dư cho thấy ngay.

Chiều ngược lại cũng chẳng khá hơn. Bộ thứ nhất của Anscombe là một đường thẳng đàng hoàng với độ phân tán đàng hoàng, và nó có $r^2 = 0{,}67$. Cả bốn bộ của ông đều có 0,67. Con số ấy là một cho đường thẳng, đường cong, điểm lạc và điểm xa đơn độc.

## Cùng một công việc, một con số khác {#sec:fit-other-range}

Còn một điểm yếu nữa. Hãy lấy một phương pháp, một đường thẳng và một độ phân tán, rồi đo một lần trên khoảng dài và một lần trên khoảng ngắn, như ở @fig:fit-same-line-other-range.

::: figure fig:fit-same-line-other-range {fig=f3-09-same-line-other-range width=1}
Mô phỏng. Cả hai đồ thị có cùng mười một sai số, và cả hai có độ phân tán $u$ là 0,60 quanh đường thẳng của mình. Trái: $x$ từ 0 đến 10. Phải: $x$ từ 4 đến 6.
:::

Các số đọc ở bên phải không tồi hơn bên trái. Mỗi điểm lệch khỏi đường thẳng của nó cùng một lượng. Nhưng $r^2$ giảm từ 0,97 xuống 0,64, vì bây giờ đường thẳng có ít chỗ để leo hơn. Trong @eq:fit-total, phần đầu đã co lại theo $S_{xx}$, còn phần thứ hai vẫn thế. Vậy bạn có thể nâng $r^2$ mà không cần làm việc tốt hơn chút nào: thêm một mẫu ở thật xa.

Độ dốc từ khoảng ngắn kém chắc hơn năm lần. Con số trung thực cho điều này là $u_B$, 0,29 so với 0,06. Nó cho bạn biết kém hơn bao nhiêu, và theo đơn vị của độ dốc.

Và với hai điểm thì $r^2$ luôn là 1. Đường thẳng đi qua cả hai, không còn gì sót lại, và bạn chẳng biết gì.

## Nên viết gì thay cho nó {#sec:fit-what-to-write}

| Bạn muốn nói | Hãy viết |
| --- | --- |
| độ dốc chắc đến đâu | $B \pm u_B$, và số điểm |
| một điểm theo sát đường thẳng đến đâu | độ phân tán $u$, theo đơn vị của $y$ |
| rằng đường thẳng là dạng đúng | cho xem các phần dư |
| mẫu chưa biết được biết rõ đến đâu | $x_0 \pm u(x_0)$ |

Vậy $r^2$ có ích gì không? Có, một chút. Nếu nó thấp hơn nhiều so với tuần trước với cùng các mẫu chuẩn thì đã có gì đó hỏng. Khi đọc một báo cáo chỉ đưa ra $r^2$, hãy hỏi xin đồ thị.

::: check chk:what-r-squared-says
1. Tổng bình phương toàn bộ là 50 và phần còn lại là 2. $r^2$ là bao nhiêu? Nó là bao nhiêu nếu bạn đổi đơn vị của mọi $y$, sao cho mỗi số lớn gấp 1000 lần?
2. Hai sinh viên hiệu chuẩn cùng một máy. Anna dùng mẫu chuẩn từ 0 đến 100 mg/L và được $r^2 = 0{,}9995$. Bình dùng mẫu chuẩn từ 0 đến 10 mg/L và được 0,998. Số đọc của ai phân tán ít hơn? Bạn hỏi gì trước khi trả lời?
3. Các điểm nằm đúng trên một đường nằm ngang. @eq:fit-r2 nói gì, và vì sao?
4. Dùng @eq:fit-total để chỉ ra rằng độ dốc lớn hơn, với cùng độ phân tán và cùng các $x$, thì có $r^2$ lớn hơn.
:::

Trong mục này có một điều là tin tốt. Độ dốc từ khoảng dài chắc gấp năm lần, với cùng số lần đọc. Vậy trước khi đọc số đầu tiên, bạn đã có thể quyết định độ dốc của mình sẽ tốt đến đâu.
