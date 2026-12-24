---
title: Nó có tay không?
source: content/O1-organic-chemistry-i/06-mirror-images/01-does-it-have-a-hand.md
source_hash: 8225b955
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đứa trẻ ba tuổi có thể xỏ chiếc giày trái vào chân phải. Chân lọt vào, nhưng giày không vừa, và xoay giày kiểu gì cũng không sửa được. Với chiếc tất thì không có chuyện ấy. Chiếc tất có gì mà chiếc giày không có?

## Một vật và ảnh của nó {#sec:mir-image}

Hãy coi ảnh của một vật trong gương là một vật thứ hai mà bạn cầm lên được. Bạn có thể xoay vật thứ hai này cho đến khi nó giống hệt vật thứ nhất không? Với cái thìa thì được. Với chiếc giày thì không.

::: definition def:mir-chirality (Tính chiral) {lean="none: một định nghĩa bằng lời về những phép xoay của một vật trong không gian"}
Một vật là *chiral*, hay *có tay*, nếu không phép xoay nào làm cho ảnh của nó trong gương trùng với nó. Tính chất này gọi là **tính chiral**. Vật nào trùng được với ảnh của mình trong gương thì là *achiral*, tức là không có tay.
:::

Từ này lấy từ một từ Hi Lạp nghĩa là bàn tay. Bạn đã gặp nó ở Tập F4, với găng tay và đinh vít. @fig:mir-shells có hai vật trong thiên nhiên. Cả hai là vỏ ốc cạn của cùng một loài, một vỏ xoắn sang phải, vỏ kia xoắn sang trái. Hãy chồng vỏ này lên vỏ kia trong đầu: hai cái miệng không bao giờ về cùng một phía.

::: figure fig:mir-shells {fig=o1-06-two-shells width=0.85}
Hai vỏ của loài ốc *Limicolaria martensiana*. Hãy nhìn cái miệng: ở một vỏ nó nằm bên trái trục, ở vỏ kia nằm bên phải. Ảnh chụp của Jxd, CC BY-SA 4.0, không thay đổi.
:::

::: definition def:mir-enantiomers (Đồng phân đối quang) {lean="none: một định nghĩa bằng lời"}
Hai phân tử là **đồng phân đối quang** của nhau nếu phân tử này là ảnh trong gương của phân tử kia, và không phép xoay nào làm cho chúng trùng nhau.
:::

Một phân tử chiral có đúng một đồng phân đối quang, vì ảnh của ảnh lại chính là phân tử ấy. Sách này còn gọi nó là *tay kia*.

## Một mặt phẳng cho câu trả lời nhanh {#sec:mir-plane}

Muốn so một vật với ảnh của nó, bạn phải dựng cái ảnh ấy rồi xoay nó nhiều lần. Có một đường ngắn hơn. Hãy nhìn những vật trong @fig:mir-hands-and-not. Bạn có thể đặt một tờ giấy phẳng xuyên qua cái thìa và cái cốc sao cho phần bên này là ảnh trong gương của phần bên kia. Với chiếc găng, cái đinh vít và cái kéo thì không thể.

::: figure fig:mir-hands-and-not {fig=o1-06-hands-and-not width=1}
Năm đồ vật. Đường đứt nét là một mặt phẳng cắt vật thành hai nửa, nửa này là ảnh trong gương của nửa kia. Ba vật không có đường như thế thì có tay.
:::

Một mặt phẳng như vậy là *mặt phẳng gương* của vật. Vì sao nó đủ để trả lời câu hỏi?

::: derivation der:mir-plane (Có mặt phẳng gương thì không có tay)
Giả sử một vật có mặt phẳng gương $M$. Tấm gương dựng đúng ở $M$ đưa nửa trái sang nửa phải và nửa phải sang nửa trái. Vậy ảnh trong *tấm gương này* là chính vật ấy, chẳng cần xoay gì.

