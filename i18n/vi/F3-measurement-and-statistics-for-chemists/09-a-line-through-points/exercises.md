---
title: Bài tập
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/exercises.md
source_hash: 6ca4fb9c
translator: agent:vi-2026-12
reviewed_by: ""
---

Số sao đếm số bước. Một sao cần một ý của chương trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và vài số liệu. Với ba sao, bạn phải tự tìm đường, và phần lời giải có một gợi ý. Trước khi tính một độ dốc, hãy đặt thước lên các điểm và đoán nó. Tính xong, hãy cộng các phần dư lại. Nếu tổng không bằng 0, hãy tìm chỗ nhầm trước đã.

## Những bước đầu tiên

::: exercise exr:fit-four-points {level=1 kind=computation}
Một cốc nước đứng trên một bếp đun nhỏ. Sau 1, 2, 4 và 5 phút, nước nóng thêm 3, 4, 9 và 10 °C. @fig:fit-problem-four-points có các điểm. Hãy đặt thước lên chúng và ghi độ dốc của bạn. Rồi tìm đường thẳng tốt nhất bằng tay, cùng các phần dư. Mỗi phút nước nóng thêm bao nhiêu, và con số ấy chắc đến đâu?
:::

::: figure fig:fit-problem-four-points {fig=f3-09-problem-four-points width=0.72}
Cho @exr:fit-four-points. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:fit-four-stories {level=1 kind=context views=true}
@fig:fit-problem-four-stories có phần dư của bốn phép hiệu chuẩn. Trong mỗi phép, tín hiệu là màu của một phẩm màu trong nước. Hình nào thuộc câu chuyện nào? Với mỗi câu chuyện, hãy nói điều gì xảy ra trong cốc, với các hạt phẩm màu hoặc với ánh sáng.

- *Chuyện thứ nhất.* Các dung dịch đậm nhất tối đến nỗi hầu như không ánh sáng nào đi qua được, và tín hiệu không lớn thêm được nữa.
- *Chuyện thứ hai.* Một bình đã được đổ nước quá vạch.
- *Chuyện thứ ba.* Mỗi mẫu chuẩn được pha bằng một pipet tốt đến 3 phần trăm của lượng lấy.
- *Chuyện thứ tư.* Các mẫu chuẩn đều tốt, và chữ số cuối của số hiện nhảy lên nhảy xuống.
:::

::: figure fig:fit-problem-four-stories {fig=f3-09-problem-four-stories width=1}
Cho @exr:fit-four-stories. Phần dư theo nồng độ, mô phỏng.
:::

::: exercise exr:fit-dispenser {level=1 kind=computation}
Một chai có bơm mỗi lần cho ra một thể tích nước đặt trước. Có người đặt mười hai thể tích, lần nào cũng cân nước, rồi tìm đường thẳng của khối lượng theo thể tích. Độ dốc là $0{,}9920 \pm 0{,}0021$ g/mL và hằng số là $0{,}004 \pm 0{,}012$ g. Một mililít nước ở nhiệt độ này có khối lượng 0,9982 g. Bơm có đúng không? Hãy nói độ dốc cho bạn biết điều gì và hằng số cho bạn biết điều gì.
:::

## Hai ý cùng một lúc

::: exercise exr:fit-rogue-out {level=2 kind=data}
Hãy bỏ điểm lạc ra khỏi bộ thứ ba của Anscombe. Mười điểm còn lại nằm ở @fig:fit-problem-rogue-out. Từ $x = 4$ đến 12, các $y$ là 5,39; 5,73; 6,08; 6,42; 6,77; 7,11; 7,46; 7,81 và 8,15, còn ở 14 là 8,84. Hãy tìm đường thẳng tốt nhất, bằng tay hoặc bằng bảng tính. Điểm lạc ở (13; 12,74) nằm trên nó gấp bao nhiêu lần độ phân tán $u$ mới? Bạn có được bỏ hẳn nó đi không?
:::

::: figure fig:fit-problem-rogue-out {fig=f3-09-problem-rogue-out width=0.76}
Cho @exr:fit-rogue-out. Bộ thứ ba của Anscombe không có điểm lạc; chỗ của nó được đánh dấu bằng một vòng tròn. Nét gạch: đường thẳng tốt nhất của cả mười một điểm. Dữ liệu: [@nisteda2012].
:::

::: exercise exr:fit-read-a-colour {level=2 kind=computation}
Năm mẫu chuẩn có 0, 2, 4, 6 và 8 mg phẩm màu trong một lít cho các tín hiệu 0,003; 0,119; 0,246; 0,360 và 0,482 (@fig:fit-problem-read-a-colour). Một mẫu chưa biết cho 0,301; 0,305 và 0,299. Trong mẫu có bao nhiêu phẩm màu, và bạn chắc đến đâu? Điều nào giúp nhiều hơn, thêm hai mẫu chuẩn hay thêm ba số đọc của mẫu chưa biết?
:::

