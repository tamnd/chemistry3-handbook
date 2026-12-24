---
title: Mỗi thứ một nửa
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/01-half-of-each.md
source_hash: 2698f605
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy hai chất lỏng gần như là anh em sinh đôi trên giấy: 1,2-dibromoethane và 1,2-dibromopropane. Chất thứ hai có thêm một nhóm $\ce{CH2}$. Năm 1900, ở Leipzig, Jan von Zawidzki giữ chúng ở 85,05 °C trong một dụng cụ kín và đọc áp suất của hơi [@zawidzki1900]. Chất thứ nhất cho 172,6 mmHg, chất thứ hai cho 127,2 mmHg. Rồi ông trộn chúng. Cả hai đều độc, nên đây là việc của phòng thí nghiệm.

Trong một hỗn hợp của ông, 52,6 % số phân tử là dibromopropane. Phần của nó trong hơi có áp suất 67,7 mmHg. Đó là 53 % của 127,2. Chất kia, với 47,4 % số phân tử, cho 81,9 mmHg, và đó là 47 % của 172,6. Một nửa số phân tử, một nửa áp suất. Ông đã đo 17 hỗn hợp của hai chất này, và @fig:mix-ideal-lines có đủ cả.

::: figure fig:mix-ideal-lines {fig=p3-10-ideal-lines width=1}
Hai chất lỏng giống nhau ở 85,05 °C. Các chấm là giá trị đo được [@zawidzki1900, Table 30]. Ba đường thẳng chỉ cần áp suất của hai chất lỏng tinh khiết: mỗi phần đi thẳng từ không đến áp suất của chất lỏng tinh khiết, còn áp suất chung là tổng của chúng.
:::

## Số phân tử có thể ra đi ít hơn {#sec:mix-fewer-leave}

Các phân tử làm gì? Hãy nhìn bề mặt của chất lỏng trong @fig:mix-fewer-can-leave. Trong B tinh khiết, mỗi chỗ ở bề mặt có một phân tử B, và thỉnh thoảng một phân tử trong số đó có đủ năng lượng để ra đi. Khi một nửa số chỗ có A thì chỉ còn một nửa số B đứng sẵn ở đó. Vậy mỗi giây, số B ra đi chỉ còn một nửa.

Đường về thì không thay đổi. Một phân tử B rơi từ hơi xuống có thể đáp vào bất cứ chỗ nào, trên một A hay trên một B. Vì thế, số phân tử trở về chỉ phụ thuộc vào việc trong hơi có đông B hay không, tức là vào áp suất $p_\mathrm{B}$ của nó. Số ra đi còn một nửa. Vậy khi cân bằng, số trở về cũng phải còn một nửa, và áp suất của B phải bằng một nửa.

::: figure fig:mix-fewer-can-leave {fig=p3-10-fewer-can-leave width=1}
Bề mặt của B tinh khiết và của một hỗn hợp có một nửa là B. Ở bề mặt có ít B hơn, nên ít B ra đi hơn. Một B trở về thì đáp vào đâu cũng được, nên chỉ cần một nửa áp suất là đủ để đưa về chừng ấy.
:::

::: misconception mis:mix-lid (Các chất lạ chặn đường ra)
*"Các hạt tan nằm ở bề mặt như một cái nắp, vì thế chất lỏng khó bay hơi hơn."*

Một cái nắp thì chặn cả hai chiều. Nó sẽ giữ lại các phân tử đi ra và cả các phân tử đi vào, và khi ấy cân bằng vẫn ở đúng áp suất cũ. Chỉ có thời gian chờ là dài hơn. Áp suất giảm là vì có ít chỗ hơn để một phân tử có thể ra đi, trong khi chỗ nào cũng vẫn nhận được một phân tử trở về. Các áp suất đo được cũng nói như vậy: một phân tử lạ to làm áp suất giảm đúng bằng một phân tử lạ nhỏ, nếu bạn đếm số phân tử (@sec:mix-twelve-solvents).
:::

