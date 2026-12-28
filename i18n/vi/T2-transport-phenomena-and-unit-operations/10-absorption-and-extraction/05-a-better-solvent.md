---
title: Một dung môi tốt hơn
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/05-a-better-solvent.md
source_hash: 261b3556
translator: agent:vi-2026-12
reviewed_by: ""
---

Lượng dung môi ít nhất tuỳ vào đúng một con số, là $K$. Vậy cách tốt nhất để tiết kiệm dung môi không phải là một cái tháp tốt hơn. Đó là một dung môi tốt hơn.

## Nước cho một trang trại {#sec:abx-water-for-a-farm}

::: example ex:abx-biogas (Khí sinh học và nước)
Khí sinh học có 40 phần trăm carbon dioxide và 60 phần trăm methane. Khi đi ra, nó chỉ được còn 2 phần trăm carbon dioxide. Một mét khối khí ấy cần bao nhiêu nước, ở 25 °C và 10 bar?

*Cân bằng.* Ở 25 °C và 1 bar, cứ mỗi pascal thì nước giữ $3{,}4\times10^{-4}$ mol/m³ carbon dioxide [@sander2023]. Một mét khối nước có 55 300 mol. Vậy
$$ K = \frac{\qty{5.53e4}{}}{\qty{3.4e-4}{}\times10^{5}} = 1630 $$
ở 1 bar, và 163 ở 10 bar.

*Cái gì phải đi sang.* Hãy tính cho mỗi mol methane, vì trên đường đi khí mất khá nhiều. Khi ấy 0,667 mol carbon dioxide đi vào và 0,0204 mol được ở lại. Vậy 0,646 mol đi vào nước.

*Lượng nước ít nhất.* Nhiều nhất là nước ở đáy cân bằng với khí 40 phần trăm: $x = 0{,}40/163 = 0{,}00245$. Với 0,646 mol, cần $0{,}646/0{,}00246 = 262$ mol nước. (Số 0,00246 là tỉ số $X$, @eq:abx-ratios.)

*Ra lít.* Một mét khối khí sinh học, tính ở 0 °C và 1 bar, có 44 mol, trong đó 26,4 mol là methane. Vậy nước là $262\times26{,}4 = 6900$ mol, tức 125 L.

*Nhìn lại.* Ở 1 bar thì sẽ là 1250 L, hơn một mét khối nước cho một mét khối khí. Vì thế những nhà máy như vậy làm việc dưới áp suất. Họ còn làm lạnh nước, thường là dưới 10 °C [@wikipediabiogas2026]. Ở 10 °C, lượng ít nhất giảm từ 125 xuống 83 L.
:::

Nước còn lấy theo một ít methane, vài phần trăm lượng methane đi vào. Đó là tiền mất đi, và methane trong không khí làm khí hậu nóng lên. Vì thế phải chấm điểm một phép rửa bằng hai con số: nó lấy được gì, và nó lấy *nhầm* cái gì.

## Một dung môi biết phản ứng {#sec:abx-amines}

Nước chỉ giữ carbon dioxide bằng những lực yếu, và áp suất ép vào bao nhiêu thì nó nhận bấy nhiêu. Có những dung môi giữ nó theo cách khác. Chúng có những phân tử phản ứng với nó.

::: figure fig:abx-solvent-shapes {fig=t2-10-solvent-shapes width=1}
Hai amine được dùng trong nước để rửa khí. Bên trái là 2-aminoethanol, gọi là MEA. Bên phải là N-methyldiethanolamine, gọi là MDEA. Nguyên tử nitơ làm việc, còn các nhóm OH giữ phân tử ở lại trong nước.
:::

Amine là một base, có một nguyên tử nitơ với một cặp electron tự do (@fig:abx-solvent-shapes). Ở trong nước, nó nhận carbon dioxide và làm ra các ion, mà ion thì không bay đi được. Bây giờ lượng giữ được phụ thuộc ít hơn vào áp suất và nhiều hơn vào số phân tử amine. Với MEA, một phân tử carbon dioxide cần khoảng hai phân tử amine. Với MDEA thì khoảng một, nhưng phản ứng chậm hơn [@wikipediaaminegas2026; @wikipediamdea2026].

