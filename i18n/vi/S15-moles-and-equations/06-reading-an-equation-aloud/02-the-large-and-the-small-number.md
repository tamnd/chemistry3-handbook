---
title: Số viết to và số viết nhỏ
source: content/S15-moles-and-equations/06-reading-an-equation-aloud/02-the-large-and-the-small-number.md
source_hash: 0d674fc6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy viết 2 H₂O. Trong đó có hai con số, và cả hai đều là 2. Thế nhưng chúng nói hai điều khác nhau.

## Hai công việc {#sec:lou-two-jobs}

::: figure fig:lou-two-kinds-of-numbers {fig=s15-06-two-kinds-of-numbers width=1}
Số viết to đếm các phân tử. Số viết nhỏ thuộc về bản thiết kế của từng phân tử.
:::

Số 2 viết nhỏ là một phần của tên. Nó cho biết một phân tử nước được ghép như thế nào: hai nguyên tử H và một nguyên tử O. Số 2 viết to thì để đếm. Nó cho biết có hai phân tử như thế.

::: definition def:lou-coefficient (Hệ số) {lean="none: tên của một con số trong một dòng, không có gì để chứng minh"}
Số viết to đứng trước một công thức là **hệ số** của công thức ấy. Nó đếm xem có bao nhiêu hạt loại này tham gia. Khi không viết số nào thì hệ số là 1.
:::

Muốn đếm nguyên tử, hãy nhân. Trong 3 CO₂ có ba phân tử. Mỗi phân tử có một C và hai O. Vậy có ba nguyên tử C, và 3 × 2 = 6 nguyên tử O.

## Chỉ số viết to được đổi {#sec:lou-only-large}

Hãy thử viết phản ứng của hydrogen với oxygen. Bạn biết các chất, nên bạn biết công thức của chúng:

H₂ + O₂ → H₂O.

Hãy đếm. Bên trái có hai nguyên tử O, bên phải có một. Thiếu một nguyên tử O. Không thể như thế được, vì không có gì mất đi.

Bạn được làm gì? Bạn được thêm cả phân tử, vào bên trái hay bên phải. Bạn không được sửa một phân tử. @fig:lou-balance-the-boxes làm việc ấy từng bước một.

::: figure fig:lou-balance-the-boxes {fig=s15-06-balance-the-boxes width=1 interactive=balance-the-boxes}
Hai cái hộp, trước và sau. Mỗi bước có thêm một phân tử trọn vẹn đi vào, cho đến khi mọi nguyên tử đều khớp.
:::

::: example ex:lou-water (Hydrogen, oxygen và nước)
**Bằng lời.** Thêm phân tử cho đến khi mỗi loại nguyên tử có số lượng như nhau ở hai bên.

**Bước 1.** H₂ + O₂ → H₂O. Số nguyên tử O là 2 và 1. Lấy hai phân tử nước: H₂ + O₂ → 2 H₂O.

**Bước 2.** Bây giờ nguyên tử O đã khớp, 2 và 2. Nhưng số nguyên tử H là 2 và 4. Lấy hai phân tử hydrogen: 2 H₂ + O₂ → 2 H₂O.

**Kiểm tra.** H: 2 × 2 = 4 và 2 × 2 = 4. O: 2 và 2 × 1 = 2. Tất cả đều khớp.
:::

Một phương trình mà mọi nguyên tử đều khớp là phương trình *đã cân bằng*. Một cái bảng nhỏ giúp bạn thấy khi nào mình đến đích. @fig:lou-count-table có một dòng cho mỗi loại nguyên tử.

::: figure fig:lou-count-table {fig=s15-06-count-table width=1}
Phép đếm cho ba bước. Khi hai bên bằng nhau ở mọi dòng, phương trình đã cân bằng.
:::

::: law law:lou-balance (Cách cân bằng một phương trình) {lean="none: một cách làm, không có gì để chứng minh"}
1. Viết đúng công thức của từng chất. Từ lúc này, không số viết nhỏ nào được đổi.
2. Đếm từng loại nguyên tử ở hai bên.
3. Đổi một số viết to, rồi đếm lại.
4. Dừng khi mọi loại nguyên tử đều khớp. Sau đó xem có thể chia tất cả các số viết to cho cùng một số không.
:::

