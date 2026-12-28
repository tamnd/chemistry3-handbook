---
title: Một con số, hai ý nghĩa
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/02-one-number-two-meanings.md
source_hash: 0e3f46ca
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một cái bảng, sức căng của nước ghi là 72,0 mN/m. Đó là lực trên mỗi mét. Mới một trang trước, nó là 72,0 mJ/m², mà đó là năng lượng trên mỗi mét vuông. Đây là một con số hay hai? Và nếu một bề mặt chỉ có một cái giá, thì làm sao nó kéo được vật gì?

## Một cái màng biết kéo {#sec:dro-a-film-that-pulls}

Một cái khung dây thép cho ta thấy điều đó. Ba cạnh được gắn chặt, còn cạnh thứ tư là một sợi dây mảnh trượt được. Một màng dung dịch xà phòng căng kín khung.

::: figure fig:dro-sliding-wire {fig=p8-01-sliding-wire width=1}
Một màng xà phòng trong khung. Sợi dây phía dưới trượt được. Màng muốn nhỏ lại nên kéo dây lên. Một quả cân nhỏ giữ dây ở yên chỗ.
:::

Hãy nhìn @fig:dro-sliding-wire. Không có quả cân thì dây trượt lên, màng nhỏ dần và dây chạy đến tận trên cùng. Quả cân quá nặng thì dây trượt xuống cho đến khi màng rách. Với đúng một quả cân nhất định, bạn để dây ở đâu nó ở yên đó. Lúc ấy màng đang ngắn hay đang dài đều không quan trọng.

Câu cuối là câu lạ lùng. Lò xo càng dài càng kéo mạnh. Màng thì không. Chúng ta đã biết lí do từ @fig:dro-trade-places-at-the-edge: một màng lớn hơn có nhiều phân tử ngoài rìa hơn, còn bản thân bề mặt vẫn như trước.

Bây giờ hãy để dây đi xuống một đoạn nhỏ $x$. Quả cân sinh công $Fx$. Màng đã rộng thêm, và mỗi mét vuông thêm ấy tốn $\gamma$. Diện tích mới là bao nhiêu? Dây dài $L$, nên một mặt của màng rộng thêm $Lx$. Nhưng màng có hai mặt.

::: figure fig:dro-film-has-two-faces {fig=p8-01-film-has-two-faces width=1}
Vẫn cái màng ấy, cắt ngang và vẽ dày quá mức rất nhiều. Có nước ở giữa hai bề mặt, một ở phía trước và một ở phía sau. Mỗi bề mặt kéo sợi dây bằng phần lực của riêng mình.
:::

Cả hai mặt trong @fig:dro-film-has-two-faces đều rộng thêm, nên diện tích mới là $2Lx$. Với chúng ta màng rất mỏng, nhưng với một phân tử thì nó là cả một biển rộng. Trong một màng 1 µm, từ mặt này sang mặt kia có chỗ cho khoảng 3000 phân tử nước. Hai bề mặt không hề biết đến nhau. (Ở Chương 9 có một cái màng mỏng đến mức chúng biết.)

Công của quả cân trả cho phần diện tích ấy:

$$ Fx = \gamma\cdot 2Lx \qquad\text{nên}\qquad F = 2\gamma L. $$ {#eq:dro-wire}

Đoạn đường $x$ đã biến mất. Điều này cũng có nghĩa là lực không phụ thuộc vào chiều dài của màng.

::: definition def:dro-surface-tension (Sức căng bề mặt) {lean="none: định nghĩa của một đại lượng đo được"}
Sức căng bề mặt $\gamma$ là lực mà một bề mặt của chất lỏng kéo lên một đoạn thẳng, chia cho độ dài của đoạn ấy:
$$ \gamma = \frac{F}{L}. $$
Lực nằm trong bề mặt và vuông góc với đoạn thẳng. Một cái màng có hai bề mặt, nên nó kéo với lực $2\gamma L$.
:::

Đây là cách nói về lực mà bạn đã gặp ở Tập P1, Chương 14. @def:dro-surface-energy trông như một định nghĩa khác. @eq:dro-wire cho thấy với một chất lỏng thì hai định nghĩa không thể khác nhau: nếu cái này đúng, thì cái kia suy ra từ công của quả cân.

::: example ex:dro-wire (Một sợi dây dưới một cái màng)
Nước pha sodium oleate (natri oleat), loại xà phòng làm từ dầu ô liu, có sức căng 25,0 mN/m [@maxwell1911]. Một màng của dung dịch ấy căng trong khung, và sợi dây dài 10,0 cm. Khối lượng bao nhiêu thì giữ được dây, nếu tính cả khối lượng của chính sợi dây? Kéo dây xuống 5,0 mm thì tốn bao nhiêu?

*Lực.* $F = 2\gamma L = 2\times\qty{0.0250}{N/m}\times\qty{0.100}{m} = \qty{5.00e-3}{N}$, tức 5,00 mN.

*Khối lượng.* $m = F/g = \qty{5.00e-3}{N}/(\qty{9.81}{m/s^2}) = \qty{5.10e-4}{kg}$. Đó là nửa gam, bằng khối lượng của một cái kẹp giấy nhỏ.

*Công.* $Fx = \qty{5.00e-3}{N}\times\qty{5.0e-3}{m} = \qty{2.5e-5}{J}$.

*Cách thứ hai.* Diện tích mới là $2\times\qty{0.100}{m}\times\qty{0.0050}{m} = \qty{1.0e-3}{m^2}$, tức mười xentimét vuông. Với 25,0 mJ cho mỗi mét vuông thì tốn $\qty{2.5e-5}{J}$. Hai cách cho cùng một kết quả, đúng như phải thế.
:::

## Hai đơn vị {#sec:dro-two-units}

::: figure fig:dro-two-units-one-number {fig=p8-01-two-units-one-number width=1}
Một bước đi của sợi dây, tính hai lần. Bên trái là lực nhân với đoạn đường. Bên phải là diện tích nhân với giá. Hai hình chữ nhật có cùng một cỡ.
:::

Một jun bằng một niutơn nhân với một mét. Vậy một jun trên mỗi mét vuông là một niutơn trên mỗi mét:

$$ 1\,\frac{\mathrm{J}}{\mathrm{m^2}} = 1\,\frac{\mathrm{N\,m}}{\mathrm{m^2}} = 1\,\frac{\mathrm{N}}{\mathrm{m}}. $$ {#eq:dro-two-units}

Con số 72,0 mang đơn vị nào trong hai đơn vị cũng được. Hãy chọn đơn vị hợp với câu hỏi. Với một giọt, một đám sương hay một cái màng đang rộng ra, hãy tính bằng jun trên mỗi mét vuông. Với một sợi dây, một cái ống hay cái chân của một con côn trùng đứng trên nước, hãy tính bằng niutơn trên mỗi mét của đường mà bề mặt kết thúc ở đó.

Một lời cảnh báo về chất rắn. Trong chất lỏng, khi bề mặt rộng ra thì các phân tử mới từ bên trong đi lên. Trong chất rắn, chúng không đi được. Nếu bạn kéo giãn bề mặt của một miếng kim loại, vẫn những nguyên tử ấy nằm đó và cách nhau xa hơn. Vì thế với một chất rắn, cái giá của bề mặt mới và lực kéo của bề mặt cũ có thể là hai con số khác nhau. Trong tập này, chữ sức căng dành cho chất lỏng. Với chất rắn, chúng ta nói năng lượng bề mặt.

::: pitfall
Đừng quên đếm số mặt. Một màng trong khung và một bong bóng xà phòng có hai mặt. Một giọt, một bọt khí trong nước và mặt trên của cốc nước có một mặt. Thừa số 2 này là chỗ dễ nhầm nhất trong các phép tính của chương.
:::

## Vì sao nó kéo sang ngang? {#sec:dro-why-sideways}

Có thể còn một điều làm bạn băn khoăn. Những láng giềng mà một phân tử trên cùng bị thiếu là những láng giềng ở *phía trên* nó. Còn sức căng thì kéo *dọc theo* bề mặt. Làm sao một chỗ thiếu ở phía trên lại sinh ra lực kéo sang ngang?

Khó khăn ấy tan đi nếu bạn không hỏi về một phân tử riêng lẻ. Hãy kẻ một đường thẳng đứng xuyên xuống chất lỏng, và hỏi nửa trái tác dụng lên nửa phải thế nào. Có hai phần. Những phân tử cách nhau một khoảng nhỏ thì hút nhau. Những phân tử chạm vào nhau thì đẩy nhau ra. Ở sâu trong chất lỏng, hai phần này cân bằng nhau. Lực đẩy chỉ đến từ những láng giềng gần nhất đang chạm vào, và nó mạnh gần như nhau theo mọi hướng. Lực hút vươn xa hơn. Gần mặt trên, các phân tử đã mất những phân tử ở phía trên, nên chúng bị ép vào nhau ít hơn, và lực đẩy yếu đi theo mọi hướng. Nhưng ở bên trái và bên phải, những láng giềng hút chúng thì gần như vẫn còn đủ. Vì thế sát bề mặt, trong một lớp chỉ dày vài phân tử, lực hút sang ngang thắng lực đẩy. Nửa trái kéo nửa phải [@marchand2011].

Vậy chỗ thiếu nằm ở phía trên, còn sự cân bằng bị nó phá vỡ là cân bằng theo chiều ngang. Lực kéo nằm trong vài lớp phân tử ngoài cùng. Đó là lí do một màng 1 µm kéo mạnh bằng cả mặt của một cái hồ.

## Một cái thang của các sức căng {#sec:dro-ladder-of-tensions}

::: figure fig:dro-ladder-of-tensions {fig=p8-01-ladder-of-tensions width=1}
Sức căng của tám chất lỏng. Mỗi bước sang phải trên trục là một phép nhân. Nitơ ở 77 K, oleate ở nhiệt độ của bảng cũ, triolein ở 20 °C, các chất khác ở 25 °C. Số liệu từ [@webbook2026], [@jasper1972] và [@maxwell1911].
:::

@fig:dro-ladder-of-tensions đặt tám chất lỏng lên cùng một trục. Chúng tụ thành từng nhóm, và mỗi nhóm có một loại liên kết riêng.

Thấp nhất là nitơ lỏng với 8,9 mN/m. Phân tử của nó chỉ có thứ lực yếu mà phân tử nào cũng có, mà lại có ít. Tiếp theo là các chất lỏng cháy được và các loại dầu, từ 18 đến 35. Triolein là chất béo chính của dầu ô liu. Phân tử của nó lớn gấp hơn năm mươi lần phân tử nước, vậy mà sức căng của nó chỉ bằng một nửa. Điều quyết định không phải là phân tử to bao nhiêu, mà là trên mỗi mét vuông bề mặt có bao nhiêu năng lượng.

Nước bỏ xa tất cả những chất ấy, với 72. Không loại dầu nào, không loại alcohol nào lại gần được. Phân tử nước nhỏ và có đến bốn liên kết hydrogen, nên dưới mỗi mét vuông có rất nhiều liên kết.

Rồi đến một khoảng trống rộng, và mãi bên phải là thuỷ ngân với 485. (Thuỷ ngân là chất độc, nhất là ở dạng hơi [@epamercuryhealth2026]. Ở đây nó chỉ là một con số trong bảng.) Một kim loại được giữ lại với nhau nhờ những electron thuộc về mọi nguyên tử. Không có mặt tốt nào để một nguyên tử giữ lại trong chất lỏng. Điều này không liên quan gì đến việc thuỷ ngân nặng: carbon disulfide có khối lượng riêng lớn hơn nước, vậy mà sức căng của nó chỉ là 32 mN/m [@maxwell1911].

Con số 72 đem lại gì cho bạn? Hãy so nó với những thứ bạn quen. Một mét vuông mặt nước tốn 72 mJ. Với năng lượng ấy, bạn nâng được một quả táo 100 g lên 7 cm. Như thế chẳng nhiều nhặn gì. Bề mặt chỉ trở nên quan trọng khi có rất nhiều bề mặt, hoặc khi vật ở cạnh nó nhỏ. Nhỏ đến mức nào? Mục sau đem câu ấy hỏi một giọt nước.

::: check chk:dro-number-two-units
1. Trong cùng một khung, một màng xà phòng dài gấp đôi một màng khác. Màng nào kéo dây mạnh hơn?
2. Một cái vòng bằng dây mảnh nằm trên mặt nước, và bạn nhấc nó lên. Một màng nước đi lên theo, cả ở phía trong lẫn phía ngoài sợi dây. Bạn phải kéo với lực gấp mấy lần tích của $\gamma$ và chu vi cái vòng?
3. Sức căng 25 dyn/cm trong một cuốn sách cũ là lớn hay nhỏ? (1 dyn là $10^{-5}$ N.)
4. Ở cùng một nhiệt độ, chất nào có sức căng lớn hơn: chất lỏng có phân tử to nhưng hầu như không hút nhau, hay chất lỏng có phân tử nhỏ giữ nhau rất chặt? Bạn sẽ tra những con số nào?
:::
