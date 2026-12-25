---
title: Những ô có trục ngang
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/03-boxes-with-axes-across.md
source_hash: 54c33eee
translator: agent:vi-2026-12
reviewed_by: ""
---

Câu 4 quyết định chữ in hoa, và cũng là câu hay bị trả lời sai nhất. Trong một nghiên cứu với 17 sinh viên, các trục vuông góc với trục chính thuộc số những yếu tố bị bỏ sót nhiều nhất trên giấy [@markut2023]. Lí do rất dễ hiểu. Một trục như thế có thể đi qua khoảng trống, nơi hình vẽ không có nét nào cho thấy nó.

## Bắt đầu với một phân tử phẳng {#sec:knd-across}

Boron trifluoride phẳng, có ba nguyên tử fluorine cách nhau 120° quanh nguyên tử boron. Trục chính có bậc 3 và vuông góc với mặt phẳng phân tử. Bây giờ hãy kẹp mô hình giữa hai ngón tay: một ngón ở một nguyên tử fluorine, ngón kia ở phía đối diện, giữa hai nguyên tử fluorine còn lại. Quay 180°. Nguyên tử fluorine dưới ngón tay bạn đứng yên, hai nguyên tử kia đổi chỗ cho nhau. Mô hình trông vẫn như trước.

Vậy có một trục bậc hai vuông góc với trục chính. Bạn có phải tìm thêm nữa không? Không. Hai nguyên tử fluorine kia mỗi nguyên tử cho một trục, và có một quy tắc nói rằng phải như thế.

::: figure fig:knd-axes-across-bf3 {fig=f7-02-axes-across-bf3 width=1 interactive=axes-across-bf3}
Boron trifluoride với trục chính và ba trục bậc hai nằm ngang. Mỗi trục trong ba trục ấy đi vào ở một nguyên tử fluorine và đi ra ở giữa hai nguyên tử kia.
:::

::: proposition prop:knd-axes-across (Một trục ngang cho n trục) {lean="none: một mệnh đề về phép quay, giải thích ở đoạn sau đó"}
Nếu có một trục bậc hai vuông góc với một trục bậc $n$ thì có $n$ trục như thế. Hai trục cạnh nhau làm thành góc $180°/n$.
:::

Hãy nhìn phân tử từ trên, dọc theo trục chính. Phép quay nửa vòng quanh một đường nằm trong tờ giấy làm hai việc. Nó đưa các điểm ở bên này của đường sang bên kia, như một đường gương vẫn làm. Và nó đổi trên thành dưới, điều mà từ đó bạn không thấy được. Hai phép quay nửa vòng như thế, làm liền nhau, đổi trên thành dưới hai lần, nên phần này mất đi. Phần còn lại vẫn là cái bản lề: hai đường gương làm thành góc $\alpha$ cho phép quay góc $2\alpha$ quanh trục chính (@sec:kal-hinge). Hãy đọc theo chiều ngược lại, như ở @prop:knd-mirrors-along. Phép quay nửa vòng quanh một trục ngang, rồi phép quay $360°/n$ quanh trục chính, gộp lại là phép quay nửa vòng quanh một đường cách đường cũ $180°/n$. Có đủ chỗ cho $n$ đường như thế.

Hãy đếm số đường, đừng đếm số đầu. Trong $\ce{BF3}$, ba đường có sáu đầu, cứ 60° một đầu. Ba đầu ở các nguyên tử fluorine và ba đầu ở giữa chúng, và hai đầu của cùng một đường trông khác nhau.

::: example ex:knd-boron-trifluoride (Mười hai phép của boron trifluoride)
*Đề bài cho.* Phân tử phẳng $\ce{BF3}$, ba nguyên tử như nhau cách nhau 120°.

*Cần tìm.* Ô của phân tử và mọi phép.

*Sáu câu hỏi.* Đường thẳng? Không. Hình lập phương? Không, chỉ có một trục bậc 3. Trục chính có bậc 3. Có trục ngang không? Có, mỗi nguyên tử fluorine có một trục đi qua. Có gương ngang không? Có, đó là mặt phẳng phân tử. Đến đây ta dừng được: ô là $\mathrm{D_{3h}}$.

*Các phép.* Ta đi qua từng loại và chỉ vào từng phép.

| Loại | Ở đâu | Bao nhiêu |
|---|---|---|
| $E$ | | 1 |
| $C_3$ | trục chính, quay 120° và quay 240° | 2 |
| $C_2$ | mỗi nguyên tử fluorine có một trục đi qua | 3 |
| $\sigma_\mathrm{h}$ | mặt phẳng phân tử | 1 |
| $S_3$ | trục chính, quay 120° và quay 240°, mỗi lần kèm gương | 2 |
| $\sigma_\mathrm{v}$ | đi qua một nguyên tử fluorine, vuông góc với mặt phẳng phân tử | 3 |