Trong tháp có hai điều thay đổi. Đường cân bằng bị cong, vì amine đầy dần. Vì thế bạn vẽ nó ra và không dùng công thức. Và ở trong màng nước, khí gặp amine sau một quãng đường ngắn. Điều này làm $k_\mathrm{w}$ lớn hơn, đúng thứ mà carbon dioxide cần (@ex:abx-side). Tập O2 giải thích phản ứng, và Tập T6 giải thích tốc độ của nó. Một phép rửa như thế ở nhà máy điện tốn bao nhiêu thì có trong Tập T21.

## Nó phải trả lại {#sec:abx-give-back}

Qua tháp một lượt thì dung môi đã đầy. Nếu đổ nó đi, bạn sẽ cần cả một con sông. Vì thế phép rửa nào cũng có một cái tháp thứ hai để làm rỗng dung môi, và hai tháp đứng trong một vòng (@fig:abx-amine-loop).

::: figure fig:abx-amine-loop {fig=t2-10-amine-loop width=1}
Sơ đồ của một phép rửa có vòng kín. Bên trái, dung môi nhận vào, lúc mát và dưới áp suất. Bên phải, nó trả ra, lúc nóng hoặc khi không còn áp suất. Dung môi chạy vòng và không bị dùng hết.
:::

Muốn làm rỗng nó, hãy vặn ngược cả hai núm. Bỏ áp suất đi thì nước trả lại khí. Đun nóng thì amine buông tay. Khi ấy đường thẳng nằm dưới đường cong, và tháp thứ hai làm việc nhả khí.

Nghề này có một luật: *nắm càng chặt thì gỡ ra càng đắt.* Dung môi có liên kết mạnh thì chỉ cần lưu lượng nhỏ, nhưng phải đun mới đuổi được từng phân tử ra. Với MEA, nhiệt ấy có thể chiếm đến 70 phần trăm chi phí vận hành [@wikipediaaminegas2026]. Dung môi nắm lỏng thì dễ làm rỗng, và bạn phải bơm rất nhiều. Không dung môi nào thắng ở cả hai mặt.

Có một phần nhiệt tiết kiệm được. Dung môi phải mát ở tháp thứ nhất và nóng ở tháp thứ hai, và nó chạy vòng suốt ngày. Vậy hãy để dòng nóng hâm dòng lạnh, trong một thiết bị trao đổi nhiệt ngược chiều, như ở Chương 7 (@fig:abx-heat-back-in-the-loop).

::: figure fig:abx-heat-back-in-the-loop {fig=t2-10-heat-back-in-the-loop width=1}
Thiết bị trao đổi nhiệt trong vòng, với các số tròn của chúng tôi. Dung môi rỗng từ tháp thứ hai đến với 120 °C và ra với 50 °C. Dung môi đầy đến với 40 °C và ra với 110 °C.
:::

Không có nó, mỗi kilôgam dung môi phải được đun nóng thêm 80 K, từ 40 lên 120 °C. Có nó thì chỉ còn 10 K. Vậy bảy phần tám chỗ nhiệt này cứ chạy vòng mãi. Còn nhiệt để bẻ liên kết thì không tiết kiệm được.

## Chất lỏng thay cho chất khí {#sec:abx-liquid}

Bây giờ hãy để cả *nguyên liệu* cũng là chất lỏng. Một acid tan loãng trong nước, và bạn muốn lấy nó ra. Đun cho bay hết nước thì tốn rất nhiều nhiệt. Vậy hãy đưa vào một chất lỏng thứ hai, không trộn lẫn với nước và giữ acid tốt hơn. Đó là phép chiết (@def:dis-extraction), và mọi công cụ của chương này đều dùng được.

::: figure fig:abx-acid-in-two-liquids {fig=t2-10-acid-in-two-liquids width=1}
Một acid giữa nước và một chất lỏng thứ hai, sau khi lắc và để lắng. Tỉ số là 2, và hai thể tích bằng nhau. Vì thế trong 30 phân tử có 20 ở trên và 10 ở dưới. Đếm bằng tay.
:::

