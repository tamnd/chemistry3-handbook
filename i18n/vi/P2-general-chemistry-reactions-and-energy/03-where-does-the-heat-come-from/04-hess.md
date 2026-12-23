---
title: Đi đường nào cũng vậy
source: content/P2-general-chemistry-reactions-and-energy/03-where-does-the-heat-come-from/04-hess.md
source_hash: f0aa2751
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn không thể đốt carbon thành carbon monoxide một cách gọn gàng. Nhưng hãy xem một phòng thí nghiệm làm được gì. Nó có thể đốt carbon với thật nhiều oxygen, và toàn bộ carbon thành carbon dioxide. Nó cũng có thể đốt carbon monoxide lấy từ bình thép, và lại chỉ được carbon dioxide, không có gì khác. (Khí này giết người, và bạn không ngửi thấy nó. Nó không dành cho căn bếp.) Cả hai lượng nhiệt đều đo được trong một nhiệt lượng kế tốt:

$$ \begin{aligned} &\ce{C(\text{graphite}) + O2(g) -> CO2(g)} &\qquad \Delta H^\circ = \qty{-393.51}{kJ/mol} \\ &\ce{CO(g) + 1/2 O2(g) -> CO2(g)} &\qquad \Delta H^\circ = \qty{-282.99}{kJ/mol} \end{aligned} $$

Bây giờ hãy nghĩ đến chiếc thang. Carbon cùng với oxygen đứng trên một bậc, còn carbon dioxide đứng ở một bậc thấp hơn. Đâu đó ở giữa phải có một bậc cho carbon monoxide cùng với phần oxygen còn dư. Phép đo thứ hai cho biết bậc ấy cao hơn bậc dưới cùng bao nhiêu. Vậy là bạn biết chỗ của nó, và @fig:hea-hess-triangle vẽ nó ra.

::: figure fig:hea-hess-triangle {fig=p2-03-hess-triangle width=0.85}
Từ carbon đến carbon dioxide trong một bước, hoặc trong hai bước có dừng ở carbon monoxide. Các mũi tên nét liền thì đo được, mũi tên nét đứt là phần còn lại. $\Delta H^\circ$ theo kJ/mol ở 25 °C, đúng tỉ lệ [@wagman1968].
:::

Bước mà không ai thực hiện riêng được chính là hiệu của hai bước kia:
$$ \Delta H^\circ = \qty{-393.51}{} - (\qty{-282.99}{}) = \qty{-110.52}{kJ/mol}. $$

Đốt carbon thành carbon monoxide chỉ cho 28 phần trăm nhiệt của một ngọn lửa cháy trọn vẹn. 72 phần trăm còn lại ra đi cùng với khí chưa cháy. Vì thế một cái bếp lò thiếu không khí sưởi rất kém. Nó còn làm chết người nữa, vì carbon monoxide không có mùi và chiếm chỗ của oxygen trong máu [@pubchem2026].

## Một định luật, và chỗ đứng của nó {#sec:hea-hess-law}

Ta đã mặc nhiên coi hai con đường cho cùng một tổng. @sec:hea-constant-pressure đã nêu lí do. Ở áp suất không đổi, nhiệt là biến thiên enthalpy, mà enthalpy phụ thuộc vào trạng thái chứ không phụ thuộc vào đường đi. Germain Henri Hess tìm ra quy tắc này năm 1840, từ những phép đo nhiệt.

