---
title: Cao bao nhiêu, lâu bấy nhiêu
source: content/O1-organic-chemistry-i/07-the-energy-hill/02-how-high-how-long.md
source_hash: "03413551"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy vẽ một ngọn đồi 80 kJ/mol, và bên cạnh nó một ngọn đồi 100 kJ/mol. Trên giấy, chúng trông gần giống nhau. Trong bình thì không. Ở 25 °C, một nửa số phân tử vượt qua ngọn đồi thứ nhất sau mười hai giây. Với ngọn đồi thứ hai thì mất mười giờ.

Tờ giấy giấu điều này đi, vì chiều cao nằm trong một số mũ. Bạn có thể học cách nhìn một chiều cao mà cảm được thời gian không?

## Bước nhỏ, thừa số lớn {#sec:hil-factor}

Tập P2 đã tìm ra lí do. Phần các lần thử đem đủ năng lượng là $e^{-E_\mathrm{a}/RT}$ (@eq:fas-fraction-above). Thêm một chút vào chiều cao thì phần ấy không nhỏ đi một chút. Nó bị chia. Chiều cao phải tăng bao nhiêu để chỉ còn một phần mười? P2 đã tính điều đó trong @der:cat-ten-times: tăng $RT \ln 10$, và ở 25 °C là 5,7 kJ/mol.

Hãy giữ một con số này trong đầu cho đến hết tập. 5,7 kJ/mol là một thừa số mười. Hai bậc như thế là một trăm lần, ba bậc là một nghìn lần (@fig:hil-factor-ten-rule).

::: figure fig:hil-factor-ten-rule {fig=o1-07-factor-ten-rule width=1}
Cầu thang ở 25 °C. Cứ lên một bậc 5,7 kJ/mol thì trong mười lần thử chỉ còn một lần là đủ.
:::

5,7 kJ/mol có nhiều không? Giật một nguyên tử hydrogen ra khỏi methane tốn 439 kJ/mol, khoảng 77 bậc như thế. Vậy một thay đổi bé tí so với năng lượng của một liên kết lại quyết định phản ứng nhanh hay chậm. Vì thế các nhà hoá học hữu cơ để ý đến những điều nhỏ: thêm một nhóm methyl, một dung môi khác, chỗ chật hơn một chút.

## Từ chiều cao đến đồng hồ {#sec:hil-height-to-time}

Cầu thang so sánh hai ngọn đồi. Muốn có thời gian, ta cần thêm một điều: phân tử thử bao nhiêu lần? Một lí thuyết về đèo cho câu trả lời, và Chương 8 của Tập P4 suy ra nó. Ở 25 °C là 6,2 triệu triệu lần thử trong một giây, và điều bất ngờ là con số này như nhau với mọi phản ứng. Quy tắc đầy đủ cho phản ứng của một phân tử là

