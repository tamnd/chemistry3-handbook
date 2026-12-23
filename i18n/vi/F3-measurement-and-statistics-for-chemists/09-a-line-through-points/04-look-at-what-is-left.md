---
title: Hãy nhìn phần còn lại
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/04-look-at-what-is-left.md
source_hash: 2c349db3
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1973, nhà thống kê Francis Anscombe công bố bốn bảng nhỏ [@anscombe1973]. Mỗi bảng có mười một điểm. Chúng không đến từ thí nghiệm nào. Ông đã đặt ra chúng, và đặt rất cẩn thận. Hãy đưa từng bảng vào các công thức của hai mục trước, và đây là kết quả [@nisteda2012].

| | Bộ 1 | Bộ 2 | Bộ 3 | Bộ 4 |
| --- | --- | --- | --- | --- |
| Trung bình của $x$ | 9,0 | 9,0 | 9,0 | 9,0 |
| Trung bình của $y$ | 7,50 | 7,50 | 7,50 | 7,50 |
| Độ dốc $B$ | 0,50 | 0,50 | 0,50 | 0,50 |
| Hằng số $A$ | 3,0 | 3,0 | 3,0 | 3,0 |
| $u_B$ | 0,12 | 0,12 | 0,12 | 0,12 |
| Độ phân tán $u$ | 1,24 | 1,24 | 1,24 | 1,24 |

Bạn được cùng một đường thẳng bốn lần, và lần nào nó cũng chắc như nhau. Bốn bảng này có giống nhau không? Hãy hình dung trong đầu trước khi nhìn @fig:fit-anscombe-four.

::: figure fig:fit-anscombe-four {fig=f3-09-anscombe-four width=1}
Bốn bộ của Anscombe với đường thẳng tốt nhất của chúng, $y = 3{,}0 + 0{,}50x$. Dữ liệu: [@nisteda2012].
:::

Chỉ có bộ thứ nhất đúng với điều mà các công thức giả định. Bộ thứ hai là một đường cong trơn, và đường thẳng là ý tưởng sai. Trong bộ thứ ba, mười điểm nằm trên một đường thẳng hoàn hảo có độ dốc 0,35, và một điểm kéo đường tốt nhất ra khỏi chúng. Trong bộ thứ tư, mười điểm đứng ở cùng một $x$ và không nói gì về độ dốc. Cả độ dốc treo vào một điểm. Nếu điểm ấy sai thì mọi thứ đều sai, và không ai biết được.

Các công thức không thấy điều này. Mắt bạn thấy, trong một giây. Vậy quy tắc đầu tiên của mục này rất ngắn: **hãy vẽ các điểm trước khi tin đường thẳng.**

## Bốn hình dạng {#sec:fit-four-shapes}

Một đồ thị có đường thẳng dốc có một điểm yếu. Đường thẳng chiếm cả tờ giấy từ góc này đến góc kia, và bên cạnh nó các phần dư bé tí. Hãy bỏ đường thẳng đi và chỉ vẽ các phần dư, lớn hết cỡ mà tờ giấy cho phép. Ở @fig:fit-anscombe-rest, hình cung của bộ 2 và điểm lạc của bộ 3 hiện ra rõ ràng.

::: figure fig:fit-anscombe-rest {fig=f3-09-anscombe-rest width=1}
Phần mà đường thẳng để lại trong ba bộ đầu. Tính từ [@nisteda2012].
:::

Nếu đường thẳng là đúng thì các phần dư là sai số, và sai số không có kế hoạch. Bạn phải thấy các điểm ở cả hai phía của số 0, chỗ nào cũng rộng gần như nhau, và không theo trật tự nào. Có ba kiểu khác đi thường gặp (@fig:fit-residuals-four-shapes).

::: figure fig:fit-residuals-four-shapes {fig=f3-09-residuals-four-shapes width=1}
Phần dư theo $x$, mô phỏng. Hình đầu là điều bạn mong. Mỗi hình còn lại vi phạm một điều kiện.
:::

