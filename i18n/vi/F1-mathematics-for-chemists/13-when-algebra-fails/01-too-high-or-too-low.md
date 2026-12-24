---
title: Quá cao hay quá thấp?
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/01-too-high-or-too-low.md
source_hash: 96edd387
translator: agent:vi-2026-12
reviewed_by: ""
---

Citric acid để sau. Hãy lấy một acid chỉ có một proton trước đã, ethanoic acid của giấm, trong dung dịch 0,10 mol/L. pH của nó là bao nhiêu?

Tập P2 đã tìm ra phương trình ở @sec:pro-four-facts. Dung dịch không mang điện, nên bên dương lớn bằng bên âm. Viết $h$ cho nồng độ của $\ce{H3O+}$, như một con số thuần tính bằng mol/L, và $c$ cho toàn bộ lượng acid đã cho vào. Khi đó
$$ h = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$ {#eq:num-acetic}
Bên trái là điện tích dương của các ion oxonium. Bên phải là điện tích âm, trước là của các ion ethanoate, sau là của các ion hydroxide.

Bạn có thể nhân tất cả ra rồi đi tìm công thức. Còn một cách dùng phương trình khác, chẳng cần chút đại số nào. Chọn một con số cho $h$, đặt nó vào cả hai vế, rồi so sánh. Khi ấy phương trình không phải là một câu đố mà là một *phép thử*. Giá trị đoán nào làm hai vế bằng nhau thì là [nghiệm]{.idx} của phương trình.

## Một nghiệm, không hơn {#sec:num-one-crossing}

Phép thử chỉ có ích nếu có cái để tìm. Biết đâu chẳng có $h$ nào qua được, hoặc có đến ba? Hãy giải quyết chuyện này trước. Chỉ tốn vài dòng.

::: theorem thm:num-one-root (Một acid yếu có một pH) {lean="none: tập P2 có chứng minh đã kiểm tra, với phương trình đã nhân ra"}
Cho $K_\mathrm{a}$, $K_\mathrm{w}$ và $c$ lớn hơn không. Khi đó @eq:num-acetic có đúng một nghiệm dương, và nghiệm ấy nằm giữa $\sqrt{K_\mathrm{w}}$ và $c + \sqrt{K_\mathrm{w}}$.
:::

::: proof
Cho $h$ tăng. Vế trái tăng theo. Ở vế phải, $h$ nằm dưới vạch phân số trong cả hai phân số, nên vế phải giảm. Vậy hiệu của hai vế, dương trừ âm, tăng suốt chặng đường, mà một thứ luôn tăng thì bằng không nhiều nhất một lần.

Tại $h = \sqrt{K_\mathrm{w}}$, riêng số hạng cuối $K_\mathrm{w}/h$ đã lớn bằng vế trái, rồi còn cộng thêm ethanoate. Bên âm lớn hơn. Tại $h = c + \sqrt{K_\mathrm{w}}$, ethanoate ít hơn $c$ và hydroxide ít hơn $\sqrt{K_\mathrm{w}}$, nên bên dương lớn hơn. Trên đường đi, hiệu đổi dấu mà không nhảy, vậy có một chỗ nó bằng không.
:::

Chứng minh này cho bạn nhiều hơn một tiếng "có". Nó cho bạn hai hàng rào, và nghiệm nằm ở giữa. Với $K_\mathrm{w} = 10^{-14}$ và $c = 0{,}10$, chúng đứng ở $h = 10^{-7}$ và $h = 0{,}10$, tức là pH 7 và pH 1. Hàng rào thứ nhất nói rằng một acid không bao giờ làm nước có tính base. Hàng rào thứ hai nói rằng acid không thể cho nhiều proton hơn số nó có.

Chứng minh còn cho biết phải đi về phía nào sau một lần đoán sai. Quá nhiều điện tích âm nghĩa là $h$ phải tăng, vậy pH thấp hơn giá trị bạn đoán. Quá nhiều điện tích dương nghĩa là pH cao hơn.

## Chia đôi {#sec:num-halving}

Bây giờ hãy đoán. Bạn sẽ lấy số nào giữa 1 và 7? Nếu lấy số ở chính giữa, bạn bỏ được một nửa khoảng, dù phép thử nói gì. Rồi lấy chính giữa của phần còn lại. Đó là phương pháp [chia đôi]{.idx} (*bisection*), và @fig:num-halving cho thấy nó làm việc.

::: figure fig:num-halving {fig=f1-13-halving width=1 interactive=halve-the-ph}
pH của ethanoic acid 0,10 mol/L. Phía trên: điện tích dương trừ điện tích âm. Hiệu này bằng không ở một chỗ duy nhất. Phía dưới: khoảng còn lại trước mỗi lần đoán, với giá trị đoán ở chính giữa. Nghiệm, đường nét đứt, không bao giờ ra khỏi các thanh.
:::

::: example ex:num-acetic (Tìm pH không đi đường tắt)
Ethanoic acid có $\mathrm{p}K_\mathrm{a} = 4{,}76$ [@iupac2026], nên $K_\mathrm{a} = 1{,}738\times10^{-5}$. Giá trị đoán đầu tiên là pH 4, tức là $h = 10^{-4}$. Bên âm là
$$ \frac{\qty{1.738e-5}{} \times \qty{0.10}{}}{10^{-4} + \qty{1.738e-5}{}} + \frac{10^{-14}}{10^{-4}} = \frac{\qty{1.738e-6}{}}{\qty{1.174e-4}{}} + 10^{-10} = \qty{0.0148}{}. $$
Bên dương là 0,0001. Quá nhiều điện tích âm, nên pH 4 là quá cao. Nghiệm nằm giữa 1 và 4, và giá trị đoán tiếp theo là 2,5.

@fig:num-halving-table có sáu lần đoán đầu tiên. Hãy tự làm lần thứ hai, thứ ba và thứ tư bằng máy tính bỏ túi trước khi so sánh. Phím $10^x$ đổi pH thành $h$. Ở đây có thể bỏ hydroxide, vì nó nhỏ hơn phần còn lại một trăm triệu lần.
:::

::: figure fig:num-halving-table {fig=f1-13-halving-table width=1}
Sáu lần đoán đầu tiên cho ethanoic acid 0,10 mol/L. Hai điện tích tính bằng mol/L, và thanh dài hơn cho bạn biết phải đi về phía nào. Thang của các thanh là thang logarit: thanh dài thêm cùng một đoạn nghĩa là điện tích gấp mười lần.
:::

Hãy nhìn lần đoán thứ tư, 2,875. Hai điện tích gần bằng nhau, và quả thật giá trị này chỉ cách nghiệm 0,008. Lần thứ năm và thứ sáu lại xa hơn. Phương pháp đi lùi chăng? Không. Nó gặp may một lần, mà nó không biết được điều đó. Cái nó hứa là khoảng, và khoảng thì lần nào cũng ngắn đi.

::: derivation der:num-bisection (Cần bao nhiêu lần đoán?) {lean="none: một luỹ thừa của hai, không còn gì để chứng minh"}
Khoảng đầu tiên có độ rộng $W$, ở đây là từ 1 đến 7, nên $W = 6$. Mỗi lần đoán giữ lại một nửa khoảng. Sau $n$ lần đoán, độ rộng là
$$ \frac{W}{2^n}. $$ {#eq:num-width}
Bây giờ hãy lấy chính giữa của khoảng cuối cùng làm đáp số. Nghiệm nằm ở một bên của nó, nên bạn sai nhiều nhất là nửa độ rộng, $W/2^{n+1}$.

Bạn muốn biết pH chính xác đến 0,005? Khi đó $6/2^{n+1}$ phải không quá 0,005, nên $2^{n+1}$ ít nhất phải là 1200. Mà $2^{10} = 1024$ thì hơi nhỏ, còn $2^{11} = 2048$ thì đủ. Mười lần đoán là xong.
:::

Mười lần đoán chia chỗ còn ngờ cho 1024, khoảng một nghìn. Vậy mười lần đoán cho ba chữ số, và mười lần nữa cho ba chữ số tiếp theo. Bạn biết điều này *trước khi* bắt đầu, với mọi phương trình và mọi acid. Sau 14 lần đoán, khoảng đi từ 2,8827 đến 2,8831, và đáp số là pH 2,88 với $h = 1{,}31\times10^{-3}$ mol/L.

## Trên thang nào? {#sec:num-scale}

Ta đã chia đôi pH. Sao không chia đôi nồng độ? Hai hàng rào của $h$ gần như là 0 và 0,10 mol/L, nên giá trị đoán đầu tiên là 0,05 mol/L, rồi 0,025, rồi 0,0125. @fig:num-log-axis-helps đi theo cả hai cách.

::: figure fig:num-log-axis-helps {fig=f1-13-log-axis-helps width=1}
Mười hai lần đoán, một lượt chia đôi nồng độ và một lượt chia đôi pH. Mọi giá trị đoán đều vẽ theo pH. Đường nét đứt là nghiệm.
:::

Nghiệm vào khoảng 0,0013 mol/L. Nó ở sát đầu trái của một khoảng đi từ 0 đến 0,10. Vì vậy sáu lần đoán đầu chỉ đi xuống, lần sau bằng nửa lần trước. Sau sáu lần, ta chỉ biết pH lớn hơn 2,8, không hơn gì. Cùng lúc ấy, cách kia đã nhốt nó giữa 2,875 và 2,969. Về sau hai cách tốt như nhau, tất nhiên rồi, vì cách nào cũng chia đôi.

Khi bạn chưa biết cả luỹ thừa của mười của một con số, hãy chia đôi logarit của nó. Đó là lời khuyên tốt cho nồng độ, cho hằng số cân bằng và cho tốc độ. Hoá học có các thang logarit vì các con số của nó khác nhau hàng luỹ thừa của mười, và pH là một trong các thang ấy.

::: remark rem:num-new (Nếu bạn mới gặp điều này)
Bạn đã biết phương pháp này từ một trò chơi. Một người nghĩ một số từ 1 đến 1000, còn bạn chỉ được hỏi kiểu "số ấy có lớn hơn 500 không?". Nếu lần nào bạn cũng hỏi về số ở chính giữa, mười câu hỏi là đủ. Hoá học chỉ nằm ở người trả lời. Ở đây, cân bằng điện tích trả lời.
:::

## Ba proton {#sec:num-three-protons}

Bây giờ đến quả chanh. Citric acid có ba nhóm acid, được đánh dấu trong @fig:num-citric-acid. Nhóm thứ tư có OH gắn vào một nguyên tử carbon không mang oxygen nào bằng liên kết đôi. Trong nước, nó giữ proton của mình.

::: figure fig:num-citric-acid {fig=f1-13-citric-acid width=0.6}
Citric acid. Mỗi nhóm trong ba nhóm được đánh dấu cho đi một proton.
:::

Vậy trong cốc, acid có bốn dạng, từ phân tử còn nguyên, ta gọi là $\mathrm{H_3Cit}$, đến ion $\mathrm{Cit^{3-}}$ đã mất cả ba proton. @fig:num-shares cho biết mỗi dạng có bao nhiêu. Ba giá trị $\mathrm{p}K_\mathrm{a}$ là 2,96; 4,38 và 5,68, ở 20 °C trong nước có một ít muối [@iupac2026]. Chúng nằm ở các giao điểm. Và chúng nằm sát nhau đến mức ở phần lớn các giá trị pH, ba dạng có mặt cùng một lúc.

::: figure fig:num-shares {fig=f1-13-shares width=0.95}
Bốn dạng của citric acid theo pH. Chỗ hai dạng cạnh nhau bằng nhau, pH chính là $\mathrm{p}K_\mathrm{a}$ ở giữa chúng: 2,96; 4,38 và 5,68.
:::

Trung bình một phân tử acid mang bao nhiêu điện tích? Gọi con số này là $z$. Ở pH 0 nó gần bằng 0, và ở pH 8 nó gần bằng 3. Ta chỉ cần có nó, vì phần còn lại là việc ghi sổ.

::: derivation der:num-charge-balance (Nước chanh có baking soda) {lean="none: một phép suy ra trên giấy, từ bốn cân bằng hoá học và một cân bằng điện tích"}
Hãy tính mỗi dạng so với acid còn nguyên. Cân bằng thứ nhất nói $K_1 = h\,[\mathrm{H_2Cit^-}]/[\mathrm{H_3Cit}]$, nên ứng với một $\mathrm{H_3Cit}$ có $K_1/h$ phần $\mathrm{H_2Cit^-}$. Cũng vậy, cân bằng thứ hai cho $K_1K_2/h^2$ phần $\mathrm{HCit^{2-}}$, và cân bằng thứ ba cho $K_1K_2K_3/h^3$ phần $\mathrm{Cit^{3-}}$. Nhân cả bốn số với $h^3$ để khỏi còn phân số. Khi đó bốn dạng tỉ lệ với nhau như
$$ h^3 \;:\; K_1h^2 \;:\; K_1K_2h \;:\; K_1K_2K_3. $$ {#eq:num-weights}
Tổng của chúng là $D = h^3 + K_1h^2 + K_1K_2h + K_1K_2K_3$. Dạng thứ hai có một điện tích, dạng thứ ba có hai, dạng cuối có ba. Vậy điện tích trung bình là
$$ z(h) = \frac{K_1h^2 + 2K_1K_2h + 3K_1K_2K_3}{D}. $$ {#eq:num-mean-charge}
Baking soda mang theo ion sodium, còn nửa kia của nó ra đi dưới dạng $\ce{CO2}$. Ta coi như toàn bộ $\ce{CO2}$ đã đi hết. Khi đó dương bằng âm khi
$$ h + [\ce{Na+}] = c\,z(h) + \frac{K_\mathrm{w}}{h}. $$ {#eq:num-lemon}
Nhân với $h\,D$, và luỹ thừa cao nhất của $h$ là $h \cdot h \cdot h^3 = h^5$.
:::

Phương trình bậc năm là đây. Không ai phải nhân nó ra cả. Ở dạng @eq:num-lemon, nó là một phép thử giống như trước, và điều mới duy nhất trong đó là $z$.

Lại chỉ có một nghiệm chứ? Vế trái tăng theo $h$. Ở vế phải, hãy nhìn các trọng số trong @eq:num-weights. Nếu $h$ tăng gấp đôi, số thứ nhất tăng tám lần, số thứ hai bốn lần, số thứ ba hai lần, còn số cuối đứng yên. Vậy các dạng ít điện tích chiếm phần hơn, và điện tích trung bình $z$ giảm. Hydroxide cũng giảm. Một vế tăng, một vế giảm, và chúng cắt nhau một lần, dù có bao nhiêu baking soda. @fig:num-two-curves-cross vẽ điều này cho 0,25 mol/L acid với 0,50 mol/L sodium.

::: figure fig:num-two-curves-cross {fig=f1-13-two-curves-cross width=0.85}
Điện tích dương và điện tích âm theo pH, của nước chanh có hai mol sodium ứng với mỗi mol acid. Điện tích dương gần như toàn là sodium, nên đường của nó nằm ngang. Hai đường gặp nhau một lần, ở pH 5,03.
:::

Bạn có thể hình dung phép thử như một cái cân hai đĩa, như trong @fig:num-charge-scale. Đĩa trái là điện tích dương, đĩa phải là điện tích âm. Giá trị đoán đặt các thứ lên đĩa, và bên nhẹ hơn cho bạn biết phải đi đâu.

::: figure fig:num-charge-scale {fig=f1-13-charge-scale width=1}
Ba giá trị đoán cho cùng một cốc nước chanh. Các con số là điện tích tính bằng mol/L. Ở pH 4 không đủ điện tích âm, nên pH cao hơn. Ở pH 6 thì có quá nhiều.
:::

## Đường cong của quả chanh {#sec:num-the-curve}

Nước chanh vàng vắt tươi có 1,44 g citric acid trong một ounce chất lỏng [@penniston2008]. Đó là 48,7 g/L, hay 0,25 mol/L. Bây giờ hãy chọn một lượng baking soda, chia đôi pH từ 0 đến 14, ghi kết quả, rồi lấy lượng tiếp theo. Làm tay thì mất cả buổi tối, còn chương trình thì xong ngay lập tức. Cả hai làm cùng một việc.

::: example ex:num-lemon (Bảy cái cốc)
Citric acid với $c = \qty{0.25}{mol/L}$ và các giá trị $\mathrm{p}K_\mathrm{a}$ là 2,96; 4,38 và 5,68 cho hàng số sau đây, theo @eq:num-lemon. Sodium tính bằng số mol ứng với mỗi mol acid.

| Sodium | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 1,79 | 2,92 | 3,67 | 4,37 | 5,03 | 5,73 | 9,54 |

Hãy thử tay một trong các cốc ấy, cốc thứ năm. Hai mol ứng với mỗi mol acid là $[\ce{Na+}] = 0{,}50$. Đoán pH 5, vậy $h = 10^{-5}$. Với $K_1 = 1{,}10\times10^{-3}$, $K_2 = 4{,}17\times10^{-5}$ và $K_3 = 2{,}09\times10^{-6}$, bốn trọng số là 0,1; 11,0; 45,7 và 9,6, tất cả nhân với $10^{-14}$. Tổng của chúng là 66,4. Vậy $z = (11{,}0 + 2 \times 45{,}7 + 3 \times 9{,}6)/66{,}4 = 1{,}98$, và bên âm là $0{,}25 \times 1{,}98 = 0{,}495$. Bên dương là 0,500. Điện tích dương hơi nhiều một chút, nên pH cao hơn 5 một chút.
:::

@fig:num-no-steps vẽ đường cong. Nếu bạn chọn B thì bạn đã đúng. Cho đến 2,5 mol baking soda, mỗi nửa mol nâng pH lên khoảng 0,7, trừ nửa mol đầu tiên, nó nâng nhiều hơn. Không có bước nhảy sau proton thứ nhất, cũng không có sau proton thứ hai. Chỉ khi các proton cuối cùng đã hết, đường cong mới vọt lên.

::: figure fig:num-no-steps {fig=f1-13-no-steps width=1}
pH tính được của nước chanh có baking soda. Đường nét đứt là của một acid không có thật, có ba giá trị $\mathrm{p}K_\mathrm{a}$ cách nhau bốn đơn vị. Một acid như thế cho proton lần lượt từng cái, và bạn thấy một bước nhảy sau proton thứ nhất và một bước nhảy sau proton thứ hai. Với proton thứ ba, acid yếu đến mức bước nhảy chìm trong hydroxide.
:::

Ba nhóm acid không làm thành ba bậc. Muốn có bậc thì phải có khoảng trống: loại proton này phải hết trước khi loại sau bắt đầu rời đi. Trong @fig:num-shares không có khoảng trống nào như thế. Cũng đường cong ấy có ở @sec:buf-many-protons, nơi một nhà hoá học chuẩn độ acid này bằng sodium hydroxide.

Bạn có thấy gì trong hàng số không? Với một mol baking soda, pH là 3,67, đúng chính giữa 2,96 và 4,38. Với hai mol, pH là 5,03, chính giữa 4,38 và 5,68. Lí do như sau. Ở chính giữa hai giá trị đầu, có bao nhiêu $\mathrm{H_3Cit}$ thì có bấy nhiêu $\mathrm{HCit^{2-}}$. Một dạng không có điện tích, dạng kia có hai, và gần như toàn bộ phần còn lại có một. Vậy điện tích trung bình gần như đúng bằng 1, và một mol sodium cân bằng với nó. Phương trình bậc năm có những chỗ mà bạn nhẩm ra được nghiệm. Với những chỗ ở giữa, đừng trông vào một công thức.

Với cái cốc có hai mol, @fig:num-lemon-three-views đặt mẩu giấy, các ion và cân bằng điện tích cạnh nhau.

::: figure fig:num-lemon-three-views {fig=f1-13-lemon-three-views width=1}
Nước chanh có hai mol baking soda ứng với mỗi mol acid. (a) Mẩu giấy chỉ pH 5. (b) Năm mươi citrate với điện tích của chúng, và một trăm ion sodium vẽ thành chấm. Phần lớn citrate có hai điện tích, một ít có một, và cũng chừng ấy có ba. (c) Cân bằng điện tích, tính bằng mol/L.
:::

::: example ex:num-kitchen (Trong bếp thì đó là bao nhiêu?)
100 mL nước chanh chứa $0{,}100 \times 0{,}25 = \qty{0.025}{mol}$ citric acid. Baking soda là sodium hydrogencarbonate, $\ce{NaHCO3}$, với 84,0 g/mol. Vậy một mol baking soda ứng với mỗi mol acid là $0{,}025 \times 84{,}0 = \qty{2.1}{g}$, và pH lên đến 3,7. Hai mol là 4,2 g, và pH lên đến 5,0. Muốn lấy hết cả ba proton, nước chanh cần 6,3 g. Số cuối của bảng, 9,54, là của một dung dịch đã mất hết $\ce{CO2}$. Trong cốc thật, một ít vẫn tan trong nước và giữ cho pH thấp hơn.
:::

Bảng này vẫn còn một vết bẩn. Nó ghi 1,79 cho nước chanh không có baking soda. Một danh sách các giá trị đo được cho 2,0 đến 2,6 với nước chanh [@fda2007]. Đừng đổ lỗi cho việc chia đôi, vì đoán thêm bao nhiêu lần cũng không xê dịch được số 1,79. Dẫu vậy vẫn có gì đó sai, mà không phải ở phép tính. Ta đã quên đặt cái gì lên cân? Hãy nhìn cái cốc lần nữa, và giữ lấy dự đoán của bạn cho đến @sec:num-potassium.

::: check chk:too-high-or-too-low
1. Với ethanoic acid 0,10 mol/L, có người thử pH 3,5 và thấy bên dương 0,00032, bên âm 0,0052, tính bằng mol/L. pH cao hơn hay thấp hơn 3,5?
2. Bạn biết một pH nằm giữa 4 và 5. Cần bao nhiêu lần đoán để biết nó chính xác đến 0,01?
3. Một phương trình có một vế tăng theo $x$ và một vế giảm. Nó có luôn có nghiệm không? Hãy vẽ hai đường cong cho câu trả lời của bạn.
4. Dùng @eq:num-weights để tìm bốn phần của citric acid ở pH 4,38, tính bằng phần trăm. Ở đó $z$ là bao nhiêu?
5. Không tính gì cả, pH nào thuộc về một dung dịch chứa một mol sodium ứng với mỗi mol của một acid có các giá trị $\mathrm{p}K_\mathrm{a}$ là 3,0 và 5,0?
:::

Chia đôi chỉ hỏi về dấu, quá cao hay quá thấp. Phần còn lại của câu trả lời, nó vứt đi. Ở lần đoán đầu, phép thử nói 0,0001 so với 0,0148, còn ở lần thứ tư là 0,00133 so với 0,00129. Lần sau gần đúng, lần đầu thì không, và một con người sẽ dùng điều đó. Khi đã biết mình lệch bao nhiêu, bạn nên nhảy xa chừng nào?
