---
title: Nhám mà có thể khô
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/03-rough-can-be-dry.md
source_hash: 953e523c
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáp của một chiếc lá, khi là một miếng nhẵn, sẽ giữ nước ở một góc gần 105°. Lá sen giữ nước ở 163° [@ensikat2011]. Không có hoá học nào lấp được khoảng cách này, vì hầu như không lớp áo nhẵn nào rẻ hơn sáp. Vậy nguyên nhân phải là hình dạng của nền. Nhưng vì sao một cái nền nhám lại khô hơn? Nó có *nhiều* bề mặt hơn, mà nhiều bề mặt hơn thì phải giữ được nhiều nước hơn.

Chuyện có thể đi theo cả hai ngả. Chúng ta xem từng ngả một.

## Đi theo mặt đất {#sec:wtn-follow-the-ground}

Trước hết, hãy để nước đi theo mặt đất và lấp đầy mọi thung lũng. Khi đó, một miếng nền trông như 1 mm² khi nhìn từ trên xuống thật ra có nhiều hơn thế. Gọi tỉ số này là $r_\mathrm{w}$: diện tích thật chia cho diện tích nhìn từ trên xuống. Với nền nhẵn, nó bằng 1, còn với nền nhám, nó có thể bằng 2.

Mép giọt tiến thêm một chút. Trên nền nhẵn, nó phủ một milimét vuông chất rắn khô, và được hay mất $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$ cho phần đó. Trên nền nhám, nó phủ $r_\mathrm{w}$ milimét vuông. Vậy nó được hay mất gấp $r_\mathrm{w}$ lần. Mặt nước thì vẫn như trước.

