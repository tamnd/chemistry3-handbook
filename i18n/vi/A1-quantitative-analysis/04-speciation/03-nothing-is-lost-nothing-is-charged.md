---
title: Không gì mất đi, không gì tích điện
source: content/A1-quantitative-analysis/04-speciation/03-nothing-is-lost-nothing-is-charged.md
source_hash: 7de7b339
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một lít nước, trong một cái bình để hở, có 9,6 g citric acid và 1,7 g baking soda. Đó là 0,050 mol acid và 0,020 mol soda. Lúc đầu nó sủi bọt, và bây giờ nó đã yên. Trong bình có gì?

Hãy viết ra mọi hạt mà bạn nghĩ tới: $\ce{H2O}$, $\ce{H3O+}$, $\ce{OH-}$, $\ce{Na+}$, bốn dạng của citric acid, và $\ce{CO2}$, $\ce{HCO3-}$ cùng $\ce{CO3^2-}$ từ soda. Như vậy là mười một. Nước thì lúc nào cũng có nhiều, và sodium có đúng bằng số bạn đã cho vào, nhưng chín nồng độ thì chưa biết. Dù vậy bạn biết cái gì đã được cho vào. Và bạn biết rằng cái bình không làm bạn bị điện giật khi bạn nhấc nó lên. Hai câu này làm được nhiều hơn vẻ ngoài của chúng. Một người ghi sổ sẽ mở hai cuốn sổ với chúng (@fig:spc-two-accounts).

::: figure fig:spc-two-accounts {fig=a1-04-two-accounts width=1}
Hai cuốn sổ cho một cái bình. Cuốn bên trái hỏi vật chất đã đi đâu, cuốn bên phải hỏi cộng và trừ có bằng nhau không. Cả hai đều phải khớp.
:::

## Cuốn sổ vật chất {#sec:spc-mass}

Cuốn sổ thứ nhất nói về các nguyên tử. Dù citric acid làm gì trong nước, mỗi phân tử vẫn ở đó, trong một của bốn dạng của nó:
$$ [\mathrm{H_3Cit}] + [\mathrm{H_2Cit^-}] + [\mathrm{HCit^{2-}}] + [\mathrm{Cit^{3-}}] = \qty{0.050}{} . $$ {#eq:spc-mass-citric}
Sodium chỉ có một dạng, nên dòng của nó ngắn: $[\ce{Na+}] = 0{,}020$. Một dòng kiểu này gọi là *cân bằng vật chất* (tiếng Anh nói "cân bằng khối lượng"), tuy nó đếm số mol.

Còn carbon của soda? Bạn muốn viết $[\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}] = 0{,}020$. Nhưng bạn đã nghe nó sủi bọt. Một phần $\ce{CO2}$ bây giờ đã ở trong căn bếp, và không ai cân nó. Một cuốn sổ chỉ khớp nếu bạn biết mọi cánh cửa. Ở dòng này có một cửa sổ đang mở, và điều thật thà là nói rằng bạn không biết tổng. Lát nữa ta sẽ thấy ở đây điều đó không gây hại gì.

Vì vậy, trước khi viết một cân bằng vật chất, hãy hỏi ba câu. Cái gì đã được cho vào? Nó có thể rời đi không, thành khí, thành chất rắn dưới đáy, hay sang một lớp khác? Và nó có thể ở những dạng nào? Lỗi gần như luôn nằm trong câu trả lời thứ ba. Một dạng mà bạn quên không vì thế mà bằng không.

## Cuốn sổ điện tích {#sec:spc-charge}

Cuốn sổ thứ hai không cần danh sách những thứ đã cho vào. Nó chỉ cần nhìn điện tích của mỗi hạt.

