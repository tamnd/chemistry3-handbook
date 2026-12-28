---
title: Đi vào không gian
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/04-into-space.md
source_hash: 0ac2bc3a
translator: agent:vi-2026-12
reviewed_by: ""
---

Tinh thể không phẳng. Vậy ta phải học lại bao nhiêu trong những trang vừa rồi? Ít hơn bạn lo. Năm bậc vẫn là năm bậc ấy, như ta đã thấy. Cái mới là bước thứ ba, và chỗ cho thêm một loại phép nữa.

## Mười bốn mạng {#sec:wlp-fourteen}

Ba bước không cùng nằm trong một mặt phẳng làm ra một mạng trong không gian, và cái hộp giữa chúng là một ô. Người ta xếp các ô theo hình dạng thành bảy hệ. Một số hộp còn mang được thêm một điểm ở chính giữa, hoặc những điểm trên các mặt, mà không mất phép quay hay gương nào. Nếu đếm hết, bạn được 14 (@fig:wlp-fourteen).

| Hình dạng của hộp | Số mạng | Phép quay lớn nhất |
| ------------------------ | ------------ | ---------- |
| tam tà: không có gì đặc biệt | 1 | không có |
| đơn tà: một cạnh vuông góc với hai cạnh kia | 2 | 2 |
| trực thoi: ba góc vuông | 4 | 2 |
| tứ phương: đáy vuông | 2 | 4 |
| mặt thoi: hình lập phương bị kéo dọc theo đường chéo | 1 | 3 |
| lục phương: đáy có góc 60° và 120° | 1 | 6 |
| lập phương | 3 | 4 |

: Bảy hệ với 14 mạng của chúng.

::: figure fig:wlp-fourteen {fig=f7-13-fourteen-lattices width=1 interactive=fourteen-lattices}
14 mạng trong không gian, mỗi mạng một hộp. Các điểm ở giữa hộp và giữa các mặt cũng là điểm của mạng như những điểm khác.
:::

Tổng của cột giữa là 14. Chúng tôi nêu con số này ra mà không chỉ ra nó. Tên của một mạng bắt đầu bằng một chữ cái: P khi chỉ có điểm ở các đỉnh, I khi có thêm một điểm ở giữa hộp, F khi có một điểm trên mỗi mặt, C khi có một điểm trên đáy và một điểm trên nắp. Mạng mặt thoi mang chữ R. Ba mạng của hình lập phương chính là những cái hộp của kim loại mà bạn gặp trong Tập S14. Ở đó, mỗi điểm có một nguyên tử ngồi lên. Nói chung thì trên điểm không cần có gì cả.

## Một phép quay leo lên {#sec:wlp-screw}

Trên mặt phẳng, phép gương có thể nhận thêm một phép đẩy dọc theo đường của nó, và thế là có phép trượt gương. Trong không gian, phép quay cũng làm được như vậy dọc theo trục của nó. Phép ấy gọi là [phép xoắn]{.idx}: vừa quay, vừa đẩy đi dọc theo trục (@fig:wlp-screw). Bạn đã biết nó từ cầu thang xoắn ốc. Không bậc thang nào nằm ngay trên bậc trước nó. Hãy quay đi một bậc *và* leo lên một bậc, và tất cả đều khớp.

::: figure fig:wlp-screw {fig=f7-13-screw-in-a-crystal width=1 interactive=screw-in-a-crystal}
Bốn trục bậc 3 và bậc 6. Từ vật này sang vật kế tiếp, bạn quay đi một góc và leo lên một phần của ô, phần mà con số nhỏ cho biết.
:::

Được leo bao xa? Hãy làm phép ấy $n$ lần. Các phép quay cộng lại thành trọn một vòng, nên chỉ còn một phép đẩy đơn thuần, và nó phải là một bước của mạng. Với trục $n_m$, phép đẩy là $m/n$ của ô. Vậy $2_1$ là quay nửa vòng kèm nửa ô, còn $6_3$ là quay 60° kèm 3/6 của ô, tức là một nửa. Trục $3_1$ leo một phần ba, còn $3_2$ leo hai phần ba. Hãy nhìn hai trục ấy trong hình: chúng là cùng một cầu thang, một lần xoắn phải và một lần xoắn trái. Cái này là ảnh trong gương của cái kia. Nhờ thế mà một tinh thể có thể thuận tay phải hay tay trái, dù các nguyên tử của nó thì không.

Gương cũng có thêm chỗ. Trong không gian, nó là một mặt phẳng, và phép đẩy trong một phép trượt gương có thể đi theo bất kì hướng nào *trong* mặt phẳng ấy. Chữ cái trong tên cho biết đi theo hướng nào: $a$, $b$ hoặc $c$ là nửa ô dọc theo một trong ba bước, $n$ là đi chéo.

## Ba mươi hai lớp {#sec:wlp-classes}

