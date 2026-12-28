---
title: Nguyên tử không có tên
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/03-atoms-have-no-names.md
source_hash: bb4c1f06
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử có cái tổng $q$. Một đám đông $N$ phân tử ở những chỗ cố định có $q^N$ (@law:prt-product). Chất khí không có chỗ nào cố định. Vậy nó có gì?

## Hạt cườm có số và hạt cườm không số {#sec:mon-beads}

**Đếm trước đã.** Lấy ba hạt cườm và mười cái hộp. Một hộp chứa được nhiều hạt. Các hạt mang số 1, 2 và 3. Có bao nhiêu cách? Hạt thứ nhất có mười hộp để vào, và mỗi hạt kia cũng thế: $10\times10\times10 = 1000$ cách.

::: figure fig:mon-beads-named {fig=p6-04-three-beads-named width=1}
Ba hạt cườm có số trong mười cái hộp. Ở đây vẽ sáu trong 1000 cách. Trong cả sáu, vẫn ba cái hộp ấy có hạt.
:::

Bây giờ hãy xoá các số đi. Sáu cách trong @fig:mon-beads-named trông như nhau: một hạt ở hộp 2, một hạt ở hộp 5, một hạt ở hộp 9. Chúng *là* như nhau, vì không còn gì để phân biệt. Vậy chúng được tính là một.

::: figure fig:mon-beads-alike {fig=p6-04-three-beads-alike width=1}
Cũng những hạt ấy, không có số. Sáu cách đã thành một.
:::

Vì sao là sáu? Hộp có hạt đầu tiên chứa được bất cứ hạt nào trong ba hạt, hộp tiếp theo một trong hai hạt, hộp cuối cùng là hạt còn lại. Đó là $3! = 6$. Vậy có vẻ ta chỉ cần chia: $1000/6 = 166{,}7$. Nhưng đó không phải là số nguyên. Một phép đếm không thể cho hai phần ba của một cách. Sai ở đâu?

## Hai hạt trong một hộp {#sec:mon-two-in-one}

Sáu cách chỉ thành một khi ba hạt nằm trong *ba* hộp. Khi hạt 1 và hạt 2 ở chung một hộp, hạt 3 ở hộp khác, thì chỉ có ba cách có số: hạt lẻ loi là 1, 2 hoặc 3. Khi cả ba ở chung một hộp thì có một cách. Trong cả hai trường hợp, chia cho sáu là bỏ đi quá nhiều.

Vậy ta phải hỏi luật của các hộp là gì. Có hai luật, và thiên nhiên dùng cả hai.

::: figure fig:mon-sharing {fig=p6-04-sharing-a-box width=1}
Ba hạt giống hệt nhau trong mười cái hộp. Nếu mỗi hộp chứa nhiều nhất một hạt thì có 120 cách. Nếu một hộp chứa bao nhiêu hạt cũng được thì có 220 cách. Phép chia cho sáu cho 166,7, nằm giữa hai số ấy.
:::

::: example ex:mon-beads (Ba hạt cườm trong 10, 100 và 1000 hộp)
*Nhiều nhất một hạt trong một hộp.* Hạt thứ nhất có 10 hộp, hạt thứ hai 9, hạt thứ ba 8. Rồi chia cho sáu, và ở đây chia như thế là đúng: $10\times9\times8/6 = \qty{120}{}$.

*Bao nhiêu hạt cũng được.* 120 cách kia vẫn còn. Có $10\times9 = 90$ cách với hai hạt trong một hộp và một hạt trong hộp khác. Có 10 cách với ba hạt trong một hộp. Tất cả là $120 + 90 + 10 = \qty{220}{}$.

| Số hộp | Nhiều nhất một | Có đánh dấu, chia cho sáu | Bao nhiêu cũng được |
| ----: | -----------: | -----------: | -----------: |
| 10 | 120 | 166,7 | 220 |
| 100 | 161 700 | 166 667 | 171 700 |
| 1000 | 166 167 000 | 166 666 667 | 167 167 000 |

Table: Ba hạt cườm giống hệt nhau, đếm theo hai luật và bằng phép chia.

*Nhìn lại.* Với mười hộp, ba con số cách xa nhau. Với một nghìn hộp, chúng chênh nhau 0,3 %. Càng có nhiều hộp trống thì theo luật nào càng không quan trọng.
:::

