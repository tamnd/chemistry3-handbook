---
title: Cũng phép ấy, với những thứ khác
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/03-the-same-move-on-other-things.md
source_hash: 58be215e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bức ảnh chụp cả đội bóng bị quay lộn ngược. Chuyện gì đã xảy ra với người thủ môn? Một người nói: "Bây giờ anh ấy ở đầu kia của bức ảnh." Người khác nói: "Đầu anh ấy chúc xuống." Cả hai đều đúng. Họ đã hỏi hai câu về cùng một phép.

## Những nguyên tử đổi chỗ cho nhau {#sec:mtx-atoms}

Hãy quên các mũi tên $x$ và $y$ một lúc, và chỉ hỏi nguyên tử hydrogen nào của ammonia đi đâu. Bạn lại cần một danh sách những thứ đi đến đâu đó. Lần này danh sách có ba mục: nguyên tử ở chỗ 1, nguyên tử ở chỗ 2 và nguyên tử ở chỗ 3. Và mỗi cột lại là một câu trả lời. Hãy viết số 1 ở chỗ nguyên tử đến, và số không ở hai chỗ kia.

::: example ex:mtx-three-atoms (Ba nguyên tử hydrogen)
*Phép quay.* Nguyên tử ở 1 đến 2. Vậy cột thứ nhất có số 1 ở hàng thứ hai. Nguyên tử ở 2 đến 3, còn nguyên tử ở 3 đến 1:
$$ \mathsf{P}(C_3) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$

*Phép gương $\sigma_1$.* Nguyên tử ở 1 đứng yên, hai nguyên tử kia đổi chỗ:
$$ \mathsf{P}(\sigma_1) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
Sáu trong chín số bằng không. Mỗi hàng và mỗi cột có đúng một số 1, vì nguyên tử nào cũng đến một nơi nào đó, và không có hai nguyên tử nào đến cùng một chỗ. Bạn có đoán như vậy không?

*Đường chéo.* Một số 1 trên đường chéo nghĩa là một nguyên tử đã đi từ chỗ của nó đến chính chỗ ấy. Nó đã ở lại. Vậy tổng đường chéo đếm các nguyên tử ở lại: 3 với $E$, 0 với mỗi phép quay và 1 với mỗi phép gương. Hãy giữ lấy ba số này, 3; 0 và 1. Chúng sẽ trở lại trong từng chương sau.
:::

::: figure fig:mtx-atoms-change {fig=f7-05-atoms-change-places width=1}
Ba nguyên tử có đánh dấu, trước và sau một phép, và ô vuông mô tả phép ấy. Hãy đọc một cột từ trên xuống dưới: "từ đây, đến kia".
:::

Các ma trận này có nhân với nhau như các phép không? Chúng phải như vậy. Hãy cho các nguyên tử đi theo một phép, rồi theo một phép nữa, và nguyên tử nào cũng đến đúng nơi mà tích của hai phép đưa nó đến. Chương trình đã làm ra @fig:mtx-six-by-six cũng nhân cả ba mươi sáu cặp ô vuông này, và được cùng cái bảng ấy.

Như vậy bây giờ nhóm của ammonia có một bộ ma trận 2 × 2, một bộ ma trận 3 × 3 chỉ có số 0 và số 1, và bộ các dấu. Chúng trông chẳng giống nhau chút nào. Chúng có chung một điều, và chính một điều này là đề tài của Chương 4: cái bảng.

## Mũi tên trên mỗi nguyên tử {#sec:mtx-arrows}

Ở Chương 8, phân tử sẽ bắt đầu rung. Muốn nói nó rung thế nào, bạn phải nói mỗi nguyên tử đã đi sang phải bao xa, lên trên bao xa và về phía bạn bao xa. Như thế là ba mũi tên trên mỗi nguyên tử. Nước có ba nguyên tử, nên nó có chín mũi tên. Một phép làm gì với chín mũi tên?

Nó làm cùng một lúc cả hai điều của bức ảnh đội bóng. Nó đưa một nguyên tử đến chỗ mới, và nó quay những mũi tên nằm trên nguyên tử ấy.

::: figure fig:mtx-nine-arrows {fig=f7-05-arrows-on-each-atom width=1 interactive=arrows-on-each-atom}
Nước có ba mũi tên trên mỗi nguyên tử, trước và sau phép quay nửa vòng. Các mũi tên của hai nguyên tử hydrogen đổi chỗ cho nhau *và* quay hướng. Các mũi tên của nguyên tử oxygen ở lại trên nguyên tử của chúng.
:::

Hãy viết điều này thành ma trận, và bạn được một ô vuông chín hàng, có 81 số. Nó không khủng khiếp như ta tưởng. Hãy xếp các hàng và các cột theo nguyên tử: ba cho nguyên tử oxygen, ba cho nguyên tử hydrogen thứ nhất, ba cho nguyên tử thứ hai. Khi đó ô vuông lớn chia thành chín ô vuông nhỏ 3 × 3. Một ô vuông nhỏ thì trống nếu nguyên tử của nó đi đến nơi khác. Nếu không, nó chứa ma trận của @fig:mtx-water-four, lúc nào cũng cùng một ma trận.

::: figure fig:mtx-nine-by-nine {fig=f7-05-nine-by-nine-of-water width=1}
Phép quay nửa vòng của nước, tác động lên chín mũi tên. Nguyên tử đi đâu thì quyết định ô vuông nhỏ nào được lấp đầy. Các mũi tên quay thế nào thì quyết định trong ô ấy có gì.
:::