Bây giờ hãy đặt gương ở một chỗ $N$ bất kì. Từ ảnh trong $M$, bạn có ảnh trong $N$ sau hai bước: đi ngược lại qua $M$, rồi đi qua $N$. Đó là hai lần phản chiếu, lần này sau lần kia. Hai lần phản chiếu liền nhau không bao giờ biến chiếc găng trái thành chiếc găng phải. Chúng chỉ dời vật đi: làm nó xoay, hoặc làm nó trượt.

Vậy ảnh trong $N$ là chính vật ấy ở một vị trí khác. Xoay lại thì nó trùng. Vật nào có mặt phẳng gương thì không có tay.
:::

::: lean der:mir-plane
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều này cho mọi phân tử có hình dạng cố định, với mỗi loại nguyên tử là một tập hợp điểm trong không gian. Nếu tấm gương ở một mặt phẳng đưa vật về trùng với chính nó, thì các phép xoay và phép trượt đưa vật đến trùng với ảnh của nó trong bất kì mặt phẳng nào khác đi qua cùng một điểm, và mỗi nguyên tử rơi vào chỗ của một nguyên tử cùng loại. Lean không cần đến chính mặt phẳng gương. Bất kì phép dời nào đổi tay mà đưa vật về trùng với chính nó thì cũng làm vật mất tay.
:::

Với phân tử cũng y như vậy. @fig:mir-plane-molecule vẽ propan-2-ol, thứ cồn trong nhiều loại gel rửa tay. Mặt phẳng đi qua nguyên tử carbon ở giữa, qua nguyên tử hydrogen của nó và qua cả nhóm OH. Một nhóm $\ce{CH3}$ nằm bên trái, nhóm kia nằm bên phải. Propan-2-ol không có tay.

::: figure fig:mir-plane-molecule {fig=o1-06-plane-through-a-molecule width=0.85}
Propan-2-ol và một mặt phẳng gương. Nguyên tử carbon ở giữa, nguyên tử H của nó và cả nhóm OH nằm trong mặt phẳng ấy.
:::

Phân tử phẳng nào cũng có sẵn một mặt phẳng gương: chính tờ giấy mà nó nằm trên đó. Benzene, ethene và caffeine đều phẳng hoặc gần như phẳng, và chúng không cần thử lâu hơn.

## Bốn láng giềng khác nhau {#sec:mir-four}

Khi có mặt phẳng thì mặt phẳng giúp ta. Khi bạn không tìm thấy nó, có thể là bạn tìm chưa kĩ. Vậy ta cần một phép thử thứ hai, một phép thử tìm ra chính cái tay. @fig:mir-four-different đặt cạnh nhau hai phân tử chỉ hơn kém nhau một nhóm $\ce{CH2}$.

::: figure fig:mir-four-different {fig=o1-06-four-different width=1}
2-Bromopropane và 2-bromobutane. Ở nguyên tử carbon có dấu, phân tử thứ nhất có hai láng giềng giống nhau, phân tử thứ hai thì không.
:::

Trong 2-bromopropane, nguyên tử carbon có dấu mang $\ce{Br}$, $\ce{H}$, $\ce{CH3}$ và lại $\ce{CH3}$. Hãy đổi chỗ hai nhóm $\ce{CH3}$. Đó là một lần đổi chỗ, nên phải cho ảnh trong gương, vậy mà chẳng ai thấy có gì khác. Ảnh trong gương chính là phân tử ấy.

Trong 2-bromobutane, bốn láng giềng là $\ce{Br}$, $\ce{H}$, $\ce{CH3}$ và $\ce{CH2CH3}$. Đổi chỗ hai láng giềng nào cũng cho một phân tử khác. Có hai phân tử như thế, (*R*)-2-bromobutane và (*S*)-2-bromobutane.

::: definition def:mir-stereocentre (Trung tâm lập thể) {lean="none: một định nghĩa bằng lời"}
Một nguyên tử là **trung tâm lập thể** nếu đổi chỗ hai nhóm của nó thì được một phân tử mà không phép xoay nào đưa về trùng với phân tử ban đầu. Trong chương này, đó gần như luôn là một nguyên tử carbon có bốn liên kết đơn với bốn nhóm khác nhau, và ta gọi tắt là *tâm*.
:::

