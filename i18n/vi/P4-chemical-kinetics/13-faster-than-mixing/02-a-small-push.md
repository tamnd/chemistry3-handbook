---
title: Một cú đẩy nhỏ
source: content/P4-chemical-kinetics/13-faster-than-mixing/02-a-small-push.md
source_hash: 9ed0a56d
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi phương pháp cho đến giờ đều bắt đầu với hai chất lỏng chưa gặp nhau. Rồi phải trộn chúng, mà trộn thì chậm. Vậy hãy bỏ việc ấy đi. *Hãy bắt đầu với một hỗn hợp đã phản ứng xong từ lâu.*

## Đang nghỉ, rồi không nghỉ nữa {#sec:jum-at-rest}

Ở trạng thái cân bằng, một hỗn hợp trông như đã chết, mà không phải thế. A và B gặp nhau rồi thành C, và cũng ngần ấy C rã ra (@def:far-equilibrium trong P2). Tính chung thì không có gì thay đổi. Bây giờ hãy thay đổi điều kiện một cách đột ngột, chỉ một chút: ấm hơn một tí, áp suất cao hơn một tí. Hai tốc độ thay đổi khác nhau. Các lượng cũ không còn khớp nữa, và có một *trạng thái nghỉ mới*, ở gần trạng thái cũ. Hỗn hợp tự nó đi về phía ấy.

::: figure fig:jum-push-and-watch {fig=p4-13-push-and-watch width=1}
Đang nghỉ, một cú đẩy, và một trạng thái nghỉ mới. Phản ứng bắt đầu ở mọi nơi cùng một lúc, vì mọi thứ đã được trộn sẵn. Không ai rót gì, và cú đẩy có thể nhanh như một chớp sáng. Hình vẽ minh hoạ.
:::

Trong @fig:jum-push-and-watch, không bàn tay nào phải nhanh hơn phản ứng. Cái phải nhanh là *cú đẩy*, mà cú đẩy thì có thể là một tia lửa điện. Manfred Eigen đã làm như thế ở Göttingen trong những năm 1950. Các phương pháp của ông mang tên *hồi phục*, nghĩa là trở về trạng thái nghỉ. Trước đó đã lâu, các nhà vật lí dùng chữ này cho một sợi chỉ bị kéo căng rồi từ từ chùng xuống.

Một cuộc trở về như thế trông ra sao? Bạn có thể nghĩ rằng bậc của phản ứng sẽ quyết định. Hỗn hợp có một chất phản ứng đi xuống theo một kiểu, hỗn hợp có hai chất theo một kiểu khác. Ở xa trạng thái nghỉ thì đúng là vậy. Nhưng cú đẩy thì nhỏ, và một điều hay xảy ra.

## Gần trạng thái nghỉ, mọi đường cong đều giống nhau {#sec:jum-all-alike}

Gọi $x$ là khoảng cách đến trạng thái nghỉ mới. Tốc độ chung của phản ứng phụ thuộc vào $x$, và ở $x = 0$ nó bằng không, vì trạng thái nghỉ có nghĩa là thế. Vậy đường cong của nó đi qua điểm không ở đó. Bây giờ hãy nhìn một mẩu đường cong nhỏ đến mức bạn không thấy nó cong. Đó là một đường thẳng đi qua điểm không. Mà tốc độ tỉ lệ với khoảng cách thì cho một hàm mũ, bất kể phản ứng có bậc nào.

::: figure fig:jum-same-end-for-each-order {fig=p4-13-same-end-for-each-order width=1}
Ba phản ứng theo ba định luật khác nhau, trên trục logarit. Ở xa trạng thái nghỉ, mỗi phản ứng đi một đường riêng. Ở gần trạng thái nghỉ, cả ba là những đường thẳng có cùng độ dốc. Kết quả tính toán.
:::

@fig:jum-same-end-for-each-order cho thấy điều ấy với ba định luật. Ý này cũng giống như với một con lắc. Khi dao động nhỏ thì mọi dao động đều giống nhau, và chỉ còn lại một con số, là thời gian.