::: theorem thm:wtn-wenzel (Wenzel: các thung lũng đầy nước) {lean="none: dựa trên sự cân bằng ở mép giọt, là một định luật về các sức căng đo được"}
Một chất lỏng có góc $\theta_\mathrm{c}$ trên một miếng nhẵn của một chất rắn. Trên một miếng nhám có diện tích gấp $r_\mathrm{w}$ lần, với mọi thung lũng đều đầy, nhìn từ xa nó cho góc $\theta_\mathrm{c}^*$ với
$$ \cos\theta_\mathrm{c}^* = r_\mathrm{w}\cos\theta_\mathrm{c}. $$ {#eq:wtn-wenzel}
:::

::: proof
Nhìn từ xa, sự cân bằng ở mép là $r_\mathrm{w}\gamma_\mathrm{sg} = r_\mathrm{w}\gamma_\mathrm{sl}+\gamma\cos\theta_\mathrm{c}^*$. Theo @eq:wtn-young, $r_\mathrm{w}(\gamma_\mathrm{sg}-\gamma_\mathrm{sl}) = r_\mathrm{w}\gamma\cos\theta_\mathrm{c}$.
:::

Hãy nhìn dấu. Nếu cosin dương, thêm diện tích làm cosin lớn lên, và góc nhỏ lại. Nếu cosin âm, thêm diện tích làm nó càng âm, và góc lớn lên. *Độ nhám không chọn phe. Nó làm cho lựa chọn của chất rắn mạnh thêm* [@barthlott2017].

::: example ex:wtn-rough (Thêm một nửa diện tích)
Hai chất rắn có góc trên miếng nhẵn là 70° và 110°. Cả hai được làm nhám cho đến khi diện tích gấp 1,5 lần. Chúng cho những góc nào?

*Chất rắn ưa nước.* $1{,}5\times\cos 70° = 0{,}513$, nên $\theta_\mathrm{c}^* = 59°$.

*Chất rắn không ưa nước.* $1{,}5\times\cos 110° = -0{,}513$, nên $\theta_\mathrm{c}^* = 121°$.

*Nhìn lại.* Lúc đầu hai góc cách nhau 40°, bây giờ cách nhau 62°. Cùng những vết xước như nhau đã làm chất này ướt hơn và chất kia khô hơn.
:::

::: pitfall pit:wtn-rough-is-wetter (Thêm diện tích không có nghĩa là ướt nhiều hơn)
"Vật nhám có nhiều bề mặt hơn, nên giữ được nhiều nước hơn." Nửa đầu đúng. Nhưng mỗi milimét vuông của một cái nền có sáp đều làm nước tốn một ít. Khi ấy thêm diện tích là thêm tiền trong hoá đơn, và nước phủ ít nền hơn.
:::

Điều này có giải thích được lá sen không? Hãy đặt các con số của lá sen vào. Từ 105° đến 163°, cosin phải đi từ −0,259 đến −0,956. Chiếc lá sẽ cần diện tích gấp 3,7 lần. Điều đó có thể xảy ra. Nhưng một sự thật thứ hai thì không khớp. Nếu nước lấp đầy hết những thung lũng này, nó sẽ chạm vào rất nhiều lá, và giọt nước sẽ bám chặt. Trên lá sen, giọt nước lăn đi.

## Trên các đỉnh {#sec:wtn-on-the-tops}

::: figure fig:wtn-two-ways-to-sit {fig=p8-03-two-ways-to-sit width=1}
Cùng một cái nền và hai cách ngồi trên đó. Bên trái, nước đã lấp đầy các thung lũng. Bên phải, nước tựa trên các đỉnh, và bên dưới nó có không khí.
:::

Một giọt nước không bắt buộc phải đi xuống các thung lũng. Trên nền có sáp, việc ấy tốn năng lượng. Nó có thể ở lại trên cao, như một tấm nệm nằm trên một bàn đinh. Khi đó dưới nó có một ít chất rắn và nhiều không khí.

::: figure fig:wtn-leaf-from-afar-and-near {fig=p8-03-leaf-from-afar-and-near width=1}
Một chiếc lá sen trong hai bước. (b) Những ngọn đồi, mỗi tế bào của lớp da một ngọn. Vạch trắng dài 10 µm. (c) Đỉnh của một ngọn đồi với các ống sáp. Vạch trắng dài 1 µm. Ảnh chụp bằng kính hiển vi điện tử, từ [@ensikat2011].
:::

Chiếc lá có khoảng 3400 ngọn đồi trên mỗi milimét vuông. Chúng phủ đầy những ống sáp dày một phần mười micrômét. Các đỉnh tròn, và không phải đỉnh nào cũng cao như nhau [@ensikat2011]. Một giọt nước chỉ chạm vào những đỉnh cao nhất.

Gọi $f$ là phần của nền, nhìn từ trên xuống, mà ở đó nước chạm vào chất rắn. Ở phần còn lại, nước chạm vào không khí. Mặt chung của nước với không khí tốn $\gamma$, tức là đủ giá. Vậy trên mỗi milimét vuông, nước có $f$ phần của cuộc trao đổi thường lệ và phải trả cho $1-f$ phần mặt nước mới.

::: theorem thm:wtn-cassie (Cassie và Baxter: nước trên các đỉnh) {lean="none: dựa trên sự cân bằng ở mép giọt, là một định luật về các sức căng đo được"}
Một chất lỏng tựa trên những đỉnh phẳng chiếm phần $f$ của nền, giữa các đỉnh là không khí. Nếu chất rắn nhẵn có góc $\theta_\mathrm{c}$ thì nhìn từ xa giọt cho góc $\theta_\mathrm{c}^*$ với
$$ \cos\theta_\mathrm{c}^* = f\,(1+\cos\theta_\mathrm{c}) - 1. $$ {#eq:wtn-cassie}
:::

::: proof
Cho mép giọt đi qua một mét vuông nền. Trên phần $f$, chất rắn khô thành chất rắn bị phủ. Việc này trả lại $f(\gamma_\mathrm{sg}-\gamma_\mathrm{sl}) = f\gamma\cos\theta_\mathrm{c}$. Trên phần $1-f$, một mặt nước mới xuất hiện, và nó tốn $(1-f)\gamma$. Nhìn từ xa, nền này giống như một cái nền có $\gamma\cos\theta_\mathrm{c}^* = f\gamma\cos\theta_\mathrm{c}-(1-f)\gamma$. Chia cho $\gamma$.
:::

Có một cách nói ngắn hơn. Cộng 1 vào cả hai vế rồi nhân với $\gamma$. Khi đó @eq:wtn-cassie nói $W_\mathrm{a}^* = f\,W_\mathrm{a}$. Sự giữ của nền bằng sự giữ của chất rắn, nhân với phần được chạm vào.

::: example ex:wtn-tops (Loại sáp có ngày càng ít chỗ để chạm)
Một loại sáp có góc 105° khi nhẵn. Một giọt nước chạm vào nó trên 20 %, 10 % và 5 % của nền. Nó cho những góc nào?

*Tính.* $1+\cos 105° = 0{,}741$. Vậy $\cos\theta_\mathrm{c}^*$ là $0{,}20\times0{,}741-1 = -0{,}852$, rồi $-0{,}926$ và $-0{,}963$. Các góc là 148°, 158° và 164°.

*Lá sen.* Đi ngược lại từ 163°. $f = (1-0{,}956)/0{,}741 = 0{,}059$. Giọt nước chạm vào sáu phần trăm của nền. Phần còn lại là không khí.

*Nhìn lại.* Đây là một ước lượng. Công thức được làm cho những đỉnh phẳng, còn các đỉnh của chiếc lá thì tròn và bản thân chúng cũng nhám.
:::

Bây giờ hãy quay lại bức ảnh mở đầu. Viền màu bạc dưới nước trong @fig:wtn-opening-lotus chính là lớp không khí này. Ánh sáng từ trong nước đến mặt chung với góc rất xiên thì không ra được ngoài không khí, mà bị hắt trở lại như từ một tấm gương. Nhúng một chiếc lá bắp cải vào nước, và bạn thấy cũng ánh bạc ấy.

## Giọt nước sẽ ngồi theo cách nào? {#sec:wtn-which-way}

Giọt nước có hai cách, và một trong hai cách rẻ hơn. Hãy so sánh @eq:wtn-wenzel và @eq:wtn-cassie. Cách có góc nhỏ hơn thì có giá thấp hơn. Cách ngồi trên các đỉnh thắng nếu

$$ r_\mathrm{w} > \frac{1-f\,(1+\cos\theta_\mathrm{c})}{-\cos\theta_\mathrm{c}} \qquad\text{với}\quad \theta_\mathrm{c}>90°. $$ {#eq:wtn-tops-win}

Với loại sáp 105° và $f = 0{,}10$, con số này là 3,6. Một cái nền chỉ hơi nhám thì bị nước lấp đầy các thung lũng. Một cái nền có đồi cao và dốc thì bên dưới vẫn khô. Có sáp mà không có đồi thì chưa đủ, và có đồi mà không có sáp thì cũng chưa đủ. Với 70°, cosin dương, và thung lũng đầy nước bao giờ cũng rẻ hơn không khí.

::: figure fig:wtn-rough-both-ways {fig=p8-03-rough-both-ways width=0.95}
Góc nhìn thấy, theo góc trên một miếng nhẵn. Đường thẳng màu xám là nền nhẵn. Đường cong cắt nó ở 90° là nền có thung lũng đầy nước và diện tích gấp 1,8 lần. Đường ở phía trên là giọt nước trên các đỉnh với $f = 0{,}10$. Tính từ hai định luật.
:::

@fig:wtn-rough-both-ways là cả mục này trong một hình. Bắt đầu từ 90° và đi sang trái: độ nhám làm vật ướt càng ướt. Đi sang phải: độ nhám làm vật khô càng khô. Ở trên cao có một cách thứ hai, mà chỉ một chất rắn khô có đồi dốc mới giữ được.

Một giọt nước cũng có thể bị kẹt trong cách sai. Nếu nước bị ép lên nền, nó có thể bị đẩy vào các thung lũng, dù ngồi trên các đỉnh sẽ rẻ hơn. Khi đó cái nền trông nhám và khô, nhưng các giọt nước trên nó thì bám chặt.

## Chiếc lá có gì {#sec:wtn-what-the-leaf-has}

::: definition def:wtn-superhydrophobic (Những bề mặt luôn khô) {lean="none: một định nghĩa của một đại lượng đo được"}
Một **bề mặt siêu kị nước** cho nước một góc lớn hơn 150°. Nếu các giọt nước trên nó còn lăn đi khi nghiêng chưa tới 10° thì mưa có thể rửa sạch nó.
:::

::: figure fig:wtn-dust-goes-along {fig=p8-03-dust-goes-along width=1}
Bụi bẩn trên hai cái nền. Trên nền nhẵn, giọt nước trượt qua hạt bụi và bỏ nó lại phía sau. Trên chiếc lá, hạt bụi nằm trên vài đỉnh và chỉ được giữ yếu, nên quả bóng nước lăn qua đem nó theo.
:::

Hai giới hạn này là một quy ước [@barthlott2017]. Giới hạn thứ hai quan trọng hơn. Một hạt bụi nằm trên chính vài đỉnh như giọt nước, nên chiếc lá giữ nó yếu. Nước giữ nó mạnh hơn. Giọt nước lăn qua nó và mang nó đi [@barthlott2017]. Đây là câu trả lời cho câu hỏi mở đầu. *Chiếc lá có sáp và có đồi, và giữa các ngọn đồi nó có không khí. Mưa nằm trên không khí.*

Sen không phải là loài duy nhất. Người ta đã tìm được hơn 200 loài cây có góc lớn hơn 150°. Bắp cải trắng cho góc 161°. Tế bào của nó không có đồi, và những cái que và cái ống sáp nhỏ của nó làm hết công việc [@ensikat2011]. Một ước lượng cho rằng tất cả những chiếc lá như thế trên Trái Đất cộng lại được 250 triệu kilômét vuông, khoảng một nửa diện tích của hành tinh [@barthlott2017].

Vì sao áo mưa của bạn không được làm như vậy? Vì lớp sáp mịn dễ gãy. Lấy ngón tay lau một chiếc lá bắp cải một lần, và góc của nó giảm từ 160° xuống khoảng 130°. Lá sen chịu cùng phép thử ấy tốt hơn nhiều. Ngón tay chỉ làm gãy lớp sáp ở chóp các ngọn đồi, còn phần kia được che chở [@ensikat2011]. Những lớp phủ kĩ thuật mỏng và nhám cũng có điểm yếu ấy, và chúng không bền lâu [@barthlott2017].

::: figure fig:wtn-check-which-case {fig=p8-03-check-which-case width=1}
Bốn cái nền, từ A đến D. Góc trên một miếng nhẵn của cùng chất rắn được ghi bên dưới mỗi nền.
:::

::: check chk:rough-can-be-dry
1. Hãy nhìn @fig:wtn-check-which-case. Trên những nền nào nước sẽ lấp đầy các thung lũng, và trên những nền nào nước có thể nằm trên các đỉnh?
2. Một chất rắn nhẵn có góc đúng 90°. Một miếng nhám của nó cho góc nào khi các thung lũng đầy nước?
3. Một giọt nước cho góc 150° trên một cái nền bằng loại sáp 105°. Nếu giọt nằm trên các đỉnh thì nó chạm vào bao nhiêu phần của nền?
4. Có người lấy hai ngón tay chà một chiếc lá bắp cải. Sau đó các giọt nước trên lá bám lại. Cái gì đã thay đổi, loại phân tử hay hình dạng của nền?
:::
