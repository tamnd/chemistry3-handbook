---
title: Phần dư ở lại
source: content/P3-chemical-thermodynamics/05-down-to-zero/04-a-rest-that-stays.md
source_hash: cca3008d
translator: agent:vi-2026-12
reviewed_by: ""
---

Có hai đường đến entropy của hơi nước. Đường thứ nhất cần hydrogen lỏng, một bộ đốt nóng và rất nhiều kiên nhẫn. Đường thứ hai cần một ngọn đèn và một máy quang phổ tốt. Đường nào cũng xuất sắc, và chúng không khớp nhau.

## Hai con số cho một chất khí {#sec:low-ice-rest}

Đường thứ nhất thì bạn đã biết. Cộng mọi lượng nhiệt của nước đá, của nước và của hơi nước, mỗi lượng chia cho nhiệt độ của nó. Bạn đến 185,4 J/(mol K) cho hơi nước ở 25 °C và 1 bar.

Đường thứ hai không dùng chút nhiệt nào. Ánh sáng mà hơi nước hấp thụ cho biết các phân tử của nó quay và rung ra sao, và chúng chứa được những gói năng lượng nào. Từ đó người ta đếm được số cách $W$ của chất khí. Phép đếm cho 188,8 J/(mol K). Đếm thế nào thì bạn sẽ học ở tập P6.

::: figure fig:low-two-numbers {fig=p3-05-ice-two-numbers width=1}
Entropy của hơi nước ở 25 °C, từ nhiệt và từ ánh sáng. Hai thanh được vẽ từ 180 trở lên để bạn nhìn thấy khoảng hụt. Giá trị từ ánh sáng lấy ở [@cox1989], còn khoảng hụt lấy ở [@feistel2006].
:::

Khoảng hụt ở @fig:low-two-numbers là 3,4 J/(mol K). Nó nhỏ, nhưng lớn hơn mười lần sai số của mỗi đường. Vậy một trong hai đường đã để mất cái gì đó. Ánh sáng đếm những gì một phân tử làm được *bây giờ*. Bộ đốt nóng đếm những gì đã đi vào *kể từ lúc xuất phát*. Nếu tinh thể đã có sẵn 3,4 lúc xuất phát thì bộ đốt nóng không thể biết.

Bạn đã gặp lí do ở tập P2, trên một hình vẽ phẳng. @fig:low-ice-3d có tinh thể thật. Hãy xoay nó và nhìn vào một nguyên tử oxygen. Nó có bốn láng giềng, và trên mỗi đoạn nối giữa hai nguyên tử oxygen có một nguyên tử hydrogen, nằm gần một đầu hơn. Hai nguyên tử hydrogen ở gần nguyên tử oxygen của bạn, và đó là hai nguyên tử của chính nó. Hai nguyên tử kia ở xa, và chúng thuộc về láng giềng. Nguyên tử oxygen nào cũng thế, nhưng quy tắc này không nói hai nguyên tử *nào* ở gần.

::: figure fig:low-ice-3d {fig=p3-05-ice-rule-3d width=0.8 interactive=p3-ice-rule-3d}
Một mẩu nước đá. Các nguyên tử oxygen xếp hoàn toàn trật tự, còn các nguyên tử hydrogen theo một quy tắc: hai gần, hai xa. Nguyên tử oxygen ở giữa và hai nguyên tử hydrogen của nó có màu khác. Hoạ tiết ở đây chỉ là một trong vô số hoạ tiết. Trong hình động, bạn xoay mẩu nước đá và chọn hoạ tiết khác.
:::

::: example ex:low-ice-rest (Phần dư của nước đá)
Linus Pauling đếm các hoạ tiết vào năm 1935 (@der:why-residual). Một tinh thể có $N$ phân tử thì có khoảng $W = (3/2)^N$ hoạ tiết. Với một mol, như thế là
$$ S = k_\mathrm{B}\ln\left(\tfrac{3}{2}\right)^{N_\mathrm{A}} = R\ln\tfrac{3}{2} = \qty{3.37}{J/(mol K)}. $$
Năm 1974, người ta đo lại nhiệt, và thấy thiếu $3{,}4 \pm 0{,}2$ [@feistel2006, section 3]. *Một phép đếm trên giấy và một phép đo dài trong cái lạnh cho cùng một con số.* Nếu mỗi phân tử được chọn một trong hai kiểu thì phải thiếu 5,76. Nếu không có lựa chọn nào thì không thiếu gì cả.
:::

