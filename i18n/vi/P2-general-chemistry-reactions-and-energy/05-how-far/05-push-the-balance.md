---
title: Làm lệch cân bằng
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/05-push-the-balance.md
source_hash: 73523987
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hỗn hợp đã yên thì cứ yên như thế cho đến khi có ai thay đổi điều gì đó. Bạn đẩy pit-tông, cho thêm một chất, hay hâm nóng chậu nước. Khi ấy $Q_\mathrm{r}$ và $K$ không còn bằng nhau, và phản ứng tiếp diễn cho đến khi chúng bằng nhau trở lại. Vì thế mọi câu hỏi của mục này đều được trả lời qua hai bước. Thay đổi ấy làm gì với $Q_\mathrm{r}$, và làm gì với $K$?

## Pit-tông {#sec:far-piston}

Ở phần mở đầu, bạn đã được mời dự đoán. Khí nâu đứng yên trong một xi lanh. Pit-tông đi xuống cho đến khi khí chỉ còn một nửa chỗ. Khí sẫm hơn hay nhạt hơn?

::: example ex:far-piston (Khí nâu còn một nửa chỗ)
Ở 25 °C và 1 bar, khí đã yên có $p(\ce{NO2}) = \qty{0.318}{bar}$ và $p(\ce{N2O4}) = \qty{0.682}{bar}$. Khi chỉ còn một nửa chỗ, cả hai áp suất tăng gấp đôi ngay lập tức, trước khi có phân tử nào kịp phản ứng:
$$ Q_\mathrm{r} = \frac{\qty{0.636}{}^2}{\qty{1.364}{}} = \qty{0.297}{}. $$
Nhiệt độ không đổi nên $K$ vẫn là 0,148. Thương số lớn gấp đôi số ấy, và phản ứng phải đi sang trái. Giả sử có thêm $y$ bar $\ce{N2O4}$ tạo thành. Việc đó lấy đi $2y$ bar $\ce{NO2}$:
$$ \frac{(\qty{0.636}{} - 2y)^2}{\qty{1.364}{} + y} = \qty{0.148}{}. $$
Phương pháp chia đôi cho $y = 0{,}086$. Vậy khi yên trở lại, khí có $p(\ce{NO2}) = \qty{0.463}{bar}$ và $p(\ce{N2O4}) = \qty{1.451}{bar}$.
:::

Hoá ra người đoán sẫm hơn và người đoán nhạt hơn đều đúng một phần. Khí nâu có ít chỗ hơn, nên xi lanh sẫm lại ngay tức thì. Rồi màu nhạt đi một chút, vì một số phân tử màu nâu ghép lại thành cặp. Nhìn từ bên cạnh, cuối cùng nó sẫm hơn trước khi đẩy, 0,463 so với 0,318, và nhạt hơn so với khoảnh khắc đầu tiên. Áp kế cũng cho thấy điều đó. Kim nhảy lên 2 bar rồi lùi dần về 1,91. @fig:far-pressure-boxes đếm từng nguyên tử.

::: figure fig:far-pressure-boxes {fig=p2-05-pressure-boxes width=1}
Cùng 32 nguyên tử nitơ, ba lần: khi đứng yên, ngay sau khi pit-tông đi xuống, và khi yên trở lại. Có thêm một cặp được tạo thành, và trong hộp bớt đi một phân tử.
:::

Hai áp suất cùng tăng bấy nhiêu lần, vậy tại sao thương số lại thay đổi? Vì trong đó $\ce{NO2}$ mang số mũ 2. Bình phương làm tử số tăng 4 lần, còn mẫu số chỉ tăng 2 lần. Trong một phản ứng có số phân tử khí hai bên bằng nhau, như @eq:far-iodide, các thừa số triệt tiêu, và bạn muốn nén mạnh đến đâu cũng được. Nói chung, nén thì có lợi cho phía có ít phân tử khí hơn.

## Thêm một chất {#sec:far-more-of-one}

Thêm một chất phản ứng vào thì nó nằm ở mẫu số của $Q_\mathrm{r}$. Thương số tụt xuống dưới $K$, và có thêm sản phẩm. Ta đã thấy điều đó với iodine trong @sec:far-quadratic. Lấy bớt một sản phẩm đi thì tử số nhỏ lại, và phản ứng đi tiếp để bù vào. Nếu bạn lấy nó đi liên tục, ngay cả một phản ứng có $K$ nhỏ cũng có thể đi đến cùng. Lò nung vôi làm việc này bằng ống khói của nó (@fig:far-kiln).

::: figure fig:far-kiln {fig=p2-05-kiln width=0.8}
Cùng một mẻ đá vôi nóng, hai lần. Trong lò kín, khí đạt đến áp suất $K$ và sự phân huỷ dừng lại. Ống khói thì mang khí đi, nên chừng nào còn đá thì chưa bao giờ yên. Đây là hình vẽ, không có gì trong đó được tính.
:::

