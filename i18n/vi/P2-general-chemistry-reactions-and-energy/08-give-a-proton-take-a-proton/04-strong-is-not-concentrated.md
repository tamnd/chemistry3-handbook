---
title: Mạnh không phải là đặc
source: content/P2-general-chemistry-reactions-and-energy/08-give-a-proton-take-a-proton/04-strong-is-not-concentrated.md
source_hash: d83a913e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tưởng tượng hai cái chai mở nắp đứng cạnh nhau, mỗi chai một lít. Đây là một thí nghiệm trên giấy. Một chai đựng giấm, có \qty{0.83}{mol/L} acetic acid. Chai kia đựng hydrochloric acid, đã pha loãng bằng nước cho đến khi pH bằng pH của giấm, 2,42. Giấy pH không phân biệt được hai chai, và nước bắp cải cũng không.

Baking soda thì phân biệt được. Nó nhận proton, mỗi đơn vị $\ce{NaHCO3}$ một proton. Trong tưởng tượng, ta cho nó rơi vào từng chút một, cho đến khi không còn sủi bọt nữa. Chai hydrochloric acid hết acid sau \qty{0.32}{g}, chưa đến một phần mười thìa cà phê. Chai giấm thì cứ thế mãi, và nó cần đến \qty{70}{g}. Hai chai có cùng pH, mà một chai có lượng acid gấp 220 lần chai kia. Số acid ấy đã trốn ở đâu?

## Phần lớn còn chưa phản ứng {#sec:pro-same-ph}

pH đếm những proton *lúc này* đang ở trên nước. Nó không thấy những proton còn ở nhà, trên phân tử acid của mình. @fig:pro-same-ph-two-bottles vẽ một mẫu lấy từ mỗi chai, không vẽ nước.

::: figure fig:pro-same-ph-two-bottles {fig=p2-08-same-ph-two-bottles width=1}
Hai dung dịch có cùng pH. Với mỗi ion oxonium, giấm có 218 phân tử acetic acid còn nguyên. Hydrochloric acid không có phân tử nào. Nước không được vẽ. Các con số lấy từ @sec:pro-by-hand.
:::

Trong mỗi hộp có một ion oxonium. Ở hộp bên trái chỉ có thế, cùng với ion chloride mà nó để lại. Ở hộp bên phải, nó đứng giữa một đám đông phân tử còn nguyên, mỗi phân tử có proton của mình. Lấy proton tự do duy nhất ấy đi, thì một phân tử khác lại cho ra một proton. Vì vậy cuối cùng baking soda lấy hết proton của cả đám đông, còn giấy pH thì chẳng bao giờ biết có đám đông ở đó.

Chương 2 đã thấy điều này với một bóng đèn. Đèn sáng với hydrochloric acid, nhưng mờ với acetic acid cùng nồng độ, vì ít phân tử đã tạo ra ion.

## Hai câu hỏi, không phải một {#sec:pro-two-questions}

Về một acid trong nước, bạn có thể hỏi hai điều.

Có bao nhiêu acid? Câu trả lời là một nồng độ $c$, tính bằng mol/L. Nó đếm tất cả acid đã cho vào, còn nguyên hay đã phân li. Dung dịch có $c$ lớn là dung dịch [đặc]{.idx}, dung dịch có $c$ nhỏ là dung dịch [loãng]{.idx}. Bạn thay đổi được $c$ bằng một bình nước.

Bao nhiêu phần của acid đã cho đi proton? Câu trả lời là một phân số, độ phân li $\alpha$ của Chương 5. Trong một [acid mạnh]{.idx}, tất cả đã cho, nên $\alpha = 1$. Trong một [acid yếu]{.idx}, chỉ một phần đã cho. Đây là tính chất của phân tử, và không bình nước nào làm cho một acid yếu thành mạnh. @fig:pro-strong-weak-grid vẽ bốn trường hợp.

::: figure fig:pro-strong-weak-grid {fig=p2-08-strong-weak-grid width=1}
Hai câu hỏi tạo ra bốn ô. Đi sang phải thì có nhiều acid hơn. Đi xuống dưới thì phần đã phân li nhỏ hơn. Nước không được vẽ. Acid yếu ở đây là acid tưởng tượng. Nó phân li nhiều hơn acetic acid rất xa, để bạn đếm được.
:::

