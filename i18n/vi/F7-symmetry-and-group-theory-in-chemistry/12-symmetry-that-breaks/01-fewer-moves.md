---
title: Ít phép hơn
source: content/F7-symmetry-and-group-theory-in-chemistry/12-symmetry-that-breaks/01-fewer-moves.md
source_hash: a0f76252
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cái xích đu treo cạnh nhau, và hai đứa trẻ nặng bằng nhau ngồi trên đó. Đổi chỗ hai đứa trẻ, và không có gì thay đổi. Bây giờ hãy đưa cho một đứa một túi cát. Hai cái xích đu không còn như nhau nữa, dù không ai chạm vào cái kia.

::: figure fig:brk-bag {fig=f7-12-bag-on-one-swing width=1}
Hai cái xích đu như nhau, và vẫn hai cái ấy sau khi một cái nhận thêm túi cát. Thứ trước đây là một cặp thì nay là hai thứ riêng lẻ.
:::

## Còn lại những gì {#sec:brk-lost}

Hình bát diện có 48 phép. Hãy kéo hai phối tử trên trục $z$ ra ngoài một chút, cả hai một đoạn như nhau. Những phép nào còn lại? Phép nào để trục $z$ ở nguyên chỗ thì vẫn dùng được. Phép nào đưa trục ấy đến $x$ hay $y$ thì mất.

::: figure fig:brk-gets-long {fig=f7-12-octahedron-gets-long width=1 interactive=octahedron-gets-long}
Một hình bát diện bị kéo dọc theo $z$. Phép quay một phần tư vòng quanh $z$ vẫn còn. Phép quay một phần tư vòng quanh $x$ sẽ đưa một phối tử ở xa đến một chỗ ở gần, nên nó mất.
:::

Hãy đếm. Trong hình bát diện đầy đủ, trục $z$ có thể đi đến 3 chỗ, và mỗi chỗ nhận một phần bằng nhau của 48 phép (@prop:knd-count). Vậy còn lại 16 phép. Đó là các phép của hình vuông phẳng, và nhóm là $\mathrm{D_{4h}}$. Nó là một nhóm con của $\mathrm{O_h}$ (@def:mtb-subgroup).

::: definition def:brk-descent (Đi xuống) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một vật có nhóm $G$ mất một số phép, và còn lại nhóm con $H$ của $G$. Con đường từ các hàng của $G$ đến các hàng của $H$ gọi là **sự hạ bậc đối xứng**.
:::

Một hàng trở thành gì, chẳng hạn cặp $\mathrm{E_g}$? Hai hàm $z^2$ và $x^2-y^2$ vẫn còn đó. Các phép còn lại vẫn làm với chúng điều đã làm trước đây. Vậy đặc biểu của những phép này không đổi. Chỉ có những phép kia là mất.

::: figure fig:brk-cross-out {fig=f7-12-cross-out-the-moves width=1}
Các hàng $\mathrm{E_g}$ và $\mathrm{T_{2g}}$ của hình bát diện, cho các phép quay. Hãy gạch bỏ những phép đã mất. Xếp những phép ở lại vào các lớp của hình vuông.
:::

::: proposition prop:brk-cross-out-and-take-apart (Gạch bỏ và tách ra) {lean="none: đặc biểu của một phép phụ thuộc vào phép ấy và vào các hàm, mà cả hai đều không đổi"}
Một bộ hàm có các đặc biểu $\chi(R)$ trong nhóm $G$. Trong một nhóm con $H$, nó có chính những đặc biểu ấy cho các phép của $H$. Muốn tìm các hàng của nó trong $H$, hãy gạch bỏ những phép đã mất rồi tách phần còn lại bằng bảng của $H$.
:::

Có một bước cần cẩn thận. Một lớp của $G$ có thể vỡ thành nhiều mảnh. Ba phép nửa vòng $3C_2$ của hình bát diện quay quanh $x$, $y$ và $z$. Trong hình bát diện dài, phép quanh $z$ đứng riêng một mình, còn hai phép quanh $x$ và $y$ làm thành một lớp của riêng chúng. Không còn phép quay một phần tư vòng nào đưa $x$ đến $z$ nữa. Cả hai lớp giữ đặc biểu cũ.