Bạn có thể thử cả hai phân tử trong @fig:mir-onto-itself. Những viên lớn là phân tử, những viên nhỏ là ảnh của nó trong gương. Con số cho biết các nguyên tử cùng loại cách nhau trung bình bao xa. Với 2-bromopropane, có một phép xoay đưa con số về 0. Với 2-bromobutane thì con số không bao giờ về đến 0.

::: figure fig:mir-onto-itself {fig=o1-06-mirror-onto-itself width=0.95 interactive=mirror-onto-itself}
Một phân tử với ảnh của nó trong gương chồng lên, khớp hết mức mà phép xoay cho phép. Trái: 2-bromopropane, hai bên trùng nhau. Phải: 2-bromobutane, hai bên không trùng. Các nguyên tử hydrogen không vẽ ra.
:::

::: example ex:mir-test-three (Ba phân tử, hai phép thử)
*Butan-2-ol, $\ce{CH3-CH(OH)-CH2-CH3}$.* Nguyên tử carbon thứ hai có $\ce{OH}$, $\ce{H}$, $\ce{CH3}$ và $\ce{CH2CH3}$. Đó là một tâm. Phân tử có tay.

*3-Methylpentane, $\ce{CH3CH2-CH(CH3)-CH2CH3}$.* Nguyên tử carbon thứ ba có $\ce{H}$, $\ce{CH3}$ và hai nhóm $\ce{CH2CH3}$ giống nhau. Không có tâm nào, và mặt phẳng đi qua $\ce{C-H}$ và $\ce{C-CH3}$ làm cho nhóm $\ce{CH2CH3}$ này là ảnh trong gương của nhóm kia. Phân tử không có tay.

*3-Methylhexane, $\ce{CH3CH2-CH(CH3)-CH2CH2CH3}$.* Thêm một $\ce{CH2}$, và hai mạch không còn giống nhau nữa. Nguyên tử carbon thứ ba là một tâm. Đây là một trong hai alkane nhỏ nhất có tay. Alkane kia là một bài tập.
:::

## Mỗi phép thử hỏng ở đâu {#sec:mir-fails}

Có một tâm thì luôn có tay. Vậy cứ nói "tâm" mà hiểu là "tay" thì có an toàn không? Hai phân tử trong @fig:mir-test-fails trả lời là không, mỗi phân tử một cách.

::: figure fig:mir-test-fails {fig=o1-06-where-the-test-fails width=1}
Trên, một phân tử có hai tâm mà không có tay. Dưới, một phân tử không có tâm mà có tay, đứng cạnh ảnh của nó trong gương.
:::

*Hai tâm mà không có tay.* Dạng này của 2,3-dibromobutane có hai tâm, nhưng nửa này là ảnh trong gương của nửa kia. Đường đứt nét là mặt phẳng gương. Ở Tập F4 bạn đã gặp tartaric acid (axit tactric) với cùng tính chất ấy, và cả cái tên: dạng meso (@def:han-meso).

*Không có tâm mà có tay.* Trong penta-2,3-diene, nguyên tử carbon ở giữa có hai liên kết đôi, mỗi bên một liên kết. Các nhóm ở hai đầu không nằm trong cùng một mặt phẳng. Ở đầu trái, $\ce{CH3}$ và $\ce{H}$ dựng đứng, còn ở đầu phải chúng nằm ngang, như hai tấm bìa cài chéo vào nhau. Hãy đặt một mặt phẳng qua đầu trái, và nó cắt hỏng đầu phải: nó bắt $\ce{CH3}$ làm ảnh của $\ce{H}$. Không có mặt phẳng gương nào, và phân tử không trùng với ảnh của mình. Chẳng nguyên tử nào có bốn láng giềng khác nhau. Tay ở đây thuộc về cả hình dạng, như ở cái đinh vít.

