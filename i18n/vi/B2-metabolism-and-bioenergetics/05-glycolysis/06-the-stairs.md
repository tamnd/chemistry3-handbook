---
title: Cầu thang
source: content/B2-metabolism-and-bioenergetics/05-glycolysis/06-the-stairs.md
source_hash: 56970a2d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bảng nói rằng bốn trong mười bước đi *lên* trong một hồng cầu sống. Một dòng khác của chính bảng ấy nói rằng tế bào chạy con đường này suốt ngày. Hai điều đó không thể cùng đúng. Trước khi đi tìm lỗi, bạn cần có cả cầu thang trước mặt.

## Cộng các bước lại {#sec:gly-add-the-steps}

::: law law:gly-sum-of-steps (Các bước cộng được với nhau) {evidence=lab:gly-ten-steps lean="none: một tổng các hiệu của một hàm trạng thái"}
Năng lượng Gibbs của các bước trên một con đường cộng lại thành năng lượng Gibbs của cả con đường. Bước nào chạy hai lần thì tính hai lần. Điều này đúng cho các giá trị chuẩn, và cũng đúng cho các giá trị trong tế bào.
:::

Lí do rất đơn giản. Bước này làm ra gì thì bước sau dùng nấy. Vậy trong tổng, mọi thứ ở giữa triệt tiêu, và chỉ còn các chất đầu và các chất cuối (@sec:cou-same-mole).

| Bước | $\Delta G'^\circ$, chuẩn | $\Delta G$, trong hồng cầu | Mấy lần |
| ---- | ---- | ---- | ---- |
| 1 | −16,7 | −33,9 | 1 |
| 2 | +1,7 | −2,9 | 1 |
| 3 | −14,2 | −18,8 | 1 |
| 4 | +23,9 | −0,2 | 1 |
| 5 | +7,6 | +2,4 | 1 |
| 6 | +6,3 | −1,3 | 2 |
| 7 | −18,9 | +0,1 | 2 |
| 8 | +4,4 | +0,8 | 2 |
| 9 | +1,8 | +1,1 | 2 |
| 10 | −31,7 | −23,0 | 2 |

Table: Mười bước theo kJ/mol, cho một lần chạy của mỗi bước [@wikipediaglycolysis2026]. Cột áp chót được tính lại từ các nồng độ, ở 37 °C và với 1000 NAD⁺ cho một NADH.

::: figure fig:gly-stairs {fig=b2-05-stairs-two-ways width=1}
Mười bước vẽ thành cầu thang cho một glucose. *Màu xám:* giá trị chuẩn. *Màu xanh lá:* trong hồng cầu. Cầu thang xám leo lên rồi rơi xuống. Cầu thang xanh thì bằng phẳng, với ba bậc sâu.
:::

Hãy so hai cầu thang trong @fig:gly-stairs. Cầu thang chuẩn có một bức tường ở giữa, đó là nhát cắt. Đi lối ấy thì vất vả. Trong tế bào, bức tường không còn. Các nồng độ đã tự dàn xếp để gần như mọi bước đều ở gần chỗ nghỉ.

::: example ex:gly-whole (Cả con đường, tính hai cách)
*Hãy cộng mười bước cho một glucose, ở điều kiện chuẩn và trong tế bào. Rồi tính lại tổng thứ hai mà không dùng các bước.*

*Lời giải.* Các bước 1 đến 5 tính một lần, các bước 6 đến 10 tính hai lần:
$$ -\qty{16.7}{} + \qty{1.67}{} - \qty{14.2}{} + \qty{23.9}{} + \qty{7.56}{} + 2 \times (\qty{6.30}{} - \qty{18.9}{} + \qty{4.4}{} + \qty{1.8}{} - \qty{31.7}{}) = \qty{-74.0}{kJ/mol}. $$
Trong tế bào, cũng tổng ấy cho −98,0 kJ/mol. Bây giờ không dùng các bước. Trong thương số của @eq:gly-net chỉ có hai đầu:
$$ Q = \frac{(\qty{5.1}{} \times 10^{-5})^2 \times (\qty{1.85}{} \times 10^{-3})^2}{(\qty{5.0}{} \times 10^{-3}) \times (\qty{1.4}{} \times 10^{-4})^2 \times (\qty{1.0}{} \times 10^{-3})^2} \times \frac{1}{1000^2} = \qty{9.1}{} \times 10^{-5}. $$
Vậy $\Delta G = -74{,}0 + 2{,}579 \ln(9{,}1 \times 10^{-5}) = -74{,}0 - 24{,}0 = \qty{-98.0}{kJ/mol}$.

