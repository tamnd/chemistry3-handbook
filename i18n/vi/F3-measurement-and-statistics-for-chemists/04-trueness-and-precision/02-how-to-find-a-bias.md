---
title: Tìm ra độ chệch bằng cách nào
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/02-how-to-find-a-bias.md
source_hash: fb282516
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại cái cân có đồng xu dưới tấm bìa. Bạn đặt quả táo lên tấm bìa, và người bạn cho bạn xem 157,5 g. Bạn lấy quả táo ra và đặt cái cốc vào: 103,8 g. Không con số nào giúp được bạn, vì bạn không biết khối lượng quả táo, cũng không biết khối lượng cái cốc. Bây giờ hãy đặt cả hai lên tấm bìa cùng lúc. Màn hình hiện 253,8 g.

Ở đây có gì đó lạ. Hai số hiện cộng lại là $157{,}5 + 103{,}8 = 261{,}3$ g, còn số hiện của cả hai thì kém 7,5 g. Quả táo và cái cốc không mất khối lượng khi đứng cạnh nhau. Vậy 7,5 g ấy ở đâu? @fig:tru-hidden-coin-sum có câu trả lời.

::: figure fig:tru-hidden-coin-sum {fig=f3-04-hidden-coin-sum width=1}
Quả táo và cái cốc có mặt một lần trong mỗi hàng. Đồng xu có mặt hai lần ở trên và một lần ở dưới. Vì thế hàng trên dài hơn đúng một đồng xu.
:::

Trong số hiện nào cũng có đồng xu. Cộng hai số hiện, bạn có hai đồng xu. Số hiện của cả hai vật chỉ có một. Phần thừa ra chính là đồng xu.

::: derivation der:tru-hidden-offset (Hai lần cân và tổng của chúng) {lean="none: một tổng và một hiệu của ba số hiện"}
Cân cộng cùng một khối lượng chưa biết $z$ vào mỗi số hiện. Quả táo có khối lượng $m_1$, cái cốc có khối lượng $m_2$.

