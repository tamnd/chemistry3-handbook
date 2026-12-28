---
title: Hai cách để sai
source: content/A3-instrumental-analysis/03-the-smallest-amount/02-two-ways-to-be-wrong.md
source_hash: a0ed9ed4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một ít trông như không có gì {#sec:det-little}

Bây giờ hãy cho một vết manganese vào nước tinh khiết, 1,0 µg trong một lít. Máy của ta cho thêm 4 đơn vị với mỗi µg/L. Vậy các số đọc của cốc này có chỗ giữa ở 44. Chúng phân tán như trước, khoảng 2.

Máy sẽ nói gì? Phần lớn là một số từ 42 đến 46, và đôi khi là 41 hay 47. Hãy nhớ lại ngọn đồi của các mẫu trắng quanh 40. Hai ngọn đồi chồng lên nhau, và số đọc 42 có thể đến từ cốc này hay cốc kia (@fig:det-two-hills).

::: figure fig:det-two-hills {fig=a3-03-two-hills width=1 interactive=move-the-line}
Bên trái, ngọn đồi của các mẫu trắng. Bên phải, ngọn đồi của một cốc có 1,0 µg/L. Cái vạch ở 43,3 đơn vị. Gạch chéo: những cốc sạch bị gọi là tín hiệu. Chấm: những cốc có manganese mà bị gọi là không có gì. Trên bản web, bạn dời cái vạch, đổi lượng chất, và lấy trung bình của nhiều số đọc. Một mô hình.
:::

Cái vạch sai ở cả hai phía. Hai cái sai đều có tên, và bạn đã biết chúng từ A1 (@sec:cal-two-errors). *Báo động giả* là một cốc sạch bị gọi là tín hiệu. *Bỏ sót* là một cốc có manganese mà bị gọi là không có gì. Với cái vạch của ta và vết manganese của ta, chúng lớn chừng này: 5 phần trăm báo động giả, và 36 phần trăm bỏ sót.

Ba mươi sáu phần trăm! Quy tắc ấy nghe nghiêm đến thế cơ mà. Nó chỉ nghiêm ở một phía, vì ta đã đặt ra nó khi nhìn vào các mẫu trắng. Chưa ai hỏi nó về những lần bỏ sót.

## Dời cái vạch {#sec:det-move-line}

Bạn có thể dời cái vạch đến chỗ tốt hơn không? Hãy thử với chính hai cốc ấy:

| Vạch, đơn vị | Báo động giả trong 1000 cốc sạch | Bỏ sót trong 1000 cốc có 1,0 µg/L |
| ---: | ---: | ---: |
| 40,0 | 500 | 23 |
| 42,0 | 159 | 159 |
| 43,3 | 50 | 361 |
| 44,0 | 23 | 500 |
| 46,0 | 1 | 841 |

Đi xuống theo bảng, một cột giảm và cột kia tăng. Không cái vạch nào trên đời làm cho cả hai cùng nhỏ, chừng nào hai ngọn đồi còn đứng nguyên chỗ. **Dời cái vạch thì bạn không xoá được cái sai. Bạn đổi cái sai này lấy cái sai kia.**

Vậy cái gì giúp được? Kéo hai ngọn đồi ra xa nhau, hoặc làm cho chúng hẹp lại. Muốn kéo xa, bạn cần nhiều chất hơn, hoặc một cái máy có đường chuẩn dốc hơn. Muốn làm hẹp, bạn cần ít nhiễu hơn, và bạn đã biết một cách: lấy trung bình của nhiều số đọc (@law:sca-mean-of-many). Trên bản web, bạn làm được việc này trong @fig:det-two-hills. Với trung bình của chín số đọc, độ phân tán giảm từ 2 xuống 0,67. Giờ hãy đặt vạch ở 42, chính giữa hai ngọn đồi. Trong 740 cốc sạch có một cốc báo động, và trong 740 cốc có manganese có một cốc bị bỏ sót.

## Cái sai nào tệ hơn? {#sec:det-which-is-worse}

Bảng trên không nói cho bạn biết cái vạch nên ở đâu. Nó không thể nói, vì đây không phải là câu hỏi của hoá học.

Hãy nghĩ đến cái chuông báo khói trong bếp. Một cái nhạy đến mức lát bánh mì nướng nào cũng làm nó kêu. Sau một tuần, có người tháo pin của nó ra. Cái kia điềm tĩnh đến mức nó ngủ trong lúc rèm cửa đang cháy (@fig:det-smoke). Bên trong hai cái là cùng một loại đầu dò. Chỉ có cái vạch là khác.

::: figure fig:det-smoke {fig=a3-03-smoke-alarm width=1}
Hai cái chuông báo có cùng một loại đầu dò. Cái bên trái đặt vạch quá thấp, cái bên phải đặt vạch quá cao.
:::

Cái vạch nào đúng? Điều đó tuỳ vào chỗ một cái sai làm mất gì và ai phải chịu. Một cô y tá đi tìm một bệnh hiếm ở trẻ sơ sinh thì đặt vạch thấp. Một báo động giả tốn thêm một lần xét nghiệm, còn một lần bỏ sót có thể mất một mạng người. Một phòng thí nghiệm mà kết quả của nó sẽ làm một tiệm bánh phải đóng cửa thì đặt vạch cao, và nó đo lại rồi mới lên tiếng.

::: figure fig:det-four-fields {fig=a3-03-two-mistakes-table width=0.9}
Có hai điều có thể đúng, và có hai điều có thể nói ra. Thế là thành bốn ô, và hai ô trong đó là sai.
:::

Hai trong bốn ô của @fig:det-four-fields là câu trả lời đúng. Hãy để ý rằng bạn không bao giờ biết mình đang ở ô nào. Bạn biết hàng, tức là điều bạn đã nói. Còn cột là điều bạn muốn tìm ra.

::: check chk:det-four-stories
@fig:det-check-mistake kể bốn câu chuyện.

1. Chuyện nào là báo động giả, chuyện nào là bỏ sót?
2. Có chuyện nào không thuộc cả hai loại không?
:::

::: figure fig:det-check-mistake {fig=a3-03-check-which-mistake width=1}
Dùng cho @chk:det-four-stories. Bốn câu chuyện, mỗi chuyện có điều có thật và điều được nói ra.
:::

## Cái mẫu nằm đúng trên vạch {#sec:det-on-the-line}

Trong cốc phải có bao nhiêu manganese thì bạn mới tìm ra nó? Gần như ai cũng đoán ngay thế này: bằng đúng lượng ứng với cái vạch. Cái vạch cao hơn mẫu trắng 3,3 đơn vị. Chừng ấy ứng với $3{,}29/4 = 0{,}82$ µg/L. Vậy máy tìm ra 0,82 µg/L.

::: example ex:det-half-at-the-line (Một cốc có 0,82 µg/L)
Một cốc có đúng 0,82 µg/L manganese. Bạn tìm ra nó bao nhiêu lần trong một trăm?

Các số đọc của nó có chỗ giữa ở $40 + 4 \times 0{,}82 = 43{,}3$. Đó chính là cái vạch. Đường cong hình chuông giống nhau ở hai bên chỗ giữa, nên một nửa số đọc cao hơn vạch và một nửa thấp hơn vạch (@fig:det-on-the-line).

*Cứ hai lần thì bạn tìm ra nó một lần.* Bạn cũng có thể tung đồng xu và để máy tắt.

*Có hợp lí không?* Với ít hơn 0,82 µg/L thì máy còn kém đồng xu, và với nhiều hơn thì nó khá hơn. Tại cái vạch chẳng có gì đặc biệt xảy ra. Nó là một chỗ trên một con dốc thoai thoải.
:::

::: figure fig:det-on-the-line {fig=a3-03-sample-on-the-line width=1}
Cốc có 0,82 µg/L. Chỗ giữa của ngọn đồi đứng đúng trên vạch, và một nửa ngọn đồi bị bỏ sót. Một mô hình.
:::

Vậy cái vạch trả lời một câu hỏi: *khi nào tôi nói là có cái gì đó?* Câu hỏi còn lại là: *phải có bao nhiêu thì tôi mới hầu như không bao giờ bỏ sót?* Nó cần một con số thứ hai, và con số thứ hai này mới là con số thuộc về một bản báo cáo.

## Gấp đôi cái vạch {#sec:det-twice}

Hãy cho phép 5 phần trăm bỏ sót, đúng như ta đã cho phép 5 phần trăm báo động giả. Khi ấy ngọn đồi của mẫu phải đứng lui về bên phải đủ xa để chỉ 5 phần trăm của nó nằm phía dưới vạch.

::: derivation der:det-two-times (Vì sao giới hạn cao gấp đôi cái vạch) {lean="none: hai phần của đường cong hình chuông và một phép cộng"}
Hãy đo mọi độ cao từ trung bình của các mẫu trắng.

**Cái vạch.** Nó cắt đi 5 phần trăm ở đầu trên của ngọn đồi mẫu trắng. Vậy nó đứng cao hơn chỗ giữa của ngọn đồi này $1{,}645\,s$.

**Mẫu.** Cái vạch phải cắt đi 5 phần trăm ở đầu *dưới* của ngọn đồi của mẫu. Vậy chỗ giữa của ngọn đồi này đứng cao hơn cái vạch $1{,}645\,s$. Ở đây ta đã dùng điều là hai ngọn đồi rộng bằng nhau. Với một lượng vết thì điều này ổn, vì ánh sáng và nhiễu hầu như không nhiều hơn ở mẫu trắng.

**Cộng lại,** chỗ giữa của mẫu đứng cao hơn mẫu trắng
$$ \qty{1.645}{}\,s + \qty{1.645}{}\,s = \qty{3.29}{}\,s $$
tất cả. Một số 1,645 trả cho báo động giả, số 1,645 kia trả cho bỏ sót.
:::

::: law law:det-limit (Tín hiệu hiếm khi bị bỏ sót) {evidence=lab:det-twenty-blanks lean="none: đây là quy tắc do con người chọn; hệ số là một con số lấy từ đường cong hình chuông"}
Cho cái vạch đứng ở mức tới hạn của @law:det-critical-level, và cho các số đọc của mẫu phân tán như các mẫu trắng. Khi ấy, một mẫu có tín hiệu thật đứng ở
$$ \qty{3.29}{}\,s_\mathrm{B} $$ {#eq:det-limit}
phía trên trung bình của các mẫu trắng thì bị bỏ sót trong 5 phần trăm số lần.
:::

Giờ bạn đã biết "ba lần độ phân tán", điều bạn gặp trong rất nhiều sách, từ đâu mà ra, và cả số 3,3 trong bản hướng dẫn về thuốc [@fdaq2r22024]. Đó là số 3,29 làm tròn. Nhưng hãy cẩn thận. Có người lấy ba lần độ phân tán làm *cái vạch* chứ không làm *giới hạn*, và A1 cũng làm vậy (@eq:cal-limit). Họ được 0,1 phần trăm báo động giả và 50 phần trăm bỏ sót với một mẫu ở đúng giới hạn của họ. Con số gần như nhau mà ý nghĩa thì khác.

| Tên | Trong mô hình của ta | Dùng để làm gì |
| --- | --- | --- |
| Mức tới hạn | 3,3 đơn vị phía trên mẫu trắng, ứng với 0,82 µg/L | Bạn so một *số đọc* với nó rồi quyết định: có tín hiệu hay không. |
| Giới hạn phát hiện | 6,6 đơn vị phía trên mẫu trắng, ứng với 1,6 µg/L | Bạn *hứa* bằng nó: nếu có chừng này thì chúng tôi đã thấy rồi. |

Hãy học hai cái này thành một cặp. Cái thứ nhất là quan toà, và nó xét điều đã đọc được. Cái thứ hai là lời hứa, và nó nói về điều có thể có trong cốc.

::: check chk:det-below-the-limit
Một đồng nghiệp nói: "Giới hạn phát hiện của phương pháp này là 1,6 µg/L. Mẫu này cho 1,1 µg/L, tức là thấp hơn giới hạn. Vậy ta chẳng tìm thấy gì." Sai ở đâu?
:::
