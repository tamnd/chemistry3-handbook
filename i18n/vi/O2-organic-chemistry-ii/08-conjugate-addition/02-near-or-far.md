---
title: Gần hay xa?
source: content/O2-organic-chemistry-ii/08-conjugate-addition/02-near-or-far.md
source_hash: 23e1123f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một enone có hai cánh cửa, và cả hai đều mở. Vì thế một bạn phản ứng mang theo một cặp electron có thể tạo ra hai sản phẩm. Bạn gặp sản phẩm nào trong bình? Bạn đã thấy một câu hỏi kiểu này trong O1, khi hydrogen bromide gặp một diene. Câu trả lời ở đó là "còn tuỳ bạn chờ bao lâu". Hãy xem ở đây câu trả lời có như thế không.

## Hai lối vào {#sec:mic-two-ways}

Ở cửa gần không có gì mới. Cặp electron tấn công carbon của C=O, cặp π lên oxygen, rồi một proton đến (@fig:mic-near). Sản phẩm là một alcohol, và liên kết C=C của nó vẫn ở nguyên chỗ cũ.

::: figure fig:mic-near {fig=o2-08-near-frames width=1}
Cửa gần. Nucleophile cộng vào C=O, và oxygen nhận một proton. Liên kết C=C chỉ đứng nhìn.
:::

Ở cửa xa, cặp electron tấn công carbon beta. Cặp π của C=C phải nhường chỗ: nó dời sang carbon alpha rồi đi tiếp đến nguyên tử oxygen (@fig:mic-far). Ion này là gì? Một C=C có $\ce{O-}$ ở trên: đó là một enolate, đúng cái enolate mà một base sẽ tạo ra từ sản phẩm cuối. Nó nhận một proton ở carbon alpha, và C=O trở lại.

::: figure fig:mic-far {fig=o2-08-far-frames width=1}
Cửa xa. Hai mũi tên và một enolate. Cuối cùng nucleophile nằm trên carbon beta, nguyên tử H mới nằm trên carbon alpha, và C=O vẫn còn đó.
:::

::: definition def:mic-conjugate-addition (Phản ứng cộng liên hợp) {lean="none: a definition, with nothing to prove"}
Trong một **phản ứng cộng liên hợp**, một nucleophile cộng vào carbon beta của một enone hay của một phân tử họ hàng, và một proton cộng vào carbon alpha. Nhóm C=O còn lại như trước. Ta gọi đó là phản ứng cộng ở đầu *xa*. Nhiều sách gọi đó là phản ứng cộng 1,4, và gọi cuộc tấn công ở C=O là phản ứng cộng 1,2.
:::

Từ của lối xa là "A", một chữ cái, như trong Chương 2. Chỉ có chỗ là khác.

Hãy so sánh hai sản phẩm. Cả hai có cùng các nguyên tử, nên chúng là đồng phân. Sản phẩm gần đã mất C=O và giữ C=C. Sản phẩm xa đã giữ C=O và mất C=C.

## Sản phẩm nào nằm thấp hơn? {#sec:mic-which-lower}

Liên kết C=O là một trong những liên kết mạnh nhất mà carbon tạo ra, và cặp π trong đó bị giữ chắc. Cặp π của C=C bị giữ lỏng hơn. Vậy sản phẩm giữ được C=O phải nằm thấp hơn. Thấp hơn bao nhiêu? Với một trường hợp nhỏ, có những con số đo được. Hãy để cả hai "bạn phản ứng" là nguyên tử hydrogen: hai nguyên tử vào C=C của propenal, hoặc hai nguyên tử vào C=O của nó.

| Hai nguyên tử H vào | Sản phẩm | Nhiệt tạo thành, thể khí |
| ------------ | -------------------- | ------------ |
| C=C (xa) | propanal | \qty{-188.7}{kJ/mol} |
| C=O (gần) | prop-2-en-1-ol | \qty{-123.6}{kJ/mol} |

Hai con số lấy từ các bảng của NIST [@webbookpropanal2026]. (Prop-2-en-1-ol là một chất lỏng độc và cháy được. Ở đây nó chỉ là một con số trong bảng.) Sản phẩm có C=O nằm thấp hơn \qty{65}{kJ/mol}, và khoảng cách này ứng với hơn mười một luỹ thừa của mười.

Vậy sản phẩm xa là sản phẩm bền. Nhưng nó có phải là sản phẩm nhanh không? Thường thì không. Carbon gần có dấu cộng lớn hơn và ít vật cản hơn, nên một nucleophile mạnh tìm thấy nó trước (@fig:mic-two-hills).

