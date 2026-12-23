---
title: Có bao nhiêu đáp án
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/03-how-many-answers.md
source_hash: bff25143
translator: agent:vi-2026-12
reviewed_by: ""
---

Bảng của ngọn lửa propane có bốn cột và ba hàng, và còn một số tự do. Bình tím có bảy cột và năm hàng. Nếu mỗi hàng cố định một số thì còn hai số tự do. Có dễ như thế không? Gần như vậy. Đây là một bảng mà cách đếm ấy cho kết quả sai.

## Những hàng nói được điều mới {#sec:bal-new-rows}

Trong lò vôi, đá vôi, $\ce{CaCO3}$, nóng đến mức carbon dioxide bay ra khỏi nó, còn lại vôi sống, $\ce{CaO}$. Ba chất, ba nguyên tố:

| | $\ce{CaCO3}$ | $\ce{CaO}$ | $\ce{CO2}$ |
| --- | --- | --- | --- |
| Ca | 1 | 1 | 0 |
| C | 1 | 0 | 1 |
| O | 3 | 1 | 2 |

Ba cột, ba hàng. Theo cách đếm nhanh thì không có gì tự do, và như vậy chẳng có gì xảy ra được. Nhưng lò vôi đã hoạt động từ thời cổ đại. Sai ở đâu?

Hãy làm các bước. Lấy $R_2$ trừ đi $R_1$, nó thành $0, -1, 1$. Lấy $R_3$ trừ đi $3R_1$, nó thành $0, -2, 2$. Bây giờ hãy nhìn hai hàng cuối. Hàng thứ ba gấp đôi hàng thứ hai. Trừ nó đi $2R_2$, và không còn lại gì: $0, 0, 0$.

Hàng của oxygen không sai. Nó chỉ không có gì mới để nói. Trong ba chất này, oxygen hoặc đi với calcium, một nguyên tử cho mỗi calcium, hoặc đi với carbon, hai nguyên tử cho mỗi carbon. Vậy hàng của oxygen là hàng của calcium cộng hai lần hàng của carbon: $1 + 2 = 3$, $1 + 0 = 1$, $0 + 2 = 2$. Calcium và carbon đã cân bằng thì oxygen cũng cân bằng.

Vậy đừng đếm các hàng của bảng đầu tiên. Hãy đếm những hàng còn lại khi các bước đã xong và các hàng toàn số không đã bỏ đi. Con số này gọi là [hạng]{.idx} (rank) của bảng.

::: derivation der:bal-rank (Số tự do = số chất trừ hạng) {lean="none: định lí về hạng và số chiều của hạch, và Mathlib đã có"}
Lấy một bảng nguyên tử bất kì có $n$ cột, mỗi chất một cột. Làm các bước cho đến hết. Giả sử còn lại $r$ hàng không phải toàn số không.

Mỗi hàng trong số đó bắt đầu bằng một số 1, và ở cột của số 1 này mọi hàng khác đều có số không. Vậy $r$ số 1 ấy nằm ở $r$ cột khác nhau. Ta gọi các cột này là cột cố định, còn $n - r$ cột kia là cột tự do.