::: law law:spc-charge-balance (Cân bằng điện tích) {evidence=xp:spc-water-analysis lean="none: một định luật rút từ thực nghiệm; bằng chứng là thí nghiệm"}
Trong một dung dịch, số điện tích dương và số điện tích âm bằng nhau. Hãy nhân nồng độ của mỗi ion với số điện tích của nó, rồi cộng lại:
$$ \sum_{\text{ion dương}} z\,[\text{ion}] = \sum_{\text{ion âm}} \lvert z\rvert\,[\text{ion}] . $$ {#eq:spc-charge-balance}
:::

Với nước chanh có soda, nó là
$$ [\ce{Na+}] + [\ce{H3O+}] = [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] + [\ce{HCO3-}] + 2\,[\ce{CO3^2-}] + [\ce{OH-}] . $$ {#eq:spc-charge-lemonade}

Hãy tìm những hạt vắng mặt. $\mathrm{H_3Cit}$, $\ce{CO2}$ và $\ce{H2O}$ không mang điện, nên cuốn sổ này không biết đến chúng. Vì thế cửa sổ mở không gây hại gì. Ở pH của nước chanh, gần như toàn bộ carbonate là $\ce{CO2}$, và một phân tử không mang điện ở lại hay đi thì cân bằng điện tích vẫn thế.

Các hệ số 2 và 3 là chỗ người ta hay trượt chân. Vì sao $\mathrm{HCit^{2-}}$ ở đây được đếm hai lần, còn trong cuốn sổ vật chất chỉ một lần? Vì hai câu hỏi khác nhau. "Có bao nhiêu phân tử?" Một. "Có bao nhiêu điện tích?" Hai (@fig:spc-counts-double).

::: figure fig:spc-counts-double {fig=a1-04-what-counts-double width=1}
Một hạt, hai câu hỏi. Vẫn năm ion ấy được đếm là năm trong cuốn sổ vật chất và là chín trong cuốn sổ điện tích.
:::

@fig:spc-lemonade-soda là một mẩu nhỏ của cái bình. Hãy đếm các điện tích trước khi đọc lời chú thích.

::: figure fig:spc-lemonade-soda {fig=a1-04-lemonade-with-soda width=1}
Một mẩu của nước chanh có soda, không vẽ nước. Có 60 ion sodium và 3 ion oxonium, vậy là 63 điện tích dương. Trong 150 hạt của citric acid, 88 hạt còn nguyên, 61 đã mất một proton và một hạt đã mất hai. Như vậy là 61 + 2 = 63 điện tích âm.
:::

## Bằng nhau đến mức nào? {#sec:spc-how-equal}

Cân bằng ấy có phải chỉ đúng phỏng chừng? Giả sử một lít dung dịch có thừa điện tích dương một phần triệu của một milimol. Đó là $10^{-9}$ mol, ít hơn rất nhiều so với mức mà cái cân hay cái burette nào nhận ra. Hãy coi lít ấy là một quả cầu bán kính 6,2 cm. Điện tích là $10^{-9} \times 96\,485 = 9{,}6 \times 10^{-5}$ coulomb, và một quả cầu cỡ này với điện tích ấy có điện thế 14 triệu vôn so với mặt đất. Sét sẽ đánh từ cái cốc của bạn xuống bàn.

::: derivation der:spc-fourteen-million (Điện thế của một nanomol thừa) {lean="none: một ước lượng trên giấy"}
Một quả cầu bán kính $r$ mang điện tích $Q$ có điện thế $U = Q/(4\pi\varepsilon_0 r)$. Một lít là $10^{-3}$ m³, nên $r = (3 \times 10^{-3}/4\pi)^{1/3} = 0{,}062$ m. Với $1/(4\pi\varepsilon_0) = 8{,}99 \times 10^{9}$ V m/C,
$$ U = \frac{\qty{8.99}{} \times 10^{9} \times \qty{9.65}{} \times 10^{-5}}{\qty{0.062}{}} = \qty{1.4}{} \times 10^{7}\ \text{V}. $$ {#eq:spc-volts}
:::

Vậy cộng và trừ trong một cái cốc bằng nhau đến nhiều chữ số hơn số chữ số mà ta sẽ có lúc viết ra. Đây là phương trình chính xác nhất trong chương. Các hằng số có độ không đảm bảo, khối lượng đã cân cũng có, còn cân bằng điện tích thì gần như không.

Nó cũng là một phép kiểm tra tốt. Nếu ai đó đo mọi ion của một thứ nước, hai tổng phải bằng nhau. Nếu không bằng thì không phải lỗi của nước. Có một con số sai, hoặc có một ion bị quên.

::: experiment xp:spc-water-analysis (Ba thứ nước và hai tổng của chúng)
Cục Khảo sát Địa chất Hoa Kỳ phân tích nước sông, nước giếng và nước suối, và John Hem đã gom nhiều bản báo cáo ấy vào một cuốn sách [@hem1985, Tables 17 and 18]. Chúng tôi lấy ba trong số đó và cộng các điện tích. Đơn vị là milimol điện tích trong một lít.

| Nước | Dương, chỉ tính kim loại | Âm, không tính hydroxide | $\ce{H+}$ hoặc $\ce{OH-}$ | Hai tổng |
| --- | --- | --- | --- | --- |
| Sông Salt, Arizona, trung bình của một năm | 10,22 | 10,18 | không ghi | 10,22 và 10,18 |
| Suối Lemonade, New Mexico, pH 1,9 | 21,94 | 32,85 | 12,6 dương | 34,54 và 32,85 |
| một con suối ở núi Red, California, pH 11,78 | 4,20 | 0,93 | 3,10 âm | 4,20 và 4,03 |

Nước sông khớp đến nửa phần trăm, với chín ion khác nhau trong các tổng. Hai con suối có vẻ như phá luật, cho đến khi bạn đưa vào cái ion do chính nước tạo ra. Khi đó suối thứ nhất khớp đến 5 phần trăm và suối thứ hai đến 4 phần trăm (@fig:spc-three-waters).
:::

::: figure fig:spc-three-waters {fig=a1-04-three-waters width=1}
Hai tổng của ba thứ nước, theo các bản phân tích trong [@hem1985]. Ở hai con suối, sổ chỉ khớp khi có $\ce{H+}$ hoặc $\ce{OH-}$ (phần kẻ sọc).
:::

Nó phải khớp đến đâu? Hem đưa ra một quy tắc cho nước thường có 250 đến 1000 mg chất hoà tan trong một lít. Nếu việc phân tích làm cẩn thận thì hai tổng khác nhau không quá 1 hay 2 phần trăm tổng chung của chúng [@hem1985, p. 164]. Ở suối Lemonade chúng khác nhau 1,69, tức là 2,5 phần trăm của tổng chung 67,4. Hem chia cho tổng của cả hai bên, nên số phần trăm của ông bằng khoảng một nửa số 5 phần trăm ở trên.

Ở suối Lemonade cái gì có thể sai? Con số yếu là số 12,6. Không ai đo lượng này. Nó được tính từ pH, và một pH 1,9 có thể là bất cứ giá trị nào từ 1,85 đến 1,95. Đó là một khoảng từ 14,1 đến 11,2 mmol/L, và nó rộng hơn khoảng hụt. Trong báo cáo cũng thiếu một dạng. Hem ghi rằng một phần đáng kể độ acid của thứ nước này nằm trong $\ce{HSO4-}$ [@hem1985, p. 110], là ion có một điện tích chứ không phải hai. Nếu bạn tính nó vào thì bên âm nhỏ đi và khoảng hụt rộng ra. Vậy cân bằng điện tích chỉ vào pH, không chỉ vào sulfate.

Đó là điều cân bằng điện tích làm được cho bạn. Nó tìm ra những lỗi lỡ tay, nó cho thấy con số nào yếu hơn vẻ ngoài của mình, và nó hỏi về những dạng không có trong danh sách. Khi hai tổng khớp nhau đến chữ số cuối cùng thì bạn cũng hãy cẩn thận. Nhiều bản báo cáo cũ không hề đo sodium. Người ta lấy phần còn thiếu trong tổng và gọi nó là sodium.

## Nước cũng cho {#sec:spc-water-gives}

Trong @eq:spc-charge-lemonade có $[\ce{OH-}]$, tuy không ai cho hydroxide vào nước chanh. Nó đến từ nước, và nó bị buộc vào $h$ qua $K_\mathrm{w}$:
$$ [\ce{OH-}] = \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-hydroxide}
Ở pH 3 nó là $10^{-11}$, và bạn không mất gì nếu quên nó. Nhưng đó là một thói quen xấu. Trong một dung dịch loãng, và trong mọi dung dịch ở gần pH 7 trở lên, chính các ion của nước quyết định kết quả (@fig:spc-water-gives). Lần nào cũng hãy viết số hạng ấy ra, và chỉ bỏ nó khi bạn thấy nó nhỏ.

::: figure fig:spc-water-gives {fig=a1-04-water-gives-too width=1}
Ai đã tạo ra các điện tích? Bên trái, acetic acid 0,1 mol/L: gần như mỗi ion oxonium có một ion acetate làm bạn. Bên phải, cùng acid ấy với $10^{-7}$ mol/L: cứ mười ion oxonium thì khoảng bốn ion có một hydroxide làm bạn, và nó đến từ nước.
:::

## Kéo pH cho đến khi sổ khớp {#sec:spc-close}

Bây giờ hai cuốn sổ có thể làm việc cùng nhau. Các tỉ phần của @sec:spc-four-curves biến mỗi dạng thành $\alpha_i\,c_\mathrm{T}$, nên điện tích âm của citric acid là
$$ [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] = (\alpha_1 + 2\alpha_2 + 3\alpha_3)\,c_\mathrm{T} = \bar{z}\,c_\mathrm{T} . $$ {#eq:spc-charge-of-acid}
Lại là điện tích trung bình. Với mỗi pH bạn đoán, bạn tính được cả hai bên của cân bằng. Ba lần đoán cho nước chanh có soda nằm trong @fig:spc-charge-bars và trong bảng, và ở @fig:spc-bars-match bạn có thể tự đoán.

| pH đoán | dương: $[\ce{Na+}] + h$ | $\bar{z}$ | âm: $\bar{z}\,c_\mathrm{T}$ | sai ở đâu |
| --- | --- | --- | --- | --- |
| 2,50 | 0,0232 | 0,193 | 0,0096 | thiếu điện tích âm, pH cao hơn |
| 2,97 | 0,0211 | 0,421 | 0,0210 | sổ khớp |
| 3,50 | 0,0203 | 0,750 | 0,0375 | thừa điện tích âm, pH thấp hơn |

::: figure fig:spc-charge-bars {fig=a1-04-charge-bars width=1}
Hai tổng ở ba lần đoán pH, tính bằng mol/L. Chỉ một lần đoán làm sổ khớp.
:::

::: figure fig:spc-bars-match {fig=a1-04-bars-must-match interactive=bars-must-match width=1}
Bạn hãy tự làm cho sổ khớp. Trên giấy bạn thấy cái cốc với 0; 0,020 và 0,100 mol/L sodium, mỗi cốc ở pH của nó. Trong bản web bạn chọn acid và lượng sodium, rồi kéo pH cho đến khi hai cột cao bằng nhau.
:::

Một nhúm soda đã đưa pH từ 2,24 lên 2,97. Không ai nhìn vào một phản ứng, và không ai hỏi proton nào đã sang hydrogencarbonate nào. Ta chỉ hỏi cái gì mang điện.

## Đếm proton từ một vạch xuất phát {#sec:spc-proton-balance}

Có một cuốn sổ ngắn hơn cho những ai thích đường tắt. Nó chỉ đếm proton. Hãy chọn một vạch xuất phát: những hạt mà bạn đã cho vào nước, và nước. Khi đó mỗi proton mà ai đó đã nhận phải là do một ai khác đã cho.

::: definition def:spc-proton-balance (Cân bằng proton) {lean="none: một định nghĩa, không có gì phải chứng minh"}
Một **cân bằng proton** đặt hai con số bằng nhau, cả hai đều đếm từ những hạt đã cho vào và từ nước: số proton đã được nhận, và số proton đã được cho đi. Một hạt đã cho hai proton thì được đếm hai lần.
:::

Citric acid đi vào nước. Vạch xuất phát là $\mathrm{H_3Cit}$ và $\ce{H2O}$. Chỉ nước nhận được một proton, và nó thành $\ce{H3O+}$. Người cho proton là acid, một, hai hoặc ba lần, và nước đã thành $\ce{OH-}$:
$$ [\ce{H3O+}] = [\mathrm{H_2Cit^-}] + 2\,[\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] + [\ce{OH-}] . $$ {#eq:spc-proton-citric}
Đó là cân bằng điện tích khi không có sodium. Với một muối, nó tiết kiệm được nhiều hơn.

::: example ex:spc-soda-alone (Baking soda trong nước)
Baking soda được hoà tan trong nước, và không có gì thoát ra. Vạch xuất phát là $\ce{HCO3-}$ và $\ce{H2O}$. Một $\ce{HCO3-}$ nhận thêm một proton thì thành $\ce{CO2}$ và nước. Một ion cho proton của mình đi thì thành $\ce{CO3^2-}$. Vậy
$$ [\ce{H3O+}] + [\ce{CO2}] = [\ce{CO3^2-}] + [\ce{OH-}] . $$
Sodium không có mặt ở đó, và hydrogencarbonate cũng không, tuy nó nhiều hơn mọi thứ khác.

Bạn được cùng dòng ấy từ hai cuốn sổ. Cân bằng điện tích là $[\ce{Na+}] + [\ce{H3O+}] = [\ce{HCO3-}] + 2\,[\ce{CO3^2-}] + [\ce{OH-}]$, và cân bằng vật chất là $[\ce{Na+}] = [\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}]$. Đặt dòng thứ hai vào dòng thứ nhất, và $[\ce{HCO3-}]$ triệt tiêu.
:::

Cân bằng proton cho thấy ngay một dung dịch của dạng ở giữa làm gì. Một ít ion nhận proton và một số ion gần bằng thế cho proton, nên pH nằm chừng giữa hai hằng số, ở đây là gần $(6{,}35 + 10{,}33)/2 = 8{,}34$. Nếu có lúc bạn nghi ngờ một cân bằng proton, hãy viết hai cuốn sổ ra rồi trừ. Chúng dài hơn, và khó mắc lỗi trong đó hơn.

::: check chk:spc-find-the-fault
1. @fig:spc-check-fault có bốn cân bằng điện tích. Mỗi cái sai ở một chỗ. Hãy tìm bốn lỗi ấy.
2. Một dung dịch có 0,10 mol/L sodium chloride và 0,050 mol/L calcium chloride, $\ce{CaCl2}$. Hãy viết cân bằng vật chất cho chloride và cân bằng điện tích, rồi kiểm tra bằng số xem chúng có hợp nhau không.
3. Sodium acetate được hoà tan trong nước. Vạch xuất phát là gì, và cân bằng proton là gì?
:::

::: figure fig:spc-check-fault {fig=a1-04-check-find-the-fault width=1}
Cho phần tự kiểm tra. Bốn dung dịch, và mỗi dung dịch một cân bằng điện tích, viết trong lúc vội.
:::

Bạn đã làm cho sổ của nước chanh khớp sau ba lần đoán, và một lần tình cờ lại đúng. Làm sao tìm được số đoán đúng cho một cái cốc bạn chưa từng thấy? Và làm sao bạn biết là không có số đúng thứ hai?