$$ k = \frac{k_\mathrm{B}T}{h}\,e^{-\Delta G^\ddagger/RT}. $$ {#eq:hil-from-height-to-k}

Phân số ở phía trước là số lần thử. Trong đó có hằng số Boltzmann $k_\mathrm{B}$ và hằng số Planck $h$. Chiều cao viết là $\Delta G^\ddagger$, đọc là "đen-ta G hai gạch". Đó là một năng lượng Gibbs, đo từ thung lũng của điểm đầu lên đến đèo. Dấu ‡ nói rằng ta đang ở trên đèo.

Ở đây ta không suy ra quy tắc này. Chỗ nào trong tập này đổi một chiều cao thành thời gian thì ghi "theo một quy tắc của P4", và đó là @eq:hil-from-height-to-k.

::: example ex:hil-height-and-time (Bốn ngọn đồi và đồng hồ của chúng)
Ở 25 °C, một nửa lượng chất cần bao lâu để vượt qua ngọn đồi 80 kJ/mol? Trước hết là hằng số tốc độ:
$$ k = \qty{6.21e12}{1/s} \times e^{-80/\qty{2.479}{}} = \qty{6.21e12}{1/s} \times \qty{9.65e-15}{} = \qty{0.060}{1/s}. $$
Chu kì bán huỷ của phản ứng bậc một là $\ln 2/k$ (@der:fas-half-life), ở đây là $0{,}693/0{,}060 = \qty{11.6}{s}$.

Bây giờ hãy lên từng mười một. Cứ thêm 10 kJ/mol thì $k$ bị chia cho $e^{10/2{,}479} = 56{,}5$. Vậy mỗi chu kì bán huỷ gấp 56,5 lần cái trước. Đó là 11 phút với 90 kJ/mol, 10 giờ với 100, 24 ngày với 110, và 3,7 năm với 120.
:::

Trong những con số này có một câu vè dễ thuộc. *Tám mươi, giây. Chín mươi, phút. Một trăm, giờ. Trăm mười, tuần. Trăm hai mươi, năm.* @fig:hil-ladder-of-half-lives đi tiếp về cả hai phía. Trong hình động, bạn tự đặt chiều cao và nhiệt độ.

::: figure fig:hil-ladder-of-half-lives {fig=o1-07-ladder-of-half-lives width=1 interactive=hill-slider}
Chiều cao của ngọn đồi và chu kì bán huỷ ở 25 °C, cho phản ứng của một phân tử, theo một quy tắc của P4.
:::

Hãy nhìn hai đầu của hình. Dưới khoảng 60 kJ/mol, phản ứng ở nhiệt độ phòng đã xong trước khi bạn kịp đặt bình xuống. Trên khoảng 130 thì không ai sống đủ lâu để thấy. Mọi phản ứng mà một người theo dõi được đều nằm trong một dải hẹp ở giữa.

Điều này giải thích một thói quen trong phòng thí nghiệm. Nhà hoá học muốn giữ một thứ gì lâu thì đặt nó vào nước đá. Ở 0 °C, ngọn đồi 80 kJ/mol có chu kì bán huỷ 4 phút thay vì 12 giây. Trong bể đá khô với propanone, ở khoảng −78 °C, nó sẽ là 14 năm. Ngọn đồi không cao thêm. Các phân tử có ít sức hơn để leo.

## Hơi ấm giúp ngọn đồi cao nhiều hơn {#sec:hil-warm-hand}

Thêm mười độ thì phản ứng nào cũng nhanh hơn. Chúng có được lợi như nhau không? @fig:hil-who-has-enough cho thấy ai qua được. Ở mỗi năng lượng, nó cho phần các lần thử đem ít nhất chừng ấy năng lượng, ở 25 và ở 35 °C. Hai đường bắt đầu ở một điểm, rồi càng sang phải càng tách ra. Với ngọn đồi 50 kJ/mol, phần khi ấm gấp 1,9 lần phần khi lạnh. Với 100 kJ/mol thì gấp 3,7 lần.

::: figure fig:hil-who-has-enough {fig=o1-07-who-has-enough width=0.9}
Phần các lần thử có ít nhất một năng lượng cho trước, $e^{-E/RT}$, ở hai nhiệt độ. Mỗi vạch đi lên trên trục là một nghìn lần.
:::

::: example ex:hil-warm-hand (Mười độ)
Năm 1935, các nhà hoá học ở London đo xem iodide đổi chỗ với iodine của 2-iodooctane nhanh đến đâu. Từ bốn nhiệt độ, họ tìm ra một năng lượng hoạt hoá; đường thẳng của chính chúng tôi qua các điểm của họ cho 75,4 kJ/mol [@hughes1935]. Mười độ làm được gì, từ 25 lên 35 °C?
$$ \frac{k_{35}}{k_{25}} = \exp\left(\frac{\qty{75.4}{}}{\qty{0.0083145}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{308.15}{}}\right)\right) = e^{\qty{0.987}{}} = \qty{2.7}{} $$
Hơi ấm của bàn tay làm phản ứng này nhanh gần gấp ba.
:::

@fig:hil-higher-gains-more cho thấy cùng mười độ ấy với bốn ngọn đồi. Ngọn đồi càng cao thì càng được lợi nhiều.

::: figure fig:hil-higher-gains-more {fig=o1-07-higher-gains-more width=0.8}
Từ 25 lên 35 °C, phản ứng nhanh gấp bao nhiêu lần, với bốn năng lượng hoạt hoá.
:::

