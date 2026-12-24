---
title: Các phép quay
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/02-turns.md
source_hash: 3f922c92
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên gạch, một hộp chè, một bao diêm: hãy cầm lấy một thứ và quay sao cho trông nó vẫn như cũ. Có ba cách làm được, và chỉ ba. Mỗi lần như thế, bạn cầm ở đâu?

## Trục và bậc của trục {#sec:kal-axis}

Bạn cầm ở chính giữa hai mặt đối nhau. Đường thẳng nối hai đầu ngón tay là *trục*. Viên gạch có ba trục, mỗi trục đi qua một cặp mặt. Quanh trục nào cũng phải quay nửa vòng.

::: figure fig:kal-brick {fig=f7-01-brick-three-half-turns width=1}
Một viên gạch và ba trục. Quanh mỗi trục chỉ có phép quay nửa vòng là khớp. Dấu nhỏ ở đầu trục là một hình thấu kính, kí hiệu của bậc hai.
:::

*Bậc* của một trục cho biết bao nhiêu bước bằng nhau thì đủ một vòng, nếu sau mỗi bước vật lại phủ kín chính nó. Với trục bậc $n$, một bước là $360°/n$, và ta viết phép quay ấy là $C_n$. Quay nửa vòng là $C_2$, quay một phần ba vòng là $C_3$, quay một phần tư vòng là $C_4$. Chữ C lấy từ "cyclic", nghĩa là đi vòng.

::: figure fig:kal-order {fig=f7-01-turn-of-order-n width=1}
Các trục bậc 2, 3, 4 và 6, nhìn từ bên và nhìn từ trên. Dấu tô đặc ở đầu trục có số góc bằng bậc của trục, riêng bậc 2 thì là hình thấu kính.
:::

Ta quay theo chiều nào? Hãy cho trục chỉ thẳng vào mắt bạn. Khi đó, ta quay *ngược chiều kim đồng hồ*. Đó là chiều của @sec:vec-turn, và ta giữ nó trong cả tập. Khi lập danh sách mọi phép thì chiều quay không quan trọng lắm, vì một phần ba vòng sang trái và một phần ba vòng sang phải đều có trong danh sách. Nó sẽ quan trọng khi bạn làm hai phép liên tiếp.

::: figure fig:kal-ammonia-spin {fig=f7-01-spin-ammonia-by-thirds width=1 interactive=spin-ammonia-by-thirds}
Ammonia trên trục của mình. Ở 120° và ở 240°, mỗi nguyên tử hydrogen đứng vào chỗ cũ của một nguyên tử khác. Ở những góc khác, ba nguyên tử không phủ lên các chỗ cũ, vẽ bằng những vòng tròn.
:::

Trong ammonia, trục đi qua nguyên tử nitơ và qua chính giữa tam giác của ba nguyên tử hydrogen. Bậc là 3. Ở @ex:vec-turn-ammonia, bạn đã quay các nguyên tử này bằng những con số, và mỗi con số của một nguyên tử hydrogen đã thành con số của nguyên tử kế tiếp.

Nước có một trục bậc 2 chia đôi góc của phân tử. Còn carbon dioxide, một phân tử thẳng, thì sao? Hãy quay nó quanh đường thẳng qua ba nguyên tử, góc nào tuỳ bạn. Không nguyên tử nào nhúc nhích. Trục như thế không có bậc. Ta viết $C_\infty$, nghĩa là "quay góc nào cũng được". Đó là cái đĩa ở đầu chương.

## Một trục, nhiều phép {#sec:kal-one-axis}

Đến đây phải cẩn thận với từ ngữ. Trục của ammonia là *một* đường thẳng. Nhưng có hai phép quay quanh trục ấy, 120° và 240°. Đó là hai phép, vì nguyên tử hydrogen có dấu dừng ở hai chỗ khác nhau. Phép thứ hai là phép thứ nhất làm hai lần, nên ta viết $C_3^2$. Làm $C_3$ ba lần thì được $E$.

::: definition def:kal-element (Nơi làm một phép) {lean="none: một định nghĩa, không có gì để chứng minh"}
Đường thẳng mà vật quay quanh, mặt phẳng của một tấm gương, hay điểm mà mọi thứ đi xuyên qua, là **yếu tố đối xứng** của phép. Phép là việc bạn *làm*. Yếu tố là *nơi* bạn làm việc ấy.
:::

::: figure fig:kal-element {fig=f7-01-element-and-move width=1}
Một yếu tố và ba phép. Trục là thứ mà bạn chỉ tay vào được. Các phép là việc bạn làm quanh trục: không gì cả, một phần ba vòng, hai phần ba vòng.
:::

