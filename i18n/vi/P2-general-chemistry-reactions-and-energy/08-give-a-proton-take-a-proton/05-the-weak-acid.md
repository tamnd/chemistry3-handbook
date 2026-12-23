---
title: Acid yếu
source: content/P2-general-chemistry-reactions-and-energy/08-give-a-proton-take-a-proton/05-the-weak-acid.md
source_hash: 70a7efb9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tưởng tượng có người rót một cốc giấm vào chín cốc nước. Với hydrochloric acid, pH sẽ tăng một bậc trên thang, như @sec:pro-factor đã nói. Giấm bắt đầu ở pH 2,42. Nó dừng lại ở đâu?

Nó dừng ở 2,92, chỉ cao hơn nửa bậc. Nước đã làm cho mỗi cốc chỉ còn một phần mười lượng acid, vậy mà oxonium không giảm xuống còn một phần mười. Phải có những ion mới từ đâu đó sinh ra. Mục này tính xem có bao nhiêu ion như thế. Ta đưa vào hai con số, 0,83 cho nồng độ và 4,76 cho $\mathrm{p}K_\mathrm{a}$, và phải thu được pH.

## Bốn ẩn, bốn sự kiện {#sec:pro-four-facts}

Trong cốc có những gì? @fig:pro-weak-acid-bars cho thấy điều đó với một thứ giấm loãng hơn, \qty{0.10}{mol/L}.

::: figure fig:pro-weak-acid-bars {fig=p2-08-weak-acid-bars width=0.9}
Acetic acid 0,10 mol/L, trên một thang chia theo luỹ thừa của mười. Cứ mỗi ion mang một proton đi thì có 75 phân tử còn nguyên. Cũng có vài ion hydroxide, do nước sinh ra, ít hơn các phân tử còn nguyên mười tỉ lần. Được tính trong @ex:pro-ethanoic.
:::

Hãy để nước sang một bên, vì lúc nào nó cũng thừa. Khi đó có bốn nồng độ chưa biết, và bốn sự kiện buộc chúng lại với nhau. Hai sự kiện là hai cân bằng, hai sự kiện kia là hai phép đếm.

::: derivation der:pro-cubic (Phương trình của một acid yếu)
Gọi $c$ là toàn bộ acid đã cho vào và $h$ là $[\ce{H3O+}]$, cả hai chỉ là con số, khi tính bằng mol/L. Dung dịch loãng, nên các hằng số dùng được với chính các nồng độ.

1. *Không acid nào mất đi.* Một phân tử hoặc còn nguyên hoặc đã phân li: $[\ce{HA}] + [\ce{A-}] = c$.
2. *Dung dịch không mang điện.* Cứ một dấu cộng thì có một dấu trừ: $h = [\ce{A-}] + [\ce{OH-}]$.
3. *Acid ở trạng thái cân bằng:* $K_\mathrm{a} = h\,[\ce{A-}]/[\ce{HA}]$.
4. *Nước ở trạng thái cân bằng:* $K_\mathrm{w} = h\,[\ce{OH-}]$.

