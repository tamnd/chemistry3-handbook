---
title: Một giọt nước ở lại
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/04-a-drop-that-stays.md
source_hash: f9404cd1
translator: agent:vi-2026-12
reviewed_by: ""
---

Mưa hắt vào cửa sổ. Những giọt nhỏ đáp xuống rồi nằm yên tại chỗ, mấy phút liền, trên một bức tường bằng kính. Rồi hai giọt gặp nhau, và giọt lớn hơn chảy xuống, cuốn theo những giọt khác. Vì sao những giọt nhỏ ở lại? Sự cân bằng trong @sec:wtn-the-balance không có câu trả lời. Trên một cái nền hoàn hảo, giọt nước sẽ trượt đi khi bị đẩy dù chỉ rất khẽ. Vậy cửa sổ không phải là một cái nền hoàn hảo.

## Phía trước và phía sau {#sec:wtn-front-and-back}

::: figure fig:wtn-drop-on-a-window {fig=p8-03-drop-on-a-window width=0.95}
Một giọt nước trên cửa sổ, nhìn từ bên cạnh. Mép dưới của nó dốc, mép trên thoải. Một giọt nước, một tấm kính, và hai góc.
:::

Hãy nhìn một giọt như thế từ bên cạnh. Trọng lượng kéo nó xuống, và nó đã thành lệch. Ở dưới nó phình ra, và góc ở đó lớn. Ở trên nó mỏng, và góc ở đó nhỏ. *Ở cả hai chỗ, mép đều nằm yên.* Vậy cùng tấm kính ấy và cùng thứ nước ấy cho phép nhiều góc khác nhau. Có cả một khoảng góc mà trong đó mép không di chuyển.

::: definition def:wtn-hysteresis (Hai giới hạn của góc) {lean="none: một định nghĩa của một đại lượng đo được"}
Một mép đang tiến ra trên chất rắn khô có *góc tiến* $\theta_\mathrm{a}$. Một mép đang rút về có *góc lùi* $\theta_\mathrm{r}$ nhỏ hơn. Giữa hai góc này, mép ở yên tại chỗ. Hiệu $\theta_\mathrm{a}-\theta_\mathrm{r}$ là **độ trễ góc tiếp xúc**.
:::

Bạn có thể đo cả hai góc bằng một giọt nước ở đầu kim. Đẩy thêm nước vào, và giọt nước trước hết dốc lên rồi mới bắt đầu loang ra. Dùng kim hút nước về, và giọt nước trước hết bẹt xuống rồi mới bắt đầu co lại.

| Chất rắn | góc tiến | góc lùi | hiệu | khoảng của $\gamma\cos\theta_\mathrm{c}$, mN/m |
| -------------------- | ------------ | ------------ | ------------ | ------------------------ |
| thuỷ tinh hữu cơ | 77,6° | 60,7° | 17° | 15,6 đến 35,5 |
| Teflon | 107,2° | 87,6° | 20° | −21,4 đến 3,0 |
| nylon | 91,0° | 52,5° | 39° | −1,3 đến 44,1 |

Table: Nước ở 22 °C trên ba chất dẻo. Trung bình của nhiều nhất ba ảnh, từ [@saini2026]. Cột cuối là do tính ra.

Vậy góc nào mới là góc tiếp xúc *thật*? Với chất rắn thật thì không có góc nào như thế. Các góc trong @sec:wtn-look-inside-the-water là góc tiến, và đáng lẽ phải ghi điều đó bên cạnh. Thói quen tốt là cho cả hai góc.

## Cái gì giữ mép giọt lại {#sec:wtn-what-holds-the-rim}

::: figure fig:wtn-pinned-rim {fig=p8-03-pinned-rim width=1}
Hai thứ giữ mép giọt lại. Bên trái, mép đứng ở một cạnh của nền, và nó phải dốc hơn rồi mới vượt qua được. Bên phải, một vết mỡ giữ nước yếu hơn chỗ xung quanh, và mép dừng lại trước vết ấy.
:::

Hai thứ giữ mép giọt lại, và nền thật nào cũng có cả hai. Thứ nhất là *hình dạng*. Ở cạnh của một vết xước, nền gập xuống. Một cái mép muốn đi tiếp cần có góc đúng so với hướng mới của nền, nên trước hết nó phải dốc hơn. Bạn đã biết điều này từ một cái cốc rót nước hơi cao hơn miệng. Thứ hai là *vết bẩn*. Ở chỗ nền dính mỡ, nước được lợi ít hơn. Mép giọt đợi trước chỗ ấy cho đến khi giọt đủ dốc. Trên đường về thì ngược lại. Một chỗ sạch giữ nước lâu hơn chỗ xung quanh.

Mỗi vết xước và mỗi vết bẩn là một bậc nhỏ trong năng lượng, và giọt nước cần một cú đẩy để vượt qua. Vậy hai góc này không phải là một tính chất của nước và thuỷ tinh. Chúng cho bạn biết tấm kính không đều đến mức nào. *Góc đo chất rắn, còn khoảng trải của góc đo sự lộn xộn của chất rắn.*

## Cửa sổ giữ được giọt nước to bao nhiêu? {#sec:wtn-how-large-a-drop}

Ở mép trên, tấm kính giữ giọt nước lên bằng $\gamma\cos\theta_\mathrm{r}$ cho mỗi mét bề rộng. Ở mép dưới, giọt nước bị kéo xuống bằng $\gamma\cos\theta_\mathrm{a}$. Nếu giọt rộng $w$ thì hiệu là

