---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/05-fitting/exercises.md
source_hash: c8eb22e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được tất cả các bài bằng bút chì và một cái máy tính bỏ túi. Ở chỗ nào cần chương trình, kết quả in ra của nó đã có sẵn trong bài. Các con số là do chúng tôi bịa ra, nếu không có nói khác.

## Những bước đầu tiên

::: exercise exr:cur-three-points {level=1 kind=computation}
Một phẩm màu phai theo $\mathrm{e}^{-kt}$. Sau 1, 2 và 3 phút, các số đo là 0,5; 0,3 và 0,1. Bạn bắt đầu ở $k = 0{,}5$ mỗi phút.

(a) Hãy điền bảng của @sec:cur-two-steps cho ba điểm này, và tính bước đi.

(b) Sau bước ấy bạn đứng ở đâu? Hãy tính $S$ trước và sau.

(c) Bước tiếp theo là +0,024. Điều này nói gì với bạn về cuộc đi?
:::

::: exercise exr:cur-start-from-a-table {level=1 kind=estimation}
Một sản phẩm được tạo thành, và tín hiệu của nó tăng đến một mức cuối.

| $t$ tính bằng phút | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 | 15 |
| -- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| tín hiệu | 0,05 | 0,23 | 0,35 | 0,44 | 0,50 | 0,58 | 0,61 | 0,63 | 0,64 | 0,65 |

(a) Hãy đọc mức đầu, mức cuối và độ cao của đoạn đi lên.

(b) Vào lúc nào thì đi được nửa quãng? Hãy đưa ra một giá trị đầu cho $k$.

(c) Hãy viết mô hình có ba số tự do.
:::

::: exercise exr:cur-read-the-rest {level=1 kind=context views=true}
Đây là dấu của phần còn lại trong bốn phép khớp, từ điểm đầu đến điểm cuối.

- *A.* + − + + − − + − − + + −
- *B.* + + + − − − − − − + + +
- *C.* − − − − − − + + + + + +
- *D.* + + − − + + − − + + − −

(a) Bạn chấp nhận những phép khớp nào?

(b) Trong mỗi phép khớp kia, cái gì có thể sai?

(c) Ở C, sáu số đo đầu được làm trước bữa trưa, và sáu số đo cuối sau bữa trưa. Chuyện gì có thể đã xảy ra với cái đèn, hoặc với cái cốc đựng mẫu? Hãy vẽ những gì đầu thu ánh sáng thấy.
:::

::: exercise exr:cur-largest-r2 {level=1 kind=context}
Bốn mô hình được khớp với cùng 12 điểm. Sai số của một số đo là 0,010.

| mô hình | số tự do | $r^2$ | độ lệch điển hình |
| ---------------- | --: | --: | --: |
| đường thẳng | 2 | 0,971 | 0,052 |
| $A\,\mathrm{e}^{-kt}$ | 2 | 0,9989 | 0,010 |
| $A\,\mathrm{e}^{-kt} + B$ | 3 | 0,9990 | 0,010 |
| đa thức bậc 9 | 10 | 0,9998 | 0,004 |

(a) Mô hình nào có $r^2$ lớn nhất? Vì sao bạn sẽ không dùng nó?

(b) Độ lệch điển hình 0,004 có phải tin vui không, khi sai số của một số đo là 0,010?

(c) Hàng thứ hai và hàng thứ ba nói gì về $B$?
:::

## Thêm một ý nữa

::: exercise exr:cur-step-for-other-models {level=2 kind=derivation}
@der:cur-one-step đúng cho mọi mô hình có một số chưa biết.

(a) Tìm các độ dốc $J$ cho mô hình $A\,g(t)$, trong đó $g$ đã biết và chỉ độ cao $A$ là tự do. Hãy chứng tỏ rằng từ giá trị đầu nào, một bước cũng đưa bạn về đến nhà.

(b) Tìm $J$ cho mô hình $1/(1+kt)$ của một phản ứng bậc hai.

(c) Ở $k = 0$, độ dốc của $\mathrm{e}^{-kt}$ và của $1/(1+kt)$ như nhau. Điều này nói gì về những lần đo ngắn?
:::

