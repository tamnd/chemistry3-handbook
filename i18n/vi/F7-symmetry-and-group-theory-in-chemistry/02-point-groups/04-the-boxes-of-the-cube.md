---
title: Các ô của hình lập phương
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/04-the-boxes-of-the-cube.md
source_hash: bf1f5567
translator: agent:vi-2026-12
reviewed_by: ""
---

Có hai loại phân tử đã rời lối đi từ sớm: loại nằm vừa trong hình lập phương hay quả cầu, và loại nằm trên một đường thẳng. Bây giờ ta trở lại với chúng. Loại thứ nhất có nhiều phép đến mức bạn cần một cách đếm mà không phải lập danh sách. Loại thứ hai có nhiều phép hơn bất cứ con số nào đếm được.

## Methane ngồi trong hình lập phương {#sec:knd-cube}

Hãy lấy một hình lập phương và đánh dấu bốn trong tám đỉnh, sao cho không có hai đỉnh đánh dấu nào chung một cạnh. Đặt một nguyên tử hydrogen lên mỗi đỉnh có dấu và một nguyên tử carbon vào giữa. Đó là methane (@fig:sha-tetrahedron-in-a-cube). Mỗi phép của methane là một phép của hình lập phương, nhưng ngược lại thì không: phép quay một phần tư vòng của hình lập phương đưa các đỉnh có dấu đến các đỉnh không có dấu.

::: figure fig:knd-methane-cube {fig=f7-02-methane-in-a-cube width=1 interactive=methane-in-a-cube}
Methane trong hình lập phương. Mỗi trục bậc ba đi vào ở một nguyên tử hydrogen và đi ra ở đỉnh trống đối diện. Các trục bậc hai đi qua điểm giữa của các mặt. Mỗi trục ấy còn mang một $S_4$.
:::

Bạn có thể chỉ tay vào từng loại phép.

- $E$: 1.
- $C_3$: bốn trục, mỗi trục đi qua một nguyên tử hydrogen và có một phép quay 120° và một phép quay 240°: 8.
- $C_2$: ba trục qua điểm giữa của hai mặt đối diện: 3.
- $S_4$: cũng ba trục ấy, góc 90° và góc 270°: 6.
- $\sigma_\mathrm{d}$: mỗi gương chứa một cạnh của tứ diện và điểm giữa của cạnh đối diện. Có sáu cạnh: 6.

Tất cả là $1 + 8 + 3 + 6 + 6 = 24$. Ô này gọi là $\mathrm{T_d}$. Chữ T là của "tetrahedron", tức là tứ diện, còn chữ d là của các gương, vì chúng đứng giữa các trục bậc hai. Phân tử không có tâm: đối diện với mỗi nguyên tử hydrogen, đỉnh của hình lập phương để trống.

## Đếm mà không cần danh sách

Làm sao bạn chắc chắn là không thiếu phép nào? Có một cách đếm không cần danh sách. Cách ấy hỏi hai câu về *một* nguyên tử.

::: proposition prop:knd-count (Số chỗ nhân với số phép đứng yên) {lean="none: dạng tổng quát là một định lí về nhóm, Chương 4 sẽ trở lại với nó"}
Hãy chọn một nguyên tử. Đếm số chỗ mà các phép có thể đưa nó đến, kể cả chỗ của chính nó. Đếm số phép để nó yên tại chỗ. Số tất cả các phép bằng tích của hai số ấy.
:::

Vì sao như thế? Hãy lấy methane và chọn nguyên tử hydrogen ở trên cùng. Các phép có thể đưa nó đến 4 chỗ. Bây giờ hãy chia 24 phép theo chỗ mà nguyên tử này đến: được bốn chồng. Chúng tôi khẳng định rằng bốn chồng bằng nhau. Chồng "ở yên trên cùng" gồm các phép của một cái kiềng ba chân: $E$, hai phép quay và ba phép gương, tức là 6. Bây giờ hãy lấy một phép $M$ đưa nguyên tử từ trên cùng sang bên trái. Làm một phép bất kì trong sáu phép trên trước, rồi làm $M$. Nguyên tử ở yên trên cùng rồi sang trái, nên cả sáu kết quả đều thuộc chồng "sang trái". Đó là sáu phép khác nhau. Và chồng này không còn phép nào khác: nếu một phép đưa nguyên tử sang trái, hãy làm tiếp phép ngược của $M$, thì nguyên tử trở lại trên cùng, vậy bạn có một trong sáu phép kia. Mỗi chồng có 6 phép, và $4 \times 6 = 24$.