::: law law:jum-small-push (Một cú đẩy nhỏ) {lean="none: một đường cong gần điểm không được thay bằng tiếp tuyến của nó, với một điều kiện về độ lớn"}
Một phản ứng ở gần trạng thái nghỉ của nó, và $x$ là khoảng cách đến đó. Nếu $x$ nhỏ so với các lượng ở trạng thái nghỉ thì
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -\frac{x}{\tau}, \qquad x = x_0\,e^{-t/\tau}, $$ {#eq:jum-small-push}
với mọi bậc của phản ứng. Thời gian $\tau$ phụ thuộc vào các hằng số tốc độ và vào các lượng ở trạng thái nghỉ, và *không* phụ thuộc vào độ lớn của cú đẩy.
:::

::: definition def:jum-relaxation-time (Thời gian hồi phục) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thời gian hồi phục** $\tau$ là thời gian để một khoảng cách nhỏ đến trạng thái nghỉ giảm còn $1/e$ giá trị của nó, tức là còn 37 phần trăm.
:::

(Thời gian để khoảng cách giảm còn một nửa là $0{,}693\,\tau$, như với mọi hàm mũ. Chúng ta đã gặp chữ $\tau$ trước đây, cho một cảm biến chạy theo sau, ở @def:rat-late-sensor. Toán học ở hai nơi là một.)

## Hai hằng số trong một thời gian {#sec:jum-two-constants}

Bây giờ đến con số. Với $\ce{A + B <=> C}$ thì $\tau$ bằng bao nhiêu? Có ba dòng, và một trong ba dòng bỏ đi một số hạng. Hãy để ý tìm nó.

::: derivation der:jum-relaxation (Thời gian hồi phục của A + B ⇌ C) {lean="none: bỏ đi một bình phương nhỏ, và mục này kiểm tra bằng số xem nó phải nhỏ đến đâu"}
*Dòng 1. Đếm từ trạng thái nghỉ mới.* Viết $[\mathrm{A}]$, $[\mathrm{B}]$ và $[\mathrm{C}]$ cho các lượng ở trạng thái nghỉ mới. Sau cú đẩy còn thừa $x$ của A, nên cũng thừa $x$ của B, và thiếu $x$ của C. Tốc độ là
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -k_1([\mathrm{A}] + x)([\mathrm{B}] + x) + k_{-1}([\mathrm{C}] - x). $$

*Dòng 2. Nhân ra, rồi gom các số hạng cùng loại:*
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \underbrace{-k_1[\mathrm{A}][\mathrm{B}] + k_{-1}[\mathrm{C}]}_{\text{bằng không, vì đây là trạng thái nghỉ}} - \left(k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}\right)x - k_1x^2. $$ {#eq:jum-with-the-square}

*Dòng 3. Bỏ bình phương đi.* Khi $x$ bằng một phần trăm của các lượng thì $x^2$ là một phần trăm của một phần trăm. Còn lại là @eq:jum-small-push với
$$ \frac{1}{\tau} = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}. $$ {#eq:jum-relaxation}
:::

@fig:jum-from-square-to-line vẽ dòng 2 thành diện tích. Tích số là một hình chữ nhật. Thêm một chút A thì được một dải mảnh, thêm một chút B thì được một dải nữa, và cả hai cùng nhau cho một hình vuông tí hon ở góc. Hai dải là định luật. Hình vuông là thứ chúng ta bỏ đi.

::: figure fig:jum-from-square-to-line {fig=p4-13-from-square-to-line width=1}
Tích $([\mathrm{A}] + x)([\mathrm{B}] + x)$ vẽ thành diện tích. Hai dải tỉ lệ với $x$. Góc là $x^2$. Trong hình, $x$ là 15 phần trăm, và góc đã nhỏ rồi.
:::

::: law law:jum-relaxation (Hai hằng số từ một đường thẳng) {lean="none: suy ra từ phép dẫn der:jum-relaxation"}
Với $\ce{A + B <=> C}$ và một cú đẩy nhỏ,
$$ \frac{1}{\tau} = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}, $$
trong đó các nồng độ là nồng độ ở trạng thái nghỉ mới. Các hằng số $k_1$ và $k_{-1}$ là các hằng số *sau* cú đẩy, tức là ở nhiệt độ mới hoặc áp suất mới. Vậy $1/\tau$ vẽ theo $[\mathrm{A}] + [\mathrm{B}]$ là một đường thẳng. Độ dốc của nó là $k_1$, và nó bắt đầu ở $k_{-1}$.
:::

Cả hai chiều, thuận và nghịch, đều nằm trong một thời gian đo được. Lúc đầu nhiều người thấy điều này lạ. Nhưng cả hai cùng kéo về một phía: A nhiều hơn lúc nghỉ thì gặp nhau nhiều hơn, còn C ít hơn lúc nghỉ thì rã ra ít hơn. *Cả hai cùng giúp khép khoảng cách lại, nên các hằng số của chúng cộng vào nhau.* Bạn đã biết điều này từ @der:req-return trong F1, nơi một hỗn hợp $\ce{A <=> B}$ trở về với $k_1 + k_{-1}$.

::: figure fig:jum-relaxation-line {fig=p4-13-relaxation-line width=1}
$1/\tau$ theo tổng của A và B lúc nghỉ, cho ví dụ bên dưới. Độ dốc cho chiều thuận. Tung độ gốc cho chiều nghịch. Ba điểm này là tự đặt ra.
:::

::: example ex:jum-two-constants (Ba thời gian, hai hằng số)
Một cú đẩy vào $\ce{A + B <=> C}$ ở ba hỗn hợp cho ba thời gian. (Tự đặt ra.)

| $[\mathrm{A}] + [\mathrm{B}]$ lúc nghỉ, mmol/L | $\tau$, µs | $1/\tau$, 1/s |
| --- | --- | --- |
| 0,10 | 909 | 1100 |
| 0,30 | 769 | 1300 |
| 1,0 | 500 | 2000 |

*Độ dốc.* Từ điểm đầu đến điểm cuối: $(2000 - 1100)/(0{,}90 \times 10^{-3}) = \qty{1.0e6}{L/(mol.s)}$. Đó là $k_1$.

