---
title: Bài tập
source: content/F1-mathematics-for-chemists/12-approximation/exercises.md
source_hash: 29dc4dab
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Một cây bút chì và một máy tính bỏ túi là đủ. Trước khi tính giá trị chính xác, hãy viết ra hai dự đoán về giá trị gần đúng: nó quá cao hay quá thấp, và lệch cỡ bao nhiêu?

## Những bước đầu

::: exercise exr:apx-root-tangent {level=1 kind=computation}
Dùng tiếp tuyến của $\sqrt{1+x}$ tại $x = 0$ để tính nhẩm $\sqrt{1{,}04}$, $\sqrt{0{,}96}$ và $\sqrt{104}$. So với máy tính bỏ túi. Cả ba đáp số có sai về cùng một phía không?
:::

::: exercise exr:apx-twelve-steps {level=1 kind=computation}
Một nhà hoá học pha loãng một dung dịch mười hai lần, hết bước này đến bước khác. Lần nào pipet cũng cho dư 1 phần trăm.

1. Dung dịch cuối cùng quá đặc bao nhiêu? Tính thừa số $1{,}01^{12}$ bằng tiếp tuyến và tính chính xác.
2. Một phân tử dài được dựng trong 100 bước, và mỗi bước thành công với 99 phần trăm số phân tử. Có người nói: "Mất 1 phần trăm một trăm lần, vậy là không còn gì." Phần đúng là bao nhiêu? Ở đây cái gì hỏng, mà trong câu thứ nhất lại tốt?
:::

::: exercise exr:apx-which-tangent {level=1 kind=data}
@fig:apx-prob-tangents cho thấy một đường cong và ba đường thẳng đi qua cùng một điểm P. Hãy xét từng đường thẳng. Đường nào là tiếp tuyến tại P? Đường nào bạn sẽ có được từ hai lần đọc trên đường cong, và nó cho độ dốc quá lớn hay quá nhỏ?
:::

::: figure fig:apx-prob-tangents {fig=f1-12-prob-tangents width=0.85}
Cho @exr:apx-which-tangent. Một nồng độ giảm dần, và ba đường thẳng qua điểm P.
:::

::: exercise exr:apx-one-percent {level=1 kind=estimation}
Molybdenum-99 có chu kì bán rã 2,75 ngày. Một bệnh viện nhận được một ít và định tính bằng đường thẳng. @fig:apx-prob-one-percent cho thấy ba ngày đầu. Trước hết hãy đoán từ hình: đến lúc nào thì đường thẳng còn sai dưới 1 phần trăm của giá trị? Sau đó ước lượng bằng giới hạn ở @eq:apx-gap. Vì sao ở đây mắt xét kém đến vậy?
:::

::: figure fig:apx-prob-one-percent {fig=f1-12-prob-one-percent width=0.85}
Cho @exr:apx-one-percent. Phần molybdenum-99 còn lại, và tiếp tuyến ở lúc đầu.
:::

::: exercise exr:apx-draw-terms {level=1 kind=data views=true}
Bắt đầu với 100 nguyên tử phóng xạ. Mỗi số hạng của $1 - kt + \tfrac{1}{2}(kt)^2 - \tfrac{1}{6}(kt)^3$ lấy đi một số nguyên tử hoặc trả lại một số nguyên tử.

1. Lấy $kt = 0{,}5$. Viết bốn số hạng thành số nguyên tử, và vẽ chúng thành những thanh đi xuống rồi đi lên, thanh này nối thanh kia. Vẽ một đường nét đứt ở con số đúng.
2. Bây giờ hãy vẽ chính các nguyên tử, thành 100 vòng tròn nhỏ xếp trong một hình vuông, và gạch bỏ những nguyên tử đã phân rã. *Đường thẳng* gạch bỏ bao nhiêu vòng tròn, và tự nhiên gạch bỏ bao nhiêu?
3. Vẽ các thanh lần nữa với $kt = 1{,}5$. Lúc này đường thẳng nói gì về hình vuông các vòng tròn?
:::

