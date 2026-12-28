---
title: Tổng trên mọi phép
source: content/F7-symmetry-and-group-theory-in-chemistry/10-combining-orbitals/02-a-sum-over-moves.md
source_hash: 13efb31e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba nguyên tử hydrogen của ammonia mang đến ba đám mây tròn, và từ Chương 7 bạn biết rằng bộ này là $\mathrm{A_1} + \mathrm{E}$. Vậy có một tổ hợp đứng yên trong cả sáu phép, và hai tổ hợp làm thành một cặp. Nhưng chúng trông thế nào? Công thức của Chương 7 biết đếm. Nó không biết vẽ.

## Một đám mây thành nhiều {#sec:cmb-one-becomes-many}

Hãy lấy một đám mây, orbital 1s $s_1$ của nguyên tử hydrogen thứ nhất, và làm cả sáu phép với nó. Phép không làm gì để nó ở nguyên chỗ. Một phép quay đưa nó đến nguyên tử thứ hai, phép quay kia đưa nó đến nguyên tử thứ ba. Một cái gương đi qua nguyên tử thứ nhất và để nó yên, còn hai gương kia đưa nó đến nguyên tử thứ ba và thứ hai.

::: figure fig:cmb-one-becomes-many {fig=f7-10-one-becomes-many width=1}
Một đám mây trong sáu phép của ammonia, nhìn từ trên xuống. Nó đến mỗi nguyên tử hai lần.
:::

Bây giờ hãy cộng sáu hình lại. Bạn được $2s_1 + 2s_2 + 2s_3$. Không phép nào làm thay đổi tổng này: phép chỉ đổi chỗ sáu số hạng, mà tổng thì không quan tâm đến thứ tự. Bạn đã gặp mẹo này dưới tên trung bình trên mọi phép (@der:chr-mean-is-fixed). Nó làm ra một thứ xử sự như hàng toàn số 1.

Còn các hàng khác thì sao? Bạn muốn một tổng đổi dấu trong các phép gương, hoặc xử sự như một cặp. Ý tưởng đơn giản hết mức: *đừng tính phép nào cũng với dấu cộng. Hãy tính mỗi phép với đặc biểu của nó.*

::: figure fig:cmb-multiply-and-add {fig=f7-10-multiply-and-add width=1}
Tổng trên các phép, từng dòng một. Dưới mỗi phép là nguyên tử mà đám mây đi đến. Ba dòng ở dưới là các hàng của bảng, và bên phải là tổng.
:::

::: example ex:cmb-ammonia-three (Ba tổ hợp cho ammonia)
*Trước hết hãy viết $s_1$ đi đến đâu.* $E$: $s_1$. $C_3$: $s_2$. $C_3^2$: $s_3$. Ba phép gương: $s_1$, $s_3$, $s_2$.

*Hàng $\mathrm{A_1}$*, với 1; 1; 1: $s_1 + s_2 + s_3 + s_1 + s_3 + s_2 = 2\,(s_1 + s_2 + s_3)$.

*Hàng $\mathrm{A_2}$*, với 1; 1; −1: $s_1 + s_2 + s_3 - s_1 - s_3 - s_2 = 0$.

*Hàng $\mathrm{E}$*, với 2; −1; 0: $2s_1 - s_2 - s_3$.

Tổng cho $\mathrm{A_2}$ chẳng còn gì, và như thế là đúng: bộ này là $\mathrm{A_1} + \mathrm{E}$, trong đó không có $\mathrm{A_2}$. Hàng $\mathrm{E}$ cho một tổ hợp, mà đáng lẽ phải có hai.

*Người bạn.* Hãy bắt đầu từ nguyên tử thứ hai: $2s_2 - s_1 - s_3$. Từ nguyên tử thứ ba: $2s_3 - s_1 - s_2$. Đó là ba hàm, nhưng không phải ba hàm độc lập, vì tổng của chúng bằng 0. Hãy lấy hiệu của hai hàm sau, $3s_2 - 3s_3$. Thừa số không quan trọng, nên người bạn là $s_2 - s_3$.

*Độ dài.* Bình phương của 2; −1; −1 cộng lại được 6, của 0; 1; −1 được 2. Nếu bỏ qua độ xen phủ nhỏ giữa các nguyên tử hydrogen thì ba tổ hợp hoàn chỉnh là
$$ \frac{s_1 + s_2 + s_3}{\sqrt3}, \qquad \frac{2s_1 - s_2 - s_3}{\sqrt6}, \qquad \frac{s_2 - s_3}{\sqrt2} . $$
:::