Một bông tuyết riêng lẻ không cho thấy chút gì của những điều này. Nhìn từ bên ngoài, không ai thấy được rằng một số phép có kèm phép đẩy vài phần mười nanômét. Nếu ta quên các phép đẩy đi thì còn lại gì?

::: definition def:wlp-crystal-class (Lớp tinh thể) {lean="none: một định nghĩa"}
Hãy lấy mọi phép của một tinh thể, và bỏ hết các phép đẩy. Cái còn lại là một nhóm gồm những phép quay và phép quay phản xạ quanh một điểm. Nó gọi là **lớp tinh thể** của tinh thể ấy.
:::

Vậy lớp là một nhóm điểm, một trong những nhóm mà bạn đã gặp ở Chương 2. Nhưng chỉ năm bậc được phép. Vì thế danh sách ngắn. Ở @sec:fbd-classes, một chương trình đã đếm nó, trong đó mỗi lớp là một ô của cái bảng, và lí do của năm bậc khi ấy còn để ngỏ. Bây giờ bạn đã có lí do, và bạn đếm được trên giấy.

| Họ trong Chương 2 | Các thành viên | Số lớp |
| -------------------------------- | -------------------------------------- | ---- |
| $\mathrm{C}_n$: một trục | $\mathrm{C}_1$, $\mathrm{C}_2$, $\mathrm{C}_3$, $\mathrm{C}_4$, $\mathrm{C}_6$ | 5 |
| $\mathrm{C}_{n\mathrm{v}}$: gương dọc theo trục | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{C}_{n\mathrm{h}}$: một gương ngang trục | $\mathrm{C_s}$ và $n = 2, 3, 4, 6$ | 5 |
| $\mathrm{D}_n$: phép quay nửa vòng quanh trục ngang | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{D}_{n\mathrm{h}}$ | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{D}_{n\mathrm{d}}$ | $n = 2, 3$ | 2 |
| chỉ có trục quay phản xạ | $\mathrm{C_i}$, $\mathrm{S_4}$, $\mathrm{S_6}$ | 3 |
| hình lập phương và hình tứ diện | $\mathrm{T}$, $\mathrm{T_h}$, $\mathrm{T_d}$, $\mathrm{O}$, $\mathrm{O_h}$ | 5 |

: Các lớp tinh thể, đếm theo họ.

Chỉ một dòng cần nghĩ một chút. Vì sao $\mathrm{D}_{n\mathrm{d}}$ dừng ở 3? Các nhóm này có một trục quay phản xạ với bậc gấp đôi. $\mathrm{D_{4d}}$ sẽ cần $S_8$, còn $\mathrm{D_{6d}}$ sẽ cần $S_{12}$. Phần quay của chúng có bậc 8 hoặc 12, mà một mạng không cho phép điều đó.

::: proposition prop:wlp-count-of-classes (Ba mươi hai lớp) {lean="none: được đếm ở đây, và bằng một chương trình"}
Có 32 lớp tinh thể. Trong số đó

- 11 lớp có tâm nghịch đảo;
- 11 lớp chỉ có phép quay, nên tinh thể của chúng có thể có một dạng trái và một dạng phải;
- 10 lớp để yên một hướng, nên tinh thể của chúng có thể có một đầu cộng và một đầu trừ;
- 20 lớp có thể cho điện áp khi bạn ép chúng.
:::

Hai trong bốn dòng này dễ thấy. Một mũi tên đi từ trừ sang cộng phải khớp sau mọi phép. Tâm nghịch đảo lật ngược nó, và phép quay nửa vòng quanh trục ngang cũng vậy. Còn lại hai họ $\mathrm{C}_n$ và $\mathrm{C}_{n\mathrm{v}}$ cùng với $\mathrm{C_s}$: 5, 4 và 1 cộng lại là 10. Ép thì là chuyện khác, vì lực ép không có phía trước và phía sau. Từ @prop:fbd-voltage, bạn biết rằng có tâm thì không có điện áp. Vậy 11 lớp bị loại, và còn lại 21. Một trong số đó, $\mathrm{O}$, có nhiều phép quay đến mức chúng cũng cấm điện áp (@ex:fbd-count-of-classes). Thế là 20. Hãy đọc những dòng như vậy cho cẩn thận. Chúng nói các phép *cho phép* điều gì. Điện áp lớn bao nhiêu, và có đo được hay không, thì không nhóm nào cho bạn biết.

::: figure fig:wlp-classes {fig=f7-13-thirty-two-classes width=1}
32 lớp với cả hai tên. Các dấu cho biết mỗi lớp cho phép điều gì.
:::

Cũng cái bảng ấy cho thấy bộ tên thứ hai, bộ tên của những người nghiên cứu tinh thể. Họ viết các trục theo thứ tự, một gạch ngang trên con số cho trục có kèm nghịch đảo, và chữ m cho gương. $4/m$ là một trục bậc 4 với một gương ngang trục. Ở Chương 2, nó là $\mathrm{C_{4h}}$.

## Hai trăm ba mươi {#sec:wlp-ice}

