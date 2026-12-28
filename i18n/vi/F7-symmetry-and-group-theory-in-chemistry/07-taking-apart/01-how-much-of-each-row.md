---
title: Mỗi hàng có bao nhiêu?
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/01-how-much-of-each-row.md
source_hash: d10dc0d1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cho mỗi nguyên tử trong bốn nguyên tử của ammonia ba mũi tên, như ở Chương 5. Đó là mười hai mũi tên, và các tổng đường chéo của chúng là 12 cho $E$, 0 cho một phép quay và 2 cho một phép gương. Không hàng nào trong bảng bắt đầu bằng 12. Vậy bộ này là một hỗn hợp, và nó phải tách ra được. Thành những hàng nào, và mỗi hàng mấy lần?

## Bằng cách nhìn {#sec:apt-looking}

Giả sử trong bộ có $a$ lần $\mathrm{A_1}$, $b$ lần $\mathrm{A_2}$ và $e$ lần $\mathrm{E}$. Đặc biểu của các phần cộng lại với nhau, từng lớp một:
$$ a + b + 2e = 12, \qquad a + b - e = 0, \qquad a - b = 2 . $$

Lấy dòng thứ nhất trừ dòng thứ hai: $3e = 12$, vậy $e = 4$. Khi đó $a + b = 4$ và $a - b = 2$, cho $a = 3$ và $b = 1$. Trong bộ có $3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$. Hãy đếm số hướng cho chắc: $3 + 1 + 4 \times 2 = 12$. Không mất hướng nào.

::: figure fig:apt-by-looking {fig=f7-07-by-looking-first width=1}
Tách bằng cách nhìn. Bốn lần hàng $\mathrm{E}$ được lấy ra trước, vì chỉ hàng ấy có dấu trừ ở cột của các phép quay. Còn lại là 4; 4; 2: bốn hàng dấu, và một trong số đó có dấu trừ cho các phép gương.
:::

Làm thế là đàng hoàng, và với một cái bảng nhỏ thì cũng nhanh. Bạn hỏi hàng nào là hàng duy nhất giải thích được một con số, lấy nó ra, rồi nhìn vào phần còn lại. Với mẩu giấy ở đầu chương thì khó: mười hàng cho mười phương trình với mười ẩn số. Ta muốn có một tổng tìm ra *một* ẩn số mà không cần để ý đến những ẩn số khác.

## Trong bộ có mấy lần hàng toàn số 1? {#sec:apt-ones}

Hãy bắt đầu với hàng thứ nhất, vì Chương 6 đã làm gần hết công việc cho nó. Trung bình trên mọi phép giữ lại những gì không phép nào làm thay đổi, và xoá sạch phần còn lại. Vậy hãy nhìn vào trung bình của các *ma trận* của một bộ, và hỏi tổng đường chéo của nó.

::: derivation der:apt-count-of-ones (Trung bình của các đặc biểu đếm những gì đứng yên)
Lấy một bộ ma trận $\mathsf{D}(R)$ của một nhóm có $h$ phép, và gọi trung bình của chúng là $\mathsf{M} = \frac1h \sum_R \mathsf{D}(R)$.

**$\mathsf{M}$ làm gì?** Nó đưa mỗi hình mẫu $\mathbf{v}$ đến trung bình của hình mẫu ấy. Theo @der:chr-mean-is-fixed, không phép nào làm thay đổi trung bình này. Nếu ngay từ đầu đã không phép nào làm thay đổi $\mathbf{v}$, thì mọi số hạng của trung bình đều là $\mathbf{v}$, và $\mathsf{M}\mathbf{v} = \mathbf{v}$.

**Khéo chọn hướng.** Trước hết hãy lấy mọi hướng mà không phép nào làm thay đổi. Giả sử có $n$ hướng như thế. $\mathsf{M}$ để yên từng hướng trong số này, nên mỗi hướng cho một số 1 trên đường chéo. Rồi hãy thêm những hướng khác $\mathbf{w}$ cho đủ. $\mathsf{M}\mathbf{w}$ là một hình mẫu mà không phép nào làm thay đổi, nên nó chỉ do $n$ hướng đầu tiên ghép lại, và không có phần nào dọc theo $\mathbf{w}$. Mỗi hướng như thế cho một số 0 trên đường chéo.

