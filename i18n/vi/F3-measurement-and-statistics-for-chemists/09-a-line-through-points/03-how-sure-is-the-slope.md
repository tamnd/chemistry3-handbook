---
title: Ta biết độ dốc chắc đến đâu
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/03-how-sure-is-the-slope.md
source_hash: 18d5ab75
translator: agent:vi-2026-12
reviewed_by: ""
---

Giả sử hôm sau Kerr và các đồng nghiệp trở lại và bấm giờ cho cùng năm hỗn hợp ấy một lần nữa. Các thời gian sẽ hơi khác, và đường thẳng tốt nhất cũng thế. Khác bao nhiêu? Ta không thể bảo họ quay lại phòng thí nghiệm, nhưng máy tính có thể chơi ngày thứ hai, ngày thứ ba, và ngày thứ một nghìn.

Máy tính cần một đường thẳng thật. Ta cho nó một đường, $y = -7 + 1{,}45x$, và cộng vào mỗi độ cao trong năm độ cao trên đó một sai số lấy từ hình chuông có độ lệch chuẩn 8,6 s. Rồi ta tìm đường thẳng tốt nhất của năm điểm này và quên đi chúng được tạo ra thế nào. @fig:fit-many-lines cho thấy ba mươi đường như thế, và độ dốc của một nghìn đường.

::: figure fig:fit-many-lines {fig=f3-09-many-lines width=1}
Mô phỏng. Trái: ba mươi ngày có cùng một đường thẳng thật và sai số mới, mỗi ngày với đường thẳng tốt nhất của nó. Đường nét gạch đứng ở $\bar{x}$. Phải: độ dốc của một nghìn ngày như thế. Thanh đỏ vươn 0,087 về hai phía của độ dốc thật, và khoảng hai phần ba số độ dốc nằm bên trong.
:::

Các đường thẳng làm thành một cái nơ. Ở trung bình của các $x$ chúng sát nhau, rồi toả ra ở cả hai bên. Đường nào quá dốc thì bắt đầu quá thấp. Và các độ dốc làm thành một hình chuông của riêng chúng, quanh độ dốc thật, rộng 0,087. Trong phòng thí nghiệm thật, bạn chỉ có một ngày và một đường. Làm sao tìm được độ rộng ấy từ năm điểm?

## Mỗi điểm có một lá phiếu {#sec:fit-votes}