::: exercise exr:apx-i-got-a-ph {level=1 kind=context}
Một học sinh tính pH của hydrofluoric acid 0,0010 mol/L bằng công thức gần đúng và viết 3,08. "Công thức dùng tốt," bạn ấy nói. "Em được một pH hợp lí, và máy không báo lỗi gì." Hãy giải thích trong ba câu xem còn thiếu gì. Chỉ một phép chia nào đã đủ cho thấy điều đó?
:::

## Hai ý cùng lúc

::: exercise exr:apx-base {level=2 kind=computation}
Ammonia là một base yếu. Ion ammonium có $\mathrm{p}K_\mathrm{a} = 9{,}25$, nên $K_\mathrm{b} = 10^{-4{,}75}$ với ammonia. Phương trình cho hydroxide là @eq:apx-quadratic với $K_\mathrm{b}$ thay cho $K_\mathrm{a}$.

1. Với 0,10 và với 0,0010 mol/L, hãy tìm hydroxide bằng công thức gần đúng rồi kiểm tra.
2. Mỗi lần *pH* sai bao nhiêu? Dùng $f/2$ và @ex:apx-percent, không dùng phương trình bậc hai.
3. pH từ công thức gần đúng quá cao hay quá thấp? Với acid thì ngược lại. Vì sao?
:::

::: exercise exr:apx-two-steps {level=2 kind=computation}
Methanoic acid (formic acid) có $\mathrm{p}K_\mathrm{a} = 3{,}74$. Tìm $h$ với 0,010 mol/L bằng công thức gần đúng và hai bước của @eq:apx-steps. Giá trị đúng nằm giữa hai số nào? Trước khi tính, hãy dùng @eq:apx-factor để nói xem sau bước thứ hai còn sai bao nhiêu.
:::

::: exercise exr:apx-small-pressure {level=2 kind=derivation}
Một khối khí đẩy pit-tông chậm rãi ở một nhiệt độ không đổi, và áp suất của nó giảm từ $p$ xuống $p - \Delta p$. Theo @sec:a-small-table, khí thực hiện công $nRT\ln\dfrac{p}{p - \Delta p}$.

1. Chứng tỏ rằng khi áp suất giảm ít, công này khoảng $V\,\Delta p$, với $V$ là thể tích lúc đầu.
2. $V\,\Delta p$ quá cao hay quá thấp? Lệch bao nhiêu phần, tính theo $\Delta p/p$?
3. Một mol khí ở 298,15 K mất 2 phần trăm áp suất, rồi một mol khác mất 20 phần trăm. Tính công chính xác và giá trị gần đúng cho cả hai.
:::

::: exercise exr:apx-four-acids {level=2 kind=data views=true}
@fig:apx-prob-regions có bốn dung dịch acid yếu trên một bản đồ.

1. Đọc $\mathrm{p}K_\mathrm{a}$ và nồng độ của từng dung dịch. Với dung dịch nào công thức gần đúng làm $h$ sai dưới 1 phần trăm, với dung dịch nào dưới 5 phần trăm, và với dung dịch nào hơn thế?
2. Một trong bốn dung dịch hỏng vì lí do khác với các dung dịch kia. Đó là dung dịch nào, và ở đó số hạng nào đã bị bỏ?
3. Vẽ một cốc có 40 hạt acid cho dung dịch B và một cốc cho dung dịch C. Cho thấy bao nhiêu hạt đã phân li.
:::

::: figure fig:apx-prob-regions {fig=f1-12-prob-regions width=0.85}
Cho @exr:apx-four-acids. Bốn dung dịch, A đến D, của bốn acid yếu.
:::

::: exercise exr:apx-spring-from-curve {level=2 kind=data}
@fig:apx-prob-well cho thấy năng lượng của một liên kết ở gần điểm thấp nhất. Đọc năng lượng ở 10 pm bên trái và ở 10 pm bên phải điểm thấp nhất. Với @eq:apx-spring, mỗi số đọc cho một độ cứng $k_\mathrm{s}$, và hai số không khớp nhau. Vì sao trung bình của hai số tốt hơn từng số? Tìm $k_\mathrm{s}$ theo kJ/mol cho mỗi pm² và theo N/m. (Với một phân tử, một kJ/mol cho mỗi pm² là 1661 N/m.)
:::

