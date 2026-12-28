---
title: Một chuyến đi không có kế hoạch
source: content/M2-solid-state-chemistry/11-ions-that-walk/02-a-walk-without-a-plan.md
source_hash: e9c0d660
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ion nhảy vào chỗ trống bên cạnh, và thế là nó mắc lại ở đó. Chỗ trống đã đi nơi khác. Nếu vậy, làm sao một điện tích qua được một tinh thể có hàng tỉ tỉ ion? Và thứ gì đi được bao xa?

## Ai cũng đi một bước {#sec:hop-one-step}

Hãy xếp tám ion thành một hàng, với một chỗ trống ở đầu bên phải. Điện trường đẩy chúng sang phải. Ion số 8 nhảy trước, vì chỉ mình nó nhảy được. Khi ấy chỗ cũ của nó trống, và ion số 7 nhảy. Cứ thế tiếp tục.

::: figure fig:hop-line {fig=m2-11-everybody-moves-one-step width=1 interactive=everybody-moves-one-step}
Một hàng ion giữa hai hàng chloride. Sau tám cú nhảy, mỗi ion đã đi một bước, và không ion nào đi hai bước.
:::

Hãy nhìn hàng cuối của @fig:hop-line. Không ion nào đi suốt cả hàng. Nhưng cả hàng đã dời đi một chỗ, và điện tích được chở đi bằng đúng điện tích của một ion chạy từ đầu này đến đầu kia. Dòng điện qua một chất rắn là tổng của nhiều bước ngắn, và không ai phải đi xa.

Bạn đã thấy một điều tương tự trong nước, ở đó một điện tích được chuyền tay từ phân tử này sang phân tử khác, dù không proton nào đi hết quãng (@sec:mob-relay). Và bạn đã thấy nó ở lỗ trống trong chất bán dẫn.

Hàng ion này còn cho thấy điều thứ hai. Tám cú nhảy là của tám ion, nhưng chỉ của một chỗ trống. Trong tinh thể, chỉ có chỗ trống là lúc nào cũng đi. Vì vậy chúng ta đi theo nó.

## Chuyến đi của một chỗ trống {#sec:hop-gap-walks}

Khi không có điện trường, không gì bảo chỗ trống phải đi đâu. Trong muối nó có mười hai hàng xóm cùng loại, tất cả đều cách nó 399 pm. Ion nào trong mười hai ion ấy cũng nhảy vào được. Rồi một ion khác lại nhảy, và chỗ trống không nhớ mình từ đâu tới. Đây là một chuyến đi không có kế hoạch, một chuyến đi ngẫu nhiên (@def:stw-random-walk). Bạn thấy một chuyến như thế trong @fig:hop-one-walk, trên một lớp phẳng mà mỗi chỗ có sáu hàng xóm.

::: figure fig:hop-one-walk {fig=m2-11-walk-of-one-gap width=1}
Một trăm cú nhảy của một chỗ trống. Đây là chuyến đi đầu tiên mà chương trình tạo ra. Chuyến thứ hai trông sẽ khác.
:::

Nhiều bước đi lại trên đất cũ. Vậy nó đi được bao xa? Một chuyến đi nói được ít, nên hãy hỏi trung bình của nhiều chuyến. Với những bước dài $s$ theo hướng bất kì, trung bình của các *bình phương* rất đơn giản: sau $N$ cú nhảy, nó là $Ns^2$.

::: derivation der:hop-diffusion (Từ các cú nhảy đến hệ số khuếch tán) {lean="none: một phép dẫn dùng trung bình trên nhiều chuyến đi; định luật căn bậc hai được chứng minh ở Tập T2"}
*Ta cần:* mỗi cú nhảy dài $s$, không cú nhảy nào biết về cú trước nó, và mọi hướng đều có khả năng như nhau.

