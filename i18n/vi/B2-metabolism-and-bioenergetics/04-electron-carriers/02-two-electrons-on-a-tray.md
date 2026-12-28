---
title: Hai electron trên một cái khay
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/02-two-electrons-on-a-tray.md
source_hash: f161f7e4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái gì rời khỏi nhiên liệu? {#sec:nad-what-leaves}

"Oxi hoá là mất electron." Bạn đã biết câu này từ nhiều năm nay. Bây giờ hãy thử nhìn thấy nó. Đây là lactate, thứ nhiên liệu mà một cơ đang làm việc gửi vào máu. Nó trở thành pyruvate:

$$ \ce{CH3CH(OH)COO- -> CH3COCOO- + 2 H+ + 2 e-} . $$

Hai H đã rời đi, một từ nguyên tử oxygen và một từ nguyên tử carbon. Hai electron ấy trước đó ở đâu? Chúng chính là *liên kết* giữa carbon và H của nó. Nếu chỉ một H⁺ trần rời khỏi nguyên tử carbon thì cặp electron ở lại, và chẳng có gì bị oxi hoá. Vậy H của nguyên tử carbon phải mang cặp ấy theo. Một H có hai electron có tên riêng. Đó là *hydride*, $\ce{H-}$: một proton và một cặp electron (@def:hyd-hydride).

H kia rời nguyên tử oxygen mà không có electron, dưới dạng H⁺. Trên giấy, hai H của phản ứng này trông như nhau, vậy mà chúng khác nhau như một cái ví đầy và một cái ví rỗng (@fig:nad-what-moves).

::: figure fig:nad-what-moves {fig=b2-04-what-moves width=1}
Lactate cho NAD⁺ hai electron. Cặp màu xanh là liên kết C−H cũ. Nó sang vòng cùng với proton của mình, dưới dạng hydride. H của nhóm OH sang một nguyên tử nitơ của enzyme rồi từ đó vào nước. R là phần còn lại của chất mang.
:::

Hydride có bơi qua tế bào không? Không! Một $\ce{H-}$ tự do sẽ giật lấy một H⁺ của phân tử nước gần nhất rồi bay đi thành khí hydrogen. Trong enzyme, nó không lúc nào tự do. Nó được trao thẳng từ nguyên tử carbon này sang nguyên tử carbon kia, qua một khe chừng ba ångström. (O2 đã cho thấy cũng cách trao tay ấy với những phân tử khác, @fig:gri-hydride-pair.)

## Cái vòng nhận lấy nó {#sec:nad-ring-that-takes}

Bên nhận là *NAD⁺*, nicotinamide adenine dinucleotide. Cái tên dài là một bản kê các bộ phận: hai nucleotide, nối với nhau ở nhóm phosphate. Một nucleotide có base là adenine. Nucleotide kia có nicotinamide, một vòng gồm năm nguyên tử carbon và một nguyên tử nitơ, và chính vòng này làm mọi việc. Phần còn lại là một cái tay cầm để enzyme nắm lấy.

::: definition def:nad-electron-carrier (Chất mang electron) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chất mang electron** là một phân tử nhận electron từ chất này rồi cho chất khác, và sau cùng trở lại đúng như lúc đầu. **NADH** là dạng đầy của chất mang NAD⁺: nó có thêm một hydride.
:::

Trong @fig:nad-ring, bạn thấy cái gì thay đổi. Hydride đến nguyên tử carbon nằm đối diện nguyên tử nitơ. Chỗ này trước có một H, và nay có hai. Nguyên tử nitơ vốn có một điện tích dương, và cặp electron mới đến đã trả xong món nợ ấy. Mọi nguyên tử khác ở yên chỗ cũ.

::: figure fig:nad-ring {fig=b2-04-nad-ring width=1}
Vòng làm việc, lúc rỗng và lúc đầy. Chỉ nguyên tử carbon ở trên cùng và điện tích ở nguyên tử nitơ thay đổi. R là tay cầm, giống nhau ở hai bên.
:::

Vì sao vòng nhận hydride, và vì sao lại trả nó đi? NAD⁺ thiếu electron, vì nguyên tử nitơ của nó mang điện tích dương, nên nó nhận. Nhưng nó phải trả một cái giá. Ở dạng NAD⁺, vòng có tính thơm như benzene, còn ở dạng NADH thì không. Một vòng chỉ cần cho đi thứ gì đó là lại có tính thơm thì là một bên cho tốt. Nó là chất mang vì đi được *cả hai* chiều.

Vậy phương trình đầy đủ của chất mang là

$$ \ce{NAD+ + H+ + 2 e- <=> NADH}, \qquad E^{\circ\prime} = \qty{-0.320}{V} . $$ {#eq:nad-half-reaction}

Và với lactate thì phương trình là

$$ \text{lactate} + \ce{NAD+} \rightleftharpoons \text{pyruvate} + \ce{NADH} + \ce{H+} . $$ {#eq:nad-lactate}

Bạn hãy tự đếm. Hai H đã rời lactate. *Một* H bây giờ ở trên chất mang, và H kia là một H⁺ ở trong nước. *Hai* electron đã rời lactate, và *cả hai* đều ở trên chất mang. Ai viết "NAD⁺ + 2 H" thì để mất khỏi tầm mắt chính điều mà chương này nói đến.

::: remark rem:nad-how-we-know (Làm sao biết hydride đi thẳng sang?)
Người ta đánh dấu nó. Hãy lấy một nhiên liệu mà H của nguyên tử carbon là deuterium, và cho enzyme làm việc trong nước thường. Deuterium xuất hiện ở trên vòng của chất mang [@wikipedianad2026]. Nếu hydrogen đã đi qua nước thì nó phải lẫn mất trong đám đông các H thường. Còn một điều bất ngờ thứ hai. Vòng có hai mặt, và mỗi enzyme luôn dùng cùng một mặt. Có enzyme đặt hydride lên mặt này, có enzyme đặt lên mặt kia [@wikipedianad2026].
:::

::: figure fig:nad-pocket {fig=b2-04-pocket width=1 interactive=nad-in-its-pocket}
NADH trong lactate dehydrogenase của người, đo bằng tia X. Đường màu xám là chuỗi của một trong các phần của enzyme, có 331 amino acid. Số liệu: Protein Data Bank, 1I10 [@read2001ldh].
:::

Cái tay cầm dài nằm duỗi trong một cái rãnh, từ đầu này đến đầu kia gần 2 nm. Chỉ có vòng làm việc nằm trong túi cùng với nhiên liệu. Trong tinh thể này, một phân tử giống pyruvate ngồi ở chỗ của nhiên liệu, và nó không phản ứng. Nhờ thế mới có người chụp được bức hình. Chúng tôi đo trên các toạ độ: từ nguyên tử carbon cho hydride đến nguyên tử carbon sẽ nhận nó là 3,3 Å. Quanh chúng có một histidine để trao proton, và hai arginine giữ vị khách ở các nguyên tử oxygen của nó.

## Một thứ ánh sáng tắt đi {#sec:nad-light}

Electron không có màu. Làm sao bạn thấy được nó rời đi?

Cái vòng giúp ta. NAD⁺ và NADH đều hấp thụ ánh sáng tử ngoại ở 260 nm, vì cả hai có adenine. Nhưng chỉ NADH có dải thứ hai, với đỉnh ở 340 nm [@wikipedianad2026; @blacker2016]. Mắt không thấy gì của dải này, còn máy đo thì thấy rất rõ.

::: figure fig:nad-light-340 {fig=b2-04-light-at-340 width=1}
Dải của NADH ở 340 nm. NAD⁺ không hấp thụ gì ở đây. Đây là đường cong mô hình, vẽ từ ba con số đo được: đỉnh ở 340 nm, bề rộng 60 nm ở nửa chiều cao [@blacker2016], và hệ số 6220 L/(mol cm) [@wikipedianad2026].
:::

::: example ex:nad-light (0,62 là bao nhiêu?)
Một hộp trong suốt rộng 1 cm chứa NADH 0,10 mmol/L. Máy đo chỉ bao nhiêu ở 340 nm?

*Lời giải.* Theo @law:bee-beer-lambert,
$$ A = \varepsilon c l = 6220 \times \qty{1.0}{} \times 10^{-4} \times 1 = \qty{0.62}{} . $$

*Kiểm tra.* Độ hấp thụ 0,62 để một phần tư ánh sáng đi qua, $10^{-0{,}62} = 0{,}24$. Đây là khoảng làm việc dễ chịu của máy đo. Nếu bây giờ đường vẽ xuống đến 0,31 thì một nửa NADH đã thành NAD⁺, và một nửa số electron đã đi.
:::

Đây là một trong những mẹo được dùng nhiều nhất của hoá sinh. Enzyme làm gì cũng được, hễ NADH xuất hiện hay biến mất là bạn có một đường vẽ trên màn hình. Còn nếu không, người ta tìm một enzyme thứ hai dùng sản phẩm ấy và cần NADH. Việc này làm trong máy đo có nắp đậy kín, vì ánh sáng ở 340 nm làm hại mắt. Trong sách này, bạn đọc về nó chứ không tự dựng nó.

::: figure fig:nad-follow {fig=b2-04-follow-the-line width=1}
Pyruvate và một ít lactate dehydrogenase được thêm vào NADH 0,10 mmol/L. Bên trái là điều máy đo cho thấy. Bên phải là lượng đã phản ứng, tính từ cùng đường ấy. Đây là mô hình, không phải phép đo.
:::

## Cái thang có nói thật không? {#sec:nad-truth}

Các thế đến từ một loại phép đo, còn ánh sáng là một loại khác. Vậy hãy để loại này thử loại kia. Trộn lactate với NAD⁺, thêm enzyme, đợi đến khi đường vẽ nằm ngang, rồi đọc xem có bao nhiêu NADH. Như thế ta có hằng số cân bằng mà không cần một vôn nào.

::: example ex:nad-lactate (Hai cách đến một hằng số)
Cái thang cho hằng số cân bằng nào cho pyruvate và NADH ở 37 °C, và nó có khớp với một hằng số đo được không?

*Lời giải.* Bước từ −0,32 V đến −0,19 V là 0,13 V, và
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{0.13}{} = \qty{-25.1}{kJ/mol}. $$
Với $RT$ = 2,579 kJ/mol ở 37 °C,

<!-- chb:allow N007 the potentials are printed in the line before, from the data set of the ladder -->
$$ K' = \frac{[\text{lactate}][\text{NAD}^+]}{[\text{pyruvate}][\text{NADH}]} = e^{\qty{25.1}{}/\qty{2.579}{}} = \qty{1.7}{} \times 10^{4}. $$

*Kiểm tra.* Một giá trị đo được cho chiều ngược lại, ở pH 7,2, là $1{,}85 \times 10^{-4}$ [@wilson2021homeostasis]. Phản ứng chiều ấy sinh ra một H⁺. Ở pH 7,0, H⁺ nhiều hơn $10^{0{,}2} = 1{,}58$ lần, nên hằng số ở đó nhỏ hơn, $1{,}17 \times 10^{-4}$. Đảo ngược lại, ta được $8{,}6 \times 10^{3}$. Tính thành một bước trên thang, đó là 0,121 V, còn cái thang nói 0,13 V. Chúng hơn kém nhau 0,009 V. Bảng chỉ có hai chữ số sau dấu phẩy, nên khớp hơn thế thì là may mắn.
:::

Ở đây, một hệ số hai trong $K'$ và một chênh lệch 0,01 V là cùng một chuyện. Điều này đáng nhớ. Một sai số nhỏ của thế thành một sai số lớn của hằng số, vì thế nằm ở số mũ của hằng số.

Bây giờ là một điều bất ngờ. Cân bằng nằm hẳn về phía lactate. Vậy tế bào có biến hết pyruvate của mình thành lactate không? Hãy đặt các con số thật vào. Trong bào tương (cytosol), tức là phần nước của tế bào ở ngoài các bào quan, NAD⁺ nhiều gấp khoảng 1000 lần NADH [@borst2020]. Khi ấy $[\text{lactate}]/[\text{pyruvate}] = 1{,}7 \times 10^{4}/1000 = 17$. Tế bào nào giữ cho chất mang của mình rỗng thì làm cho cân bằng dịu đi 1000 lần. Phần khay đầy là thứ quyết định, và @sec:nad-two-jobs sẽ trở lại chuyện này.

## Bao nhiêu khay cho một phân tử đường? {#sec:nad-how-many}

::: example ex:nad-glucose-count (Các electron của glucose)
Glucose cho bao nhiêu electron khi cháy thành $\ce{CO2}$, và chúng làm đầy được bao nhiêu NAD⁺?

*Lời giải.* Trong $\ce{C6H12O6}$, các nguyên tử hydrogen tính là $12 \times (+1)$ và các nguyên tử oxygen là $6 \times (-2)$. Tổng bằng không, nên sáu nguyên tử carbon trung bình có số oxi hoá 0. Trong $\ce{CO2}$, mỗi nguyên tử carbon có +4. Vậy có
$$ 6 \times 4 = 24 $$
electron rời đi, và với hai electron trên mỗi khay thì thành 12 khay.

*Kiểm tra.* Từ phía bên kia: sự cháy cần 6 $\ce{O2}$, và mỗi phân tử nhận bốn electron, tức là 24. Trong tế bào thật, hai trong mười hai khay là flavin (@sec:nad-flavin), và mười khay là NADH. Chương 5 và Chương 7 sẽ làm đầy từng khay một.
:::

Số khay trong một tế bào thì nhỏ. Số electron trong một ngày thì không. Người ở Chương 1 dùng 21,7 mol $\ce{O2}$ trong một ngày. Như thế là 87 mol electron, hay 43 mol khay đầy. Chẳng ai có 43 mol NAD⁺. Chừng ấy sẽ nặng 29 kg. Vậy mỗi khay phải được đổ ra rồi làm đầy lại, suốt cả ngày. Chất mang không phải là nhiên liệu. Nó là một cái xô trong một hàng người chuyền xô.

::: check chk:nad-count-electrons
@fig:nad-check-count có ba phản ứng, mỗi phản ứng còn một chỗ trống.

1. Hãy điền các chỗ trống: cần bao nhiêu NAD⁺?
2. Trong phản ứng thứ hai, ethanol và nước mất năm H. Cuối cùng chúng ở đâu?
3. Fumarate trở thành succinate. Việc này làm đầy hay làm rỗng một khay?
:::

::: figure fig:nad-check-count {fig=b2-04-check-count-electrons width=1}
Dành cho @chk:nad-count-electrons. Ở dòng 1 và dòng 2, dấu ? đứng ở chỗ số chất mang. Ở dòng 3, nó đứng ở chỗ một khay đầy hoặc một khay rỗng.
:::