::: figure fig:mic-two-hills {fig=o2-08-two-hills-again width=1}
Một enone giữa hai thung lũng. Đường đến sản phẩm gần có ngọn đồi thấp hơn, và đường đến sản phẩm xa kết thúc ở thung lũng thấp hơn. Chúng tôi tự vẽ các độ cao, và chúng không ứng với một bạn phản ứng cụ thể nào.
:::

Bạn biết hình này rồi (@sec:cjg-crossing). Những ngọn đồi nói ai đến trước. Các thung lũng nói ai ở lại sau cùng. Các thung lũng có bao giờ được lên tiếng hay không thì tuỳ vào một điều: một phân tử có trèo ra khỏi thung lũng gần được không?

## Lúc đầu và lúc cuối {#sec:mic-start-end}

::: derivation der:mic-two-products (Tỉ lệ lúc đầu và lúc cuối) {lean="none: two rate laws and one equilibrium, no step for a machine"}
1. *Viết bốn tốc độ.* Enone E đi đến sản phẩm gần N với hằng số $k_\mathrm{N}$ và quay lại với $k_{-\mathrm{N}}$. Nó đi đến sản phẩm xa F với $k_\mathrm{F}$ và quay lại với $k_{-\mathrm{F}}$. Nucleophile có rất nhiều, nên lượng của nó đã nằm trong các hằng số.
2. *Nhìn vào lúc đầu.* Chưa có sản phẩm nào, nên không có gì quay lại. Cả hai sản phẩm hình thành từ cùng một E:
$$\frac{[\mathrm{N}]}{[\mathrm{F}]} = \frac{k_\mathrm{N}}{k_\mathrm{F}} \qquad \text{lúc đầu.}$$ {#eq:mic-start}
3. *Nhìn vào lúc cuối.* Mỗi con đường tự nó đã yên: đi bao nhiêu thì về bấy nhiêu. Vậy $k_\mathrm{N}[\mathrm{E}] = k_{-\mathrm{N}}[\mathrm{N}]$, và với F cũng thế. Với $K_\mathrm{N} = k_\mathrm{N}/k_{-\mathrm{N}}$ và $K_\mathrm{F} = k_\mathrm{F}/k_{-\mathrm{F}}$,
$$\frac{[\mathrm{N}]}{[\mathrm{F}]} = \frac{K_\mathrm{N}}{K_\mathrm{F}} \qquad \text{lúc cuối.}$$ {#eq:mic-end}
Những ngọn đồi đã biến mất khỏi dòng thứ hai. Chúng chỉ nói khi nào thì đến lúc cuối.
:::

Giữa lúc đầu và lúc cuối có một điều làm nhiều người ngạc nhiên. Sản phẩm gần tăng lên, đạt đến đỉnh rồi lại giảm xuống, dù không ai lấy nó đi (@fig:mic-time).

::: figure fig:mic-time {fig=o2-08-two-counts-in-time width=1 interactive=near-far-time}
Hai sản phẩm theo thời gian. Bốn hằng số là do chúng tôi tự đặt ra cho trang này: 1,0 và 0,10 cho lối gần đi và về; 0,10 và 0,0002 cho lối xa đi và về. Hãy đổi đường về từ sản phẩm gần và xem chỗ hai đường cắt nhau dời đi.
:::

::: example ex:mic-four-constants
**Đọc các đường cong.** *Bốn hằng số của @fig:mic-time là $k_\mathrm{N} = 1{,}0$, $k_{-\mathrm{N}} = 0{,}10$, $k_\mathrm{F} = 0{,}10$ và $k_{-\mathrm{F}} = 0{,}0002$, tất cả cùng một đơn vị. Tỉ lệ giữa gần và xa lúc đầu và lúc cuối là bao nhiêu?*

*Lời giải.* Lúc đầu là $1{,}0/0{,}10 = 10$, tức là cứ một phân tử xa thì có mười phân tử gần. Cho lúc cuối ta cần $K_\mathrm{N} = 1{,}0/0{,}10 = 10$ và $K_\mathrm{F} = 0{,}10/0{,}0002 = 500$. Tỉ lệ là $10/500 = 0{,}020$, nghĩa là cứ một phân tử gần thì có năm mươi phân tử xa.

*Kiểm tra.* Lúc cuối, các phần là $1/511$ cho enone, $10/511$ cho sản phẩm gần và $500/511$ cho sản phẩm xa: 0,2%, 2% và 98%. Cộng lại, chúng cho 100%. Một máy tính đi theo các đường cong cũng cho cùng những con số ấy ở thời điểm 3000.
:::

Còn khi không có đường về thì sao? Khi ấy $k_{-\mathrm{N}}$ bằng 0, tỉ lệ lúc đầu cũng là tỉ lệ lúc cuối, và sản phẩm gần ở lại mãi mãi.

## Ba câu hỏi {#sec:mic-three-questions}

Bây giờ bạn có thể đoán trước cánh cửa. Bạn không cần danh sách nào, chỉ cần ba câu hỏi (@fig:mic-three-questions).

::: figure fig:mic-three-questions {fig=o2-08-three-questions width=1}
Ba câu hỏi cho một bạn phản ứng. Câu đầu nặng nhất. Nếu bạn phản ứng rời ra lại được thì sản phẩm xa có đủ mọi thời gian mà nó cần.
:::

1. **Bạn phản ứng có rời ra lại được không?** Được, khi nó là một nhóm rời đi tốt, mà bạn đánh giá bằng số p$K_\mathrm{a}$ của acid tương ứng (@sec:acy-who-leaves). Một thiolate, một amine và enolate của một 1,3-diester có thể rời đi. Một nhóm carbon từ một tác nhân carbon-lithium thì không: acid của nó có số p$K_\mathrm{a}$ gần 50. Thứ gì vào qua cửa gần như thế thì ở lại đó.
2. **Cặp electron của nó hợp với đầu nào?** Carbon gần giữ một dấu cộng lớn trong một chỗ nhỏ. Nó hút những bạn phản ứng nhỏ có điện tích nằm trên một nguyên tử. Carbon xa thuộc về một đám mây rộng. Nó hút những bạn phản ứng có cặp electron lớn và mềm mại, như cặp electron của lưu huỳnh. Các nhà hoá học gọi loại thứ nhất là *cứng* và loại thứ hai là *mềm*. Hai từ này tóm tắt kinh nghiệm. Chúng không phải là một định luật.
3. **Mỗi cửa chật đến đâu?** Một ketone có hai nhóm lớn thì khó vào ở C=O, còn một aldehyde thì mở rộng. Các nhóm trên carbon beta đóng cửa xa lại.

::: example ex:mic-give-back
**Nó lại rời ra.** *Enolate của diethyl propanedioate, có acid với số p$K_\mathrm{a}$ 13,3 [@williamspka2022], tấn công cửa gần của một enone. Hãy so sánh nó, với tư cách nhóm rời đi, với một ion ethoxide, có acid với số p$K_\mathrm{a}$ 15,9.*

*Lời giải.* Base yếu hơn thì rời đi dễ hơn. Hai con số khác nhau $15{,}9 - 13{,}3 = 2{,}6$, nên enolate là base yếu hơn với hệ số $10^{2{,}6} \approx 400$. Nếu tốc độ rời đi theo sát hoàn toàn độ mạnh của base thì enolate sẽ rời đi nhanh hơn ethoxide vài trăm lần, mà ethoxide thì đúng là có rời khỏi một nguyên tử carbon như thế (@sec:acy-ladder).

*Kiểm tra.* Quy tắc này có đủ tốt để cho một con số không? Không. Một nguyên tử carbon phải dựng lại hình dạng của mình khi rời đi, và việc này tốn thời gian. Vậy hãy lấy từ đây cái hướng, đừng lấy hệ số: sản phẩm gần của bạn phản ứng này không ở lại mãi, và cuối cùng sản phẩm xa có tất cả.
:::

@fig:mic-who-goes-where xếp tám bạn phản ứng vào hai cột. Hình này trả lời câu hỏi ở trang đầu: tác nhân carbon-lithium đi gần, còn amine, thiol và enolate của diester đi xa.

::: figure fig:mic-who-goes-where {fig=o2-08-who-goes-where width=1}
Tám bạn phản ứng và cánh cửa quen của chúng. "Gần như luôn luôn" và "thường" là nói cho các enone đơn giản. Hydride có thể đi cả hai lối, và tác nhân quyết định.
:::

Một cặp trong hình này đáng để nhìn lần thứ hai. Một nhóm R trên lithium đi gần. Cũng nhóm R ấy trên đồng, trong một tác nhân có ion $\ce{R2Cu-}$, lại đi xa [@wikipediagilman2026; @wikipediaconjugateaddition2026]. Vậy kim loại có thể chọn cánh cửa. Đồng có các orbital d đã đầy, vươn ra tới một đám mây rộng. Tất cả các tác nhân này chỉ dành cho người đã được đào tạo, vì chúng bắt lửa khi gặp không khí hay nước (Chương 4 có lời cảnh báo).

## Một nguyên tử lưu huỳnh và vị cay {#sec:mic-sulfur}

Trở lại kho của tế bào. Glutathione gồm ba amino acid, và amino acid ở giữa mang đến một nhóm SH (@fig:mic-glutathione). Một tế bào chứa từ 0,5 đến \qty{10}{mmol/L} chất này [@wikipediaglutathione2026].

::: figure fig:mic-glutathione {fig=o2-08-glutathione-catches width=1}
Glutathione và propenal. Thiolate tấn công đầu xa, và một enolate nhận một proton. Liên kết mới giữa lưu huỳnh và carbon là liên kết duy nhất đã hình thành.
:::

::: example ex:mic-thiol
**Một phần nhỏ làm việc.** *Một thiol có số p$K_\mathrm{a}$ 10,61, như của ethanethiol, ở trong nước có pH 7,4. Bao nhiêu phần của nó là anion? Anion tấn công tốt hơn thiol nhiều. Làm sao vài ion ít ỏi như thế làm hết được mọi việc?*

*Lời giải.* Phần này suy ra từ pH và số p$K_\mathrm{a}$, như trong Chương 6:
$$\frac{1}{1 + 10^{10.61 - 7.4}} = \frac{1}{1 + 1620} = 6.2 \times 10^{-4}.$$
Đó là 0,06%, một trên 1600. Nhưng các ion không phải là một đội cố định. Khi một ion đã phản ứng, thiol kế tiếp cho proton đi ngay, nên phần này luôn đầy lại.

*Kiểm tra.* Các proton quay về: enolate nhận một proton trong khung hình cuối. Không acid nào và không base nào bị dùng hết. Trong tế bào, các enzyme cũng giúp. Chúng giữ thiol của glutathione ở một chỗ mà nó mất proton dễ hơn.
:::

Cú bắt nhanh đến đâu? Với propenal và glutathione ở pH 7,4, một bài tổng quan cho hằng số tốc độ \qty{120}{L/(mol.s)} [@jackson2017]. Với \qty{5}{mmol/L} glutathione, chu kì bán huỷ của propenal trong một tế bào là
$$t_{1/2} = \frac{\ln 2}{120 \times 0.005\,\mathrm{s^{-1}}} = \qty{1.2}{s}.$$
Với but-2-enal, chất có một $\ce{CH3}$ trên carbon xa, hằng số là \qty{0.78}{L/(mol.s)}, và chu kì bán huỷ là ba phút. Một nhóm nhỏ ở ngưỡng cửa làm cuộc tấn công chậm đi 150 lần.

Và đây là đường về bằng những con số đo được. Benzenethiol cộng vào ba enone dạng vòng, với hằng số cân bằng như sau [@jackson2017]:

| Enone | $K$ theo L/mol | Năng lượng ở \qty{1}{mol/L} |
| ------------------------------ | -------- | -------- |
| cyclopent-2-en-1-one | 3900 | \qty{-20.5}{kJ/mol} |
| họ hàng 2-methyl của nó | 1,28 | \qty{-0.6}{kJ/mol} |
| họ hàng 3-methyl của nó | 0,88 | \qty{+0.3}{kJ/mol} |

Thêm một nhóm $\ce{CH3}$ ở một trong hai đầu của C=C, và thiol không ở lại nữa. Vậy một nhóm lưu huỳnh có thể đến rồi đi. Chính vì thế mà một thiol tìm ra được đầu xa.

Một số thuốc cố ý mang một enone hay một nhóm họ hàng của nó (@fig:mic-medicine). Phần còn lại của phân tử vừa khít vào một chỗ của một protein, và ở đó một cysteine đang chờ với nhóm SH của mình. Liên kết hình thành, và thuốc bám lại. Mối nguy của ý tưởng này cũng chính là sức mạnh của nó. Nhóm SH có ở khắp nơi, và một phân tử bắt tất cả các nhóm ấy thì gây hại.

::: figure fig:mic-medicine {fig=o2-08-medicine-that-holds-on width=1}
Bên trái, một phân tử vừa với một cái túi và bám lại ở đó. Bên phải, một phân tử không vừa với chỗ nào và bắt mọi nhóm SH mà nó gặp.
:::

::: figure fig:mic-check-near-far {fig=o2-08-check-near-or-far width=1}
Năm cặp cho @chk:mic-near-far. Chữ R thay cho một mạch nguyên tử carbon.
:::

::: check chk:mic-near-far
1. Gần hay xa? Hãy quyết định cho năm cặp trong @fig:mic-check-near-far, và gọi tên câu hỏi đã quyết định.
2. Trong hai sản phẩm của một thiol và một enone, sản phẩm nào có nhóm OH?
3. Trong @fig:mic-time, sản phẩm gần giảm xuống sau khi qua đỉnh. Các phân tử của nó đi đâu, và theo đường nào?
4. @fig:mic-time trông ra sao khi $k_{-\mathrm{N}}$ bằng 0? Hãy phác nó ra.
5. Trong một bình có tác nhân carbon-lithium, một người chờ sản phẩm xa suốt một tuần. Bạn nói gì với anh ấy?
:::