**Cộng đường chéo.** Kết quả là $n$. Tổng đường chéo không phụ thuộc vào cách chọn hướng (@der:mtx-trace-stays). Còn tổng đường chéo của một trung bình thì bằng trung bình của các tổng đường chéo. Vậy
$$ n = \frac1h \sum_R \chi(R) . $$ {#eq:apt-ones}

Số hình mẫu mà không phép nào làm thay đổi bằng trung bình của các đặc biểu.
:::

::: lean der:apt-count-of-ones
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho mỗi nhóm hữu hạn tác động lên những hình mẫu có số hướng hữu hạn. Số hình mẫu độc lập mà không phép nào làm thay đổi bằng tổng đặc biểu của mọi phép, chia cho $h$. Tổng này đi qua các phép, chứ không phải qua các lớp.
:::

*Điều này đã được chứng minh, cho mọi nhóm có số phép hữu hạn.* Không có chỗ nào chỉ thử trên ví dụ. Và hãy để ý thêm một điều: $n$ đếm số hướng, mà đếm thì ra số nguyên. Với mười hai mũi tên của ammonia, trung bình là $(12 + 2 \cdot 0 + 3 \cdot 2)/6 = 3$. Có ba hình mẫu giữ nguyên qua cả sáu phép, và bạn đã tìm được $a = 3$ bằng cách nhìn.

::: figure fig:apt-weights {fig=f7-07-weights-of-the-classes width=1}
Sáu phép, mỗi phép một ô vuông. Trong bảng, ba phép gương dùng chung một cột, nên con số của cột ấy phải lấy ba lần.
:::

## Một cái bóng trên mỗi hàng {#sec:apt-shadow}

Với các hàng khác, hãy quay lại những mũi tên ở @sec:chr-right-angles. Ở đó, bạn vẽ mỗi hàng của ammonia thành một mũi tên trong một không gian có ba trục, mỗi lớp một trục. Ba hàng vuông góc với nhau, và mỗi hàng dài $\sqrt6$. Bộ 12; 0; 2 là một mũi tên trong chính không gian ấy. Nó do ba đoạn nằm dọc theo các hàng ghép lại: 3 lần hàng thứ nhất, 1 lần hàng thứ hai và 4 lần hàng thứ ba.

::: figure fig:apt-shadow {fig=f7-07-shadow-on-each-row width=1 interactive=shadow-on-each-row}
Bộ 12; 0; 2 vẽ thành một mũi tên. Bóng của nó trên ba hàng dài bằng 3, 1 và 4 lần hàng ấy. Tìm mỗi cái bóng thì không cần đến hai cái kia, vì các hàng vuông góc với nhau.
:::

Có cả mũi tên rồi, làm sao tìm đoạn nằm dọc theo một đường thẳng? Ở F1, bạn đã làm việc đó bằng tích vô hướng, và nó là độ dài của một cái bóng (@sec:vec-shadow). Nhân bộ với hàng $i$, từng lớp một, tính đến cỡ của các lớp, rồi cộng lại. Các đoạn dọc theo những hàng khác không cho gì, vì chúng vuông góc. Đoạn dọc theo hàng $i$ cho $n_i$ lần bình phương độ dài của hàng, tức là $n_i \cdot h$. Chia cho $h$, và bạn có $n_i$.

::: proposition prop:apt-reduction (Trong một bộ có mấy lần một hàng) {lean="none: suy ra từ các góc vuông, đã kiểm tra cho mười lăm bảng của tập sách này"}
Hàng $i$ với các đặc biểu $\chi_i(R)$ có mặt trong một bộ với các đặc biểu $\chi(R)$ đúng
$$ n_i = \frac1h \sum_R \chi(R)\,\chi_i(R) $$ {#eq:apt-reduction}
lần. Tổng này đi qua cả $h$ phép. Đây là **công thức khai triển biểu diễn**.
:::

Phần chứng minh chỉ dài một dòng. Nếu $\chi = n_1\chi_1 + n_2\chi_2 + \dots$, thì $\sum_R \chi\,\chi_i = n_1 \sum_R \chi_1\chi_i + n_2\sum_R\chi_2\chi_i + \dots = n_i\,h$, vì mọi tổng đều bằng 0, trừ một. *Nó dựa vào hai điều*: mỗi bộ là một tổng của các hàng, điều này được chứng tỏ ở cuối mục, và các hàng vuông góc với nhau, điều này bạn kiểm tra cho từng bảng (@prop:chr-right-angles). Với hàng toàn số 1, mọi $\chi_1(R)$ đều là 1, và công thức trở thành @eq:apt-ones, là công thức không cần đến điều nào trong hai điều ấy.

::: figure fig:apt-formula {fig=f7-07-formula-with-boxes width=1}
Công thức dưới dạng một tờ giấy có ô để điền. Mỗi lớp một cột: cỡ của lớp, nhân với số của bộ, nhân với số của hàng. Rồi cộng cả dòng lại và chia cho $h$.
:::

::: example ex:apt-ammonia-twelve (Mười hai mũi tên trên ammonia)
*Viết cỡ của các lớp trước.* Đó là 1, 2 và 3, và $h = 6$.

$$ \mathrm{A_1}: \ \tfrac16\,(1\cdot12\cdot1 + 2\cdot0\cdot1 + 3\cdot2\cdot1) = \tfrac16\,(12 + 0 + 6) = 3 $$
$$ \mathrm{A_2}: \ \tfrac16\,(1\cdot12\cdot1 + 2\cdot0\cdot1 + 3\cdot2\cdot(-1)) = \tfrac16\,(12 + 0 - 6) = 1 $$
$$ \mathrm{E}: \ \tfrac16\,(1\cdot12\cdot2 + 2\cdot0\cdot(-1) + 3\cdot2\cdot0) = \tfrac16\,(24 + 0 + 0) = 4 $$

*Ghép lại như cũ.* $3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$ cho $3 + 1 + 8 = 12$ với $E$, $3 + 1 - 4 = 0$ với một phép quay và $3 - 1 + 0 = 2$ với một phép gương. Dãy số đã trở lại.
:::

Bây giờ đến mẩu giấy. Mười con số của nó lần lượt thuộc về các lớp $E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$, $i$, $8S_6$, $6\sigma_\mathrm{d}$, $6S_4$ và $3\sigma_\mathrm{h}$. Với hàng thứ nhất, mọi đặc biểu đều là 1:
$$ 15 + 8\cdot0 + 6\cdot1 + 6\cdot1 + 3\cdot(-1) + (-3) + 8\cdot0 + 6\cdot3 + 6\cdot(-1) + 3\cdot5 = 48 . $$
Chia cho 48: trong đó có một lần hàng $\mathrm{A_{1g}}$. Chín hàng còn lại cần bảng của hình bát diện, mà bạn sẽ lập ở @sec:apt-octahedron. Kết quả của cả mười tổng là $\mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}}$. Đó là $1 + 2 + 3 + 6 + 3 = 15$ hướng, thuộc năm loại hàng.