Hãy gộp tất cả lại: một mạng, một lớp, và với mỗi phép quay, mỗi gương thì hỏi xem nó có kèm phép đẩy không. Mọi phép của một tinh thể gộp lại, kể cả các bước và các phép đẩy, là [nhóm không gian]{.idx} của nó. Có 230 nhóm. Nếu một nhóm và ảnh trong gương của nó chỉ tính một lần thì có 219, vì 11 nhóm đi thành cặp như $3_1$ và $3_2$. Điều này chúng tôi cũng chỉ nêu ra. Fedorov và Schoenflies đã tìm ra các nhóm ấy năm 1891, mỗi người tự làm riêng, rồi so danh sách của nhau qua thư [@wikipediaspacegroup2026].

::: figure fig:wlp-three-numbers {fig=f7-13-from-class-to-space-group width=1}
Ba danh sách tên, và mỗi danh sách đếm cái gì. Ba con số thuộc về ba câu hỏi khác nhau.
:::

Con số ấy có đáng sợ không, khi phải học thuộc? Không ai học thuộc cả. Người ta đọc cái tên, từng chữ một.

::: example ex:wlp-ice (Đọc tên của nước đá)
Tên ấy là $P6_3/mmc$ (@fig:wlp-three-views). Hãy đọc to lên: "P sáu ba trên m m c". Cấu trúc này được biết nhờ tia X: ở 243 K, cái hộp có đáy 120° với $a$ = 4,506 Å và chiều cao $c$ = 7,346 Å, và nó chứa bốn phân tử nước [@goto1990].

*P.* Mạng chỉ có điểm ở các đỉnh của hộp. Trong hộp có bốn phân tử và một điểm mạng. Vậy các phân tử không phải là mạng.

*$6_3$.* Trục quay 60° và leo lên nửa $c$. Đó là 3,67 Å.

*$/m$.* Có một gương nằm ngang trục này.

*m.* Chữ tiếp theo nói về các mặt phẳng vuông góc với bước $\mathbf a$. Chúng là gương.

*c.* Chữ cuối nói về các mặt phẳng nằm xen giữa những mặt kia. Riêng chúng thì không phải là gương. Chúng là mặt trượt, với phép đẩy nửa $c$.

*Bông tuyết giữ lại gì?* Hãy bỏ hết các phép đẩy: $6/mmm$, hay $\mathrm{D_{6h}}$ theo tên của Chương 2, với 24 phép. Một chương trình đã đi qua 24 loại phép trong tệp cấu trúc. Mười hai loại không kèm phép đẩy, còn mười hai loại kia cần nửa $c$. Phép quay 60° thuộc loại sau. *Không có một đường nào xuyên qua tinh thể nước đá mà quanh đó bạn quay nó được 60° và thấy nguyên tử nào cũng nằm vào chỗ có sẵn.* Bạn còn phải leo lên 3,67 Å. Trên bông tuyết, bạn thấy sáu nhánh như nhau, vì không ai nhìn thấy được 3,67 Å.
:::

::: figure fig:wlp-ice {fig=f7-13-ice-and-its-moves width=1 interactive=ice-and-its-moves}
Các nguyên tử oxygen của nước đá, với một trục xoắn và một mặt trượt. Phép quay 60° mà không kèm phép đẩy thì đặt các nguyên tử ra bên cạnh chỗ của chúng.
:::

Một lời cho ngay thẳng. Trong nước đá, nguyên tử oxygen nào cũng có một chỗ, nhưng các nguyên tử hydrogen thì không giữ mãi một chỗ. Giữa hai nguyên tử oxygen có hai chỗ cho hydrogen, và tính trung bình thì mỗi chỗ có người ngồi một nửa số lần. Cái tên $P6_3/mmc$ thuộc về *trung bình* ấy. Một mẩu nước đá riêng lẻ, với mỗi nguyên tử hydrogen ở đúng chỗ của nó lúc này, không có lấy một phép nào trong số đó. Đối xứng trong tinh thể thường là một câu nói về trung bình trên rất nhiều ô.

::: figure fig:wlp-check-names {fig=f7-13-check-read-the-name width=1}
Cho phần tự kiểm tra: ba cái tên, từng chữ một, với những ô trống.
:::

::: check chk:wlp-names-in-space
1. Điền vào các ô trống của @fig:wlp-check-names: mạng, lớp tinh thể, và những kí hiệu nào có kèm phép đẩy.
2. Bạn làm phép của trục $4_1$ bốn lần. Bạn đang ở đâu? Còn với $4_2$ thì sao?
3. Một tinh thể có lớp $\mathrm{C_{2h}}$. Khi bị ép, nó có thể cho điện áp không?
4. Vì sao không có lớp $\mathrm{C_{5v}}$, dù có những phân tử mang nhóm này?
5. Có 17 cái tên cho giấy dán tường và 32 lớp cho tinh thể. Nếu cũng bỏ các phép đẩy ở giấy dán tường, bạn sẽ tìm được bao nhiêu lớp?
:::