Cân bằng lại là một con số. Gọi $\kappa$ là nồng độ trong dung môi chia cho nồng độ trong nước, khi đã cân bằng (@fig:abx-acid-in-two-liquids). Tập F2 gọi nó là $K$. Ở đây ta cần một chữ khác, vì $K$ của ta thuộc về chất khí và đi theo chiều ngược lại: $\kappa$ *lớn* là dung môi tốt. Với thể tích dung môi $V_\mathrm{S}$ và thể tích nước $V_\mathrm{W}$, hệ số rửa là
$$ \Phi = \kappa\,\frac{V_\mathrm{S}}{V_\mathrm{W}} , $$ {#eq:abx-extraction-factor}
và nó nói đúng điều cũ: cái mà dung môi giữ được, chia cho cái đi đến. Với $\Phi$ này, @thm:abx-kremser cũng đúng cho hai chất lỏng.

::: example ex:abx-acid (Một lít dung môi, ba cách dùng)
Một lít nước có một ít acid ở trong. Bạn có một lít dung môi, và $\kappa$ = 2. Bao nhiêu acid ở lại trong nước?

*Tất cả một lần.* $\Phi = 2$, nên $1/(1 + 2) = 33{,}3$ phần trăm ở lại.

*Ba lần, mỗi lần một phần ba mới.* Với mỗi phần ba, $\Phi = 2/3$, và $1/(1 + 2/3) = 0{,}6$ ở lại. Sau ba lần là $0{,}6^3 = 21{,}6$ phần trăm. Cách này gọi là [chiết chéo dòng]{.idx} (tiếng Anh: crossed).

*Ba bậc ngược chiều.* Cả lít dung môi đi qua từng bậc: $1/(1 + 2 + 4 + 8) = 6{,}7$ phần trăm.

*Nhìn lại.* Cả ba cách đều dùng đúng một lít ấy. Với năm bậc, cách chéo dòng để lại 18,6 phần trăm, còn ngược chiều để lại 1,6.
:::

::: figure fig:abx-cross-and-counter {fig=t2-10-cross-and-counter width=1}
Hai cách dùng một lít dung môi trong ba bậc. Chéo dòng: mỗi bậc nhận một phần ba mới, và ba dòng loãng đi ra. Ngược chiều: cả lít gặp từng bậc một lần, và nó đi ra thật giàu.
:::

::: figure fig:abx-counter-wins {fig=t2-10-counter-wins width=1}
Phần ở lại trong nước theo số bậc, cho một lít dung môi của @ex:abx-acid. Cách chéo dòng dừng ở 13,5 phần trăm. Ngược chiều thì không dừng. Do tính ra.
:::

Ở cách chéo dòng, mỗi phần ba mới gặp thứ nước đã mất nhiều acid, nên nó đi ra khi còn vơi nửa (@fig:abx-cross-and-counter). Ở cách ngược chiều, dung môi gặp thứ nước ngày càng giàu, và nó đi ra gần đầy.

Nhưng ngược chiều cũng có giới hạn. Nó vẫn cần một hệ số rửa lớn hơn 1.

::: example ex:abx-weak (Một dung môi yếu)
Bây giờ cho $\kappa$ bằng 0,9, với một lít dung môi cho một lít nước, và năm bậc ngược chiều. Khi ấy
$$ \frac{1}{1 + \qty{0.9}{} + \qty{0.9}{}^2 + \qty{0.9}{}^3 + \qty{0.9}{}^4 + \qty{0.9}{}^5} = 21 \text{ phần trăm} $$
ở lại. Với một trăm bậc thì 10 phần trăm vẫn ở lại, vì $\Phi$ nhỏ hơn 1. Hãy lấy *hai* lít dung môi, và $\Phi$ là 1,8. Bây giờ năm bậc chỉ để lại 2,4 phần trăm.

*Nhìn lại.* Nhìn vào $\Phi$ là biết phải vặn núm nào. Dưới 1 thì mở vòi, trên 1 thì thêm bậc.
:::

## Lắc, rồi chờ {#sec:abx-mixer}

Khí và nước tự chia tay nhau trong chốc lát. Hai chất lỏng thì không. Vì thế một bậc chiết thường là một cặp hộp: một hộp nhỏ có cánh khuấy, gọi là *bình trộn*, và một hộp lớn yên tĩnh, gọi là *bình lắng* [@wikipediamixersettler2026]. Nhiều cặp như thế đứng thành hàng, và hai chất lỏng đi qua cả hàng theo hai chiều ngược nhau (@fig:abx-mixer-and-settler).

::: figure fig:abx-mixer-and-settler {fig=t2-10-mixer-and-settler width=1}
Ba bậc đứng thành hàng, mỗi bậc có một bình trộn và một bình lắng. Trong bình trộn, hai chất lỏng đi đến chỗ đồng ý. Trong bình lắng, chúng chia tay. Nước đi sang phải và dung môi đi sang trái.
:::

Bình trộn nên khuấy mạnh đến đâu? Giọt nhỏ có nhiều bề mặt, và acid đi sang nhanh. Nhưng giọt nhỏ cũng nổi lên chậm. Theo @eq:vsc-settling, tốc độ tỉ lệ với *bình phương* của bề ngang. Hãy lấy dầu trong nước, với khối lượng riêng chênh nhau 200 kg/m³. Giọt 0,1 mm nổi lên 10 cm trong 1,5 phút. Giọt 10 µm mất 2,5 giờ, và giọt 1 µm mất mười ngày.

::: figure fig:abx-drops-too-small {fig=t2-10-drops-too-small width=1}
Cùng hai chất lỏng ấy, sau khi khuấy nhẹ và sau khi khuấy quá mạnh. Bên trái, các giọt đã nhập lại và có hai lớp. Bên phải, các giọt nhỏ đến nỗi chúng lơ lửng trong nước.
:::

Vậy cánh khuấy quá mạnh làm ra một thứ sữa trắng không chịu tách lớp, gọi là *nhũ tương* (@fig:abx-drops-too-small). Mọi thứ đã sang hết rồi, mà bạn không lấy ra được. *Giọt tốt nhất là giọt đủ nhỏ để nhanh, và đủ lớn để chịu đi ra.*

## Bốn câu hỏi cho một dung môi {#sec:abx-solvent-card}

::: figure fig:abx-solvent-card {fig=t2-10-solvent-card width=1}
Một tấm thẻ cho mọi dung môi. Bốn câu hỏi, và con số hay từ ngữ trả lời cho từng câu. Cột cuối nói điều gì hỏng khi câu trả lời là không.
:::

Trước khi tính một cái tháp, hãy hỏi dung môi bốn câu (@fig:abx-solvent-card).

1. *Nó có nhận nhiều không?* Hãy nhìn $K$ hoặc $\kappa$. Điều này định ra lưu lượng ít nhất.
2. *Nó có chỉ nhận thứ này không?* Methane ở trong nước, hay nước ở trong dung môi, thì hoặc mất đi hoặc phải thu lại.
3. *Nó có trả lại không?* Cái vòng chạy cả nghìn lượt, và lượt nào cũng phải trả tiền cho lần gỡ ra.
4. *Nó có vô hại với mọi người không?* Bao giờ cũng có một ít thoát đi, vào khí, vào nước, hoặc qua một chỗ rò. Khi ấy điều quan trọng là nó có cháy không, có độc không, và có ở lại trong sông không. Tập T3 nói thêm về chuyện này.

Nước được điểm kém ở câu đầu và điểm tối đa ở câu cuối. Vì thế người ta thử nó trước tiên.

::: figure fig:abx-history-coal-gas {fig=t2-10-history-coal-gas width=1}
Kể chuyện. Một nhà máy khí đốt của thế kỉ 19, với các tháp rửa. Than được nung không có không khí, rồi khí được làm nguội, được rửa và đưa vào đèn của thành phố. Chúng tôi vẽ.
:::

Người ta đã thử nó từ sớm. Vào thế kỉ 19, các thành phố đốt một thứ khí làm từ than. Trong khí ấy có ammonia, và ammonia có thể ăn mòn ống. Vì thế các nhà máy cho khí đi lên qua những cái tháp cao, bên trong có gạch hoặc mâm, trong lúc nước rỉ xuống (@fig:abx-history-coal-gas). Nước có ammonia không phải là đồ bỏ. Có nhà máy làm ra ammonium sulfate từ đó và bán làm phân bón [@wikipediagashistory2026]. Ở đây, phép rửa kiếm được tiền từ chính thứ nó lấy ra.

::: check chk:a-better-solvent
1. Một phép rửa khí sinh học chạy ở 5 bar thay vì 10. Lượng nước ít nhất thay đổi mấy lần?
2. Hai thay đổi nào làm rỗng một dung môi, và mỗi thay đổi làm gì với đường thẳng và đường cong?
3. Một acid có $\kappa$ = 4. Cứ mỗi lít nước bạn dùng nửa lít dung môi, trong hai bậc ngược chiều. Bao nhiêu ở lại?
4. Có người khuấy mạnh gấp mười và được một thứ sữa. Hai tính chất nào của các giọt đã thay đổi, và tính chất nào bây giờ gây rắc rối?
:::
