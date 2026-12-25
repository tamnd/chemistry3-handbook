---
title: Nó có tay không?
source: content/F7-symmetry-and-group-theory-in-chemistry/03-what-symmetry-forbids-at-once/02-has-it-a-hand.md
source_hash: 4d6d0f69
translator: agent:vi-2026-12
reviewed_by: ""
---

Bàn tay trái và bàn tay phải của bạn có cùng các ngón, dài như nhau. Vậy mà không cách quay nào làm cho chiếc găng tay trái vừa với bàn tay phải. Chiếc tất thì khác. Tất không có bên trái và bên phải.

## Ảnh trong gương {#sec:fbd-mirror-picture}

Hãy nghĩ đến một chiếc găng tay trái trước gương. Ảnh trong gương là một chiếc găng tay phải. Hãy làm như thế với một chiếc tất, và ảnh là một chiếc tất mà bạn xỏ vào chân nào cũng được. Vậy cái gương cho ta một phép thử.

Một vật là *chiral* nếu không có phép quay nào và không có phép dời nào làm cho nó phủ kín ảnh của nó trong gương. Nếu có một cách làm được, vật ấy là *achiral*. Tập O1 kể trọn câu chuyện của hai chữ này (@def:mir-chirality). Chữ ấy bắt nguồn từ chữ Hi Lạp chỉ bàn tay, và trong chương này ta cũng nói "nó có tay". Một phân tử chiral và ảnh của nó trong gương là hai phân tử khác nhau, một cặp *đồng phân đối quang*. O1 kể chúng làm quay ánh sáng thế nào và làm gì trong cơ thể, còn Chương 11 của F4 kể mỗi phân tử được gắn chữ cái của mình ra sao.

Hãy để ý bạn được làm gì và không được làm gì. Bạn được quay ảnh và dời ảnh. Bạn không được soi gương nó thêm lần nữa, vì như thế là gian lận. Một chiếc găng tay nằm trong hộp có thể quay đủ mọi cách, mà vẫn là găng tay trái.

::: figure fig:fbd-glove {fig=f7-03-glove-and-sock width=1}
Một chiếc găng tay và một chiếc tất, cùng ảnh của chúng trong gương. Chiếc tất quay được đến khi phủ kín ảnh của nó. Chiếc găng tay thì không, dù bạn quay bao lâu đi nữa.
:::

::: figure fig:fbd-tries {fig=f7-03-mirror-picture-tries-to-fit width=1 interactive=mirror-picture-tries-to-fit}
$\ce{CHBrClF}$ và ảnh của nó trong gương. Khi carbon, hydrogen và bromine nằm đúng lên bạn của mình, thì fluorine và chlorine nằm sai chỗ. Quay cách khác thì hai nguyên tử này đúng, nhưng hai nguyên tử khác lại sai.
:::

Gương đặt ở đâu có quan trọng không? Không. Hãy lấy ảnh trong một cái gương và ảnh trong một cái gương khác. Đường đi từ ảnh này sang ảnh kia là hai phép gương nối tiếp nhau, và hai phép gương cho một phép quay, hoặc một phép dời nếu hai gương song song (@prop:kal-two-mirrors). Vậy mọi ảnh trong gương của một phân tử chỉ là một vật ở những vị trí khác nhau. Hãy chọn cái gương bạn thích nhất.

## Danh sách nói gì {#sec:fbd-improper}

Muốn so một phân tử với ảnh của nó, bạn sẽ phải thử mọi phép quay. Có vô số phép quay. Danh sách phép giúp bạn khỏi làm việc ấy.

::: derivation der:fbd-hand (Một phép có soi gương là đủ) {lean="none: một lập luận bằng lời với các phép quay và phép gương; phần đại số đứng sau nó sẽ đến ở Chương 4"}
*Giả sử danh sách có một phép có soi gương.* Đó là một phép quay, rồi một phép gương. Sau cả hai bước, phân tử phủ kín chính nó. Bây giờ hãy huỷ bước cuối: làm phép gương thêm một lần nữa. Bạn thấy gì? Chính phân tử đã biến thành ảnh của nó trong gương. Còn riêng bước thứ nhất, không có gương, thì cho phân tử đã quay. Vậy phân tử đã quay và ảnh trong gương là cùng một thứ. Phép quay giấu trong phép có soi gương đưa phân tử lên trùng với ảnh của nó. Phân tử là achiral.