1. Với quả táo, cân hiện $R_1 = m_1 + z$, và với cái cốc, $R_2 = m_2 + z$.
2. Với cả hai, cân hiện $R_{12} = m_1 + m_2 + z$, trong đó $z$ chỉ có một lần.
3. Trong $R_1 + R_2 - R_{12}$, hai khối lượng triệt tiêu, và còn lại một $z$:
$$ z = R_1 + R_2 - R_{12}. $$ {#eq:tru-hidden-offset}
:::

::: example ex:tru-coin (Đồng xu dưới tấm bìa)
Với ba số hiện trong câu chuyện,
$$ z = \qty{157.5}{g} + \qty{103.8}{g} - \qty{253.8}{g} = \qty{7.5}{g}. $$
Một đồng xu một euro mới nặng trung bình 7,52 g (@sec:what-repeating-cannot-do). Mỗi số hiện được làm tròn đến một phần mười gam, nên ba lần làm tròn cộng lại có thể dời kết quả tối đa 0,15 g.
:::

Bạn đã tìm ra một độ chệch mà không cần quả cân chuẩn và không nhấc tấm bìa lên. Một lần cân không nói gì về $z$, và mười lần cân quả táo với kết quả bằng nhau cũng không. Cái giúp được là một nhóm số đọc thứ hai, trong đó độ chệch được tính khác với chính vật cần cân. Mọi phép thử trong mục này đều hoạt động như thế.

## Mẹo này không thấy được điều gì {#sec:tru-offset-or-factor}

Giả sử cái cân có một tật khác. Số không của nó đúng, nhưng vật nào nó cũng hiện dư 2 phần trăm. Với quả táo, nó hiện 153,0 g thay vì 150,0; với cái cốc, 98,2 thay vì 96,3; và với cả hai, 251,2 thay vì 246,3. Hai số đầu cộng lại là $153{,}0 + 98{,}2 = 251{,}2$ g. Không thừa ra chút nào, và phép thử không tìm thấy lỗi.

Nó không thể tìm thấy, vì hệ số đi xuyên qua phép cộng. Nếu mọi khối lượng đều nhân với 1,02 thì $R_1 + R_2$ và $R_{12}$ cũng nhân với 1,02, và chúng vẫn bằng nhau. Vậy phép thử này thấy số không bị sai, nhưng mù trước hệ số bị sai.

Muốn biết hệ số, bạn cần một khối lượng đã biết. Một thôi có đủ không? Hãy nhìn @fig:tru-offset-or-factor trước khi trả lời.

::: figure fig:tru-offset-or-factor {fig=f3-04-offset-or-factor width=0.8}
Hai cái cân có lỗi. Một cái có số không bị sai và với vật nào cũng hiện dư 2 g. Cái kia có hệ số bị sai và hiện dư 2 phần trăm. Các con số là do chúng tôi đặt ra.
:::

Với 100 g trên đĩa, cả hai cân đều hiện 102 g. Bây giờ bạn biết có gì đó sai, nhưng không biết sai ở đâu. Ở 50 g, một cân hiện 52 g còn cân kia 51 g. Ở 200 g, chúng hiện 202 g và 204 g. Vậy hãy lấy hai khối lượng đã biết cách xa nhau, và tốt nhất là hai khối lượng mà các mẫu của bạn nằm ở giữa. Thử ở 100 g thì ít nói lên điều gì về một mẫu 5 g.

## Hỏi điều bạn đã biết {#sec:tru-known-value}

Bốn cái cân và một quả cân chuẩn 100,0 g: đó là phép thử đầu tiên của chương này, và cũng là phép thử trực tiếp nhất. Hãy đo một thứ có giá trị đã biết rồi so sánh. Hiệu giữa trung bình và giá trị đã biết là độ chệch, trong chừng mực độ phân tán cho bạn thấy nó.

Giá trị đã biết lấy ở đâu ra? Đơn giản nhất là từ thiên nhiên. Nước đá tan trong nước tinh khiết ở 0,0 °C, nên ta thử được nhiệt kế trong một cốc nước đá và nước. Mười mililít nước ở nhiệt độ phòng có khối lượng gần 9,98 g, và bài thí nghiệm cuối chương dùng điều đó để thử một cái cân nhà bếp. Để phân tích hoá học, bạn mua được [mẫu chuẩn]{.idx}: sữa bột, đất hay thép mà nhiều phòng thí nghiệm tốt đã tìm ra lượng các chất trong đó. Mẫu đi kèm một giấy chứng nhận. Thanh kim loại của Youden được làm ra để trở thành một mẫu như thế.

Hãy cho mẫu đã biết đi hết con đường mà các mẫu thật của bạn đi. Nếu bạn hoà tan, lọc và đun sôi các mẫu của mình mà không làm thế với mẫu chuẩn, phép thử chỉ kiểm tra được máy đo. Cái gì mất đi trong giấy lọc vẫn nằm trong bóng tối.

## Đo cái không có gì {#sec:tru-blank}

Một nhà hoá học tìm lượng acid trong giấm. Cô lấy một lượng giấm đã đo, thêm nước và vài giọt chất chỉ thị, rồi cho base chảy từ buret vào đến khi màu đổi. Hết 20,87 mL. Trong đó bao nhiêu là dành cho giấm?

Không phải tất cả. Nước có thể đã nhận một ít carbon dioxide từ không khí, và chất này cũng tạo ra acid. Chất chỉ thị cần một chút base mới đổi màu. Còn nhà hoá học thì dừng khi thấy màu, tức là sau thời điểm đúng một chút. Để biết rõ, cô làm lại cả công việc một lần nữa mà không có giấm, với cùng thứ nước ấy, cùng số giọt, cùng cái bình và cùng con mắt. Màu đổi sau 0,15 mL (@fig:tru-blank-bar).

::: definition def:tru-blank (Mẫu trắng) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Mẫu trắng** đi qua từng bước của công việc như một mẫu, nhưng trong nó không có thứ mà bạn đi tìm. Điều máy đo hiện ra với mẫu trắng là thuộc về nước, thuốc thử, đồ đựng và số không của máy, chứ không thuộc về mẫu.
:::

::: figure fig:tru-blank-bar {fig=f3-04-blank-bar width=1}
Một lần phân tích và mẫu trắng của nó. Mọi thứ mà hai bên có chung đều biến mất trong hiệu, kể cả những thứ chưa ai nghĩ tới.
:::

::: example ex:tru-blank (Mẫu trắng đáng giá bao nhiêu)
Riêng giấm cần
$$ \qty{20.87}{mL} - \qty{0.15}{mL} = \qty{20.72}{mL}. $$
Không có mẫu trắng, kết quả sẽ cao quá $0{,}15/20{,}72 = 0{,}0072$, tức 0,7 phần trăm. Số đọc trên buret phân tán vài phần trăm mililít, nên 0,15 mL nằm xa ngoài độ phân tán.
:::

Bạn đã biết ý này từ môn sinh học. Chậu cải xoong không bón phân chính là một mẫu trắng. Bạn cũng dùng nó mỗi lần cân đường trong cốc rồi trừ đi cái cốc không.

Mẫu trắng hữu ích đến thế vì bạn không cần lập danh sách các lỗi. Bạn chỉ cần làm đúng công việc ấy mà bớt đi một thứ. Nhưng mẫu trắng cũng có chỗ mù. Nếu bình đựng mẫu bị rớt mất vài giọt, mẫu trắng không hay biết gì, vì trong nó làm gì có giấm để mất.

## Thêm một lượng đã biết {#sec:tru-known-addition}

Đây là một chỗ mất như thế. Một nhà hoá học đo lượng sắt trong nước chiết từ lá cây bằng một phép so màu. (Các con số là do chúng tôi đặt ra.) Kết quả là 2,7 mg trong một lít. Với sắt trong nước tinh khiết, phương pháp này chạy tốt, và mẫu trắng cho số không. Nhưng trong thứ nước xanh này, giữa bao nhiêu chất khác, nó có đúng không?

Ông cố ý thêm sắt, 5,0 mg vào mỗi lít nước chiết, rồi đo lại. Đáng lẽ ông phải tìm thấy 7,7 mg/L. Ông tìm thấy 7,2, như @fig:tru-known-addition cho thấy.

::: figure fig:tru-known-addition {fig=f3-04-known-addition width=0.8}
Trong 5,0 mg/L đã thêm vào, chỉ 4,5 trở lại. Phần còn lại vẫn ở đó, nhưng phương pháp không thấy.
:::

Vậy chỉ $4{,}5/5{,}0 = 0{,}90$ lượng sắt thêm vào là hiện ra. Có gì đó trong nước chiết giấu đi một phần mười. Nếu nó cũng giấu một phần mười lượng sắt của chính lá cây thì nước chiết chứa $2{,}7/0{,}90 = 3{,}0$ mg/L. Hãy để ý chữ "nếu". Sắt thêm vào thì tan và tự do, còn sắt của lá có thể nằm trong một phân tử lớn nào đó và cư xử theo cách khác. Thêm một lượng đã biết thì có thể cho thấy là có gì đó sai. Nó không hứa được rằng mọi thứ đều ổn.

## Đi đường khác {#sec:tru-second-method}

Phép thử cuối cùng mạnh nhất, và cũng tốn công nhất: tìm chính giá trị ấy bằng một phương pháp khác. Nếu hai phương pháp khớp nhau trong phạm vi độ phân tán của chúng thì ít có khả năng chúng có chung độ chệch, vì như thế phải có cùng một sai số trên hai con đường khác nhau. Hai con đường phải khác nhau đến đâu?

Lord Rayleigh cân nitơ trong một quả cầu thuỷ tinh [@rayleigh1894]. Ông lấy không khí, loại oxygen bằng đồng nóng, rồi làm khô khí. Trong đó có còn chút oxygen nào không? Ông thử điều này bằng một con đường khác, lấy oxygen đi bằng sắt nóng, rồi bằng con đường thứ ba, với iron(II) hydroxide ẩm ở nhiệt độ phòng. Ba trung bình là 2,3102; 2,3100 và 2,3102 g. Ông còn cố ý thêm một ít hydrogen vào khí, tức là thêm một lượng đã biết, và thấy rằng bộ dụng cụ của ông lấy nó ra hết. Còn làm gì hơn được nữa?

Ông điều chế nitơ chưa từng có trong không khí, từ ba hợp chất. @fig:tru-roads-that-share cho thấy kết quả.

::: figure fig:tru-roads-that-share {fig=f3-04-roads-that-share width=1}
Nitơ trong cùng một quả cầu, ở cùng áp suất và nhiệt độ. Mỗi chấm là một lần nạp khí, và các vạch ngắn là trung bình. Ba con đường từ không khí khớp nhau, ba con đường từ hợp chất cũng khớp nhau, nhưng hai nhóm cách nhau 0,011 g. Số liệu: [@rayleigh1894].
:::

Ba con đường từ không khí khớp nhau trong khoảng 0,0003 g, vậy mà cả ba đều sai, nếu câu hỏi là khối lượng của nitơ. Chúng có chung độ chệch 0,011 g, tức nửa phần trăm. Cả ba đều bắt đầu từ không khí, và trong không khí có một khí thứ hai mà không con đường nào lấy ra. Khi ấy chưa ai biết khí này. Đó là argon, và chính khoảng cách giữa hai nhóm đã dẫn đến nó.

Vậy quy tắc cho phương pháp thứ hai là thế này. Nó chỉ tìm ra độ chệch mà hai phương pháp không có chung. Đồng nóng và sắt nóng lấy oxygen đi theo những cách khác nhau, nên chúng thử được khâu loại oxygen. Chúng không thử được không khí.

## Phép thử nào cho độ chệch nào? {#sec:tru-which-test}

@fig:tru-ways-to-find-a-bias xếp các phép thử cạnh nhau. Hãy nghĩ con đường từ mẫu đến con số như một sợi xích, và với mỗi phép thử, hãy hỏi nó phủ được đoạn nào của sợi xích ấy.

::: figure fig:tru-ways-to-find-a-bias {fig=f3-04-ways-to-find-a-bias width=1}
Năm phép thử, và phần công việc mà mỗi phép thử kiểm tra được. Không phép thử nào phủ hết mọi lỗi.
:::

Trước khi chọn phép thử, hãy nói bạn sợ độ chệch nào. Số không của cân có sai không? Hãy cân hai vật và tổng của chúng. Thuốc thử có bẩn không? Hãy làm mẫu trắng. Mẫu có giữ lại thứ gì không? Hãy thêm một lượng đã biết. Bạn ngờ cả phương pháp? Hãy lấy một mẫu đã biết, hoặc đi đường khác.

Còn thanh kim loại có magnesium? Ở đó không ai đòi một phép thử nào. Bảng số liệu cho thấy độ dời chỉ vì các khúc đã được phân tích hai lần, và vì có người nhìn các kết quả theo đúng thứ tự. Đó là chuyện của mục tiếp theo.

::: check chk:how-to-find-a-bias
1. Một cái cân hiện 40,2 g với một cái li, 65,3 g với một cái bát, và 105,5 g với cả hai. Bạn biết gì về số không của nó, và biết gì về hệ số của nó?
2. Người ta kiểm tra chlorine trong nước bể bơi bằng một viên thuốc làm nước đổi màu. Hãy tả mẫu trắng bằng một câu.
3. Trong một phòng thí nghiệm, số hiện của mẫu trắng tăng dần từ tuần này sang tuần khác. Hãy kể hai nguyên nhân có thể có.
4. Hai học sinh tìm khối lượng riêng của một loại dầu và khớp nhau đến 0,1 phần trăm. Cả hai đã dùng cùng một pipet 10 mL lấy từ cùng một ngăn kéo. Sự khớp nhau ấy không loại trừ được độ chệch nào?
:::
