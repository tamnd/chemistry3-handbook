---
title: Một chỗ khác
source: content/B1-biochemistry/09-inhibitors/03-another-seat.md
source_hash: 9e8bc674
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cứ thêm cơ chất, thêm nữa, mà enzyme vẫn chậm. Chẳng có gì giúp được. Đây không phải là thí nghiệm hỏng. Đây là kết quả: thứ đang làm chậm enzyme này không ngồi ở nơi cơ chất ngồi.

## Bàn tay chậm hơn {#sec:inh-slower-hands}

Giả sử protein có một chỗ thứ hai, cách xa cái túi, và một cái phanh vừa với chỗ ấy. Túi thì trống. Cơ chất vào ra như trước. Nhưng protein không phải là hòn đá. Ở Chương 6 bạn đã thấy một phân tử nhỏ nằm giữa các chuỗi của haemoglobin làm thay đổi cách bốn cái túi ở tận xa giữ khách của chúng (@sec:hbn-more-guests). Trong một enzyme, một vị khách như thế có thể đẩy một mạch bên lệch khỏi chỗ của nó một quãng bằng bề rộng một nguyên tử, và chừng ấy có thể đủ để công việc trong túi ngừng lại.

Hãy lấy trường hợp đơn giản nhất. Cái phanh ngồi xuống dễ như nhau dù túi đầy hay trống, và một enzyme có phanh thì không làm được gì. Khi đó, dù có bao nhiêu cơ chất, cái phanh vẫn chiếm cùng một phần số enzyme. Trong những túi đầy, chỉ có phần $1/(1 + [\mathrm{I}]/K_\mathrm{I})$ thuộc về các enzyme không có phanh. Tốc độ là
$$ r = \frac{r_\mathrm{max}}{1 + [\mathrm{I}]/K_\mathrm{I}}\cdot\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:inh-other-seat}

Lần này $K_\mathrm{M}$ ở nguyên, còn *tốc độ cao nhất* thì giảm (@fig:inh-slower-hands). Cứ như có ai đã lấy đi một phần enzyme. Thêm cơ chất không sửa được điều ấy.

::: figure fig:inh-slower-hands {fig=b1-09-slower-hands width=0.97}
Một cái phanh ngồi chỗ khác, với lượng bằng 0, 1 và 3 lần $K_\mathrm{I}$ của nó. Chiều cao xuống còn một nửa và một phần tư. Các chấm đánh dấu một nửa của mỗi chiều cao, và cả ba nằm phía trên cùng một lượng cơ chất.
:::

Hãy trở lại hàng dưới của @fig:inh-same-or-other và so sánh hai cái hộp. Số phanh trên các enzyme là như nhau, dù ít hay nhiều cơ chất. Khách vào đầy các túi, và sáu trong mười hai enzyme chẳng làm gì với khách của mình.

::: example ex:inh-two-kinds (Một bảng cho cả hai loại)
Cơ chất ở mức $K_\mathrm{M}$. Chất ức chế ở mức 0, 1, 2 và 5 lần $K_\mathrm{I}$ của nó. Với mỗi loại phanh, còn lại bao nhiêu phần của tốc độ cao nhất?

*Lời giải.* Khi ngồi cùng chỗ, phần ấy là $1/(2 + x)$ với $x = [\mathrm{I}]/K_\mathrm{I}$. Khi ngồi chỗ khác, nó là $\tfrac12 \cdot 1/(1 + x)$.

| $[\mathrm{I}]/K_\mathrm{I}$ | 0 | 1 | 2 | 5 |
| ---------------------- | --- | --- | --- | --- |
| cùng chỗ | 0,50 | 0,33 | 0,25 | 0,14 |
| chỗ khác | 0,50 | 0,25 | 0,17 | 0,083 |

*Kiểm tra.* Bây giờ hãy lấy cơ chất nhiều gấp mười, với $x = 2$. Cùng chỗ thì cho $10/(10 + 3) = 0{,}77$, còn chỗ khác thì cho $0{,}909/3 = 0{,}30$. Ở $K_\mathrm{M}$, hai phần ấy là 0,25 và 0,17, khó mà phân biệt bằng thước. Trong đám đông thì chúng cách nhau rất xa.
:::

Vậy nếu bạn chỉ có vài ống, hãy dùng chúng ở *cả hai* đầu, một ống với ít cơ chất và một ống với thật nhiều. Khoảng giữa cho bạn biết ít nhất về loại phanh.

## Chỗ khác ấy ở đâu, và hai cái tên {#sec:inh-two-names}

Cái phanh ngồi xuống được cả khi có lẫn khi không có cơ chất chỉ là một trường hợp. Một cái phanh khác có thể chỉ vừa khi cơ chất đã ở trong, vì cơ chất làm khép hoặc làm mở một khe (@fig:inh-other-place).

::: figure fig:inh-other-place {fig=b1-09-where-the-other-seat-is width=0.97}
Một protein có hai chỗ. *a* Cái phanh ngồi ở chỗ thứ hai, dù túi đầy hay trống. Sách tiếng Anh gọi loại này là *noncompetitive*. *b* Cái phanh chỉ vừa khi ở bên cạnh một cơ chất. Sách tiếng Anh gọi loại này là *uncompetitive*. Khi đó cả hai con số của định luật cùng giảm.
:::

Hai cái tên nghe giống nhau mà nghĩa thì khác. Sinh viên hay lẫn chúng, và khi được hỏi về một cái phanh, nhiều người nói được hằng số nào thay đổi, còn ít người nói được các phân tử làm gì [@rodriguez2019a]. Vậy đừng học hai cái tên trước. Hãy vẽ enzyme, đặt cái phanh vào chỗ của nó, rồi đếm. Trong các enzyme thật, một cái phanh thường ngồi chắc ở một trong hai trạng thái hơn là ở trạng thái kia. Khi đó trường hợp nằm giữa hai bức hình, và @exr:inh-general có định luật cho nó.

Một chỗ thứ hai có ích gì? Cái phanh ngồi ở chỗ của cơ chất thì phải giống cơ chất. Cái phanh ngồi chỗ khác thì có hình dạng nào cũng được. Vậy tế bào có thể làm chậm một enzyme bằng một phân tử chẳng liên quan gì đến cơ chất của nó. Nhờ thế, sản phẩm *cuối cùng* của một con đường dài có thể làm chậm bước *đầu tiên*, và bạn sẽ gặp điều này ở Chương 14 của tập này.

::: figure fig:inh-check-excess {fig=b1-09-check-excess width=0.97}
Cho câu kiểm tra dưới đây. Tốc độ khi có phanh, tính theo phần của tốc độ khi không có phanh, ở cùng lượng cơ chất (tự đặt ra).
:::

::: check chk:another-seat
1. @fig:inh-check-excess cho thấy hai cái phanh theo một cách mới với bạn. Đường nào là của cái phanh ngồi cùng chỗ? Vì sao nó đi lên?
2. Đường nằm ngang ở mức 0,40. Với cái phanh này, $[\mathrm{I}]/K_\mathrm{I}$ là bao nhiêu?
3. Một cái phanh làm tốc độ còn một nửa ở mọi lượng cơ chất. Một người bạn nói: "Một nửa số enzyme đã mất túi." Hình ảnh này có tốt không?
4. Bạn được đo hai tốc độ, không hơn. Enzyme có $K_\mathrm{M}$ = 1 mmol/L. Bạn lấy hai lượng cơ chất nào để tìm ra loại phanh?
:::