::: law law:hea-hess (Định luật Hess) {evidence=xp:hea-hess-1840 lean="none: một định luật của tự nhiên; bằng chứng của nó là thí nghiệm"}
Một phản ứng đi từ cùng một điểm đầu đến cùng một điểm cuối thì có cùng $\Delta H$, dù đi một bước hay nhiều bước. Đó là **định luật Hess**. Với các bước cộng lại thành phản ứng ấy,
$$ \Delta H = \Delta H_1 + \Delta H_2 + \dots $$ {#eq:hea-hess}
Điểm đầu, điểm cuối và trạm dừng giữa các bước có cùng nhiệt độ và áp suất.
:::

Nếu nó sai thì sao? Giả sử một con đường từ A đến B cho nhiều hơn con đường kia 10 kJ. Khi đó hãy đi xuống theo đường thứ nhất rồi leo ngược lên theo đường thứ hai. Bạn trở lại chỗ xuất phát, mọi phân tử đều về đúng chỗ cũ, và bạn có trong tay 10 kJ. Hãy đi thêm một vòng nữa. Một chiếc hộp đựng A sẽ sưởi ấm nhà bạn mãi mãi. Chưa ai từng tìm thấy chiếc hộp nào như thế. Định luật này chính là sự bảo toàn năng lượng, nhìn bằng con mắt của một nhà hoá học.

Đó là lập luận. Hess thì có những phép đo, làm với một chiếc bình đồng, 7,5 lít nước và một nhiệt kế.

::: experiment xp:hea-hess-1840 (Acid đặc, acid loãng)
Hess lấy sulfuric acid trộn với dung dịch ammonia. Rồi ông làm lại, với acid mà trước đó ông đã thêm một ít nước. Sulfuric acid gặp nước thì nóng lên, nên một phần nhiệt của nó đã đi mất từ trước, và ammonia cho ít nhiệt hơn. Trong bảng, đơn vị là calo, tức lượng nhiệt làm một gam nước ấm lên một độ. Mọi lượng nhiệt đều tính cho một gam $\ce{SO3}$ trong acid [@hess1840, sections 14 to 18].

| Số nước cho mỗi $\ce{H2SO4}$ | Nhiệt với nước, trước đó | Nhiệt với ammonia | Tổng |
|:--|--:|--:|--:|
| không có | 0 | 595,8 | 595,8 |
| 1 | 77,8 | 518,9 | 596,7 |
| 2 | 116,7 | 480,5 | 597,2 |
| 5 | 155,6 | 446,2 | 601,8 |
:::

Ông viết: khi một hợp chất hình thành, nhiệt là không đổi, dù nó hình thành trực tiếp, hay gián tiếp và qua nhiều bước. Lời này do chúng tôi dịch. @fig:hea-hess-1840 vẽ bốn hàng ấy thành các thanh.

::: figure fig:hea-hess-1840 {fig=p2-03-hess-1840 width=0.9}
Các con số của Hess, từ năm 1840. Nước đã lấy ra càng nhiều nhiệt từ trước thì phần để lại cho ammonia càng ít. Tổng luôn nằm giữa 595,8 và 601,8 [@hess1840].
:::

Bằng chứng này có tốt như vẻ ngoài của nó không? Bốn tổng chỉ lệch nhau một phần trăm. Nhưng hãy đọc ghi chép của ông. Ở lần cuối, nhiệt kế tăng 1,7 độ, và ông chỉ ghi một chữ số sau dấu phẩy. Nửa đơn vị của chữ số ấy là 3 phần trăm. Vậy các con số khớp nhau tốt hơn mức mà nhiệt kế cho phép, và trong đó phải có một chút may mắn. Các con số về nước cũng không phải là số thô. Ông đã đo được 77,2 và 77,3 cho phần nước thứ nhất, 38,6 cho riêng phần thứ hai, và 116,7 cho cả hai cùng lúc. Trong bảng của ông lại ghi 77,8; 116,7 và 155,6. Đó là hai, ba và bốn lần 38,9, vì ông tin rằng những lượng nhiệt như thế là bội của cùng một số. Một bài báo có bốn hàng chưa làm nên một định luật. Hàng nghìn lượng nhiệt đo được từ đó đến nay, khớp với nhau trong một bảng, làm được nhiều hơn. Ta sẽ gặp bảng ấy ở mục sau.

## Cộng các phương trình ra sao {#sec:hea-adding-equations}

Định luật này cho phép bạn đối xử với các phương trình như với các tổng. Chỉ cần ba động tác.

1. **Lật ngược một phương trình,** và $\Delta H$ đổi dấu.
2. **Nhân một phương trình với một số,** và nhân $\Delta H$ với số ấy.
3. **Cộng các phương trình,** và cộng các $\Delta H$ của chúng. Một chất có mặt ở cả hai vế thì bỏ đi được, nếu nó ở cùng một thể.

Đây là một ví dụ. Ta biết hai phản ứng tạo oxide của nitơ từ các đơn chất:

$$ \begin{aligned} &\text{(a)}\quad \ce{N2(g) + 5/2 O2(g) -> N2O5(g)} &\qquad \Delta H^\circ_\mathrm{a} = +\qty{11.3}{kJ/mol} \\ &\text{(b)}\quad \ce{1/2 N2(g) + O2(g) -> NO2(g)} &\qquad \Delta H^\circ_\mathrm{b} = +\qty{33.18}{kJ/mol} \end{aligned} $$

::: example ex:hea-n2o5 (Một phản ứng thu nhiệt)
Dinitrogen pentoxide (đinitơ pentaoxit) phân huỷ, \ce{N2O5(g) -> 2NO2(g) + 1/2 O2(g)}. Chương 6 đo xem nhanh đến đâu. Nó cho nhiệt hay lấy nhiệt? Ta cần pentoxide ở vế trái, nên lật ngược (a). Ta cần hai $\ce{NO2}$, nên lấy (b) hai lần. Trong tổng, $\ce{N2}$ bỏ đi được, còn oxygen thì nửa phân tử ở lại vế phải. Vậy
$$ \Delta H^\circ = \qty{-11.3}{kJ/mol} + 2 \times \qty{33.18}{kJ/mol} = \qty{55.06}{kJ/mol}. $$
Dấu là dấu cộng. Phản ứng lấy nhiệt từ bình.
:::

@fig:hea-hess-n2o5 vẽ cùng tổng ấy thành một chiếc thang. Ở đây con đường qua các đơn chất trước hết đi xuống rồi mới đi lên. Và ở đó có một điều lạ. Phản ứng leo lên, vậy mà nó tự xảy ra trong một chiếc bình ấm cho đến khi không còn pentoxide nào. Túi lạnh ở đầu chương cũng leo lên. "Mọi thứ chạy xuống dốc" chưa phải là toàn bộ câu chuyện, và Chương 4 đi tìm phần còn lại.

::: figure fig:hea-hess-n2o5 {fig=p2-03-hess-n2o5 width=0.85}
Hai con đường từ dinitrogen pentoxide đến nitrogen dioxide (nitơ đioxit), một đường đi thẳng và một đường qua các đơn chất. $\Delta H^\circ$ theo kJ/mol, đúng tỉ lệ [@wagman1968].
:::

## Tự chọn trạm dừng {#sec:hea-own-station}

Định luật không đòi con đường phải đi được trong thực tế. Bạn có thể dẫn nó qua các nguyên tử, qua kim cương, hay qua một chất khí mà không ai giữ nổi trong bình. Nếu bạn biết các bậc thang thì tổng là đúng. @fig:hea-hess-loop đi từ carbon đến carbon dioxide qua một trạm ở cao và trở về qua một trạm ở thấp. Bốn bước làm thành một đường khép kín, và tổng của cả bốn bằng không.

::: figure fig:hea-hess-loop {fig=p2-03-hess-loop width=1 interactive=hess-loop}
Một chuyến khứ hồi bốn bước, đúng tỉ lệ. Hãy cộng bốn con số theo chiều các mũi tên, và bạn được số không. Trong hình động, bạn chọn hai trạm, và số không vẫn ở đó. Các giá trị theo kJ/mol [@wagman1968].
:::

Tự do này có giá của nó. Hãy nhìn kim cương và graphite (than chì). Kim cương biến thành graphite chậm đến mức chưa ai thấy một chiếc nhẫn xám đi, nên không chiếc cốc nào đo được nhiệt ấy. Nhưng cả hai đều cháy. Với mỗi mol carbon, kim cương cho 395,41 kJ, graphite cho 393,51 kJ, và hiệu của chúng là nhiệt của sự biến đổi: $\Delta H^\circ = -1{,}90$ kJ/mol.

::: pitfall pit:hea-small-difference (Sai số không trừ cho nhau)
Giả sử bạn đốt cả hai trong một nhiệt lượng kế đúng đến nửa phần trăm. Như thế là làm tốt. Nửa phần trăm của 394 kJ là 2 kJ, cho mỗi chất. Hai con số trừ cho nhau còn 1,9 kJ. Hai sai số thì không, và gộp lại chúng là khoảng 2,8 kJ, vì $\sqrt{2^2 + 2^2} = 2{,}8$. Kết quả của bạn là $-1{,}9 \pm 2{,}8$ kJ/mol, nên đến cả dấu bạn cũng không biết. Nếu một bước nhỏ sinh ra từ hai bước lớn, trước hết hãy hỏi hai bước lớn ấy tốt đến đâu.
:::

::: check chk:hess
1. Với $\ce{2CO(g) + O2(g) -> 2CO2(g)}$, $\Delta H^\circ$ là bao nhiêu? Còn với phản ứng ngược lại?
2. Một học sinh cộng hai phương trình $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$ và $\ce{H2O(g) -> H2O(l)}$ rồi gạch bỏ nước. Sai ở đâu?
3. Ở hàng cuối trong bảng của Hess, acid đã nhận năm phân tử nước từ trước. 155,6 đơn vị vắng mặt trong nhiệt với ammonia đã đi đâu?
4. Carbon nóng lấy oxygen của carbon dioxide, và khí này biến thành khí kia: $\ce{C(\text{graphite}) + CO2(g) -> 2CO(g)}$. Hãy tìm $\Delta H^\circ$ từ hai giá trị đo được ở đầu mục này. Phản ứng này làm ngọn lửa nóng thêm hay nguội đi?
5. "Con đường qua các nguyên tử cần nhiều năng lượng hơn hẳn, nên nó có $\Delta H$ lớn hơn." Bạn trả lời thế nào?
:::

Với ba động tác và vài lượng nhiệt đo được, bạn tính được cho rất nhiều phản ứng. Nhưng mỗi phản ứng lại cần một trò ghép hình mới, và trước hết bạn phải tìm cho ra những mảnh đúng. Có trạm nào dùng được cho mọi phản ứng, để không ai còn phải ghép hình nữa không?