::: definition def:low-residual-entropy (Entropy dư)
**Entropy dư** của một tinh thể là phần entropy mà nó vẫn còn ở gần 0 K, khi các hạt của nó kẹt lại ở một trong nhiều hoạ tiết. Nếu mỗi hạt có $w$ lựa chọn tự do thì với một mol, nó bằng $R\ln w$.
:::

## Một phân tử có hai đầu {#sec:low-co}

Nước đá là một trường hợp khó, vì các phân tử của nó phải chia sẻ lựa chọn với láng giềng. Carbon monoxide, $\ce{CO}$, thì dễ hơn. Phân tử này là một cái que ngắn có hai đầu trông gần giống nhau. Trong tinh thể, nó có thể nằm thành $\ce{CO}$ hoặc thành $\ce{OC}$ (@fig:low-co).

::: figure fig:low-co {fig=p3-05-carbon-monoxide-two-ways width=1}
Hai lớp của carbon monoxide rắn. Bên trái, mọi que nằm cùng một kiểu, và chỉ có một hoạ tiết như thế. Bên phải, que nào nằm theo ý que nấy. Hình vẽ phẳng.
:::

Nếu phân tử nào cũng chọn tự do thì phần dư là $R\ln 2 = 5{,}76$ J/(mol K). Phần dư đo được là 4,6 [@kozliak2008]. Vậy ý tưởng thì đúng, nhưng con số thì không. Chỗ chênh ấy nói lên điều gì?

Nó nói rằng lựa chọn ấy không hoàn toàn tự do. Giả sử với mỗi phân tử có một hướng tốt hơn một chút, và cứ bốn phân tử thì có một nằm sai hướng. Khi ấy entropy của hỗn hợp là
$$ -R\left(\qty{0.75}{}\ln \qty{0.75}{} + \qty{0.25}{}\ln \qty{0.25}{}\right) = \qty{4.7}{J/(mol K)}. $$
Con số này gần với giá trị đo được. Đây là một mô hình chứ không phải chứng minh, vì phân tử thật còn nhìn láng giềng rồi mới chọn. Nhưng nó cho thấy một con số như thế kể được nhiều đến đâu. *Một bộ đốt nóng, một nhiệt kế và một ngọn đèn đếm được bao nhiêu phân tử nằm sai hướng.*

Những cái que khác cũng thế. $\ce{NNO}$, khí cười, có hai đầu gần giống nhau, và phần dư của nó là 6. Một phân tử vòng có một nguyên tử chlorine ở đầu này và một nguyên tử bromine ở đầu kia có 5,7 [@kozliak2008]. Cả hai đều gần $R\ln 2$, nên những phân tử này hầu như chẳng quan tâm mình nằm kiểu nào.

Còn nitrogen thì sao? Que của nó cũng có hai đầu. Nhưng hai đầu ấy *giống hệt nhau*. Quay đầu một phân tử $\ce{N2}$ thì chẳng có gì thay đổi. Bạn không thể tính đó là kiểu thứ hai, và không có phần dư nào.

@fig:low-ladder có chiếc thang của những con số này. Mỗi khi thấy một khoảng hụt giữa nhiệt và ánh sáng, nhà hoá học nhìn vào chiếc thang này trước tiên.

::: figure fig:low-ladder {fig=p3-05-r-ln-w-ladder width=1}
Một lựa chọn tự do đáng giá bao nhiêu. Các nấc là $R\ln w$, tính ra. Các vạch bên phải là những khoảng hụt đo được, lấy từ [@kozliak2008; @feistel2006].
:::

## Vì sao nó không tìm được chỗ của mình? {#sec:low-why-stuck}

Chắc chắn một tinh thể mà mọi que đều xếp trật tự thì có năng lượng thấp hơn. Vậy vì sao khi lạnh đi, carbon monoxide không quay các que của nó lại?

Lúc đầu thì nó không cần. Nó đông đặc ở 68 K [@linstrom2026], và ở đó sự rung còn mạnh đến mức món lợi nhỏ của hướng đúng chẳng đáng kể gì. Đến khi món lợi ấy đáng kể, ở nhiệt độ thấp hơn nhiều, thì láng giềng đã ngồi chặt. Muốn quay lại, một que phải đẩy láng giềng ra, mà năng lượng để làm việc ấy không còn nữa. @fig:low-freeze cho thấy ba thời điểm. *Lúc làm được thì nó không cần. Lúc cần thì nó không làm được nữa.*