*Giả sử phân tử là achiral.* Khi đó có một phép quay đưa nó lên trùng với ảnh của nó trong gương. Bây giờ hãy làm thêm phép gương. Ảnh lại trở thành phân tử. Vậy phép quay và phép gương làm liền nhau giữ nguyên phân tử, và cặp này là một phép trong danh sách. Nó không phải là phép quay, vì nó biến găng tay trái thành găng tay phải. Danh sách có năm loại phép (@sec:kal-five), và ba loại trong đó làm được điều này: phép gương, phép nghịch đảo và $S_n$. Cả ba đều có soi gương.

*Kết quả.* Một phân tử là chiral đúng khi danh sách của nó không có phép có soi gương nào, bất kể bậc nào.
:::

::: figure fig:fbd-own-picture {fig=f7-03-improper-means-own-picture width=1}
Lập luận trong ba bước, với tờ giấy bốn cánh. Quay nó, rồi làm phép gương: nó phủ kín chính nó. Bỏ phép gương ở cả hai vế: tờ giấy đã quay phủ kín ảnh trong gương.
:::

"Phép có soi gương, bất kể bậc nào" nghe như một loại phép mới, nhưng bạn đã biết rõ hai phép trong đó. Theo @prop:kal-s-one-two, $S_1$ là phép gương và $S_2$ là phép nghịch đảo. Vì vậy một câu gộp được ba phép thử.

- Có gương trong danh sách: phân tử chính là ảnh của nó.
- Có tâm trong danh sách: cũng vậy.
- Có $S_4$ trong danh sách: cũng vậy, kể cả khi không có gương và không có tâm. Mục sau có một vật như thế. Còn $S_6$ thì luôn kéo theo một tâm, vì $S_6$ làm ba lần là $i$.

Vậy dành cho các phân tử chiral chỉ còn những ô toàn phép quay: $\mathrm{C}_n$, $\mathrm{D}_n$, và ba ô hiếm $\mathrm{T}$, $\mathrm{O}$ và $\mathrm{I}$. $\mathrm{C_1}$ là một trong số đó, với $n = 1$. Phần lớn các phân tử lớn nằm ở đấy, nên phần lớn các phân tử lớn có tay.

Người ta hay nói về chuyện này bằng chữ "không đối xứng", và nói thế là sai. Một phân tử trong ô $\mathrm{D_3}$ có sáu phép và có tay. Một chân vịt tàu ba cánh có nhiều phép, vậy mà nó đẩy con thuyền tới hay lui chính là nhờ cái tay của nó.

## Một cặp không có nguyên tử đặc biệt nào {#sec:fbd-allene-pair}

Có thể bạn biết một phép thử khác: tìm một nguyên tử carbon mang bốn nhóm khác nhau (@sec:mir-four). $\ce{CHBrClF}$ có một nguyên tử như thế, và nó chiral. Phép thử này nhanh, và thường cho câu trả lời đúng. Nhưng nó chỉ nhìn một nguyên tử, còn tay thì thuộc về *cả* phân tử.

::: example ex:fbd-allene-pair (Hai nhóm methyl trên allene)
*Đề bài cho.* Allene, $\ce{H2C=C=CH2}$, có ô $\mathrm{D_{2d}}$ (@ex:knd-allene). Ở penta-2,3-diene, $\ce{CH3-CH=C=CH-CH3}$, mỗi đầu có một nhóm $\ce{CH3}$ thay cho một nguyên tử hydrogen.

*Cần tìm.* Phân tử nào trong hai phân tử có tay?

*Allene.* Danh sách của nó có hai phép gương và hai phép quay phản xạ $S_4$. Chỉ một phép là đủ. Allene không có tay.

*Penta-2,3-diene.* Hãy đi qua các yếu tố đối xứng của allene và hỏi yếu tố nào còn trụ được. Mỗi gương chứa một đầu và chia đôi đầu kia. Đầu bị chia đôi bây giờ có H ở một bên và $\ce{CH3}$ ở bên kia, nên gương này mất, và gương kia cũng mất như thế. $S_4$ đưa đầu này sang đầu kia, có quay 90°. Phép quay nửa vòng quanh đường của các nguyên tử carbon đổi chỗ H và $\ce{CH3}$. Phép ấy mất, và $S_4$ mất theo, vì $S_4$ làm hai lần chính là phép quay nửa vòng này. Trong hai phép quay nửa vòng quanh trục ngang, còn một phép đổi chỗ hai nhóm $\ce{CH3}$ cho nhau.

