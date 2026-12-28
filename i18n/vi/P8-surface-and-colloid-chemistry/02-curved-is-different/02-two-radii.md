---
title: Hai bán kính ở một điểm
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/02-two-radii.md
source_hash: 96d3369e
translator: agent:vi-2026-12
reviewed_by: ""
---

Quả cầu thì giống nhau theo mọi hướng. Quả lê không như vậy, và cái yên ngựa lại càng không. Áp suất phía sau một mặt là bao nhiêu khi mặt ấy cong kiểu này theo chiều trái phải và cong kiểu khác theo chiều trước sau? Và một cái màng có thể cong mà không có áp suất nào không?

## Quả lê {#sec:crv-the-pear}

::: figure fig:crv-two-radii-on-a-pear {fig=p8-02-two-radii-on-a-pear width=1}
Một điểm trên quả lê và hai đường tròn khớp với nó nhất. Một đường đi vòng quanh quả lê, đường kia đi dọc theo quả lê từ cuống xuống đáy. Chúng vuông góc với nhau.
:::

Hãy đặt ngón tay lên một điểm của quả lê. Theo một hướng, vỏ cong nhanh, theo hướng kia thì cong chậm. Ứng với mỗi hướng có một đường tròn khớp nhất với vỏ ở chỗ ngón tay bạn. Có hai đường đặc biệt: đường có bán kính nhỏ nhất và đường có bán kính lớn nhất. Chúng luôn vuông góc với nhau, và chúng ta gọi hai bán kính ấy là $r_1$ và $r_2$. Chúng nói hết những gì chúng ta cần biết về điểm ấy.

Bây giờ hãy làm lại phép tính ở @sec:crv-one-step-larger, nhưng cho một mảnh. Cắt ra khỏi mặt ấy một mảnh nhỏ, dài $a$ dọc theo đường tròn thứ nhất và dài $b$ dọc theo đường thứ hai. Đẩy nó ra ngoài một đoạn rất nhỏ $s$. Diện tích của nó tăng bao nhiêu?

Cạnh $a$ là một đoạn của đường tròn bán kính $r_1$. Sau khi đẩy, bán kính là $r_1 + s$, còn góc thì giữ nguyên. Vậy cạnh ấy dài ra với thừa số $1 + s/r_1$. Cạnh $b$ dài ra với thừa số $1 + s/r_2$. Diện tích mới là