*Tung độ gốc.* $1100 - 1{,}0 \times 10^{6} \times 0{,}10 \times 10^{-3} = \qty{1000}{s^{-1}}$. Đó là $k_{-1}$.

*Một phép thử.* Điểm ở giữa phải là $1000 + 300 = 1300$. Đúng như vậy.

*Và một món quà.* Hai hằng số cùng nhau cho hằng số cân bằng, $K = k_1/k_{-1}$ = 1000 L/mol. Nếu ai đó đã đo $K$ từ các lượng lúc nghỉ thì hai con số phải khớp nhau. Nếu chúng không khớp thì cơ chế không phải là $\ce{A + B <=> C}$.
:::

Dòng cuối ấy đáng nhìn lại lần nữa. Một máy dòng dừng với nhiều B cũng có thể cho một đường thẳng kiểu này, nhưng nó phải trộn trước. Một cú đẩy thì không trộn gì. Vậy nó cho bạn cả hai hằng số, kể cả với những phản ứng đã xong trước khi bất kì bộ trộn nào làm xong việc, và còn cho thêm một phép thử.

Trong @fig:jum-push-the-mixture, bạn có thể thay đổi tổng và độ lớn của cú đẩy, rồi xem thời gian làm gì.

::: figure fig:jum-push-the-mixture {fig=p4-13-push-the-mixture width=1 interactive=push-the-mixture}
Khoảng cách đến trạng thái nghỉ sau một cú đẩy, cho ba hỗn hợp của ví dụ. Trong bản đọc trên máy, bạn chọn tổng của A và B và độ lớn của cú đẩy, rồi đọc $\tau$ từ đường cong và từ định luật.
:::

## Nhỏ là nhỏ đến đâu? {#sec:jum-how-small}

"Nhỏ" không phải là một con số. Hãy tìm lấy một con số. Ta chọn trường hợp khó, khi lượng A và lượng B đều bằng hằng số phân li.

::: example ex:jum-how-small (Sai số của hàm mũ)
Cho $[\mathrm{A}] = [\mathrm{B}] = K_\mathrm{d} = k_{-1}/k_1$ lúc nghỉ. Khi ấy @eq:jum-relaxation cho $1/\tau = 3k_1K_\mathrm{d}$. Sau một cú đẩy bằng $p$ phần trăm của [A], ta đi theo @eq:jum-with-the-square kể cả bình phương, và hỏi còn lại bao nhiêu ở $t = \tau$. Hàm mũ nói 0,368.

| Cú đẩy, phần trăm của [A] | 1 | 5 | 10 | 30 |
| --- | --- | --- | --- | --- |
| Còn lại ở $t = \tau$ | 0,367 | 0,364 | 0,360 | 0,346 |

*Điều này nói gì.* Ngay cả một cú đẩy 10 phần trăm cũng chỉ gây sai số 2 phần trăm, và ít dụng cụ nào thấy được. Cú đẩy 30 phần trăm gây sai số 6 phần trăm. Đường cong thật *nhanh hơn* một chút, vì A thừa và B thừa giúp nhau gặp nhau. Khi đẩy theo chiều ngược lại, nó chậm hơn một chút: còn 0,393 sau một cú đẩy −30 phần trăm.
:::

::: figure fig:jum-how-small-is-small {fig=p4-13-how-small-is-small width=1}
Phần còn lại ở $t = \tau$ theo độ lớn của cú đẩy. Nét liền: có bình phương. Nét đứt: hàm mũ, 0,368. Hai đường gặp nhau ở chỗ cú đẩy nhỏ. Kết quả tính toán.
:::

Một cú nhảy nhiệt độ vài độ làm hầu hết các cân bằng dời đi vài phần trăm. Vậy điều kiện của @law:jum-small-push không khó đạt. Cái khó nằm ở chỗ khác: cú đẩy nhỏ cho tín hiệu nhỏ, còn nhiễu thì không nhỏ đi. Tay nghề của các phương pháp này là nhìn ra một thay đổi một phần trăm trong vài phần triệu của một giây.

::: check chk:a-small-push
1. Một hỗn hợp $\ce{A <=> B}$ ở trạng thái nghỉ nhận một cú đẩy. $k_1$ = 30 và $k_{-1}$ = 70 mỗi giây. $\tau$ bằng bao nhiêu?
2. Bạn đẩy mạnh gấp đôi. Điều gì xảy ra với $\tau$, và điều gì xảy ra với tín hiệu?
3. Hãy đọc $k_1$ và $k_{-1}$ từ đường thẳng trong @fig:jum-check-relaxation-line. $K$ bằng bao nhiêu?
4. Vì sao trong định luật phải là trạng thái nghỉ *mới* chứ không phải trạng thái cũ? Khi nào thì hầu như không quan trọng?
:::

::: figure fig:jum-check-relaxation-line {fig=p4-13-check-relaxation-line width=0.8}
Cho câu 3 của phần tự kiểm tra. Các điểm tự đặt ra cho $\ce{A + B <=> C}$.
:::