*Kết quả.* $1 + 2 + 3 + 1 + 2 + 3 = 12$ phép.

*Kiểm tra lại.* Một nguyên tử fluorine có thể đến 3 chỗ. Có bốn phép để nó yên tại chỗ: $E$, phép quay nửa vòng quanh trục đi qua nó, mặt phẳng phân tử, và gương đứng vuông góc với mặt phẳng ấy. Và $3 \times 4 = 12$. Mục sau cho thấy vì sao cách kiểm tra này đúng.
:::

Phosphorus pentafluoride có cùng danh sách ấy. Nó có thêm hai nguyên tử fluorine trên trục chính, một ở trên và một ở dưới. Mỗi phép quay nửa vòng quanh trục ngang đổi chỗ hai nguyên tử này, và gương ngang cũng vậy. Trong mười hai phép không phép nào mất đi, và cũng không có phép mới.

## Hai trục ẩn mình {#sec:knd-allene}

Allene là phân tử làm phần lớn mọi người vấp ngã. Hãy cầm mô hình sao cho ba nguyên tử carbon đứng thẳng. Nhóm $\ce{CH2}$ ở trên nằm từ trái sang phải, nhóm ở dưới nằm từ trước ra sau. Bạn thấy một trục bậc hai dọc theo các nguyên tử carbon, và hai gương chứa trục ấy. Nếu dừng ở đây, bạn viết $\mathrm{C_{2v}}$, ô của nước. Nhưng bạn đã bỏ qua câu 4.

Hãy nhìn từ trên xuống. Các nguyên tử hydrogen phía trên nằm ở 0° và 180°, các nguyên tử phía dưới ở 90° và 270°. Bây giờ hãy nghĩ đến một đường ở 45°, đi qua nguyên tử carbon giữa. Nó không chạm nguyên tử hydrogen nào và không chạm liên kết nào. Phép quay nửa vòng quanh đường ấy đưa nguyên tử hydrogen từ 0° đến 90° và đổi trên thành dưới. Vậy một nguyên tử hydrogen phía trên đến chỗ của một nguyên tử phía dưới. Ba nguyên tử kia cũng thế. Đường ở 45° là một trục, và theo quy tắc thì còn một trục thứ hai, ở 135°.

::: figure fig:knd-axes-across-hidden {fig=f7-02-axes-across-hidden width=1 interactive=axes-across-hidden}
Allene và hai trục ẩn mình của nó. Chúng đi qua nguyên tử carbon giữa, và nằm chính giữa mặt phẳng của hai đầu.
:::

::: example ex:knd-allene (Allene và tám phép của nó)
*Đề bài cho.* $\ce{H2C=C=CH2}$, hai đầu đặt chéo nhau thành chữ thập.

*Cần tìm.* Ô của phân tử và mọi phép.

*Sáu câu hỏi.* Đường thẳng? Không, các nguyên tử hydrogen nằm ngoài đường. Hình lập phương? Không trục nào có bậc từ 3 trở lên. Trục chính là đường của các nguyên tử carbon, bậc 2. Có trục ngang không? Có, hai trục, ở 45° và 135°. Có gương ngang không? Không: nó sẽ đặt các nguyên tử hydrogen phía trên xuống ngay dưới chỗ cũ của chúng, mà ở đó đầu dưới không có nguyên tử nào. Có gương dọc không? Có. Ô là $\mathrm{D_{2d}}$.

*Các phép.* $E$; phép quay nửa vòng $C_2$ quanh trục chính; hai phép quay nửa vòng quanh hai trục ngang; hai gương, mỗi gương chứa một nhóm $\ce{CH2}$; và hai phép quay phản xạ $S_4$, góc 90° và góc 270°, quanh trục chính.

*Kết quả.* $1 + 1 + 2 + 2 + 2 = 8$ phép, gấp đôi số phép của nước.

*Kiểm tra lại.* Một nguyên tử hydrogen có thể đến 4 chỗ. Có hai phép để nó yên tại chỗ, là $E$ và một phép gương. Và $4 \times 2 = 8$.
:::

Có một mẹo làm những trục như thế hiện ra trên giấy. Hãy vẽ phân tử *như khi nhìn dọc theo trục chính*. Dùng chấm đặc cho nguyên tử phía trước và vòng rỗng cho nguyên tử phía sau. Khi đó trục ngang là đường đưa mỗi chấm đến một vòng cùng loại.