Bây giờ bạn quay lại được với hai que phát sáng của trang đầu. Ánh sáng đến từ một phản ứng, mỗi lần phản ứng xảy ra thì có nhiều nhất một chớp sáng. Trong nước ấm, ví dụ phản ứng chạy nhanh gấp tám lần trong nước đá. Khi đó mỗi giây có số chớp sáng gấp tám lần, và que sáng rực. Nhưng chất trong que cũng hết sớm hơn tám lần. @fig:hil-two-sticks vẽ ánh sáng của cả hai theo thời gian. Hai đường cong trông chẳng giống nhau chút nào, mà diện tích dưới chúng thì bằng nhau.

::: figure fig:hil-two-sticks {fig=o1-07-two-sticks width=1}
Hai que chứa cùng một thứ, tính với hai hằng số tốc độ có tỉ số 8 trên 1. Diện tích dưới một đường cong là toàn bộ ánh sáng mà que ấy cho. Hai diện tích bằng nhau.
:::

Vậy câu trả lời sẽ là: cả hai cho cùng một lượng ánh sáng, que này vội, que kia từ tốn. Điều đó đúng nếu ở que ấm và ở que lạnh, cùng một phần số phản ứng cho ra chớp sáng. Phép tính của chúng ta không hề nói điều ấy. Một bài tập ở cuối chương hỏi bạn làm sao tìm ra.

## Hai lối ra khỏi một thung lũng {#sec:hil-two-hills}

Đến giờ, mỗi phân tử chỉ có một lối. Trong hoá học hữu cơ, nó thường có hai. Một phân tử có thể mất một nguyên tử hydrogen ở chỗ này hay chỗ kia, hoặc một bạn phản ứng có thể đến với nó từ bên trái hay từ bên phải. Điểm đầu là một, các đèo khác nhau, và sản phẩm cũng khác nhau. Bạn thu được mỗi thứ bao nhiêu?