::: figure fig:mon-counts-meet {fig=p6-04-counts-meet width=1}
Hai con số đúng, mỗi số chia cho con số đơn giản, theo số hộp. Cả hai tiến đến một.
:::

Vậy @fig:mon-counts-meet giải quyết câu hỏi cho ta. Nếu số hộp nhiều hơn số hạt rất nhiều thì hiếm khi hai hạt ở chung một hộp, và cả hai luật cho cùng một con số. Con số ấy là số cách đếm có tên, chia cho $N!$.

## Những cái hộp của chất khí {#sec:mon-no-names}

Với chất khí, hộp là các *trạng thái* của một nguyên tử, và mỗi nguyên tử có mười triệu hộp. Các nguyên tử không mang số. Mọi nguyên tử cùng loại có cùng khối lượng, cùng điện tích, và không chấm sơn nào bám được vào chúng. Q1 đã cho thấy điều này dẫn đến đâu. Nếu bạn tráo hai electron cho nhau thì không điều gì đo được lại thay đổi (@sec:spi-exchange). Electron không bao giờ ở chung một trạng thái. Với cả nguyên tử thì cũng vậy. Có loại không bao giờ ở chung một trạng thái, có loại thì được. Với một chất khí như argon, bạn không cần biết nó thuộc loại nào.

::: definition def:mon-indistinguishable (Những hạt không có tên) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Các hạt đồng nhất** là những hạt cùng loại ở chung một khoảng không gian. Tráo hai hạt cho nhau không cho trạng thái mới.
:::

