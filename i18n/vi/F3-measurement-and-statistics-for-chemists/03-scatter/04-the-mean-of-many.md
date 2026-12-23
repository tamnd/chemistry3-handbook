---
title: Trung bình của nhiều lần đo
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/04-the-mean-of-many.md
source_hash: 7222be54
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương bạn đã chọn một câu trả lời. Bốn người cân một đồng xu, mỗi người 25 lần, rồi so các trung bình của mình. Ta hãy tính ra, và bắt đầu với một thứ nhỏ hơn trung bình: tổng của hai số đọc.

## Các bình phương cộng lại {#sec:sca-squares-add}

Hãy cân hai túi đường, túi này rồi túi kia, và cộng hai số đọc. Mỗi số đọc có sai số riêng. Số thứ nhất có thể dư 3 g và số thứ hai thiếu 4 g. Khi đó tổng chỉ thiếu 1 g. Lần khác cả hai cùng dư, và tổng lệch 7 g. Chênh bao nhiêu thì là tiêu biểu?

::: derivation der:sca-sum (Độ phân tán của một tổng)
Gọi $e_1$ là khoảng cách từ số đọc thứ nhất đến trung bình thật của nó, và $e_2$ là khoảng cách của số đọc thứ hai. Trung bình của bình phương chúng là $s_1^2$ và $s_2^2$, và hai số đọc không biết gì về nhau.

