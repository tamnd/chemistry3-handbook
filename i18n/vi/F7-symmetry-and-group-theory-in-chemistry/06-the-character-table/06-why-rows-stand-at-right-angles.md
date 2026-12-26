---
title: Vì sao các hàng vuông góc với nhau
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/06-why-rows-stand-at-right-angles.md
source_hash: c6ff5e42
translator: agent:vi-2026-12
reviewed_by: ""
---

**Trang này không bắt buộc.** Phần sau của tập sách không cần gì ở đây. Trang này trả một món nợ: ở @sec:chr-right-angles, bạn đã kiểm tra các góc vuông cho ammonia, mà kiểm tra thì chưa phải là chứng minh. Phần chứng minh cần bổ đề về trung bình, một ma trận với các số tuỳ ý, và lòng kiên nhẫn. Nếu có dòng nào làm bạn khựng lại, hãy viết hẳn nó ra cho cặp mũi tên của ammonia.

## Một thứ có hai phía {#sec:chr-optional}

Hãy lấy hai hàng. Gọi $\mathsf{D}(R)$ là các ma trận của hàng thứ nhất, có $n$ hướng, và $\mathsf{D}'(R)$ là các ma trận của hàng thứ hai, có $n'$ hướng. Lấy thêm một ma trận bất kì $\mathsf{X}$ có $n'$ dòng và $n$ cột. Điền vào đó số nào bạn thích cũng được. Nó nhận một mũi tên loại thứ nhất và làm ra một mũi tên loại thứ hai.

Cho mỗi phép tác động lên cả hai phía, rồi lấy trung bình:
$$ \mathsf{M} = \frac{1}{h}\sum_R \mathsf{D}'(R)\,\mathsf{X}\,\mathsf{D}(R)^{-1} . $$ {#eq:chr-two-sided}

::: figure fig:chr-any-matrix {fig=f7-06-optional-any-matrix width=1}
Một ma trận với các số tuỳ ý, và trung bình của nó trên sáu phép của ammonia. Giữa hai hàng khác nhau, không còn lại gì. Giữa cặp mũi tên và chính nó, còn lại một bội của ma trận đơn vị.
:::

Ma trận $\mathsf{X}$ là một thứ cộng được, và các phép tác động lên nó. Vậy @der:chr-mean-is-fixed đúng: không phép $Q$ nào làm thay đổi $\mathsf{M}$. Điều này nói $\mathsf{D}'(Q)\,\mathsf{M}\,\mathsf{D}(Q)^{-1} = \mathsf{M}$, hay
$$ \mathsf{D}'(Q)\,\mathsf{M} = \mathsf{M}\,\mathsf{D}(Q) \quad \text{với mọi phép } Q . $$ {#eq:chr-goes-through}

::: derivation der:chr-right-angles (Hai hàng khác nhau vuông góc với nhau) {lean="none: phần chứng minh nằm ngay trên trang; định lí tổng quát ở Math 3.0"}
**$\mathsf{M}$ xoá sạch những gì?** Giả sử $\mathsf{M}\mathbf{v} = 0$ với một mũi tên $\mathbf{v}$ của hàng thứ nhất. Khi đó, theo @eq:chr-goes-through, ta cũng có $\mathsf{M}\,\mathsf{D}(Q)\mathbf{v} = \mathsf{D}'(Q)\,\mathsf{M}\mathbf{v} = 0$. Vậy các phép chỉ đưa những mũi tên mà $\mathsf{M}$ xoá sạch đến với nhau. Các phép giữ nguyên góc vuông, nên những mũi tên vuông góc với tất cả các mũi tên này cũng chỉ được đưa đến với nhau. Như thế là cắt được thành hai khối, mà một hàng thì không cắt được. Vậy $\mathsf{M}$ xoá sạch *mọi* mũi tên, hoặc không xoá mũi tên nào ngoài mũi tên không.

**$\mathsf{M}$ đi tới được những đâu?** Các mũi tên $\mathsf{M}\mathbf{v}$ cũng được các phép đưa đến với nhau: $\mathsf{D}'(Q)\,\mathsf{M}\mathbf{v} = \mathsf{M}\,(\mathsf{D}(Q)\mathbf{v})$. Vậy chúng hoặc chẳng là gì cả, hoặc là toàn bộ hàng thứ hai.

**Hai trường hợp.** Hoặc $\mathsf{M} = 0$. Hoặc $\mathsf{M}$ không làm mất gì và đi tới được mọi chỗ. Trong trường hợp sau, nó có đường về, $n' = n$, và $\mathsf{D}'(Q) = \mathsf{M}\,\mathsf{D}(Q)\,\mathsf{M}^{-1}$. Khi đó hai bộ chỉ khác nhau ở cách chọn hướng, và chúng là cùng một hàng. Vậy với hai hàng *khác nhau*, $\mathsf{M} = 0$, cho mọi $\mathsf{X}$.