Vậy hai phép thử giúp đỡ nhau. Bảng dưới đây cho biết câu trả lời nào là chắc chắn.

| Bạn tìm thấy | Thì phân tử | Vì sao |
| --- | --- | --- |
| một mặt phẳng gương | không có tay | @der:mir-plane |
| một tâm và không còn tâm nào khác | có tay | đổi chỗ ở tâm cho ảnh trong gương, và đó là một phân tử khác |
| hai tâm trở lên | có thể có tay | hãy tìm mặt phẳng gương, hoặc so hai đầu với nhau |
| không có tâm và không có mặt phẳng | có tay trong vài trường hợp hiếm | hãy dựng mô hình và ảnh của nó |

"Không có mặt phẳng" là một dấu hiệu, chưa phải là chứng minh. Còn một cách thứ hai, hiếm hơn, để không có tay: có một điểm ở giữa, và qua điểm ấy nguyên tử nào cũng có bạn ở phía bên kia. Vì thế khi không tìm thấy mặt phẳng, hãy so phân tử với ảnh của nó.

Dòng cuối ít gặp trong tập này. Khi bạn thấy một nguyên tử carbon nằm giữa hai liên kết đôi, hoặc một phân tử chen chúc xoắn lại như cái đinh vít, hãy dựng nó bằng đất nặn và tăm, như ở @lab:han-mirror-models.

## Phân tử xoay được thì có nhiều hình dạng {#sec:mir-bends}

Khoan đã. Chương 5 nói về những phân tử xoay quanh các liên kết đơn. Butane có một hình dạng gập, với mạch hơi xoắn sang phải, và một hình dạng khác xoắn sang trái. Hai hình dạng ấy là ảnh của nhau trong gương, và chúng không trùng nhau. Vậy rốt cuộc butane có tay chăng?

Trong một thời gian rất ngắn, một phân tử riêng lẻ thì có. Nhưng ở nhiệt độ phòng, nó đổi từ hình dạng này sang hình dạng kia hàng tỉ lần trong một giây. Trong chai, lúc nào số phân tử dạng này cũng bằng số phân tử dạng kia, và không ai giữ riêng chúng được. Vì vậy ta quy ước: một *chất* có tay nếu phân tử của nó không thể đi từ tay này sang tay kia chỉ bằng cách xoay các liên kết đơn. Với câu hỏi này, bạn được đặt phân tử vào bất kì hình dạng nào mà nó đạt tới được. Nếu một trong các hình dạng ấy có mặt phẳng gương thì chất đó không có tay.

Với 2-bromobutane thì xoay liên kết nào cũng vô ích. Muốn từ (*R*) làm ra (*S*), bạn phải làm đứt một liên kết ở tâm. Nhờ thế chai ấy giữ được tay của mình nhiều năm, và nhờ thế ở Chương 8 nó kể được cho ta liên kết nào đã đứt, và đứt từ phía nào.

::: pitfall
"Tôi không thấy mặt phẳng gương nào trong hình vẽ, vậy phân tử có tay." Hình vẽ chỉ cho thấy một hình dạng, và khung thường được vẽ thành đường gấp khúc, che mất mặt phẳng. Hãy xoay các liên kết trong đầu trước đã, hoặc tìm một tâm.
:::

::: figure fig:mir-check-hand {fig=o1-06-check-hand-or-not width=1}
Tám khung cho câu tự kiểm tra. Không có nét nêm nào, vì câu hỏi chính là có cần đến chúng hay không.
:::

::: check chk:mir-hand
1. Trong tám phân tử ở @fig:mir-check-hand, những phân tử nào có tay?
2. Vật nào sau đây có tay: cái nĩa, cái mở nút chai xoắn, chìa khoá cửa, một trang có chữ của sách này?
3. Một bạn cùng lớp không tìm thấy tâm nào trong một phân tử và viết "vậy nó không có tay". Với loại phân tử nào thì câu này sai?
:::