Trục bậc sáu cho thấy bao nhiêu phép có thể nằm trên một đường thẳng. Ngôi sao sáu nhánh trùng lại chính nó sau 60°, 120°, 180°, 240° và 300°. Nhưng 120° là một phần ba vòng, nên phép quay thứ hai có cái tên ngắn hơn: $C_3$. Phép thứ ba là nửa vòng, $C_2$. Phép thứ tư là $C_3^2$. Chỉ phép đầu và phép cuối cần đến số 6, và tên của chúng là $C_6$ và $C_6^5$.

::: figure fig:kal-six-turns {fig=f7-01-one-axis-many-moves width=0.85}
Các phép quay của một trục bậc sáu trên mặt đồng hồ. Hai phép có bậc sáu, hai phép có bậc ba và một phép có bậc hai. "Không làm gì" đứng ở trên cùng.
:::

Vậy một vật đã có trục bậc sáu thì trên cùng đường thẳng ấy cũng có một trục bậc ba và một trục bậc hai. Bạn được chúng mà không mất gì. Ở đó có trục bậc bốn không? Không, vì 90° không nằm trong các bước 60°.

::: pitfall pit:kal-count-moves (Hãy đếm phép, đừng đếm trục)
"Ammonia có một trục nên có một phép quay." Trục thì một, nhưng phép quay thì hai, và thêm $E$ là ba. Nếu con số của bạn cho một vật nhỏ quá, trước hết hãy xem lại các trục từ bậc ba trở lên. Một trục bậc $n$ đem đến $n - 1$ phép quay.
:::

## Mọi phép quay của hình lập phương {#sec:kal-cube}

Hãy lấy một cái hộp gần như hình lập phương và giữ nó giữa hai ngón tay. Có ba kiểu giữ khác nhau để hộp quay xong lại phủ kín chính nó.

::: figure fig:kal-cube-axes {fig=f7-01-axes-of-the-cube width=1 interactive=axes-of-the-cube}
Các trục của hình lập phương, mỗi lần một loại: qua tâm hai mặt, qua hai đỉnh, và qua trung điểm hai cạnh.
:::

Kiểu giữ qua hai mặt thì ai cũng tìm ra đầu tiên, còn kiểu giữ qua hai đỉnh đối nhau thì hay bị quên. Hãy giữ hộp ở hai đỉnh và nhìn dọc theo đường nối hai ngón tay. Dưới mỗi ngón tay có ba cạnh gặp nhau. Vậy quay một phần ba vòng thì khớp.

::: example ex:kal-cube-turns (Hai mươi bốn phép quay)
Hãy đếm theo chỗ đặt ngón tay.

| Ngón tay đặt ở | Số trục | Phép quay trên mỗi trục | Tổng số phép quay |
| --- | --- | --- | --- |
| hai mặt | $6/2 = 3$ | 90°, 180°, 270° | 9 |
| hai đỉnh | $8/2 = 4$ | 120°, 240° | 8 |
| hai cạnh | $12/2 = 6$ | 180° | 6 |

Thêm "không làm gì", hình lập phương có $1 + 9 + 8 + 6 = 24$ phép quay.

*Đếm theo cách thứ hai.* Đặt hộp lên bàn. Mặt nào trong 6 mặt cũng có thể nằm dưới, và với mỗi mặt có 4 cách xoay hộp trên bàn. Như thế là $6 \times 4 = 24$. Hai cách đếm khớp nhau, vậy ta không quên trục nào.
:::

Cách thứ hai không chỉ hợp với hình lập phương. Hãy hỏi một phần của vật có thể đến những chỗ nào, rồi hỏi phần còn lại theo được mấy cách. Với viên gạch: một trong 2 mặt giống nhau nằm dưới, và có 2 cách xoay gạch trên bàn, nên viên gạch có 4 phép quay. Đó là $E$ và ba phép quay nửa vòng, như trong @fig:kal-brick.

::: figure fig:kal-which-order {fig=f7-01-check-which-order width=1 interactive=check-which-order}
Cho phần tự kiểm tra: boron trifluoride và phosphorus pentafluoride, trước hết nhìn từ bên, rồi nhìn dọc theo trục.
:::

::: check chk:turns
1. Hãy nhìn @fig:kal-which-order. Trong $\ce{BF3}$ và trong $\ce{PF5}$, trục chỉ thẳng vào bạn có bậc mấy?
2. $\ce{BF3}$ có trục nào khác không? Bạn cầm ở đâu thì quay được nửa vòng?
3. Trên một trục bậc bốn có những phép quay nào? Hãy gọi mỗi phép bằng tên ngắn nhất.
4. Một cây bút chì sáu cạnh chưa gọt, hai đầu trông như nhau. Nó có mấy phép quay?
:::

Mọi phép ở đây đều làm được bằng tay. Loại phép tiếp theo thì không.