::: figure fig:fit-problem-read-a-colour {fig=f3-09-problem-read-a-colour width=0.8}
Cho @exr:fit-read-a-colour. Năm mẫu chuẩn và, nét gạch, tín hiệu trung bình của mẫu chưa biết. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:fit-five-cups {level=2 kind=data views=true}
@fig:fit-problem-five-cups cho thấy cùng một chiếc cốc trên cùng một cái cân, năm lần, với một chất lỏng trong suốt mỗi lần một nhiều hơn. Hãy đọc các hình, lập một bảng, và tìm khối lượng riêng của chất lỏng. Nó có phải là nước không? Đường thẳng tốt nhất có một hằng số khác xa số 0. Hằng số ấy có nghĩa gì, và bạn kiểm tra nó thế nào?
:::

::: figure fig:fit-problem-five-cups {fig=f3-09-problem-five-cups width=1}
Cho @exr:fit-five-cups. Thể tích ghi trên mỗi cốc, và số hiện cho biết cân nói gì. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:fit-perfect-report {level=2 kind=context}
Một báo cáo viết: "Phép hiệu chuẩn hoàn hảo, với $r^2 = 1{,}000$." Trong bảng của nó, bạn thấy có hai mẫu chuẩn. Các phần dư, số bậc tự do và độ phân tán $u$ là bao nhiêu? Bạn đề nghị phòng thí nghiệm làm gì, và việc nhỏ nhất có ích là việc gì?
:::

::: exercise exr:fit-line-through-zero {level=2 kind=derivation}
Đôi khi bạn biết rằng một đường thẳng đi qua số 0. Khi ấy nó là $y = bx$, với một ẩn. Hãy thêm bớt để thành một bình phương, và chỉ ra rằng độ dốc tốt nhất là $b = \sum x_i y_i/\sum x_i^2$. Tính nó cho năm điểm của đồng hồ (@ex:fit-by-hand), với độ không đảm bảo $u/\sqrt{\sum x_i^2}$. Trong $u$, bạn chia cho $N - 1$ hay $N - 2$? Độ không đảm bảo mới nhỏ hơn một nửa cái cũ. Đây có phải là quà tặng không?
:::

::: exercise exr:fit-keep-the-constant {level=2 kind=context}
Năm mẫu chuẩn có 2, 4, 6, 8 và 10 mg/L cho đường thẳng $y = 0{,}02 + 0{,}250\,x$, và hằng số là $0{,}02 \pm 0{,}03$. Một đồng nghiệp nói: "Nó phù hợp với số 0, nên tôi bỏ nó đi." Đường thẳng qua số 0 cho cùng các điểm ấy có độ dốc 0,2527. Hãy đọc ngược các tín hiệu 1,50 và 0,10 bằng cả hai đường thẳng. Bạn nói gì với đồng nghiệp?
:::

::: exercise exr:fit-lever {level=2 kind=estimation}
Năm điểm nằm trên một đường thẳng, ở $x = 1$, 2, 3, 4 và 5. Bây giờ có người làm nhầm, và điểm cuối cao hơn 10 (@fig:fit-problem-lever). Hãy đoán trước: ở $x = 5$, đường thẳng tốt nhất mới đi qua đâu? Hãy vẽ nó vào hình. Rồi tính. Phần dư của điểm sai lớn bao nhiêu, và điều này có nghĩa gì với người đi săn lỗi?
:::

::: figure fig:fit-problem-lever {fig=f3-09-problem-lever width=0.69}
Cho @exr:fit-lever. Đường thẳng cũ, và điểm cuối sau khi có lỗi.
:::

::: exercise exr:fit-two-methods {level=2 kind=data}
Hai phòng thí nghiệm đo cùng một chất, mỗi nơi theo phương pháp của mình (@fig:fit-problem-two-methods). Phương pháp 1 có mẫu chuẩn từ 0 đến 20 mg/L, độ dốc 0,050 L/mg, độ phân tán $u = 0{,}0144$ và $r^2 = 0{,}999$. Phương pháp 2 có mẫu chuẩn từ 0 đến 2 mg/L, độ dốc 1,20 L/mg, $u = 0{,}156$ và $r^2 = 0{,}98$. Bạn dùng phương pháp nào cho một mẫu có khoảng 1 mg/L, và phương pháp nào cho một mẫu có khoảng 15 mg/L?
:::

::: figure fig:fit-problem-two-methods {fig=f3-09-problem-two-methods width=1}
Cho @exr:fit-two-methods. Hai phép hiệu chuẩn, mô phỏng. Các tín hiệu không có đơn vị.
:::

## Cho một buổi tối dài

