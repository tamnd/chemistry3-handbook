---
title: Nước đi vào
source: content/O2-organic-chemistry-ii/02-addition/01-water-comes-in.md
source_hash: 1fbb8d16
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cho một ít ethanal vào nước. Đây chỉ là thí nghiệm trong đầu: ethanal rất dễ bắt lửa, và nó có thể gây ung thư [@pubchem2026]. Chất lỏng trong suốt, và nó vẫn trong suốt. Không có khí thoát ra, không có chất rắn rơi xuống, và màu không đổi. Có chuyện gì xảy ra không? Bằng mắt thì bạn không biết được, vậy hãy xem @fig:add-three-views, nơi các hạt đứng ngay cạnh chiếc cốc.

::: figure fig:add-three-views {fig=o2-02-three-views-hydrate width=1}
Ethanal trong nước qua ba cách nhìn. Trong ô của các hạt, chỉ hai trong rất nhiều phân tử nước được vẽ ra. Nguyên tử oxygen của phân tử nước đã đi vào được vẽ sẫm hơn các nguyên tử oxygen khác.
:::

Một phân tử nước đã đưa một cặp riêng cho nguyên tử carbon nghèo, và vạch thứ hai của C=O đã thành một cặp riêng của oxygen. Đó là động tác A. Sau đó một proton đổi chỗ, từ nguyên tử oxygen vừa đến sang nguyên tử oxygen đã ở đó từ trước. Sản phẩm có hai nhóm OH trên cùng một nguyên tử carbon.

Sản phẩm này gọi là *hydrate* của aldehyde. Hãy cẩn thận với từ này. Trên nhãn của một muối như copper sulfate (đồng sunfat), "hydrate" chỉ một chất rắn có các phân tử nước nằm giữa những ion của nó. Ở đây, phân tử nước không còn là một phân tử nữa. Các nguyên tử của nó đã gắn vào carbon. Vậy hydrate của một aldehyde là một phân tử riêng, và nó tồn tại trong một chất lỏng trong suốt.

## Bao nhiêu trong một trăm? {#sec:add-share}

Giai đoạn này đi theo cả hai chiều. Một hydrate có thể mất nước và trở lại thành aldehyde. Sau một thời gian, số phân tử đi theo chiều này bằng số phân tử đi theo chiều kia, và khi đó các phần không đổi nữa. Ta viết cân bằng ấy như sau:

$$ \ce{CH3CHO + H2O <=> CH3CH(OH)2}. $$

Hằng số của nó so hydrate với dạng có C=O. Trong một dung dịch loãng, lượng nước lớn đến mức coi như không đổi. Vì thế ta bỏ nó ra ngoài và viết

