---
title: Một chất đánh dấu chứng minh được gì
source: content/P10-nuclear-and-radiochemistry/09-follow-the-atom/04-what-a-tracer-proves.md
source_hash: 0d9deebc
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất đánh dấu là một nhân chứng thật thà đã nhìn thấy đúng một điều. Nó nói: *một nguyên tử đã ở đằng kia thì bây giờ ở đây.* Nó không nói nguyên tử ấy đến bằng cách nào, đi cùng với ai, hay lượng có thay đổi không. Phần lớn các câu chuyện sai với chất đánh dấu đến từ những người nghe nhiều hơn điều nhân chứng đã nói. Đây là ba cách để nghe quá nhiều.

## Nguyên tử, không phải phân tử {#sec:fol-atom-or-molecule}

Hãy cho một con vật ăn đường có một nguyên tử carbon mang dấu, và một ngày sau hãy xem mỡ của nó. Dấu ở đó. Đường đã đi vào mỡ chăng?

Không. Dọc đường, phân tử đường đã bị tháo ra từng mảnh. Một trong các nguyên tử carbon của nó đã tìm được chỗ mới, trong một phân tử chưa bao giờ là đường. Câu "đường đã thành mỡ" vẫn có thể có ích. Nhưng không có phân tử đường nào nằm trong mỡ, và máy đếm không thể cho bạn biết điều ấy. Nó nghe thấy một nguyên tử và không biết gì về những nguyên tử bên cạnh.

::: figure fig:fol-atom-or-molecule {fig=p10-09-atom-or-molecule width=1}
Một nguyên tử có dấu trên đường đi qua ba phân tử. Mỗi lần là một phân tử khác, còn tiếng lách tách thì vẫn thế. Muốn biết phân tử *nào* đã kêu, trước hết phải có người tách các phân tử ra khỏi nhau, như với tờ giấy trong @sec:fol-spots. Hình vẽ của chúng tôi.
:::

Vậy một thí nghiệm tốt có hai nửa. Chất đánh dấu nói nguyên tử ở đâu. Một phương pháp khác, một tờ giấy, một cái cột hay một máy đo phổ khối lượng, nói nó đang nằm trong phân tử nào.

Chuyện còn tệ hơn với một cái dấu *rơi mất*. Hãy lấy các nguyên tử hydrogen (hiđro) của ethanol. Năm nguyên tử nằm trên carbon, và một nguyên tử nằm trên oxygen (oxi). Nguyên tử trên oxygen đổi chỗ với hydrogen của nước suốt, trong chưa đến một giây. Năm nguyên tử kia ở lại chừng nào chưa ai cố tình bẻ một liên kết.

::: figure fig:fol-falls-off {fig=p10-09-mark-that-falls-off width=1}
Hai cách đánh dấu ethanol bằng hydrogen nặng, D. Ở nguyên tử oxygen, dấu mất vào nước gần như ngay lập tức, và từ đó nó đi theo *nước*. Ở một nguyên tử carbon, nó ở lại với phân tử.
:::

Hevesy đã có quy tắc này từ trước: hydrogen trong các nhóm giống như nước, trên oxygen hoặc trên nitrogen (nitơ), thì đổi chỗ, còn hydrogen trên carbon thì không. Carbon trong đường và phosphorus (photpho) trong mỡ cũng không đổi chỗ [@hevesy1944]. Bản thân sự trao đổi nằm trong @sec:kie-exchange. Với việc chọn dấu, điều đó có nghĩa là: *hãy hỏi liên kết, đừng hỏi phân tử.*

## Bể nhỏ và bể lớn {#sec:fol-pools}

Dấu đến một chất sau hai giây, và đến một chất khác sau mười phút. Chất thứ hai có ở xa trong chuỗi không? Không nhất thiết. Có thể nó chỉ *lớn*.

Hãy nghĩ tất cả phân tử của một chất trong tế bào như một cái bể. Các phân tử mới đi vào, và một số lượng bằng thế đi ra. Dấu đi vào cùng với chúng và được khuấy vào bể. Trong một bể nhỏ, vài phân tử có dấu là một tỉ lệ lớn. Trong một bể lớn, chúng chìm nghỉm.