$$ F_\mathrm{hold} = k\,\gamma\,w\,(\cos\theta_\mathrm{r}-\cos\theta_\mathrm{a}). $$ {#eq:wtn-hold}

Chỉ số hold nghĩa là "giữ". Con số $k$ lo phần hình dạng của mép giọt. Trong bức tranh đơn giản nhất về một giọt nước, nó bằng 1. Các thí nghiệm tìm được những giá trị từ khoảng 0,5 đến hơn 1 một chút [@stern2025]. Chúng ta lấy 1 và nhớ rằng câu trả lời có thể sai đến một nửa. Giọt nước chảy khi phần trọng lượng dọc theo nền, $\rho V g\sin\alpha$, lớn hơn lực này. Với cửa sổ, $\alpha = 90°$.

::: example ex:wtn-window (Một giọt nước trên cửa sổ)
Một giọt nước trên cửa sổ có bụi rộng 5,0 mm. Góc của nó là 60° ở dưới và 30° ở trên. Nó có thể to đến đâu trước khi chảy?

*Lực giữ.* $\cos 30°-\cos 60° = 0{,}866-0{,}500 = 0{,}366$. Vậy $F_\mathrm{hold} = 0{,}0727\times 5{,}0\times10^{-3}\times0{,}366 = \qty{1.33e-4}{N}$.

*Thể tích.* $V = F_\mathrm{hold}/(\rho g) = 1{,}33\times10^{-4}/(998\times9{,}81) = \qty{1.36e-8}{m^3}$. Đó là 14 mm³.

*Nhìn lại.* Một chỏm cầu rộng như thế với góc 45° có 11 mm³, nên nó ở lại. Một chỏm rộng 6 mm có 19 mm³ mà chỉ được giữ đến mức 16 mm³, nên nó chảy. Bạn có thể kiểm tra điều này trong cơn mưa tới.
:::

Vì sao kích thước quyết định? Trọng lượng tăng theo luỹ thừa ba của bề rộng, còn lực giữ chỉ tăng theo bề rộng. Làm giọt nước rộng gấp đôi, và nó nặng gấp tám lần mà chỉ được giữ mạnh gấp đôi. Vậy *bức tường nào cũng có một giọt lớn nhất*, và luôn có một giọt đủ nhỏ để ở lại.

::: figure fig:wtn-stays-or-runs {fig=p8-03-stays-or-runs width=0.95}
Giọt lớn nhất mà một bức tường thẳng đứng giữ được, theo hiệu của hai cosin. Tính với $k = 1$ cho một chỏm cầu có góc nằm ở giữa, cho những chất rắn có góc khoảng 80°. Các điểm là ba chất dẻo với góc của riêng chúng, đo trong [@saini2026]. Dải màu cho thấy các giá trị của $k$ từ 0,5 đến 1,2.
:::

Có một phép kiểm tra rất đẹp cho điều này. Trên một miếng silicon nhẵn có một lớp như mỡ, một giọt 50 mm³ bắt đầu trượt khi nền nghiêng 8,6°, còn một giọt 20 mm³ thì ở 15,1°. Một giọt 3 mm³ không trượt chút nào, ngay cả trên tường thẳng đứng [@beitollahpoor2022]. Giọt có thể tích gấp hai lần rưỡi chỉ cần hơn một nửa độ dốc một chút.

Còn lá sen? Một giọt 10 mm³ được ấn lên chiếc lá rồi nhấc ra. Chiếc lá giữ nó nhiều nhất là 8 đến 18 phần triệu niutơn [@ensikat2011]. Đó là một phần mười đến một phần năm trọng lượng của giọt. Một chiếc lá giữ yếu như thế thì có góc phía trước và góc phía sau gần như nhau. Khi đó dấu ngoặc trong @eq:wtn-hold gần bằng 0, và lực giữ cũng gần bằng 0. *Giọt nước chảy vì hiệu của hai góc nhỏ, chứ không phải vì góc lớn.*

::: remark
**Mặt mới tốn bao nhiêu?** Một giọt đang trượt tạo ra ở phía trước bao nhiêu mặt mới thì trả lại ở phía sau bấy nhiêu. Trên nền hoàn hảo, hoá đơn bằng 0. Trên nền thật, mép giọt nhảy từ bậc này sang bậc khác. Ở mỗi cú nhảy, một ít nước vọt lên trước, và năng lượng của nó biến thành nhiệt. Lực giữ nhân với quãng đường chính là lượng nhiệt này. Với giọt nước trên cửa sổ, nó khoảng một phần mười milijun cho mỗi mét.
:::

::: check chk:a-drop-that-stays
1. Một giọt nước nằm trên nền ngang và khô dần. Mép của nó không di chuyển trong một thời gian dài. Trong lúc ấy, góc thay đổi thế nào?
2. Nước không thấm ướt Teflon. Vậy giọt nước có chảy đi dễ dàng không? Hãy dùng bảng.
3. Hai giọt bằng nhau trên cửa sổ nhập lại thành một giọt tròn. Trọng lượng tăng bao nhiêu lần, và lực giữ tăng bao nhiêu lần?
4. Trên cửa sổ bẩn, mưa để lại những giọt nhỏ, còn trên cửa sổ sạch, mưa để lại một lớp màng mỏng. Việc lau rửa đã thay đổi góc nào, và theo chiều nào?
:::