::: derivation der:hil-ratio-from-difference (Hai ngọn đồi từ một thung lũng)
Chất A biến thành B qua một ngọn đèo cao $\Delta G^\ddagger_\mathrm{B}$, và thành C qua một ngọn đèo cao $\Delta G^\ddagger_\mathrm{C}$. Cả hai lối đều bắt đầu trong cùng một thung lũng, nên cả hai tốc độ có cùng một nồng độ:
$$ \text{tốc độ đến B} = k_\mathrm{B}\,[\mathrm{A}], \qquad \text{tốc độ đến C} = k_\mathrm{C}\,[\mathrm{A}]. $$
Chia hai vế cho nhau. Nồng độ mất đi, và thời gian mất theo. Ở mọi lúc, B và C được tạo ra theo tỉ số $k_\mathrm{B}/k_\mathrm{C}$, nên tất cả những gì đã tạo ra cũng theo tỉ số ấy. Bây giờ đặt các chiều cao vào. Số lần thử của hai lối như nhau nên cũng mất đi:
$$ \frac{\text{lượng B}}{\text{lượng C}} = \frac{e^{-\Delta G^\ddagger_\mathrm{B}/RT}}{e^{-\Delta G^\ddagger_\mathrm{C}/RT}} = e^{\Delta/RT}, \qquad \Delta = \Delta G^\ddagger_\mathrm{C} - \Delta G^\ddagger_\mathrm{B}. $$ {#eq:hil-ratio}
:::

::: lean der:hil-ratio-from-difference
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra bước đi từ hai tốc độ đến @eq:hil-ratio, với mọi chiều cao và mọi nhiệt độ lớn hơn không. Đèo thấp hơn luôn có hằng số lớn hơn. Có hai điều được đưa vào nguyên như thế: lúc đầu chưa có B và chưa có C, và hai lối có số lần thử như nhau. Trong các phản ứng thật, hai số ấy khác nhau, thường chỉ hơn kém nhau một thừa số nhỏ.
:::

Chỉ có *hiệu* của hai ngọn đồi là đáng kể. Chúng cao 60 và 66, hay 120 và 126 kJ/mol, thì thời gian bạn đợi sẽ khác, còn các phần bạn thu được thì không.

::: example ex:hil-ratio-table (Hiệu nhỏ, phần lớn)
Ngọn đồi này thấp hơn ngọn đồi kia 6 kJ/mol. Ở 25 °C, tỉ số là $e^{6/2{,}479} = 11{,}2$. Cứ một phân tử đi lối cao thì mười một phân tử đi lối thấp. Đó là câu trả lời cho câu hỏi ở đầu chương.

| Hiệu (kJ/mol) | Tỉ số ở 25 °C | Phần của lối thấp |
|--:|--:|--:|
| 0 | 1 | 50% |
| 1 | 1,5 | 60% |
| 2 | 2,2 | 69% |
| 5 | 7,5 | 88% |
| 5,7 | 10 | 91% |
| 11,4 | 99 | 99% |
| 20 | 3190 | 99,97% |
:::

Hãy đọc lại dòng thứ ba. Hiệu 2 kJ/mol, nhỏ hơn $RT$ của căn phòng, đã cho hơn hai trên một. Và đọc dòng cuối. Với 20 kJ/mol thì không ai để ý thấy sản phẩm thứ hai. @fig:hil-ratio-from-two-hills vẽ các phần như những dòng chảy. Trong hình động, bạn đặt chiều cao của một ngọn đồi.

::: figure fig:hil-ratio-from-two-hills {fig=o1-07-ratio-from-two-hills width=1 interactive=two-hills-slider}
Một thung lũng, hai ngọn đèo. Đèo bên trái thấp hơn 5,7 kJ/mol, và mười phân tử đi lối ấy khi một phân tử đi sang phải. Bề rộng của dòng là phần của nó. (Bậc giữa hai đèo được vẽ lớn gấp ba.)
:::

Bạn cũng đi ngược lại được. Biết các phần thì bạn biết hiệu: $\Delta = RT \ln(\text{tỉ số})$. Các nhà hoá học đo phần của hai sản phẩm rồi nói đèo này thấp hơn đèo kia bao nhiêu. Trong các Chương 9 đến 12, ta làm việc này hết lần này đến lần khác.

::: remark rem:hil-two-conditions (Khi nào quy tắc đúng)
Quy tắc có hai điều kiện, và lần nào bạn cũng nên hỏi cả hai.

1. *Một thung lũng.* Cả hai lối bắt đầu từ cùng một chất, hoặc từ các dạng của nó đổi qua lại nhanh hơn nhiều so với phản ứng.
2. *Không có đường về.* Sản phẩm tạo ra rồi thì ở lại. Nếu B leo ngược qua đèo được, nó có thêm một cơ hội, và cuối cùng thì độ sâu của các thung lũng quyết định, không phải chiều cao của các đèo. Chương 11 cho thấy một phản ứng làm cả hai điều, khi lạnh và khi ấm.
:::

Hãy xem cả điều *không* có trong @eq:hil-ratio. B và C nằm sâu dưới điểm đầu bao nhiêu thì không có trong đó. Sản phẩm bền hơn không tạo ra nhanh hơn chỉ vì nó bền hơn. Nó tạo ra nhanh hơn chỉ khi đèo của nó thấp hơn. Hai điều này thường đi cùng nhau, và @sec:the-pass-looks-like-its-neighbour nói vì sao. Nhưng chúng không phải là một.

## Hai chiều cao {#sec:hil-two-heights}

Người đọc kĩ đã thấy hai kí hiệu cho chiều cao, $E_\mathrm{a}$ và $\Delta G^\ddagger$. Đó là hai cách đo một ngọn đồi.

- $E_\mathrm{a}$ đến từ *độ dốc*: bạn đo tốc độ ở vài nhiệt độ rồi vẽ đường thẳng Arrhenius. Đó là một năng lượng.
- $\Delta G^\ddagger$ đến từ *một* hằng số tốc độ ở một nhiệt độ, nhờ @eq:hil-from-height-to-k. Đó là một năng lượng Gibbs. Vì thế nó tính cả việc đèo hẹp đến đâu, tức là các phân tử phải đặt khéo đến mức nào thì mới qua được.

Hai con số có thể cách nhau bao xa? Với iodide năm 1935, đường thẳng cho $E_\mathrm{a} = \qty{75}{kJ/mol}$, còn hằng số tốc độ của đường thẳng ấy ở 25 °C, $\qty{7.7e-4}{L/(mol.s)}$, cho $\Delta G^\ddagger = \qty{91}{kJ/mol}$ với các dung dịch 1 mol/L. 16 kJ/mol ở giữa không phải là lỗi. Hai hạt phải gặp nhau theo đúng cách, và điều đó làm đèo hẹp. Với phân tử phản ứng một mình, hai con số thường gần nhau hơn.

Khi tính thời gian, hoặc tính các phần từ một thung lũng, hãy dùng $\Delta G^\ddagger$. Nếu bạn chỉ có hai giá trị $E_\mathrm{a}$, @eq:hil-ratio đúng với chúng khi hai lối có cùng thừa số trước hàm mũ $A$, và bạn nên nói rõ mình giả thiết như vậy.

Quy tắc này cũng so sánh được hai chất khác nhau. Khi đó mỗi ngọn đồi được đo từ thung lũng của chính nó.

::: example ex:hil-neopentyl-gap (Một nhóm cản đường)
Ethoxide thế chỗ bromide trong bromoethane với $k_2 = \qty{1.95e-3}{L/(mol.s)}$ ở 55 °C. Trong 1-bromo-2,2-dimethylpropane (neopentyl bromide), ba nhóm methyl đứng cạnh chỗ phản ứng, và $k_2$ chỉ là $\qty{8.26e-9}{L/(mol.s)}$ [@dostrovsky1946]. Ngọn đồi thứ hai cao hơn bao nhiêu?

Tỉ số là 236 000, hay 1 trên $4{,}2 \times 10^{-6}$. Ở 55 °C, $RT = \qty{2.728}{kJ/mol}$, và
$$ \Delta = \qty{2.728}{kJ/mol} \times \ln\left(\qty{2.36e5}{}\right) = \qty{34}{kJ/mol}. $$
Quy tắc cầu thang cũng nói thế: 236 000 là hơn năm thừa số mười một chút, mỗi thừa số đáng 6,3 kJ/mol ở nhiệt độ này.
:::

Bài báo còn có đường thẳng Arrhenius của cả hai chất. Chúng cho $E_\mathrm{a}$ lớn hơn 22 kJ/mol, và một thừa số $A$ nhỏ hơn 91 lần, đáng $\qty{2.728}{kJ/mol} \times \ln 91 = \qty{12}{kJ/mol}$. Cộng lại thì lại là 34: một ngọn đèo cao hơn, và hẹp hơn. Chương 8 hỏi ba nhóm methyl có liên quan gì đến điều này.

@fig:hil-check-ratio là phần của bạn.

::: figure fig:hil-check-ratio {fig=o1-07-check-ratio width=0.8}
Hai ngọn đèo từ một thung lũng, chênh nhau 3 kJ/mol, ở ba nhiệt độ. Trong ba cặp thanh, một cặp thuộc về −78 °C, một cặp thuộc về 25 °C và một cặp thuộc về 100 °C.
:::

::: check chk:how-high-how-long
1. Trong @fig:hil-check-ratio, cặp thanh nào thuộc về nhiệt độ nào? Trước hết hãy trả lời mà không tính.
2. Một phản ứng có chu kì bán huỷ một giờ ở 25 °C. Ngọn đồi của nó cao khoảng bao nhiêu? Chu kì bán huỷ là bao nhiêu khi một chất xúc tác hạ ngọn đồi xuống 11,4 kJ/mol?
3. Bạn cần lối thấp có 99 phần trăm. Ở 25 °C, hai ngọn đồi phải chênh nhau bao nhiêu?
4. Sau mười phút, hai sản phẩm từ một thung lũng có tỉ số 3 trên 1. Sau một giờ, tỉ số là bao nhiêu nếu không có gì quay về?
5. "B bền hơn C 30 kJ/mol, vậy có nhiều B hơn." Câu này thiếu điều gì?
:::

Ta đã nói về đèo và thung lũng như thể ai cũng phân biệt được chúng. Trên hình vẽ thì dễ. Nhưng với một phân tử, ở trên đèo nghĩa là gì?
