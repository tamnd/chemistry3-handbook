---
title: Hai nhóm
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/04-two-groups.md
source_hash: de1120bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phương pháp, hai mẻ hay hai nguồn ít khi phân tán như nhau. Có cái cân cũ hơn. Có thứ khí khó điều chế hơn. Một phép thử cho công việc thật phải sống được với điều đó, và nó làm thế bằng cách đổi ở một chỗ: số bậc tự do. Giá trị $t$ vẫn như cũ.

::: definition def:two-t-test (Phép thử t) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
Một **phép thử t** chia chênh lệch giữa các trung bình cho độ không đảm bảo của chính nó, rồi đọc từ đường cong Student xem độ phân tán có hay tạo ra một tỉ số lớn ít nhất bằng thế không.
:::

## Từng bước một {#sec:two-step-by-step}

Với hai nhóm có độ phân tán riêng, số bậc tự do là
$$ \nu = \frac{\left(u_1^2 + u_2^2\right)^2}{\dfrac{u_1^4}{N_1 - 1} + \dfrac{u_2^4}{N_2 - 1}}, \qquad u_1 = \frac{s_1}{\sqrt{N_1}}, \quad u_2 = \frac{s_2}{\sqrt{N_2}}. $$ {#eq:two-welch}
Công thức này mang tên Welch và Satterthwaite. Chúng tôi lấy nó từ sổ tay của NIST và không dẫn ra ở đây [@nistttest]. Nhưng bạn có thể thấy nó làm gì. Nếu hai nhóm có cùng $N$ và cùng $s$, nó cho $N_1 + N_2 - 2$ như trước. Nếu mọi điều chưa chắc đều đến từ một nhóm, nó cho $N - 1$ của nhóm ấy. Nó không bao giờ thấp hơn $N - 1$ nhỏ hơn trong hai nhóm, và không bao giờ cao hơn $N_1 + N_2 - 2$.

::: example ex:two-globe-test (Phép thử cho quả cầu)
Hai thứ nitơ có nặng như nhau không? Hãy dùng bảng của @ex:two-rayleigh, và giữ mọi chữ số đến cuối (@fig:two-test-by-steps).

1. Độ không đảm bảo của các trung bình: $u_1 = 0{,}488$ mg cho hợp chất và $u_2 = 0{,}054$ mg cho không khí.
2. Chênh lệch là 10,64 mg.
3. Độ không đảm bảo của nó là $u = \sqrt{0{,}488^2 + 0{,}054^2} = 0{,}491$ mg.
4. Tỉ số là $t = 10{,}64/0{,}491 = 21{,}7$.
5. Số bậc tự do:
$$ \nu = \frac{(\qty{0.488}{}^2 + \qty{0.054}{}^2)^2}{\qty{0.488}{}^4/7 + \qty{0.054}{}^4/6} = \qty{7.2}{}. $$
6. Ở hàng cho 7, bảng kết thúc ở 4,79 với $P = 0{,}002$. Vậy $P$ nhỏ hơn 0,002 rất nhiều.

Gộp cả hai nhóm thì có 13 khoảng cách tự do. Phép thử chỉ dùng 7 trong số đó, vì gần như mọi điều chưa chắc nằm ở tám lần nạp từ hợp chất.
:::

Khi $\nu$ không phải là số nguyên, hãy lấy hàng nhỏ hơn kế tiếp. Làm thế thì phép thử cẩn thận hơn mức cần thiết một chút.

::: figure fig:two-test-by-steps {fig=f3-08-test-by-steps width=0.95}
Phép thử như một dòng chảy của các con số, cho quả cầu. Những gì bạn đưa vào nằm ở trên, và mỗi ô chỉ cần các ô có mũi tên chỉ vào nó.
:::

## Một khoảng cho chênh lệch {#sec:two-range-of-the-gap}

Khả năng $P$ trả lời một câu hỏi khá nghèo: có thể là không có gì chăng? Thường thì bạn muốn biết chênh lệch lớn bao nhiêu hơn. Chương 7 đã cho một khoảng cho một trung bình, và cách làm ấy cũng dùng được cho một chênh lệch:
$$ \bar{x}_2 - \bar{x}_1 \pm t_{95}\,u, $$ {#eq:two-range}
với $t_{95}$ lấy từ cột $P = 0{,}05$. Với quả cầu, đó là $10{,}64 \pm 2{,}36 \cdot 0{,}491$, hay $10{,}6 \pm 1{,}2$ mg ở mức 95 phần trăm. Chênh lệch thật nằm giữa 9,5 và 11,8 mg, trừ khi đây là một trong 5 trên 100 trường hợp.

::: example ex:two-air-of-two-years (Không khí của hai năm)
Mùa hè năm 1892, Rayleigh đã cân năm lần nạp khác với nitơ từ không khí. Đó là loạt cũ hơn mà ta đã nhắc ở đầu chương. Năm lần ấy có trung bình 2,31025 g và $s = 0{,}08$ mg. Các lần của mùa đông năm 1893 nhẹ hơn 0,14 mg. Không khí đã đổi, hay công việc đã đổi?

1. $u_1 = 0{,}083/\sqrt{5} = 0{,}037$ mg, và $u_2 = 0{,}054$ mg như trước. Gộp lại, $u = 0{,}065$ mg.
2. $t = -0{,}139/0{,}065 = -2{,}1$.
3. @eq:two-welch cho $\nu = 9{,}7$, vậy ta dùng hàng cho 9. Ở đó 2,1 nằm giữa 1,83 và 2,26, và $P$ nằm giữa 0,10 và 0,05. Máy tính cho 0,06.
4. Khoảng là $-0{,}139 \pm 2{,}26 \cdot 0{,}065$, tức từ $-0{,}29$ đến $+0{,}01$ mg.

Số không nằm trong khoảng, gần một đầu của nó. Các lần cân của hai năm có thể khớp nhau, hoặc có thể khác nhau đến 0,3 mg. Nếu khác nhau thì phép thử không nói được vì sao. Năm 1892, đồng nóng lấy oxygen ra khỏi không khí, còn sau đó là sắt nóng hoặc một hợp chất của sắt. Vậy công việc cũng đã đổi. Dù là gì đi nữa, nó nhỏ so với 10,6 mg mà ta muốn giải thích.
:::

@fig:two-two-ranges đặt cả hai khoảng lên cùng một trục. Hãy so bước 3 với bước 4. $P$ lớn hơn 0,05, và số không nằm trong khoảng. Đó không phải là tình cờ, vì cả hai dùng cùng $u$ và cùng $t_{95}$. Khoảng cho bạn biết mọi điều phép thử cho biết, và nó còn cho biết chênh lệch có thể lớn đến đâu.

::: figure fig:two-two-ranges {fig=f3-08-two-ranges width=0.95}
Hai chênh lệch với khoảng của chúng ở mức 95 phần trăm. Trên: không khí so với hợp chất. Dưới: không khí của mùa đông 1893 so với không khí của mùa hè 1892. Thanh ở dưới không dài hơn chấm của nó bao nhiêu. Dữ liệu: [@rayleigh1894].
:::

## Đừng trộn các độ phân tán {#sec:two-do-not-mix}

Nhiều cuốn sách dạy một cách làm khác trước. Cách ấy dồn độ phân tán của cả hai nhóm vào một $s$,
$$ s_\mathrm{p}^2 = \frac{(N_1 - 1)\,s_1^2 + (N_2 - 1)\,s_2^2}{N_1 + N_2 - 2}, $$ {#eq:two-pooled}
rồi dùng $u = s_\mathrm{p}\sqrt{1/N_1 + 1/N_2}$ với $\nu = N_1 + N_2 - 2$. Nếu hai độ phân tán thật sự bằng nhau thì cách này đúng, và nó tận dụng được mọi số đọc. Chỗ nguy hiểm nằm ở chữ "nếu".

Giả sử một phương pháp mới đã được thử bốn lần và phân tán rộng, còn phương pháp cũ có mười hai số đọc tốt (@fig:two-unequal-scatter). Khi đó $s$ chung do mười hai số kia quyết định. Nó làm cho trung bình của phương pháp mới có vẻ được biết rõ hơn thực tế nhiều.

::: figure fig:two-unequal-scatter {fig=f3-08-unequal-scatter width=0.9}
Bốn số đọc có độ phân tán lớn và mười hai số đọc có độ phân tán nhỏ, mô phỏng từ cùng một giá trị thật. Các thanh là một độ không đảm bảo đo chuẩn của chênh lệch: tính từ hai độ phân tán riêng, và tính từ một $s$ chung.
:::

Tệ đến mức nào? Chúng tôi cho máy tính rút ra những nhóm như thế 20 000 lần, luôn từ cùng một giá trị thật. Một phép thử tốt với giới hạn 5 phần trăm phải kêu "khác nhau" trong 5 trên 100 trường hợp. Câu trả lời có trong @fig:two-one-s-for-all. Với một $s$ chung, nó kêu 32 lần trên 100 khi độ phân tán của nhóm nhỏ gấp mười lần nhóm lớn. Trong trường hợp ngược lại, khi nhóm lớn có độ phân tán lớn, nó hầu như không bao giờ kêu, nên nó sẽ bỏ sót một chênh lệch thật. Phép thử với hai độ phân tán lần nào cũng ở gần 5.

::: figure fig:two-one-s-for-all {fig=f3-08-one-s-for-all width=0.95}
Số lần báo động nhầm trong 100 lần so sánh bốn số đọc với mười hai số đọc, khi không có khác biệt thật. Các con số bên trái so độ phân tán của nhóm bốn với độ phân tán của nhóm mười hai. Mô phỏng.
:::

Vậy lần nào cũng hãy dùng phép thử với hai độ phân tán. Nếu rốt cuộc chúng bằng nhau, bạn mất rất ít. Trong bảng tính, đó là kiểu 3 của hàm `T.TEST`, còn $s$ chung là kiểu 2.

## Có một độ phân tán lớn hơn chăng? {#sec:two-is-one-scatter-larger}

Đôi khi chính độ phân tán là câu hỏi. Cân mới có ổn định hơn cân cũ không? Các lần nạp từ hợp chất phân tán nhiều hơn, đó có phải là tình cờ không? Để trả lời, bạn so các bình phương của hai độ lệch chuẩn. Tỉ số của chúng mang chữ $F$,
$$ F = \frac{s_1^2}{s_2^2}, $$ {#eq:two-f}
với số lớn hơn ở trên. Nếu độ phân tán thật bằng nhau thì $F$ ở gần 1, và có những bảng cho biết may rủi có thể đưa nó cách 1 bao xa. Một bảng như thế cần hai con số, là số bậc tự do ở trên và ở dưới.

Với quả cầu, $F = 93$ với 7 ở trên và 6 ở dưới (@fig:two-squares-of-scatter). Bảng của NIST cho 8,26 là giới hạn mà may rủi vượt qua trong 1 trên 100 trường hợp [@nistftable], và chương trình của chúng tôi cũng tìm được 8,26. Con số này dành cho người đã chọn nhóm ở trên từ trước số đọc đầu tiên. Nếu bạn nhìn trước rồi mới đặt số lớn hơn lên trên, hãy nhân đôi khả năng ấy. Với tỉ số 93 thì nó vẫn chỉ là 1 trên 47 000. Vậy độ phân tán lớn hơn của các hợp chất không phải là chuyện tình cờ của mười lăm lần nạp này.

::: figure fig:two-squares-of-scatter {fig=f3-08-squares-of-scatter width=0.8}
Bình phương của hai độ lệch chuẩn, vẽ thành diện tích. Tỉ số của hai diện tích là $F$. Hình vuông nét gạch lớn gấp 8,26 lần hình nhỏ, là giới hạn cho 1 trên 100 trường hợp. Dữ liệu: [@rayleigh1894].
:::

Đừng dùng $F$ để chọn giữa hai cách tính chênh lệch. Phép thử với hai độ phân tán đúng trong cả hai trường hợp, nên chẳng có gì phải chọn.

::: check chk:two-groups
1. Phương pháp A cho 5,12; 5,18; 5,15 và 5,11 g/L, còn phương pháp B cho 5,22; 5,25; 5,19 và 5,26 g/L. Hãy tìm chênh lệch, $u$ của nó và $t$. Dùng $\nu = 6$ để tìm các giới hạn của $P$.
2. Hãy cho khoảng của chênh lệch ấy ở mức 95 phần trăm.
3. Chín số đọc có $u_1 = 0{,}50$ mg, và ba mươi số đọc khác có $u_2 = 0{,}01$ mg. Hãy đoán $\nu$ mà không tính.
4. Khoảng của một chênh lệch đi từ 0,2 đến 1,4 mg ở mức 95 phần trăm. $P$ lớn hơn hay nhỏ hơn 0,05?
:::

Đến đây, một số đọc của nhóm này không có bạn cặp nào ở nhóm kia. Trong nghiên cứu về thuốc ngủ, bệnh nhân nào cũng có mặt trong cả hai danh sách. Ta có nên dùng điều đó không?