*Kết quả.* Danh sách là $E$ và một phép quay nửa vòng. Ô là $\mathrm{C_2}$, và ô này chỉ có phép quay. Penta-2,3-diene có tay.

*Kiểm tra lại.* Hãy nhìn các nguyên tử carbon của nó. Không nguyên tử nào mang bốn nhóm khác nhau. Phép thử nhanh nói "không có tay", và nó sai.
:::

::: figure fig:fbd-diene-pair {fig=f7-03-penta-2-3-diene-pair width=1 interactive=penta-2-3-diene-pair}
Penta-2,3-diene và ảnh của nó trong gương. Nhìn dọc theo đường của ba nguyên tử carbon, ở dạng này ta đi từ $\ce{CH3}$ phía trước đến $\ce{CH3}$ phía sau bằng một phần tư vòng sang phải. Ở dạng kia thì sang trái.
:::

Trong một nghiên cứu với 28 sinh viên sắp trở thành giáo viên hoá học, nhiều người đã đi tìm nguyên tử chứ không tìm ảnh trong gương [@durmaz2018]. Có bốn câu hỏi về tính chiral. Trong 28 câu trả lời, số câu đúng là 20 ở câu thứ nhất, 7 ở câu thứ hai, 5 ở câu thứ ba và 2 ở câu thứ tư. Tác giả viết rằng sinh viên gọi một phân tử là chiral khi họ thấy một nguyên tử mang bốn nhóm khác nhau. Vậy hãy giữ phép thử nhanh như một gợi ý, và để danh sách quyết định.

## Một cái tay biết đổi bên {#sec:fbd-wobble}

Ô thuộc về một hình dạng. Nếu hình dạng chuyển động thì tay có thể chuyển động theo.

Khi nằm yên, hydrogen peroxide có ô $\mathrm{C_2}$. Góc xoắn giữa hai liên kết O-H của nó khoảng 114° [@herberth2021]. Đó là một hình dạng chiral, và có một dạng trái và một dạng phải. Để đi từ dạng này sang dạng kia, các liên kết O-H quay quanh liên kết O-O và đi qua hình dạng phẳng, ở đó hai nguyên tử hydrogen nằm hai phía đối diện. Hình dạng phẳng này chỉ có năng lượng cao hơn khoảng $\qty{390}{cm^{-1}}$, tức chưa đến 5 kJ/mol [@mohtashim2026]. Cũng nghiên cứu ấy tính ra rằng phân tử đổi từ tay này sang tay kia trong khoảng 1,5 phần triệu của một phần triệu giây, nhờ sự xuyên hầm. Không cái chai nào đựng được riêng dạng trái.

::: figure fig:fbd-wobble {fig=f7-03-peroxide-that-wobbles width=1 interactive=peroxide-that-wobbles}
Hydrogen peroxide nhìn dọc theo liên kết O-O, với góc xoắn từ 114° qua 180° đến 246°. Ở hai đầu nó có tay, và hai hình dạng ấy là ảnh trong gương của nhau. Ở 180° nó có một gương, và không có tay.
:::

Vì vậy nhà hoá học hỏi hai câu. *Hình dạng này có tay không?* Danh sách trả lời. *Hình dạng này có sống đủ lâu để cho vào một cái chai không?* Đó là câu hỏi về năng lượng, và Chương 6 của P3 có công cụ cho nó. Với $\ce{CHBrClF}$ hay penta-2,3-diene, một liên kết sẽ phải đứt, hoặc một liên kết đôi sẽ phải xoay. Những cái tay ấy bền.

::: figure fig:fbd-ten-hands {fig=f7-03-check-ten-hands width=1}
Cho phần tự kiểm tra: mười phân tử lúc nằm yên.
:::

::: check chk:ten-hands
1. Trong mười phân tử ở @fig:fbd-ten-hands, những phân tử nào có tay? Với mỗi phân tử còn lại, hãy gọi tên một phép có soi gương.
2. Có một phân tử có tay mà không có nguyên tử nào mang bốn nhóm khác nhau. Đó là phân tử nào? Trong mười phân tử còn phân tử nào khác như vậy không?
3. Có người tìm thấy một phép quay nửa vòng trong một phân tử và nói: "Nó có đối xứng, nên nó không có tay." Câu ấy sai ở đâu?
4. Một cái đinh vít, một chiếc giày, một cái cốc có quai, một cầu thang xoắn ốc. Những vật nào có tay?
:::