Trong lập luận này không có gì là riêng của methane. Nó đúng với mọi phân tử và với mọi nguyên tử trong phân tử.

::: example ex:knd-orders (Bảy phân tử trong bảy dòng)
*Đề bài cho.* Mô hình của bảy phân tử.

*Cần tìm.* Số phép của mỗi phân tử, chỉ dùng một nguyên tử.

| Phân tử | Nguyên tử | Số chỗ | Các phép để nó đứng yên | Tất cả các phép | Ô |
|---|---|---|---|---|---|
| nước | H | 2 | 2: $E$, mặt phẳng phân tử | 4 | $\mathrm{C_{2v}}$ |
| ammonia | H | 3 | 2: $E$, một gương | 6 | $\mathrm{C_{3v}}$ |
| $\ce{XeF4}$ | F | 4 | 4: $E$, phép quay nửa vòng, hai gương | 16 | $\mathrm{D_{4h}}$ |
| methane | H | 4 | 6: như ammonia | 24 | $\mathrm{T_d}$ |
| benzene | H | 6 | 4: $E$, phép quay nửa vòng, hai gương | 24 | $\mathrm{D_{6h}}$ |
| $\ce{SF6}$ | F | 6 | 8: như $\ce{BrF5}$ | 48 | $\mathrm{O_h}$ |
| $\ce{C60}$ | C | 60 | 2: $E$, một gương | 120 | $\mathrm{I_h}$ |

*Kiểm tra lại.* Hãy dùng một nguyên tử khác. Trong ammonia, nguyên tử nitơ có 1 chỗ, và cả 6 phép đều để nó yên ở đó: $1 \times 6 = 6$. Lấy nguyên tử nào thì tích cũng như nhau.
:::

Methane và benzene có cùng số phép, mà không ai xếp chúng vào một ô. Benzene có một trục bậc sáu, methane thì không.

## Sáu nguyên tử xung quanh: trọn hình lập phương

Trong sulfur hexafluoride, sáu nguyên tử fluorine nằm ở giữa sáu mặt của một hình lập phương. Lần này mỗi phép của hình lập phương đều là một phép của phân tử, và có 48 phép.

::: figure fig:knd-sf6-cube {fig=f7-02-sf6-in-a-cube width=1 interactive=sf6-in-a-cube}
Sulfur hexafluoride trong hình lập phương. Các trục bậc bốn đi qua các nguyên tử fluorine, các trục bậc ba đi qua các đỉnh, và các trục bậc hai đi qua điểm giữa của các cạnh.
:::

::: figure fig:knd-count {fig=f7-02-count-24-count-48 width=1}
Các phép của methane và của sulfur hexafluoride, xếp thành hàng. Cột bên phải cho biết phải chỉ tay vào đâu.
:::

Một nửa trong 48 phép là phép quay: $1 + 8 + 6 + 6 + 3 = 24$. Đó là 24 phép quay của hình lập phương trong @ex:kal-cube-turns. Nửa còn lại bạn có mà không phải làm gì thêm. Phân tử có tâm, nên mỗi phép quay, làm tiếp phép nghịch đảo, cho thêm một phép nữa. Ô này là $\mathrm{O_h}$, đặt theo "octahedron", tức là bát diện.

Cái bẫy ở đây là một hình dạng gần đúng. Nếu hai trong sáu nguyên tử xung quanh khác bốn nguyên tử kia, như trong một phức chất có bốn phối tử loại này và hai phối tử loại khác, thì danh sách ngắn đi rất nhiều. Trong sách, chữ "bát diện" thường chỉ có nghĩa là "sáu nguyên tử xung quanh, vuông góc với nhau". Ô $\mathrm{O_h}$ thì đòi hỏi sáu nguyên tử *như nhau*, ở khoảng cách bằng nhau.

## Quả cầu sáu mươi nguyên tử

$\ce{C60}$ là một cái lồng gồm sáu mươi nguyên tử carbon, có mười hai mặt năm cạnh và hai mươi mặt sáu cạnh. Trông nó như quả bóng đá. Cả sáu mươi nguyên tử đều như nhau: với hai nguyên tử bất kì, luôn có một phép đưa nguyên tử này đến nguyên tử kia.

