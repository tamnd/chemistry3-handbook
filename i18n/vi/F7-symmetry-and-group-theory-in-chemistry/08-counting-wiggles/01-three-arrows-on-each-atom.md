---
title: Ba mũi tên trên mỗi nguyên tử
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/01-three-arrows-on-each-atom.md
source_hash: 9db670f3
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đếm được một thứ không bao giờ đứng yên? Bạn đừng chạy theo nó. Bạn đếm xem cần viết ra bao nhiêu con số để nói mọi thứ đang ở đâu. Một con ruồi trong phòng cần ba số: cách bức tường bên trái bao xa, cách bức tường phía trước bao xa, và cao bao nhiêu. Mỗi nguyên tử cũng cần ba số.

## Chín con số cho nước {#sec:wig-three-each}

Hãy đặt ba mũi tên lên mỗi nguyên tử của nước, dọc theo $x$, $y$ và $z$ (@fig:wig-three-arrows). Nguyên tử có thể đi một chút dọc theo từng mũi tên, và mọi bước nhỏ đều là tổng của ba bước ấy. Ba nguyên tử, mỗi nguyên tử ba mũi tên, là chín. Bạn cho tôi chín con số, và tôi biết mỗi nguyên tử đã đi tới đâu.

::: figure fig:wig-three-arrows {fig=f7-08-three-arrows-each width=1 interactive=three-arrows-each}
Nước với ba mũi tên trên mỗi nguyên tử. Ba kiểu rung của nó, chuyến bay và cú lộn vòng của nó, tất cả đều ghép từ chín mũi tên này.
:::

::: definition def:wig-freedom (Bậc tự do của phân tử) {lean="none: một định nghĩa, không có gì để chứng minh"}
Mỗi con số mà bạn cần để nói mọi nguyên tử của một phân tử ở đâu là một **bậc tự do của phân tử**. Một phân tử có $N$ nguyên tử thì có $3N$ bậc tự do.
:::

Chín bậc này không phải là chín dao động. Hãy tưởng tượng cả ba nguyên tử cùng bước một bước như nhau sang phải. Phân tử đã sang một chỗ khác trong phòng, và không liên kết nào nhận ra điều gì. Không lò xo nào kéo nó về. Bước theo $y$ và bước theo $z$ cũng thế. Việc dời chỗ đã dùng hết ba trong số chín.

Bây giờ hãy quay cả phân tử một chút quanh một trục. Các nguyên tử có đi, nhưng lần này cũng không liên kết nào dài ra và không góc nào mở ra. Có ba trục vuông góc với nhau, và phép quay quanh mọi trục khác ghép được từ các phép quay nhỏ quanh ba trục ấy. Vậy lại hết ba bậc nữa. Còn lại $9 - 3 - 3 = 3$, và đó là phần mà phân tử đổi hình dạng. Ở đây các liên kết kéo về, và ở đây mới có cái để rung.

::: figure fig:wig-sorted {fig=f7-08-travel-turn-and-shake width=1 interactive=travel-turn-and-shake}
Chín cách chuyển động của nước, đã xếp loại: ba cách dời chỗ, ba cách quay và ba cách rung.
:::

Số cách dời chỗ và quay có phải lúc nào cũng là sáu không? Câu hỏi này đáng để tính vài dòng, vì với một số phân tử, câu trả lời là không.

