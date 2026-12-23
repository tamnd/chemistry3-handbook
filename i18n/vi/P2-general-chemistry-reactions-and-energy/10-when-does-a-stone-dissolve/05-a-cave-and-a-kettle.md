---
title: Một hang động và một ấm nước
source: content/P2-general-chemistry-reactions-and-energy/10-when-does-a-stone-dissolve/05-a-cave-and-a-kettle.md
source_hash: 469dcd50
translator: agent:vi-2026-12
reviewed_by: ""
---

Mưa sạch có pH 5,6, và Chương 8 đã cho biết vì sao: trong nước mưa có một ít carbon dioxide của không khí. Đó là một acid loãng. Với số proton ấy, một lít nước mưa lấy được khoảng một phần mười miligam đá vôi. Vậy mà nước đã khoét trong núi những cái hang chứa vừa cả một nhà thờ. Bao nhiêu acid đó ở đâu ra?

Nó đến từ đất. Rễ cây thở, và những sinh vật nhỏ ăn lá mục cũng thở. Carbon dioxide của chúng không thoát nhanh qua các kẽ đất được. Vì vậy không khí trong đất có thể chứa 1 phần trăm khí này, hơn hai mươi lần so với không khí phía trên ngọn cỏ. Nước mưa đi xuống qua lớp không khí ấy thì lấy khí vào, rồi gặp đá vôi ở bên dưới.

::: reaction rxn:sto-cave (Đá vôi, nước và carbon dioxide)
$$
\ce{CaCO3(s) + CO2(g) + H2O(l) <=> Ca^2+(aq) + 2HCO3-(aq)}
$$
:::

Đọc sang phải, bạn có sự ra đời của một cái hang. Proton mà carbonate nhận đến từ carbon dioxide và nước. Khí không bay đi như ở cốc giấm. Nó đi *vào*, và ở lại dưới dạng hydrogencarbonate.

Đọc sang trái, bạn có một nhũ đá. Giọt nước chui ra khỏi khe nứt, vào một gian hang mà không khí có ít carbon dioxide hơn. Khí ra khỏi giọt nước. Phản ứng đổi chiều, và đá quay lại. Muốn vậy chẳng cần giọt nước nào phải bay hơi cả. @fig:sto-cave-map đi theo một giọt nước trên đường của nó.

::: figure fig:sto-cave-map {fig=p2-10-cave-map width=1 interactive=cave-map}
Một giọt nước đi xuyên qua quả đồi, với áp suất carbon dioxide quanh nó, pH của nó, và lượng đá vôi mà một lít nước như thế giữ được. Các giá trị được tính ở dưới cho 25 °C, và không khí trong hang này cũng thoáng như ngoài trời. pH 4,9 ở trong đất chỉ do khí mà có, như ở nước mưa sạch trong Chương 8.
:::

## Sáu điều đã biết cho sáu ẩn số {#sec:sto-six}

Giọt nước mang theo bao nhiêu đá? Trong nước có đá vôi và carbon dioxide thì có $\ce{CO2}$, $\ce{HCO3-}$, $\ce{CO3^2-}$, $\ce{Ca^2+}$, $\ce{H3O+}$ và $\ce{OH-}$. Sáu nồng độ chưa biết trông như một bức tường. Nhưng về mỗi nồng độ bạn đều biết một điều, và cả sáu đều viết được theo một ẩn duy nhất, $h$. @fig:sto-six-facts cho thấy điều nào dẫn đến ion nào.

::: figure fig:sto-six-facts {fig=p2-10-six-facts width=1}
Bản đồ của sáu điều đã biết. Các con số là của phần chứng minh bên dưới. Khí cho nồng độ đầu tiên, và mỗi mũi tên cho nồng độ kế tiếp. Rồi điện tích phải khớp, và điều này ấn định $h$.
:::

::: derivation der:sto-calcite-co2 (Đá vôi dưới carbon dioxide)
Khí có áp suất $p$, tính bằng bar, và không bao giờ hết. Mọi nồng độ đều được chia cho \qty{1}{mol/L}.