Trong lời nói hằng ngày, người ta hay gọi một chai acid rất đặc là "acid mạnh". Ở đây chữ *mạnh* chỉ nói về hàng của @fig:pro-strong-weak-grid, không bao giờ nói về cột. Hãy so sánh hai ô mà nhiều người lẫn lộn. Ô acid mạnh mà loãng có năm ion oxonium, và ô acid yếu mà đặc cũng có năm. pH bằng nhau, nhưng chai thì khác nhau.

Hãy nhìn cột loãng rồi nhìn cột đặc. Ở ô acid yếu và loãng, 40 phần trăm đã phân li, còn ở ô yếu và đặc là 20 phần trăm. Vậy phần phân li cũng không phải là một con số cố định. Thế thì cái gì cố định?

## Hằng số của một acid {#sec:pro-constant}

Đó là cân bằng. Một acid $\ce{HA}$ và nước tạo nên một phản ứng như các phản ứng của Chương 5,
$$ \ce{HA(aq) + H2O(l) <=> H3O+(aq) + A-(aq)}, $$
và phản ứng này có một hằng số.

::: definition def:pro-ka (Hằng số acid) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số acid** của $\ce{HA}$ là hằng số cân bằng của phản ứng giữa nó với nước, không kể nước:
$$ K_\mathrm{a} = \frac{[\ce{H3O+}]\,[\ce{A-}]}{[\ce{HA}]}, \qquad \mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}, $$ {#eq:pro-ka}
trong đó mỗi nồng độ được chia cho \qty{1}{mol/L}. Nó phụ thuộc vào acid và vào nhiệt độ, và hầu như không phụ thuộc vào việc có bao nhiêu acid.
:::

Hãy thử với acid yếu của @fig:pro-strong-weak-grid. Trong @fig:pro-count-the-constant, các hạt của nó đứng ngay trong công thức. Ta lấy đơn vị là một hạt trong mỗi hộp. Hộp đặc cho $5 \times 5/20 = 1{,}25$, hộp loãng cho $2 \times 2/3 = 1{,}33$. Với những hạt nguyên vẹn thì không thể gần nhau hơn được. Phần đã phân li tăng gấp đôi, còn hằng số thì giữ nguyên.

::: figure fig:pro-count-the-constant {fig=p2-08-count-the-constant width=1}
Hằng số acid, đếm bằng các hạt của hai hộp. Ở tử số là các ion oxonium và các ion của base, ở mẫu số là các phân tử còn nguyên.
:::

Acetic acid có $\mathrm{p}K_\mathrm{a} = 4{,}76$ ở 25 °C [@iupac2026], nên
$$ K_\mathrm{a} = 10^{-\qty{4.76}{}} = \qty{1.74e-5}{}. $$
$K_\mathrm{a}$ nhỏ nghĩa là $\mathrm{p}K_\mathrm{a}$ lớn, cũng vì lí do như với pH. Ở đây một bậc cũng là mười lần.

Một acid yếu chỉ phân li một phần, nên phép tính phải dùng đến hằng số của nó. Phần lớn các acid là acid yếu. Các acid mạnh làm thành một danh sách ngắn: hydrochloric acid, hydrobromic acid, hydroiodic acid, nitric acid, perchloric acid, và sulfuric acid với proton thứ nhất. Mỗi acid này giữ proton kém hơn $\ce{H3O+}$. Trong nước, tất cả đều trao hết proton, nên trong nước chúng trông mạnh như nhau. Acid còn lại trong chai chính là $\ce{H3O+}$.

::: example ex:pro-strong (pH của một acid mạnh)
pH của hydrochloric acid \qty{0.020}{mol/L} là bao nhiêu? Tất cả đã phân li, nên $[\ce{H3O+}] = 0{,}020$ và
$$ \mathrm{pH} = -\log_{10} \qty{0.020}{} = \qty{1.70}{}. $$
Không có cân bằng nào phải giải. Hãy so sánh với acetic acid cùng nồng độ, có pH 3,24. Nó có số ion oxonium ít hơn 34 lần.
:::

::: example ex:pro-very-dilute (Một acid mạnh mà gần như không có)
Hydrochloric acid được pha loãng đến \qty{1.0e-8}{mol/L}. pH có phải là 8 không? Nếu thế thì ta đã làm ra một base bằng cách thêm nước vào một acid. Sai ở đâu?

Ta đã quên nước. Nước mang đến lượng oxonium nhiều hơn acid này khoảng mười lần. Gọi $c$ và $h$ là số mol/L của acid và của oxonium. Các điện tích phải cân bằng, nên $h = c + [\ce{OH-}]$, và $[\ce{OH-}] = K_\mathrm{w}/h$:
$$ h = c + \frac{K_\mathrm{w}}{h} \quad\Rightarrow\quad h^2 - c\,h - K_\mathrm{w} = 0. $$
Nghiệm dương là
$$ h = \frac{c + \sqrt{c^2 + 4K_\mathrm{w}}}{2} = \frac{\qty{1.0e-8}{} + \sqrt{(\qty{1.0e-8}{})^2 + 4 \times \qty{1.0e-14}{}}}{2} = \qty{1.05e-7}{}, $$
và pH là 6,98. Con số này kém 7 một chút xíu, đúng như ta dự đoán với một lượng acid rất nhỏ. Phần của nước trở nên quan trọng khi $c$ nhỏ hơn khoảng \qty{1e-6}{mol/L}. Trên mức đó, bạn có thể bỏ qua nó. @fig:pro-very-dilute cho thấy chỗ mà acid nhường vai cho nước.
:::

::: figure fig:pro-very-dilute {fig=p2-08-very-dilute width=1}
pH của hydrochloric acid khi được pha loãng dần dần, tính ở 25 °C. Nếu không kể các ion của nước thì đường thẳng sẽ đi thẳng sang phía base. Hai chấm thuộc về @ex:pro-very-dilute.
:::

## Lời dự đoán được phân xử {#sec:pro-settled}

::: example ex:pro-vinegar-hcl (Giấm và hydrochloric acid)
Giấm có \qty{0.83}{mol/L} acid thì có pH 2,42. Hydrochloric acid ở nồng độ nào có cùng pH ấy?

Acid mạnh phân li hết, nên nồng độ của nó cũng là nồng độ oxonium:
$$ c = 10^{-\qty{2.42}{}} = \qty{0.0038}{}, $$
tính bằng mol/L. Tỉ số là
$$ \frac{\qty{0.83}{}}{\qty{0.0038}{}} = 218, $$
tức là khoảng 220. Chai hydrochloric acid chứa chưa đến một phần trăm lượng acid trong giấm, đúng ra là chưa đến một phần hai trăm. Ở đầu chương bạn có chọn câu trả lời này không? Phần lớn những người chọn sai nghĩ rằng pH cho biết trong chai có bao nhiêu acid.
:::

Các khối lượng baking soda ở đầu mục này từ đây mà ra. Khối lượng mol của nó là \qty{84.0}{g/mol}. Chai thứ nhất cần $\qty{0.0038}{mol} \times \qty{84.0}{g/mol} = \qty{0.32}{g}$, chai thứ hai cần $\qty{0.83}{mol} \times \qty{84.0}{g/mol} = \qty{70}{g}$ (@fig:pro-soda-for-two).

::: figure fig:pro-soda-for-two {fig=p2-08-soda-for-two width=1}
Một lít mỗi dung dịch, và lượng baking soda dùng hết acid trong đó. Diện tích hai hình vuông có tỉ lệ bằng tỉ lệ hai khối lượng.
:::

Chai nào trong hai chai làm hại da bạn nhiều hơn? Chúng có cùng pH, và trong chốc lát thì chai nào cũng gần như không gây hại. Cái làm cho chai acid ở cửa hàng hoá chất nguy hiểm là một điều thứ ba. Nó vừa mạnh *vừa* đặc, mỗi lít có lượng acid gấp vài nghìn lần chai của ta. Và chữ *yếu* cũng không hứa hẹn điều gì. Hydrofluoric acid là acid yếu, mà nó có thể ngấm qua da và làm chết người (@sec:pro-halogens). Một cái nhãn chỉ ghi "acid" không cho bạn biết gì về những điều đó. Hãy đọc xem đó là acid nào, có những lời cảnh báo gì, và nồng độ bao nhiêu.

## Với base cũng có hai câu hỏi ấy {#sec:pro-bases}

Sodium hydroxide là một [base mạnh]{.idx}. Tinh thể của nó gồm $\ce{Na+}$ và $\ce{OH-}$, và trong nước tất cả đều rời nhau ra. Dung dịch 0,020 mol/L có $\mathrm{pOH} = 1{,}70$ và pH 12,30.

Ammonia là một [base yếu]{.idx}. Nó không có sẵn hydroxide để cho. Trước hết nó phải lấy một proton của nước:

::: reaction rxn:pro-ammonia-water (Ammonia trong nước)
$$
\ce{NH3(aq) + H2O(l) <=> NH4+(aq) + OH-(aq)}
$$
:::

Hằng số của nó là [hằng số base]{.idx} $K_\mathrm{b} = [\ce{NH4+}][\ce{OH-}]/[\ce{NH3}]$. Bạn không cần thêm một bảng thứ hai cho nó.

::: derivation der:pro-pka-pkb (Một acid và base của nó dùng chung một con số) {lean="none: tích của hai phân số và một logarit"}
Lấy một cặp bất kì $\ce{HA}$ và $\ce{A-}$. Nhân hằng số của acid với hằng số của base:
$$ K_\mathrm{a} K_\mathrm{b} = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]} \times \frac{[\ce{HA}][\ce{OH-}]}{[\ce{A-}]} = [\ce{H3O+}][\ce{OH-}] = K_\mathrm{w}. $$ {#eq:pro-ka-kb}
Phần acid và phần base giản ước hết, chỉ còn lại các ion của nước. Lấy logarit và đổi dấu:
$$ \mathrm{p}K_\mathrm{a} + \mathrm{p}K_\mathrm{b} = \qty{14.00}{} \quad\text{ở 25 °C}. $$
Ta không giả thiết gì ngoài hai cân bằng ấy và cân bằng của nước, nên điều này đúng cho mọi cặp trong nước. Ở nhiệt độ khác, tổng là một giá trị $\mathrm{p}K_\mathrm{w}$ khác.
:::

Tích không đổi, nên số này tăng thì số kia giảm. Acid càng mạnh thì base của nó càng yếu. Hãy nghĩ đến một cuộc giằng co giành một proton: base nào giữ proton kém thì acid của nó cho proton giỏi. @fig:pro-pka-ruler đặt mười lăm cặp lên một cây thước.

::: figure fig:pro-pka-ruler {fig=p2-08-pka-ruler width=1}
Mười lăm acid và base của chúng ở 25 °C. Ở mỗi dòng, hai số cộng lại bằng 14. Các acid hữu cơ và methylammonium lấy từ bộ dữ liệu của IUPAC [@iupac2026]. Các chất khác được tính từ bảng năng lượng Gibbs của NBS [@wagman1968]. Ở đó giá trị 0,51 được ghi là gần đúng. Các acid mạnh nằm dưới cây thước.
:::

Ở đầu dưới, các base yếu đến mức không làm gì trong nước. Chloride, base của $\ce{HCl}$, còn thấp hơn nữa, và nước muối trung tính. Ở đầu trên là phosphate, một base gần tốt bằng hydroxide. Carbonate, tức là soda giặt, nằm dưới nó không xa.

Cây thước còn cho biết một phản ứng đi theo chiều nào. Một acid cho proton sang mọi base đứng *trên* dòng của nó. Acetic acid ở 4,76 cho hydrogencarbonate ở 6,37, và vì thế giấm với baking soda sủi bọt. Nó không cho chloride, nên muối ăn trong giấm chẳng gây ra điều gì.

::: check chk:strong-is-not-concentrated
1. Một chai có 0,001 mol/L nitric acid, chai khác có 5 mol/L acetic acid. Acid nào mạnh, và dung dịch nào đặc?
2. Trong một hộp, bạn đếm được 8 phân tử còn nguyên của một acid, 4 ion oxonium và 4 ion $\ce{A-}$. Bao nhiêu phần đã phân li? Hãy thêm nước cho đến khi hộp lớn gấp ba. Số phân tử còn nguyên tăng hay giảm?
3. $\mathrm{p}K_\mathrm{a}$ của $\ce{NH4+}$ là 9,25. $K_\mathrm{b}$ của ammonia bằng bao nhiêu?
4. Sodium acetate, $\ce{CH3COONa}$, làm cho nước có tính acid, tính base, hay không làm gì?
:::

Suốt mục này ta đã dùng pH của giấm mà coi như có sẵn. Sau mục tiếp theo, bạn tự tính được nó từ 0,83 và 4,76.