$$ ab\left(1+\frac{s}{r_1}\right)\left(1+\frac{s}{r_2}\right) \approx ab + ab\,s\left(\frac1{r_1}+\frac1{r_2}\right). $$ {#eq:crv-patch}

Chúng ta đã bỏ phần có $s^2$, vì $s$ rất nhỏ. Mảnh ấy đã quét qua thể tích $ab\,s$, nên áp suất sinh công $\Delta p\,ab\,s$. Phần diện tích mới tốn $\gamma$ cho mỗi mét vuông. Thừa số $ab\,s$ có ở cả hai vế, và nó triệt tiêu:

$$ \Delta p = \gamma\left(\frac1{r_1}+\frac1{r_2}\right). $$ {#eq:crv-young-laplace}

Đây là định luật cho mặt *bất kì*. Với quả cầu, cả hai bán kính là $r$, và chúng ta trở lại $2\gamma/r$. Với một sợi nước tròn và dài, một bán kính là $r$ còn bán kính kia lớn vô hạn, vì sợi nước thẳng theo chiều dài của nó. Khi ấy $\Delta p = \gamma/r$, chỉ bằng một nửa của quả cầu. Boys cũng cho xem điều này. Một bong bóng bị kéo dài thành hình ống cân bằng với một bong bóng tròn rộng gấp đôi nó [@boyscv1890].

::: definition def:crv-mean-curvature (Độ cong trung bình) {lean="none: một định nghĩa; áp suất suy ra từ nó là một cân bằng công"}
Độ cong trung bình của một mặt tại một điểm là
$$ H = \frac12\left(\frac1{r_1}+\frac1{r_2}\right). $$
Một bán kính được tính là dương khi tâm của đường tròn ấy nằm ở phía trong, và là âm khi tâm nằm ở phía ngoài. Áp suất bên trong cao hơn $\Delta p = 2\gamma H$.
:::

Với một giọt, chúng ta chọn chất lỏng làm phía trong. Dấu là điều mới và quan trọng. Một mặt có thể cong về phía này theo một hướng, và cong về phía kia theo hướng khác. Khi ấy hai phần chống lại nhau.

## Một cái yên ngựa không có áp suất {#sec:crv-saddle}

::: figure fig:crv-saddle-with-no-pressure {fig=p8-02-saddle-with-no-pressure width=1}
Một màng xà phòng trên cái vòng dây uốn như viền của yên ngựa. Ở chính giữa, một đường cong lên và đường kia cong xuống, cả hai có cùng bán kính. Màng cong ở hầu như mọi điểm, thế mà áp suất ở hai phía bằng nhau.
:::

Hãy nghĩ đến một cái vòng dây có màng, cả hai phía đều thông với căn phòng. Phía trên là không khí, phía dưới là không khí, và đó là cùng một không khí. Vậy $\Delta p$ phải bằng 0, dù vòng dây trông thế nào. Nếu vòng phẳng thì màng phẳng. Nếu bạn uốn vòng, màng không thể phẳng nữa. Nhưng nó vẫn phải tuân theo @eq:crv-young-laplace, và với $\Delta p = 0$ thì chỉ còn một cách:

$$ \frac1{r_1} = -\frac1{r_2}. $$ {#eq:crv-minimal}

Ở mỗi điểm, màng cong lên bao nhiêu thì cong xuống bấy nhiêu. Một mặt như thế gọi là **mặt cực tiểu**. Cái tên đến từ giá tiền: trong mọi mặt gần giống nó và treo trên cùng một sợi dây, nó có diện tích nhỏ nhất. Màng xà phòng tìm ra nó trong chốc lát, không cần máy tính.

::: figure fig:crv-films-on-frames {fig=p8-02-films-on-frames width=1}
Bốn khung dây và màng của chúng: một vòng phẳng, một yên ngựa, hai vòng dây và một khối lập phương. Các màng luôn gặp nhau ba cái một, và góc giữa chúng là 120°.
:::

Khung thứ ba ở @fig:crv-films-on-frames là khung nổi tiếng nhất. Màng giữa hai vòng dây bằng nhau không đi thẳng từ vòng này sang vòng kia. Nó có một cái eo. Ở chỗ eo, một đường tròn đi vòng quanh trục, và tâm của nó ở bên trong. Đường tròn kia nằm dọc theo màng, và tâm của nó ở bên ngoài. Boys gọi đây là một mặt không có độ cong, vì ở mỗi điểm nó "cong bằng nhau về hai phía ngược nhau" [@boyscv1890].

::: example ex:crv-waist (Ở chỗ eo, phép cộng có đúng không?)
Một cái màng treo giữa hai vòng dây. Ở độ cao $z$ so với chỗ eo, bán kính của nó là $R(z) = a\cosh(z/a)$, trong đó $a$ là bán kính ở chỗ eo. Ở chỗ eo, đây có phải là một mặt không có áp suất không?

*Quanh trục.* Đường tròn có bán kính $a$, và tâm của nó ở bên trong. Nó cho $+1/a$.

*Dọc theo màng.* Gần chỗ eo, $\cosh(z/a) \approx 1 + z^2/(2a^2)$, nên $R \approx a + z^2/(2a)$. Một đường tròn bán kính $q$ rời khỏi điểm thấp nhất của nó theo $z^2/(2q)$. Vậy $q = a$. Tâm của nó ở bên ngoài, nên nó cho $-1/a$.

*Tổng.* $1/a - 1/a = 0$. Không có áp suất, đúng như một cái màng hở ở cả hai phía phải có.

*Cách thứ hai, bằng diện tích.* Lấy $a = \qty{3.00}{cm}$ và hai vòng ở $z = \pm\qty{2.00}{cm}$. Hai vòng có bán kính $3\cosh(0{,}667) = \qty{3.69}{cm}$. Diện tích của màng này là $\pi a^2\left(\frac{2z}{a}+\sinh\frac{2z}{a}\right) = \qty{87.6}{cm^2}$. Một cái ống thẳng giữa hai vòng có $2\pi\times3{,}69\times4{,}00 = \qty{92.8}{cm^2}$. Cái eo tiết kiệm được 6 %.
:::

Kéo hai vòng ra xa nhau, và cái eo mảnh dần. Việc ấy có giới hạn. Khi khoảng cách lớn hơn hai phần ba bề rộng của vòng thì không còn mặt nào như thế nữa. Màng thắt lại ở chỗ eo, và mỗi vòng giữ một màng phẳng của riêng mình.

## Một cái cổ nước {#sec:crv-neck-of-water}

Vì sao bạn xây được lâu đài bằng cát ẩm, mà không xây được bằng cát khô, cũng không xây được ở dưới nước?

::: figure fig:crv-neck-of-water {fig=p8-02-neck-of-water width=1}
Một cái cổ nước giữa hai hạt cát, cắt qua chính giữa. Một bán kính của bề mặt nó thì nhỏ và có tâm ở trong không khí. Bán kính kia đi vòng quanh cổ. Nước kéo hai hạt lại với nhau.
:::

::: example ex:crv-neck (Hai hạt cát ẩm)
Hai hạt tròn bán kính 0,20 mm chạm nhau. Một cái cổ nước giữ chúng. Bề mặt lõm của cổ có $r_1 = \qty{10}{µm}$, và quanh trục thì cổ có $r_2 = \qty{54}{µm}$. Hai hạt giữ nhau mạnh bao nhiêu?

*Các dấu.* Nước là phía trong. Tâm của đường tròn nhỏ nằm trong không khí, nên $r_1$ mang dấu âm.

*Áp suất.* $\Delta p = 0{,}0720\times\left(\dfrac{1}{54\times10^{-6}} - \dfrac{1}{10\times10^{-6}}\right) = \qty{-5.9e3}{Pa}$. Nước trong cổ có áp suất *thấp hơn* không khí.

*Lực.* Không khí ép hai hạt vào nhau trên diện tích $\pi r_2^2 = \qty{9.2e-9}{m^2}$. Điều này cho $\qty{5.4e-5}{N}$. Bề mặt quanh cổ cũng kéo, với $2\pi r_2\gamma = \qty{2.4e-5}{N}$. Cộng lại là $\qty{7.8e-5}{N}$.

*Như thế có nhiều không?* Một hạt thạch anh (2650 kg/m³) có khối lượng $\qty{8.9e-8}{kg}$ và trọng lượng $\qty{8.7e-7}{N}$. Cái cổ mang được khoảng chín mươi hạt.
:::

Trong cát khô không có cái cổ nào. Ở dưới nước không có không khí, nên không có bề mặt. Chỉ cát ẩm mới có cả hai. Hạt càng to thì càng khó: lực kéo tăng theo bán kính, còn trọng lượng tăng theo luỹ thừa ba của bán kính. Vì thế bạn xây được bằng cát ẩm mà không xây được bằng sỏi ẩm.

::: check chk:crv-two-radii
1. Một sợi nước và một giọt nước có cùng bán kính. Bên nào có áp suất cao hơn, và gấp bao nhiêu lần?
2. Một quả trứng nằm ngang. Ở đâu độ cong trung bình lớn hơn, ở đầu nhọn hay ở bên sườn?
3. Một cái màng treo trong một vòng dây uốn cong, trong một căn phòng. Có người đặt cái vòng vào một hộp kín và tăng áp suất không khí trong hộp. Màng có đổi hình dạng không?
4. Hai tấm kính phẳng nằm chồng lên nhau, ở giữa là một lớp nước mỏng. Mặt nước ở rìa lõm vào. Vì sao kéo hai tấm rời nhau thì khó, mà đẩy chúng trượt lên nhau thì dễ?
:::
