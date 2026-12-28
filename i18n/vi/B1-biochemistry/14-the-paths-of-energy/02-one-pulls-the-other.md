---
title: Phản ứng này kéo phản ứng kia
source: content/B1-biochemistry/14-the-paths-of-energy/02-one-pulls-the-other.md
source_hash: 0a268583
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong tế bào của bạn, việc đầu tiên xảy đến với glucose là nó nhận một nhóm phosphate. Việc này có ích. Bây giờ phân tử đường có hai điện tích âm, và nó không lách ngược ra ngoài qua màng được nữa (@sec:lip-ions). Nhưng có một trở ngại. Người ta nói phản ứng này "không muốn đi". Phân tử chẳng muốn gì cả, nên ta hãy nói cho đúng: cân bằng của nó nằm rất xa về phía glucose.

## Dấu phẩy trên chữ G {#sec:nrg-prime}

Các nhà hoá sinh viết một nét nhỏ cạnh kí hiệu của năng lượng Gibbs chuẩn, $\Delta G^{\circ\prime}$, và đọc là "delta G phẩy". Bạn sẽ gặp nó trong mọi bảng số của ngành này, và nó đổi nghĩa của bốn thứ.

::: remark rem:nrg-prime (Dấu phẩy đổi những gì)
- pH bằng 7. Trong trạng thái chuẩn của nhà hoá lí, H⁺ có 1 mol/L, tức là pH 0, và chẳng protein nào của tế bào sống nổi ở đó.
- Nước có hoạt độ 1 và không viết vào $Q$, H⁺ cũng thế.
- Một cái tên như "phosphate" hay "ATP" gộp mọi dạng mang điện của nó. Ở pH 7, phosphate là hỗn hợp của $\ce{H2PO4^{-}}$ và $\ce{HPO4^{2-}}$, và không ai muốn lần nào cũng phải viết ra như vậy.
- Mọi chất tan khác có 1 mol/L, như trước.

Tất cả những gì bạn đã học về $\Delta G^\circ$, $K$ và $Q$ vẫn giữ nguyên.
:::

Còn định luật thì chính là định luật ở @eq:far-gibbs-quotient, thêm dấu phẩy:

$$ \Delta G = \Delta G^{\circ\prime} + RT\ln Q. $$ {#eq:nrg-real-gibbs}

Hãy đọc từ trái sang phải. $\Delta G$ là cái đáng kể ở đây và lúc này, với các nồng độ đang có trong tế bào. $\Delta G^{\circ\prime}$ là một con số lấy từ bảng. Nó cho biết cân bằng ở đâu, và không cho biết gì khác. $RT\ln Q$ nói tế bào đang cách trạng thái chuẩn bao xa, trạng thái mà mỗi chất có 1 mol/L.

Với phân tử đường của ta, bảng ghi

$$ \text{glucose} + \text{phosphate} \to \text{glucose 6-phosphate} + \ce{H2O} \qquad \Delta G^{\circ\prime} = \qty{+13.8}{kJ/mol}. $$ {#eq:nrg-sugar}

Điều này có nghĩa gì với một tế bào có 10 mmol/L phosphate? Hằng số là $\mathrm{e}^{-13{,}8/2{,}479} = 0{,}0038$. Vậy lúc cân bằng, ứng với mỗi glucose sẽ có $0{,}0038 \times 0{,}010 = 0{,}000038$ glucose phosphate, tức là một trên 26 000. Tế bào không sống được với chừng ấy.

## Tìm cho nó một bạn ghép {#sec:nrg-partner}

::: remark rem:nrg-recall-coupled (Từ nhiệt động lực học: hai phản ứng có phần chung)
Khi sản phẩm của phản ứng này là cơ chất của phản ứng kia, hai phản ứng có thể chạy như một. Các $\Delta G$ của chúng cộng lại, các hằng số nhân với nhau (@def:cou-coupled, @eq:cou-multiply). Một phản ứng lên dốc vẫn chạy được nếu bạn ghép của nó xuống dốc nhiều hơn. Hai phản ứng *phải* có một phần chung. Không có mảnh chung thì tổng ấy chỉ là mực trên giấy.
:::

Bạn ghép ấy là ATP. Bạn đã gặp nó ở Chương 12: một base, một đường và ba nhóm phosphate xếp thành hàng. Nước có thể lấy đi nhóm cuối cùng, và khi ấy còn lại ADP, có hai nhóm.

$$ \text{ATP} + \ce{H2O} \to \text{ADP} + \text{phosphate} \qquad \Delta G^{\circ\prime} = \qty{-30.5}{kJ/mol} $$ {#eq:nrg-atp}

::: example ex:nrg-first-step (Bước đầu tiên của đường)
Hãy cộng @eq:nrg-sugar và @eq:nrg-atp. Hằng số của tổng ở 25 °C lớn bao nhiêu?

*Lời giải.* Phosphate và nước có ở cả hai vế nên bỏ đi:
$$ \text{glucose} + \text{ATP} \to \text{glucose 6-phosphate} + \text{ADP}, \qquad \Delta G^{\circ\prime} = \qty{13.8}{} - \qty{30.5}{} = \qty{-16.7}{kJ/mol}. $$
Hằng số của tổng là e luỹ thừa $16{,}7/RT$:
$$ \mathrm{e}^{\qty{16.7}{}/\qty{2.479}{}} = 840 $$

*Kiểm tra.* Các hằng số phải nhân với nhau: $0{,}0038 \times 2{,}2 \times 10^5 = 840$.
:::

::: figure fig:nrg-hill {fig=b1-14-hill-with-a-partner width=0.95}
Hai phản ứng đứng riêng, và cũng hai phản ứng ấy gộp thành một. Bước của đường đi lên, bước của ATP đi xuống nhiều hơn, và gộp lại thì đó là một lối đi xuống. Giá trị chuẩn ở pH 7 và 25 °C.
:::

Tập P3 cũng có bước này với +12 và −31, lấy từ một bảng khác, và tìm ra 2100 (@ex:cou-glucose). Con số nào đúng? Cả hai bảng đều là kết quả của công việc cẩn thận, và tổng của chúng lệch nhau 2,3 kJ/mol. Ở 25 °C, đó là một hệ số 2,5 trong hằng số. Vậy không ai nên in một hằng số như thế với ba chữ số. Còn với câu hỏi đường có nhận được phosphate hay không, 840 và 2100 nói cùng một điều.

::: figure fig:nrg-joined {fig=b1-14-joined-constant width=0.9}
Sổ sách của một phản ứng ghép. Năng lượng thì cộng, hằng số thì nhân.
:::

## Có mảnh chung, hoặc chẳng có gì {#sec:nrg-shared}

Bây giờ hãy nhìn lại điều kiện ấy, vì đây là chỗ nhiều người trượt chân nhất. Hãy hình dung một cái cốc có glucose và phosphate. Cũng trong cốc ấy, có ai cho nước cắt ATP, thật nhiều, và nhiệt toả ra. Bây giờ đường có nhận được phosphate không?

Không (@fig:nrg-not-by-heat). Nhiệt làm cái cốc ấm lên một chút, thế thôi. Cân bằng của đường không biết nhiệt từ đâu đến. Trong tế bào, lối này bị chặn hai lần, vì cả tế bào có cùng một nhiệt độ, mà nhiệt chỉ sinh công được khi nó chảy từ chỗ nóng sang chỗ lạnh.

::: figure fig:nrg-not-by-heat {fig=b1-14-not-by-heat width=1}
Bên trái, hai phản ứng nằm cạnh nhau. ATP cho nước nhóm phosphate, và đường không được gì. Bên phải, enzyme giữ cả hai, và nhóm ấy đi từ bên này sang bên kia. Chỉ bên phải mới là phản ứng ghép.
:::

Cái mà hai bên phải có chung là *nhóm* phosphate. Enzyme có một cái túi cho glucose, và cạnh đó một chỗ cho ATP. Nhóm phosphate cuối của ATP đi thẳng sang nguyên tử oxygen trên carbon 6 của đường. Không lúc nào nó được tự do. Cũng vì thế mà enzyme khép hai nửa của mình quanh phân tử đường (@sec:enz-glove): nếu túi mở, nước sẽ vào lấy mất nhóm ấy, và một ATP mất đi mà chẳng được gì.

Vậy câu "năng lượng của ATP làm phản ứng chạy" thì ngắn và hơi nguy hiểm. Nghe như có thứ gì chảy từ bên này sang bên kia, giống một dòng điện. Cái đi sang là một nhóm nguyên tử. Còn năng lượng thì nằm trong sổ sách.

Chương 10 để lại cho bạn một câu hỏi tương tự. Tế bào nối hai phân tử đường bằng cách nào, khi khắp nơi là nước và cân bằng nằm về phía các phân tử rời? Cũng bằng cách ấy: trước hết một nhóm phosphate gắn lên đường, do ATP hoặc một chất cùng họ trả, rồi về sau nó là một phần của nhóm rời tốt hơn (@sec:link-two-of-them). Còn chuỗi của protein, thứ mà nước tháo ra theo chiều xuống dốc, thì tốn khoảng 4 ATP cho mỗi gốc [@bionumberspower2026].

## Kéo từ phía trước {#sec:nrg-from-front}

Không phải bước lên dốc nào cũng có một ATP đi kèm. Hãy nhìn mười bước từ glucose đến pyruvate trong @fig:nrg-ten-steps. Mỗi bước có hai cột: con số trong bảng, và con số thật trong một tế bào hồng cầu, tính từ các nồng độ đo được [@wikipediaglycolysis2026].

::: figure fig:nrg-ten-steps {fig=b1-14-ten-steps-twice width=1}
Mười bước từ glucose đến pyruvate. Cột nhạt: giá trị chuẩn. Cột đậm: giá trị trong một tế bào hồng cầu, tính từ các nồng độ đo được. Hai loại cột không nói cùng một điều, và chỉ cột đậm cho biết một bước đi theo chiều nào.
:::

Bốn cột đậm đứng nhỉnh hơn số không: các bước 5, 7, 8 và 9. Các bước ấy có chạy ngược không? Không. Khi đường chạy xuống suốt tuyến, bước nào cũng phải nằm dưới số không, dù chỉ một chút. Bước cao nhất trong bốn bước có $+2{,}4$ kJ/mol, tức một hệ số 2,5 trong $Q$. Sai số trong các nồng độ đo được cũng có thể gây ra chừng ấy. Vậy hãy đọc các cột này là "gần cân bằng, và ta không nói được gì hơn".

Bước 4 cắt sáu nguyên tử carbon thành hai mảnh ba. Trong bảng nó có $+23{,}9$ kJ/mol. Ngọn đồi này cao hơn đồi của phân tử đường ta vừa xem, mà lại không có ATP nào tham gia. Theo bảng thì bước này gần như không chạy. Trong tế bào nó đứng ở $-0{,}2$ kJ/mol, và nó chạy. Sao lại thế được?

::: example ex:nrg-from-front (Một ngọn đồi 23,9 mà vẫn chạy)
$Q$ phải nhỏ đến đâu để bước 4 có $\Delta G = \qty{-0.23}{kJ/mol}$ ở 37 °C? Và có bao nhiêu mỗi mảnh, nếu cơ chất đứng ở 0,1 mmol/L?

*Lời giải.* Con số trong bảng là cho 25 °C. Ở đây và trong phần còn lại của chương, ta dùng nó ở 37 °C như một phép gần đúng. Từ @eq:nrg-real-gibbs với $RT = \qty{2.579}{kJ/mol}$:
$$ \ln Q = \frac{-\qty{0.23}{} - \qty{23.9}{}}{\qty{2.579}{}} = -\qty{9.36}{}, \qquad Q = \qty{8.6}{} \times 10^{-5}\ \text{mol/L}. $$
Một phân tử thành hai, nên $Q$ là tích của hai nồng độ chia cho một nồng độ. Nếu cả hai mảnh có cùng nồng độ $c$ thì $c^2 = 8{,}6 \times 10^{-5} \times 1{,}0 \times 10^{-4}$, và $c = 9{,}3 \times 10^{-5}$ mol/L.

*Kiểm tra.* Vậy cơ chất và hai mảnh đều đứng ở khoảng 0,1 mmol/L. Hỗn hợp ấy chẳng có gì lạ hay quá mức.
:::

Ở đây có hai điều cùng góp sức. Điều thứ nhất là chuyện cái thước. Với một phản ứng mà một phân tử thành hai, cân bằng dời về phía hai mảnh khi mọi thứ đều loãng. Chuẩn 1 mol/L nhiều gấp mười nghìn lần cái tế bào có, nên con số +23,9 là đúng mà lại nói với bạn rất ít. Điều thứ hai là dòng tàu. Các enzyme kế tiếp lấy các mảnh đi, và vì thế $Q$ luôn nhỏ hơn $K$. Bước này không bị đẩy từ phía sau. Nó được *kéo từ phía trước*.

Bạn đã biết điều này từ Chương 7, ở đó nó chỉ là một câu: enzyme kế tiếp lấy sản phẩm đi trước khi nó kịp quay lại. Bây giờ bạn nói được điều ấy đi xa đến đâu. Cứ giữ cho các sản phẩm thấp đi mười lần thì được 5,9 kJ/mol ở 37 °C.

Hãy nhìn các cột đậm thêm một lần nữa. Bảy cột nằm gần số không. Lúc nào các bước này cũng chạy cả hai chiều, chỉ hơn kém nhau chút ít. Chỉ có ba bước, 1, 3 và 10, là đi xuống sâu. Ba bước ấy như những thác nước trên một con sông. Nước phía trên thác không biết chuyện gì xảy ra bên dưới. Hãy nhớ ba bước này. Ở @sec:nrg-which-step, tế bào đặt phanh ở đúng những chỗ ấy.

::: check chk:one-pulls-the-other
1. @fig:nrg-check-join có ba bước với giá trị chuẩn của chúng. Ở điều kiện chuẩn, bước nào đi được với một ATP, và tổng là bao nhiêu?
2. "Bên này toả nhiệt, bên kia nhận nhiệt." Vì sao đây không phải là phản ứng ghép?
3. Ở bước 7, bảng ghi −18,9 kJ/mol, còn trong tế bào thì gần bằng không. Điều đó nói gì về $Q$?
4. Một bước có $\Delta G^{\circ\prime} = \qty{+11.8}{kJ/mol}$, và một cơ chất cho một sản phẩm. Phải giữ sản phẩm thấp đến đâu so với cơ chất để bước ấy chạy ở 37 °C?
:::

::: figure fig:nrg-check-join {fig=b1-14-check-join width=0.9}
Cho câu 1 của phần tự kiểm tra. Ba bước đi lên, và bước của ATP. Các giá trị chuẩn được đặt ra cho trang này.
:::