Với hai ion, cũng quy tắc ấy trông gần như một trò ảo thuật. Trong nước có một ít phân tử bị tách:
$$ \ce{H2O(l) <=> H+(aq) + OH-(aq)}, \qquad K = \qty{1.0e-14}{}. $$ {#eq:far-water-ions}
Bản thân nước không có mặt trong thương số, nên tích của hai nồng độ luôn là $10^{-14}$. Trong nước tinh khiết, cả hai đều là $10^{-7}$ mol/L. Bây giờ có một chất khác mang $\ce{H+}$ vào cho đến khi nồng độ của nó là $10^{-3}$ mol/L. Khi đó $\ce{OH-}$ phải giảm xuống $10^{-11}$ mol/L. Ion này tăng mười nghìn lần thì ion kia giảm mười nghìn lần. @fig:far-water-ions cho thấy điều đó, và cả Chương 8 xoay quanh đường thẳng này.

::: figure fig:far-water-ions {fig=p2-05-water-ions width=0.8}
Hai ion của nước ở 25 °C. Mỗi dung dịch là một điểm trên đường thẳng, vì tích của hai nồng độ không đổi. Cả hai thang tính bằng mol/L, và mỗi vạch là nhân mười.
:::

## Nhiệt độ làm thay đổi hằng số {#sec:far-heat}

Áp suất và lượng chất làm thay đổi $Q_\mathrm{r}$. Chỉ nhiệt độ mới làm thay đổi $K$. Ta đã biết đủ để tìm ra nó thay đổi thế nào.

::: derivation der:far-van-t-hoff (Hằng số ở một nhiệt độ khác)
Thay $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ vào @eq:far-gibbs-constant rồi chia cho $RT$:
$$ \ln K = -\frac{\Delta H^\circ}{R}\,\frac{1}{T} + \frac{\Delta S^\circ}{R}. $$ {#eq:far-line}
Coi $\Delta H^\circ$ và $\Delta S^\circ$ là không đổi, như trong @sec:why-turning-point. Khi đó đồ thị của $\ln K$ theo $1/T$ là một đường thẳng có độ dốc $-\Delta H^\circ/R$. Viết phương trình này cho hai nhiệt độ rồi trừ đi. Entropy biến mất:
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right). $$ {#eq:far-van-t-hoff}
:::

::: lean der:far-van-t-hoff
**Máy tính đã kiểm tra điều này.** Lean kiểm tra @eq:far-van-t-hoff cho hai nhiệt độ bất kì trên không kelvin. Nó cũng kiểm tra cân bằng dịch về phía nào: $K$ lớn hơn ở nhiệt độ cao hơn khi và chỉ khi $\Delta H^\circ$ lớn hơn không. Nó coi $\Delta H^\circ$ và $\Delta S^\circ$ là không đổi. Với một phản ứng thật, điều đó đúng đến đâu thì chỉ phép đo mới nói được.
:::

Đây là phương trình của [van 't Hoff]{.idx}, người đã dựng nên lí thuyết về cân bằng động vào những năm 1880 [@vanthoff1896]. Một phản ứng thu nhiệt có đường thẳng đi xuống theo $1/T$, nên $K$ của nó tăng khi nóng lên. Phản ứng toả nhiệt thì ngược lại. Nói ngắn gọn, *nóng lên thì có lợi cho chiều thu nhiệt*. Lí do nằm trong Chương 4. Môi trường mất đi hay được thêm phần entropy $\Delta H^\circ/T$, và cũng ngần ấy nhiệt thì khi nóng hơn lại đáng giá ít hơn.

::: example ex:far-warm-tube (Ống khí ở 50 °C) {assume="constant-H-S"}
Phản ứng tách
$$ \ce{N2O4(g) <=> 2NO2(g)} $$
thu vào
$$ \Delta H^\circ = (2 \times \qty{33.18}{} - \qty{9.16}{})\ \unit{kJ/mol} = \qty{57.20}{kJ/mol}. $$
Từ 25 °C đến 50 °C, hiệu của $1/T$ là $-2{,}595\times10^{-4}$ trên mỗi kelvin, nên
$$ \ln\frac{K_2}{\qty{0.148}{}} = \frac{\qty{57200}{}}{\qty{8.314}{}} \times \qty{2.595e-4}{} = \qty{1.785}{}, \qquad K_2 = \qty{0.88}{}. $$
:::

Tức là lớn gấp sáu lần, chỉ vì 25 độ. Và điều này kiểm tra được. Hai anh em Natanson đã đo khối lượng riêng của khí ở 49,7 °C, và năm điểm của họ cho 0,88 trong @fig:far-alpha-against-pressure. Còn bảng số mà ta dựa vào thì được lập từ nhiệt và entropy ở 25 °C. Hai con đường gặp nhau, và @fig:far-van-t-hoff-line cho thấy điều đó với nhiều điểm hơn.

::: figure fig:far-van-t-hoff-line {fig=p2-05-van-t-hoff-line width=1}
$\ln K$ theo $1/T$. Các đường thẳng chỉ được tính từ bảng cho 25 °C, không dùng gì khác. Các chấm là khối lượng riêng đo được của khí nâu, do Deville và Troost đo ở 26,7 °C và 111,3 °C [@vanthoff1896, p. 154], và do anh em Natanson đo ở 49,7 °C. Phản ứng tách $\ce{N2O4}$ thu nhiệt, và đường của nó đi xuống về bên phải. Phản ứng tạo ammonia toả nhiệt, và đường của nó đi lên.
:::

Bạn cũng có thể dùng đường thẳng này theo chiều ngược lại. Lấy $K$ ở hai nhiệt độ, và độ dốc cho bạn $\Delta H^\circ$ mà không cần nhiệt lượng kế. Hai điểm của Deville và Troost cho 56,5 kJ/mol. Giá trị đo bằng nhiệt lượng kế là 57,20.

## Quy tắc nhớ nhanh và giới hạn của nó {#sec:far-rule-limits}

Nhiều cuốn sách gói tất cả những điều này vào một câu. *Nếu bạn tác động vào một hỗn hợp đang cân bằng, cân bằng sẽ chuyển dịch theo chiều làm giảm tác động đó.* Đây là [nguyên lí chuyển dịch cân bằng Le Chatelier]{.idx}. Nó ngắn, và nó đúng cho pit-tông và cho chậu nước nóng. Nhưng nó không nói "tác động" là gì, nên nó có thể làm bạn lạc hướng. Hãy nhìn @fig:far-lechatelier-fails. Hàng đầu tiên là pit-tông. Ở bốn hàng còn lại, có người cho thêm một chất khí hay một chất rắn.

::: figure fig:far-lechatelier-fails {fig=p2-05-lechatelier-fails width=1}
Một tác động làm gì với $Q_\mathrm{r}/K$, trong năm trường hợp. Ở 1 thì hỗn hợp vẫn yên. Dưới 1 thì phản ứng đi sang phải, trên 1 thì đi sang trái.
:::

- **Argon đi vào bình khí nâu, thể tích giữ nguyên.** Áp suất chung tăng. Phản ứng có chống lại không? Áp suất riêng phần của hai khí vẫn như trước, nên $Q_\mathrm{r}$ vẫn thế. Không có gì xảy ra.
- **Argon đi vào, và pit-tông lùi ra để áp suất chung giữ nguyên.** Bây giờ cả hai khí có nhiều chỗ hơn, và có thêm $\ce{N2O4}$ bị tách.
- **Thêm đá vôi vào lò nung.** Chất rắn không có mặt trong thương số. Áp suất của $\ce{CO2}$ giữ nguyên.
- **Nitơ đi vào một hỗn hợp đang tạo ammonia, ở áp suất không đổi.** Ai cũng nghĩ sẽ có thêm ammonia. Chừng nào nitơ còn chiếm chưa đến một nửa khối khí thì đúng là như vậy. Nhưng hãy lấy 6 mol nitơ, 2 mol hydrogen và 2 mol ammonia đang cân bằng, rồi thêm 1 mol nitơ. Khối khí phồng ra và làm loãng hydrogen, chất mang số mũ 3. $Q_\mathrm{r}$ *tăng* 4 phần trăm, nên ammonia phân huỷ và lại sinh thêm nitơ.

Trường hợp cuối luôn xảy ra khi nitơ đã chiếm hơn một nửa khối khí. Phần bài tập cho thấy vì sao. Ở đó quy tắc nhớ nhanh cho sai chiều, còn $Q_\mathrm{r}$ và $K$ cho chiều đúng. Vậy hãy dùng quy tắc để đoán, và dùng thương số để trả lời.

Có một thứ không làm thay đổi cả $Q_\mathrm{r}$ lẫn $K$, đó là [chất xúc tác]{.idx}. Nó không có mặt trong thương số nào, và nó không làm thay đổi năng lượng Gibbs của các chất. Nó làm cho cả hai chiều nhanh lên bấy nhiêu lần như nhau. Hỗn hợp vẫn đi đến đúng chỗ ấy, chỉ là sớm hơn.

::: check chk:push-the-balance
1. Một bình chứa $\ce{H2}$, $\ce{I2}$ và $\ce{HI}$ đang cân bằng được nén còn một nửa thể tích, ở nhiệt độ không đổi. $Q_\mathrm{r}$ thay đổi thế nào?
2. Với $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$, $\Delta H^\circ$ là $\qty{-41.2}{kJ/mol}$. $K$ ở 400 °C lớn hơn hay nhỏ hơn ở 25 °C?
3. Chậu nước ngâm ống khí nâu đi từ 25 °C xuống 0 °C. Hãy tính $K$ bằng @eq:far-van-t-hoff.
4. Có người nói: chất xúc tác giúp thu được nhiều ammonia hơn ở lúc cuối. Câu ấy sai ở đâu?
:::