::: exercise exr:fit-coffee {level=3 kind=derivation}
Có người làm đổ cà phê lên một cuốn sổ phòng thí nghiệm. Năm mẫu chuẩn đứng ở $x = 1$, 2, 3, 4 và 5. Phần dư của ba mẫu đầu vẫn đọc được: $+2$, $-1$ và $-3$. Hai số cuối đã mất. Hãy chỉ ra rằng các phần dư của một đường thẳng tốt nhất tuân theo hai quy tắc, $\sum d_i = 0$ và $\sum X_i d_i = 0$, rồi tìm hai số bị mất. Điều này nói gì về $N - 2$ trong @eq:fit-scatter?
:::

::: exercise exr:fit-twice-as-wide {level=3 kind=derivation}
Dải ở @fig:fit-constant-far-away hẹp nhất tại trung bình của các $x$. Hãy chỉ ra điều này từ công thức cho độ cao của một đường thẳng. Rồi tìm xem bạn có thể đi cách trung bình bao xa thì dải rộng gấp đôi chỗ hẹp nhất. Hãy làm cho năm điểm ở 1, 2, 3, 4 và 5, và cho một triệu điểm rải đều từ 0 đến $L$. (Với các điểm này, $S_{xx} = NL^2/12$.) Bạn nhận ra điều gì?
:::

::: exercise exr:fit-root-three {level=3 kind=derivation}
Bạn có $N$ số đọc giữa 0 và $L$, và $N$ là số chẵn. Kế hoạch 1 rải đều chúng, từ 0 đến $L$. Kế hoạch 2 đặt mỗi đầu một nửa. Hãy chỉ ra rằng kế hoạch 2 làm $u_B$ nhỏ đi $\sqrt{3(N-1)/(N+1)}$ lần. Hệ số ấy bằng bao nhiêu với mười số đọc, và với một triệu? (Bình phương của $n$ số tự nhiên đầu tiên, kể từ 1, cộng lại thành $n(n+1)(2n+1)/6$.)
:::

::: exercise exr:fit-short-enough {level=3 kind=data}
Điện cực bạc có một hình cung, nhưng một đoạn ngắn của hình cung thì gần như thẳng. Đây là các điện áp của nó quanh 25 °C [@bates1954, Table 1].

| $t$ (°C) | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E^\circ$ (mV) | 234,13 | 231,42 | 228,57 | 225,57 | 222,34 | 219,04 | 215,65 | 212,08 | 208,35 |

Hãy tìm đường thẳng cho cả chín điểm, và tìm phần dư lớn nhất. Hãy báo trước phần dư lớn nhất cho năm nhiệt độ từ 15 đến 35 °C, rồi mới tìm đường thẳng của chúng. Trên khoảng nào thì một đường thẳng tốt đến 0,1 mV?
:::

::: exercise exr:fit-hidden-order {level=3 kind=data}
Tám mẫu chuẩn đã được đọc lần lượt. Con số bên cạnh mỗi điểm ở @fig:fit-problem-hidden-order cho biết nó được đọc thứ mấy.

| Lần đo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | 5 | 2 | 3 | 8 | 4 | 7 | 6 | 1 |
| $y$ | 12,7 | 6,9 | 9,4 | 19,9 | 12,1 | 18,6 | 17,1 | 7,3 |

Các phần dư theo $x$ không cho thấy hình dạng nào. Hãy tìm hình dạng đang trốn trong chúng, và lấy nó ra. Điều gì xảy ra với độ dốc và với độ phân tán? Và nếu cùng máy đo ấy đọc các mẫu chuẩn từ nhạt nhất đến đậm nhất thì điều gì đã xảy ra?
:::

::: figure fig:fit-problem-hidden-order {fig=f3-09-problem-hidden-order width=0.8}
Cho @exr:fit-hidden-order. Tám phần dư theo $x$, mỗi điểm có số thứ tự của lần đo. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:fit-slope-of-a-log {level=3 kind=derivation}
Một chất bị dùng hết dần, và cứ mười phút thì mất một nửa. Lượng của nó được đọc ở 0, 10, 20, 30 và 40 phút, là 100; 50; 25; 12,5 và 6,25, và mỗi số đọc tốt đến $\pm 1$. Để có một đường thẳng, bạn vẽ $\ln y$ theo thời gian. Hãy chỉ ra rằng thanh sai số của $\ln y$ là $1/y$. Phần nào của $u_B^2$ đến từ điểm cuối, nếu mọi điểm có lá phiếu như nhau? Trọng số nào là đúng, và $u_B$ tốt lên bao nhiêu?
:::

::: exercise exr:fit-one-hour {level=3 kind=context}
Một tấm khăn ướt khô nhanh đến đâu? Bạn được dùng một cân nhà bếp trong một giờ và đọc nó mười lần. Những lần thử đầu cho biết tấm khăn mất khoảng 12 g trong một giờ và một số đọc phân tán 0,2 g. Hãy lập kế hoạch cho mười số đọc: bạn đọc lúc nào, độ dốc sẽ chắc đến đâu, và làm sao bạn thấy được nếu tấm khăn khô chậm dần? Có một quy tắc của @sec:fit-ends-hide không giữ được ở đây. Đó là quy tắc nào, và bạn làm gì với nó?
:::
