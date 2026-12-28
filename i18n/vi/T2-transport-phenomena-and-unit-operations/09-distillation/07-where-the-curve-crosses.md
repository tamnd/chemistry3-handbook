---
title: Chỗ đường cong cắt qua
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/07-where-the-curve-crosses.md
source_hash: 0adb1728
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, thêm tầng thì lúc nào cũng được sản phẩm tinh khiết hơn. Với ethanol và nước thì điều đó sai. Bạn có xây một cái tháp cao bằng quả núi thì ở đỉnh cũng chỉ ra 90 phần trăm ethanol, không hơn được một phần trăm nào. Vì sao?

## Đường cong có một bức tường {#sec:dst-wall}

Ở đây $\alpha$ không còn là hằng số. Vậy phải đo đường cong. Năm 2026, một nhóm ở Las Palmas công bố 43 điểm cho ethanol và nước ở 101 kPa [@susialbadajoz2026]. Chúng tôi đã đặt chúng vào @fig:dst-curve-crosses.

::: figure fig:dst-curve-crosses {fig=t2-09-curve-crosses width=1}
Ethanol và nước ở 101 kPa. Các điểm là số đo [@susialbadajoz2026]. Bên phải là góc trên, phóng to. Đường cong gặp đường chéo ở $x = 0{,}90$ rồi đi tiếp ở phía dưới nó.
:::

Ở bên trái, đường cong rất dốc. Chất lỏng có 1 phần trăm ethanol cho hơi có gần 10 phần trăm. Ở đó $\alpha$ khoảng 10. Ở giữa, nó là 1,9. Ở 80 phần trăm nó là 1,14, và ở 90 phần trăm thì đường cong gặp đường chéo. Ở đó $\alpha = 1$.

Bây giờ hãy bước lên từ 5 phần trăm, với tất cả quay về, tức là với những bước lớn nhất có thể. Sau 6 bậc bạn đến 80 phần trăm. Bạn đến 85 sau 9 hoặc 10 bậc, 88 sau 15 bậc, và 89 sau 19 hoặc 20 bậc. Còn 90 phần trăm thì không bao giờ đến. Bước nào cũng nhỏ hơn bước trước, y như ở điểm thắt. Nhưng điểm thắt này không mất đi khi hồi lưu nhiều hơn. Nó nằm trong *đường cong*, và không đường thẳng nào dời được nó.

::: definition def:dst-azeotrope (Hỗn hợp đẳng phí) {lean="none: một định nghĩa"}
**Hỗn hợp đẳng phí** là một hỗn hợp lỏng mà hơi của nó có cùng thành phần với chất lỏng. Ở chỗ ấy đường cong gặp đường chéo, và $\alpha = 1$.
:::

Bạn đã gặp nó trong Tập P3, ở chỗ áp suất tổng có một điểm cao nhất hoặc thấp nhất (@sec:mix-azeotrope). Đối với một cái tháp thì nó là một bức tường. Ở bên trái bức tường, ethanol dễ bay hơi hơn. Ở bên phải thì *nước* dễ bay hơi hơn, và thứ tự bị đảo. Từ cả hai phía, tháp đến được gần bức tường. Nó không đi qua được.

Tính theo khối lượng, hỗn hợp này có 95,6 phần trăm ethanol, như Sydney Young đã viết từ năm 1903, và nó sôi ở 78,15 °C [@young1903, p. 218]. Đừng nhầm hai con số: 90 phần trăm số *phân tử* là 96 phần trăm *khối lượng*, vì phân tử nước rất nhẹ.

## Điểm thấp và điểm cao {#sec:dst-hill-valley}

::: figure fig:dst-hill-and-valley {fig=t2-09-hill-and-valley width=1}
Ba thấu kính. Bên trái là hai chất lỏng giống nhau. Ở giữa là hai chất đẩy nhau ra: có một điểm sôi thấp nhất. Bên phải là hai chất giữ lấy nhau: có một điểm sôi cao nhất. Tính cho những cặp bịa ra, bằng một mô hình đơn giản.
:::

Hỗn hợp đẳng phí nằm ở chỗ điểm sôi thấp nhất hoặc cao nhất (@fig:dst-hill-and-valley).

*Hai chất đẩy nhau ra* thì khi ở trong hỗn hợp, chất nào cũng dễ rời khỏi chất lỏng hơn khi ở một mình. Hỗn hợp sôi thấp hơn cả hai chất. Đó là ethanol với nước. Trong tháp, hỗn hợp đẳng phí leo lên, vì nó sôi thấp nhất, và nó đi ra ở *đỉnh*. Chất tinh khiết ở lại dưới đáy. Đó là chất nào thì tuỳ bạn bắt đầu từ phía nào.

*Hai chất giữ lấy nhau* thì hỗn hợp sôi cao hơn cả hai chất. Chloroform và acetone là như thế. Khi ấy hỗn hợp đẳng phí ở lại dưới *đáy*, còn chất tinh khiết ra ở đỉnh.

::: figure fig:dst-azeotrope-in-table-29 {fig=t2-09-azeotrope-in-table-29 width=1}
Chloroform và acetone ở 35,17 °C, đo năm 1900 [@zawidzki1900]. Bên trái là hơi theo chất lỏng, bên phải là áp suất tổng. Ở chỗ đường cong cắt đường chéo, áp suất thấp nhất. Hai đường chấm chỉ chỗ ấy, giữa 58 và 66 phần trăm.
:::