::: example ex:brk-e-in-a-square (Cặp trở thành hai hàng đơn)
*Những phép nào còn lại?* Chỉ cần lấy các phép quay, vì $\mathrm{E_g}$ là chẵn và vẫn chẵn. Trong 24 phép quay còn lại tám: $E$, hai phép quay một phần tư vòng $C_4$ quanh $z$, phép nửa vòng $C_2$ quanh $z$, các phép nửa vòng $2C_2'$ quanh $x$ và $y$, và các phép nửa vòng $2C_2''$ quanh hai đường nằm giữa chúng.

*Chép lại các đặc biểu.* Trong hình bát diện, $\mathrm{E}$ có 2 cho $E$, 0 cho phép quay một phần tư vòng, 2 cho phép nửa vòng quanh một trục đi qua các phối tử, và 0 cho phép nửa vòng quanh một đường nằm giữa chúng:
$$ 2,\ 0,\ 2,\ 2,\ 0 . $$

*Tách ra.* Các hàng của hình vuông nằm ở @fig:apt-square-table. Với $\mathrm{A_1}$: $(2 + 0 + 2 + 4 + 0)/8 = 1$. Với $\mathrm{B_1}$, có 1; −1; 1; 1; −1: $(2 + 0 + 2 + 4 + 0)/8 = 1$. Với $\mathrm{A_2}$, có 1; 1; 1; −1; −1: $(2 + 0 + 2 - 4 + 0)/8 = 0$. Bạn đã tìm được hai hàng đơn, mà cặp có hai thành viên, nên thế là xong:
$$ \mathrm{E_g} \to \mathrm{A_{1g}} + \mathrm{B_{1g}} . $$

*Ai là ai?* Các phép của hình vuông để yên $z^2$. Đó là $\mathrm{A_{1g}}$. Phép quay một phần tư vòng đổi dấu $x^2-y^2$, và đó là $\mathrm{B_{1g}}$.
:::

::: example ex:brk-t2-in-a-square (Ba trở thành một và hai)
Hàng $\mathrm{T_2}$ có 3; −1; −1; −1; 1 cho chính năm lớp ấy.

$\mathrm{B_2}$, có 1; −1; 1; −1; 1: $(3 + 2 - 1 + 2 + 2)/8 = 1$. Cặp $\mathrm{E}$, có 2; 0; −2; 0; 0: $(6 + 0 + 2 + 0 + 0)/8 = 1$. Số thành viên lại khớp, $1 + 2 = 3$:
$$ \mathrm{T_{2g}} \to \mathrm{B_{2g}} + \mathrm{E_g} . $$

Orbital đứng một mình là $xy$, còn cặp là $xz$ với $yz$. *Hãy kiểm tra mà không cần bảng:* phép quay một phần tư vòng quanh $z$ vẫn còn, và nó đưa $xz$ thành $yz$. Vậy hai orbital này phải ở cùng nhau. Không phép nào còn lại dẫn từ chúng đến $xy$.
:::

::: pitfall
Tên $\mathrm{E_g}$ có mặt trong cả hai ví dụ, và nó chỉ hai thứ khác nhau. Trong ví dụ thứ nhất, đó là $z^2$ với $x^2-y^2$ trong nhóm $\mathrm{O_h}$. Trong ví dụ thứ hai, đó là $xz$ với $yz$ trong nhóm $\mathrm{D_{4h}}$. Hễ trên giấy của bạn có hai nhóm thì hãy viết tên nhóm bên cạnh tên hàng.
:::

## Bảng đi xuống {#sec:brk-table}

Bạn có thể làm việc này một lần cho mỗi hàng và cho mỗi nhóm nhỏ hơn, rồi viết các kết quả vào một cái bảng. Nhiều cuốn sách in những bảng như thế ở cuối sách. Bạn đã tự tay làm hai ô trong cột của hình vuông. Hình vẽ làm ô thứ ba, còn chương trình của tập này đã làm tất cả các ô.

::: figure fig:brk-by-hand {fig=f7-12-table-j-column-by-hand width=1}
Hàng $\mathrm{T_{1u}}$ trên đường đến hình vuông, với mọi bước: chép, nhân, cộng, chia.
:::

