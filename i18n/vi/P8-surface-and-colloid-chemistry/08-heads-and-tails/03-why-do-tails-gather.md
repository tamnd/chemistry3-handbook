---
title: Vì sao các đuôi tụ lại?
source: content/P8-surface-and-colloid-chemistry/08-heads-and-tails/03-why-do-tails-gather.md
source_hash: 622c3040
translator: agent:vi-2026-12
reviewed_by: ""
---

"Đuôi ghét nước." Câu này ngắn, dễ nhớ, và không giải thích gì cả. Hãy thử nó với một cánh cửa bị kẹt: "Cánh cửa ghét mở ra." Bạn sẽ hỏi cái gì đang giữ nó. Vậy ở đây ta cũng hỏi như thế. Trong một quả cầu, xà phòng được gì, được bao nhiêu, và ai hưởng phần ấy?

## Cái giá cho một phân tử {#sec:mcl-price}

Hãy nghĩ đến một phân tử xà phòng duy nhất, trong nước đã có các quả cầu. Nó có hai chỗ để ở: đơn lẻ trong nước, hoặc trong một quả cầu. Suốt ngày các phân tử đi từ chỗ này sang chỗ kia rồi trở lại. Ở cân bằng, bao nhiêu phân tử rời các quả cầu thì bấy nhiêu phân tử nhập vào, nên với một phân tử, không chỗ nào tốt hơn chỗ nào.

Nhưng hai chỗ ấy không giống nhau. Trong nước, phân tử của chúng ta có rất nhiều chỗ. Một lít có 55,3 mol nước và chỉ 0,0082 mol xà phòng, nên cứ 6750 phân tử thì có một phân tử xà phòng. Rộng chỗ là tự do, và tự do có giá trị (@sec:pot-solute). Quả cầu không cho chỗ rộng như thế. Nó phải cho một thứ khác đáng giá ngang vậy. Vậy cmc cho bạn biết cái giá: *lúc các quả cầu bắt đầu mà nước càng còn vắng, thì một chỗ trong quả cầu càng đáng giá.*

Bạn đã biết công cụ cho phép tính này. Đó là $\Delta G^\circ = -RT\ln K$ (@eq:ext-rule).

::: example ex:mcl-energy (Một chỗ trong quả cầu đáng giá bao nhiêu?)
*Câu hỏi.* Cmc của natri dodecyl sulfate ở 25 °C là 8,2 mmol/L [@mukerjee1971]. Một mol được bao nhiêu khi đi từ nước vào các quả cầu?

*Phần của xà phòng trong nước.*
$$ X_\mathrm{cmc} = \frac{\qty{0.0082}{mol/L}}{\qty{55.3}{mol/L}} = \qty{1.48e-4}{} . $$

*Riêng xà phòng.* $RT \ln X_\mathrm{cmc} = \qty{2.479}{kJ/mol} \times (-8{,}82) = -21{,}9$ kJ/mol.

*Natri.* Các đầu mang dấu trừ, và chúng kéo theo bạn đi kèm. Cứ một trăm ion natri thì khoảng 69 ion ở gần quả cầu đến mức đi cùng với nó. Chúng cũng bỏ chỗ rộng của mình, mà trước đó chúng có nhiều chỗ như xà phòng. Vậy bước này tốn $1{,}69$ phần tự do như thế, và chỗ trong quả cầu phải trả cho tất cả:
$$ \qty{1.69}{} \times (\qty{-21.9}{kJ/mol}) = \qty{-37}{kJ/mol} . $$

*Nhìn lại.* Con số này vào khoảng 15 lần $RT$, thước đo của sự xô đẩy trong nước ấm. Nó đủ để tụ xà phòng lại, và đủ nhỏ để mỗi phân tử lại đi được. Một liên kết giữa hai nguyên tử carbon đáng giá gấp khoảng mười lần thế, và ở 25 °C không ai lắc cho nó mở ra được.
:::

Con số 69 trên một trăm là số đo được. @sec:mcl-salt cho thấy nó từ đâu ra.