*Kiểm tra.* Lượng của chín chất ở giữa không xuất hiện, và chúng không được phép xuất hiện.
:::

## Ba cái cổng {#sec:gly-three-gates}

Đây là câu trả lời cho câu hỏi ở đầu chương. Trong hồng cầu, bước *đầu tiên* toả ra nhiều nhất cho một lần chạy, 33,9 kJ/mol. Nếu bạn chọn bước cuối thì bạn đúng cho một *glucose*: nó cho 23,0, nhưng chạy hai lần, thành 46,0. Nếu bạn chọn nhát cắt thì cái tên đã đánh lừa bạn. Nghe như một nhát chém, mà nó gần như nằm nghỉ.

Ba bước ở xa chỗ nghỉ: 1, 3 và 10. Hãy cộng chúng cho một glucose: $-33{,}9 - 18{,}8 - 46{,}0 = -98{,}7$ kJ/mol. Đó là cả cú rơi! Bảy bước kia cộng lại chẳng được gì, sai khác không tới một kJ/mol.

Điều này có nghĩa gì với dòng chảy? Một bước gần chỗ nghỉ chạy theo hai chiều gần như nhiều bằng nhau, chỉ hơi nhỉnh về một phía. Nếu ai đó lấy sản phẩm của nó đi, nó chạy theo. Một bước như thế không quyết định điều gì. Ba bước dốc thì chỉ chạy một chiều. Chúng giống như ba cái cổng trên một hành lang dài, và qua mỗi cổng rồi thì không ai quay lại. Một tế bào muốn xây lại glucose phải đi vòng qua ba bước này bằng những phản ứng khác. Và một tế bào muốn chỉnh tốc độ của con đường thì chỉnh ở đây (Chương 13).

::: figure fig:gly-climb {fig=b2-05-stairs-two-ways width=1 interactive=climb-the-stairs}
Cầu thang trong tế bào. Trên màn hình, bạn thay đổi hai tỉ số, NAD⁺ trên NADH và ATP trên ADP. Khi các khay đầy dần, bước nào quay lên dốc trước tiên? Nhiều ADP thì làm gì với cả cú rơi?
:::

## Bốn bước không thể đúng {#sec:gly-cannot-be-right}

Trong tế bào, các bước 5, 7, 8 và 9 có dấu cộng. Một phản ứng có dấu cộng thì chạy ngược. Nhưng con đường chạy theo chiều thuận, trong chính tế bào này. Vậy ở mỗi dòng ấy có ít nhất một con số hơi sai. Chính trang ấy cũng nói thế: một số nồng độ chưa được biết chính xác.

Chúng phải sai bao nhiêu? Với bước 8, +0,8 kJ/mol, thương số lớn quá $\mathrm{e}^{0{,}8/2{,}579} = 1{,}4$ lần. Nếu lượng thật của sản phẩm là 0,022 mmol/L chứ không phải 0,03 thì dấu cộng biến mất. Với bước 5, hệ số ấy là 2,5. Đó là những sai lệch nhỏ đối với những chất mà tế bào lúc nào cũng làm ra và dùng hết. Chúng có thể thay đổi ngay trong lúc người ta mở tế bào.

Hãy nhìn cả 1,3-bisphosphoglycerate, với 0,001 mmol/L. Một chữ số! Giá trị thật có thể ở bất cứ đâu từ 0,0005 đến 0,0015. Điều đó dời bước 6 và bước 7 đi tới 1,8 kJ/mol, bước này lên và bước kia xuống.

::: figure fig:gly-four-above {fig=b2-05-data-four-above-zero width=0.97}
Bảy bước gần chỗ nghỉ, cho một lần chạy. Các thanh cho thấy chuyện gì xảy ra nếu mỗi nồng độ có thể sai nhiều nhất hai lần, tất cả theo cùng một chiều xấu. Cả bảy thanh đều xuống dưới không.
:::

Định luật cho bạn một công cụ: *trên một con đường đang chạy, không bước nào được có dấu cộng*. Nếu có một bước như thế thì một con số sai, hoặc mô hình sai. Bạn không cần phép đo mới nào để thấy điều này. Bạn sẽ dùng công cụ ấy ở @lab:gly-ten-steps, và ở @exr:gly-another-cell với những con số do ai đó bịa ra.

