---
title: Những sóng đúng nhịp
source: content/A3-instrumental-analysis/04-build-a-spectrometer/01-waves-in-step.md
source_hash: 22a10a72
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tấm phim làm gì? {#sec:grt-what-the-film-does}

Hãy nhìn tấm phim dưới một kính hiển vi mạnh. Bạn thấy điều mà @fig:grt-film vẽ: những vạch thẳng, vạch này bên cạnh vạch kia, 500 vạch trong mỗi milimét. Ta vẽ như thể ánh sáng chỉ đi qua chỗ giữa hai vạch, vậy tấm phim là một dãy khe. Tấm phim thật thì trong ở mọi chỗ, và các gờ của nó chỉ giữ ánh sáng chậm lại một chút. Điều này làm thay đổi độ sáng của mỗi màu, chứ không làm thay đổi hướng đi của nó. Trong cả hai trường hợp, từ giữa khe này đến giữa khe bên cạnh là 2000 nm.

::: figure fig:grt-film {fig=a3-04-film-under-a-lens width=0.9}
Một mẩu của tấm phim, một con vi khuẩn và một phần của sợi tóc, tất cả theo cùng một tỉ lệ. Con vi khuẩn dài bằng khoảng cách giữa hai khe. Kích thước của sợi tóc và của con vi khuẩn là những giá trị thường gặp [@bionumbershair2026; @bionumbersecoli2026].
:::

Như thế là nhỏ. Một sợi tóc 70 µm che được 35 khe. Nhưng với ánh sáng thì không nhỏ. Ánh sáng lam có bước sóng khoảng 450 nm, vậy giữa khe này và khe bên cạnh có chỗ cho bốn sóng rưỡi của nó. Ánh sáng đỏ 650 nm có chỗ cho ba sóng. Vì thế tấm phim phân biệt được lam với đỏ: nó là một cây thước có các vạch chỉ cách nhau vài bước sóng.

::: definition def:grt-grating (Cách tử nhiễu xạ) {lean="none: định nghĩa một đồ vật, không có gì để chứng minh"}
**Cách tử nhiễu xạ** là một dãy nhiều khe hay nhiều vạch giống nhau, cách đều nhau. Khoảng cách $d$ từ khe này đến khe bên cạnh gọi là *khoảng cách khe*.
:::

Một cách tử có thể cho ánh sáng đi qua, như tấm phim. Nó cũng có thể là một cái gương có những vạch rất mảnh, như trong phần lớn các máy. Quy tắc thì cả hai như nhau.

## Sóng này đi sau sóng kia {#sec:grt-two-slits}

Vì sao mỗi màu đi theo hướng riêng của mình? Ta chỉ lấy hai khe, và ánh sáng một màu rọi vuông góc vào chúng. Sau các khe, ánh sáng toả rộng ra. Ta xét một hướng, lệch góc $\theta$ so với hướng đi thẳng.

::: figure fig:grt-two-slits {fig=a3-04-two-slits-in-step width=0.9}
Hai khe và một hướng. Sóng phía dưới phải đi xa hơn sóng phía trên. Bên trái, đoạn đi thêm bằng đúng một bước sóng, và hai sóng đúng nhịp. Bên phải, nó bằng nửa bước sóng, và hai sóng triệt tiêu nhau. Các sóng được vẽ dọc theo hai đường đi.
:::

Sóng từ khe này có đường đi dài hơn sóng từ khe kia (@fig:grt-two-slits). Nếu đoạn đi thêm bằng đúng một bước sóng thì đỉnh sóng gặp đỉnh sóng, và ta có ánh sáng mạnh. Nếu nó bằng nửa bước sóng thì đỉnh gặp hõm, và theo hướng này không có ánh sáng. Vì sao các sóng cộng với nhau như thế là chuyện của Tập E3 bộ Physics 3.0. Ở đây ta chỉ dùng điều đó.

::: derivation der:grt-two-slits (Từ hai khe đến quy tắc) {lean="none: một hình vẽ có góc vuông, và việc các sóng lệch nhau đúng một số nguyên bước sóng thì đúng nhịp"}
**Bước 1.** Vẽ hai đường đi, cả hai lệch góc $\theta$. Nơi bạn nhìn ở rất xa so với $d$, nên hai đường đi song song với nhau.

**Bước 2.** Từ khe phía trên, kẻ một đoạn thẳng vuông góc với đường đi phía dưới. Kể từ đoạn thẳng này, hai đường đi dài bằng nhau. Vậy sóng phía dưới chậm hơn một đoạn ngắn, từ khe của nó đến đoạn thẳng vừa kẻ.

**Bước 3.** Đoạn ngắn ấy là một cạnh của tam giác vuông. Cạnh dài nhất của tam giác là $d$. Góc đối diện với đoạn ngắn là $\theta$, vì đoạn thẳng vừa kẻ vuông góc với đường đi, cũng như dãy khe vuông góc với hướng đi thẳng. Vậy đoạn ngắn bằng $d \sin\theta$.

**Bước 4.** Hai sóng đúng nhịp khi đoạn ấy bằng một số nguyên bước sóng: $0$, $\lambda$, $2\lambda$, và cứ thế tiếp tục. Vậy $d\sin\theta = m\lambda$ với $m = 0, 1, 2, \dots$
:::

Thế còn khe thứ ba, hay khe thứ một trăm? Mỗi khe cách khe bên cạnh cùng một khoảng. Vậy nếu sóng thứ hai chậm hơn sóng thứ nhất một bước sóng, thì sóng thứ ba chậm hai bước, và sóng thứ một trăm chậm 99 bước. Tất cả đều là số nguyên. Hễ hai khe cạnh nhau đúng nhịp thì cả dãy đúng nhịp.

::: law law:grt-orders (Quy tắc của cách tử) {evidence=lab:grt-own-spectrometer lean="none: một định luật tự nhiên về sóng; phần toán của nó là der:grt-two-slits"}
Ánh sáng có bước sóng $\lambda$ rọi vuông góc vào một cách tử có khoảng cách khe $d$. Phía sau cách tử, ánh sáng mạnh theo các hướng $\theta$ thoả mãn

$$ d\,\sin\theta = m\,\lambda, \qquad m = 0, 1, 2, \dots $$ {#eq:grt-orders}

Số nguyên $m$ gọi là *bậc*.
:::

Giờ hãy đọc lại ba ngọn đèn của trang đầu. Bậc 0 là hướng đi thẳng. Ở đó đoạn đi thêm bằng 0 với mọi màu, nên các màu ở lại với nhau, và ngọn đèn có màu trắng. Bậc một có màu lam ở góc nhỏ hơn và màu đỏ ở góc lớn hơn. Quy tắc đúng cho cả hai bên, nên có hai dải màu.

Với tấm phim có $d = 2000$ nm, các góc của bậc một là

| Màu | lam | lục | vàng | đỏ |
| --- | --: | --: | --: | --: |
| Bước sóng, nm | 450 | 550 | 600 | 650 |
| $\sin\theta = \lambda/d$ | 0,225 | 0,275 | 0,300 | 0,325 |
| $\theta$ | 13,0° | 16,0° | 17,5° | 19,0° |

Từ lam đến đỏ chỉ có sáu độ. Như thế không nhiều, và một cái hộp dài sẽ làm nó rộng ra.

## Bạn thấy mỗi màu bao nhiêu lần? {#sec:grt-how-many-orders}

Quy tắc còn có bậc hai, với $m = 2$. Có thật thế không? Có. Ai nhìn ngọn đèn sau tờ giấy, theo các quy tắc ở @sec:a3-light, rồi nhìn xa hơn sang bên cạnh, sẽ thấy một dải màu thứ hai. Dải ấy rộng hơn dải thứ nhất và thường mờ hơn.

Có bao nhiêu dải? Sin của một góc không bao giờ lớn hơn 1. Vậy $m\lambda$ không thể lớn hơn $d$, và bậc lớn nhất là số nguyên lớn nhất trong $d/\lambda$.

::: example ex:grt-four-orders (Bốn lần lam và ba lần đỏ)
Ánh sáng lam 450 nm có bao nhiêu bậc sau một tấm phim có 500 khe trong một milimét? Còn ánh sáng đỏ 650 nm? Điều gì thay đổi nếu có 1000 khe trong một milimét?

*Lam.* $d/\lambda = 2000/450 = 4{,}4$, vậy có 4 bậc. Các góc là 13,0°; 26,7°; 42,5° và 64,2°.

*Đỏ.* $2000/650 = 3{,}1$, vậy có 3 bậc, ở 19,0°; 40,5° và 77,2°.

*Với 1000 khe trong một milimét*, khoảng cách khe là 1000 nm. Lam có $1000/450 = 2{,}2$, vậy có 2 bậc. Đỏ có $1000/650 = 1{,}5$, vậy có một bậc.

*Có hợp lí không?* Hãy nhìn các góc. Bậc hai của lam ở 26,7° vẫn nằm ngoài bậc một của đỏ ở 19,0°. Nhưng bậc bốn của lam ở 64,2° lại đến trước bậc ba của đỏ ở 77,2°. Với ánh sáng tím 400 nm, chuyện này đến sớm hơn một bậc: bậc ba của nó, ở 36,9°, đến trước bậc hai của đỏ ở 40,5°. Từ bậc hai trở đi, các cái quạt chồng lên nhau (@fig:grt-orders). Sau này điều đó sẽ gây rắc rối.
:::

::: figure fig:grt-orders {fig=a3-04-orders-of-blue-and-red width=1}
Các cái quạt của ánh sáng lam 450 nm và ánh sáng đỏ 650 nm sau một tấm phim có 500 khe trong một milimét. Số ở mỗi tia là bậc của nó. Các hướng do tính toán mà có; phía bên kia của tấm phim cũng y như thế.
:::

::: check chk:grt-orders
Một tấm phim có 600 khe trong một milimét. Ánh sáng lục 550 nm rọi vuông góc vào nó. Ba trong bốn tia ở @fig:grt-check-orders thuộc về ánh sáng này. Tia nào bị vẽ nhầm?
:::

::: figure fig:grt-check-orders {fig=a3-04-check-count-the-orders width=0.9}
Dùng cho @chk:grt-orders.
:::

## Vì sao không phải hai khe mà là mười nghìn? {#sec:grt-many-slits}

Hai khe đã tách được ánh sáng. Vậy vì sao tấm phim có nhiều khe đến thế?

Hai sóng chỉ triệt tiêu nhau hoàn toàn theo một hướng. Lệch sang bên một chút, chúng chỉ gần như ngược nhịp, và vẫn còn lại chút ánh sáng. Vì thế hai khe cho những sọc rộng và mờ. Lam và lục sẽ chồng lên nhau.

Giờ hãy lấy năm mươi khe, và đi lệch một chút khỏi hướng sáng. Hai khe cạnh nhau vẫn gần như đúng nhịp. Nhưng độ lệch cộng dồn dọc theo dãy. Nếu mỗi sóng chậm thêm một phần năm mươi bước sóng, thì khe 26 chậm hơn khe 1 nửa bước sóng, và hai khe này triệt tiêu nhau. Khe 27 triệt tiêu khe 2, và cứ thế, cho đến khi chẳng còn gì. Chỉ cần lệch sang bên một chút xíu là đã tối.

::: figure fig:grt-one-angle {fig=a3-04-one-colour-one-angle width=1}
Độ sáng theo hướng, với ánh sáng 550 nm và các khe cách nhau 2000 nm. Với 2 khe, các sọc rộng. Với 5 khe, chúng hẹp hơn, và với 50 khe chúng thành những vạch. Mỗi đường cong được vẽ sao cho điểm cao nhất của nó bằng 1. Tính cho những khe hẹp hơn bước sóng rất nhiều.
:::

::: figure fig:grt-dozen {fig=a3-04-slits-by-the-dozen interactive=slits-by-the-dozen width=1}
Thêm khe vào và xem cái vạch. Trên bản in, bạn thấy 2, 4, 10 và 30 khe ở gần bậc một của ánh sáng lục. Trên bản web, bạn chọn số khe, và chọn một màu thứ hai ở bên cạnh màu thứ nhất.
:::

Vậy hướng thì giữ nguyên, còn vạch thì hẹp lại (@fig:grt-dozen). Từ đó có chỗ khác nhau nhỏ nhất giữa hai bước sóng mà một cách tử còn cho thấy được thành hai vạch.

::: law law:grt-slits-in-light (Số khe được chiếu sáng quyết định) {lean="none: một quy tắc để làm việc, nói rằng hai vạch được tách ra khi vạch này nằm ở hướng tối đầu tiên của vạch kia; phép tính nằm ở exr:grt-derive-smallest"}
Cho $N$ khe của một cách tử được chiếu sáng. Ở bậc $m$, hai màu phân biệt được với nhau nếu bước sóng của chúng khác nhau ít nhất chừng

$$ \Delta\lambda = \frac{\lambda}{m\,N} . $$ {#eq:grt-smallest}
:::

Hãy xem quy tắc này có gì và thiếu gì. Khoảng cách khe $d$ không có trong đó. Điều quan trọng là bao nhiêu khe nhận được ánh sáng, chứ không phải chúng nằm sát nhau đến đâu.

::: example ex:grt-ten-thousand (Một phần hai mươi nanômét)
Một miếng phim rộng 20 mm, có 500 khe trong một milimét, và cả miếng được chiếu sáng. Chỗ khác nhau nhỏ nhất gần 546 nm ở bậc một là bao nhiêu?

$N = 20 \times 500 = 10\,000$ khe. Vậy $\Delta\lambda = 546/10\,000 = 0{,}055$ nm.

*Có hợp lí không?* Đây là một giá trị rất tốt. Các máy tốt cho qua một dải rộng 0,2 đến 3 nm [@harveyac21spec]. Nhưng không ai thấy được 0,055 nm bằng một cái hộp giày. Thứ nhất, mắt bạn không rộng 20 mm. Một con ngươi 3 mm chỉ dùng 1500 khe, và như thế cho 0,36 nm. Thứ hai, ở đầu kia của cái hộp còn có một khe hở. Ở @sec:grt-slit-makes-line ta sẽ thấy khe hở ấy làm hỏng cái vạch từ rất lâu trước tấm phim: nó để lại 3 nm.
:::

Đây là phần đầu của câu trả lời cho câu hỏi của chương. Tấm phim rẻ tiền có thể làm tốt hơn chừng năm mươi lần so với cái hộp chứa nó. Thứ đầu tiên cần thay không phải là tấm phim.

::: check chk:grt-half-the-film
Bạn che một nửa tấm phim bằng băng dính sẫm màu, nên chỉ một nửa số khe nhận được ánh sáng. Hướng của ánh sáng lục thay đổi thế nào? Chỗ khác nhau nhỏ nhất và độ sáng thì sao?
:::