::: law law:mix-raoult (Định luật Raoult) {evidence=lab:mix-zawidzki lean="none: một định luật tự nhiên đúng ở một giới hạn; bằng chứng là bảng số năm 1900"}
Ở trên một hỗn hợp lỏng cân bằng với hơi của nó, áp suất của B bằng áp suất hơi của B tinh khiết nhân với phần mol của B trong chất lỏng:
$$ p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*. $$ {#eq:mix-raoult}
Đây là **định luật Raoult**. Nó đúng với mọi $x_\mathrm{B}$ khi các phân tử giống nhau, và đúng với mọi hỗn hợp khi $x_\mathrm{B}$ gần bằng 1.
:::

Dấu sao có nghĩa là "tinh khiết". Chữ $x$ luôn là phần mol trong chất lỏng, còn cho hơi thì chúng tôi viết $y$. Hai đại lượng ấy không giống nhau, như bạn sẽ thấy ngay.

## Hơi thì giàu hơn {#sec:mix-richer}

Hai phần cộng lại thành áp suất mà áp kế chỉ. Với hai chất A và B có $x_\mathrm{A} + x_\mathrm{B} = 1$, nó là

$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + x_\mathrm{B}\,p_\mathrm{B}^* = p_\mathrm{B}^* + x_\mathrm{A}\,(p_\mathrm{A}^* - p_\mathrm{B}^*), $$ {#eq:mix-total}

một đường thẳng đi từ chất lỏng tinh khiết này đến chất lỏng tinh khiết kia. Trong hơi, áp suất của mỗi chất khí là phần của nó trong áp suất chung, nên phần mol của A ở đó là

$$ y_\mathrm{A} = \frac{p_\mathrm{A}}{p} = x_\mathrm{A}\,\frac{p_\mathrm{A}^*}{p}. $$ {#eq:mix-vapour}

Nếu A là chất lỏng dễ bay hơi hơn thì $p_\mathrm{A}^*$ lớn hơn $p$, và $y_\mathrm{A}$ lớn hơn $x_\mathrm{A}$. Hơi giàu chất dễ bay hơi hơn chất lỏng. Chỉ cần thế là đủ để tách hai chất lỏng bằng cách đun sôi: hứng lấy hơi, làm nó hoá lỏng, rồi lại cho nó bay hơi. @fig:mix-richer-vapour cho thấy các bậc ấy. Tập F2 làm điều đó bằng đồ thuỷ tinh, còn T2 làm bằng một cái tháp.

::: example ex:mix-two-bromides (Ở trên hỗn hợp có gì?)
Chất lỏng có phần mol $x_\mathrm{A} = 0{,}5263$ của dibromopropane, A, ở 85,05 °C. Hai chất lỏng tinh khiết có $p_\mathrm{A}^* = \qty{127.2}{mmHg}$ và $p_\mathrm{B}^* = \qty{172.6}{mmHg}$. Áp suất là bao nhiêu, và trong hơi có gì?

Hai phần là
$$ p_\mathrm{A} = x_\mathrm{A}\,p_\mathrm{A}^* = \qty{66.9}{mmHg}, $$
$$ p_\mathrm{B} = (1 - x_\mathrm{A})\,p_\mathrm{B}^* = \qty{81.8}{mmHg}. $$

Cộng lại, chúng cho $p = p_\mathrm{A} + p_\mathrm{B} = \qty{148.7}{mmHg}$, và hơi có
$$ y_\mathrm{A} = \frac{p_\mathrm{A}}{p} = \qty{0.450}{}. $$

*So sánh.* Zawidzki đọc được 149,6 mmHg, và hơi của ông có 45,3 % dibromopropane. Áp suất lệch 0,6 %. Trong hơi có ít A hơn trong chất lỏng, vì A là chất khó bay hơi hơn.
:::

::: figure fig:mix-richer-vapour {fig=p3-10-richer-vapour width=0.9}
Chất lỏng và hơi của một hỗn hợp lí tưởng, tính cho hai chất lỏng trong @ex:mix-two-bromides. Đi ngang từ đường của chất lỏng sang đường của hơi, làm hơi ấy hoá lỏng, rồi lại đi ngang. Mỗi bậc có nhiều hơn chất lỏng dễ bay hơi.
:::

## Một chất lạ không bay hơi {#sec:mix-twelve-solvents}

Bây giờ hãy để chất lạ là đường. Áp suất hơi của nó nhỏ đến mức không đo được, nên tất cả hơi đều là nước. Đặt $x_\mathrm{A} = 1 - x_\mathrm{B}$ vào @eq:mix-raoult cho dung môi A, và xem thiếu mất bao nhiêu:

$$ \frac{p_\mathrm{A}^* - p_\mathrm{A}}{p_\mathrm{A}^*} = x_\mathrm{B}. $$ {#eq:mix-lowering}

Phần áp suất bị mất chính là phần mol của chất lạ. Phương trình không hỏi chất lạ là gì. Nó hỏi có bao nhiêu phân tử lạ.

::: example ex:mix-sugar-water (Nước có đường ở trong)
Bạn hoà tan 100 g đường vào 500 g nước ở 25 °C. Áp suất hơi của nước giảm bao nhiêu?

Các lượng chất là $n_\mathrm{B} = \qty{100}{g}/\qty{342.3}{g/mol} = \qty{0.2921}{mol}$ đường và $n_\mathrm{A} = \qty{500}{g}/\qty{18.015}{g/mol} = \qty{27.75}{mol}$ nước. Phần mol của đường là
$$ x_\mathrm{B} = \frac{n_\mathrm{B}}{n_\mathrm{A} + n_\mathrm{B}} = \qty{0.0104}{}. $$

Nước tinh khiết có $p_\mathrm{A}^* = \qty{3.17}{kPa}$ [@linstrom2026]. Nó giảm
$$ x_\mathrm{B}\,p_\mathrm{A}^* = \qty{0.033}{kPa}. $$

*Thế có nhiều không?* Đường nặng bằng một phần năm nước, mà áp suất chỉ giảm một phần trăm. Phân tử đường nặng, nên có ít phân tử. Một phần trăm ấy đủ để dời một điểm đông đặc và để đẩy nước qua thành của một tế bào. Đó là chuyện của Chương 11.
:::

François-Marie Raoult tìm ra quy tắc này với những chất lỏng như thế. Năm 1887, ông so mười hai dung môi, từ nước đến ether, mỗi dung môi hoà tan vài chất. Với mỗi dung môi, ông cho biết phần áp suất bị mất khi 1 phân tử tan trong 100 phân tử dung môi [@raoult1887]. Mỗi giá trị ấy là trung bình của nhiều chất, có phân tử nhỏ và có phân tử lớn, và trong cùng một dung môi chúng cho gần như cùng một con số. Các giá trị đi từ 0,0096 với ether đến 0,0109 với chloroform, trung bình là 0,0105. Phương trình của ta nói $1/101 = 0{,}0099$. Một phân tử carbon tetrachloride nặng hơn tám lần một phân tử nước, mà cả hai đứng trong danh sách này với hai con số gần như nhau, 0,0105 và 0,0102.

Ngay từ hồi ấy đã có ngoại lệ. Vài chất chỉ làm áp suất giảm bằng một nửa mức mong đợi. Raoult hiểu đó là dấu hiệu cho thấy các phân tử của chúng đi thành từng đôi, nên số hạt chỉ còn một nửa. Ông đã đếm các hạt bằng một cột thuỷ ngân.

## Định luật nói gì về sức đẩy {#sec:mix-push}

Chỉ bốn dòng là đủ để một định luật về áp suất thành một định luật về năng lượng. Hơi là người đưa tin.

::: derivation der:mix-raoult-to-mu (Thế hoá học trong một hỗn hợp lí tưởng) {lean="none: một phép tính ngắn từ thế hoá học của khí lí tưởng và điều kiện cân bằng"}
Ta cần $\mu_\mathrm{B}$ trong chất lỏng. Chất lỏng cân bằng với hơi của nó, và hơi đủ loãng để coi là khí lí tưởng.

*Bước 1. Đặt chất lỏng và hơi cạnh nhau.* Xét chung thì không có gì thay đổi, vậy sức đẩy của B ở hai bên bằng nhau. Trong hơi, ta đã biết nó:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$

*Bước 2. Làm như vậy với B tinh khiết ở cùng nhiệt độ.* Hơi của nó có áp suất $p_\mathrm{B}^*$:
$$ \mu_\mathrm{B}^* = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}^*}{p^\circ}. $$

*Bước 3. Trừ đi.* Giá trị chuẩn là của chất khí và ở hai dòng đều như nhau, nên nó mất đi. Hiệu của hai logarit là logarit của thương, và $p^\circ$ cũng mất đi:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln\frac{p_\mathrm{B}}{p_\mathrm{B}^*}. $$ {#eq:mix-mu-from-pressure}

*Bước 4. Dùng định luật Raoult.* Thương của hai áp suất là $x_\mathrm{B}$:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}. $$ {#eq:mix-ideal-mu}

Phép tính này có thể sai ở đâu? Bước 3 chỉ cần hơi loãng, và ở vài trăm mmHg thì sai số nhỏ. Bước 4 cần định luật Raoult, và đó là chỗ yếu. Vậy hãy nhớ @eq:mix-mu-from-pressure: nó đúng với mọi hỗn hợp, và ta sẽ dùng nó khi định luật không còn đúng.
:::

Ta đã bỏ qua một điều nhỏ. B tinh khiết và hỗn hợp chịu hai áp suất hơi khác nhau, mà áp suất làm $\mu$ của một chất lỏng thay đổi một chút. @ex:mix-ice-under-load sẽ cho thấy ít đến mức nào.

::: definition def:mix-ideal-solution (Dung dịch lí tưởng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một hỗn hợp là một **dung dịch lí tưởng** khi mỗi chất trong đó có thế hoá học $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}$ ở mọi thành phần.
:::

Logarit của một số nhỏ hơn 1 là số âm. Vậy trong một hỗn hợp lí tưởng, một chất luôn đứng thấp hơn so với khi nó là chất lỏng tinh khiết, và với chất nào cũng thấp hơn cùng một mức: với $x_\mathrm{B} = 0{,}5$ ở 25 °C, đó là 1,72 kJ/mol. Không có lực nào kéo nó xuống. Trong hỗn hợp có nhiều cách hơn để xếp các phân tử, và ở Chương 7, một chất khí trong hỗn hợp cũng có đúng số hạng ấy. @fig:mix-three-views-solution cho thấy một hỗn hợp như thế qua ba cách nhìn.

::: figure fig:mix-three-views-solution {fig=p3-10-three-views-solution width=1}
Một hỗn hợp lí tưởng qua ba cách nhìn: cái đứng trên bàn, điều các phân tử làm, và độ cao của mỗi chất. Cả hai chất đều đã xuống khỏi chất lỏng tinh khiết của mình cùng một mức 1,72 kJ/mol.
:::

Vì sao hai chất bromide của ta nghe lời, và những cặp nào khác cũng sẽ nghe lời? Hãy nhìn một phân tử và các láng giềng của nó (@fig:mix-what-ideal-means). Bắt đầu với trường hợp đơn giản nhất: A giữ B chặt bằng A giữ A, và bằng B giữ B. Khi ấy một phân tử không biết ai đang đứng cạnh mình, và nó cần cùng một năng lượng để ra đi, dù là từ chất lỏng tinh khiết hay từ hỗn hợp. Hai loại cặp giống nhau không nhất thiết phải bằng nhau, và với hai chất bromide của ta thì chúng không bằng nhau. Chỉ cần một cặp khác loại giữ nhau chặt bằng trung bình của hai cặp cùng loại. Khi đó chỉ còn lại việc đếm chỗ, và đó là định luật. Các phân tử cũng phải to gần bằng nhau, để phân tử này thế được chỗ phân tử kia. Hai chất bromide chỉ khác nhau một $\ce{CH2}$ thì khá gần với điều đó.

::: figure fig:mix-what-ideal-means {fig=p3-10-what-ideal-means width=1}
Lí tưởng không có nghĩa là "không có lực". Trái: A tinh khiết. Giữa: B tinh khiết. Phải: hỗn hợp. Đây là trường hợp đơn giản nhất: mọi cặp đều giữ nhau chặt như nhau, nên một phân tử cần cùng một năng lượng để ra đi. Nói chung, cặp khác loại giữ nhau bằng trung bình của hai cặp cùng loại.
:::

## Phép thử đầu tiên {#sec:mix-first-test}

Bây giờ đến điều bạn đã dự đoán. Chloroform và acetone ở 35,17 °C không phải là anh em sinh đôi. Chúng có nghe lời không?

::: example ex:mix-chloroform-acetone (Nửa chloroform, nửa acetone)
Chất lỏng có $x_\mathrm{A} = 0{,}4934$ chloroform. Hai chất lỏng tinh khiết có $p_\mathrm{A}^* = \qty{293.1}{mmHg}$ và $p_\mathrm{B}^* = \qty{344.5}{mmHg}$. Định luật Raoult cho áp suất chung
$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + (1 - x_\mathrm{A})\,p_\mathrm{B}^* = \qty{319.1}{mmHg}. $$

Zawidzki đo được 111,6 mmHg chloroform và 143,9 mmHg acetone [@zawidzki1900]. Áp suất chung đo được là $p_\mathrm{m} = \qty{111.6}{mmHg} + \qty{143.9}{mmHg} = \qty{255.5}{mmHg}$. Như thế là kém điều định luật nói một phần năm.
:::

Áp suất của hỗn hợp còn thấp hơn cả áp suất của hai chất lỏng tinh khiết. Đoán ở giữa 293 và 344 là một cách đoán hay, và nó sai 64 mmHg. Trong hỗn hợp này, mỗi phân tử bị giữ chặt hơn khi ở nhà mình. Vậy định luật Raoult không phải là định luật cho mọi hỗn hợp, và với hỗn hợp này ta cần một định luật khác.

Trước khi bỏ định luật này, hãy nhìn hai đầu của bảng. Khi có 91,8 % chloroform, áp suất của chloroform là 266,3 mmHg, mà định luật cho 269,0. Với chất gần như tinh khiết, định luật lại đúng. Điều ấy xảy ra ở cả ba hỗn hợp của Zawidzki mà chương này dùng. Mục sau nhìn vào chất kia ở trong cùng cái bình, chất có rất ít.

::: check chk:half-of-each
1. Trong @fig:mix-check-raoult, hãy đọc áp suất hơi của P tinh khiết và Q tinh khiết. Hai phần và áp suất chung ở $x_\mathrm{P} = 0{,}25$ là bao nhiêu?
2. Phần mol của P trong hơi ở trên hỗn hợp này là bao nhiêu? Nó lớn hơn hay nhỏ hơn trong chất lỏng, và bạn có thể nói điều đó trước khi tính không?
3. Một người bạn hoà tan 1 mol đường vào 99 mol nước và 1 mol glycerol vào 99 mol nước khác. Phân tử đường nặng gần gấp bốn. Ở cốc nào áp suất hơi của nước giảm nhiều hơn?
:::

::: figure fig:mix-check-raoult {fig=p3-10-check-raoult width=0.8}
Dùng cho các câu hỏi. Áp suất ở trên các hỗn hợp của hai chất lỏng P và Q nghe theo định luật Raoult, ở cùng một nhiệt độ.
:::