Hãy chọn những số bất kì cho các cột tự do. Khi đó mỗi hàng trong $r$ hàng chỉ còn một ẩn, là ẩn ở chỗ số 1 của chính nó, và hàng ấy cho biết ẩn bằng bao nhiêu. Vậy mỗi cách chọn cho đúng một đáp án, và mỗi đáp án đến từ một cách chọn. Số lượng số được chọn tự do là
$$ \text{số tự do} = n - r. $$ {#eq:bal-free}
Còn một điều ta chưa chứng minh. Bạn có thể làm các bước theo thứ tự khác, hoặc viết các chất theo thứ tự khác. Có phải lúc nào cũng được cùng một $r$ không? Có, và tập math3:A1 có phần chứng minh.
:::

::: figure fig:bal-rank-count {fig=f1-03-rank-count width=1}
Số chất trừ đi số hàng nói được điều mới. Mỗi ô là một chất. Ô xanh lam đã bị một hàng cố định, ô xanh lục còn tự do.
:::

@fig:bal-rank-count đặt năm bảng cạnh nhau. Hãy đọc các ô xanh lục.

**Không có số tự do.** Ethanol và oxygen cho carbon dioxide, và ai đó đã quên mất nước. Bây giờ hàng của hydrogen chỉ có ethanol, và nó nói rằng không có ethanol nào. Đáp án duy nhất là $0, 0, 0$: không có gì xảy ra. Đây không phải là phương pháp thất bại. Đây là một lời báo, và lời báo ấy có ích. Danh sách của bạn thiếu một chất, hoặc một công thức bị viết sai.

**Có một số tự do.** Đây là trường hợp thường gặp, và ngọn lửa propane thuộc vào đây. Có một tỉ lệ, và một phương trình với bộ số nguyên nhỏ nhất.

**Có hai số tự do hay nhiều hơn.** Khi đó cái bảng có những đáp án không phải là bội của nhau. Cẩn thận đến đâu, khéo léo đến đâu cũng không đưa chúng về một đáp án được.

## Bình tím {#sec:bal-violet}

Bây giờ đến bảy chất ở đầu chương. @fig:bal-pivots có bảng của chúng và những gì còn lại sau các bước. Cả năm hàng đều có một số 1 của riêng mình. Hạng là 5, và $7 - 5 = 2$. Có hai số tự do.

::: figure fig:bal-pivots {fig=f1-03-pivots width=1}
Bảy chất của bình tím. Trái: bảng nguyên tử. Phải: cũng bảng ấy sau mọi bước. Năm cột chỉ có một số 1 (xanh lam). Cột của $\ce{O2}$ và cột của $\ce{H2O}$ tự do (xanh lục).
:::

Vậy có bao nhiêu phương trình cân bằng khác nhau? Nhiều đến mức không đếm nổi. Bốn phương trình của @fig:bal-four-equations là bốn trong số đó, và đây là một phương trình ở xa hơn: với 101 phân tử hydrogen peroxide, bạn được 53 phân tử oxygen và 104 phân tử nước, và nó cân bằng. Đó là lời đáp cho câu hỏi đầu chương, và không ai phải thử một phương trình nào để tìm ra nó. Cái bảng đã nói.

Phần đông người ta ngạc nhiên về điều này, và ngạc nhiên là phải. Ở trường, phương trình nào bạn cân bằng cũng có một đáp án, vì đã có người chọn sẵn các ví dụ. Với một máy tính nhận bảy chất từ một cái bình thật, hai số tự do chẳng có gì đặc biệt.

## Những phản ứng không phải là tổng của nhau {#sec:bal-independent}

Hai số tự do thì có nghĩa gì ở trong bình? Ta hãy xem một trường hợp nhỏ hơn, ngày nào cũng chạy trong công nghiệp.

::: example ex:bal-reforming (Hydrogen từ khí thiên nhiên)
Phần lớn hydrogen để làm phân bón được làm từ methane (metan) và hơi nước, ở nhiệt độ cao và trên chất xúc tác. Một nhà hoá học tìm thấy năm khí trong ống: $\ce{CH4}$, $\ce{H2O}$, $\ce{CO}$, $\ce{CO2}$ và $\ce{H2}$. Có bao nhiêu số tự do?

| | $\ce{CH4}$ | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ | $\ce{H2}$ |
| --- | --- | --- | --- | --- | --- |
| C | 1 | 0 | 1 | 1 | 0 |
| H | 4 | 2 | 0 | 0 | 2 |
| O | 0 | 1 | 1 | 2 | 0 |

Lấy hàng của H trừ đi $4R_1$ rồi chia đôi phần còn lại: $0, 1, -2, -2, 1$. Lấy hàng của O trừ đi hàng này: $0, 0, 3, 4, -1$. Còn lại ba hàng, và không hàng nào toàn số không. Hạng là 3, và $5 - 3 = 2$.

Hai số tự do, vậy hãy tìm hai phương trình. Bỏ $\ce{CO2}$ ra ngoài thì có một:
$$ \ce{CH4 + H2O -> CO + 3H2}. $$
Bỏ methane ra ngoài thì có một phương trình khác:
$$ \ce{CO + H2O -> CO2 + H2}. $$
Bây giờ cộng hai phương trình, từng số một. Lượng $\ce{CO}$ sinh ra ở phương trình thứ nhất được dùng hết ở phương trình thứ hai:
$$ (-1, -1, 1, 0, 3) + (0, -1, -1, 1, 1) = (-1, -2, 0, 1, 4), \qquad \ce{CH4 + 2H2O -> CO2 + 4H2}. $$
Phương trình thứ ba này đúng, và nó không đem lại điều gì mới. Nó là phương trình thứ nhất cộng phương trình thứ hai (@fig:bal-reforming-set).
:::

::: figure fig:bal-reforming-set {fig=f1-03-reforming-set width=1}
Ba phương trình cho năm khí. Đi theo hai cạnh của tam giác hay đi thẳng thì cũng là cùng một sự thay đổi. Có hai phương trình là đủ để dựng nên phương trình thứ ba.
:::

::: definition def:bal-independent (Phản ứng độc lập) {lean="none: một định nghĩa, không có gì để chứng minh"}
Các phản ứng là **phản ứng độc lập** nếu không thể tạo ra phản ứng nào trong đó bằng cách nhân các phản ứng khác với những con số rồi cộng lại. Số phản ứng độc lập nhiều nhất giữa $n$ chất là $n - r$, trong đó $r$ là hạng của bảng nguyên tử.
:::

Bạn lấy hai phương trình nào? Tuỳ bạn, cũng như bạn được chọn các trục của một đồ thị. Lấy phương trình thứ nhất và thứ ba thì phương trình thứ hai là hiệu của chúng. Nhưng bạn cần đủ hai. Nếu bạn biết với mỗi methane có bao nhiêu $\ce{CO}$ và bao nhiêu $\ce{CO2}$ đi ra, bạn biết hết về cái ống. Nếu chỉ biết một trong hai thì chưa.

::: pitfall pit:bal-count-elements (Số chất trừ số nguyên tố)
Quy tắc ngắn "số chất trừ số nguyên tố" thường đúng, nhưng ở lò vôi thì sai. Nó cho $3 - 3 = 0$, còn con số thật là $3 - 2 = 1$. Quy tắc ấy hỏng mỗi khi có những nguyên tử luôn đi cùng nhau. Hãy làm các bước rồi đếm những hàng còn lại. Và nếu có ion tham gia, đừng quên hàng điện tích.
:::

::: check chk:bal-coal
Than củi cháy khi thiếu không khí. Các khí là oxygen, carbon monoxide (cacbon monoxit) và carbon dioxide, còn chất thứ tư là carbon. Có bao nhiêu số tự do? Hãy viết một bộ phản ứng độc lập. (Carbon monoxide không có mùi và làm chết người. Vì thế không bao giờ được đốt than củi trong nhà hay trong lều.)
:::