Thay sự kiện 1 vào sự kiện 3. Ta được $K_\mathrm{a}\,(c - [\ce{A-}]) = h\,[\ce{A-}]$, và do đó
$$ [\ce{A-}] = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}}. $$ {#eq:pro-split}
Sự kiện 4 cho $[\ce{OH-}] = K_\mathrm{w}/h$. Bây giờ sự kiện 2 chỉ còn một ẩn:
$$ h = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$ {#eq:pro-balance}
Nhân với $h\,(h + K_\mathrm{a})$ rồi chuyển hết về một vế:
$$ h^3 + K_\mathrm{a} h^2 - (K_\mathrm{w} + K_\mathrm{a} c)\,h - K_\mathrm{a} K_\mathrm{w} = 0. $$ {#eq:pro-cubic}
:::

## Chỉ có một đáp số {#sec:pro-one-root}

Một phương trình bậc ba có thể có ba nghiệm. Máy đo pH sẽ chỉ nghiệm nào?

Đừng nhìn phương trình bậc ba. Hãy nhìn @eq:pro-balance, nơi nó sinh ra. Vế trái là điện tích dương trong dung dịch. Vế phải là điện tích âm. Bây giờ cho $h$ lớn dần từ chỗ gần như bằng không. Vế trái lớn theo. Ở vế phải, $h$ nằm ở mẫu số của cả hai phân số, nên vế phải giảm. Một cái tăng và một cái giảm thì chỉ có thể bằng nhau một lần, không có lần thứ hai. Và chúng có gặp nhau thật: khi $h$ rất nhỏ thì bên âm lớn hơn, khi $h$ rất lớn thì bên dương lớn hơn.

Vậy có đúng một đáp số dương, với mọi acid yếu và mọi nồng độ. Các nghiệm khác của phương trình bậc ba là số âm, mà không có nồng độ nào âm. @fig:pro-cubic-root vẽ hai vế.

::: figure fig:pro-cubic-root {fig=p2-08-cubic-root width=1 interactive=cubic-root}
Hai vế của cân bằng điện tích theo pH. Điện tích dương giảm, điện tích âm tăng, và chúng cắt nhau một lần. (a) Giấm. (b) Một acid loãng đến mức phần lớn đã phân li. Đoạn nằm ngang trong mỗi đường màu xanh lam là lúc toàn bộ acid đã phân li. Ở đầu bên phải của (b), hydroxide của nước chiếm ưu thế.
:::

::: lean der:pro-cubic
**Máy tính đã kiểm tra điều này.** Lấy $K_\mathrm{a}$ và $K_\mathrm{w}$ bất kì lớn hơn không, và một nồng độ $c$ bất kì của acid. Lean đã kiểm tra rằng phương trình bậc ba có đúng một nghiệm dương, và rằng một số dương $h$ là nghiệm của nó khi và chỉ khi $h$ thoả mãn cả bốn sự kiện. Lean cũng kiểm tra hai giới hạn của @der:pro-short-formula ở phía dưới. Bản thân bốn sự kiện thì được đưa vào nguyên như thế. Việc các hằng số dùng được với chính các nồng độ chỉ đúng trong một dung dịch loãng.
:::

Hình này cũng là một cách tính. Hãy đoán một pH rồi so sánh hai vế. Bên âm lớn hơn? Vậy pH thấp hơn số bạn đoán. Bên dương lớn hơn? Vậy pH cao hơn. Với giấm, hãy bắt đầu từ cả khoảng từ 0 đến 7 và mỗi lần chia đôi:

| Thử pH | dương, mol/L | âm, mol/L | vậy pH |
| --- | --- | --- | --- |
| 3,50 | 0,00032 | 0,043 | thấp hơn |
| 1,75 | 0,018 | 0,00081 | cao hơn |
| 2,63 | 0,0023 | 0,0061 | thấp hơn |
| 2,19 | 0,0065 | 0,0022 | cao hơn |
| 2,41 | 0,0039 | 0,0037 | cao hơn |

Năm lần đoán, và bạn biết pH đến một phần mười. Mỗi lần đoán nữa lại thu hẹp khoảng còn chưa chắc xuống một nửa. Cách giải này không ngại gì nếu trong cốc có ba acid, hay có một acid và một base. Cân bằng điện tích vẫn có hai vế và một chỗ cắt nhau.

## Tính tay {#sec:pro-by-hand}

Với giấy và máy tính bỏ túi, bạn tránh được phương trình bậc ba. Trong giấm, hydroxide chưa bằng một phần tỉ của điện tích dương. Bỏ nó đi, thì @eq:pro-balance trở thành $h\,(h + K_\mathrm{a}) = K_\mathrm{a} c$. Đây là một phương trình bậc hai.

::: example ex:pro-ethanoic (pH của giấm)
Lấy $c = 0{,}83$ và $K_\mathrm{a} = 1{,}74\times10^{-5}$. Nghiệm dương của $h^2 + K_\mathrm{a} h - K_\mathrm{a} c = 0$ là
$$ h = \frac{-K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}{2} = \frac{-\qty{1.74e-5}{} + \sqrt{\qty{5.78e-5}{}}}{2} = \qty{3.79e-3}{}. $$
pH là 2,42, đúng con số mà giấy pH chỉ. Phần đã phân li là $3{,}79\times10^{-3}/0{,}83 = 0{,}0046$, tức là 0,46 phần trăm. Bỏ hydroxide đi có đúng không? Nó bằng $K_\mathrm{w}/h = 2{,}6\times10^{-12}$, nhỏ hơn $h$ một tỉ lần. Đúng.

Làm như thế với các nồng độ khác thì được bảng này, và @fig:pro-split-in-a-thousand vẽ cột cuối của nó.

| $c$, mol/L | $h$, mol/L | pH | đã phân li |
| --- | --- | --- | --- |
| 0,83 | 0,00379 | 2,42 | 0,46 % |
| 0,10 | 0,00131 | 2,88 | 1,3 % |
| 0,0010 | 0,000123 | 3,91 | 12 % |
:::

::: figure fig:pro-split-in-a-thousand {fig=p2-08-split-in-a-thousand width=1}
Một nghìn phân tử acetic acid ở mỗi nồng độ trong ba nồng độ. Các phân tử được tô màu là đã phân li. Phân tử nào được tô là do ngẫu nhiên, với một số khởi tạo cố định, còn trong một dung dịch thật thì điều đó thay đổi không ngừng.
:::

## Công thức gần đúng, và khi nào nó sai {#sec:pro-short}

Phần lớn những người làm nghề này viết một thứ ngắn hơn. Nếu trong một trăm phân tử chỉ có một phân tử đã phân li thì số còn nguyên vẫn xấp xỉ $c$. Thay $[\ce{HA}]$ bằng $c$, và phương trình bậc hai biến mất:
$$ h \approx \sqrt{K_\mathrm{a}\,c}, \qquad \mathrm{pH} \approx \tfrac{1}{2}\,(\mathrm{p}K_\mathrm{a} - \log_{10} c). $$ {#eq:pro-short}
Với giấm, bạn tính nhẩm được: $\tfrac{1}{2}(4{,}76 + 0{,}08) = 2{,}42$. Nhưng "xấp xỉ" không phải là một lời hứa. Nó có thể sai đến đâu?

::: derivation der:pro-short-formula (Sai số của công thức gần đúng)
Bỏ hydroxide đi, và gọi $s = \sqrt{K_\mathrm{a} c}$ là đáp số gần đúng. Đáp số đúng là $h = \sqrt{s^2 + K_\mathrm{a}^2/4} - K_\mathrm{a}/2$. Phương trình bậc hai cho $s^2 = h\,(h + K_\mathrm{a})$, nên
$$ \frac{s^2}{h} = h + K_\mathrm{a} = \sqrt{s^2 + \frac{K_\mathrm{a}^2}{4}} + \frac{K_\mathrm{a}}{2}. $$
Chia cho $s$ và dùng tên gọi ngắn $\varepsilon = K_\mathrm{a}/(2s) = \tfrac{1}{2}\sqrt{K_\mathrm{a}/c}$:
$$ \frac{s}{h} = \sqrt{1 + \varepsilon^2} + \varepsilon. $$
Căn này ít nhất bằng 1. Nó nhiều nhất bằng $1 + \varepsilon^2/2$, vì bình phương của số này là $1 + \varepsilon^2 + \varepsilon^4/4$, lớn hơn $1 + \varepsilon^2$ một chút. Vậy sai số tương đối của công thức gần đúng nằm giữa hai giới hạn:
$$ \varepsilon \;\le\; \frac{s - h}{h} \;\le\; \varepsilon + \frac{\varepsilon^2}{2}, \qquad \varepsilon = \frac{1}{2}\sqrt{\frac{K_\mathrm{a}}{c}}. $$ {#eq:pro-short-bound}
:::

Đáp số gần đúng của $h$ bao giờ cũng quá cao. Điều quyết định là $c$ lớn đến đâu so với $K_\mathrm{a}$. Với $c = 100\,K_\mathrm{a}$, giới hạn là $\varepsilon = 0{,}05$, và sai số khoảng 5 phần trăm. @fig:pro-short-formula-error vẽ cả đường cong.

::: figure fig:pro-short-formula-error {fig=p2-08-short-formula-error width=0.85}
Công thức gần đúng cho kết quả quá cao bao nhiêu, với acetic acid. Tính từ @eq:pro-cubic.
:::

::: example ex:pro-short-fails (Nơi công thức gần đúng không dùng được)
Với acetic acid \qty{0.0010}{mol/L}, công thức gần đúng cho $h = \sqrt{1{,}74\times10^{-5} \times 0{,}0010} = 1{,}32\times10^{-4}$ và pH 3,88. Phương trình bậc hai cho $1{,}23\times10^{-4}$ và pH 3,91. Ở đây $c$ chỉ gấp 58 lần $K_\mathrm{a}$. Giới hạn cho
$$ \varepsilon = \frac{1}{2}\sqrt{\frac{\qty{1.74e-5}{}}{\qty{0.0010}{}}} = \qty{0.066}{}, $$
và sai số là 7 phần trăm.
:::

Lệch 0,03 ở pH có phải là thất bại không? Với giấy pH thì chẳng là gì. Với một máy đo pH tốt thì thấy rõ. Còn nếu bạn muốn biết số ion hay phần đã phân li thì 7 phần trăm vẫn là 7 phần trăm. Một công thức chỉ tốt hay xấu cho một mục đích, vậy hãy nói mục đích trước.

Còn một cách sai thứ hai mà giới hạn ấy không tính đến. Hãy xuống đến $10^{-7}$ mol/L, và một phần lớn oxonium là do nước sinh ra. Khi đó cả phương trình bậc hai cũng sai, và bạn cần @eq:pro-cubic.

Và bản thân phương trình bậc ba cũng có một giới hạn. Nó dùng các hằng số nguyên như trong bảng, và điều đó đúng khi có ít ion. Hoà tan \qty{0.025}{mol} $\ce{KH2PO4}$ và cũng chừng ấy $\ce{Na2HPO4}$ trong một lít. Acid $\ce{H2PO4-}$ và base của nó nhiều bằng nhau, nên sự kiện 3 cho $h = K_\mathrm{a}$, và pH bằng $\mathrm{p}K_\mathrm{a}$ của nó, 7,21. Cục Tiêu chuẩn Quốc gia Mỹ đo được 6,86 [@bates1945, Table 8]. Không có phép tính nào sai. Trong cốc này, mỗi ion sống giữa một đám đông ion trái dấu, và điều đó làm cân bằng xê dịch. Trong giấm thì ít ion, và pH vẫn đúng đến một phần trăm. Khi một dung dịch đầy muối, đừng tin chữ số thập phân thứ hai nhiều như thế.

## Thêm nước, phân li thêm {#sec:pro-more-water}

Trở lại với mười cái cốc. Hãy nhìn cột cuối của bảng trong @ex:pro-ethanoic. Bạn thêm càng nhiều nước thì phần phân li càng lớn. @fig:pro-split-against-dilution theo dõi nó xuống đến một phần triệu mol trong mỗi lít.

::: figure fig:pro-split-against-dilution {fig=p2-08-split-against-dilution width=0.85}
Phần acetic acid đã phân li, tính từ @eq:pro-cubic. Nồng độ giảm dần về bên phải.
:::

Vì sao? Muốn phân li, một phân tử chỉ cần nước ở quanh mình. Muốn trở lại nguyên vẹn, một ion acetate phải *gặp* một ion oxonium. Thêm chín cốc nước vào một cốc, thì mỗi ion gặp ion trái dấu thưa đi mười lần. Sự phân li vẫn tiếp diễn như trước. Vì vậy phần phân li lớn dần, cho đến khi số ion gặp nhau bằng số phân tử tách ra. Thương số phản ứng của Chương 5 nói điều đó trong một dòng: ngay sau khi pha loãng, $Q_\mathrm{r}$ bằng một phần mười $K_\mathrm{a}$, và phản ứng diễn ra theo chiều thuận.

Nửa bậc kia từ đây mà ra. Acid loãng đi mười lần, nhưng phần phân li lớn lên, khoảng $\sqrt{10}$ lần. Oxonium chỉ giảm $\sqrt{10} = 3{,}2$ lần, và $\log_{10}\sqrt{10}$ bằng một nửa. @eq:pro-short cũng có số một nửa ấy đứng trước $\log_{10} c$.

@fig:pro-ph-against-log-c có một điều bất ngờ nho nhỏ. Ở gần $10^{-6}$ mol/L, acid yếu đi dọc theo đường của một acid mạnh. Ở đó $c$ nhỏ hơn $K_\mathrm{a}$ rất nhiều, và cứ 100 phân tử thì 95 đã phân li. Nó đã trở thành acid mạnh chưa? Chưa. $K_\mathrm{a}$ không nhúc nhích. Nhưng lúc này câu "tất cả đã phân li" hợp với nó, và hợp là nhờ nước. Acid mạnh là acid phân li hết ngay cả trong một dung dịch đặc.

::: figure fig:pro-ph-against-log-c {fig=p2-08-ph-against-log-c width=0.85}
Acetic acid, từ giấm chưa pha đến nước sạch. Đường cong lần lượt đi theo ba đường thẳng. Công thức gần đúng tăng nửa bậc cho mỗi lần loãng đi mười lần. Acid mạnh tăng trọn một bậc. Nước nguyên chất không tăng chút nào.
:::

## Với base cũng vậy {#sec:pro-weak-base}

Với một base yếu, bạn không phải làm gì mới. Hãy soi gương: ẩn là hydroxide, và $K_\mathrm{b}$ đứng ở chỗ của $K_\mathrm{a}$.

::: example ex:pro-ammonia (Ammonia trong nước)
pH của ammonia \qty{0.10}{mol/L} là bao nhiêu? Từ @sec:pro-bases ta có $\mathrm{p}K_\mathrm{b} = 14{,}00 - 9{,}25 = 4{,}75$ và $K_\mathrm{b} = 1{,}78\times10^{-5}$. Với $x = [\ce{OH-}]$, cân bằng là $x^2 + K_\mathrm{b}x - K_\mathrm{b}c = 0$, và
$$ x = \frac{-\qty{1.78e-5}{} + \sqrt{(\qty{1.78e-5}{})^2 + 4 \times \qty{1.78e-5}{} \times \qty{0.10}{}}}{2} = \qty{1.33e-3}{}. $$
pOH là 2,88 và pH là $14{,}00 - 2{,}88 = 11{,}12$. Bạn đã gặp số 2,88 ở đâu chưa? Đó là pH của acetic acid cùng nồng độ (@fig:pro-ammonia-mirror). Hai hằng số gần như là một con số. Đây là một sự tình cờ, và trong chương sau nó rất tiện.
:::

::: figure fig:pro-ammonia-mirror {fig=p2-08-ammonia-mirror width=1}
Acetic acid và ammonia, cùng 0,10 mol/L. Chúng đứng cách 7 một khoảng như nhau, mỗi chất một bên.
:::

::: simulation sim:pro-ph-solver (Một hỗn hợp bất kì gồm acid và base) {sim=ph-solver}
Bạn cho chương trình biết bạn bỏ gì vào nước, và nó tìm pH từ các cân bằng của mục này, không bỏ qua thứ gì. Mỗi họ được khai bằng tên, nồng độ, điện tích của dạng còn đủ proton, và $\mathrm{p}K_\mathrm{a}$. Với giấm, đó là `-acid ethanoic:0.83:0:4.76`.

- Hãy xuống đến $10^{-7}$ mol/L với `-acid ethanoic:1e-7:0:4.76`. Công thức gần đúng cho bao nhiêu, và chương trình cho bao nhiêu? Phần oxonium còn lại từ đâu ra?
- Hãy để chương trình trộn ammonia với acetic acid, hai chất nhiều bằng nhau, bằng `-acid ethanoic:0.10:0:4.76 -acid ammonia:0.10:1:9.25`. Hãy đoán pH trước khi xem. Bao nhiêu acid còn nguyên?
- Lấy cốc phosphate ở trên, với `-acid phosphate:0.050:0:2.15,7.198,12.34 -strong 0.075`. Số cuối là điện tích của các ion potassium và sodium. Rồi thêm `-activity`, là phần tính đến đám đông ion. Trong hai kết quả, cái nào gần với 6,86 đo được hơn?
:::

::: check chk:the-weak-acid
1. pH của một acid yếu 0,10 mol/L là 3,0. Phần đã phân li lớn chừng nào, và $K_\mathrm{a}$ khoảng bao nhiêu?
2. Bạn pha loãng giấm 100 lần. pH tăng khoảng bao nhiêu? Còn với hydrochloric acid?
3. Một người bạn giải phương trình bậc ba và tìm được ba số, $1{,}31\times10^{-3}$; $-1{,}0\times10^{-13}$ và $-1{,}33\times10^{-3}$. Đáp số là số nào, và làm sao bạn biết?
4. Với chất nào trong hai chất này thì công thức gần đúng dùng được trong phạm vi 5 phần trăm: hydrogen fluoride ($\mathrm{p}K_\mathrm{a}$ 3,16) hay ion ammonium ($\mathrm{p}K_\mathrm{a}$ 9,25), mỗi chất 0,010 mol/L?
:::

Tất cả những điều này đều từ một con số cho mỗi acid mà ra, 4,76 hay 9,25. Bản thân con số thì lấy từ bảng. Nhưng hãy nhìn phân tử acetic acid. Nó có bốn nguyên tử hydrogen, và trong nước ba nguyên tử ở lại mãi mãi. Vì sao nguyên tử này lại ra đi?
