---
title: Cơ và lactate
source: content/B2-metabolism-and-bioenergetics/06-fermentation/03-muscle-and-lactate.md
source_hash: a1a3f0c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Cơ cũng có hai pyruvate và hai khay đầy như thế. Nó bỏ qua bước thứ nhất của nấm men. Không có khí nào rời đi. Hydride đến thẳng pyruvate.

## Một bước là đủ {#sec:fer-one-step}

Enzyme ở đây là *lactate dehydrogenase*. Nhóm C=O ở giữa pyruvate nhận hydride trên carbon và một H⁺ trên oxygen (@fig:fer-one-step):

$$ \ce{CH3COCOO- + NADH + H+ -> CH3CH(OH)COO- + NAD+} \qquad \Delta G^{\circ\prime} = -\qty{25.1}{}\ \text{kJ/mol} $$ {#eq:fer-lactate-step}

::: figure fig:fer-one-step {fig=b2-06-one-step-to-lactate width=1}
Một bước từ pyruvate đến lactate. Hydride đến từ cái khay, còn H⁺ đến từ một nhóm acid của enzyme. Hãy so sánh với @fig:fer-hydride. Động tác vẫn thế.
:::

Ai làm việc này? Cơ khi chạy nước rút, và hồng cầu thì làm suốt ngày, vì nó không có ti thể. Vi khuẩn trong sữa chua cũng làm. Tất cả đều có lí do tốt: bước này ngắn, và không mất nguyên tử carbon nào.

Hãy cộng bước này hai lần vào @eq:gly-net:

$$ \ce{C6H12O6} + 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} \to \ce{2CH3CH(OH)COO-} + 2\,\text{ATP}^{4-} + \ce{2H2O} $$ {#eq:fer-lactate}

::: example ex:fer-lactate (Nó rơi bao xa?)
Ở điều kiện chuẩn và pH 7, đường phân cùng 2 ATP của nó xuống 74,0 kJ/mol cho mỗi glucose. *Đến lactate thì cú rơi là bao nhiêu? Nếu không làm ra ATP nào thì là bao nhiêu?*

*Lời giải.* Có hai lactate được làm ra, vậy
$$ -\qty{74.0}{} + 2 \times (-\qty{25.1}{}) = -124\ \text{kJ/mol}. $$
Hai ATP giữ $2 \times 30{,}5 = 61$ kJ/mol, phần đáng lẽ cũng rơi. Không có chúng, đường từ glucose đến lactate xuống $-124 - 61 = -185$ kJ/mol.

*Kiểm tra.* Electron: 24 trong glucose, và $2 \times 12$ trong lactate. Carbon: 6 và $2 \times 3$. Không khay nào còn dư.
:::

*Một ghi chú bên lề.* Trong cuốn này, chúng tôi viết −25,1 kJ/mol cho bước cuối. Khi ấy hằng số của nó ở 25 °C là $K' = e^{25{,}1/2{,}479} = 2{,}5 \times 10^4$. Đừng từ đó mà đọc ra rằng tế bào chỉ có lactate và không có pyruvate. Trong thương số còn có cả các khay. Với một nghìn khay rỗng cho mỗi khay đầy, hai bên nằm nghỉ khi có vài chục lactate cho một pyruvate.

## Hãy đếm H⁺ {#sec:fer-count-protons}

Có thể bạn đã nghe rằng chạy hết sức thì sinh ra "acid lactic", và acid ấy đến từ đường. Hãy lấy bút chì và tìm H⁺ trong @eq:fer-lactate. Không có. Bên trái không, bên phải cũng không.

::: example ex:fer-no-proton (Acid từ đâu đến?)
*Hãy dùng các điện tích để cho thấy @eq:fer-lactate không cần H⁺. Rồi để tế bào dùng hai ATP, và cộng lại.*

*Lời giải.* Điện tích ở bên trái là $2(-3) + 2(-2) = -10$. Ở bên phải là $2(-1) + 2(-4) = -10$. Chúng bằng nhau, vậy không thiếu H⁺ nào (@fig:fer-charges).

Bây giờ cơ làm việc và dùng cả hai ATP. Đó là @eq:adp-hydrolysis, hai lần:
$$ 2\,\text{ATP}^{4-} + \ce{2H2O} \to 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} + \ce{2H+}. $$
H⁺ đây rồi, mỗi ATP một cái. Tổng của hai dòng là
$$ \ce{C6H12O6 -> 2CH3CH(OH)COO- + 2H+}. $$