::: figure fig:knd-look-along {fig=f7-02-look-along-the-axis width=1}
Allene và ethane, nhìn dọc theo trục chính. Chấm đặc là nguyên tử hydrogen phía trước, vòng rỗng là nguyên tử phía sau. Các đường nét đứt là trục ngang. Mỗi đường nằm chính giữa một chấm và một vòng.
:::

Từ đó có một quy tắc cho mắt. Hãy tìm đường nằm *chính giữa một nguyên tử phía trước và một nguyên tử phía sau*. Nếu phân tử có trục ngang thì một trục trong số đó nằm ở đấy.

## Ethane ở ba vị trí {#sec:knd-ethane}

Ethane, $\ce{C2H6}$, có hai nhóm $\ce{CH3}$ trên một liên kết C-C. Liên kết này cho phép hai nhóm quay đối với nhau. Ta nhìn dọc theo liên kết và hỏi nhóm sau lệch so với nhóm trước bao nhiêu độ. Ở 0°, mỗi nguyên tử hydrogen phía sau nấp sau một nguyên tử phía trước. Vị trí này gọi là *che khuất*. Ở 60°, mỗi nguyên tử phía sau đứng chính giữa một khoảng trống, và vị trí này gọi là *xen kẽ* (@sec:dep-staggered). Quay 120° thì mọi thứ lại như ở 0°.

::: figure fig:knd-ethane-turned {fig=f7-02-ethane-turned-by-degrees width=1 interactive=ethane-turned-by-degrees}
Ethane với nhóm sau lệch 0°, 30° và 60°. Cả ba vị trí đều có ba trục ngang. Gương thì chỉ có ở hai vị trí đầu và cuối.
:::

::: example ex:knd-ethane-three-ways (Ethane ở ba vị trí)
*Đề bài cho.* Hai nhóm $\ce{CH3}$ như nhau trên một đường thẳng, lệch nhau 0°, 30° hoặc 60°.

*Cần tìm.* Ba ô.

*Trục chính.* Ở vị trí nào đường C-C cũng có bậc 3, và là trục duy nhất như thế.

*Trục ngang.* Một nguyên tử hydrogen phía trước đứng ở một góc nào đó, và nguyên tử gần nó nhất ở phía sau đứng xa thêm 0°, 30° hoặc 60°. Chính giữa hai nguyên tử ấy có một trục ngang, cách nguyên tử phía trước 0°, 15° hoặc 30°. Cách làm này đúng với *mọi* góc. Theo quy tắc thì có ba trục. Vậy chữ in hoa lúc nào cũng là D, và số phép quay lúc nào cũng bằng nhau: $1 + 2 + 3 = 6$.

*Các gương.* Ở 0°, mặt phẳng cắt ngang điểm giữa liên kết là một gương, và ô là $\mathrm{D_{3h}}$ với 12 phép, ô của $\ce{BF3}$. Ở 60°, mặt phẳng này không phải là gương. Nhưng có ba mặt phẳng chứa trục chính, mỗi mặt phẳng đi qua một nguyên tử hydrogen phía trước và một nguyên tử phía sau, ở hai phía đối diện. Ô là $\mathrm{D_{3d}}$, cũng có 12 phép. Ở 30° thì không có gương nào, và ô là $\mathrm{D_3}$ với 6 phép.

*Kết quả.* $\mathrm{D_{3h}}$, $\mathrm{D_3}$ và $\mathrm{D_{3d}}$, có 12, 6 và 12 phép.

*Kiểm tra lại.* Ở vị trí nào thì một nguyên tử hydrogen cũng có thể đến đủ 6 chỗ. Ở 30°, chỉ $E$ để nó yên tại chỗ, nên $6 \times 1 = 6$. Ở 0° và ở 60°, có thêm một gương để nó yên, nên $6 \times 2 = 12$.
:::

Hãy đẩy thanh trượt từ 0° đến 60° và nghĩ đến danh sách trong lúc đẩy. Vừa đến 1° là sáu trong mười hai phép biến mất ngay. Chúng không mờ dần. Đến 60° thì có sáu phép trở lại, nhưng không phải những phép cũ: danh sách đầu có một gương ngang, còn danh sách cuối có một tâm.

Vậy ô nào mới là ô *của* ethane? Phân tử tự do khi đứng yên thì ở vị trí xen kẽ, nên các bảng ghi $\mathrm{D_{3d}}$. Ai nêu ô cho một phân tử có thể quay bên trong thì phải nói phân tử đang ở vị trí nào.