**Khéo chọn $\mathsf{X}$.** Đặt một số 1 duy nhất vào dòng $k$ và cột $l$ của $\mathsf{X}$, còn mọi chỗ khác là 0. Mọi ma trận của tập sách này đều do các phép quay và phép gương làm thành, và những ma trận ấy có đường về rất đơn giản: đổi dòng với cột. Vậy chỗ $i, j$ của $\mathsf{M} = 0$ nói
$$ \sum_R D'_{ik}(R)\, D_{jl}(R) = 0 . $$
Đó là điều đã nói về các dãy ở @sec:chr-thirty-six: mỗi dãy của hàng này vuông góc với mỗi dãy của hàng kia. Bây giờ hãy lấy $k = i$ và $l = j$, rồi cộng trên mọi $i$ và $j$:
$$ \sum_R \chi'(R)\,\chi(R) = 0 . $$
:::

## Một hàng với chính nó {#sec:chr-with-itself}

Bây giờ cho hai hàng là một, $\mathsf{D}' = \mathsf{D}$. Khi đó @eq:chr-goes-through nói rằng $\mathsf{M}$ đổi chỗ được với mọi phép. Một bội của ma trận đơn vị làm được điều này, $\mathsf{M} = \lambda\,\mathsf{1}$. Hãy tạm giả sử rằng ngoài nó ra không ma trận nào làm được. Khi đó số $\lambda$ suy ra từ đường chéo. Tổng đường chéo của $\mathsf{D}\mathsf{X}\mathsf{D}^{-1}$ bằng tổng đường chéo của $\mathsf{X}$, nên $n\lambda = \operatorname{tr}\mathsf{X}$. Với số 1 duy nhất đặt ở $k, l$, tổng này là 1 nếu $k = l$, và là 0 nếu không. Vậy
$$ \frac{1}{h}\sum_R D_{ik}(R)\,D_{jl}(R) = \frac{1}{n} \quad \text{nếu } i = j \text{ và } k = l, \qquad 0 \text{ trong mọi trường hợp khác.} $$ {#eq:chr-great}
Với cặp mũi tên của ammonia, bình phương độ dài của một dãy là $6/2 = 3$, đúng như bạn đã tìm được. Hãy lấy $k = i$, $l = j$ rồi cộng. Chỉ có $n$ chỗ mà $i = j$ góp vào, mỗi chỗ $1/n$, và
$$ \sum_R \chi(R)^2 = h . $$

**Chỗ hổng.** Ta đã giả sử rằng chỉ các bội của ma trận đơn vị mới đổi chỗ được với mọi phép. Có đúng thế không? Hãy tách $\mathsf{M}$ thành một phần chẵn, đứng yên khi bạn đổi dòng với cột, và một phần lẻ, khi ấy nhận dấu trừ. Với phần chẵn, điều đó đúng. Một ma trận chẵn có một mũi tên mà nó chỉ làm dài ra hoặc ngắn lại, theo một số $\lambda$ (@def:eig-product). Mọi mũi tên có cùng $\lambda$ này được các phép đưa đến với nhau, nên chúng là toàn bộ hàng. Với phần lẻ, điều đó có thể sai. Trong mặt phẳng, ma trận lẻ duy nhất là phép quay một phần tư vòng, nhân với một số. Có thể đổi chỗ một phép quay một phần tư vòng với mọi phép không? Với các phép quay thì được. Với một phép gương thì không, vì thứ tự của phép quay và phép gương là quan trọng. Vậy với ammonia, chỗ hổng đã được bịt: ba phép gương bịt nó lại.

Với nhóm $\mathrm{C_3}$ thì chỗ hổng chưa được bịt. Nhóm này chỉ có các phép quay, và cặp $x$, $y$ của nó có các đặc biểu 2; −1; −1. Bình phương độ dài là $4 + 1 + 1 = 6$, gấp đôi số phép. Đây không phải là mâu thuẫn. Dùng số phức thì cặp này cắt được thành hai hàng, mỗi hàng một hướng, và khi đó mọi quy tắc lại đúng. Bạn có thể xem điều ấy ở @exr:chr-c3-needs-pairs. Cả mười lăm bảng của tập sách này đều không gặp chuyện rắc rối đó, vì hàng nào của chúng cũng có bình phương độ dài là $h$. Phần chứng minh với số phức, cho mọi nhóm hữu hạn, nằm ở Math 3.0 (math3:A8).