::: figure fig:low-freeze {fig=p3-05-freeze-in-or-order width=1}
Ba thời điểm của một tinh thể gồm những que. Ở gần điểm nóng chảy, các que quay được, và hướng nào cũng gần như nhau. Ở giữa, trật tự thì có lợi, nhưng quay rất chậm. Ở gần không kelvin, mọi thứ đứng yên trong hoạ tiết của thời điểm cuối cùng.
:::

Hydrogen chloride thì đi đường khác. Phân tử của nó có một đầu dương mạnh và một đầu âm mạnh, nên nằm sai hướng thì tốn nhiều năng lượng. Nó đông đặc thành một tinh thể mà các phân tử bên trong vẫn còn quay. Nhưng ở đây trật tự đã có lợi trong khi việc quay vẫn còn dễ. Ở 98 K, cả tinh thể vào trật tự cùng một lúc [@rao1972], và nó không giữ phần dư nào [@kozliak2008]. @fig:low-who có sáu tinh thể, ba có phần dư và ba không.

::: figure fig:low-who {fig=p3-05-who-keeps-a-rest width=1}
Sáu tinh thể. Hãy hỏi mỗi tinh thể hai câu: nằm kiểu khác thì trông có khác không, và có tốn nhiều năng lượng không? Phần dư ở lại nơi câu trả lời là có và không. Các phần dư lấy từ [@kozliak2008; @feistel2006], tính bằng J/(mol K).
:::

Còn nước đá? Có một bằng chứng đẹp cho thấy nó chỉ bị kẹt mà thôi. Các nhà hoá học cho một vết potassium hydroxide vào nước trước khi nước đông. Chỉ một vết là đủ để các nguyên tử hydrogen có cách chuyển từ đoạn nối này sang đoạn nối khác. Thứ nước đá ấy tìm được một trật tự nếu họ giữ nó lạnh thật lâu. Khi họ làm nó ấm lên, nhiệt dung có một đỉnh nhọn ở 72 K, nơi trật tự tan vỡ trở lại [@kozliak2008]. Vậy potassium hydroxide làm việc như một chất xúc tác. Nó không thay đổi trạng thái nào thấp hơn. Nó mở đường.

## Định luật có bị vi phạm không? {#sec:low-glass}

Đến đây bạn có thể nói: nước đá ở 0 K có entropy, vậy định luật thứ ba sai. Hãy nhìn lại định luật. Nó nói về một *tinh thể hoàn hảo*, mà nước đá với một hoạ tiết ngẫu nhiên thì không phải. Tinh thể hoàn hảo của nước có tồn tại. Đó là tinh thể có trật tự, chỉ là rất khó đến được.

Thuỷ tinh là cùng câu chuyện ấy ở dạng mạnh hơn. Một chất lỏng lạnh đi quá nhanh thì không kết tinh. Nó đặc quánh dần, cho đến khi các phân tử ở nguyên chỗ của mình, trong sự mất trật tự của chất lỏng. Lewis và Randall kể về glycerol, chất có thể có ở cả hai dạng, tinh thể và thuỷ tinh. Họ cộng nhiệt của cả hai, và ở không độ tuyệt đối thì dạng thuỷ tinh có nhiều entropy hơn [@lewis1923, page 444].

Vậy định luật thứ ba dùng được theo hai chiều. Nếu bạn biết một tinh thể có trật tự, định luật cho bạn số không, và nhiệt cho bạn phần còn lại. Nếu nhiệt và ánh sáng không khớp nhau, định luật cho bạn biết tinh thể ấy *không* có trật tự, trước khi có ai nhìn vào bên trong. Ít định luật nào làm được đến thế.

::: check chk:low-which-keeps
1. @fig:low-check-keeps có bốn tinh thể. Tinh thể nào có thể giữ một phần dư ở gần không kelvin? Hãy nêu một lí do cho mỗi tinh thể.
2. Trong một tinh thể, mỗi phân tử có thể nằm theo bốn kiểu trông khác nhau và tốn năng lượng gần như nhau. Phần dư của một mol là bao nhiêu?
3. Phần dư của một tinh thể là 2,9 J/(mol K), và phân tử của nó có hai đầu. Bạn nói được gì về các hướng?
4. Một người bạn nói: "Nước đá có 3,4 J/(mol K) ở không kelvin, vậy ở đó nó vẫn toả nhiệt ra được." Sai ở đâu?
:::

::: figure fig:low-check-keeps {fig=p3-05-check-which-keeps width=1}
Cho @chk:low-which-keeps. Argon, carbon dioxide, khí cười và hydrogen chloride, mỗi chất vẽ vài phân tử của một lớp. Hình vẽ phẳng.
:::