Hai câu hỏi được tách riêng. *Nguyên tử đi đâu?* cho biết chỗ của ô vuông nhỏ. *Một mũi tên biến thành gì?* cho biết trong ô có gì. Sau hôm nay, bạn sẽ không bao giờ phải viết một ô vuông như thế nữa. Nhưng hãy nhìn thêm một lần đường chéo từ phía trên bên trái đến phía dưới bên phải. Hai nguyên tử hydrogen đã rời chỗ, nên các ô vuông nhỏ của chúng nằm ngoài đường chéo, và chúng không thêm gì vào đó.

::: figure fig:mtx-three-answers {fig=f7-05-one-move-three-matrices width=1}
Một phép, phép gương $\sigma_1$ của ammonia, và ba câu hỏi. Các câu trả lời có bốn, chín và tám mươi mốt số.
:::

Ở ô vuông cuối, chín mũi tên nằm trên ba nguyên tử hydrogen của ammonia. Kể cả nguyên tử nitơ thì có mười hai mũi tên, và mỗi phép có 144 số.

## Các bộ ma trận nhiều vô tận {#sec:mtx-no-end}

::: figure fig:mtx-no-end {fig=f7-05-no-end-of-sets width=1}
Một cầu thang gồm những bộ ma trận cho cùng sáu phép. Con số cho biết các ma trận có bao nhiêu hàng. Có bậc cuối cùng không?
:::

Không có bậc cuối cùng. Bạn có thể lấy các mũi tên trên mọi nguyên tử, hoặc các orbital trên mọi nguyên tử, hoặc các liên kết, hoặc hai phân tử cạnh nhau. Mỗi khi một phép đưa những thứ bạn chọn đến chỗ của nhau, bạn lại được một bộ ma trận, và bộ này nhân với nhau như các phép. Nghe như tin xấu. Một môn học hứa là ngắn gọn lại bắt đầu bằng một danh sách không có điểm cuối.

Tin tốt cần thêm hai mục nữa. Phần lớn các bộ lớn là những bộ nhỏ cải trang. Ở @sec:mtx-atoms-apart, bạn sẽ lấy bộ 3 × 3 của các nguyên tử, xoay nó một chút, và tìm thấy hai bộ nhỏ bên trong. Các dấu, số 1 và ô vuông của $x$ và $y$ là tất cả những gì bạn sẽ cần cho ammonia, dù bạn hỏi gì đi nữa. Điều này đúng cho *mọi* bộ, và Chương 6 cùng Chương 7 sẽ cho thấy vì sao.

::: misconception mis:mtx-one-matrix (Mỗi phép có một ma trận)
**Ý nghĩ ấy:** "Tôi đã tra ma trận của $C_3$. Nó đây."

**Sự thật:** Không có ma trận nào là ma trận *duy nhất* của $C_3$. Có một ma trận cho các mũi tên $x$, $y$, $z$ (@sec:mtx-columns), một ma trận khác cho ba nguyên tử hydrogen (@sec:mtx-atoms), một ma trận khác nữa cho mười hai mũi tên trên mọi nguyên tử của ammonia, và cứ thế. Trước khi viết một ma trận, hãy nói nó tác động lên cái gì. Một thói quen tốt là viết những thứ ấy lên đầu các cột: $x$, $y$, $z$, hoặc H1, H2, H3.

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Nó dễ mắc, vì phần lớn các trang sách chỉ cho thấy một bộ.
:::

::: figure fig:mtx-error-one {fig=f7-05-error-one-move-one-matrix width=1}
Một phép quay, hỏi hai lần. Cái nhãn trên đầu các cột cho biết ta hỏi về cái gì.
:::

::: pitfall pit:mtx-axes-stay (Ma trận dời các trục)
Trong sách này, phân tử dời đi, còn các trục $x$, $y$ và $z$ ở yên trong phòng. Ba mũi tên mà ta hỏi được sơn trên phân tử. Lúc đầu chúng nằm trên các trục, sau khi làm phép thì không còn nữa.

Có những cuốn sách và nhiều chương trình làm ngược lại: đồ vật ở yên, còn các trục quay. Khi đó cũng điểm ấy cũng nhận các số mới, nhưng như thể đồ vật đã quay theo chiều *kia*. Ma trận khi ấy là ma trận của đường về. Cả hai cách đều đúng. Nếu hình của bạn quay sai chiều, đây là điều đầu tiên cần xem lại.
:::

::: figure fig:mtx-write-it {fig=f7-05-check-write-the-matrix width=0.85}
Cho phần tự kiểm tra: bốn nguyên tử, và một phép đổi chỗ hai nguyên tử trong số đó.
:::

::: check chk:mtx-other-things
1. Viết ma trận cho @fig:mtx-write-it. Nó có bao nhiêu số không? Tổng đường chéo của nó là bao nhiêu?
2. Một ma trận cho bốn nguyên tử có hai số 1 trong một cột. Như thế nghĩa là gì? Nó có thể thuộc về một phép không?
3. Phép gương $\sigma(yz)$ của nước giữ cả ba nguyên tử. Những ô vuông nhỏ nào của ma trận 9 × 9 được lấp đầy? Trong đó có gì?
4. Ma trận cho các mũi tên trên mọi nguyên tử của methane có bao nhiêu hàng? Nó có bao nhiêu số?
:::