1. Tổng của hai số đọc cách trung bình thật của tổng một khoảng $e_1 + e_2$.
2. Bình phương của khoảng cách này là
$$ (e_1 + e_2)^2 = e_1^2 + e_2^2 + 2\,e_1 e_2. $$
3. Làm lại hai lần cân ấy nhiều lần và lấy trung bình của từng số hạng. Hai số hạng đầu cho $s_1^2$ và $s_2^2$.
4. Còn tích thì sao? @fig:sca-products-cancel cho thấy nó có thể dương hoặc âm. Hãy chọn ra mọi trường hợp có cùng một giá trị của $e_1$, chẳng hạn 3 g. Trong các trường hợp ấy, $e_2$ vẫn tự do như mọi khi, nên trung bình của nó bằng không. Vậy trung bình của $e_1 e_2$ là 3 g nhân với không. Với giá trị nào của $e_1$ cũng thế, nên trung bình của tích bằng không.
5. Còn lại là
$$ s_\mathrm{sum}^2 = s_1^2 + s_2^2. $$ {#eq:sca-squares-add}
:::

::: figure fig:sca-products-cancel {fig=f3-03-products-cancel width=0.9}
Vì sao cái tích biến mất. Mỗi số đọc hơi dư hoặc hơi thiếu, nên có bốn trường hợp. Trong hai trường hợp, tích của các sai số dương, và trong hai trường hợp kia nó âm. Khi các số đọc không phụ thuộc nhau, cả bốn có khả năng như nhau.
:::

Đây là lí do có các bình phương trong độ lệch chuẩn. Hai độ phân tán 3 g và 4 g cho một tổng có độ phân tán $\sqrt{3^2 + 4^2} = 5$ g, không phải 7 g. Các sai số không biết gì về nhau thường triệt tiêu một phần, và @fig:sca-square-corner vẽ chúng thành hai cạnh của một góc vuông. Chương 6 dựng cả một phương pháp từ dòng này.

::: figure fig:sca-square-corner {fig=f3-03-square-corner width=0.85}
Hai cách ghép hai độ phân tán 3 g và 4 g. Nối đuôi nhau thì được 7 g, và cách này chỉ đúng nếu hai sai số luôn đi cùng một phía. Đặt vuông góc thì được 5 g, theo định lí Pythagoras, và cách này đúng nếu hai sai số không biết gì về nhau.
:::

Hãy nhìn lại bước 4, vì kết quả phụ thuộc vào nó. Nếu số đọc thứ nhất cao làm cho số đọc thứ hai cũng dễ cao, thì tích không có trung bình bằng không, và quy tắc sai.

## Từ tổng đến trung bình {#sec:sca-sum-to-mean}

::: derivation der:sca-mean-of-many (Độ phân tán của một trung bình)
Lấy $N$ số đọc không phụ thuộc nhau. Tất cả có cùng độ lệch chuẩn $s$.

1. Cộng chúng lần lượt. Theo @eq:sca-squares-add, mỗi số đọc thêm $s^2$ vào bình phương của độ phân tán, nên với tổng của cả $N$ số thì bình phương ấy là $N s^2$.
2. Vậy tổng phân tán $\sqrt{N}\,s$. Nó lớn chậm hơn chính cái tổng.
3. Trung bình là tổng chia cho $N$, và các khoảng cách đến trung bình thật cũng chia cho $N$:
$$ \frac{\sqrt{N}\,s}{N} = \frac{s}{\sqrt{N}}. $$
:::

::: lean der:sca-mean-of-many
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho mọi số lần đọc: nếu mỗi số đọc phân tán $s$ và không hai số nào phụ thuộc nhau, thì trung bình của chúng phân tán $s/\sqrt{N}$. Nó cũng kiểm tra @eq:sca-squares-add cho những số đọc phân tán không giống nhau. Điều các số đọc không phụ thuộc nhau thì đưa vào làm giả thiết. Khi cân trôi, chúng phụ thuộc nhau, và khi đó khẳng định này không nói gì cả.
:::

::: law law:sca-mean-of-many (Trung bình của nhiều số đọc) {evidence=xp:sca-groups-of-four lean="none: một định luật thực nghiệm cho các số đọc thật; bước từ giả định đến căn bậc hai là der:sca-mean-of-many"}
Trung bình của $N$ số đọc không phụ thuộc nhau phân tán ít hơn một số đọc $\sqrt{N}$ lần. Độ không đảm bảo đo chuẩn của nó là
$$ u(\bar{x}) = \frac{s}{\sqrt{N}}, $$ {#eq:sca-mean-of-many}
gọi là **độ lệch chuẩn của trung bình**. Đo lặp lại không làm gì được một sai số mà lần nào cũng như nhau.
:::

Trong nhiều sách, $s/\sqrt{N}$ có tên là [sai số chuẩn]{.idx}. Chúng tôi tránh tên này, vì đây không phải là một sai số mà ai đó mắc phải.

Vậy đây là câu trả lời cho lần chọn ở đầu chương. Mỗi người cân 25 lần thì bốn trung bình phân tán bằng một phần năm của các lần cân đơn lẻ, vì $\sqrt{25} = 5$.

Thanh kim loại có đồng ý không?

::: experiment xp:sca-groups-of-four (Thanh kim loại chia thành nhóm bốn)
Lấy 100 kết quả của thanh kim loại [@youden1984, Table 6], điểm này nối điểm kia, và chia thành 25 nhóm bốn kết quả. Định luật nói trước rằng trung bình của các nhóm phân tán $0{,}00304/\sqrt{4} = 0{,}0015$ phần trăm. 25 trung bình ở @fig:sca-means-of-four có độ lệch chuẩn 0,0013 phần trăm.
:::

::: figure fig:sca-means-of-four {fig=f3-03-means-of-four width=0.9}
Trung bình phân tán ít hơn. Trên: 100 kết quả của thanh kim loại. Dưới: cùng các kết quả ấy chia thành 25 nhóm bốn, theo thứ tự trong bảng, mỗi chấm là trung bình của một nhóm. Số liệu: [@youden1984, Table 6].
:::

Như thế là gần, và 25 giá trị không thể nói chính xác hơn, như mục sau sẽ cho thấy.

Đừng lẫn hai con số này. Độ lệch chuẩn $s$ cho biết số đọc đơn lẻ kế tiếp có thể nằm cách trung bình bao xa. Đọc thêm nhiều lần không làm nó nhỏ đi. Bạn chỉ biết giá trị của nó rõ hơn. Độ lệch chuẩn của trung bình cho biết trung bình của bạn có thể nằm cách trung bình của vô số lần đọc bao xa, và nó thì nhỏ dần.

## Giá của một chữ số {#sec:sca-price}

::: example ex:sca-mean (Cần bao nhiêu lần phân tích?)
Một lần phân tích thanh kim loại phân tán \qty{0.003}{%}. Muốn có trung bình tốt đến \qty{0.001}{%} thì cần bao nhiêu lần?

Giải @eq:sca-mean-of-many theo $N$:
$$ N = \left(\frac{\qty{0.003}{%}}{\qty{0.001}{%}}\right)^2 = \qty{9}{}. $$
Chín lần phân tích. Muốn trung bình tốt đến 0,0003 phần trăm, tức tốt gấp mười lần một lần phân tích, bạn cần một trăm. Hãy đọc cả hai trên đường thẳng của @fig:sca-root-of-n.
:::

::: figure fig:sca-root-of-n {fig=f3-03-root-of-n width=0.8}
Độ phân tán của trung bình giảm theo căn bậc hai của số lần đọc. Đường thẳng là $s/\sqrt{N}$ của thanh kim loại. Các chấm là độ lệch chuẩn tìm thấy trong 100 kết quả của nó, chia thành nhóm 1, 2, 4, 5 và 10. Cả hai trục đều là trục logarit. Số liệu: [@youden1984, Table 6].
:::

Trên hai trục logarit của @fig:sca-root-of-n, định luật là một đường thẳng. Nó xuống một bậc mười khi $N$ lên hai bậc mười. Làm việc gấp bốn thì độ phân tán còn một nửa. Làm việc gấp một trăm thì thêm một chữ số, như @fig:sca-price-of-a-digit cho thấy. Vài lần lặp lại đầu tiên vừa rẻ vừa có ích. Sau khoảng mười lần, thường nên đi tìm một phương pháp phân tán ít hơn.

::: figure fig:sca-price-of-a-digit {fig=f3-03-price-of-a-digit width=0.9}
Thêm một chữ số thì tốn bao nhiêu. Mỗi ô vuông là một số đọc. Một số đọc có độ phân tán $s$, và trung bình của 100 số đọc có một phần mười của nó. Chữ số tiếp theo sẽ cần 100 bảng như thế.
:::

## Một trung bình đi đến chỗ yên {#sec:sca-settle}

Bây giờ hãy xem điều đó diễn ra. @fig:sca-running-mean lấy lần lượt từng kết quả và cho trung bình của mọi kết quả đã có. Kết quả đầu là 0,076 phần trăm, cao quá nhiều. Sau bốn kết quả trung bình là 0,070, và sau hai mươi là 0,0677.

::: figure fig:sca-running-mean {fig=f3-03-running-mean width=1 interactive=running-mean}
Trung bình của $N$ kết quả đầu, điểm này nối điểm kia. Các chấm là từng kết quả. Dải đi từ $s/\sqrt{N}$ bên dưới trung bình của cả 100 đến $s/\sqrt{N}$ bên trên, nên đường phải kết thúc ở giữa dải. Số liệu: [@youden1984, Table 6].
:::

Trung bình làm sao thoát khỏi kết quả đầu tiên quá cao? Bạn có thể nghĩ rằng về sau có những kết quả thấp đến để bù lại. Không cần như thế. Các kết quả sau đó phân tán quanh 0,068 như chưa có chuyện gì xảy ra. Số 0,076 vẫn ở trong tổng. Nó chỉ loãng đi, lúc đầu giữa bốn kết quả, rồi giữa một trăm.

Kết quả lẻ loi 0,082 đến ở vị trí thứ 74. Nó nâng trung bình lên 0,0002 phần trăm và đẩy đường ra khỏi dải trong một bước. Một kết quả nằm xa làm hại trung bình của 74 kết quả ít hơn là trung bình của bốn.

Đường nằm ngoài dải tám lần cả thảy, phần lớn là ở lúc đầu. Với một trung bình đơn lẻ, khả năng nằm ngoài là khoảng một phần ba. Nhưng các điểm của đường này không phải là 100 trung bình riêng rẽ. Mỗi điểm mang theo mọi kết quả trước nó, và điểm cuối chính là giữa dải. Vì vậy lúc đầu đường có thể ở ngoài một thời gian, và cuối cùng thì nó phải vào trong.

::: check chk:the-mean-of-many
1. Một pipet phân tán 0,12 mL cho một lần lấy đầy. Trung bình của 16 lần lấy đầy phân tán bao nhiêu?
2. Trung bình của 5 số đọc chưa đủ tốt, và độ phân tán của nó phải giảm một nửa. Tất cả bạn cần bao nhiêu số đọc?
3. Bạn cân một cái bình lúc rỗng rồi lúc đầy, và lấy hiệu. Mỗi lần cân phân tán 0,02 g. Hiệu phân tán bao nhiêu? Dấu trừ trước $e_2$ thay đổi ít hơn bạn tưởng.
4. Có người nói: "Tôi đọc 50 lần, nên $s$ của tôi nhỏ." Câu này sai ở đâu?
:::

Mọi điều ở đây dựa trên một con số, $s$, và ta lấy nó từ chính các số đọc. Với 100 số đọc thì nghe có vẻ chắc. Với ba số đọc thì chắc đến đâu?
