---
title: Quay và gương trong một phép
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/05-turn-and-mirror-in-one.md
source_hash: 5e58099a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần một cái hộp gần như hình lập phương và một cây bút chì. Hãy đánh dấu bốn đỉnh bằng chấm to, sao cho không có hai đỉnh đánh dấu nào ở chung một cạnh. Các chấm ấy là những nguyên tử hydrogen của methane, còn nguyên tử carbon ở chính giữa hộp. Đặt hộp lên bàn.

## Hai bước đều hỏng {#sec:kal-s4}

*Bước một.* Quay hộp một phần tư vòng, 90°, quanh trục thẳng đứng. Cái hộp phủ kín chính nó. Các chấm có phủ lên chính chúng không? Không. Chỗ trước đây có chấm thì bây giờ là đỉnh trống, và chỗ trước đây trống thì bây giờ có chấm. Vậy quay một phần tư vòng là một phép của cái hộp, nhưng không phải là phép của methane.

*Bước hai.* Hãy hình dung một tấm gương nằm ngang qua chính giữa hộp. Nó đổi các đỉnh trên với các đỉnh dưới. Một chấm ở trên đi thẳng xuống đỉnh nằm ngay dưới nó. Hãy nhìn cái hộp bạn vừa quay: dưới mỗi chấm ở trên là một đỉnh trống, và trên mỗi chấm ở dưới cũng vậy. Sau phép gương, chấm nào cũng nằm vào chỗ vừa rồi không có chấm. Nhưng trước bước này, mọi chấm đều sai chỗ. Vậy bây giờ chúng đúng chỗ!

Hãy so với lúc đầu. Cả bốn chấm đều đứng ở những đỉnh đã đánh dấu từ đầu. *Cùng nhau*, hai bước ấy là một phép của methane, dù riêng từng bước thì không.

::: figure fig:kal-s4 {fig=f7-01-s4-in-two-steps width=1 interactive=s4-in-two-steps}
Phép quay phản xạ của methane. Lúc đầu, bốn đỉnh của hình lập phương có nguyên tử. Sau khi quay 90°, bốn đỉnh kia có nguyên tử, và phân tử không phủ kín chính nó. Sau phép gương vuông góc với trục thì nó phủ kín.
:::

::: example ex:kal-s4-numbers (Cũng việc ấy bằng con số)
Đặt nguyên tử carbon ở điểm không và dựng trục thẳng đứng theo $z$. Bốn đỉnh có hydrogen là
$$ (1, 1, 1), \quad (1, -1, -1), \quad (-1, 1, -1), \quad (-1, -1, 1). $$

*Phép quay* 90° đưa $(x, y, z)$ đến $(-y, x, z)$. Vậy (1; 1; 1) đến (−1; 1; 1). Vị trí này không có trong danh sách.

*Phép gương* đưa $z$ đến $-z$. Ta đến (−1; 1; −1), và đó là vị trí thứ ba của danh sách.

Hãy làm như thế với những đỉnh kia. (1; −1; −1) đến (1; 1; −1) rồi đến (1; 1; 1). (−1; 1; −1) đến (−1; −1; −1) rồi đến (−1; −1; 1). (−1; −1; 1) đến (1; −1; 1) rồi đến (1; −1; −1). Sau bước một, không vị trí nào có trong danh sách. Sau bước hai, cả bốn đều có.
:::

