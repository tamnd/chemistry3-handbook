---
title: Hai đám đông lúc nghỉ
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/01-two-crowds-at-rest.md
source_hash: dea73b45
translator: agent:vi-2026-12
reviewed_by: ""
---

Treo một lá bạc vào nước có ion bạc, rồi nối một vôn kế tốt. Sau một lát, số chỉ đứng yên. Không có dòng điện nào qua lá bạc. Nó không nhẹ đi, cũng không nặng thêm. Có gì xảy ra ở bề mặt của nó không?

## Một số 0 làm bằng hai con số {#sec:btv-zero-of-two}

Chương 2 có phần đầu của câu trả lời. Kim loại trong nước đến lúc nghỉ không phải vì các ion dừng lại. Nó nghỉ khi số ion quay về bằng số ion ra đi (@sec:sit-why-it-stops). Vậy một ion bạc đáp xuống lá bạc, nhận một electron và thành một nguyên tử bạc. Ở một chỗ khác trên lá, một nguyên tử bạc để electron của mình lại và đi vào nước thành ion:
$$ \ce{Ag+ + e- <=> Ag}. $$
Cả hai việc diễn ra suốt. Mỗi việc là một dòng điện. Việc thứ nhất lấy electron ra khỏi kim loại, việc thứ hai để electron lại trong đó. Đồng hồ chỉ cho thấy hiệu của chúng, và hiệu ấy bằng 0.

::: figure fig:btv-two-crowds-one-border {fig=p7-07-two-crowds-one-border width=1}
Một lá bạc đang nghỉ, nhìn theo ba cách. Bạn thấy một lá kim loại không thay đổi. Các hạt: ion đáp xuống và nguyên tử rời đi, số lượng như nhau. Kí hiệu: hai dòng điện cùng độ lớn và ngược dấu. Số hạt là tự nghĩ ra.
:::

Hãy nghĩ đến một cây cầu nối hai nửa của một thành phố. Buổi tối, mỗi nửa có số người đúng bằng buổi sáng. Vậy không ai qua cầu ư? Bạn không thể kết luận như thế. Có thể một nghìn người đã đi qua mỗi chiều, cũng có thể chỉ bốn. Với người đếm đầu người lúc cuối ngày, hai cây cầu ấy trông y như nhau.

Làm sao thấy được chính dòng qua lại? Hãy đánh dấu một trong hai đám đông. Giả sử các nguyên tử của lá bạc thuộc một loại mà sau này bạn nhận ra được, còn các ion trong nước thì không. Nếu ranh giới chết lặng, các dấu ở nguyên trong lá bạc. Nếu có qua lại, dấu sẽ xuất hiện trong nước, mà đồng hồ vẫn chỉ 0 (@fig:btv-labelled-silver). Các nguyên tử phóng xạ là những dấu như thế. Thí nghiệm với chúng thuộc về một phòng thí nghiệm được xây cho việc ấy, và ở đây chúng ta chỉ dùng nó trong ý nghĩ.

::: figure fig:btv-labelled-silver {fig=p7-07-labelled-silver width=1}
Một thí nghiệm trong ý nghĩ. Bên trái: mọi nguyên tử có dấu đều ở trong kim loại. Bên phải: ít lâu sau, vài nguyên tử có dấu đã ở trong nước, và cũng bấy nhiêu nguyên tử không dấu đã thế chỗ chúng. Ngoài ra không có gì thay đổi. Hình vẽ không theo tỉ lệ.
:::

## Dòng qua lại lớn đến đâu? {#sec:btv-how-large}

Ta cần một cái tên cho độ lớn của hai dòng điện bằng nhau này.

::: definition def:btv-exchange-current (Mật độ dòng trao đổi) {lean="none: một định nghĩa"}
Ở một điện cực đang nghỉ, sự oxi hoá và sự khử cho hai dòng điện cùng độ lớn và ngược chiều. Độ lớn của một trong hai, tính cho mỗi mét vuông bề mặt, là **mật độ dòng trao đổi** $j_0$. Nó có đơn vị A/m², và nó luôn dương.
:::

Người ta hay nói tắt là [dòng trao đổi]{.idx}. Chúng tôi ghi $j_0$ theo mA/cm² hoặc A/cm², như gần hết các bảng vẫn làm; 1 mA/cm² là 10 A/m². $j_0$ thuộc về một phản ứng *trên một bề mặt, trong một chất lỏng*. Đổi kim loại, nhiệt độ hay nồng độ thì nó là một con số khác.

Đó là loại con số gì? Hãy dịch nó ra electron.

::: example ex:btv-exchange-in-atoms (Mỗi nguyên tử được ghé thăm bao lâu một lần?)
Lấy $j_0 = \qty{1.0}{mA/cm^2}$. Mỗi chiều có bao nhiêu electron đi qua, và chia cho mỗi nguyên tử ở bề mặt thì được bao nhiêu?

*Electron.* Một miliampe là $1{,}0\times10^{-3}$ C trong một giây. Chia cho điện tích của một electron: $1{,}0\times10^{-3}/1{,}602\times10^{-19} = 6{,}2\times10^{15}$ trong mỗi giây và trên mỗi xentimét vuông.

*Nguyên tử.* Cho mỗi nguyên tử ở bề mặt một hình vuông cạnh 0,3 nm. Khi đó trên một xentimét vuông có $1/(3\times10^{-8})^2 = 1{,}1\times10^{15}$ nguyên tử.

*Gộp lại.* Mỗi chỗ có $6{,}2\times10^{15}/1{,}1\times10^{15} \approx 6$ lượt ghé thăm trong một giây, và cũng bấy nhiêu lượt rời đi.