| $\mathrm{O_h}$ | $\mathrm{T_d}$ | $\mathrm{D_{4h}}$ | $\mathrm{C_{4v}}$ | $\mathrm{D_3}$ |
| --- | --- | --- | --- | --- |
| $\mathrm{A_{1g}}$ | $\mathrm{A_1}$ | $\mathrm{A_{1g}}$ | $\mathrm{A_1}$ | $\mathrm{A_1}$ |
| $\mathrm{A_{2g}}$ | $\mathrm{A_2}$ | $\mathrm{B_{1g}}$ | $\mathrm{B_1}$ | $\mathrm{A_2}$ |
| $\mathrm{E_g}$ | $\mathrm{E}$ | $\mathrm{A_{1g}} + \mathrm{B_{1g}}$ | $\mathrm{A_1} + \mathrm{B_1}$ | $\mathrm{E}$ |
| $\mathrm{T_{1g}}$ | $\mathrm{T_1}$ | $\mathrm{A_{2g}} + \mathrm{E_g}$ | $\mathrm{A_2} + \mathrm{E}$ | $\mathrm{A_2} + \mathrm{E}$ |
| $\mathrm{T_{2g}}$ | $\mathrm{T_2}$ | $\mathrm{B_{2g}} + \mathrm{E_g}$ | $\mathrm{B_2} + \mathrm{E}$ | $\mathrm{A_1} + \mathrm{E}$ |
| $\mathrm{A_{1u}}$ | $\mathrm{A_2}$ | $\mathrm{A_{1u}}$ | $\mathrm{A_2}$ | $\mathrm{A_1}$ |
| $\mathrm{A_{2u}}$ | $\mathrm{A_1}$ | $\mathrm{B_{1u}}$ | $\mathrm{B_2}$ | $\mathrm{A_2}$ |
| $\mathrm{E_u}$ | $\mathrm{E}$ | $\mathrm{A_{1u}} + \mathrm{B_{1u}}$ | $\mathrm{A_2} + \mathrm{B_2}$ | $\mathrm{E}$ |
| $\mathrm{T_{1u}}$ | $\mathrm{T_2}$ | $\mathrm{A_{2u}} + \mathrm{E_u}$ | $\mathrm{A_1} + \mathrm{E}$ | $\mathrm{A_2} + \mathrm{E}$ |
| $\mathrm{T_{2u}}$ | $\mathrm{T_1}$ | $\mathrm{B_{2u}} + \mathrm{E_u}$ | $\mathrm{B_1} + \mathrm{E}$ | $\mathrm{A_1} + \mathrm{E}$ |

Trong $\mathrm{D_{4h}}$ và $\mathrm{C_{4v}}$, các trục $C_2'$ và các gương $\sigma_\mathrm{v}$ đi qua các phối tử. $\mathrm{C_{4v}}$ là phần còn lại khi một trong sáu phối tử là loại khác, còn $\mathrm{D_3}$ là nhóm của ba cánh quạt quanh một kim loại.

Hãy đọc bảng thật chậm, rồi bạn sẽ thấy bốn điều.

- *Hàng đơn vẫn là hàng đơn.* Nó không thể tách ra. Nó chỉ có thể nhận một tên mới.
- *Hàng thứ nhất vẫn là hàng thứ nhất.* Một thứ mà mọi phép đều để yên thì không nhận ra rằng vài phép đã mất.
- *Mất phép không làm vỡ mọi hàng.* Trong $\mathrm{D_3}$, cặp $\mathrm{E_g}$ vẫn là một cặp, vì vẫn còn một phép quay 120° trộn hai thành viên của nó.
- *Hai hàng khác nhau có thể trở thành một.* Trong hình tứ diện, các mũi tên $x$, $y$, $z$ và các đám mây $xy$, $xz$, $yz$ đều thuộc $\mathrm{T_2}$. Những thứ trước đây xa lạ thì từ nay có thể trộn với nhau.

::: proposition prop:brk-first-row-can-appear (Hàng thứ nhất có thể xuất hiện) {lean="none: một khẳng định về bảng, có kèm một ví dụ"}
Một hàng không phải là hàng thứ nhất trong $G$ có thể trở thành hàng thứ nhất trong $H$, hoặc có hàng ấy làm một phần. Hàng nào có hàng thứ nhất của $H$ bên trong thì làm được những điều trước đây bị cấm.
:::