::: figure fig:apt-proved {fig=f7-07-what-is-proved-here width=1}
Những gì chương này chứng minh, những gì nó kiểm tra, và những gì nó dựa vào.
:::

::: remark
Công thức có cho bạn biết *những hình mẫu nào* thuộc về một hàng không? Không. Nó đếm chúng. Bây giờ bạn biết trong mười hai mũi tên có ba hình mẫu giữ nguyên, nhưng bạn chưa thấy chúng. Chương 10 có một công thức thứ hai, và công thức ấy vẽ chúng ra.
:::

## Vì sao mỗi bộ là một tổng của các hàng? (không bắt buộc) {#sec:apt-why-a-sum}

Công thức coi việc bộ tách ra thành các hàng là chuyện đương nhiên. Có chắc như vậy không? Bạn đã thấy điều đó xảy ra với ba nguyên tử (@ex:mtx-pattern-that-stays). Lí do chung thì ngắn, và nếu bạn sẵn lòng tin thì cứ bỏ qua mục này.

::: derivation der:apt-cut-until-done (Cắt cho đến khi không cắt được nữa) {lean="none: phần chứng minh nằm ngay trên trang"}
Các phép quay và soi gương, hoặc chúng đổi chỗ những nguyên tử như nhau. Trong trường hợp nào chúng cũng giữ nguyên độ dài và góc vuông.

**Một nhát cắt.** Lấy một bộ hình mẫu sao cho mọi phép chỉ đưa các hình mẫu của nó đến với nhau. Nếu không cắt được nó, thì nó là một hàng, và bạn đã xong. Nếu cắt được, thì có một phần nhỏ hơn của nó được các phép đưa vào chính nó. Gọi $\mathbf{w}$ là một hình mẫu vuông góc với mọi hình mẫu của phần này. Một phép $R$ giữ nguyên góc vuông, nên $R\mathbf{w}$ vuông góc với mọi hình mẫu $R\mathbf{u}$ của phần ấy. Nhưng đó lại là *tất cả* các hình mẫu của phần ấy. Vậy $R\mathbf{w}$ cũng vuông góc với nó. Những gì vuông góc với phần này được đưa vào chính nó, và bộ đã tách ra thành hai khối.

**Cứ thế tiếp tục.** Làm như vậy với từng khối. Mỗi nhát cắt cho những khối có ít hướng hơn. Khối chỉ có một hướng thì không cắt được nữa. Vậy việc cắt phải dừng lại, và mỗi khối còn lại là một hàng.
:::

::: figure fig:apt-check-apart {fig=f7-07-check-take-apart width=0.85}
Cho phần tự kiểm tra: hai bộ đặc biểu của ammonia.
:::

::: check chk:apt-apart
1. Hãy tách hai bộ trong @fig:apt-check-apart, trước hết bằng cách nhìn, rồi bằng công thức.
2. Trung bình của các đặc biểu đếm những hình mẫu nào?
3. Một bộ của ammonia có các đặc biểu 7; 1; 3. Trước khi dùng công thức: nó có bao nhiêu hướng? Nó có thể chỉ gồm toàn hàng $\mathrm{E}$ không?
4. Ta đã tìm được đoạn của bộ 12; 0; 2 dọc theo hàng $\mathrm{E}$ mà không nhắc gì đến $\mathrm{A_1}$ và $\mathrm{A_2}$. Nhờ tính chất nào của cái bảng mà làm được như vậy?
:::
