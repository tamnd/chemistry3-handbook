---
title: Bị một độ chênh kéo đi
source: content/P8-surface-and-colloid-chemistry/04-one-layer-deep/06-pulled-by-a-difference.md
source_hash: 4bf0fcbd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sức căng bằng nhau ở mọi chỗ thì không làm gì chuyển động. Nó kéo sang trái mạnh bằng kéo sang phải. Nhưng hãy lấy một bề mặt rẻ ở đầu này và đắt ở đầu kia. Khi ấy đầu đắt thắng, và bề mặt bắt đầu chạy.

## Nó chạy về phía nào? {#sec:lyr-which-way}

::: figure fig:lyr-surface-runs {fig=p8-04-surface-runs width=1}
Nước có xà phòng ở một chỗ. Bề mặt sạch kéo mạnh hơn bề mặt có xà phòng, nên bề mặt chạy từ chỗ có xà phòng về phía nước sạch. Nước ngay bên dưới bị kéo theo, còn nước sâu hơn chảy trở lại.
:::

::: definition def:lyr-marangoni (Dòng Marangoni) {lean="none: định nghĩa một loại dòng chảy"}
**Dòng Marangoni** là dòng chảy sinh ra do sức căng chênh lệch dọc theo một bề mặt. Bề mặt đi từ chỗ có sức căng thấp đến chỗ có sức căng cao và kéo theo chất lỏng bên dưới.
:::

Sức căng chênh lệch có thể do ba thứ: do một chất ở bề mặt, do một chất lỏng thứ hai khô nhanh hơn chất lỏng thứ nhất, và do nhiệt, vì một bề mặt lạnh có sức căng lớn hơn một bề mặt ấm (@sec:dro-the-line-falls).

::: pitfall pit:lyr-who-pulls (Ai làm việc này?)
Nhỏ một giọt xà phòng lên nước, và mọi thứ đang nổi chạy ra xa nó. Trông như thể xà phòng đẩy. Nhưng một bề mặt chỉ biết kéo. Nước sạch ở phía trước kéo với 73 mN/m, còn nước xà phòng ở phía sau kéo với 40 hoặc ít hơn. Cái làm bề mặt chuyển động là hiệu của hai số ấy. Theo lời của @def:lyr-film-pressure, bạn có thể gọi hiệu này là sức đẩy của lớp, miễn là nhớ nó từ đâu mà ra.
:::

Sức kéo lên nước bên dưới mạnh đến đâu? Cho sức căng thay đổi một lượng $\Delta\gamma$ trên quãng $L$. Một mảnh bề mặt có bề rộng $b$ chịu lực $b\,\Delta\gamma$ trên diện tích $bL$. Vậy sức kéo cho mỗi mét vuông là $\Delta\gamma/L$. Với 30 mN/m trên 10 cm, đó là 0,3 Pa. Nghe không nhiều. Nhưng nó tác dụng lên lớp nước mỏng trên cùng và không lên cái gì khác, mà một lớp nước mỏng thì có khối lượng nhỏ.

## Vì sao sóng nằm yên xuống {#sec:lyr-why-the-waves-lie-down}

Bây giờ ta trở lại cái ao được rồi. Vì sao một lớp 2,5 nm chặn được sóng? Franklin nghĩ rằng gió trượt trên dầu và không bám được vào nước [@mathijssen2023]. Đó là một phần của câu chuyện, và nó không giải thích được cái máng của Pockels. Trong bếp của bà không có gió, vậy mà sóng vẫn tắt.

Một con sóng không chỉ nâng nước lên. Nó còn kéo giãn bề mặt ở chỗ này và dồn bề mặt lại ở chỗ kia. Trên nước sạch, điều đó không sao cả. Phân tử mới từ bên trong đi lên, hoặc đi xuống, và sức căng vẫn bằng nhau ở mọi chỗ. Một lớp không tan được thì không có lối thoát ấy. Nơi sóng kéo giãn lớp ra, mỗi mảnh có ít phân tử hơn, và sức căng tăng. Nơi sóng dồn lớp lại, sức căng giảm. Vậy là có một độ chênh, và nó kéo bề mặt trở lại, chống lại con sóng [@mathijssen2023].

::: example ex:lyr-stiff-layer (Một lớp cứng đến đâu?)
Lấy palmitic acid ở 16 °C. Giữa 0,20 và 0,15 nm² cho mỗi phân tử, áp suất màng đi từ 8 đến 53 mN/m. Một con sóng kéo giãn bề mặt một phần trăm. Sức căng thay đổi bao nhiêu?