## Chữ h và chữ d {#sec:knd-names}

Hai hình lăng trụ cho thấy sự khác nhau rõ hơn phân tử. Hãy đặt một tam giác giấy lên bàn, và một tam giác thứ hai ở phía trên nó một quãng, đỉnh ở ngay trên đỉnh. Bạn có hình dạng của ethane che khuất, và mặt phẳng ở chính giữa hai tam giác là một gương: $\mathrm{D_{3h}}$. Bây giờ hãy quay tam giác trên 60°, để mỗi đỉnh đứng trên điểm giữa của một cạnh. Gương ngang mất đi, các gương dọc vẫn còn: $\mathrm{D_{3d}}$.

::: figure fig:knd-n-h-or-n-d {fig=f7-02-n-h-or-n-d width=1}
Một cặp thẳng và một cặp xoay, với ba đỉnh và với bốn đỉnh. Cặp thẳng có gương ngang. Ở cặp xoay, mỗi gương đứng chính giữa hai trục ngang.
:::

Trong ô $\mathrm{D}_{n\mathrm d}$, mỗi gương dọc đứng chính giữa hai trục ngang, và đó là điều chữ d muốn nói. Trong ô $\mathrm{D}_{n\mathrm h}$, các trục ngang nằm *trong* các gương dọc. Vì thế câu 5 đứng trước câu 6. Ô $\mathrm{D}_{n\mathrm h}$ nào cũng có cả gương dọc, nên ai hỏi về gương dọc trước sẽ viết chữ d không đúng chỗ.

::: proposition prop:knd-what-the-name-says (Một cái tên nói gì) {lean="none: các con số suy ra từ cách đếm trong chương này"}
- Chữ in hoa: C khi trục chính không có trục ngang nào, D khi có trục bậc hai vuông góc với trục chính, S khi có trục quay phản xạ và không có gương.
- Con số: bậc của trục chính.
- Chữ thường: h khi có gương vuông góc với trục chính, v khi có các gương chứa trục chính, d khi các gương chứa trục chính đứng giữa các trục ngang, và không có chữ nào khi không có gương.

| Ô | Số phép | | Ô | Số phép |
|---|---|---|---|---|
| $\mathrm{C_1}$ | 1 | | $\mathrm{D}_n$ | $2n$ |
| $\mathrm{C_s}$, $\mathrm{C_i}$ | 2 | | $\mathrm{D}_{n\mathrm h}$ | $4n$ |
| $\mathrm{C}_n$ | $n$ | | $\mathrm{D}_{n\mathrm d}$ | $4n$ |
| $\mathrm{C}_{n\mathrm v}$, $\mathrm{C}_{n\mathrm h}$ | $2n$ | | $\mathrm{T_d}$ | 24 |
| $\mathrm{S}_{2n}$ | $2n$ | | $\mathrm{O_h}$, $\mathrm{I_h}$ | 48; 120 |
:::

Bảng này đáng xem vì quy luật của nó. Một trục cho $n$. Các trục ngang nhân đôi số ấy. Một gương nhân đôi thêm lần nữa, và quanh một trục chính thì không thể có nhiều hơn. Vậy cái tên cho bạn biết phải tìm ra bao nhiêu phép. Nếu bạn đã viết $\mathrm{D_{4h}}$ mà danh sách chỉ có 12 dòng thì hãy quay lại: còn thiếu 4 phép.

::: pitfall
Con số trong $\mathrm{S_4}$ hay $\mathrm{S_6}$ đã là bậc của trục quay phản xạ, và cũng là số phép. Con số trong $\mathrm{D_{2d}}$ là bậc của phép quay chính. Allene có một $S_4$, nhưng không ai gọi ô của nó là "$\mathrm{D_{4d}}$".
:::

::: figure fig:knd-check-across {fig=f7-02-check-axes-across width=1 interactive=check-axes-across}
Cho phần tự kiểm tra: xenon tetrafluoride và ethane xen kẽ. Có bao nhiêu trục vuông góc với trục chính?
:::

::: check chk:axes-across
1. Ở mỗi phân tử trong @fig:knd-check-across, có bao nhiêu trục bậc hai vuông góc với trục chính? Chúng đi qua đâu?
2. Hãy gọi tên ô của $\ce{XeF4}$ và cho biết số phép trước khi bạn liệt kê chúng.
3. Benzene thuộc ô $\mathrm{D_{6h}}$. Có bao nhiêu trục ngang? Chúng chia thành hai loại nào?
4. Bạn quay nhóm sau của ethane đi 100°. Ô là gì?
:::