::: law law:mon-no-names (Cái tổng của một chất khí) {lean="none: phép đếm số cách khi mỗi hạt có rất nhiều trạng thái, được thử trong bài với ba hạt cườm"}
Một chất khí có $N$ hạt đồng nhất không ảnh hưởng đến nhau. Mỗi hạt có cái tổng $q$. Khi $q$ lớn hơn $N$ rất nhiều,
$$ Q = \frac{q^N}{N!}. $$ {#eq:mon-no-names}
:::

::: remark rem:mon-how-good (Với một chất khí thật thì tốt đến đâu?)
Trong một lít với $10^{22}$ nguyên tử, lúc nào cũng có vài nguyên tử chung một trạng thái. Vậy phép đếm có sai không? Bản thân số cách là một con số có hơn $10^{22}$ chữ số, và không ai hỏi đến nó. Ta cần logarit của nó, tính cho mỗi nguyên tử. Với hạt cườm, phép chia cho $N!$ làm $\ln Q$ sai nhiều nhất chừng $N/(2M)$ cho mỗi hạt, trong đó $M$ là số hộp. Với argon ở 25 °C, đó là vài phần trăm triệu. @exr:mon-cold-helium tìm sai số này cho một chất khí.
:::

::: law law:mon-when (Khi nào phép đếm dùng được) {lean="none: một quy tắc ước chừng, suy ra từ độ lớn của sai số"}
Hãy tính $q/N = kT/(p\Lambda^3)$. Nếu được một trăm trở lên thì chia cho $N!$ và tin vào kết quả. Nếu gần một hoặc nhỏ hơn thì đừng.
:::

Còn tinh thể ở Chương 3 thì sao? Ở đó ta có $Q = q^N$ và không chia cho gì cả. Như thế cũng đúng. Trong một tinh thể, bạn nói được "nguyên tử ở hàng ba, chỗ thứ tư". *Chỗ ngồi chính là cái tên.* Nguyên tử ở một chỗ khác là một cách khác để lấp cái thang, và không ai tráo các chỗ.

::: figure fig:mon-crystal {fig=p6-04-names-in-a-crystal width=1}
Trái: các nguyên tử trong tinh thể. Mỗi nguyên tử có một địa chỉ, nên hai nguyên tử tráo năng lượng cho nhau là một cách mới. Phải: các nguyên tử trong chất khí. Chúng không có địa chỉ, nên tráo cho nhau không có gì mới.
:::

## Tấm vách như không có {#sec:mon-wall}

Bây giờ đến câu hỏi ở trang đầu. Hai nửa của một bình chứa argon, và có người bỏ tấm vách đi.

Nếu có tên, mỗi nguyên tử giờ có số trạng thái gấp đôi. Vậy $q$ tăng gấp 2 cho mỗi nguyên tử, và entropy của mỗi mol tăng $R\ln2$, như ở Chương 1 (@law:thr-expansion). Nhưng không thể thế được. Hãy đặt tấm vách trở lại, và mọi thứ như cũ: argon bên trái, argon bên phải, cùng một áp suất. Một tấm vách trượt vào từ từ không làm entropy thay đổi. Vậy cứ mỗi lần bạn nghịch tấm vách thì entropy lại tăng, và bạn không bao giờ lấy lại được.

Không có tên thì chuyện đơn giản. Cho mỗi nửa có $N$ nguyên tử, và cái tổng của một nguyên tử là $q$. Khi ấy lúc trước là
$$ \frac{q^N}{N!}\times\frac{q^N}{N!}, \qquad\text{và lúc sau là}\qquad \frac{(2q)^{2N}}{(2N)!}. $$
Hãy lấy logarit, với $\ln N! = N\ln N - N$. Lúc trước là $2N\ln(q/N) + 2N$. Lúc sau là $2N\ln(2q/2N) + 2N$. *Hai bên bằng nhau.* Nguyên tử có chỗ rộng gấp đôi, nhưng chỗ ấy cũng chứa số nguyên tử gấp đôi. Điều đáng kể là $q/N$, số trạng thái cho mỗi nguyên tử, và số ấy không đổi.

::: figure fig:mon-mixing-self {fig=p6-04-mixing-with-itself width=1}
Bỏ tấm vách giữa hai nửa bình. Hàng trên: argon ở cả hai bên, và entropy không thay đổi gì. Hàng dưới: argon và neon, và entropy của mỗi mol tăng $R\ln2$.
:::

Vậy câu trả lời là "không tăng". Trong @fig:mon-mixing-self, hàng dưới có argon một bên và neon bên kia. Ở đó entropy tăng $R\ln2$ cho mỗi mol, vì mỗi khí được chỗ rộng gấp đôi mà không gặp ở đó nguyên tử nào cùng loại với mình. Vậy $q/N$ của mỗi khí tăng gấp đôi. @exr:mon-mixing đề nghị bạn tự đếm.

Nhưng chương đầu cũng không sai. Ở đó, một chất khí đi vào một nửa *trống*. Các nguyên tử được thêm chỗ, và không ai từ phía bên kia sang.

::: pitfall pit:mon-not-only-secret (Không có tên giấu kín)
Bạn có thể nghĩ rằng các nguyên tử vẫn có tên, chỉ là ta không đọc được. Khi ấy entropy sẽ tăng khi tấm vách mất đi, mà ta không nhận ra. Điều chống lại ý này là việc tráo hai nguyên tử không làm thay đổi điều gì đo được. Còn các phép đo nhiệt thì nói một điều nhỏ hơn. Chúng so sánh chất khí với tinh thể của nó. Nếu tinh thể tính là một cách thì chất khí phải chia cho $N!$. Không có phép chia ấy, một mol argon sẽ có thêm chừng $R\ln(6\times10^{23}) - R = 447$ J/(K mol), và phép thử ở mục thứ năm sẽ thấy ngay. Nhưng người ta cũng có thể cho tinh thể những cái tên giấu kín. Khi ấy $N$ nguyên tử ngồi vào $N$ chỗ theo $N!$ cách, cả hai entropy được cộng thêm cùng một $k\ln N!$, và không phép đo nhiệt nào thấy các tên.
:::

::: check chk:mon-divide-or-not
@fig:mon-check-divide cho thấy bốn mẫu. *(a)* Một lít neon. *(b)* Một tinh thể argon. *(c)* Một lít neon trộn với argon. *(d)* Vài nguyên tử argon bám vào những chỗ cố định trên một bề mặt. Ở mẫu nào thì bạn chia, và chia cho gì?
:::

::: figure fig:mon-check-divide {fig=p6-04-check-divide-or-not width=1}
Bốn mẫu: một chất khí, một tinh thể, một hỗn hợp hai chất khí, và các nguyên tử ở những chỗ cố định trên một bề mặt.
:::