::: derivation der:wig-three-n-minus-six (Còn lại bao nhiêu cách để rung) {lean="none: tổng của một phép dời và một phép quay nhỏ, và câu hỏi khi nào tổng ấy bằng 0"}
*Một phân tử giữ nguyên hình dạng.* Hãy dời nó đi một mũi tên nhỏ $\mathbf{t}$ và quay nó một góc nhỏ quanh một trục nào đó. Cho $\boldsymbol{\omega}$ là mũi tên nằm dọc theo trục ấy, dài bằng góc quay tính bằng radian. Khi đó nguyên tử ở $\mathbf{r}$ bước một bước nhỏ
$$ \mathbf{u} = \mathbf{t} + \boldsymbol{\omega} \times \mathbf{r} . $$ {#eq:wig-stiff}
Tích có dấu chéo là tích của @def:vec-cross: bước đi vuông góc với trục, và nguyên tử càng xa trục thì bước càng lớn. Công thức có sáu con số, ba trong $\mathbf{t}$ và ba trong $\boldsymbol{\omega}$.

*Có cách nào trong sáu cách ấy không làm gì cả không?* Nếu có, mọi nguyên tử đều có $\mathbf{u} = 0$, dù $\mathbf{t}$ và $\boldsymbol{\omega}$ không cùng bằng 0. Lấy hai nguyên tử rồi trừ: $\boldsymbol{\omega} \times (\mathbf{r}_1 - \mathbf{r}_2) = 0$. Vậy $\boldsymbol{\omega}$ phải nằm dọc theo đường thẳng nối nguyên tử này với nguyên tử kia, và điều đó đúng với *mỗi* cặp nguyên tử. Nếu có ba nguyên tử không nằm trên một đường thẳng, thì không thể như thế. Khi đó cả sáu cách đều có thật, và còn lại
$$ 3N - 6 \ \text{ dao động.} $$

*Một phân tử thẳng.* Khi mọi nguyên tử nằm trên một đường thẳng, có một phép quay không làm gì cả: phép quay quanh chính đường thẳng ấy. Chỉ năm trong sáu cách là có thật, và còn lại
$$ 3N - 5 \ \text{ dao động.} $$
:::

Đừng học thuộc $3N - 6$ như học một số điện thoại. Hãy nói "tất cả, bỏ dời chỗ, bỏ quay", và bạn sẽ không bao giờ quên với phân tử thẳng thì phải đổi về phía nào.

## Phân tử thẳng quay theo hai cách {#sec:wig-straight}

Kẹp một cây bút chì giữa hai lòng bàn tay rồi lăn nó. Hàng chữ trên bút chạy vòng quanh, nhưng thân bút vẫn nằm nguyên chỗ cũ. Trong phép đếm của ta, nguyên tử là một điểm, và các điểm trên một đường thẳng thì không có hàng chữ nào. Vậy với carbon dioxide, phép quay quanh đường thẳng của chính nó hoàn toàn không phải là một chuyển động (@fig:wig-straight). Còn lại hai phép quay, và $9 - 3 - 2 = 4$. Tập F1 đã tìm ra cũng bốn dao động ấy bằng một cách khác: hai dao động kéo dãn, và một dao động uốn theo hai hướng (@fig:eig-co2-modes).

::: figure fig:wig-straight {fig=f7-08-straight-molecule-turns-twice width=1 interactive=straight-molecule-turns-twice}
Carbon dioxide và ba trục của nó, màu xanh. Ở hình thứ hai, trục chĩa thẳng vào bạn, nên bạn chỉ thấy cái vòng xanh quanh nguyên tử carbon. Các mũi tên sẫm là bước đi của hai nguyên tử oxygen. Dấu chấm trong vòng tròn là bước về phía bạn, và dấu chéo trong vòng tròn là bước ra xa bạn. Hai phép quay làm hai nguyên tử oxygen chuyển động. Phép quay quanh đường thẳng của phân tử không làm gì chuyển động cả.
:::

Vậy số dao động phụ thuộc vào số nguyên tử và vào một câu hỏi: tất cả có nằm trên một đường thẳng không? Ngoài ra không còn gì đáng kể. Liên kết khoẻ hay yếu, nguyên tử nặng hay nhẹ, những điều ấy không làm con số này thay đổi.

::: figure fig:wig-by-atoms {fig=f7-08-count-by-atoms width=1}
Tám phân tử và phép đếm của chúng. Mỗi bước sang phải lấy đi một ít.
:::

::: figure fig:wig-check-how-many {fig=f7-08-check-how-many-shakes width=1}
Cho phần tự kiểm tra: mỗi phân tử trong năm phân tử này có bao nhiêu dao động?
:::

## Dao động thuộc về cả phân tử {#sec:wig-whole}

Ý nghĩ tiếp theo trông tự nhiên đến mức nó có hẳn một chỗ riêng ở đây.

::: figure fig:wig-own-band {fig=f7-08-each-bond-its-own-band width=1}
Bức tranh sai và bức tranh đúng. Bên trái, mỗi liên kết của carbon dioxide có một lò xo và một dải riêng. Bên phải, cả hai liên kết đều góp mặt trong mỗi kiểu rung.
:::

::: misconception mis:wig-one-bond-one-band (Mỗi liên kết có dải riêng)
**Ý nghĩ ấy:** "Carbon dioxide có hai liên kết. Một liên kết rung ở chỗ thứ nhất, liên kết kia rung ở chỗ thứ hai."

**Sự thật:** Hai liên kết bằng nhau. Nếu mỗi liên kết rung riêng một mình, cả hai sẽ rung ở *cùng một* chỗ. Nhưng các dao động kéo dãn đo được nằm ở 1333 và 2349 cm⁻¹, cách xa nhau. Hai liên kết chung nhau nguyên tử carbon, nên liên kết này làm gì thì liên kết kia cảm thấy. Những kiểu giữ được hình dạng của mình là "cả hai cùng nhau" và "cái này ngược cái kia" (@sec:eig-co2). Một dải thuộc về một kiểu rung của mọi nguyên tử.

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Rất dễ mắc nó, vì các bảng hay viết "dải C=O", như thể có một dải nằm trên một liên kết. Với một liên kết rung nhanh hơn hẳn các liên kết bên cạnh, nói như vậy là đủ tốt (@sec:wig-close-pair).

**Một phép thử cho chính bạn.** Nước có hai liên kết bằng nhau và hai dải kéo dãn. Liên kết nào có dải ở 3657? Nếu bạn không nói được là liên kết nào, thì câu hỏi đã sai.
:::

Xin nhớ một điều về cách dùng từ: trong chương này, khi nói *một dao động*, chúng tôi muốn nói một mode chuẩn (@def:eig-mode). Mọi nguyên tử dao động với một tần số và cùng đi qua vị trí cân bằng của mình. Mọi cách rung khác đều là hỗn hợp của những kiểu như thế, giống như cảnh lộn xộn ngoài sân chơi.

::: check chk:wig-how-many
1. Năm phân tử trong @fig:wig-check-how-many có bao nhiêu dao động? Phân tử nào cần số 5?
2. $3N$ con số của một nguyên tử argon đứng một mình dùng để làm gì? Nó có bao nhiêu dao động?
3. Nitơ, $\ce{N2}$, có hai nguyên tử. Bạn phải lấy công thức nào, và công thức kia cho kết quả gì?
4. Một người bạn nói: "Ethene có năm liên kết, vậy nó có năm dao động." Nó có bao nhiêu dao động, và người bạn quên mất điều gì?
:::