::: exercise exr:cur-three-false-valleys {level=2 kind=estimation}
Hãy nhìn @fig:cur-many-valleys và kết quả in ra trong @ex:cur-false-valleys.

(a) Lần đo được kéo dài gấp đôi, thành 40 giây. Bây giờ bạn đoán thung lũng giả gần nhất nằm ở đâu?

(b) Giá trị đầu phải gần 0,5 đến mức nào thì chắc chắn tìm được sóng, với 20 giây và với 40 giây? Hãy đưa ra một con số thô.

(c) Có người biết tần số với độ đúng ±10 phần trăm từ một cuốn sách cũ. Với lần đo nào trong hai lần thì chừng ấy là đủ?
:::

::: exercise exr:cur-how-many-points {level=2 kind=estimation}
Với một phân rã có mức cuối đã biết và 21 số đo đến $kt = 2$, sai số 1 phần trăm ở mỗi số đo cho $k$ đúng đến 1,0 phần trăm. Độ không đảm bảo của $k$ tăng tỉ lệ thuận với sai số của một số đo, và giảm theo căn bậc hai của số các số đo.

(a) Bạn cần bao nhiêu số đo để được 0,5 phần trăm?

(b) Thiết bị của bạn có sai số 3 phần trăm. Bạn cần bao nhiêu số đo để được 1 phần trăm?

(c) Một đầu thu ghi 10 000 số đo trong một lần đo, và chương trình in ra ± 0,05 phần trăm. Hãy nêu một lí do để không tin con số ấy.
:::

::: exercise exr:cur-known-or-free-end {level=2 kind=data}
Lần đo 26 của Daniels và Johnston được khớp lại, với mức cuối tự do, và lần nào cũng chỉ dùng một phần các số đo [@daniels1921].

| số đo đã dùng | thời điểm cuối | $k$ tính bằng 1/phút | mức cuối tính bằng mmHg |
| -- | --: | --: | --: |
| 4 số đầu | 6 phút | 0,067 ± 0,005 | 414 ± 24 |
| 8 số đầu | 10 phút | 0,088 ± 0,003 | 341 ± 6 |
| 12 số đầu | 18 phút | 0,0930 ± 0,0009 | 329,1 ± 1,4 |
| cả 16 số | 38 phút | 0,0923 ± 0,0003 | 330,2 ± 0,3 |

(a) Bài báo có mức cuối 331,3 mmHg. Những hàng nào hợp với số ấy trong phạm vi hai lần dấu ± của mình?

(b) Ở hàng đầu, $k$ quá nhỏ và mức cuối quá lớn. Vì sao hai cái sai đi cùng nhau?

(c) Khi giữ mức cuối ở 331,3 mmHg, tám số đo đầu cho $k = 0{,}0922 \pm 0{,}0003$. Biết trước mức cuối đáng giá bao nhiêu?

(d) Ở phút thứ 6, phản ứng đã đi được đến đâu? Hãy so với @ex:cur-how-long.
:::

::: figure fig:cur-problem-free-end {fig=f5-05-problem-free-end width=1}
Dùng cho @exr:cur-known-or-free-end. Ba đường cong có mức cuối tự do, khớp với 4 số đo đầu, 8 số đo đầu và cả 16 số đo. Dữ liệu: Daniels và Johnston 1921 [@daniels1921].
:::

::: exercise exr:cur-bag-with-a-die {level=2 kind=computation}
Hãy lấy năm lần đo ở @sec:cur-names-in-a-bag, với $V$ = 0,582; 0,497; 0,528; 0,522 và 0,583. Một con xúc xắc cho những lần gieo sau đây, và mỗi lần ra 6 thì đã bỏ đi:

2 5 2 4 4 · 1 3 3 5 1 · 4 2 2 3 4 · 5 5 1 3 2 · 3 4 1 4 2 · 1 1 5 2 5

(a) Tính trung bình của $V$ cho từng túi trong sáu túi.

(b) Tính độ lệch chuẩn của sáu trung bình ấy.

(c) Độ lệch chuẩn của năm giá trị là 0,038. F3 cho $0{,}038/\sqrt5$ làm độ không đảm bảo của trung bình của chúng. Hãy so sánh.