*Đầu bên kia.* Trên chì hoặc thuỷ ngân, dòng trao đổi của hydrogen trong acid là khoảng $10^{-12}$ A/cm² (@sec:btv-ladder). Nó nhỏ hơn một tỉ lần. Ở đó, mỗi chỗ phải chờ lượt ghé thăm tiếp theo trong sáu năm.
:::

::: figure fig:btv-count-both-ways {fig=p7-07-count-both-ways width=1 interactive=p7-count-both-ways}
Hai điện cực đang nghỉ, được quan sát trong cùng một khoảng thời gian ngắn. Ở điện cực nhanh có nhiều electron đi qua, ở điện cực chậm thì hầu như không. Các số đếm ở dưới bằng nhau trong từng cặp, nên cả hai đồng hồ đều chỉ 0. Các số là tự nghĩ ra.
:::

Sáu lượt ghé thăm trong một giây và một lượt trong sáu năm: cả hai điện cực đều đang nghỉ, và không vôn kế nào phân biệt được chúng. Nhưng chỉ cần bạn đòi chúng cho dòng điện, chúng khác nhau hết mức có thể. *Điện áp lúc nghỉ nói cân bằng nằm ở đâu. Dòng trao đổi nói cân bằng ấy nhộn nhịp đến mức nào.*

## Rời khỏi lúc nghỉ {#sec:btv-away-from-rest}

Mỗi điện cực có một thế mà ở đó nó cân bằng. Tập P2 cho bảng số, và định luật Nernst đưa nồng độ vào. Ta gọi thế này là $E_\mathrm{eq}$. Nếu không có dòng điện và không có gì khác phản ứng, điện cực đứng ở đó. Khi ấy cả cái pin cho thấy *điện áp lúc nghỉ* của nó, tức là hiệu của hai thế như vậy.

Bây giờ một thứ ở bên ngoài đẩy điện cực ra khỏi chỗ ấy: một điện cực thứ hai trong pin, hoặc một thiết bị.

::: definition def:btv-overpotential (Quá thế) {lean="none: một định nghĩa"}
**Quá thế** $\eta$ của một điện cực là hiệu giữa thế của nó và thế mà ở đó phản ứng của nó cân bằng:
$$ \eta = E - E_\mathrm{eq}. $$ {#eq:btv-overpotential}
:::

Bạn đã gặp nó trong Tập P2, dưới dạng phần vôn phải trả thêm (@sec:cor-overvoltage). Đó là cùng một thứ. Hãy nhìn dấu. Nếu bạn làm kim loại dương hơn thì $\eta > 0$. Việc này kéo electron từ phía nước vào kim loại, nên nó có lợi cho sự oxi hoá. Một sự khử chạy với $\eta < 0$. Trong tập này, dòng điện ở một điện cực theo cùng quy tắc: *oxi hoá thì dương, khử thì âm*. Vậy $\eta$ và dòng điện tổng luôn cùng dấu.

Bạn có thể nghĩ rằng một cái đẩy làm một trong hai dòng điện bắt đầu chạy. Không phải, vì cả hai đã có sẵn ở đó. Nó làm dòng này lớn lên và dòng kia nhỏ đi (@fig:btv-rest-is-not-still).

::: figure fig:btv-rest-is-not-still {fig=p7-07-rest-is-not-still width=1}
Dòng điện của sự oxi hoá, dòng điện của sự khử và tổng của chúng, ở gần lúc nghỉ. Tại $\eta = 0$, tổng bằng 0, còn hai phần của nó thì không. Tính bằng định luật của mục sau với $\alpha = 0{,}5$.
:::

Hãy đi theo hình từ trái sang phải. Ở −40 mV, sự khử có 2,2 lần dòng trao đổi, và sự oxi hoá vẫn còn 0,46 lần. Lúc nghỉ, cả hai có 1. Ở +40 mV, chúng đã đổi chỗ cho nhau. Ở giữa không có gì đặc biệt xảy ra. Tổng đi qua số 0 ở đó, chỉ thế thôi.

Còn một dòng điện nữa mà bạn không nên lẫn với các dòng này. Khi bạn đổi thế, trước hết lớp điện kép phải được nạp, và trong một lúc ngắn có một dòng điện chạy mà không electron nào cần đi qua cả (Chương 4). Với 20 µF/cm², nó hết sau chưa đến một phần nghìn giây. Dòng điện của chương này còn chạy chừng nào còn đẩy.

::: figure fig:btv-check-what-is-zero {fig=p7-07-check-what-is-zero width=1}
Cho câu hỏi 1. Năm đại lượng của một điện cực đang nghỉ.
:::

::: check chk:two-crowds-at-rest
1. @fig:btv-check-what-is-zero kê năm đại lượng của một điện cực đang nghỉ. Những đại lượng nào bằng 0?
2. Hai lá bạc treo trong cùng một dung dịch. Một lá được đánh bóng, lá kia nhám và có bề mặt thật lớn gấp mười. Hãy so điện áp lúc nghỉ của chúng, rồi so dòng trao đổi của chúng cho mỗi xentimét vuông mà bạn nhìn thấy từ bên ngoài.
3. Một điện cực có $\eta = \qty{-0.15}{V}$. Tính gộp lại, electron đi về phía nào? Dòng điện có dấu gì?
4. Một người bạn đo đi đo lại điện áp lúc nghỉ, mỗi lần một cẩn thận hơn, và hi vọng từ đó tìm ra $j_0$. Bạn nói gì với bạn ấy?
:::

Giờ thì ta nói được một cái đẩy làm gì: nó ưu ái một đám đông. Nhưng vì sao nó lại nhân lên, và vì sao một phần mười vôn lại nhân lên bảy lần?