*Giãn theo từng bước nhỏ.* Cộng mọi bước nhỏ lại, phần diện tích co từ 0,20 đến 0,15 là $\ln(0{,}20/0{,}15) = 0{,}29$. Với phần ấy, sức căng thay đổi 45 mN/m. Một phần trăm cho $0{,}01\times45/0{,}29 = \qty{1.6}{mN/m}$.

*Nhìn lại.* Trên nước sạch, kéo giãn như thế không cho gì cả. Bây giờ lấy một gợn sóng dài 10 cm. Từ chỗ bị giãn đến chỗ bị dồn là 5 cm, và sức căng chênh nhau khoảng 3 mN/m. Sức kéo là $0{,}003/0{,}05 = \qty{0.06}{Pa}$, đi rồi về theo mỗi con sóng. Bề mặt hầu như không còn xê dịch sang bên được nữa. Nó trở thành một bức tường, và nước cọ vào nó.
:::

Vậy một lớp chính là thứ mà nước sạch không phải: *một lớp da*. Kéo giãn nó, và nó kéo mạnh hơn. Chương 1 đã hứa với bạn chỗ này (@sec:dro-wrong-skin). Sự cọ xát bên dưới lớp da lấy năng lượng của những con sóng nhỏ. Sóng lớn có nhiều nước và ít bề mặt, và một lớp không chặn được chúng.

Điều này cũng cho biết vì sao mặt nước chỉ lặng khi các phân tử chạm nhau, không sớm hơn. Một khí phẳng loãng đến mức khi bị kéo giãn một phần trăm, sức căng chỉ thay đổi vài phần nghìn miliniutơn trên mét.

## Những giọt lệ trong cốc {#sec:lyr-tears-in-a-glass}

::: figure fig:lyr-tears-in-a-glass {fig=p8-04-tears-in-a-glass width=1}
Rượu vang trong một cái cốc, nhìn từ phía trước và từ bên cạnh. Trong màng mỏng, cồn bay hơi đi trước. Sức căng của màng tăng, và nó kéo thêm rượu lên thành cốc. Màng dồn lại thành một cái gờ, và cái gờ chảy xuống thành những giọt lệ. Bề dày của màng được vẽ to hơn thật rất nhiều.
:::

Có người vừa rót rượu vang, và một phút sau có những giọt chảy xuống ở mặt trong cốc, phía trên mặt rượu. Rồi lại có giọt nữa, mà không ai động vào cốc. Ai nhấc rượu lên?

Rượu vang là nước có khoảng một phần mười là cồn. Ở 23 °C, nước có 72,4 mN/m. Với 8 phần trăm cồn theo khối lượng, người ta đo được 50,5 mN/m, và với 18 phần trăm là 39,9 [@sykes2020]. Một bảng cho 25 °C ghi 48,1 với 10 phần trăm theo khối lượng [@degoede2017]. Trên thành cốc ướt, rượu là một màng mỏng, có nhiều bề mặt mà ít phần bên trong. Cồn rời khỏi màng nhanh hơn nước, và cái còn lại có nhiều nước hơn, nên sức căng cao hơn. Trong cốc, rượu sâu, và ở đó nó vẫn như cũ. Vậy ở dưới sức căng thấp, ở trên sức căng cao, và màng chạy *lên*.

Ở độ cao khoảng một xentimét, màng dồn lại thành một cái gờ. Gờ nặng dần, đứt thành từng giọt, và các giọt chảy xuống [@mathijssen2023]. Sự bay hơi còn lấy nhiệt và làm lạnh màng, mà một màng lạnh có sức căng lớn hơn. Các phép đo bằng máy ảnh nhiệt cho thấy điều này góp phần đáng kể [@venerus2015].

::: example ex:lyr-tears (Sức kéo có đủ mạnh không?)
Màng dày khoảng 30 µm và cao 10 mm [@venerus2015]. Một lít rượu vang có khối lượng khoảng một kilôgam. Sức căng phải chênh nhau bao nhiêu thì mang nổi màng?

*Trọng lượng.* Một mét bề rộng chứa $30\times10^{-6}\times0{,}010 = \qty{3.0e-7}{m^3}$. Trọng lượng của nó là $3{,}0\times10^{-7}\times1000\times9{,}81 = \qty{2.9e-3}{N}$.

*Sức kéo.* Nó tác dụng lên cùng một mét ấy, nên $\Delta\gamma = \qty{2.9}{mN/m}$ mang được cả màng. Ít hơn một chút cũng đủ, vì thành cốc giữ lại một phần.

*Nhìn lại.* Nước tinh khiết có 72,0 mN/m, còn rượu vang có khoảng 48. Nếu mọi phân tử cồn rời khỏi màng, độ chênh sẽ là 24. Vậy chỉ cần một phần nhỏ của cồn bay đi là rượu leo lên.
:::

