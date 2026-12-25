---
title: Đọc một cái bảng in sẵn
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/05-reading-a-printed-table.md
source_hash: 4bc39a5c
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã lập được bảng. Trong công việc hằng ngày, bạn sẽ tra nó, vì những bảng lớn phải mất cả giờ, mà đã có người làm rồi. Một cái bảng in sẵn có nhiều thứ hơn chín con số của bạn. Trong mục này, bạn học cách đọc phần còn lại: tên của các hàng, và các cột ở bên phải.

## Tên của các hàng {#sec:chr-names}

Những cái tên trông như mật mã, $\mathrm{B_{2u}}$ hay $\mathrm{A_1''}$. Mỗi kí hiệu trong đó trả lời một câu hỏi, và bạn đọc được chúng từ trái sang phải.

::: figure fig:chr-names {fig=f7-06-names-of-rows width=1}
Một cái tên, tháo rời ra. Trước hết là chữ cái, rồi đến số nhỏ, rồi đến g hoặc u, hay một hoặc hai dấu phẩy.
:::

::: proposition prop:chr-names (Cách đặt tên các hàng) {lean="none: một quy tắc đặt tên, không có gì để chứng minh"}
- *Chữ cái* cho biết hàng có bao nhiêu hướng. $\mathrm A$ và $\mathrm B$ có một, $\mathrm E$ có hai, và $\mathrm T$ có ba (có sách viết $\mathrm F$). $\mathrm A$ có số 1 khi quay một bước quanh trục chính, còn $\mathrm B$ có số −1.
- *Số 1 hoặc 2 nhỏ* là dấu thứ hai. Ở những hàng có một hướng, 1 nghĩa là "đứng yên" và 2 nghĩa là "quay ngược lại", đối với một phép quay nửa vòng quanh trục ngang. Nếu không có trục ngang, ta hỏi một gương chứa trục chính.
- *g hoặc u* là câu trả lời cho tâm $i$: g cho +, u cho −.
- *Một hoặc hai dấu phẩy* là câu trả lời cho gương $\sigma_\mathrm{h}$: một dấu phẩy cho +, hai dấu phẩy cho −. Người ta dùng dấu phẩy khi không có tâm.
:::