1. Khí và nước: $[\ce{CO2}] = K_\mathrm{H}\,p$, với $K_\mathrm{H} = 10^{-1{,}47}$.
2. Proton thứ nhất: $[\ce{HCO3-}] = K_\mathrm{a1}[\ce{CO2}]/h$, với $10^{-6{,}35}$.
3. Proton thứ hai: $[\ce{CO3^2-}] = K_\mathrm{a2}[\ce{HCO3-}]/h$, với $10^{-10{,}33}$.
4. Đá: $[\ce{Ca^2+}] = K_\mathrm{sp}/[\ce{CO3^2-}]$, với $10^{-8{,}48}$.
5. Nước: $[\ce{OH-}] = K_\mathrm{w}/h$, với $10^{-14{,}00}$.
6. Điện tích: nước, tính cả khối, không mang điện, nên
$$ 2[\ce{Ca^2+}] + h = [\ce{HCO3-}] + 2[\ce{CO3^2-}] + [\ce{OH-}]. $$ {#eq:sto-balance}

Thay năm điều đầu vào điều thứ sáu. Khi $h$ tăng, vế trái tăng và vế phải giảm. Vậy hai vế bằng nhau ở đúng một giá trị của $h$, không có giá trị nào khác.
:::

::: lean der:sto-calcite-co2
**Máy tính đã kiểm tra điều này.** Lean lấy sáu điều ấy, với mọi hằng số lớn hơn không và mọi áp suất lớn hơn không, và kiểm tra rằng có đúng một $h$ lớn hơn không thoả mãn tất cả. Vậy khí quyết định pH, và cùng với nó là lượng đá tan. Lean không kiểm tra xem một giọt nước trong hang có đủ thời gian để đi đến điểm ấy hay không.
:::

Các hệ số 2 ở dòng cuối là do điện tích. Một ion calcium được tính hai lần, vì nó mang hai điện tích. Chương 2 đã kiểm tra nước của một con sông theo cùng cách ấy.

::: example ex:sto-cave (Nước ở dưới lớp đất)
Lấy $p = 0{,}010$, là không khí trong đất có 1 phần trăm carbon dioxide. Điều thứ nhất cho $[\ce{CO2}] = 10^{-1{,}47} \times 0{,}010 = 3{,}39 \times 10^{-4}$. Bây giờ thử các giá trị của pH, như ở Chương 8. Nếu điện tích dương quá nhiều thì pH phải cao hơn.

| Thử pH | điện tích dương, mol/L | điện tích âm, mol/L | vậy pH phải |
| --- | --- | --- | --- |
| 7,00 | $9{,}35 \times 10^{-3}$ | $1{,}52 \times 10^{-3}$ | cao hơn |
| 8,00 | $9{,}36 \times 10^{-5}$ | $1{,}53 \times 10^{-2}$ | thấp hơn |
| 7,50 | $9{,}36 \times 10^{-4}$ | $4{,}80 \times 10^{-3}$ | thấp hơn |
| 7,20 | $3{,}72 \times 10^{-3}$ | $2{,}40 \times 10^{-3}$ | cao hơn |
| 7,30 | $2{,}35 \times 10^{-3}$ | $3{,}03 \times 10^{-3}$ | thấp hơn |
| 7,26 | $2{,}83 \times 10^{-3}$ | $2{,}76 \times 10^{-3}$ | cao hơn |
| 7,27 | $2{,}70 \times 10^{-3}$ | $2{,}82 \times 10^{-3}$ | thấp hơn |

Vậy pH là 7,26 và nhỉnh hơn một chút. Ở 7,263 thì hai vế khớp nhau, và ở đó $[\ce{Ca^2+}] = 1{,}39 \times 10^{-3}$. Với \qty{100.09}{g/mol}, đó là 139 mg đá vôi trong mỗi lít.

Hãy làm như vậy cho không khí ngoài trời, $p = 4{,}2 \times 10^{-4}$. Bạn tìm được pH 8,18 và $[\ce{Ca^2+}] = 4{,}88 \times 10^{-4}$, tức 49 mg trong một lít.
:::

Hiệu của hai số là phần quả đồi mất đi và cái hang nhận được: $139 - 49 = 90$ mg từ mỗi lít nước nhỏ xuống. @fig:sto-cave-balance vẽ hai vế của điện tích thành hai đường cong. Chỗ chúng cắt nhau là pH của giọt nước.

::: figure fig:sto-cave-balance {fig=p2-10-cave-balance width=1}
Theo pH, điện tích của các ion dương giảm còn điện tích của các ion âm tăng. Chúng chỉ bằng nhau ở một chỗ. Bên trái là nước dưới lớp đất, bên phải là nước ở ngoài trời.
:::

Với nước thật thì có đúng thế không? Chúng ta đã bỏ qua đám đông các ion và các cặp, như ở thạch cao. Cục Khảo sát Địa chất Mỹ có một chương trình tính cả hai thứ ấy. Trong một ví dụ của sách hướng dẫn, calcite nằm trong nước dưới áp suất carbon dioxide $10^{-2}$ atm ở 25 °C. Đó chính là giọt nước của chúng ta. Chương trình ra pH 7,29 và 1,657 mmol calcite trong một lít, tức 166 mg [@parkhurst2013, Table 16]. Chúng ta có 7,26 và 139 mg. Vậy pH thì tốt, còn lượng đá của chúng ta thiếu mất một phần sáu.

Sai số lúc nào cũng lệch về phía ấy. Mô hình đơn giản coi như các ion không tác dụng lên nhau, nên cho *quá ít* đá. Nó thấp hơn khoảng 10 phần trăm với không khí ngoài trời, và khoảng 18 phần trăm với đất có 3 phần trăm carbon dioxide. Chúng tôi tìm ra điều này nhờ các công thức cho đám đông và cho các cặp trong chính báo cáo đã cho chúng tôi các hằng số [@ball1991]. Tính theo chúng, mỗi lít nước để lại khoảng 110 mg chứ không phải 90. Mọi con số về đá vôi trong phần còn lại của mục này đều lấy từ mô hình đơn giản. Khi đọc, hãy nhớ rằng chúng hơi thấp.

## Khí gấp tám, đá gấp đôi {#sec:sto-cube}

Một bảng thử số cho ra con số mà giấu mất quy luật. Hãy nhìn lại giọt nước ở pH 7,26. Gần như toàn bộ điện tích dương là của calcium, và gần như toàn bộ điện tích âm là của hydrogencarbonate. Vậy $[\ce{HCO3-}] = 2[\ce{Ca^2+}]$, như @rxn:sto-cave nói. Hằng số của phản ứng ấy là
$$ K = \frac{[\ce{Ca^2+}]\,[\ce{HCO3-}]^2}{p} = \frac{K_\mathrm{sp}\,K_\mathrm{a1}\,K_\mathrm{H}}{K_\mathrm{a2}} = 10^{-\qty{5.97}{}} = \qty{1.07}{} \times 10^{-6}. $$
Một ion, nhân với bình phương của một ion nhiều gấp đôi: lại đúng cách đếm của calcium fluoride. Từ đó
$$ [\ce{Ca^2+}] = \sqrt[3]{\frac{K p}{4}}. $$ {#eq:sto-cube}
Với $p = 0{,}010$, căn bậc ba là $1{,}39 \times 10^{-3}$, đúng như bảng đã cho.

Căn bậc ba tăng chậm. Carbon dioxide nhiều gấp tám thì hoà tan được gấp đôi đá, chứ không phải gấp tám. @fig:sto-against-co2 có cả đường cong. Nó cũng phân xử luôn câu dự đoán đầu tiên của bạn. Trong chai nước có ga, phía trên nước có vài bar carbon dioxide. Ở 1 bar, một lít giữ được 645 mg đá vôi, gấp mười ba lần so với khi để trong không khí ngoài trời. Một chiếc cốc để hở thì mất dần khí, và khi đó đá quay trở lại.

::: figure fig:sto-against-co2 {fig=p2-10-calcite-against-co2 width=1}
Đá vôi trong một lít nước ở 25 °C theo áp suất carbon dioxide, trên các trục logarit. Cứ sang phải ba nấc thì đường ấy lên một nấc. Tính từ @der:sto-calcite-co2.
:::

Không khí trong một cái hang thật không thoáng như ngoài trời. Trong hang ở Gibraltar, cái hang ở trang đầu của chương, có 2496 phần triệu khí này, gấp sáu lần không khí ngoài trời [@baker2014]. Ở đó nước giữ lại 88 mg và để lại 51 mg. Khi có gió thổi qua, đá trong hang lớn nhanh hơn.

::: simulation sim:sto-cave-drip (Cái hang của riêng bạn) {sim=cave-drip}
Chương trình tính sáu điều ấy cho một lít nước ba lần: trong đá, trong hang khi khí vừa thoát ra, và trong hang sau khi đá đã tách ra. Nếu không thay đổi gì, nó lấy quả đồi của @fig:sto-cave-map.

- Cho đất nhiều khí gấp tám lần, với `-below 0.08`. Nước mang nhiều đá gấp đôi. Nó có để lại trong hang nhiều đá gấp đôi không? Hãy đoán trước.
- Đóng hang lại cho đến khi không khí của nó giống như ở Gibraltar, với `-above 0.0025`. Bây giờ mỗi lít để lại bao nhiêu đá?
- Cho nước lấy khí ở trong đất rồi về sau mới gặp đá vôi, ở nơi xa mọi thứ không khí, với `-closed`. Giọt nước này làm gì với vách hang?
:::

## Hai thứ nước no gộp lại thành nước đói {#sec:sto-mixing}

Bây giờ là một chuyện lạ. Lấy nước từ dưới một lớp đất mỏng, với $p = 0{,}0010$. Nó đã no đá vôi, 65 mg trong một lít. Lấy nước từ dưới lớp đất dày của một khu rừng, với $p = 0{,}10$. Nó cũng no, với 299 mg. Không thứ nào hoà tan thêm được một hạt. Đổ mỗi thứ một lít vào nhau. Hỗn hợp ấy làm được gì?

Có thể bạn sẽ nói: no với no thì vẫn no. Hãy nhìn đường cong của @fig:sto-mixing. Hỗn hợp nằm trên đoạn thẳng nối hai điểm, ở chính giữa. Nhưng đường cong thì uốn, và đoạn thẳng đi *phía dưới* nó. Với lượng carbon dioxide mà hỗn hợp có, nước giữ được 238 mg, trong khi nó mới có 182. Nó đang đói.

::: figure fig:sto-mixing {fig=p2-10-mixing-corrosion width=1}
Calcite theo lượng carbon dioxide tan trong nước. Hai thứ nước no nằm trên đường cong. Hỗn hợp của chúng nằm trên đoạn thẳng nối hai điểm, phía dưới đường cong. Nó hoà tan đá, vừa đi vừa dùng dần carbon dioxide, cho đến khi về lại đường cong.
:::

Nó không lên được đến 238, vì hoà tan thêm đá thì tốn carbon dioxide. Khi bạn tính đủ sáu điều cho một hỗn hợp kín, mỗi lít hoà tan thêm 37 mg. Vậy hai dòng nước đã làm xong việc của mình có thể bắt đầu lại ở chỗ chúng gặp nhau, ngay trong lòng đá và ở xa mọi lớp đất. Nước nằm lâu trong một khe nứt thì đã trở nên hiền lành. Một khe nứt thứ hai cắt ngang khe thứ nhất lại đánh thức nó dậy. Cuốn sách hướng dẫn có giọt nước của chúng ta cũng có một trường hợp như thế. Nước ngầm đã bão hoà calcite và nước biển còn quá cả bão hoà, khi trộn với nhau lại thành nước đói [@parkhurst2013, Table 16].

Đó là bài học của mọi đường cong biết uốn: trung điểm của hai điểm trên đường cong không nằm trên đường cong.

## Thứ đá mà cái nóng xua ra {#sec:sto-kettle}

Câu dự đoán thứ hai là về nước lạnh và nước nóng. Đường tan trong nước nóng tốt hơn, và phần lớn các muối trong bếp cũng vậy. Đá vôi thì ngược lại. Khi tan, nó toả ra một ít nhiệt, \qty{9.6}{kJ/mol} ở 25 °C [@ball1991, Table 2]. Theo quy tắc của Chương 5, nóng lên thì phản ứng bị đẩy ngược về. Từ 25 lên 90 °C, tích số tan giảm còn chưa đến một phần tư. Còn carbon dioxide thì làm như mọi chất khí: nó rời khỏi nước nóng. @fig:sto-warm có cả hai điều.

::: figure fig:sto-warm {fig=p2-10-warm-less-soluble width=1}
Bên trái là tích số tan của calcite từ 0 đến 90 °C. Bên phải là đá vôi trong một lít nước, với carbon dioxide của đất và với carbon dioxide của không khí ngoài trời. Hằng số ở mỗi nhiệt độ lấy từ các công thức trong báo cáo của Cục Khảo sát Địa chất Mỹ [@ball1991, Table 2]. Các ion được coi như không tác dụng lên nhau.
:::

Bây giờ bạn đọc được một cái ấm (@fig:sto-kettle). Nước máy lạnh ở một vùng đá vôi vào ấm với, chẳng hạn, 139 mg trong một lít. Nó nóng lên, và khi sôi thì hơi nước cuốn khí đi. Ở 90 °C, khi carbon dioxide không còn nhiều hơn ở không khí ngoài trời, một lít giữ được 20 mg. Còn 119 mg kia phải đi đâu đó, và phần lớn đến chỗ nước nóng nhất, tức là bộ phận đun. Lớp cặn là thế. Nó cùng một thứ đá với nhũ đá. Hang động thì mất khí. Ấm nước thì vừa mất khí vừa nóng lên.

::: figure fig:sto-kettle {fig=p2-10-kettle width=1}
Ấm nước là một cái hang. Khí ra theo hơi nước, nước nóng lên ở bộ phận đun, và đá vôi đọng lại ở đó. Hai cột là lượng đá vôi mà một lít nước giữ được trước và sau khi đun.
:::

Một thìa giấm hoặc citric acid lấy lớp cặn ấy đi, nhờ chỗ rò rỉ của @sec:sto-leak. Hãy làm khi ấm nguội và đã rút phích cắm, vì hơi giấm nóng làm cay mắt và mũi. Đừng dùng cùng với bất kì chất tẩy rửa nào khác, và tráng ấm thật kĩ trước khi pha trà lần sau. Điều này cũng giải thích quả trứng. Nước nóng không hoà tan được vỏ trứng, vì trong việc này nó còn kém cả nước lạnh. Giấm, dù để nguội, thì hoà tan được.

## Mười giây một lớp {#sec:sto-years}

Trong nhiều hang động mở cho khách tham quan có những nhũ đá dài một mét. Một nhũ đá như thế bao nhiêu tuổi? Lí thuyết về hình dạng của nhũ đá có các con số của một nhũ đá điển hình [@short2004]. Mỗi thế kỉ nó dài thêm khoảng 1 cm, và bán kính của nó chừng 5 cm. Mỗi giờ có khoảng \qty{40}{cm^3} nước chảy qua nó.

::: example ex:sto-stalactite (Giọt nước để lại bao nhiêu)
*Phần đá mới.* Một hình trụ bán kính 5 cm, cao 1 cm, có thể tích $3{,}14 \times 5^2 \times 1 = \qty{79}{cm^3}$. Calcite có khối lượng riêng \qty{2.71}{g/cm^3}, vậy đó là 0,21 kg trong một thế kỉ.

*Lượng nước.* Một thế kỉ có 877 000 giờ. Với \qty{0.040}{L} mỗi giờ, có 35 000 L chảy qua.

*Phần có thể để lại.* Với 90 mg từ mỗi lít, nước có thể để lại $35\,000 \times 0{,}090 = 3200$ g.

Vậy chỉ khoảng 7 phần trăm số ấy ở lại trên nhũ đá (@fig:sto-seven). Phần còn lại nhỏ xuống theo nước, và bên dưới một măng đá lớn lên. Mỗi thế kỉ 1 cm thì một mét cần mười nghìn năm.
:::

::: figure fig:sto-seven {fig=p2-10-seven-of-a-hundred width=0.95}
Một thế kỉ ở đầu một nhũ đá, theo các con số của ví dụ. Mỗi ô vuông nhỏ là một phần trăm lượng đá mà nước có thể để lại.
:::

Măng đá có thể lớn nhanh hơn nhiều. Cái măng đá ở Gibraltar cao thêm 0,9 mm mỗi năm. Tính ra nguyên tử thì đó là bao nhiêu? Trong tinh thể calcite, các lớp ion calcium và các lớp ion carbonate nối tiếp nhau, cách nhau 142 pm (@fig:sto-calcite). Vậy một cặp lớp cao 284 pm. Trong một năm có $0{,}9 \times 10^{-3}/(284 \times 10^{-12}) = 3{,}2$ triệu cặp lớp đọng xuống. Một năm có 32 triệu giây. Nếu tinh thể lớn lên theo hướng này thì cứ mười giây xong một cặp lớp, suốt năm mươi năm.

::: figure fig:sto-calcite {fig=p2-10-calcite-3d width=1 interactive=calcite-3d}
Một mẩu tinh thể calcite nhìn từ bên cạnh, vẽ theo mục 7020139 của Crystallography Open Database [@cod7020139]. Các lớp calcium và carbonate nằm ngang. Các ion carbonate phẳng quay đi nửa vòng từ lớp này sang lớp kế tiếp.
:::

Thứ đá đến rồi đi cùng một chất khí: đó gần như là toàn bộ câu chuyện của đá vôi trên Trái Đất. Biển giữ nhiều đá vôi hơn mọi hang động rất nhiều, và Chương 13 sẽ đến đó.

::: check chk:a-cave-and-a-kettle
1. Mùa hè đến, carbon dioxide trong một lớp đất tăng từ 0,5 lên 4 phần trăm. Đá vôi trong nước thay đổi thế nào?
2. Một nhũ đá lớn lên trong một cái hang mà không khí đầy hơi nước. Vì sao điều đó không ngăn được nó?
3. Một người bạn đun ấm bằng nước mưa. Một năm sau vẫn không có lớp cặn. Vì sao?
4. Trong @eq:sto-balance, ở pH 7,26, bạn bỏ được hai số hạng nào mà chữ số thứ ba không thay đổi? Hãy thử với các con số của @ex:sto-cave.
:::