::: figure fig:cmb-three-from-three {fig=f7-10-three-from-three width=1 interactive=three-from-three}
Ba tổ hợp của các nguyên tử hydrogen trong ammonia. Cỡ của quả cầu là phần đóng góp, và màu là dấu. Tổ hợp thứ nhất thuộc về $\mathrm{a_1}$, còn hai tổ hợp kia là cặp $\mathrm{e}$.
:::

::: figure fig:cmb-another-atom {fig=f7-10-start-from-another-atom width=1}
Cùng một tổng cho $\mathrm{E}$, bắt đầu từ mỗi nguyên tử trong ba nguyên tử. Ba hình cộng lại chẳng còn gì, nên chỉ có hai hình độc lập.
:::

::: figure fig:cmb-wrong-row {fig=f7-10-wrong-row-gives-zero width=0.85}
Tổng cho hàng $\mathrm{A_2}$. Đám mây đến mỗi nguyên tử hai lần, một lần với dấu cộng và một lần với dấu trừ.
:::

## Dụng cụ này và tên của nó {#sec:cmb-projection}

::: derivation der:cmb-projection (Tổng trên các phép) {lean="none: chứng minh trên trang này cho các hàng dấu, và trên trang không bắt buộc cho mọi hàng; nó dùng việc các hàng của bảng vuông góc với nhau"}
Với hàng $i$ có các đặc biểu $\chi_i(R)$ và số đầu tiên $l_i$, hãy lấy
$$ \hat P_i = \frac{l_i}{h} \sum_R \chi_i(R)\, R . $$ {#eq:cmb-projection}

Đây là một **toán tử chiếu**. Nó nhận vào một hàm, và trả lại phần của hàm ấy thuộc về hàng $i$.

**Cái đi ra thuộc về hàng ấy.** Trước hết hãy xem một hàng dấu, ở đó $l_i = 1$. Cho phép $Q$ tác động lên kết quả:
$$ Q\,\hat P_i f = \frac1h \sum_R \chi_i(R)\, QR\,f . $$
Khi $R$ chạy qua mọi phép thì $S = QR$ cũng chạy qua mọi phép, mỗi phép một lần (@prop:mtb-each-once). Các dấu nhân với nhau như các phép, nên $\chi_i(S) = \chi_i(Q)\chi_i(R)$, và $\chi_i(R) = \chi_i(Q)\chi_i(S)$, vì một dấu nhân với chính nó là 1. Vậy
$$ Q\,\hat P_i f = \chi_i(Q)\,\frac1h \sum_S \chi_i(S)\, S\,f = \chi_i(Q)\,\hat P_i f . $$
Phép $Q$ nhân kết quả với $\chi_i(Q)$. Thuộc về hàng $i$ nghĩa là như thế.

**Cái đã ở trong hàng thì ở lại.** Nếu $f$ đã thuộc về hàng này thì $Rf = \chi_i(R) f$, và tổng có $h$ số hạng bằng nhau $\chi_i(R)^2 f = f$. Vậy $\hat P_i f = f$. Thừa số $l_i/h$ có mặt vì điều này.

**Cái ở trong hàng khác bị xoá sạch.** Nếu $f$ thuộc về một hàng dấu khác, hàng $j$, thì tổng là $\frac1h\sum_R \chi_i(R)\chi_j(R)\, f$, và nó bằng 0, vì các hàng vuông góc với nhau.
:::

*Ở đây điều gì được chứng minh?* Hai bước đầu được chứng minh cho mọi hàng dấu. Bước thứ ba dựa vào việc các hàng vuông góc, điều bạn kiểm tra trong từng bảng. Với các hàng $\mathrm{E}$ và $\mathrm{T}$, ba câu ấy cũng đúng. Lí do nằm ở @sec:cmb-optional, và bạn có thể bỏ qua mục đó.

::: definition def:cmb-adapted-combination (Tổ hợp của một hàng) {lean="none: một cái tên"}
Một tổ hợp của những orbital giống nhau trên những nguyên tử giống nhau, thuộc về một hàng của bảng, là **tổ hợp thích ứng đối xứng**. Trong mỗi phép của phân tử, nó làm đúng điều mà hàng ấy nói.
:::

Có một phép thử không tốn thêm công. Phần của tất cả các hàng cộng lại phải cho đúng hàm mà bạn đã bắt đầu. Với $s_1$, có kèm các thừa số:
$$ \tfrac13(1, 1, 1) + \tfrac13(2, -1, -1) = (1, 0, 0) . $$
Không mất gì, và không có gì bị tính hai lần.

::: figure fig:cmb-does-it-behave {fig=f7-10-does-it-behave width=1}
Thử bằng một phép. Tổ hợp của $\mathrm{a_1}$ sau phép quay vẫn như cũ. Một thành viên của cặp trở thành hỗn hợp của cả hai thành viên, và hỗn hợp ấy vẫn nằm trong cặp.
:::

Phép quay làm gì với một thành viên của cặp? Nó đưa (2, −1, −1) thành (−1, 2, −1). Đó không phải là hình mẫu cũ, cũng không phải hình mẫu ngược lại. Nhưng hãy viết $a$ cho (2, −1, −1) và $b$ cho (0, 1, −1), bạn sẽ thấy $(-1, 2, -1) = -\tfrac12 a + \tfrac32 b$. Một thành viên bị quay đi là hỗn hợp của hai thành viên và không có gì khác. Vì thế bạn không tách được một cặp: có một phép dẫn từ thành viên này sang thành viên kia, mà phép thì không làm thay đổi năng lượng được.

::: remark
Trong các bài tập, thừa số $l_i/h$ thường được bỏ đi, vì chỉ hình mẫu là quan trọng. Bạn cần thừa số ấy cho phép thử ở trên, và khi bạn làm tổng hai lần.
:::

## Vì sao với các cặp cũng được (không bắt buộc) {#sec:cmb-optional}

::: derivation der:cmb-projection-pairs (Tổng trên các phép cho $\mathrm{E}$ và $\mathrm{T}$) {lean="none: chứng minh nằm trên trang này; nó dùng việc các hàng của bảng vuông góc với nhau và định lí về ma trận đối xứng"}
Hãy coi các hàm của một hàng $j$ là những mũi tên trong một không gian có $l_j$ hướng. Ở đó mỗi phép là một ma trận $\mathsf D_j(R)$, và $\hat P_i$ là ma trận $\mathsf P = \frac{l_i}{h}\sum_R \chi_i(R)\,\mathsf D_j(R)$.

**Làm một phép trước hay sau cũng thế.** Hãy đi một vòng với $Q$: $Q\,\mathsf P\,Q^{-1}$ có các số hạng $\chi_i(R)\,QRQ^{-1}$. Phép $QRQ^{-1}$ ở cùng lớp với $R$ và có cùng đặc biểu (@def:mtb-class). Vậy tổng chỉ đổi thứ tự, và $Q\,\mathsf P = \mathsf P\,Q$.

**Đó là một ma trận đối xứng.** Ma trận của các phép giữ nguyên độ dài, nên đổi dòng thành cột thì được ma trận của đường về. Ở đây một phép và đường về của nó có cùng đặc biểu. Vậy cùng với mỗi ma trận, trong tổng còn có ảnh của nó qua đường chéo.

**Đó là một bội của 1.** Một ma trận đối xứng có một mũi tên $\mathbf v$ mà nó chỉ kéo dài ra hoặc làm ngắn lại, $\mathsf P\mathbf v = p\,\mathbf v$ (@thm:eig-spectral). Hãy lấy tất cả các mũi tên có cùng số $p$ này. Mỗi phép đưa chúng đến với nhau, vì $\mathsf P\,Q\mathbf v = Q\,\mathsf P\mathbf v = p\,Q\mathbf v$. Nhưng hàng $j$ thì không cắt ra được. Vậy đó là tất cả các mũi tên, và $\mathsf P$ nhân mọi thứ với $p$.

**Số $p$ là số nào?** Tổng đường chéo của $\mathsf P$ là $l_j\,p$. Nó cũng là $\frac{l_i}{h}\sum_R \chi_i(R)\chi_j(R)$, và số này bằng $l_i$ khi $i = j$, bằng 0 khi hai hàng khác nhau. Vậy $p = 1$ trong hàng $i$ và $p = 0$ trong mọi hàng khác.
:::

::: figure fig:cmb-check-triangle {fig=f7-10-check-which-combination width=1}
Cho phần tự kiểm tra: bốn hình mẫu trên các nguyên tử hydrogen của ammonia.
:::

::: check chk:cmb-triangle
1. Những hình mẫu nào trong @fig:cmb-check-triangle thuộc về một hàng, và đó là hàng nào? Có một hình mẫu là hỗn hợp của hai hàng. Trong đó có những phần nào?
2. Hãy bắt đầu từ $s_3$ và tính tổng cho hàng $\mathrm{E}$.
3. Tổng cho một hàng chẳng còn gì. Có thể có hai lí do nào? *Gợi ý: bắt đầu từ (0, 1, −1) và dùng hàng $\mathrm{A_1}$.*
4. Hãy cho $\hat P$ của $\mathrm{A_1}$, có kèm thừa số, tác động lên (1, 1, 1). Bạn được gì, và bạn đã thử bước nào của @der:cmb-projection?
:::
