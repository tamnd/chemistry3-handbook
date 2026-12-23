---
title: Một khoảng cách tiêu biểu
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/02-a-typical-distance.md
source_hash: f8ead144
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với một trường hợp nhỏ, để bạn tính hết bằng tay. Vòng thứ nhất ở các điểm 1 đến 5 của khúc 5 cho 0,069; 0,071; 0,068; 0,071 và 0,066 phần trăm. Trong mục này ta gọi chúng là năm kết quả đầu của khúc 5. Tổng của chúng là 0,345, nên trung bình là 0,069 phần trăm. Ta viết $x_1, x_2, \dots, x_N$ cho $N$ số đọc và $\bar{x}$ cho trung bình của chúng:
$$ \bar{x} = \frac{x_1 + x_2 + \dots + x_N}{N}. $$ {#eq:sca-mean}
Nhiều sách viết $n$ cho số lần đọc. Trong hoá học, $n$ là lượng chất, nên sách này dùng $N$.

## Trung bình là điểm thăng bằng {#sec:sca-balance-point}

Đặt năm quả cân bằng nhau lên một cây thước nhẹ, mỗi quả ở một số đọc. Phải kê thước ở đâu thì nó không nghiêng? Ở trung bình, như trong @fig:sca-balance-point. Quả cân ở xa kéo mạnh hơn quả cân ở gần, và tại trung bình thì lực kéo sang trái và sang phải bằng nhau.

::: figure fig:sca-balance-point {fig=f3-03-balance-point width=1 interactive=balance-point}
Trung bình là điểm thăng bằng. Trên: năm kết quả đầu của khúc 5 [@youden1984, Table 6]. Dưới: giả sử một số 0,071 bị đọc nhầm thành 0,081. Trung bình dời đi một phần năm của 0,010, tới 0,071 phần trăm. Các số tính bằng phần trăm.
:::

Cây thước dưới cho thấy một số đọc làm được đến đâu. Trong năm số đọc, một số dời đi 0,010 phần trăm thì trung bình dời đi một phần năm của chừng ấy. Với 100 số đọc thì là một phần trăm của nó. Kết quả lẻ loi 0,082 của thanh kim loại cách trung bình của các kết quả khác 0,014 phần trăm, và nó chỉ nâng trung bình của cả 100 lên 0,00014 phần trăm.

## Khoảng cách có dấu thì không giúp được gì {#sec:sca-distances}

Bây giờ đến bề rộng. Một số đọc cách trung bình bao xa? Với năm số này, các khoảng cách là 0; $+0{,}002$; $-0{,}001$; $+0{,}002$ và $-0{,}003$ phần trăm, như trong @fig:sca-distances. Bạn có thể lấy trung bình của chúng và gọi đó là khoảng cách tiêu biểu. Thử xem: tổng bằng không.

::: figure fig:sca-distances {fig=f3-03-distances width=0.8}
Năm kết quả của khúc 5 và khoảng cách từ chúng đến trung bình, tính bằng phần trăm. Các mũi tên sang phải dài 2 và 2, các mũi tên sang trái dài 1 và 3, tính bằng phần nghìn. Số liệu: [@youden1984, Table 6].
:::

Đó không phải là chuyện tình cờ của năm số này. Điểm thăng bằng có nghĩa đúng như vậy: với danh sách số nào thì tổng các khoảng cách cũng là
$$ \sum_{i=1}^{N} (x_i - \bar{x}) = \sum_{i=1}^{N} x_i - N\,\bar{x} = 0. $$ {#eq:sca-sum-of-distances}
Phải bỏ dấu đi. Bạn có thể bỏ thẳng dấu, và khi đó khoảng cách trung bình của năm số là 0,0016 phần trăm. Đó là một cách đo bề rộng chấp nhận được, và có người dùng nó. Các nhà hoá học đi đường khác. Họ bình phương từng khoảng cách, làm thế dấu cũng mất, rồi lấy trung bình của các bình phương, và cuối cùng rút căn. Sao phải đi vòng? Vì khi các độ phân tán gặp nhau thì bình phương cộng được với nhau, còn khoảng cách thường thì không. Hai mục nữa, điều này sẽ cho ta biết phải đo bao nhiêu lần. Còn bây giờ, hãy tạm tin vào các bình phương và xem chúng dẫn đến đâu.

@fig:sca-squares-of-distances vẽ con đường vòng ấy. Hãy đếm bằng phần nghìn của một phần trăm, để các con số nhỏ gọn. Các diện tích là 0, 4, 1, 4 và 9, cộng lại là 18. Chia đều chúng ra, rồi tìm hình vuông có diện tích trung bình. Cạnh của nó lại là một khoảng cách: 2,12 phần nghìn của một phần trăm.

::: figure fig:sca-squares-of-distances {fig=f3-03-squares-of-distances width=1}
Từ bình phương trở về khoảng cách. Cạnh của mỗi hình vuông là khoảng cách từ một kết quả đến trung bình, tính bằng phần nghìn của một phần trăm. Năm diện tích cộng lại là 18. Hình vuông cuối có một phần tư của số ấy, và cạnh của nó là độ lệch chuẩn $s$.
:::

Nhưng hãy nhìn lại hình. Có năm kết quả, mà 18 lại chia cho 4. Nhầm chăng? Đó là cố ý, và lí do sẽ đến ngay sau đây. Trước hết là định nghĩa.

::: definition def:sca-standard-deviation (Độ lệch chuẩn) {lean="none: một định nghĩa, không có gì để chứng minh"}
Lấy $N$ số đọc cùng loại, ít nhất là hai, có trung bình $\bar{x}$. **Độ lệch chuẩn** của chúng là
$$ s = \sqrt{\frac{\sum_{i=1}^{N} (x_i - \bar{x})^2}{N - 1}}. $$ {#eq:sca-standard-deviation}
Đơn vị của nó là đơn vị của số đọc. Nó cho biết thêm một số đọc cùng loại sẽ nằm cách trung bình bao xa, tính theo khoảng cách tiêu biểu.
:::

Con số dưới dấu căn, $s^2$, gọi là [phương sai]{.idx}. Định nghĩa này là định nghĩa trong bản hướng dẫn về độ không đảm bảo đo mà các phòng thí nghiệm dùng chung [@jcgm2008, clause 4.2.2].

::: example ex:sca-five-by-hand (Tính tay năm kết quả)
Năm kết quả đầu của khúc 5 phân tán rộng bao nhiêu?

Trung bình là
$$ \bar{x} = \frac{\qty{0.069}{%} + \qty{0.071}{%} + \qty{0.068}{%} + \qty{0.071}{%} + \qty{0.066}{%}}{5} = \qty{0.0690}{%}. $$
Bình phương của các khoảng cách là 0, 4, 1, 4 và 9, theo đơn vị $(0{,}001\ \%)^2$, và tổng của chúng là 18. Vậy
$$ s = \sqrt{\frac{18}{4}} \times \qty{0.001}{%} = \qty{0.00212}{%}. $$
Có hợp lí không? Năm khoảng cách là 0, 1, 2, 2 và 3 phần nghìn. Khoảng cách tiêu biểu 2,1 không phải là nhỏ nhất, cũng không phải là lớn nhất. Nếu $s$ của bạn lớn hơn khoảng cách lớn nhất, hãy tính lại. Với năm số đọc, nó không bao giờ lớn hơn quá 1,12 lần, và với hai số đọc là 1,41 lần.
:::

## Vì sao chia cho số ít hơn một {#sec:sca-one-less}

Muốn có trung bình của năm bình phương thì chia cho năm. Vậy sao lại là bốn? Lí do là ta không biết trung bình thật. Ta chỉ có trung bình của mẫu mình đang giữ, và nó nằm hơi quá gần các số đọc của chính nó.

@fig:sca-sample-mean-is-too-near cho thấy điều đó với năm kết quả. Hãy đo khoảng cách không phải từ 0,069 mà từ một giá trị $a$ khác, rồi cộng các bình phương. Tổng nhỏ nhất khi $a$ là trung bình của năm số. Với mọi giá trị khác, tổng lớn hơn. Phỏng đoán tốt nhất về giá trị thật mà ta có là trung bình của cả 100 kết quả, 0,0678 phần trăm. Tính từ đó thì tổng là 25,7 chứ không phải 18.

::: figure fig:sca-sample-mean-is-too-near {fig=f3-03-sample-mean-is-too-near width=0.8}
Mẫu nào cũng nằm gần trung bình của chính nó nhất. Đường cong là tổng của năm khoảng cách bình phương tính từ một giá trị $a$, theo đơn vị $(0{,}001\ \%)^2$. Các chấm là năm kết quả. Số liệu: [@youden1984, Table 6].
:::

Vậy tổng các bình phương quanh trung bình của chính mẫu thì tính trung bình là quá nhỏ. Chia cho một số nhỏ hơn sẽ bù lại. Nhưng $N - 1$ có bù đúng mức không? Muốn thử, ta cần một trường hợp đã biết câu trả lời đúng. Vậy hãy dựng một thế giới nhỏ đến mức ta viết ra hết mọi điều có thể xảy ra.

::: derivation der:sca-n-minus-one (Một thế giới có hai giá trị)
Trong thế giới này mỗi số đọc là 0 hoặc 1, và hai khả năng ấy bằng nhau. Trung bình thật là $\frac{1}{2}$. Số đọc nào cũng cách nó $\frac{1}{2}$, nên trung bình thật của bình phương khoảng cách là $\frac{1}{4}$. Bây giờ hãy lấy những mẫu có hai số đọc, và quên đi rằng bạn biết sự thật. @fig:sca-two-value-world cho thấy tất cả.

1. Có bốn mẫu, 00, 01, 10 và 11, và chúng có khả năng như nhau.
2. Trung bình riêng của chúng là 0, $\frac{1}{2}$, $\frac{1}{2}$ và 1.
3. Ở 00 và 11, cả hai số đọc nằm ngay tại trung bình của mình, nên tổng các bình phương là 0. Ở 01 và 10, mỗi số đọc cách $\frac{1}{2}$, nên tổng là $\frac{1}{4} + \frac{1}{4} = \frac{1}{2}$.
4. Chia mỗi tổng cho $N = 2$, rồi lấy trung bình của bốn mẫu: $\frac{1}{4}\left(0 + \frac{1}{4} + \frac{1}{4} + 0\right) = \frac{1}{8}$. Đó là một nửa của giá trị thật $\frac{1}{4}$.
5. Thay vào đó, hãy chia cho $N - 1 = 1$: $\frac{1}{4}\left(0 + \frac{1}{2} + \frac{1}{2} + 0\right) = \frac{1}{4}$. Lần này thì đúng.
:::

::: lean der:sca-n-minus-one
**Máy tính đã kiểm tra điều này.** Lean kiểm tra nhiều hơn thế giới nhỏ này. Hãy lấy từ hai số đọc trở lên, tất cả có cùng trung bình thật và cùng độ lệch chuẩn $\sigma$, và không hai số nào phụ thuộc nhau. Khi đó tổng các bình phương chia cho $N - 1$ thì tính trung bình là $\sigma^2$. Độ phân tán có hình dáng thế nào cũng vậy. Lean không thể thấy các số đọc của riêng bạn có phụ thuộc nhau hay không.
:::

::: figure fig:sca-two-value-world {fig=f3-03-two-value-world width=1}
Cả bốn mẫu hai số đọc trong thế giới của 0 và 1. Trung bình thật của bình phương là một phần tư. Tính trung bình thì chỉ cột cuối tìm ra nó.
:::

Hãy nhìn mẫu 00. Nó nói rằng chẳng có gì phân tán, và trong thế giới này cứ bốn lần thì nó xuất hiện một lần. Một mẫu nhỏ đơn lẻ có thể sai rất xa, dù bạn chia cho số nào. Lời hứa của $N - 1$ chỉ đúng khi tính trung bình trên nhiều mẫu, và đúng cho $s^2$.

Một thế giới nhỏ là một ví dụ, không phải là chứng minh. Kết quả đúng với mọi số $N$ và mọi kiểu phân tán, miễn là số đọc này không biết gì về số đọc kia. Một bài tập ở cuối chương làm lại điều này trong thế giới lớn hơn một bậc. Ý của chứng minh tổng quát thì ngắn. $N$ khoảng cách cộng lại bằng không, theo @eq:sca-sum-of-distances. Khi biết $N - 1$ khoảng cách thì bạn biết luôn khoảng cách cuối (@fig:sca-last-distance). Vậy chỉ có $N - 1$ khoảng cách mang lại điều mới, còn một số đọc đã tiêu vào việc tìm trung bình.

::: figure fig:sca-last-distance {fig=f3-03-last-distance width=0.8}
Năm khoảng cách của @fig:sca-distances, nối đuôi nhau. Bốn khoảng cách đầu muốn thế nào cũng được. Khoảng cách thứ năm phải khép con đường về lại số không. Số liệu: [@youden1984, Table 6].
:::

Điều này cũng cho biết ta học được gì từ một số đọc duy nhất. Với $N = 1$, công thức đòi lấy 0 chia cho 0, và không cho câu trả lời nào. Một số đọc không cho bạn biết gì về độ phân tán của chính nó.

Bảng tính có cả hai kiểu. Trong LibreOffice Calc và trong Excel, `STDEV.S` chia cho $N - 1$, còn `STDEV.P` chia cho $N$. Với các số đọc, hãy dùng `STDEV.S`. Và hãy phân biệt hai thứ: $s$ là cái bạn tính từ mẫu của mình. Giá trị mà vô số lần đọc sẽ cho thì nhiều sách viết bằng một chữ riêng, $\sigma$, và không ai từng thấy nó.

## Cả một trăm {#sec:sca-all-one-hundred}

::: example ex:sca-magnesium (Độ phân tán của thanh kim loại)
Không ai cộng 100 bình phương bằng tay. Với 100 kết quả của thanh kim loại, bảng tính cho tổng các kết quả là \qty{6.776}{%} và tổng các khoảng cách bình phương là 912,24 theo đơn vị $(0{,}001\ \%)^2$. Vậy
$$ \bar{x} = \frac{\qty{6.776}{%}}{100} = \qty{0.06776}{%}, \qquad s = \sqrt{\frac{\qty{912.24}{}}{99}} \times \qty{0.001}{%} = \qty{0.00304}{%}. $$
Con số 0,003 cho bạn biết gì? Hãy đi một $s$ về mỗi phía của trung bình: từ 0,0647 đến 0,0708 phần trăm. Các kết quả từ 0,065 đến 0,070 nằm trong đó, và có 74 kết quả như thế. Đi hai $s$ về mỗi phía, từ 0,0617 đến 0,0738 phần trăm, thì 97 kết quả nằm trong đó. Nằm ngoài chỉ còn 0,075; 0,076 và 0,082.
:::

Khoảng ba phần tư nằm trong một $s$ và gần như tất cả nằm trong hai $s$: ở đây "khoảng cách tiêu biểu" có nghĩa như thế. Nó không phải là khoảng cách lớn nhất. Một số đọc cách trung bình một $s$ rưỡi thì không có gì lạ. @fig:sca-three-views đặt một kết quả trở lại vào đám đông của nó.

::: figure fig:sca-three-views {fig=f3-03-three-views-scatter width=1}
Một kết quả nhìn theo ba cách. (a) Một điểm trên kim loại và con số mà phép phân tích cho. (b) Đám đông của 100 kết quả; mỗi chấm là một số đọc, không phải là một hạt. (c) Kết quả, trung bình và độ lệch chuẩn viết bằng số và vẽ thành một đường. Chấm nâu đỏ là cùng một kết quả trong cả ba hình. Miếng kim loại là hình vẽ.
:::

Năm kết quả có $s = 0{,}0021$ phần trăm, còn một trăm kết quả có 0,0030. Vẫn thanh ấy, nhà hoá học ấy, phương pháp ấy. Vậy $s$ cũng phân tán, và @sec:sca-one-less đã báo trước điều đó. Có thể tin một $s$ tính từ vài số đọc đến đâu là một câu hỏi riêng, và @sec:how-well-do-you-know-s sẽ trả lời.

::: pitfall pit:sca-s-is-not-the-error (Điều $s$ không nói)
Một $s$ nhỏ nói rằng các số đọc nằm gần nhau. Nó không nói rằng chúng nằm gần sự thật. Nếu chất chuẩn của nhà hoá học sai một phần mười, cả 100 kết quả đều sai một phần mười, mà $s$ trông vẫn tốt như trước. Chương 4 nói về chuyện này.
:::

::: check chk:a-typical-distance
1. Bốn lần cân cho 5,02; 5,04; 5,03 và 5,07 g. Tìm $\bar{x}$ và $s$.
2. Cộng thêm 10 mg vào mỗi số đọc của một danh sách. $\bar{x}$ thay đổi thế nào, và $s$ thay đổi thế nào?
3. Đổi mọi số đọc từ gam sang miligam. $s$ thay đổi thế nào?
4. Có người tính ra $s = 0{,}05$ mL cho các số đọc nằm giữa 10,01 và 10,05 mL. Có thể đúng không?
:::

Còn một câu hỏi. Khoảng ba phần tư số kết quả nằm trong một $s$. Đó là một định luật, hay là nét riêng của thanh này?