| Hình dạng | Nó cho bạn biết gì | Phải làm gì |
| --- | --- | --- |
| Không trật tự | không có gì chống lại đường thẳng | đi tiếp |
| Hình cung | các điểm đi theo một đường cong | dùng khoảng ngắn hơn, hoặc tìm một đường cong |
| Hình quạt | độ phân tán lớn dần theo $x$ | cho các điểm những lá phiếu không bằng nhau (@sec:where-to-put-the-points) |
| Điểm lạc | một điểm thuộc loại khác | tìm nguyên nhân trước khi làm bất cứ điều gì (Chương 10) |

Còn có hình dạng thứ năm, và nó ẩn mình. Hãy vẽ các phần dư một lần nữa, không theo $x$ mà theo thứ tự bạn đã đọc. Nếu chúng tăng hoặc giảm theo thời gian thì có thứ gì đó đã trôi: một cái đèn đang nóng lên, một dung dịch đang cạn dần. Chương 4 cho bạn biết cách sắp xếp công việc để tránh điều đó (@sec:the-order-of-the-work).

## Nhìn lại chiếc đồng hồ {#sec:fit-clock-residuals}

Bây giờ hãy nhìn đường thẳng của chính ta. Với năm trung bình, ta có các phần dư $-7{,}3$; $-1{,}5$; $+7{,}5$; $+8{,}1$; $-6{,}8$. Thấp, thấp, cao, cao, thấp: có phải là hình cung không? Ở @fig:fit-clock-residuals bạn thấy cả hai lần làm của từng hỗn hợp.

::: figure fig:fit-clock-residuals {fig=f3-09-clock-residuals width=0.9}
Phần dư của cả mười lần chạy đồng hồ, với đường thẳng tốt nhất qua cả mười. Một thanh nối hai lần làm của cùng một hỗn hợp. Đường nét gạch đi qua điểm giữa của các thanh. Dữ liệu: [@kerr2019, Table 1].
:::

Có hai điều nổi lên.

*Một hình quạt.* Hai lần làm có ít vitamin C nhất cách nhau 5 s, còn hai lần có nhiều nhất cách nhau 33 s. Chờ lâu hơn thì phân tán nhiều hơn. Vậy con số $u$ duy nhất mà ta dùng cho mọi điểm thì quá lớn ở bên trái và quá nhỏ ở bên phải.

*Có thể là một hình cung.* Điểm giữa của các thanh đi lên rồi đi xuống. Nhưng ở bên phải, một lần làm thứ ba có thể dời điểm giữa đi 10 s hoặc hơn, và khi ấy hình cung biến mất. Năm điểm có thể trông như hình cung do may rủi. Nếu bạn cho năm phần dư các dấu ngẫu nhiên thì ba nhóm dấu giống nhau, như ở đây, chẳng có gì đặc biệt.

Vậy câu trả lời trung thực là: ta không biết được. Muốn biết, bạn cần thêm nhiều lần làm ở đầu xa, nơi hình cung hiện ra rõ nhất và các thời gian phân tán nhiều nhất.

## Một đường thẳng trông hoàn hảo {#sec:fit-perfect-line}

Trường hợp ngược lại nguy hiểm hơn, vì không ai hỏi. Năm 1954, Roger Bates và Vincent Bower đo điện áp của một điện cực bạc so với một điện cực hydrogen ở 17 nhiệt độ từ 0 đến 95 °C, mỗi nhiệt độ với nhiều pin [@bates1954, Table 1]. Phần bên trái của @fig:fit-line-to-residual cho thấy các điểm và đường thẳng tốt nhất. Bạn có nghi ngờ nó không?

::: figure fig:fit-line-to-residual {fig=f3-09-line-to-residual width=1 interactive=line-to-residual}
Thế điện cực chuẩn của điện cực bạc/bạc chloride. Trái: 17 nhiệt độ và đường thẳng tốt nhất của chúng, với độ dốc $-0{,}76$ mV cho mỗi độ. Phải: phần dư của cùng đường thẳng ấy, tính bằng milivôn. Dữ liệu: [@bates1954, Table 1].
:::

Ở bên phải, cũng các phần dư ấy được vẽ cao gấp mười. Chúng làm thành một hình cung sạch sẽ. Ở 0 °C, đường thẳng sai 3,8 mV, mà các điện áp được biết đến vài phần trăm của một milivôn. Đường thẳng trượt khỏi điểm này một trăm lần độ không đảm bảo của nó.