::: remark
**Làm sao ta biết?** Hãy đậy cốc lại. Không khí phía trên rượu đầy hơi, không gì khô đi nữa, và những giọt lệ ngừng lại [@mathijssen2023]. Nếu rượu leo lên vì thuỷ tinh ưa nước, như trong các ống của Chương 3, thì cái nắp sẽ không thay đổi gì. Kĩ sư người Scotland James Thomson nêu lí do đúng vào năm 1855. Carlo Marangoni viết về nó khoảng 15 năm sau, và dòng chảy mang tên ông.
:::

## Cái vòng cà phê {#sec:lyr-the-ring-of-coffee}

Một giọt cà phê khô đi trên bàn. Bạn sẽ nghĩ là có một vết nâu, sẫm nhất ở giữa, nơi giọt dày nhất. Cái bạn thấy là một cái vòng.

::: figure fig:lyr-ring-of-coffee {fig=p8-04-ring-of-coffee width=1}
Ba thời điểm của một giọt cà phê. Mép của nó bị mặt bàn giữ lại. Nước khô đi ở mép và phải từ giữa chảy ra, và nó mang các hạt theo. Cuối cùng các hạt nằm ở nơi từng là mép giọt.
:::

Nửa đầu của lí do là Chương 3. Mép giọt bám vào những chỗ gồ ghề nhỏ và vào chính các hạt. Nó không xê dịch (@sec:wtn-what-holds-the-rim). Vì thế giọt không thu hẹp từ bên cạnh được. Nó chỉ bẹt xuống được thôi.

Nửa thứ hai là sổ thu chi của nước. Giọt mỏng nhất ở mép, và nước cũng bay đi ở đó. Không có nước mới thì mép sẽ khô ngay và phải lùi vào trong. Nhưng nó bị giữ, nên nước cứ chảy từ giữa ra mép suốt. Các hạt cà phê bơi theo, và đến mép thì ở lại. "Dòng mao dẫn là nguyên nhân của các vết hình vòng" là tên bài báo đã tính ra điều này năm 1997 [@deegan1997]. Trong câu chuyện này, sức căng không khác nhau từ chỗ này sang chỗ khác. Đó không phải là dòng Marangoni.

Nhưng một dòng Marangoni có thể ngăn cái vòng lại.

::: figure fig:lyr-ring-stopped {fig=p8-04-ring-stopped width=1}
Hai cách để có một vết đều. Trái: sức căng thấp ở mép và cao ở đỉnh giọt, và bề mặt mang các hạt trở về giữa. Phải: các hạt dài mắc vào nhau ở bề mặt và không đi tới mép.
:::

Nếu bề mặt giọt có sức căng ở mép nhỏ hơn ở đỉnh, nó chạy vào trong và mang các hạt trở về giữa. Một giọt có chút cồn làm được điều này, vì nó khô nhanh và lạnh đi không đều. Với dòng chảy mạnh, các hạt dồn vào giữa, với dòng yếu hơn, chúng nằm đều [@mathijssen2023].

Còn một cách thứ hai, và nó không cần dòng chảy. Hãy lấy những hạt dài, chiều dài gấp ba lần rưỡi bề dày, thay cho những quả cầu. Chúng vẫn trôi đến bề mặt giọt. Nhưng ở đó, mỗi hạt dài làm cong mặt nước quanh nó, và hai chỗ cong thì hút nhau. Các hạt đan thành một tấm lưới thưa ở bề mặt, và tấm lưới không đi tới mép [@yunker2011]. Vết khô đều. Thêm một chút xà phòng, và cái vòng trở lại.

Ai bận tâm đến một vết bẩn? Những người in ấn, vì họ cần một lớp đều [@yunker2011]. Mực là một giọt có hạt bên trong, và một chữ chỉ đậm ở viền là một chữ in kém.

::: check chk:pulled-by-a-difference
1. Ba giọt nước nằm thành hàng và chạm nhau. Giọt ở giữa nhận một chút xà phòng. Bề mặt chạy về phía nào?
2. Một màng nước mỏng trên một tấm phẳng ấm ở bên trái và lạnh ở bên phải. Nó chạy về phía nào?
3. Vì sao trong một cốc nước không có giọt lệ, và vì sao trong một cốc cồn nguyên chất cũng không có?
4. Một giọt cà phê khô trên một tấm phẳng có phủ sáp. Mép của nó không bị giữ và trượt vào trong. Vết để lại trông thế nào?
:::

Mục này còn để ngỏ một câu hỏi. Một bề mặt nhận bao nhiêu giọt xà phòng thì thôi không chạy nữa? Bạn có thể tìm ra điều đó ở nhà, với một chiếc thuyền giấy.