::: figure fig:apx-prob-well {fig=f1-12-prob-well width=0.85}
Cho @exr:apx-spring-from-curve. Năng lượng của một liên kết bịa ra, vẽ trên giấy kẻ ô theo độ dãn.
:::

::: exercise exr:apx-ten-digits {level=2 kind=data}
Một học sinh thêm một giọt acid vào một dung dịch, và pH đi từ 4,32 xuống 4,30. Bản báo cáo viết: "Oxonium tăng từ $4{,}786300923\times10^{-5}$ lên $5{,}011872336\times10^{-5}$ mol/L. Vậy giọt acid đã thêm vào $2{,}255714130\times10^{-6}$ mol/L." Mỗi pH được đọc trên một màn hình có hai chữ số sau dấu phẩy. Con số cuối đúng đến đâu? Hãy tìm hai lỗi, và viết lại câu ấy cho đúng.
:::

::: exercise exr:apx-four-digits {level=2 kind=computation}
Hydrofluoric acid $1{,}0\times10^{-5}$ mol/L với $K_\mathrm{a} = 6{,}92\times10^{-4}$: bao nhiêu acid chưa phân li? Hãy đóng vai một máy tính bỏ túi có bốn chữ số. Làm tròn kết quả của *mỗi* bước đến bốn chữ số rồi mới tính tiếp.

1. Dùng @eq:apx-bad-form rồi $c - h$.
2. Dùng @eq:apx-good-form rồi $h^2/K_\mathrm{a}$.
3. Giá trị đúng là $1{,}405\times10^{-7}$ mol/L. Mỗi cách cho bao nhiêu chữ số tốt? Cách thứ nhất mất nhiều nhất ở bước nào?
:::

::: exercise exr:apx-one-degree {level=2 kind=context}
Hằng số tốc độ tuân theo $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$ (@sec:the-rules). Lấy một phản ứng có $E_\mathrm{a}$ = 50 kJ/mol.

1. Chứng tỏ rằng khi làm lạnh một lượng nhỏ $\Delta T$, tốc độ nhân với khoảng $1 - \dfrac{E_\mathrm{a}\,\Delta T}{RT^2}$.
2. Ở 24 °C phản ứng chậm hơn ở 25 °C bao nhiêu?
3. Tủ lạnh lạnh hơn trong phòng 20 độ. Bây giờ công thức của câu 1 nói gì? Hãy sửa nó: chỉ dùng tiếp tuyến ở *bên trong* số mũ. So với tỉ số chính xác.
:::

## Những bài dài hơn

::: exercise exr:apx-take-twice {level=3 kind=derivation}
@sec:apx-between nói rằng với $\mathrm{e}^x$ và $x$ dương nhỏ, sai số lớn hơn số hạng đầu tiên còn thiếu một chút, và lấy gấp đôi số hạng ấy thì yên tâm. Hãy chứng tỏ điều đó. Gọi phần thiếu của ba số hạng là $M = \mathrm{e}^x - 1 - x - \tfrac{1}{2}x^2$, và chứng tỏ rằng với $x > 0$ thì
$$ \frac{x^3}{6} \;<\; M \;<\; \frac{x^3}{6}\,\mathrm{e}^x. $$
Theo kết quả này, "lấy gấp đôi số hạng ấy" yên tâm được đến $x$ nào? @fig:apx-prob-twice cho thấy phần thiếu thật ra lớn bao nhiêu. Giới hạn ấy có tốt không?
:::

::: figure fig:apx-prob-twice {fig=f1-12-prob-twice width=0.85}
Cho @exr:apx-take-twice. Phần thiếu của ba số hạng, chia cho số hạng đầu tiên còn thiếu $x^3/6$.
:::

::: exercise exr:apx-best-step {level=3 kind=estimation}
Độ dốc lấy từ hai điểm $x$ và $x + s$ có sai số tương đối khoảng $s/2$, và với 16 chữ số thì bước tốt nhất ở gần $10^{-8}$. Bây giờ hãy lấy mỗi bên một điểm, $x - s$ và $x + s$, rồi chia hiệu hai độ cao cho $2s$. Với $\mathrm{e}^x$ tại $x = 1$, sai số của độ dốc này là 0,00167 của độ dốc khi $s = 0{,}1$, và 0,0000167 khi $s = 0{,}01$.