Hãy nhìn lại công thức của độ dốc, $B = \sum X_i y_i / S_{xx}$. Các $X_i$ và $S_{xx}$ đến từ những lượng vitamin C, và ta biết rõ các lượng này. Chỉ có các $y_i$ phân tán. Vậy độ dốc là tổng của năm thời gian, mỗi thời gian nhân với một số cố định:
$$ B = \sum c_i\,y_i, \qquad c_i = \frac{X_i}{S_{xx}}. $$ {#eq:fit-votes}
Số $c_i$ là lá phiếu của điểm ấy. Nếu thời gian của điểm dài thêm một giây thì độ dốc tăng thêm $c_i$. @fig:fit-votes-of-the-points cho thấy cả năm lá phiếu.

::: figure fig:fit-votes-of-the-points {fig=f3-09-votes-of-the-points width=0.9}
Lá phiếu của năm điểm của đồng hồ. Mũi tên cho thấy độ dốc thay đổi bao nhiêu khi điểm này đi lên một giây, tính bằng phần nghìn giây cho mỗi miligam. Các lá phiếu cộng lại bằng 0: đẩy mọi điểm lên cùng nhau thì độ dốc giữ nguyên.
:::

Đòn cân tựa ở trung bình của các $x$. Điểm cuối có cánh tay đòn dài nhất. Thêm một giây ở 167 mg làm độ dốc tăng 0,0076, còn thêm một giây ở 83 mg làm nó giảm 0,0009. Bạn đã thấy điều này ở @fig:fit-through-the-mean-point.

Phần còn lại là quy tắc cộng các bình phương.

::: derivation der:fit-slope-error (Độ không đảm bảo của độ dốc)
Mọi $y_i$ có cùng độ không đảm bảo đo chuẩn $u$, các sai số không biết gì về nhau, và các $x_i$ không có sai số.

1. Độ dốc là $\sum c_i\,y_i$. Sai số của $y_i$ đến được độ dốc sau khi nhân với $c_i$, nên điểm này góp phần $c_i u$.
2. Các phần là riêng rẽ, nên bình phương của chúng cộng lại: $u_B^2 = \sum c_i^2 u^2 = u^2 \sum c_i^2$.
3. Với $c_i = X_i/S_{xx}$, tổng này là $\sum X_i^2/S_{xx}^2 = S_{xx}/S_{xx}^2 = 1/S_{xx}$.
:::

Vậy
$$ u_B = \frac{u}{\sqrt{S_{xx}}}. $$ {#eq:fit-slope-error}
Nói bằng lời: độ phân tán của một điểm, chia cho bề rộng mà các điểm trải ra. Tập P2 đã dùng công thức này cho bậc của một phản ứng (@eq:fas-slope-error). Muốn $u_B$ nhỏ hơn, bạn có thể đọc tốt hơn, lấy nhiều điểm hơn, hoặc đặt các điểm xa nhau hơn. Cách cuối cùng thường rẻ nhất.

::: lean der:fit-slope-error
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:fit-slope-error cho số điểm bất kì có các $x_i$ không bằng nhau tất cả, và đã kiểm tra @eq:fit-constant-error, ở phía dưới, cho hằng số. Ba điều được đưa vào nguyên như thế, không qua kiểm tra: các $x_i$ không có sai số, mọi $y_i$ có cùng độ không đảm bảo $u$, và không có hai sai số nào phụ thuộc vào nhau. Dạng của độ phân tán không quan trọng. Lean không thấy được các điểm của bạn có theo đúng những điều này hay không.
:::

## Độ phân tán lấy từ các phần dư {#sec:fit-n-minus-two}

Còn $u$, độ phân tán của một điểm riêng lẻ? Nếu bạn đã đo lặp lại ở cùng một $x$ thì bạn biết nó từ đó. Nếu không, các phần dư cho ta nó. Chúng cho thấy các điểm nằm cách đường thẳng bao xa:
$$ u = \sqrt{\frac{\sum d_i^2}{N - 2}}. $$ {#eq:fit-scatter}

Vì sao là $N - 2$? Hãy lấy hai điểm. Đường thẳng tốt nhất đi qua cả hai, cả hai phần dư bằng 0, và bạn chẳng biết gì về độ phân tán. Nói rằng không có độ phân tán thì sai. Với $N - 2$, công thức cho $0/0$, và thế là trung thực. Đường thẳng có hai con số, $A$ và $B$, và nó dùng hết hai điểm để định hai số ấy. Điểm thứ ba là điểm đầu tiên có thể nói khác đi. Với một trung bình, tức là một con số, thì đó là $N - 1$, cũng vì lí do này (@sec:sca-one-less). Phần còn lại, $N - 2$, gọi là số bậc tự do. @fig:fit-third-point-disagrees vẽ bước đi từ hai điểm sang ba điểm.

::: figure fig:fit-third-point-disagrees {fig=f3-09-third-point-disagrees width=0.9}
(a) Hai điểm và đường thẳng tốt nhất của chúng. Không còn phần dư nào, dù độ phân tán có là bao nhiêu. (b) Thêm điểm thứ ba, và đường thẳng tốt nhất của cả ba. Bây giờ đã có phần dư, và cùng với chúng là tin đầu tiên về độ phân tán. Các điểm là do chúng tôi đặt ra.
:::

Với đồng hồ, tổng các bình phương là 223, nên $u = \sqrt{223/3} = 8{,}6$ s, và
$$ u_B = \frac{\qty{8.6}{}}{\sqrt{\qty{9862.8}{}}} = \qty{0.087}{}. $$
Độ dốc là $1{,}444 \pm 0{,}087$, tốt đến 6 phần trăm. Đó là câu trả lời cho câu hỏi ở cuối mục trước. Việc làm tròn đã dời độ dốc đi 0,004, tức là một phần hai mươi của $u_B$. Nó không gây hại gì.

Nhiều chương trình gọi $u_B$ là [sai số chuẩn]{.idx} (*standard error*) của độ dốc. Hai cái là một.

## Hằng số ở xa các điểm {#sec:fit-constant-error}

Hằng số $A$ được làm từ hai thứ, và cả hai đều phân tán.

::: derivation der:fit-constant-error (Độ không đảm bảo của hằng số)
1. Theo @eq:fit-slope, $A = \bar{y} - B\bar{x}$.
2. Trung bình $\bar{y}$ có độ không đảm bảo $u/\sqrt{N}$. Độ dốc góp $\bar{x}\,u_B = \bar{x}\,u/\sqrt{S_{xx}}$.
3. Cả hai được làm từ cùng các $y_i$. Ta vẫn được cộng bình phương của chúng chứ? Một sai số $e_i$ đi vào $\bar{y}$ thành $e_i/N$ và đi vào $B$ thành $c_i e_i$. Trung bình của tích là $\sum c_i u^2/N$, và nó bằng 0, vì các lá phiếu cộng lại bằng 0. Cú đẩy nâng đường thẳng lên thì không làm nó xoay. Vậy các bình phương cộng lại:
$$ u_A^2 = u^2\left(\frac{1}{N} + \frac{\bar{x}^2}{S_{xx}}\right). $$ {#eq:fit-constant-error}
:::

Với đồng hồ, hai phần này là 3,9 s và 8,0 s, và gộp lại $u_A = 8{,}9$ s. Vậy hằng số là $-7{,}3 \pm 8{,}9$ s. Năm điểm biết độ cao của đường thẳng ở giữa chúng đến 4 s, còn ở số 0, nơi không có điểm nào, thì chỉ tốt bằng một nửa (@fig:fit-constant-far-away).

::: figure fig:fit-constant-far-away {fig=f3-09-constant-far-away width=0.9}
Dải màu cho thấy độ cao của đường thẳng được biết rõ đến đâu ở mỗi $x$, một độ không đảm bảo về mỗi phía. Nó hẹp nhất ở trung bình của các $x$. Hằng số $A$ là độ cao tại $x = 0$. Dữ liệu: [@kerr2019, Table 1], đã làm tròn.
:::

Hằng số có khác 0 không? Không có vitamin C thì màu xanh phải hiện ra ngay, nên ta chờ số 0. Ta lại được $-7{,}3$. Thời gian âm thì vô nghĩa, và trông như có lỗi. Nhưng số 0 ở cách chưa đến một độ không đảm bảo. Các điểm hợp với một đường qua số 0, và chúng cũng hợp với một đường bắt đầu ở $+5$ s. Một hằng số không kèm độ không đảm bảo thì chẳng cho bạn biết gì.

## Có phải là một? Có phải là hai? {#sec:fit-is-it-one}

Bây giờ bạn có thể đặt câu hỏi cho một độ dốc. Hãy lấy khoảng cách từ nó đến giá trị bạn đang nghĩ tới, rồi chia cho độ không đảm bảo. @fig:fit-slope-with-bar làm việc này cho hai độ dốc của phần này.

::: example ex:fit-norris (Hai máy đo ozone)
NIST so sánh số đọc ozone của mình với số đọc của một máy khác, ở 36 nồng độ. Ta có 36 cặp. Nếu hai máy khớp nhau thì độ dốc của máy này theo máy kia là 1 và hằng số là 0. Đường thẳng tốt nhất có [@nistnorris]
$$ B = \qty{1.00212}{} \pm \qty{0.00043}{}, \qquad A = \qty{-0.26}{} \pm \qty{0.23}{}. $$

**Hằng số.** Số không ở cách $0{,}26/0{,}23 = 1{,}1$ độ không đảm bảo. Các số đọc hợp với số 0.

**Độ dốc.** Số một ở cách $0{,}00212/0{,}00043 = 4{,}9$ độ không đảm bảo. Với hình chuông, điều này xảy ra do may rủi khoảng một lần trong một triệu. Hai máy không khớp nhau: máy này đọc cao hơn máy kia 0,2 phần trăm.

Điều đó có đáng kể không? Nếu bạn cần biết ozone đến 5 phần trăm thì không. Thống kê cho bạn biết rằng có chênh lệch. Chênh lệch ấy có đủ lớn để phải lo hay không thì bạn quyết định, theo việc mà con số được dùng vào.
:::

::: figure fig:fit-slope-with-bar {fig=f3-09-slope-with-bar width=0.9}
Ba câu hỏi cho hai độ dốc. Trục đếm xem độ dốc nằm cách giá trị được hỏi bao nhiêu độ không đảm bảo. Vùng xám đi đến 2. Dữ liệu: [@nistnorris] cho ozone, và @ex:fas-order-iodine cho iodide.
:::

Khi có ít điểm thì còn một điều phải để ý. Tập P2 đã tìm bậc phản ứng theo iodide từ năm cốc, là độ dốc 2,30 với $u_B = 0{,}17$. Các tác giả của phép đo viết 2. Khoảng cách là $0{,}30/0{,}17 = 1{,}8$ độ không đảm bảo. Với hình chuông, khoảng cách từ 1,8 trở lên có khả năng 8 phần trăm. Nhưng chính số 0,17 được tìm từ năm phần dư, và chỉ với ba bậc tự do thì nó dễ quá nhỏ. Bảng của Student lo việc đó. Bạn đã dùng nó cho các trung bình ở Chương 7, và nó cũng dùng được cho độ dốc, với $N - 2$ thay cho $N - 1$. Khoảng chứa độ dốc thật trong 95 trên 100 trường hợp là
$$ B \pm t_{95}\,u_B, $$ {#eq:fit-interval}
và $t_{95}$ phụ thuộc vào số bậc tự do:

| $N - 2$ | 1 | 2 | 3 | 4 | 5 | 10 | 34 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $t_{95}$ | 12,71 | 4,30 | 3,18 | 2,78 | 2,57 | 2,23 | 2,03 |

Với bậc phản ứng, ta được $2{,}30 \pm 3{,}18 \times 0{,}17$, tức là từ 1,8 đến 2,8. Số hai nằm bên trong (@fig:fit-order-interval). Hai rưỡi cũng thế. Năm cốc loại được bậc một và bậc ba, và chúng không nói được gì hơn. Với bảng của Student, khả năng có một khoảng cách như của ta là 18 phần trăm chứ không phải 8.

::: figure fig:fit-order-interval {fig=f3-09-order-interval width=0.8}
Năm cốc của @ex:fas-order-iodine: $x$ là logarit của lượng iodide, và $y$ là logarit của tốc độ. Cái nêm chứa mọi độ dốc từ 1,8 đến 2,8. Đường nét gạch có độ dốc 2.
:::

Hãy nhìn con số đầu tiên của bảng. Với ba điểm, $t_{95}$ là 12,7. Một đường thẳng qua ba điểm hầu như lúc nào trông cũng đẹp, và hầu như chẳng cho bạn biết gì về chất lượng của chính nó.

::: simulation sim:fit-fitline (Đồng hồ trong một nghìn ngày) {sim=fitline}
Chương trình chơi các ngày của @fig:fit-many-lines và để bạn chọn các điểm. Nếu bạn không đổi gì, nó lấy năm lượng của đồng hồ. Mỗi ngày nó tìm độ dốc, rồi tìm $u_B$ từ các phần dư như bạn vẫn làm, và nó đếm xem độ dốc thật nằm bên trong bao nhiêu lần.

- Một ngày với năm điểm: $\pm u_B$ chứa độ dốc thật bao nhiêu lần? Với hình chuông thì là 68 lần trong 100. Những lần thiếu đi đâu?
- Bây giờ bạn chỉ được giữ ba trong năm lượng. Bỏ hai lượng ở giữa bằng `-x 42,83,167`, hoặc bỏ hai đầu bằng `-x 56,83,111`. Hãy nhìn các mũi tên ở @fig:fit-votes-of-the-points và đoán xem mỗi cách chọn làm bạn thiệt bao nhiêu. Rồi chạy cả hai.
- Bạn có mười điểm cho một đường thẳng từ 1 đến 10. Hãy tìm chỗ đặt chúng sao cho độ phân tán của các độ dốc nhỏ hết mức có thể, chẳng hạn bắt đầu bằng `-x 1,2,3,4,5,6,7,8,9,10`. Bạn có tin những chỗ này cả trong phòng thí nghiệm không?
:::

## Bảng tính cũng biết điều đó {#sec:fit-linest}

`SLOPE` cho độ dốc và im lặng về độ không đảm bảo. Hãy hỏi `LINEST(B1:B5; A1:A5; TRUE; TRUE)`, và bạn nhận được một khối mười con số không có tên. @fig:fit-sheet-linest cho biết các tên. (Trong một số chương trình, bạn phải bôi đen trước hai cột và năm hàng, rồi kết thúc bằng Ctrl, Shift và Enter.)

::: figure fig:fit-sheet-linest {fig=f3-09-sheet-linest width=1}
Điều `LINEST` nói về đồng hồ, với các con số chưa làm tròn. Cột trái thuộc về độ dốc và cột phải thuộc về hằng số. Số 334 so sánh đường thẳng với phần còn lại; ở đây ta không cần nó. Dữ liệu: [@kerr2019, Table 1].
:::

Khối số nói $B = 1{,}448 \pm 0{,}079$ và $A = -7{,}7 \pm 8{,}1$, với $u = 7{,}9$ s từ 3 bậc tự do. Tính bằng tay ta có $1{,}444 \pm 0{,}087$. Hãy viết độ dốc là 1,45(8) s/mg.

::: check chk:how-sure-is-the-slope
1. Bạn đọc mỗi điểm tốt gấp đôi trước. $u_B$ thay đổi thế nào? Bạn trải các điểm ra trên bề rộng gấp đôi. Khi đó thì sao?
2. Một đường thẳng qua mười điểm có $S_{xx} = 82{,}5$ mL² và $u = 0{,}058$ g. $u_B$ lớn bao nhiêu?
3. Có người tìm đường thẳng qua ba điểm và báo cáo độ dốc $5{,}0 \pm 0{,}4$. Khoảng nào chứa độ dốc thật trong 95 trên 100 trường hợp?
4. Người ta so sánh một cái cân mới với cái cân cũ. Độ dốc là $0{,}9991 \pm 0{,}0006$ và hằng số là $0{,}03 \pm 0{,}01$ g. Trong hai số này, số nào phải làm bạn lo?
:::

Tất cả những điều này dựa trên ba điều kiện. Các điểm đến từ một đường thẳng. Chúng phân tán như nhau. Và không sai số nào biết về sai số khác. Các công thức không kiểm tra những điều kiện ấy. Chúng đưa cho bạn một $u_B$ với bất cứ bộ điểm nào, kể cả với một đường tròn. Phép thử ấy thì các phần dư làm được.