::: definition def:kal-improper (Phép quay phản xạ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Quay kèm gương, $S_n$, là một phép gồm hai phần: quay $360°/n$ quanh một trục, và soi qua tấm gương đi qua tâm, vuông góc với trục ấy. Vật phải phủ kín chính nó lúc *kết thúc*. Ở giữa chừng thì không cần. Tên trong sách là **phép quay phản xạ**.
:::

Ở đây, làm phần nào trước cũng được. Soi gương trước rồi quay sau, bạn vẫn đến đúng chỗ ấy: phép quay chỉ đổi $x$ và $y$, còn phép gương chỉ đổi $z$.

Làm $S_4$ hai lần thì được gì? Hai lần một phần tư vòng là nửa vòng. Hai lần qua cùng một tấm gương thì triệt tiêu nhau. Vậy $S_4$ hai lần là phép quay $C_2$, và phép này của methane thì tay bạn làm được. Ba lần thì lại là một phép quay phản xạ, với chiều quay ngược lại. Bốn lần là $E$.

::: example ex:kal-methane-s4 (Sáu phép quay phản xạ)
Trong cái hộp, trục có thể đi qua chính giữa mặt trên và mặt dưới, mặt trái và mặt phải, hoặc mặt trước và mặt sau. Vậy có ba trục.

Trên mỗi trục ta có $S_4$, rồi $S_4$ hai lần tức là $C_2$, rồi $S_4$ ba lần, rồi $E$. Trong đó có hai phép quay phản xạ bậc 4: phép thứ nhất và phép thứ ba.

Vậy methane có $3 \times 2 = 6$ phép $S_4$.
:::

Methane có tất cả 24 phép. Đến đây bạn đã gặp ba loại, những loại còn lại nằm trong @exr:kal-methane-all.

Một mẩu giấy cũng có phép này. Hãy hình dung một hình vuông có cái vạt hẹp ở mỗi cạnh. Vạt nào cũng nằm ở đầu bên phải của cạnh, khi bạn nhìn cạnh ấy từ phía ngoài. Gấp các vạt lần lượt lên và xuống: lên, xuống, lên, xuống.

::: figure fig:kal-flaps {fig=f7-01-paper-with-four-flaps width=1}
Một hình vuông bằng giấy có bốn vạt, hai vạt lên và hai vạt xuống. Quay một phần tư vòng đưa mỗi vạt chỉ lên đến chỗ của một vạt chỉ xuống. Rồi phép gương trong mặt phẳng tờ giấy sửa lại cho đúng.
:::

Vật này có $S_4$, mà không có gương nào, cũng không có tâm. Các phép của nó là $E$, $S_4$, $C_2$ và $S_4$ ba lần: bốn phép. Ở Chương 3, bạn làm vật này và cầm nó trước một tấm gương thật. Ở đó, nó sẽ cho bạn thấy một điều mà lúc này có lẽ bạn chưa tin.

## Những bậc khác {#sec:kal-sn}

$S_1$ là gì? Quay 360° thì chẳng đổi gì, và chỉ còn lại phép gương. Vậy $S_1$ là một phép gương, không cần tên riêng.

Còn $S_2$? Quay nửa vòng đổi dấu của $x$ và $y$, phép gương đổi dấu của $z$. Cả ba dấu đều đổi. Ta đã thấy điều này ở @eq:kal-inversion.

::: proposition prop:kal-s-one-two (Hai người quen cũ) {lean="none: đọc từ dấu của ba toạ độ"}
$S_1$ là phép gương $\sigma$, còn $S_2$ là phép nghịch đảo $i$.
:::

Vậy các phép $S_n$ là một nhà, và phép gương với phép nghịch đảo là hai thành viên đầu tiên. Từ $n = 3$ trở đi, phép quay phản xạ là một phép có tên riêng.

::: figure fig:kal-sn-table {fig=f7-01-s1-s2-s3 width=1}
Các phép quay phản xạ bậc 1, 2, 3, 4 và 6, cùng với những gì nằm trên cùng trục ấy và một phân tử cho mỗi bậc.
:::

Trong bảng, bậc 3 khác với bậc 4 và bậc 6. Hãy lấy $\ce{BF3}$, một phân tử phẳng có trục bậc 3 vuông góc với mặt phẳng của nó. Ở đây, riêng phép quay 120° đã là một phép, và riêng phép gương trong mặt phẳng cũng thế. Vậy cả hai gộp lại là một phép thì chẳng có gì lạ. Với $S_3$, lúc nào cũng vậy. Hãy làm nó ba lần: các góc quay cộng lại thành 360°, và ba lần gương còn lại một lần gương. Vậy phép gương có trong danh sách. Hãy làm bốn lần: 480° là 120°, và bốn lần gương triệt tiêu nhau. Vậy phép quay cũng có trong danh sách.

Với bậc chẵn thì không suy ra được như thế, methane cho ta thấy điều ấy. Ví dụ thứ hai là ethane. Ở dạng bền nhất, ba nguyên tử hydrogen phía trước đứng vào khe giữa ba nguyên tử phía sau. Hãy nhìn dọc theo liên kết giữa hai nguyên tử carbon: sáu nguyên tử hydrogen cách nhau 60°, trước, sau, trước, sau.

::: figure fig:kal-s6 {fig=f7-01-s6-of-ethane width=1 interactive=s6-of-ethane}
Ethane nhìn dọc theo liên kết C-C và nhìn từ bên. Quay 60° đưa ba nguyên tử phía trước vào các khe, là chỗ chỉ dành cho nguyên tử phía sau. Tấm gương vuông góc với liên kết đổi trước thành sau.
:::

Quay 60° không phải là phép của ethane. Phép gương vuông góc với liên kết cũng không. Gộp lại thì chúng là $S_6$. Hãy làm nó ba lần: $3 \times 60°$ là nửa vòng, và còn lại một lần gương. Đó là phép nghịch đảo. Vậy ethane có tâm, ở chính giữa liên kết. Có lẽ bạn đã tìm ra điều này ở @fig:kal-has-centre.

## Năm loại phép {#sec:kal-five}

Đây là toàn bộ danh sách. Nó nằm gọn trên một trang, và trang này là bảng chú giải cho mọi hình của tập sách.

::: figure fig:kal-five {fig=f7-01-five-kinds-page width=1}
Năm loại phép và kí hiệu của chúng. Phép quay màu xanh lam với dấu tô đặc, phép gương màu cam với nét đứt, phép nghịch đảo màu tím với vòng tròn rỗng, phép quay phản xạ màu xanh lục với dấu rỗng, còn "không làm gì" màu xám.
:::

Có loại thứ sáu không? Với một vật có chỗ kết thúc, như một phân tử, thì không. Phép nào của vật ấy cũng để yên điểm chính giữa, mà một phép giữ yên một điểm thì là phép quay, hoặc phép quay kèm gương. Ở đây chúng tôi chỉ nêu điều ấy ra. Với một hoa văn trải ra không có chỗ dừng thì còn những loại khác, chẳng hạn bước một bước sang bên. Chương 13 có những phép ấy.

::: check chk:turn-and-mirror-in-one
1. Hãy quay cái hộp có dấu một phần tư vòng quanh trục đi qua mặt trái và mặt phải, rồi soi qua tấm gương vuông góc với trục này. Chấm nào cũng tìm được một chỗ có dấu chứ?
2. Một phân tử có $S_6$. Trên cùng trục ấy chắc chắn có những phép nào khác?
3. Hãy đánh dấu cả tám đỉnh của hộp. $S_4$ có còn là một phép không? Phép quay một phần tư vòng thì sao?
4. Một người bạn viết: "Methane không có trục bậc bốn nên không có $S_4$." Câu ấy thiếu chữ gì?
:::