::: theorem thm:mcl-energy (Cmc là một năng lượng) {lean="none: một giới hạn khi số bạn tham gia lớn, với dung dịch lí tưởng"}
Trong một dung dịch loãng, cho $N_\mathrm{agg}$ phân tử xà phòng và $\beta N_\mathrm{agg}$ ion đối của chúng kết lại thành một quả cầu, với $N_\mathrm{agg}$ lớn. Khi đó, với một mol xà phòng đi từ nước vào quả cầu,
$$ \Delta G^\circ = RT\,\bigl(\ln X_1 + \beta \ln X_\mathrm{ion}\bigr) , $$ {#eq:mcl-step}
trong đó $X_1$ và $X_\mathrm{ion}$ là phần của xà phòng tự do và của ion đối tự do trong tất cả các phân tử của nước, tại cmc. Khi không thêm muối, cả hai đều bằng $X_\mathrm{cmc}$, và
$$ \Delta G^\circ = (1+\beta)\,RT \ln X_\mathrm{cmc} . $$ {#eq:mcl-energy}
Với một cái đầu không có điện tích thì $\beta = 0$.
:::

::: derivation der:mcl-energy (Từ một cân bằng lớn) {lean="none: giới hạn của một tổng các logarit"}
Viết quả cầu như sản phẩm của một phản ứng, với $N$ thay cho $N_\mathrm{agg}$:
$$ N\ \text{xà phòng} + \beta N\ \text{ion} \rightleftharpoons \text{quả cầu}, \qquad K = \frac{X_\text{cầu}}{X_1^{\,N}\,X_\mathrm{ion}^{\,\beta N}} . $$
Với một mol xà phòng, ta cần một phần $N$ của $-RT\ln K$:
$$ -\frac{RT}{N}\ln K = RT\,\bigl(\ln X_1 + \beta \ln X_\mathrm{ion}\bigr) - \frac{RT}{N}\ln X_\text{cầu} . $$
Số hạng cuối nhỏ khi $N$ lớn. Giả sử cứ một triệu phân tử thì có một quả cầu, nên $\ln X_\text{cầu} = -13{,}8$. Với $N = 60$, số hạng ấy là 0,23 $RT$, tức 0,6 kJ/mol, bên cạnh 37. Bỏ nó đi, và @eq:mcl-step hiện ra.
:::

Có một công dụng bạn thấy ngay. Vế trái của @eq:mcl-step cố định ở một nhiệt độ đã cho. Vậy tại cmc, tích của xà phòng tự do và ion tự do, với ion mang số mũ $\beta$, cũng cố định. Cho thêm natri vào nước thì cần ít xà phòng hơn. Chúng ta sẽ trở lại điều này ở @sec:mcl-salt.

## Nước được gì {#sec:mcl-water-gains}

Vậy một mol được 37 kJ. Chúng từ đâu đến? Có lẽ trước hết bạn đoán là các đuôi kéo nhau. Chúng có kéo, một chút, như mọi phân tử. Nhưng trước đó chúng đâu có cô đơn: trong nước, mỗi cái đuôi chạm nước ở mọi phía, và sự chạm ấy cũng là một lực kéo. Một giọt dầu nhỏ thậm chí còn loang ra trên nước sạch (@sec:wat-at-the-wall). Vậy lực kéo giữa các đuôi không phải là câu trả lời.

Hãy nhìn nước (@fig:mcl-water-gets-its-freedom).

::: figure fig:mcl-water-gets-its-freedom {fig=p8-08-water-gets-its-freedom width=1}
Hai cái đuôi trong nước, lúc rời nhau và lúc ở bên nhau. Những phân tử nước màu đậm đứng cạnh một cái đuôi và xoay được theo ít cách hơn. Khi ở bên nhau, hai đuôi có ít láng giềng như thế hơn. Những phân tử đã rời đi lại được tự do. Chúng tôi vẽ các phân tử trên mặt phẳng rồi đếm; ở đây không có gì là số đo.
:::

Một phân tử nước ở giữa khối nước có thể đưa tay theo mọi hướng, vì đâu đâu cũng có bạn. Cạnh một cái đuôi thì có một phía không có bạn. Nó giữ các liên kết của mình bằng cách xoay tay *dọc theo* cái đuôi, và nó trả giá bằng số cách xoay. Tập B1 kể toàn bộ câu chuyện và phép chứng minh với nước ấm (@def:wat-hydrophobic-effect, @sec:wat-proof). Khi hai cái đuôi nằm sát nhau, một phần nước này trở về giữa khối nước và lại có đủ mọi cách. Các đuôi hầu như không được gì. *Nước thì được.*

Vậy 37 kJ/mol phải đến từ trật tự chứ không từ nhiệt. Đó là một lời khẳng định, và ta kiểm tra được.

## Ấm và lạnh {#sec:mcl-warm-and-cold}

Làm sao đo nhiệt của một bước mà bạn không nhìn thấy? Bạn làm ấm dung dịch. Nếu một bước nhận nhiệt, nó đi xa hơn khi ấm. Nếu nó toả nhiệt, nó lùi lại (@law:keq-vant-hoff). Nếu nó không nhận cũng không toả, làm ấm không ảnh hưởng gì đến nó.

Vậy hãy xem cmc của natri dodecyl sulfate theo nhiệt độ. Đây là các giá trị của cùng một phòng thí nghiệm [@mukerjee1971].

| Nhiệt độ, °C | 10 | 20 | 25 | 30 | 40 | 50 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cmc, mmol/L | 8,67 | 8,25 | 8,16 | 8,23 | 8,60 | 9,18 | 10,16 |

Table: Các quả cầu bắt đầu ở đâu, với natri dodecyl sulfate ở bảy nhiệt độ [@mukerjee1971].

Các con số lúc đầu giảm, rồi tăng. Ở 25 °C chúng nằm dưới đáy một thung lũng. Ở đó, thay đổi nhiệt độ một chút không có tác dụng gì. Vậy ở 25 °C, *không có nhiệt* vào hay ra khi một cái đuôi đi vào quả cầu. Toàn bộ 37 kJ/mol nằm ở cột kia, $-T\Delta S$. Đó là trật tự, hay đúng hơn là sự kết thúc của trật tự: tự do cho nước.

::: figure fig:mcl-heat-and-order {fig=p8-08-heat-and-order width=1}
Bước đi từ nước vào quả cầu, tách thành nhiệt và trật tự ở ba nhiệt độ. Tổng gần như không đổi. Hai phần thì đổi nhiều, và ở 50 °C, một phần ba của phần được là nhiệt.
:::

Độ dốc ở mỗi bên thung lũng cho biết nhiệt ở các nhiệt độ khác, và @fig:mcl-heat-and-order có ba nhiệt độ. Chúng tôi tính bằng @eq:mcl-energy từ một đường cong trơn qua các giá trị, với $\beta = 0{,}69$ ở mọi nhiệt độ.

| Nhiệt độ, °C | $\Delta G^\circ$ | $\Delta H^\circ$ | $-T\Delta S^\circ$ |
| ---: | ---: | ---: | ---: |
| 10 | −35 | +7 | −42 |
| 25 | −37 | 0 | −37 |
| 50 | −40 | −13 | −27 |

Table: Bước đi vào quả cầu, tính bằng kJ/mol, do chúng tôi tính từ cmc đo được. Nhiệt đúng đến khoảng 2 kJ/mol.

Hãy đọc từng dòng. Khi lạnh, bước này *nhận* nhiệt, vậy mà nó vẫn xảy ra. Đây là trường hợp thứ ba trong bốn trường hợp của @sec:gib-four-cases: trật tự trả tiền cho nhiệt. Khi ấm, nó toả nhiệt, và phần của trật tự nhỏ đi. Một đám đông phân tử nước nóng quay cuồng đến mức cái đuôi không còn bắt chúng đứng vào hàng được nữa, nên cũng ít tự do để giành lại hơn. Nhưng khi ấy, vài phân tử nước cạnh đuôi đã mất một liên kết, và chúng lấy lại được liên kết ấy khi cái đuôi đi khỏi.

Còn tổng thì sao? Từ 10 đến 50 °C, nó đi từ −35 đến −40, dù mỗi phần đi 15 hay 20. Hai phần thay đổi ngược nhau. Bạn sẽ còn gặp điều này nhiều lần ở những nơi có nước tham gia. Nó có một cái tên, *sự bù trừ*, và nó nhắc bạn: *năng lượng Gibbs gần như không nhúc nhích không có nghĩa là phía sau nó không có gì xảy ra.*

Vậy "đuôi ghét nước" sai ở hai điểm. Cái đuôi thì không phiền gì, và ở nhiệt độ phòng, tính cả đi lẫn về, không có liên kết nào được thêm hay mất đi. Người thấy phiền là nước, và điều nó tiếc là sự tự do của mình.

## Ai kéo ngược lại? {#sec:mcl-heads-push}

Nếu một chỗ trong quả cầu tốt đến thế, vì sao toàn bộ xà phòng không vào đó ngay từ phân tử đầu tiên? Chỗ rộng trong nước là một lí do. Các đầu là lí do kia. Tất cả đều mang dấu trừ, và trong một quả cầu chúng phải đứng cạnh nhau.

Có một chất hoạt động bề mặt cho thấy đúng điều này và không gì khác. Tên nó là dimethyl dodecyl amine oxide, đuôi có 12 carbon, và cái đầu tính chung không có điện tích. Cmc của nó là 2,1 mmol/L ở 27 °C. Một acid cho cái đầu một dấu cộng. Vẫn phân tử ấy, vẫn cái đuôi ấy, thêm một proton, mà bây giờ nó cần khoảng 7 mmol/L [@mukerjee1971]. *Không có gì ngoài điện tích đã đổi, và lượng cần để các quả cầu bắt đầu tăng lên gấp ba.*

Vậy mỗi quả cầu là một cuộc đình chiến. Các đuôi đưa các phân tử lại với nhau vì nước, còn các đầu đẩy chúng ra xa nhau. Mục sau cho thấy điều gì sinh ra từ đó: một đám đông có cỡ nhất định.

::: check chk:mcl-why-tails-gather
1. Một chất hoạt động bề mặt không có điện tích có cmc bằng 0,19 mmol/L ở 25 °C. Một chỗ trong quả cầu của nó đáng giá bao nhiêu kJ/mol?
2. Ở 10 °C, bước này nhận nhiệt. Vì sao các quả cầu vẫn hình thành?
3. Một người bạn nói: "Cmc thấp nhất ở 25 °C, vậy ở đó xà phòng thích các quả cầu nhất." Hãy so với cột $\Delta G^\circ$. Bạn trả lời thế nào?
4. Hãy nhìn @fig:mcl-water-gets-its-freedom. Khi hai đuôi gặp nhau, phân tử nào được nhiều nhất: các đuôi, nước bên cạnh chúng, hay nước ở xa?
:::