$$ K_\mathrm{h} = \frac{\text{lượng hydrate}}{\text{lượng của dạng C=O}}. $$ {#eq:add-hydration-constant}

@fig:add-three-glasses cho thấy ba hằng số đo được có nghĩa gì đối với một trăm phân tử trong mỗi cốc. Hãy xem nó trước khi đọc tiếp, và so với dự đoán của bạn.

::: figure fig:add-three-glasses {fig=o2-02-three-glasses width=1}
Một trăm phân tử của mỗi chất trong nước ở 25 °C. Chấm đặc là một hydrate, và vòng rỗng là một phân tử có C=O. Hai con số nhỏ không vẽ được bằng một trăm chấm, nên chúng được ghi dưới cốc.
:::

Trong cốc ở giữa, mỗi dạng chiếm khoảng một nửa. Trong cốc thứ nhất, bạn phải xem qua 2000 phân tử mới thấy một phân tử có C=O. Trong cốc thứ ba, bạn xem qua 500 phân tử mới thấy một phân tử *không có* nó. Các con số lấy từ một bảng so sánh nhiều phép đo và chọn ra một giá trị cho mỗi chất [@doussin2013].

Như thế là đã trả lời câu hỏi về cái lọ trong bảo tàng. Nhóm C=O biến mất vì nước đã cộng vào nó. Trong lọ có một điều khác: methanal nhiều đến mức các hydrate nối với nhau và tạo ra những mạch ngắn như $\ce{HOCH2OCH2OCH2OH}$ [@rodil2025]. Trong cả hai trường hợp, dung dịch loãng cũng như các mạch, nguyên tử carbon có hai liên kết đơn với oxygen và không còn C=O. Khi chúng tôi viết 99,95% trong chương này, đó là nói về dung dịch loãng.

Làm thế nào để đi từ một hằng số đến một phần? Bạn không cần bảng nào cho việc ấy.

::: law law:add-share {lean="none: một quy tắc tam suất với các hằng số đo được, và phần suy dẫn bên dưới là tất cả"}
**Phần của một dạng.** Trong một cân bằng giữa hai dạng với hằng số $K = \text{(đã thay đổi)}/\text{(chưa thay đổi)}$, dạng đã thay đổi chiếm phần
$$ s = \frac{K}{1 + K}. $$ {#eq:add-share}
:::

::: derivation der:add-share {lean="none: hai dòng số học"}
**Từ hằng số đến phần.** Hãy lấy một phân tử chưa thay đổi. Hằng số nói rằng ứng với nó có $K$ phân tử của dạng đã thay đổi. Gộp lại là $1 + K$ phân tử, và $K$ trong số đó đã thay đổi. Vậy phần ấy là $K/(1 + K)$.

Hãy thử ở ba chỗ. Với $K = 1$, nó cho một nửa, đúng như phải thế. Với $K$ rất nhỏ, số 1 ở dưới thắng, và phần ấy bằng chính $K$. Với $K$ lớn, phần ấy đến gần 1, và chỗ còn thiếu là khoảng $1/K$.
:::

::: example ex:add-three-glasses
**Ba cái cốc.** *Các hằng số ở 25 °C là 2000 cho methanal, 1,2 cho ethanal và 0,0020 cho acetone. Mỗi chất có phần nào là hydrate?*

*Lời giải.* Methanal: $2000/2001 = 0{,}9995$, tức là 99,95%. Ethanal: $1{,}2/2{,}2 = 0{,}545$, khoảng 55%. Acetone: $0{,}0020/1{,}0020 = 0{,}0020$, tức là 0,20%.

*Kiểm tra.* Hãy đi ngược lại. Với ethanal, 54,5 hydrate đứng cạnh 45,5 phân tử có C=O, và $54{,}5/45{,}5 = 1{,}20$. Với methanal còn lại 0,05%, tức là một trong 2000.

*Các con số chắc đến đâu?* Bảng ấy có nhiều phép đo cho mỗi chất. Với ethanal, chúng đi từ 0,93 đến 1,49, nên phần của hydrate nằm giữa 48 và 60%. Với methanal, có những giá trị đo được là 1278 và 2270, và với giá trị nào thì phần ấy cũng là 99,9%. Hai chữ số đầu của $K$ có thể xê dịch. Hình ảnh của @fig:add-three-glasses thì không.
:::

Dạng của định luật này đáng để nhìn kĩ, vì bạn sẽ gặp lại nó ở các enol, ở vòng của đường và ở các acid. @fig:add-share-curve vẽ nó qua tám luỹ thừa của mười.

::: figure fig:add-share-curve {fig=o2-02-share-against-k width=1 interactive=share-of-hydrate}
Phần của hydrate theo hằng số, và năng lượng trên một trục thứ hai. Mỗi bậc sang phải là một thừa số mười. Ba hợp chất nằm trên cùng một đường cong.
:::

Đường cong nằm ngang ở hai đầu và dốc ở giữa. Nếu một hằng số bằng 2000, bạn có thể gấp đôi nó mà phần ấy hầu như không nhúc nhích. Ở gần $K = 1$, cũng thừa số hai ấy đưa phần này từ 50% lên 67%. Vì vậy, một nhà hoá học muốn thay đổi một phần bằng một tác động nhỏ thì cần một chất như ethanal, không phải một chất như methanal.

## Một nhóm methyl đáng giá bao nhiêu? {#sec:add-methyl}

Ba hằng số, 2000 và 1,2 và 0,0020: qua mỗi bậc, một nguyên tử hydrogen được thay bằng một nhóm methyl. Điều đó tốn bao nhiêu? Một phần thì không cho bạn biết, vì các phần bị ép sát vào nhau ở hai đầu. Một năng lượng thì cho biết.

::: example ex:add-energy
**Cũng ba chất ấy, tính bằng độ cao.** *Ở 25 °C, mỗi hydrate nằm thấp hơn hay cao hơn dạng C=O bao nhiêu?*

*Lời giải.* Với $\Delta G^\circ = -RT\ln K_\mathrm{h}$ và $RT = \qty{2.479}{kJ/mol}$, bạn được
$$ -\qty{2.479}{} \times \ln \qty{2000}{} = \qty{-18.8}{kJ/mol}, \quad -\qty{2.479}{} \times \ln \qty{1.2}{} = \qty{-0.5}{kJ/mol}, \quad -\qty{2.479}{} \times \ln \qty{0.0020}{} = \qty{+15.4}{kJ/mol}. $$

So với dạng C=O, nhóm methyl thứ nhất nâng hydrate lên 18,4 kJ/mol, và nhóm thứ hai nâng thêm 15,9 kJ/mol.

*Kiểm tra.* Từ đầu đến cuối là 34,2 kJ/mol. Một thừa số mười đáng giá 5,71 kJ/mol, nên đây là $34{,}2/5{,}71 = 6{,}0$ luỹ thừa của mười. Và $2000/0{,}0020$ đúng là một triệu.
:::

::: figure fig:add-two-methyls {fig=o2-02-two-methyls-one-million width=1}
Ba hydrate vẽ thành các độ cao trên một đường chung cho các dạng C=O. Hai bậc gần như bằng nhau.
:::

Hai nhóm methyl đáng giá một thừa số một triệu. Đó là một tác dụng lớn đối với những nhóm nhỏ như thế, và nó cần một lí do. @fig:add-why-methyl có hai lí do. Chúng tác động ở hai đầu khác nhau của giai đoạn.

::: figure fig:add-why-methyl {fig=o2-02-why-the-methyl-counts width=1}
Hai lí do cho tác dụng của một nhóm methyl. Bên trái: trước giai đoạn này, nhóm ấy giúp nguyên tử carbon nghèo. Bên phải: sau giai đoạn này, nó đứng ở một chỗ hẹp hơn.
:::

Lí do thứ nhất là *đẩy*. Nguyên tử carbon của C=O nghèo electron. Một nhóm methyl cho một láng giềng như thế một chút điện tích của mình, nhiều hơn một nguyên tử hydrogen. Điều đó hạ năng lượng của dạng có C=O. Khi nước đã đi vào, nguyên tử carbon không còn nghèo như trước, và sự giúp đỡ ấy bớt giá trị. Vậy một nhóm methyl làm điểm đầu tốt hơn, và phần lợi còn lại ít đi.

Lí do thứ hai là *chật*. Trước giai đoạn này, ba nhóm đứng quanh nguyên tử carbon thành một tam giác phẳng, với các góc gần 120°. Sau đó, bốn nhóm đứng ở đấy với các góc gần 109°. Các nhóm lại gần nhau hơn, và một nhóm methyl phải trả giá cho điều đó nhiều hơn một nguyên tử hydrogen. Vậy một nhóm methyl làm điểm cuối xấu đi.

Hai lí do cùng chỉ về một phía, vì thế ba con số không cho bạn biết mỗi lí do góp bao nhiêu. Hãy giữ lấy nỗi nghi ngờ này. Trong bài thực hành số liệu của chương này, bạn sẽ tìm những phân tử mà ở đó hai lí do kéo về hai phía khác nhau.

## Một láng giềng biết kéo {#sec:add-pull}

Nếu một nhóm biết đẩy làm hằng số nhỏ đi, thì một nhóm biết kéo phải làm nó lớn lên. Pyruvic acid là một phép thử. Nó là acetone với một nhóm methyl được thay bằng nhóm COOH. Nhóm này lớn hơn methyl, nên mức chật nói: ít hydrate hơn. Nhưng nguyên tử carbon của chính nó cũng nghèo electron, và nó đứng ngay cạnh nguyên tử carbon nghèo của C=O. Sức kéo nói: nhiều hydrate hơn. Ở đây lí do nào mạnh hơn?

::: figure fig:add-acids-with-water {fig=o2-02-acids-with-water-on width=1}
Pyruvic acid và ion của nó, mỗi chất cùng với hydrate của nó và phần của hydrate trong nước ở 25 °C.
:::

Dòng thứ nhất của @fig:add-acids-with-water trả lời. Hằng số là 1,4, gấp 700 lần hằng số của acetone. Sức kéo thắng. Dòng thứ hai cũng có ích không kém. Trong ion, nhóm đứng cạnh C=O mang trọn một điện tích âm. Một nhóm như thế không kéo mạnh, và hằng số lại tụt xuống.

::: example ex:add-pyruvic
**Từ một phần trở về hằng số.** *Một cuốn sách viết rằng trong nước, cứ một trăm ion pyruvate thì khoảng 5,7 ion đã nhận nước, và cứ một trăm phân tử pyruvic acid thì khoảng 58 phân tử. Hai hằng số là bao nhiêu, và proton của acid làm năng lượng thay đổi bao nhiêu?*

*Lời giải.* Hằng số là đã thay đổi chia cho chưa thay đổi. Với ion, đó là $5{,}7/94{,}3 = 0{,}060$, và với acid là $58/42 = 1{,}4$. Tỉ số là $1{,}4/0{,}060 = 23$, và $RT\ln 23 = \qty{7.8}{kJ/mol}$. Vậy so với dạng C=O của mình, hydrate của acid nằm thấp hơn hydrate của ion 7,8 kJ/mol.

*Kiểm tra.* Thừa số 23 lớn hơn một luỹ thừa của mười một chút, nên năng lượng phải lớn hơn 5,7 kJ/mol một chút.

*Điều đó có nghĩa gì.* Trong một tế bào sống, pyruvic acid có mặt dưới dạng ion, vì nước trong tế bào có pH gần 7. Ở đó, cứ khoảng mười tám ion thì có một ion mang nước. Trong một acid mạnh thì hơn một nửa số phân tử mang nước. Cùng một chất trả lời theo cách khác khi pH thay đổi.
:::

Bây giờ bạn đọc được một hằng số bằng ba thứ tiếng: như một tỉ số, như một phần và như một độ cao. Bảng này có các con số cho đến lúc này. Các hằng số là cho nước ở 25 °C, và lấy từ cùng nguồn như trước [@doussin2013].

| Chất | $K_\mathrm{h}$ | Phần của hydrate | $\Delta G^\circ$, kJ/mol |
| --------- | ------ | ------ | ------ |
| methanal | 2000 | 99,95% | −18,8 |
| pyruvic acid | 1,4 | 58% | −0,8 |
| ethanal | 1,2 | 55% | −0,5 |
| ion pyruvate | 0,06 | 5,7% | +7,0 |
| acetone | 0,0020 | 0,20% | +15,4 |

::: misconception mis:add-nothing-happened
"Không thấy gì, vậy là không có gì xảy ra." Chúng tôi không tìm được nghiên cứu nào hỏi sinh viên về các hydrate. Nhưng ý nghĩ này rất tự nhiên, vì phần lớn các phản ứng mà người ta nhớ đều có màu, có khí hoặc có chất rắn. Hãy nhìn lại cốc ethanal. Hơn một nửa số phân tử đã thay đổi, và chất lỏng trông vẫn như trước. Rồi hãy nhìn acetone. Ở đó sự thay đổi có xảy ra, xảy ra suốt, chỉ là vào mỗi lúc mới có 0,20% số phân tử đang ở dạng đã thay đổi. "Nó không xảy ra" và "nó có mặt rất ít" là hai câu khác nhau. @sec:add-heavy-oxygen có bằng chứng.
:::

::: check chk:add-share
1. @fig:add-check-glass có ba cốc và ba phân tử. Phân tử nào ứng với cốc nào?
2. Một hydrate chiếm 90%. Hằng số của nó là bao nhiêu?
3. Hằng số của một aldehyde là 0,50. Hydrate nằm cao bao nhiêu, và dạng nào chiếm phần lớn hơn?
4. Bạn của bạn nói: "Methanal trong nước là hỗn hợp của một chất khí và một chất lỏng." Thật ra nó là gì?
5. Vì sao nói "nhóm methyl thì lớn" vẫn chưa đủ để giải thích sự khác nhau giữa methanal và ethanal?
:::

::: figure fig:add-check-glass {fig=o2-02-check-which-glass width=1}
Ba cốc, mỗi cốc hai mươi phân tử, và ba phân tử. Chấm đặc là một hydrate.
:::