(d) Nếu thích, bạn hãy làm tiếp với con xúc xắc của mình. Có bao nhiêu túi khác nhau, nếu tính cả thứ tự rút?
:::

::: exercise exr:cur-units {level=2 kind=derivation}
Một áp suất tính bằng mmHg giảm theo thời gian tính bằng phút. Mô hình là $p_0\,\mathrm{e}^{-kt}$.

(a) Các độ lệch, $S$, các độ dốc cho $p_0$ và các độ dốc cho $k$ có đơn vị gì?

(b) Hãy chứng tỏ rằng cả hai bước đi, cho $p_0$ và cho $k$, đều nhận đúng đơn vị từ $\sum Jr/\sum J^2$.

(c) Có người đo áp suất bằng kPa. Trong những thứ này, cái nào thay đổi: $k$, dấu ± của $k$, $S$, $r^2$?

(d) Một chương trình dừng lại khi $S$ giảm ít hơn 0,0001. Vì sao đây là một quy tắc dở?
:::

## Xa hơn một bước

::: exercise exr:cur-weights {level=3 kind=derivation views=true}
Hãy dùng bốn điểm ở @sec:cur-one-number: 1,0; 0,6; 0,4; 0,2 sau 0, 1, 2, 3 phút. Mức đầu được giữ ở 1. Vì thế đường thẳng qua các logarit đi qua số không, và độ dốc của nó là $k = \sum t_i\ell_i/\sum t_i^2$ với $\ell_i = -\ln y_i$.

(a) Tính $k$ này. Đường cong đã cho 0,497.

(b) Hãy cho mỗi logarit trọng số $y_i^2$. Khi đó $k = \sum y_i^2 t_i \ell_i/\sum y_i^2 t_i^2$. Hãy tính lại.

(c) Ở $k = 0{,}5$, các logarit lệch khỏi đường thẳng của chúng 0; −0,011; 0,084; −0,109. Hãy nhân mỗi số với $y$ của nó, rồi so với các độ lệch của đường cong: 0; −0,007; 0,032; −0,023. Bạn thấy gì, và vì sao?

(d) Một đầu thu đếm từng chớp sáng. Ở đoạn nào của đường cong nó chỉ đếm được vài chớp? Hãy vẽ những gì đến đó trong một phút và trong phút sau. Trong hai tờ giấy, tờ nào coi trọng đoạn này quá mức?
:::

::: figure fig:cur-problem-log-weights {fig=f5-05-problem-log-weights width=1}
Dùng cho @exr:cur-weights. Cũng bốn điểm ấy trên hai loại giấy, với đường cong cho 0,497 và đường thẳng cho các logarit không có trọng số.
:::

::: exercise exr:cur-two-or-one {level=3 kind=data}
Sáu số đo của một tín hiệu tắt dần, mỗi số có sai số 0,005:

| $t$ tính bằng phút | 0 | 2 | 4 | 6 | 8 | 10 |
| -- | --: | --: | --: | --: | --: | --: |
| tín hiệu | 0,90 | 0,62 | 0,45 | 0,34 | 0,28 | 0,24 |

Một chương trình khớp $A\,\mathrm{e}^{-kt}$ và tìm được $A = 0{,}87$; $k = 0{,}150 \pm 0{,}011$; $r^2 = 0{,}985$. Các độ lệch là +0,027; −0,027; −0,029; −0,015; +0,017; +0,045. Rồi nó khớp $A\,\mathrm{e}^{-kt} + B$ và tìm được $A = 0{,}72$; $k = 0{,}245 \pm 0{,}003$; $B = 0{,}178 \pm 0{,}004$; $r^2 = 0{,}99995$. Độ lệch lớn nhất là 0,003.

(a) Các độ lệch của mô hình thứ nhất nói gì?

(b) Hai hằng số khác nhau 64 phần trăm. Trong hai dấu ±, dấu nào đã cảnh báo bạn?

(c) Tín hiệu có thể cũng là tổng của hai phân rã, không có mức cuối nào không? Bạn tìm ra điều đó thế nào bằng thêm một số đo, và bạn đo nó vào lúc nào?
:::