Đây là một thói quen chung, không phải định luật của tự nhiên. Với phần lớn các bảng, nó không để lại chỗ nào mập mờ. Với $\mathrm E$ và $\mathrm T$, số nhỏ chỉ để đếm: chính khuyến nghị của IUPAC nói rằng dùng 1 hay 2 cho các hàng có ba hướng là tuỳ ý [@schutte1997]. Hàng thứ nhất, hàng toàn số 1, lúc nào cũng có cái tên giản dị nhất trong bảng của nó: $\mathrm{A_1}$, $\mathrm{A_g}$, $\mathrm{A_{1g}}$ hoặc $\mathrm{A_1'}$.

::: figure fig:chr-g-and-u {fig=f7-06-g-and-u width=1 interactive=g-and-u}
Hai hình mẫu trên một phân tử phẳng có tâm. Hãy đi từ một nguyên tử qua tâm sang phía bên kia. Ở hình mẫu g, bạn gặp lại cùng một dấu, còn ở hình mẫu u thì gặp dấu ngược lại.
:::

## Các cột ở bên phải {#sec:chr-right-columns}

::: figure fig:chr-printed {fig=f7-06-columns-of-a-printed-table width=1}
Bảng của ammonia như sách vẫn in, với năm phần của nó.
:::

Ở phía trên bên trái là tên của nhóm. Rồi đến các lớp kèm cỡ của chúng, tên các hàng, và các con số. Ở bên phải còn hai cột nữa. Chúng không thuộc về bản thân cái bảng. Chúng cho biết ai sống trong hàng nào, đối với những thứ mà người làm hoá học hay hỏi nhất.

*Cột thứ nhất có $x$, $y$, $z$ và $R_x$, $R_y$, $R_z$.* Chính bạn đã xếp $z$ và $R_z$ vào chỗ. Dấu ngoặc nói rằng hai thứ trộn lẫn với nhau: $(x, y)$ nghĩa là bạn không được tách $x$ ra khỏi cặp của nó.

*Cột thứ hai có các bình phương và các tích*, chẳng hạn $z^2$ và $xy$. Chúng thay mặt cho những đám mây có hình dạng ấy, và cho cách một phân tử tán xạ ánh sáng. Hãy hỏi chúng như hỏi một mũi tên: phép này đưa bạn đi đâu?

::: figure fig:chr-squares {fig=f7-06-squares-in-a-table width=1}
Tổng $x^2 + y^2$ là bình phương khoảng cách đến trục: một cái vòng, và phép nào cũng để yên nó. Mỗi hình mẫu $x^2 - y^2$ và $xy$ có bốn vùng, và phép quay trộn hai hình với nhau.
:::

Tổng $x^2 + y^2$ là bình phương khoảng cách đến trục. Không phép nào của ammonia làm thay đổi khoảng cách này. Vậy nó thuộc $\mathrm{A_1}$, cùng với $z^2$. Hình mẫu của $x^2 - y^2$ có hai vùng cộng và hai vùng trừ. Quay nó 45°, và bạn được hình mẫu của $xy$. Vậy khi phân tử quay 45°, cặp này thay đổi giống như hai mũi tên thay đổi khi quay 90°: góc được nhân đôi. Quay phân tử 120°, thì cặp này quay 240°. Tổng đường chéo của nó là $2\cos 240° = -1$. Phép gương để yên một hình và đảo ngược hình kia, nếu bạn khéo chọn cặp: tổng bằng 0. Các con số là 2; −1 và 0. Cặp này sống ở hàng $\mathrm{E}$, bên cạnh hai mũi tên $x$ và $y$.

Hai cặp ở cùng một hàng thì có cùng các con số. Một lực đẩy ngang trục và một đám mây như thế chẳng có gì khác chung nhau. Thế là đủ để chúng gặp nhau, và ở Chương 9 bạn sẽ thấy điều gì xảy ra từ đó.

## Tám hàng {#sec:chr-d2h}

Một viên gạch có ba phép quay nửa vòng, quanh $x$, $y$ và $z$. Nó có một tâm và ba gương. Cộng với $E$ là tám phép, và nhóm là $\mathrm{D_{2h}}$. Ethene có hình dạng này. Không phép nào trộn thứ gì, nên có tám hàng dấu.

::: figure fig:chr-d2h {fig=f7-06-d2h-eight-rows width=1}
Bảng của một viên gạch. Phần tư phía trên bên trái có ba phép quay nửa vòng, còn dấu của tâm lo phần còn lại.
:::

Đừng học thuộc nó. Hãy đọc phần tư phía trên bên trái: $1; 1; 1; 1$, rồi ba hàng mà trong các phép quay nửa vòng chỉ có một dấu cộng. Với $\mathrm{B_1}$, dấu cộng ấy ở phép quay quanh $z$, với $\mathrm{B_2}$ thì ở $y$, và với $\mathrm{B_3}$ thì ở $x$. Ở đây cả ba trục ngang hàng nhau, nên không trục nào là "trục chính", và chữ $\mathrm A$ đòi số 1 cho cả ba. Rồi thêm g và u như trước.

Chương trình của chúng tôi đã tính mọi đôi hàng của bảng này. Có 28 đôi, và đôi nào cũng cho số không. Tám độ dài đều cho 8. *Đã kiểm tra.*

Ethene sống ở đó hoàn toàn chính đáng. Carbon dioxide thì không. Một phân tử thẳng có vô tận phép quay quanh trục của nó, và bảng của riêng nó có vô tận hàng (Chương 2). Nhiều chương trình tính phân tử không dùng được những nhóm vô tận. Chúng xếp phân tử thẳng vào viên gạch.

::: figure fig:chr-linear {fig=f7-06-linear-molecule-in-d2h width=1}
Carbon dioxide trong bảng của một viên gạch. Nó có thể uốn lên xuống, hoặc uốn ra trước và ra sau. Viên gạch đặt cho hai chuyển động này hai cái tên, còn phân tử thì không thấy chúng khác gì nhau.
:::

Khi đó, chuyển động uốn theo hướng $x$ được in là $\mathrm{B_{3u}}$, còn chuyển động uốn theo hướng $y$ được in là $\mathrm{B_{2u}}$. Với một viên gạch thật, đó là hai chuyển động khác nhau với hai tần số khác nhau. Với carbon dioxide, phép quay 90° đưa chuyển động này thành chuyển động kia, nên chúng phải có cùng tần số. Khi một chương trình in hai cái tên ấy với cùng một con số, thì đó không phải là tình cờ và cũng không phải là lỗi. Cái bảng quá nhỏ so với phân tử.

## Xem trục trước đã {#sec:chr-axes-first}

::: example ex:chr-water-in-two-books (Một chuyển động, hai cái tên)
*Chuyện là thế này.* Hai liên kết O-H của nước có thể dãn luân phiên: liên kết này dài ra trong khi liên kết kia ngắn lại. Một cuốn sách nói chuyển động này thuộc $\mathrm{B_2}$. Cuốn khác nói $\mathrm{B_1}$. Cuốn nào in sai?

*Hãy nhìn các trục.* Trong cuốn thứ nhất, phân tử nằm trong mặt phẳng $yz$. Gương của phân tử để yên chuyển động này, còn gương cắt ngang phân tử đảo ngược nó. Ở đó, gương cắt ngang là $\sigma(xz)$, vậy các con số là 1; −1; −1; 1. Đó là $\mathrm{B_2}$.

*Cuốn kia* đặt phân tử trong mặt phẳng $xz$. Bây giờ gương của phân tử là $\sigma(xz)$, và các con số là 1; −1; 1; −1. Đó là $\mathrm{B_1}$.

*Kết quả.* Không cuốn nào in sai. Phân tử làm cùng một việc trong cả hai cuốn. Hai cái tên $\mathrm{B_1}$ và $\mathrm{B_2}$ đã đổi chỗ cho nhau, cùng với $x$ và $y$. Các hàng $\mathrm{A_1}$ và $\mathrm{A_2}$ giống nhau trong cả hai cuốn, vì chúng không hỏi gương nào là gương nào.
:::

::: figure fig:chr-two-books {fig=f7-06-two-books-two-axes width=1}
Phân tử nước trong hai cuốn sách. Phân tử thì vẫn thế, còn hai tên $x$ và $y$ đổi chỗ. Cùng với chúng, hai hàng đổi tên.
:::

::: proposition prop:chr-axes-first (Trục trước, tên sau) {lean="none: một quy tắc làm việc, không có gì để chứng minh"}
Trước khi so tên một hàng trong hai cuốn sách, hãy so các trục của chúng. Với một phân tử phẳng thuộc $\mathrm{C_{2v}}$ hoặc $\mathrm{D_{2h}}$, khuyến nghị của IUPAC là: trục $x$ vuông góc với mặt phẳng của phân tử [@schutte1997].
:::

Sách này theo khuyến nghị ấy. Không phải cuốn sách nào và chương trình nào cũng theo. Chuyện tương tự xảy ra ở một phân tử vuông. Với xenon tetrafluoride, $\ce{XeF4}$, có hình vẽ cho các phép quay nửa vòng $C_2'$ đi qua các nguyên tử fluorine, có hình lại cho chúng đi vào giữa. Khi đó $\mathrm{B_{1g}}$ và $\mathrm{B_{2g}}$ đổi tên cho nhau. Trong cơ sở dữ liệu của NIST, bạn thấy được dấu vết của việc này. Bên cạnh vài dao động của phân tử có lời ghi rằng cái tên trước đây là một tên khác [@cccbdbxef42022].

::: check chk:chr-printed
1. Hãy đọc to các tên sau thành câu: $\mathrm{B_g}$, $\mathrm{A_2''}$, $\mathrm{T_{2g}}$, $\mathrm{E_u}$.
2. Một cái bảng có thể cùng lúc có các hàng $\mathrm{A_{1g}}$ và $\mathrm{A_1'}$ không?
3. Trong một cái bảng, bạn thấy $(R_x, R_y)$ ở hàng $\mathrm E$. Dấu ngoặc nói gì?
4. Với ethyne, một phân tử thẳng, một chương trình in ra hai chuyển động uốn là $\mathrm{B_{2g}}$ và $\mathrm{B_{3g}}$, cả hai có cùng tần số. Bạn nghĩ gì?
:::
