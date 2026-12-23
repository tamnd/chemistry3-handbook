---
title: Bỏ số hạng nào thì được?
source: content/F1-mathematics-for-chemists/12-approximation/03-which-term-may-go.md
source_hash: b24a10fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người tính pH của ethanoic acid 0,10 mol/L. Họ có cùng một phương trình, lấy từ @sec:pro-by-hand. Gọi $c$ là lượng acid đã cho vào và $h$ là oxonium, cả hai là con số thuần tuý của mol/L, ta có
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ h^2 + K_\mathrm{a}h = K_\mathrm{a}c, \qquad K_\mathrm{a} = \qty{1.74}{}\times10^{-5}. $$ {#eq:apx-quadratic}

Người thứ nhất nói: "$h$ nhỏ. Vậy $K_\mathrm{a}h$ bé tí, và tôi bỏ nó." Còn lại là $h^2 = K_\mathrm{a}c$, và $h = 0{,}00132$.

Người thứ hai nói: "$h$ nhỏ. Vậy $h^2$ bé tí, và tôi bỏ nó." Còn lại là $K_\mathrm{a}h = K_\mathrm{a}c$, và $h = c = 0{,}10$.

Đáp số thứ nhất đúng trong vòng một phần trăm. Đáp số thứ hai lớn gấp 76 lần. Thế mà cả hai nêu cùng một lí do! Và lần nào lí do ấy cũng đúng: 0,0000017 là một con số bé tí, và 0,000000023 cũng vậy. "Nó nhỏ" không thể là lí do được.

## Nhỏ so với cái gì? {#sec:apx-compare}

Hãy thay giá trị đúng $h = 0{,}00131$ vào ba số hạng và đặt chúng cạnh nhau:

| Số hạng | Giá trị | Phần của vế phải |
| --- | --- | --- |
| $h^2$ | $1{,}715\times10^{-6}$ | 98,7 phần trăm |
| $K_\mathrm{a}h$ | $0{,}023\times10^{-6}$ | 1,3 phần trăm |
| $K_\mathrm{a}c$ | $1{,}738\times10^{-6}$ | 100 phần trăm |

Cột cuối cho thấy lí do. Một số hạng được bỏ khi nó nhỏ so với *các số hạng khác của cùng một tổng*. Riêng độ lớn của nó chẳng nói lên điều gì. Ở đây cả ba số hạng đều cỡ phần triệu, mà hai trong số đó vẫn phải giữ.

Điều này cũng cho biết cái gì không bao giờ được bỏ. Một thừa số trong một tích không có láng giềng nào để núp sau lưng. Trong $K_\mathrm{a}c$, hằng số nhỏ hơn $c$ rất nhiều. Nếu bạn thay nó bằng không, cả vế phải thành không, và acid biến mất. Vậy hãy tìm các dấu cộng và dấu trừ. Chỉ ở đó mới có thứ bỏ được.

Có phải lúc nào cũng bỏ số hạng ở giữa không? Chia nó cho vế phải, và $K_\mathrm{a}$ giản ước:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ \frac{K_\mathrm{a}h}{K_\mathrm{a}c} = \frac{h}{c} = f. $$ {#eq:apx-share}
Số $f$ này là phần acid đã phân li. Vậy phần mà bạn bỏ đi là một thứ có thật trong cốc. @fig:apx-three-terms cho thấy nó ở ba nồng độ. Trong dung dịch loãng nhất, gần như toàn bộ acid đã phân li. Ở đó số hạng *thứ nhất* mới là số hạng nhỏ, và người thứ hai hẳn đã đúng.

::: figure fig:apx-three-terms {fig=f1-12-three-terms width=1}
Hai vế của @eq:apx-quadratic với ethanoic acid. Vế phải lần nào cũng được vẽ dài như nhau. Vế trái gồm $h^2$ và $K_\mathrm{a}h$, và số nào nhỏ thì tuỳ vào nồng độ.
:::

## Một nửa phần bạn đã bỏ {#sec:apx-half}

Công thức gần đúng bỏ đi phần $f$ của một vế. Như thế $h$ sai bao nhiêu?

::: derivation der:apx-weak-acid (Sai số của công thức gần đúng)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Viết @eq:apx-quadratic thành $h^2 = K_\mathrm{a}(c - h)$. Với $h = fc$, dấu ngoặc là $c\,(1 - f)$. Vậy giá trị đúng là
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ h = \sqrt{K_\mathrm{a}c\,(1 - f)} = \sqrt{K_\mathrm{a}c}\;\sqrt{1 - f}. $$
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Công thức gần đúng là $s = \sqrt{K_\mathrm{a}c}$. Nó bỏ căn thứ hai đi. Vì căn này nhỏ hơn 1 nên $s$ luôn quá cao, và
<!-- chb:allow U003 pure numbers, shares and mol/L, and not the quantities with these letters elsewhere -->
$$ \frac{s}{h} = \frac{1}{\sqrt{1 - f}} \approx 1 + \frac{f}{2}. $$ {#eq:apx-half}
Bước cuối là tiếp tuyến tại $f = 0$.
:::

Bạn bỏ 4 phần trăm thì đáp số sai 2 phần trăm. Một nửa ấy là do phép lấy căn: trong phương trình, $h$ đứng dưới dạng bình phương, mà bình phương thì thay đổi gấp đôi số phần trăm. Ở @der:pro-short-formula bạn đã thấy một giới hạn cho cùng sai số này. Ở đó $\varepsilon$ tính từ $K_\mathrm{a}$ và $c$. Ở đây phần $f$ thay chỗ cho nó, và chỉ nghĩ đến dung dịch là bạn đã đoán được $f$.

::: example ex:apx-acid (Ethanoic acid từ đặc đến loãng)
Phương trình bậc hai cho $h$ và phần $f$, còn @eq:apx-half cho sai số.

| $c$, mol/L | Đã phân li, phần trăm | Công thức gần đúng cao hơn | Một nửa của phần ấy |
| --- | --- | --- | --- |
| 1 | 0,42 | 0,21 phần trăm | 0,21 |
| 0,1 | 1,3 | 0,66 phần trăm | 0,65 |
| 0,01 | 4,1 | 2,1 phần trăm | 2,0 |
| 0,001 | 12 | 6,8 phần trăm | 6,2 |
| 0,0001 | 34 | 23 phần trăm | 17 |

Ước lượng $f/2$ tốt chừng nào chính $f$ còn nhỏ. Ở hàng cuối nó hỏng, như mọi tiếp tuyến ở xa điểm của mình, và nó quá thấp vì đường cong cong lên.
:::

Đây là câu trả lời cho lần bỏ phiếu ở đầu chương. Công thức gần đúng tốt hơn ở cốc *đặc*, 1 mol/L. Ở cốc loãng, nó sai một phần tư. Cảm giác "ở đó cái gì cũng nhỏ" chỉ nhìn vào $h$, mà $h$ thì nhỏ thật. Nhưng $c$ cũng nhỏ đi, và nhỏ đi nhanh hơn $h$. Điều quyết định là $h$ đứng cạnh $c$. @fig:apx-acid-bars cho thấy điều này với năm cốc, và @fig:apx-short-too-high cho thấy sai số ứng với từng giá trị của $f$.

::: figure fig:apx-acid-bars {fig=f1-12-acid-bars width=0.95}
Ethanoic acid ở năm nồng độ. Phần màu nâu đỏ của mỗi thanh là phần đã phân li. Các thanh dài bằng nhau, dù mỗi dung dịch có ít acid hơn dung dịch ngay trên nó mười lần.
:::

::: figure fig:apx-short-too-high {fig=f1-12-short-too-high width=0.85}
Công thức gần đúng quá cao bao nhiêu, theo phần acid đã phân li. Các chấm là năm cốc của @fig:apx-acid-bars. Đường nét đứt là tiếp tuyến, $f/2$.
:::

## Bỏ, giải, kiểm tra {#sec:apx-test}

Chưa giải phương trình thì bạn chưa biết $f$. Vậy hãy làm theo thứ tự này. Bỏ số hạng ấy đi. Giải phương trình dễ. Rồi dùng đáp số để tính số hạng đã bỏ, và xem nó có nhỏ không. @fig:apx-test-after vẽ con đường này, cùng với đường quay lại.

::: figure fig:apx-test-after {fig=f1-12-test-after width=1}
Bốn bước. Phép kiểm tra dùng đáp số của phương trình dễ, nên chỉ mất một phép chia.
:::

Phép kiểm tra ấy có tin được không? Suy cho cùng, nó dùng đáp số sai để xét chính đáp số đó. Với 0,10 mol/L, phương trình dễ cho $s/c = 0{,}0132$. Phần đúng là 0,0131. Giá trị gần đúng luôn quá cao, nên phần mà phép kiểm tra thấy cũng quá cao. Nếu phép kiểm tra đã qua thì sự thật cũng qua. Khi tự nghĩ ra một phép kiểm tra, hãy để ý điều này: nếu có sai thì nó phải sai về phía nghiêm khắc.

::: example ex:apx-rule (Quy tắc 5 phần trăm từ đâu ra)
Nhiều sách nói: "Công thức gần đúng dùng tốt nếu dưới 5 phần trăm đã phân li." Với $c$ và với pH, điều đó nghĩa là gì?

<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Từ $h^2 = K_\mathrm{a}(c - h)$ và $h = fc$ ta có $f^2c^2 = K_\mathrm{a}c\,(1 - f)$, và do đó
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ \frac{c}{K_\mathrm{a}} = \frac{1 - f}{f^2}. $$ {#eq:apx-rule}
Với $f = 0{,}05$, đó là $0{,}95/0{,}0025 = 380$. Nồng độ của acid phải ít nhất bằng 380 lần $K_\mathrm{a}$. Khi ấy sai số của $h$ là $1/\sqrt{0{,}95} - 1 = 2{,}6$ phần trăm. Theo @ex:apx-percent, 2,3 phần trăm của $h$ ứng với 0,01 của pH, nên pH sai 0,011.

Vậy quy tắc ấy giữ cho pH chỉ lệch khoảng một phần trăm của một đơn vị. Không máy đo nào ở trường học thấy được chừng ấy. Nếu bạn muốn chính $h$ đúng đến 1 phần trăm, thì $f$ phải dưới 2 phần trăm, và $c$ phải trên 2450 lần $K_\mathrm{a}$.
:::

Ba bước ấy dùng được cả ngoài chuyện acid. Ở @sec:far-shortcut, với khí nâu, bạn đã bỏ $\alpha^2$ đứng cạnh 1. Lối tắt ở đó quá cao theo thừa số $1/\sqrt{1 - \alpha^2}$. Phần bị bỏ là $\alpha^2$, và sai số khoảng một nửa phần ấy. Ở 1 bar, $\alpha = 0{,}19$, nên phần bị bỏ là 3,6 phần trăm và sai số là 1,8. Ở 0,1 bar, $\alpha = 0{,}52$. Phần bị bỏ là 27 phần trăm, và sai số là 17.

## Đặt đáp số trở lại {#sec:apx-back-in}

Với 0,0010 mol/L, phép kiểm tra cho $s/c = 0{,}13$. Như thế là quá nhiều. Bây giờ bạn phải quay sang phương trình bậc hai ư? Chưa cần. Bạn đã bỏ $h$ trong $c - h$ vì chưa biết nó. Bây giờ bạn biết rồi, không chính xác, nhưng chỉ sai 7 phần trăm. Vậy đừng bỏ nó. Hãy đặt vào đó số bạn đang có:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ x_\text{mới} = \sqrt{K_\mathrm{a}\,(c - x_\text{cũ})}. $$ {#eq:apx-steps}

::: example ex:apx-iterate (Hai bước thay cho phương trình bậc hai)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Lấy $c = 0{,}0010$ và $K_\mathrm{a} = 10^{-4{,}76} = 1{,}7378\times10^{-5}$, thêm vài chữ số để việc làm tròn không xen vào. Công thức gần đúng cho $x_0 = 1{,}318\times10^{-4}$. Khi đó
$$ x_1 = \sqrt{\qty{1.7378}{}\times10^{-5}\,(\qty{0.0010}{} - \qty{0.0001318}{})} = \qty{1.228}{}\times10^{-4}. $$
Làm lần nữa với giá trị này: $x_2 = 1{,}2346\times10^{-4}$, rồi $x_3 = 1{,}2342\times10^{-4}$. Phương trình bậc hai cũng cho 1,2342. Ngay bước thứ nhất đã chỉ còn sai nửa phần trăm.
:::

Các giá trị đến từ cả hai phía: quá cao, quá thấp, hơi cao, như trong @fig:apx-from-both-sides. Đó là kiểu nhảy ở @sec:apx-between, và nó có ích cũng vì lí do ấy. Hai bước liền nhau kẹp đáp số ở giữa.

::: figure fig:apx-from-both-sides {fig=f1-12-from-both-sides width=1}
Các bước của @eq:apx-steps cho ba dung dịch ethanoic acid. Độ cao là $x$ chia cho giá trị đúng $h$, nên đáp số là đường ở mức 1. Acid đã phân li càng nhiều thì bạn cần càng nhiều bước.
:::

Vì sao chúng nhảy, và chúng khép lại nhanh đến đâu?

::: derivation der:apx-steps (Sai số đi qua một bước như thế nào)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Cho giá trị cũ hơi sai: $x_\text{cũ} = h\,(1 + e)$ với $e$ nhỏ. Thay nó vào @eq:apx-steps và dùng $K_\mathrm{a}(c - h) = h^2$:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ x_\text{mới} = \sqrt{K_\mathrm{a}(c - h) - K_\mathrm{a}he} = h\,\sqrt{1 - \frac{K_\mathrm{a}}{h}\,e} \approx h\left(1 - \frac{K_\mathrm{a}}{2h}\,e\right). $$
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Từ $h^2 = K_\mathrm{a}(c - h)$ ta có $K_\mathrm{a}/h = h/(c - h) = f/(1 - f)$. Vậy mỗi bước nhân sai số với
$$ -\frac{f}{2\,(1 - f)}. $$ {#eq:apx-factor}
:::

::: lean der:apx-steps
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng con số ở @eq:apx-factor là độ dốc của một bước tại giá trị đúng. Nó đã kiểm tra rằng một giá trị quá cao cho ra một giá trị quá thấp, và ngược lại. Khi dưới một nửa acid đã phân li, các bước đi đến giá trị đúng từ mọi điểm xuất phát giữa 0 và $c$. Với @der:apx-weak-acid, nó đã kiểm tra rằng $s/h$ luôn lớn hơn $1 + f/2$, và nhỏ hơn $1 + f$ chừng nào không quá 60 phần trăm đã phân li. Phương trình $h^2 = K_\mathrm{a}(c - h)$ được đưa vào nguyên như thế. Nó bỏ qua số ít ion oxonium mà nước tự tạo ra.
:::

Dấu trừ là cú nhảy sang phía bên kia. Độ lớn cho biết nhanh đến đâu. Khi 12 phần trăm đã phân li, thừa số là −0,070: sai số 6,8 phần trăm trở thành 0,5, rồi 0,03. Khi 34 phần trăm đã phân li, nó là −0,26, và mỗi bước vẫn xoá được ba phần tư sai số.

Nhưng thừa số lớn dần theo $f$, và tại $f = 2/3$ nó là −1. Ở đó các giá trị nhảy qua nhảy lại và không bao giờ dừng. Quá mức ấy, chúng chạy ra xa dần. Khi ấy, người thứ hai ở đầu mục này lại có điểm xuất phát tốt hơn: bỏ $h^2$, bắt đầu với $h = c$, rồi sửa *số đó*.

::: example ex:apx-hf (Khi các bước quá chậm)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Hydrofluoric acid có $\mathrm{p}K_\mathrm{a} = 3{,}16$ [@iupac2026], nên $K_\mathrm{a} = 6{,}92\times10^{-4}$. Lấy 0,0010 mol/L. Công thức gần đúng cho $h = 8{,}3\times10^{-4}$. Phép kiểm tra nói $s/c = 0{,}83$, vậy là không qua. Phương trình bậc hai cho $5{,}5\times10^{-4}$, nên 55 phần trăm đã phân li. pH là 3,26, còn công thức gần đúng nói 3,08.

Các bước có giúp được không? Thừa số là $-0{,}555/(2 \times 0{,}445) = -0{,}62$. Các sai số là 50; −39; 22; −15 và 9 phần trăm, và sau chín bước vẫn còn gần một phần trăm. Trong thời gian ấy bạn đã giải xong phương trình bậc hai ba lần. Một phương pháp dùng được không phải lúc nào cũng là phương pháp nên dùng.
:::

@fig:apx-loop vẽ các bước thành một vòng lặp. Bạn dùng được vòng lặp này cho rất nhiều chuyện khác ngoài acid. Hễ viết được một phương trình thành "$x$ = một biểu thức chỉ phụ thuộc chút ít vào $x$", thì hãy đoán, thay vào, rồi so sánh. Chương 13 đi tiếp từ đây và giao phương pháp này cho máy tính.

::: figure fig:apx-loop {fig=f1-12-loop-of-steps width=0.95}
Vòng lặp. Nó dừng khi hai giá trị liên tiếp khớp nhau ở những chữ số mà bạn cần.
:::

## Bản đồ của công thức gần đúng {#sec:apx-map}

Hãy xét mọi acid yếu và mọi nồng độ cùng một lúc. @fig:apx-where-it-holds có $\mathrm{p}K_\mathrm{a}$ trên một trục và nồng độ trên trục kia. Mỗi điểm là một dung dịch, và màu cho biết ở đó công thức gần đúng sai bao nhiêu.

::: figure fig:apx-where-it-holds {fig=f1-12-where-it-holds width=1 interactive=short-formula-map}
Nơi công thức gần đúng đúng đến 1 và đến 5 phần trăm của $h$, so với phương trình đầy đủ @eq:pro-cubic có tính cả nước. Các chấm là ethanoic acid (4,76), hydrofluoric acid (3,16) và ion ammonium (9,25), đều 0,001 mol/L [@iupac2026].
:::

Vùng đất tốt có hai đường biên. Ở bên trái, acid quá mạnh so với nồng độ của nó, và quá nhiều acid phân li. Đường biên này là @eq:apx-rule. Cứ thêm một đơn vị $\mathrm{p}K_\mathrm{a}$ thì $c$ ở biên giảm đi mười lần, vì chỉ $c/K_\mathrm{a}$ là quan trọng.

Ở phía dưới bên phải, acid yếu và loãng đến mức nước góp thêm oxonium của chính mình. Ở đó ta đã lặng lẽ bỏ một số hạng, số hạng của hydroxide. Nếu giữ nó lại, @eq:pro-cubic cho $h^2 \approx K_\mathrm{a}c + K_\mathrm{w}$ với acid yếu và loãng. Vậy phần bị bỏ vào khoảng $K_\mathrm{w}/(K_\mathrm{a}c)$, và sai số lại là một nửa của nó. Lần này công thức gần đúng quá *thấp*. Với ion ammonium 0,0001 mol/L, nó sai 8 phần trăm, dù chỉ 0,2 phần trăm acid đã phân li.

Vậy ở đây một phép kiểm tra là chưa đủ. Một phương trình có thể có nhiều số hạng đã bị ai đó bỏ đi, đôi khi từ lâu và trong một cuốn sách khác. Hãy hỏi về từng số hạng: nó nhỏ so với cái gì?

::: check chk:which-term-may-go
1. Trong $x^2 + 0{,}001x = 4$, bỏ số hạng nào thì được? Còn trong $x^2 + 1000x = 4$, với nghiệm dương?
2. Một acid đã phân li 6 phần trăm. Công thức gần đúng làm $h$ sai bao nhiêu phần trăm, và làm pH sai bao nhiêu?
3. Công thức gần đúng của bạn cho $s/c = 0{,}02$. Bạn có thể chắc rằng phần đúng không lớn hơn thế không?
4. Có người nói: "$K_\mathrm{a}$ chỉ là 0,0000174, nên tôi có thể cho nó bằng không." Khi ấy pH sẽ ra sao?
5. Các bước của @eq:apx-steps cho 0,0312; 0,0297 và 0,0299. Bạn biết gì về đáp số?
:::

Bạn đã giải phương trình bậc hai để xem công thức gần đúng tốt đến đâu. Nhưng chính nghiệm của phương trình bậc hai cũng có một cái bẫy. Trên giấy nó chính xác, thế mà máy tính bỏ túi vẫn có thể cho ra kết quả sai hoàn toàn.