*Kiểm tra.* Điện tích của tổng: 0 ở bên trái, và $-2 + 2 = 0$ ở bên phải.
:::

::: figure fig:fer-charges {fig=b2-06-charges-on-both-sides width=1}
Mỗi ion với điện tích của nó. Hai vế của @eq:fer-lactate có cùng một tổng, nên không có chỗ cho H⁺ nào.
:::

Hãy đi theo H⁺ dọc con đường. Với mỗi glucose, bước 1 và bước 3 của đường phân mỗi bước thả ra một, và bước 6 thả ra hai. Bước 10 thu vào hai. Vậy đến pyruvate thì dư hai, và bước cuối thu vào hai cái ấy. Bước cuối làm tế bào *bớt* acid, chứ không acid thêm.

Còn cơ bị chua thì sao? Cả hai dòng cùng đúng một lúc (@fig:fer-where-acid). Chừng nào ATP được làm ra nhanh bằng tốc độ dùng nó, thì mỗi glucose cho hai lactate và hai H⁺. Đọc tổng thì acid đến cùng với lactate. Đọc từng bước thì acid đến từ ATP được dùng. *Phép đếm không cho bạn biết bước nào phải chịu lỗi*, vì trong một cơ như thế, không có cái này thì cũng không có cái kia.

::: figure fig:fer-where-acid {fig=b2-06-where-the-acid-comes-from width=1}
Hai cái hộp và một tổng. Trong hộp bên trái, đường trở thành lactate và không có H⁺ nào hiện ra. Trong hộp bên phải, ATP được dùng và hai H⁺ hiện ra. Cơ chạy cả hai.
:::

## Một cuộc tranh cãi giữa những cuốn sách hay {#sec:fer-the-quarrel}

Người ta đã tranh luận chuyện này nhiều năm. Năm 2004, Robergs và hai đồng nghiệp viết rằng không có gì chống đỡ cho câu nói làm ra lactate khiến cơ bị acid. Theo họ, H⁺ đến khi ATP được dùng, và bước lactate thì giúp tế bào [@robergs2004]. Năm sau, một bài trả lời xuất hiện trên cùng tạp chí. Tựa của nó nói rằng acid lactic vẫn là nguyên nhân thật [@boning2005]. Chúng tôi chỉ đọc được phần tóm tắt của bài thứ nhất và chỉ cái tựa của bài thứ hai.

Năm 2021, Robergs trở lại chuyện này. Ông viết rằng một phần lời phê bình đã đúng, và ông đếm lại với nhiều phản ứng hơn hẳn [@robergs2021]. Trong tế bào thật, các ion không phải là số nguyên. Ở pH 7, phosphate là hỗn hợp của $\ce{HPO4^2-}$ và $\ce{H2PO4-}$, magnesium ngồi trên ATP, và phosphocreatine thu vào H⁺ khi nó cho nhóm của mình đi.

Bạn mang được gì về nhà? Ba câu sau vẫn đúng, dù bạn mở cuốn sách nào:

- Ở pH của tế bào, sản phẩm là ion, tức là lactate. Cứ một nghìn ion thì có khoảng một phân tử acid lactic.
- Bước từ pyruvate đến lactate thu vào một H⁺.
- Từ đường đến lactate, *khi ATP đã được dùng*, mỗi lactate cho một H⁺.

::: check chk:fer-the-acid
@fig:fer-check-acid có ba quá trình viết thành các dòng ion. H⁺ đã được lược đi.

1. Từ các điện tích, hãy tìm H⁺ cho mỗi dòng.
2. Dòng nào làm nước acid thêm, và dòng nào làm nó bớt acid?
3. Một cơ làm ra 10 mmol lactate và dùng hết số ATP đến cùng với nó. Có bao nhiêu mmol H⁺ hiện ra?
4. Trong một hồng cầu, có ai đó chặn việc dùng ATP, nhưng đường vẫn đi đến lactate trong chốc lát. Trong lúc ấy, tế bào có bị chua không?
:::

::: figure fig:fer-check-acid {fig=b2-06-check-the-acid width=1}
Cho @chk:fer-the-acid. Ba dòng ion. Chỗ của H⁺ để trống.
:::