::: figure fig:knd-ball {fig=f7-02-ball-of-sixty width=1 interactive=ball-of-sixty}
Quả cầu sáu mươi nguyên tử carbon với sáu trục bậc năm. Mỗi trục đi vào ở giữa một mặt năm cạnh và đi ra ở giữa một mặt năm cạnh khác. Vị trí các nguyên tử được tính từ hình dạng, với hai độ dài liên kết.
:::

Hãy đếm các phép quay ở các mặt và các cạnh. Mười hai mặt năm cạnh, đối diện nhau từng đôi một, cho sáu trục bậc năm, mỗi trục có 4 phép quay: 24. Hai mươi mặt sáu cạnh cho mười trục. Phép quay 60° không khớp, vì quanh một mặt như thế các mặt năm cạnh và sáu cạnh xen kẽ nhau. Vậy đó là những trục bậc ba, mỗi trục có 2 phép quay: 20. Ba mươi cạnh nằm giữa hai mặt sáu cạnh cho mười lăm trục bậc hai: 15. Cùng với $E$ là $1 + 24 + 20 + 15 = 60$ phép quay. Cái lồng có tâm, nên con số này nhân đôi thành 120. Kết quả khớp với dòng cuối của @ex:knd-orders. Ô này là $\mathrm{I_h}$, đặt theo "icosahedron", tức là khối hai mươi mặt. Trong các phân tử không phải là đường thẳng, bạn khó mà gặp danh sách nào dài hơn.

Có vài ô hiếm cho đủ họ này: $\mathrm{T}$, $\mathrm{O}$ và $\mathrm{I}$ chỉ có các phép quay, và $\mathrm{T_h}$, có các phép quay của methane và một tâm. Bạn khó gặp chúng ở các phân tử nhỏ. Bạn chỉ cần biết là có những ô ấy, và hãy tìm gương trước khi viết chữ d hay chữ h.

## Các đường thẳng {#sec:knd-lines}

Hydrogen chloride và carbon dioxide là những đường thẳng. Phép quay nào quanh đường ấy cũng là một phép của phân tử, dù là 1°, 0,1° hay một góc không có tên. Mặt phẳng nào chứa đường ấy cũng là một gương. Vì thế danh sách không có chỗ kết thúc, và con số trong tên là dấu của "vô tận".

::: figure fig:knd-lines {fig=f7-02-line-molecules width=1}
Hydrogen chloride và carbon dioxide. Góc nào cũng khớp. Chỉ carbon dioxide có hai đầu như nhau, vì thế có gương ngang, có tâm, và có vô số trục bậc hai nằm ngang.
:::

Hai ô này khác nhau ở một điều, đó là hai đầu.

- *Hai đầu khác nhau:* $\mathrm{C_{\infty v}}$. Ví dụ là $\ce{HCl}$, $\ce{HCN}$, $\ce{N2O}$ và $\ce{COS}$. Hãy cẩn thận với $\ce{N2O}$: các nguyên tử xếp theo thứ tự N-N-O, nên hai đầu không giống nhau.
- *Hai đầu như nhau:* $\mathrm{D_{\infty h}}$. Ví dụ là $\ce{H2}$, $\ce{CO2}$ và $\ce{C2H2}$. Các phân tử này có tâm.

Muốn phân biệt chúng, bạn hỏi một câu thôi: có tâm không?

::: figure fig:knd-which-cube {fig=f7-02-check-which-cube width=1}
Cho phần tự kiểm tra: bốn phân tử. Ba phân tử thuộc các ô của hình lập phương, một phân tử thì không.
:::

::: check chk:cube
1. Phân tử nào trong @fig:knd-which-cube không thuộc ô nào của hình lập phương? Ô của nó là gì?
2. Hãy đếm số phép của hình lập phương bằng một đỉnh của nó. Đỉnh ấy có bao nhiêu chỗ, và những phép nào để nó yên tại chỗ?
3. Silicon tetrafluoride, $\ce{SiF4}$, có hình dạng như methane. Có bao nhiêu phép là phép gương, và các gương ở đâu?
4. $\ce{CS2}$ nằm trong ô nào, và $\ce{COS}$ nằm trong ô nào?
:::