::: exercise exr:cur-stopped-at-once {level=3 kind=context}
Một đồng nghiệp cho bạn xem ba kết quả in ra, tất cả đều cho cùng 21 điểm của một phân rã.

- *A.* độ cao 1.0000, $k$ 300.0000, ± 1.9 × 10²⁶, số bước 0
- *B.* độ cao 0.9998, $k$ 1.0003 ± 0.0012, số bước 0
- *C.* sau 200 bước, cuộc đi vẫn còn xuống dốc; các số lúc này là [0.0021 −0.8]

(a) Với mỗi kết quả, hãy nói chuyện gì đã xảy ra. Kết quả nào không cần sửa gì?

(b) A và B đều không đi bước nào. Không có đồ thị, bạn phân biệt chúng thế nào?

(c) Hãy viết một dòng chữ mà chương trình có thể in ra để cảnh báo người dùng trong trường hợp A.
:::

::: exercise exr:cur-ten-readings {level=3 kind=estimation}
Bạn chỉ được lấy mười số đo của một phân rã, và bạn biết $k$ đúng đến khoảng 20 phần trăm. Mỗi số đo có sai số $u$, và tín hiệu kết thúc ở số không. Một chương trình đã tính độ không đảm bảo của $k$ cho bốn kế hoạch. Nó được ghi thành bội số của $u$ nhân $k$ chia cho độ cao.

| kế hoạch | độ cao đã biết | độ cao tự do |
| ------------------------------ | --: | --: |
| mười thời điểm giữa $kt$ = 0,1 và 0,5 | 1,42 | 3,36 |
| mười thời điểm giữa 0 và 4 | 1,34 | 1,60 |
| cả mười ở $kt = 1$ | 0,86 | không có đáp án |
| năm số ở 0 và năm số ở $kt = 1{,}28$ | 1,26 | 1,30 |

(a) Vì sao kế hoạch thứ ba không có đáp án khi độ cao tự do?

(b) Tìm thời điểm mà ở đó một số đo cho biết nhiều nhất về $k$, nếu độ cao đã biết. Dùng độ dốc $-t\,\mathrm{e}^{-kt}$.

(c) Kế hoạch thứ tư là kế hoạch tốt nhất khi độ cao tự do. Vì sao bạn vẫn không chọn nó cho một phản ứng mới?
:::

::: exercise exr:cur-tied-with-099 {level=3 kind=derivation}
Hai số $a$ và $b$ của một mô hình ràng buộc với nhau, với $\rho = 0{,}99$.

(a) Mỗi dấu ± lớn hơn bao nhiêu lần so với khi số kia đã biết? Hãy làm lại cho 0,95.

(b) Bạn lấy số các số đo cùng loại gấp bốn lần. Việc ấy có gỡ được ràng buộc không? Mỗi dấu ± thay đổi thế nào?

(c) Các độ dốc của hai số là hai danh sách $u$ và $v$, cả hai có độ dài 1. Hãy chứng tỏ rằng phần của $u$ còn lại sau khi lấy $v$ ra có độ dài $\sqrt{1-\rho^2}$, trong đó $\rho$ là tổng $\sum_i u_i v_i$, không kể dấu.

(d) Hãy nêu hai cách để thoát khỏi một ràng buộc. Với một trong hai cách, bạn không cần thêm số đo nào thuộc loại này.
:::

::: exercise exr:cur-three-faults {level=3 kind=data}
Trích một báo cáo bịa ra: "Chúng tôi theo dõi phẩm màu trong 6 phút với 700 số đo, và khớp $A\,\mathrm{e}^{-kt} + B$ bằng một chương trình. Lần đo chưa đến được mức cuối $B$. Chúng tôi tìm được $k = 0{,}041372 \pm 0{,}0002$ mỗi phút. Vì $r^2 = 0{,}9993$, phản ứng là bậc một."

(a) Hãy tìm ba chỗ sai, hoặc nhiều hơn.

(b) Cuối lần đo, $kt$ lớn bao nhiêu? Bảng cuối cùng của @ex:cur-how-long nói gì về chuyện đó?

(c) Hãy viết lại hai câu cuối để chúng nói đúng những gì dữ liệu gánh được. Bạn sẽ đề nghị làm thí nghiệm nào?
:::