::: derivation der:fol-pool (Một cái bể nhận dấu của nguồn nhanh đến mức nào) {lean="none: một phép cân bằng trên một cái bể, cùng phương trình với bể khuấy trong Tập T6"}
Một cái bể có lượng $n_\mathrm{p}$, và một dòng $\dot n$ chạy qua nó, vào và ra. Trong số các phân tử đi vào, tỉ lệ có dấu là $x_0$. Trong bể, tỉ lệ có dấu là $x$, và nó như nhau ở khắp nơi.

Trong một thời gian ngắn $\Delta t$, lượng có dấu $x_0\dot n\,\Delta t$ đi vào, và $x\dot n\,\Delta t$ đi ra. Vậy lượng có dấu trong bể thay đổi
$$ n_\mathrm{p}\,\Delta x = (x_0 - x)\,\dot n\,\Delta t . $$

Chia cho $n_\mathrm{p}\,\Delta t$:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{x_0 - x}{t_\mathrm{p}}, \qquad t_\mathrm{p} = \frac{n_\mathrm{p}}{\dot n} . $$ {#eq:fol-pool}

Thời gian $t_\mathrm{p}$ là lượng trong bể chia cho dòng chạy qua nó. Nếu $x_0$ không đổi và lúc đầu bể không có dấu, thì nghiệm là
$$ x = x_0\left(1 - \mathrm{e}^{-t/t_\mathrm{p}}\right) . $$ {#eq:fol-filling}
:::

Hãy đọc to @eq:fol-pool lên: *một cái bể chạy theo nguồn của nó, và thời gian nó cần là bể chia cho dòng.* Đó là thời gian lưu của Tập E2 (@def:wdg-residence-time), và đó chính là 13,5 ngày của nước trong cơ thể.

Có hai điều đọc ra được mà không cần tính. Chừng nào $x$ còn nhỏ hơn $x_0$, nó còn tăng. Vậy một cái bể không bao giờ có tỉ lệ có dấu lớn hơn mức mà nguồn của nó đã từng có. Và ở khoảnh khắc đầu tiên, độ dốc là $x_0/t_\mathrm{p}$: bể càng nhỏ thì càng dốc.

::: example ex:fol-pool (Ba phút để đến 63 phần trăm)
*Câu hỏi.* Một cái bể chứa 30 đơn vị, và mỗi phút có 10 đơn vị chạy qua nó. Từ thời điểm không, mọi phân tử đi vào đều có dấu. Sau 3 phút, tỉ lệ có dấu trong bể là bao nhiêu, và sau 10 phút?

*Kế hoạch.* Trước hết là $t_\mathrm{p}$ từ @eq:fol-pool, rồi @eq:fol-filling với $x_0 = 1$.

*Cách làm.* $t_\mathrm{p} = 30/10 = 3$ phút. Sau 3 phút $x = 1 - \mathrm{e}^{-1} = 0{,}63$. Sau 10 phút $x = 1 - \mathrm{e}^{-10/3} = 0{,}96$.

*Kiểm tra.* Hãy đi từng bước một phút, bằng tay: mỗi phút một phần ba bể được thay. Phần không có dấu là $1 \times 2/3 \times 2/3 \times 2/3 = 0{,}30$, vậy 0,70 có dấu. Các bước ấy quá thô. Với những bước một phần mười phút thì được $(29/30)^{30} = 0{,}36$, và 0,64 có dấu. Giá trị thật 0,63 ở rất gần.

*Điều đó nghĩa là gì.* Sau ba phút, 30 đơn vị đã chạy vào, đúng bằng sức chứa của bể. Vậy mà 37 phần trăm vẫn là phân tử cũ. Các phân tử mới cũng đi ra, cùng với các phân tử cũ.
:::

::: figure fig:fol-small-large {fig=p10-09-small-pool-large-pool width=1 interactive=small-pool-large-pool}
Cùng một dòng 10 đơn vị mỗi phút qua hai cái bể, một bể 10 đơn vị và một bể 60. Cả hai đều đứng *ngay* sau nguồn. Bể lớn trả lời muộn, và không ai nên nghĩ rằng nó là một bước ở phía sau của chuỗi. Một mô hình.
:::

Vì thế, ở đây chữ *tỉ lệ* có hai nghĩa, và cả hai đều có ích. Trong @sec:fol-five-seconds, ta đã hỏi: phần nào của *toàn bộ dấu* nằm trong chất này? Bây giờ ta hỏi: phần nào của *chất này* có dấu? Một bể lớn có thể giữ phần lớn dấu, mà trong đó vẫn chỉ một trong hai mươi phân tử có dấu. Trong bài thực hành của chương này, bạn sẽ cần cả hai.

## Hai câu chuyện cho một đường cong {#sec:fol-two-stories}

Trong một con vật, chất *A* nhận dấu trước, và chất *B* theo sau. "Vậy *B* được làm từ *A*," có người viết. Có câu chuyện nào khác không?

::: figure fig:fol-two-stories {fig=p10-09-two-stories-one-curve width=1}
Hai câu chuyện cho ra gần như cùng một cặp đường cong trong những phút đầu. Bên trái: *A* là nguồn của *B*. Bên phải: cả hai được làm từ một chất thứ ba *X* mà không ai đo, và *B* là bể lớn hơn. Hàng dưới cho thấy các tỉ lệ có dấu, và sự khác biệt nằm ở khoảnh khắc đầu tiên: trong câu chuyện bên trái *B* bắt đầu nằm ngang, trong câu chuyện bên phải nó bắt đầu với một độ dốc. Một mô hình.
:::

Có một câu chuyện thứ hai, và nhiều khi nó mới là câu chuyện đúng. Có thể phân biệt được hai câu chuyện. Nếu *A* là nguồn duy nhất của *B*, thì @eq:fol-pool đúng với $x_0 = x_A$. Vậy *B* chỉ có thể tăng khi nó ở *dưới* $A$. Sau một xung, đỉnh của đường cong *B* phải nằm đúng chỗ hai đường cắt nhau. Nếu *B* tiếp tục tăng ở phía trên *A*, nó có một nguồn khác.

Hevesy đã dùng quy tắc này để tìm xem quả trứng lấy các chất béo có phosphorus từ đâu. Sau khi cho một con gà mái phosphate có dấu, ông so tỉ lệ có dấu trong gan, trong máu và trong buồng trứng. Nó cao nhất ở gan, thấp hơn ở máu và thấp nhất ở buồng trứng. Vậy các chất béo này được làm ở gan và được máu chở đi [@hevesy1944]. Với sữa, cùng quy tắc ấy cho một chữ "không". Phosphate đơn giản của sữa có tỉ lệ có dấu cao. Các chất béo có phosphorus của máu thì có tỉ lệ thấp, và vì vậy chúng không thể là nguồn của nó.

*Chất đánh dấu giỏi nhất ở việc nói không.* Một bể mà tỉ lệ có dấu lúc nào cũng thấp thì không phải là nguồn duy nhất của một bể có tỉ lệ cao. Điều đó là chắc chắn. "Nó *là* nguồn" thì vẫn là một phỏng đoán, chừng nào còn có người nghĩ ra được một chất thứ ba.

::: check chk:fol-what-else (Còn có thể là gì khác?)
@fig:fol-check-else có ba kết quả, và câu mà có người đã rút ra từ mỗi kết quả.

1. Với mỗi kết quả, hãy nói câu ấy có suy ra được không. Nếu không, hãy kể một câu chuyện thứ hai.
2. Với kết quả nào, bạn sẽ cân cùng với đếm?
3. Với kết quả nào, bạn sẽ xem *liên kết* của cái dấu?
4. Kết quả nào có thể quyết định được bằng một thời gian ngắn hơn?
:::

::: figure fig:fol-check-else {fig=p10-09-check-what-else-could-it-be width=1 kind=table}
Dùng cho @chk:fol-what-else. Ba kết quả tự nghĩ ra với ba câu nói vội.
:::