## Cái tổng chắc đến đâu? {#sec:gly-how-sure}

Các giá trị chuẩn cũng có những nghi ngờ của riêng mình. Bảng ở trên lấy từ một cuốn giáo khoa. Năm 2011, một nhóm lấy 686 mục từ các phép đo trên 33 phản ứng của tế bào và tìm bộ giá trị duy nhất khớp tốt nhất với tất cả [@li2011]. Với pH 7, 37 °C và các muối của một tế bào cơ, bộ này cho −88 kJ/mol cho cả con đường, trong khi bảng của chúng tôi cho −74. Chênh lệch là 14 kJ/mol. Tính cho một lần chạy, hai chênh lệch lớn nhất ở bước 9, xuống 6,3 kJ/mol, và ở bước 10, lên 4,5. Bước 9 chạy hai lần, nên nó chiếm phần lớn nhất trong 14 ấy. Một phần chênh lệch không phải lỗi của ai: bảng của chúng tôi là cho 25 °C, và không nói đã có những muối nào. Một nhóm đo lại các bước vào năm 2021 cũng viết rằng các giá trị trong sách báo là không chắc chắn với phần lớn các phản ứng [@greinert2021].

Những câu chính của chương này có đứng vững không? Với bộ giá trị thứ hai, cả con đường còn rơi xa hơn. Bước đầu và bước cuối vẫn là hai bước dốc. Nhát cắt vẫn là một bước tệ ở 1 mol/L và làm được trong tế bào. Cái *không* đứng vững là chữ số thứ ba. Vậy hãy đọc −98,0 là "khoảng −100, và có lẽ −110".

::: figure fig:gly-check-stairs {fig=b2-05-check-the-stairs width=0.95}
Cho phần tự kiểm tra bên dưới. Cầu thang của một con đường tưởng tượng có năm bước, trong một tế bào đang sống.
:::

::: check chk:the-stairs
1. Trong @fig:gly-check-stairs, những bước nào là cổng? Bước nào không thể đúng?
2. Tỉ số ATP : ADP của một hồng cầu giảm từ 13 xuống 1,3, và không có gì khác thay đổi. $\Delta G$ của cả con đường thay đổi bao nhiêu? (Hãy đếm ATP trong @eq:gly-net.)
3. Một người bạn nói: "Giá trị chuẩn của nhát cắt là +23,9, nên tôi bỏ bước này ra, vì nó không chạy được." Bạn trả lời thế nào trong hai câu?
4. Vì sao lượng fructose 6-phosphate không xuất hiện trong $\Delta G$ của cả con đường?
:::

## Tên của các enzyme {#sec:gly-names-of-enzymes}

Bây giờ bạn đã biết các việc, nên các tên gọi dễ mang theo. Phần lớn tên nói ra enzyme làm gì.

| Bước | Enzyme | Cái tên nói gì |
| ---- | ------------------------------------ | ------------------------------------ |
| 1 | hexokinase | *kinase*: chuyển một phosphate từ ATP hoặc đến ATP; *hexo*: đường có sáu nguyên tử carbon |
| 2 | glucose 6-phosphate isomerase | *isomerase*: vẫn các nguyên tử ấy, thứ tự khác |
| 3 | phosphofructokinase | gắn một phosphate vào một fructose |
| 4 | aldolase | cắt một aldol |
| 5 | triosephosphate isomerase | cũng việc ấy, cho các mảnh ba carbon |
| 6 | glyceraldehyde 3-phosphate dehydrogenase | *dehydrogenase*: lấy đi một hydride |
| 7 | phosphoglycerate kinase | gọi tên theo chiều về |
| 8 | phosphoglycerate mutase | *mutase*: dời một nhóm bên trong phân tử |
| 9 | enolase | làm ra một enol |
| 10 | pyruvate kinase | gọi tên theo chiều về, chiều mà nó hầu như không bao giờ đi |

Table: Mười enzyme [@wikipediaglycolysis2026].

::: figure fig:gly-map {fig=b2-05-map-glycolysis width=0.97}
Tấm bản đồ của tập này, với con phố đầu tiên in đen đậm. Ở cuối phố là pyruvate và hai khay đầy. Ở chương sau, một tế bào không có oxygen phải làm rỗng chúng.
:::