1. Sai số này giảm theo luỹ thừa nào của $s$? Luỹ thừa ấy từ đâu ra?
2. Vẽ sai số ấy vào @fig:apx-prob-best-step, ở cả hai phía của thung lũng. Lấy $10^{-16}/s$ cho phần do các chữ số gây ra.
3. Đọc trên hình bạn vẽ bước tốt nhất và số chữ số tốt. Sau đó tìm cả hai bằng một phép tính ngắn.
:::

::: figure fig:apx-prob-best-step {fig=f1-12-prob-best-step width=1}
Cho @exr:apx-best-step. Sai số với hai điểm $x$ và $x + s$, tính với 16 chữ số. Khoảng trống ở phần dưới dành cho hình bạn vẽ.
:::

::: exercise exr:apx-one-partner-in-excess {level=3 kind=derivation}
A phản ứng với B, một với một, và tốc độ là $k\,[\ce{A}]\,[\ce{B}]$. Lúc đầu B nhiều gấp $n$ lần A (@fig:apx-prob-excess). Khi ấy nhà hoá học coi $[\ce{B}]$ là không đổi và viết $[\ce{A}] = [\ce{A}]_0\,\mathrm{e}^{-u}$ với $u = k[\ce{B}]_0t$. Cách này tốt đến đâu?

1. Trong suốt phản ứng, $[\ce{B}]$ luôn nằm giữa hai giá trị nào? Vậy phần A đúng nằm giữa hai hàm mũ nào? Tính cả hai với $n = 10$, vào lúc công thức đơn giản nói rằng một nửa A đã hết.
2. Làm tốt hơn. Dùng công thức đơn giản để tìm lượng B đã dùng hết ở mỗi lúc, và đặt nó trở lại vào tốc độ. Chứng tỏ rằng
$$ \ln\frac{[\ce{A}]}{[\ce{A}]_0} \approx -u + \frac{u - 1 + \mathrm{e}^{-u}}{n}. $$
3. $n$ phải lớn bao nhiêu để vào lúc ấy phần A đúng trong vòng 1 phần trăm giá trị của nó?
:::

::: figure fig:apx-prob-excess {fig=f1-12-prob-excess width=1}
Cho @exr:apx-one-partner-in-excess. Trước và sau khi một nửa A đã phản ứng, với lượng bằng nhau và với B nhiều gấp mười lần. Màu nâu đỏ: A. Màu lam xám: B. Chất sản phẩm không được vẽ.
:::

::: exercise exr:apx-when-steps-fail {level=3 kind=derivation}
@fig:apx-prob-steps vẽ các bước của @eq:apx-steps thành một đường gấp khúc giữa hai đường, với một acid đã phân li 50 phần trăm và một acid đã phân li 80 phần trăm.

1. Đi theo đường gấp khúc trong cả hai đồ thị, và nói bằng lời xem một góc của nó nghĩa là gì.
2. Theo @eq:apx-factor, các bước chỉ dừng lại ở đáp số nếu dưới hai phần ba acid đã phân li. Điều này ứng với $c/K_\mathrm{a}$ nào? Và vì sao khi $c$ nhỏ hơn $K_\mathrm{a}$ thì công thức gần đúng còn không khởi đầu được các bước?
3. Xoay phương trình lại: $x_\text{mới} = c - x_\text{cũ}^2/K_\mathrm{a}$. Tìm thừa số nhân sai số của bước này. Với những phần đã phân li nào thì nó dừng lại ở đáp số?
:::

::: figure fig:apx-prob-steps {fig=f1-12-prob-steps width=1}
Cho @exr:apx-when-steps-fail. Màu lục: $\sqrt{K_\mathrm{a}(c - x)}$. Màu xám: chính $x$. Cả hai trục tính theo phần của $c$. Đường gấp khúc bắt đầu ở dấu chấm.
:::