Bạn đã biết một ví dụ. Trong hình bát diện, $z^2$ và s thuộc hai hàng khác nhau và không kết hợp. Trong hình bát diện dài, cả hai đều là $\mathrm{A_{1g}}$, và không còn gì cấm điều đó. Một ví dụ khác là $\mathrm{T_{1u}}$, hàng của ba mũi tên. Trong $\mathrm{C_{4v}}$ nó có $\mathrm{A_1}$ bên trong, và phần này là mũi tên $z$. Có một mũi tên ở hàng thứ nhất nghĩa là phân tử có thể có moment lưỡng cực. Hình bát diện có một phối tử khác loại thì có thể có, còn hình bát diện có sáu phối tử như nhau thì không.

::: pitfall
Các tên $\mathrm{B_1}$ và $\mathrm{B_2}$ phụ thuộc vào một lựa chọn. Nếu cho các trục $C_2'$ đi giữa các phối tử chứ không đi qua chúng, thì mọi số 1 và 2 của hai hàng này đổi chỗ cho nhau. Trước khi so cột của bạn với một cột in sẵn, hãy xem cuốn sách nói về những trục nào.
:::

## Nhóm nào nằm trong nhóm nào {#sec:brk-family}

::: figure fig:brk-family {fig=f7-12-family-tree-of-groups width=1}
Vài nhóm nằm trong nhóm của hình bát diện, kèm số phép của chúng. Một đường nối nghĩa là nhóm ở dưới là nhóm con của nhóm ở trên. Bên cạnh mỗi đường nối là một cách để đến đó.
:::

Hãy đi xuống dọc theo một đường nối bất kì trong hình. Số ở trên chia hết cho số ở dưới. Đó không phải là tình cờ (@der:mtb-lagrange). Và thương của chúng có một ý nghĩa mà bạn có thể cầm trong tay.

::: proposition prop:brk-number-of-ways (Có bao nhiêu cách) {lean="none: đó là quy tắc về quỹ đạo của Chương 2, dùng cho cả hình dạng"}
Một hình dạng có $h$ phép biến thành một hình dạng có $h'$ phép, và nó mất phép mà không nhận thêm phép mới nào. Khi ấy sự thay đổi này có thể xảy ra theo $h/h'$ cách. Các cách đều tốt như nhau, và những phép đã mất đưa cách này thành cách kia.
:::

Lí do là @prop:knd-count, dùng cho cả hình dạng thay vì cho nguyên tử. Một phép của hình bát diện đầy đủ đưa hình bát diện dài theo $z$ thành hình dài theo $x$, $y$ hoặc $z$. Có bao nhiêu phép để yên nó? 16 phép của chính nó. Vậy có $48/16 = 3$ cách.

::: figure fig:brk-many-ways {fig=f7-12-many-ways-down width=1 interactive=many-ways-down}
Vẫn hình bát diện ấy, với một, hai hoặc ba phối tử khác loại. Số phép còn lại là 8, 16, 4, 6 và 4.
:::

Hãy thay một phối tử: còn lại 8 phép, và $48/8 = 6$. Có sáu chỗ cho nó. Với ba cánh quạt quanh một kim loại, $48/6 = 8$: trục bậc ba có thể là một trong 4 trục, và cái chong chóng có thể xoay theo tay trái hoặc tay phải. Hãy đếm các cách trước khi đi tìm chúng, và bạn sẽ biết lúc nào mình đã tìm đủ.

::: figure fig:brk-check-left {fig=f7-12-check-which-group-is-left width=0.85 interactive=check-which-group-is-left}
Cho phần tự kiểm tra: một trong sáu phối tử là loại khác.
:::

::: check chk:brk-moves
1. Trong @fig:brk-check-left còn lại những phép nào? Hãy gọi tên nhóm, và nói nó có những loại gương nào.
2. Trong nhóm này, mũi tên $z$ có thuộc hàng thứ nhất không? Câu trả lời của bạn nói gì về moment lưỡng cực?
3. Hàng $\mathrm{A_{2g}}$ của hình bát diện có 1; 1; −1; −1; 1 cho $E$, $C_3$, $C_2'$, $C_4$, $C_2$. Hãy chép các đặc biểu của nó cho năm loại phép quay của hình vuông, và tìm hàng của nó ở đó.
4. Một người bạn nói: "Ít phép hơn thì phải có nhiều mức hơn." Hãy nêu một trường hợp trong bảng cho thấy câu này sai.
:::