Bước cuối giữ cho dòng chữ ngắn gọn. 4 H₂ + 2 O₂ → 4 H₂O cũng khớp. Nhưng đó vẫn là câu chuyện cũ, kể hai lần.

::: example ex:lou-small-number-changed (Một ví dụ có lỗi)
Một học sinh có H₂ + O₂ → H₂O. Bên phải thiếu một nguyên tử O. Thế là bạn ấy viết một số 2 nhỏ vào đó:

H₂ + O₂ → H₂O₂.

**Phép đếm.** H: 2 và 2. O: 2 và 2. Khớp.

**Sai ở đâu?** H₂O₂ là một chất khác. Tên của nó là hydrogen peroxide (hiđro peoxit). Bây giờ dòng chữ kể một câu chuyện không hề xảy ra, vì sản phẩm là nước.

**Đã sửa.** Để nguyên H₂O, và đổi các số viết to: 2 H₂ + O₂ → 2 H₂O.
:::

::: figure fig:lou-never-the-small-one {fig=s15-06-never-the-small-one width=1}
Thêm một quả bóng vào phân tử là thành chất khác. Bạn uống được một cốc nước, còn hydrogen peroxide thì không ai được uống.
:::

::: misconception mis:lou-small-numbers (Đổi một số viết nhỏ là khớp)
*"Bây giờ mọi nguyên tử đều khớp, nên phương trình đúng."* Chúng phải khớp, và các chất cũng phải giữ nguyên. @sec:lou-only-large cho thấy điều gì xảy ra khi một số viết nhỏ bị đổi.

Lỗi này hay gặp. Trong một nghiên cứu năm 2025, 239 học sinh ở Cameroon, từ 13 đến 19 tuổi, đọc một câu kể về một phản ứng. Sản phẩm của nó là nước, H₂O, và lưu huỳnh (sulfur), S. Các em phải chọn phương trình đúng trong một danh sách. Một nửa số em tìm ra. Nhưng khoảng một phần ba chọn một dòng có H₂O₂ hoặc S₃. Ở đó mọi nguyên tử đều khớp, còn các chất thì sai [@ateba2025].
:::

## Đến lượt bạn {#sec:lou-now-you}

Hãy lấy một cây bút chì. @fig:lou-four-to-balance có bốn phương trình với những chỗ trống. Khi chưa nhìn ra ngay các con số, hãy vẽ các phân tử thành những quả bóng.

::: figure fig:lou-four-to-balance {fig=s15-06-four-to-balance width=1}
Bốn phương trình để cân bằng. Chỗ nào cần số 1 thì bạn có thể để trống.
:::

::: example ex:lou-ammonia (Phương trình thứ hai)
N₂ + H₂ → NH₃.

**N trước.** Bên trái có hai, bên phải có một. Lấy 2 NH₃.

**Rồi đến H.** Bây giờ bên phải có 2 × 3 = 6. Bên trái chúng đi thành đôi, nên lấy 3 H₂.

**Kết quả.** N₂ + 3 H₂ → 2 NH₃. Kiểm tra: N 2 và 2, H 6 và 6.
:::

::: check chk:the-large-and-the-small-number
1. Ba phương trình còn lại trong @fig:lou-four-to-balance có những con số nào?
2. Trong @fig:lou-check-balance, hộp bên phải còn trống. Trong đó phải có phân tử nào, và bao nhiêu phân tử? Hãy viết phương trình với các số nguyên nhỏ nhất.
3. Trong 4 NH₃ có bao nhiêu nguyên tử H?
:::

::: figure fig:lou-check-balance {fig=s15-06-check-balance width=1}
Dùng cho câu thứ hai. Mọi phân tử trong hộp bên trái đều phản ứng, và chỉ tạo thành carbon dioxide.
:::