Ở đây không có gì phân tán. Hình cung chính là thông điệp: điện áp không giảm đều, nó giảm nhanh hơn khi nóng. 3,8 mV ấy là đáng kể trong một phép đo pH. Ở 0 °C, một đơn vị pH là 54 mV, nên 3,8 mV là một sai số 0,07.

Đường thẳng có tốt hay không là tuỳ bạn cần gì. Muốn biết điện áp đến 5 mV thì hãy lấy đường thẳng. Muốn biết đến 0,1 mV thì hãy lấy một đường cong, hoặc một đường thẳng chỉ trên mười độ.

## Các khí chuẩn theo thứ tự làm việc {#sec:fit-in-order}

Bây giờ ta trở lại với các bình khí của NIST. Mỗi mẫu trong năm mẫu chuẩn được đọc mười lần. Đường thẳng tốt nhất đi qua năm trung bình, và @fig:fit-residuals-in-order có phần dư của cả 50 tỉ số riêng lẻ.

::: figure fig:fit-residuals-in-order {fig=f3-09-residuals-in-order width=1}
Năm mươi phần dư của các khí chuẩn, tính bằng phần nghìn của tỉ số. Các lần đo của một bình đứng theo thứ tự trong bảng. Vạch ngang đánh dấu trung bình của mỗi nhóm. Dữ liệu: [@possolo2015, example E18].
:::

Hãy đi qua danh sách. *Hình cung?* Các trung bình đi xuống, lên, xuống, gần không, gần không. Không phải. *Hình quạt?* Các nhóm rộng gần như nhau, với độ lệch chuẩn từ 0,0015 đến 0,0024. Không phải. *Điểm lạc?* Điểm thấp nhất là lần đo cuối của S113, ở $-4{,}6$. Với độ lệch chuẩn bằng 2 trong 50 số đọc, có một điểm như thế thì không có gì lạ. *Trật tự theo thời gian?* Vài nhóm có vẻ giảm trong mấy lần đo, nhưng các nhóm khác thì không. Bảng không nói các bình đã thay phiên nhau theo thứ tự nào, nên ta không thể tìm xa hơn.

Còn trung bình của S097, ở $+1{,}0$: có quá cao không? Trung bình của mười số đọc có độ lệch chuẩn 2 thì phân tán $2/\sqrt{10} = 0{,}6$. Vậy S097 nằm cách đường thẳng 1,6 bước như thế, và trong năm bình thì điều này không có gì đặc biệt.

Ta không tìm thấy gì. Đó là một kết quả, và là kết quả tốt: đường thẳng này dùng được.

::: pitfall pit:fit-looking-for-shapes
Nếu nhìn đủ lâu, bạn sẽ tìm thấy một hình dạng trong mọi đám mây. Hai điểm cao cạnh nhau không phải là hình cung, và một điểm xa trong năm mươi điểm không phải là điểm lạc. Trước khi tin một hình dạng, hãy hỏi bạn sẽ thấy gì nếu không có hình dạng nào, và nghĩ đến hình đầu tiên của @fig:fit-residuals-four-shapes. Và đừng vứt một điểm đi vì nó làm hỏng bức tranh.
:::

::: check chk:look-at-what-is-left
1. Phần dư của tám điểm, từ trái sang phải, là $+3$, $+1$, $-1$, $-3$, $-2$, $-1$, $+1$, $+2$. Đó là hình dạng nào? Bạn sẽ làm gì?
2. Vì sao các phần dư của một đường thẳng tốt nhất không bao giờ dương tất cả?
3. Trong bộ 4 của Anscombe, phần dư của điểm ở xa tại $x = 19$ là bao nhiêu? Hãy giải thích mà không tính.
4. Một sinh viên đo mười mẫu chuẩn theo thứ tự nồng độ tăng dần. Các phần dư làm thành hình cung. Bạn ấy nói rằng máy không tuyến tính. Còn có thể là gì khác, và lẽ ra phải làm việc thế nào?
:::

Đường thẳng của các khí chuẩn đã qua được phép thử. Bây giờ nó có thể làm công việc mà người ta dựng nó ra để làm.