@fig:dst-azeotrope-in-table-29 cho thấy các điểm đo được của loại thứ hai. Khi chất lỏng có 58,1 phần trăm chloroform thì hơi có 56,3 phần trăm, ít hơn một chút. Khi chất lỏng có 66,1 phần trăm thì hơi có 68,2 phần trăm, nhiều hơn một chút. Ở giữa hai chỗ ấy, chúng bằng nhau, và một đường thẳng nối hai điểm đặt chỗ này ở gần 62 phần trăm. Bảng này đo ở một nhiệt độ. *Áp suất* thấp nhất ở một nhiệt độ đi với *điểm sôi* cao nhất ở một áp suất.

*Làm sao nhìn thấy nó trong một cái bảng trước khi xây tháp?* Hãy tính $\alpha$ cho từng hàng. Nếu nó đi qua số 1, bạn có câu trả lời, và bạn vừa tiết kiệm được một cái tháp.

## Ba đường vòng {#sec:dst-ways-round}

Bức tường không trèo qua được thì ta đi vòng. Đây là ba ý (@fig:dst-ways-round). Chúng là những ý cho một tấm bản đồ, không phải bản hướng dẫn.

::: figure fig:dst-ways-round {fig=t2-09-ways-round width=1}
Ba đường vòng quanh hỗn hợp đẳng phí: hai tháp ở hai áp suất, một chất thứ ba, và một lớp màng phân loại theo một tính chất khác. Mỗi hình chỉ cho thấy cái ý.
:::

1. **Dời bức tường.** Khi áp suất khác đi, hỗn hợp đẳng phí nằm ở một thành phần khác. Vậy hãy lấy hai tháp ở hai áp suất. Thứ mà tháp thứ nhất không cho qua được thì ở tháp thứ hai lại nằm ở phía *bên kia* bức tường. Cách này chỉ dùng được khi bức tường dời đủ xa. Với tetrahydrofuran và nước thì đủ xa. Theo một phép tính, bức tường nằm ở 83 phần trăm phân tử tetrahydrofuran khi áp suất là 1 bar, và ở 63 phần trăm khi áp suất là 10 bar [@mtogo2021]. Với ethanol và nước thì bức tường hầu như không dời. Một phép tính cho 89 phần trăm ở 101 kPa, và ở 700 kPa vẫn còn 87 phần trăm [@susialbadajoz2026].
2. **Mời thêm một chất thứ ba.** Thêm vào một chất giữ chất này chặt hơn chất kia nhiều. Khi ấy $\alpha$ thay đổi ở mọi chỗ. Cái giá là phải lấy chất giúp việc này ra trở lại, trong một cái tháp thứ hai, rồi dùng lại. Và nó không được ở lại trong sản phẩm.
3. **Hỏi một câu khác.** Đun sôi là hỏi: ai ra đi dễ hơn? Hãy hỏi câu khác: ai lọt qua một cái lỗ nhỏ? Một lớp màng hay một hạt có lỗ phân biệt được phân tử nước nhỏ với một phân tử lớn hơn, và nó chẳng quan tâm gì đến hỗn hợp đẳng phí. Đó là chuyện của Chương 12.

Cách thứ ba mang một bài học cho cả tập sách. *Khi một phép tách trở nên khó, đừng kéo mạnh hơn. Hãy tìm một khác biệt khác.*

## Một cái tháp cho cả một mỏ dầu {#sec:dst-crude}

Cho đến giờ ta chỉ có hai chất. Dầu thô có hàng nghìn chất. Không ai muốn lấy ra từng chất một. Người ta muốn từng *nhóm*: cái gì sôi thấp, cái gì sôi cao hơn, và cái gì không sôi.

::: figure fig:dst-crude-oil-tower {fig=t2-09-crude-oil-tower width=1}
Cái tháp đầu tiên của một nhà máy lọc dầu, chỉ vẽ cái ý. Dầu nóng đi vào ở gần đáy. Naphtha ra ở đỉnh, dầu hoả và hai loại gas oil ra ở bên hông, còn phần cặn ra ở đáy. Thứ tự là thứ tự của các điểm sôi.
:::

Một cái tháp như thế có các ống ở bên hông (@fig:dst-crude-oil-tower). Mỗi ống lấy chất lỏng ở một tầng mà đúng nhóm ấy tụ lại. Naphtha ra ở đỉnh, rồi đến dầu hoả, gas oil nhẹ và gas oil nặng ở bên hông, và phần cặn ở đáy [@epacleanfuels2005, p. A-3]. Những chất còn lại trong phần cặn sẽ phân huỷ trước khi kịp sôi ở một bar. Vì thế nó đi vào một cái tháp thứ hai có áp suất thấp [@eparefineries2012, p. 2-4], theo lí do ở @sec:dst-vacuum.

Một dòng bên hông không bao giờ sạch bằng sản phẩm đỉnh. Tất cả những gì nhẹ hơn đều phải leo *qua* tầng này, và một phần của chúng nằm trong chất lỏng ở đó. Với nhiên liệu thì thế là đủ tốt. Nhiên liệu là một nhóm, không phải một chất.

::: check chk:where-the-curve-crosses
1. Bạn đun một hỗn hợp có 95 phần trăm phân tử ethanol và 5 phần trăm phân tử nước trong một cái tháp ở 101 kPa. Cái gì ra ở đỉnh, cái gì ra ở đáy?
2. Trong một cái bảng, $\alpha$ đi từ 3,1 qua 1,4 đến 0,8. Bạn nói gì với người muốn có 99 phần trăm A?
3. Một hỗn hợp đẳng phí sôi *cao hơn* cả hai chất lỏng tinh khiết. Nó ra ở đầu nào của tháp?
4. Vì sao thêm hồi lưu thì giúp được ở điểm thắt chỗ nguyên liệu, mà không giúp được với hỗn hợp đẳng phí?
:::