1. Quãng từ điểm xuất phát là tổng của mọi cú nhảy, $\vec R = \vec s_1 + \vec s_2 + \dots + \vec s_N$.
2. Bình phương nó. Có $N$ số hạng dạng $\vec s_i\cdot\vec s_i = s^2$, và nhiều số hạng trộn $\vec s_i\cdot\vec s_j$.
3. Lấy trung bình trên nhiều chuyến đi. Một số hạng trộn dương nhiều lần bằng âm, vì cú nhảy $j$ không biết gì về cú nhảy $i$. Vậy các số hạng ấy cộng lại bằng 0, và $\langle R^2\rangle = Ns^2$.
4. Trong thời gian $t$ có $N = \Gamma t$ cú nhảy. Vậy $\langle R^2\rangle = \Gamma s^2 t$.
5. Hệ số khuếch tán được định nghĩa bằng $\langle x^2\rangle = 2Dt$ dọc theo một đường thẳng (@eq:stw-two-d-t). Không gian có ba đường như thế, và không đường nào đặc biệt. Vậy $\langle R^2\rangle = 6Dt$.
6. So bước 4 với bước 5:
$$ D = \frac{\Gamma s^2}{6} . $$ {#eq:hop-d}

*Nó nói gì.* Nhảy nhiều và nhảy xa: $D$ tăng theo số cú nhảy, và theo *bình phương* độ dài của chúng.
:::

::: figure fig:hop-clouds {fig=m2-11-spread-of-many-walks width=1}
Vị trí của 200 chỗ trống sau 10, 40 và 160 cú nhảy, tất cả xuất phát từ cùng một điểm. Vòng tròn có bán kính $\sqrt{N}$ bước. Số cú nhảy gấp bốn làm nó rộng gấp đôi.
:::

Câu hỏi "bao xa" không có một câu trả lời duy nhất. Trong @fig:hop-clouds, có kẻ đi rất xa, có kẻ đã về lại nhà. Vòng tròn là một khoảng cách điển hình, và chúng ta sẽ viết nó là $\sqrt{Ns^2} = \sqrt{6Dt}$.

## Một giờ đi được bao xa? {#sec:hop-hour}

Bây giờ bạn trả lời được câu hỏi ở đầu chương.

::: example ex:hop-hour (Một giờ ở 1000 K)
*Một chỗ trống trong muối thực hiện $\Gamma = \qty{9.3e8}{s^{-1}}$ cú nhảy, mỗi cú 399 pm (@ex:hop-hops). Hệ số khuếch tán của nó là bao nhiêu? Sau một giờ nó cách điểm xuất phát bao xa?*

*Hệ số khuếch tán.*
$$ D = \frac{\qty{9.3e8}{s^{-1}} \times (\qty{3.99e-10}{m})^2}{6} = \qty{2.5e-11}{m^2/s} . $$

*Số cú nhảy.* Một giờ có 3600 s, vậy $N = 3{,}3 \times 10^{12}$.

*Khoảng cách.* $\sqrt{N}\,s = 1{,}8 \times 10^{6} \times \qty{3.99e-10}{m} = \qty{7.3e-4}{m}$, tức 0,73 mm.

*Nhìn lại.* Dùng $\sqrt{6Dt}$, bạn được cùng kết quả. Nếu xếp mọi cú nhảy thành một đường thẳng, chúng dài 1,3 km. Chuyến đi không có kế hoạch đưa chỗ trống đi chưa đến một milimét. Vậy dự đoán thứ hai trong phần "Dự đoán" là dự đoán đúng.
:::

::: figure fig:hop-ways {fig=m2-11-far-in-hops-near-in-space width=1}
Cùng một chỗ trống sau ba khoảng thời gian. Quãng phải đi tăng theo thời gian, còn khoảng cách chỉ tăng theo căn bậc hai của thời gian.
:::

Sau một ngày là 3,6 mm, và sau một năm là 7 cm. Bạn biết chiếc đồng hồ này (@law:stw-clock): đi xa gấp đôi thì cần thời gian gấp bốn. Nó chi phối mọi chuyến đi loại này, trong chất khí, trong nước và trong tinh thể. Trong chất rắn các con số nhỏ hơn, và khi làm ra chất rắn thì đó là một phiền toái thật sự (@sec:mks-clock).

*Còn một ion thì sao?* Một ion chỉ nhảy được khi có một chỗ trống ở bên cạnh. Nếu cứ 10 000 chỗ có một chỗ trống, thì số cú nhảy của ion ít hơn của chỗ trống 10 000 lần. Khoảng cách đi theo căn bậc hai, nên nó ngắn hơn 100 lần, khoảng 7 µm trong một giờ. Thật ra còn ít hơn một chút. Với ion, các cú nhảy không phải là không có trí nhớ. Ngay sau khi nó nhảy, chỗ trống nằm ở phía sau nó, và dễ nhất là nhảy trở lại.

::: figure fig:hop-check-far {fig=m2-11-check-four-times-longer width=0.8}
Sau một giờ, một chỗ trống thường cách điểm xuất phát 20 µm. Sau bốn giờ thì nó ở đâu?
:::

::: check chk:hop-four-times
1. Vòng nào trong ba vòng của @fig:hop-check-far là đúng?
2. Khi nào thì khoảng cách điển hình là 200 µm?
3. Trong một chất rắn thứ hai, mỗi cú nhảy ngắn bằng một nửa nhưng nhiều gấp bốn. $D$ của nó so với chất thứ nhất thì thế nào?
4. Sau tám cú nhảy trong @fig:hop-line, ion số 3 đã đi bao nhiêu bước, và chỗ trống đã đi bao nhiêu bước?
:::
