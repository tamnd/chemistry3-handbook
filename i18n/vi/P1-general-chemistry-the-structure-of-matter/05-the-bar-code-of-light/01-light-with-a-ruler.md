---
title: Đo ánh sáng bằng thước
source: content/P1-general-chemistry-the-structure-of-matter/05-the-bar-code-of-light/01-light-with-a-ruler.md
source_hash: 8cef61a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn nói qua điện thoại cho một người bạn biết vạch của hydrogen đỏ như thế nào. "Đỏ như cà chua" thì không được. Từ màu cam đến tận cùng của những gì mắt thấy có hàng nghìn sắc đỏ, và cà chua của mỗi người một khác. Bạn cần một con số. Làm sao đặt một cây thước lên một màu?

## Hai sóng gặp nhau {#sec:lin-two-waves-meet}

Ánh sáng truyền đi như một sóng. Sóng lặp lại trong không gian, và độ dài mà sau đó nó lặp lại là [bước sóng]{.idx} của nó, $\lambda$. Với màu đỏ của đèn giao thông, độ dài này chưa đến một phần nghìn milimét. Không cây thước nào có vạch chia sát nhau đến thế, nên ta để cho chính ánh sáng làm việc đo.

Hai sóng cùng loại có thể gặp nhau tại một chỗ. Nếu đỉnh gặp đỉnh, chúng tạo thành một sóng cao gấp đôi. Nếu đỉnh gặp đáy, chúng triệt tiêu nhau, và chỗ ấy tối. Chuyện nào xảy ra chỉ tuỳ vào việc một sóng phải đi xa hơn sóng kia bao nhiêu. @fig:lin-wave-meets-wave có ba trường hợp.

::: figure fig:lin-wave-meets-wave {fig=p1-05-wave-meets-wave width=1 interactive=wave-meets-wave}
Hai sóng bằng nhau đến cùng một chỗ, đường màu đỏ và đường màu xanh dương. Cả hai là ánh sáng cùng một màu. Đường màu đen là tổng của chúng. Sóng thứ hai phải đi thêm một đoạn bằng không (a), bằng nửa bước sóng (b) và bằng đúng một bước sóng (c).
:::

Đi thêm đúng một bước sóng thì cũng như không đi thêm. Đây chính là cây thước ta cần: một độ dài do ta chọn, đem so với một độ dài mà ánh sáng tự mang theo.

## Một hàng khe {#sec:lin-a-row-of-slits}

Hãy chiếu ánh sáng vào một tấm có nhiều khe hẹp, khe nào cũng cách khe bên cạnh cùng một khoảng $d$. Tấm như vậy là một [cách tử]{.idx}. Phía sau nó, ánh sáng từ mỗi khe toả ra mọi hướng. Ta xét một hướng, lệch góc $\theta$ so với đường đi thẳng, như trong @fig:lin-grating-paths.

::: figure fig:lin-grating-paths {fig=p1-05-grating-paths width=0.85}
Ánh sáng gặp một hàng khe cách nhau một khoảng $d$. Theo hướng $\theta$, tia từ một khe phải đi xa hơn tia từ khe ở ngay phía trên nó. Đoạn tô đậm là quãng đường đi thêm. Ở đây nó bằng một bước sóng, nên mọi tia đến nơi đều đỉnh trùng đỉnh.
:::

Đoạn tô đậm trong hình là một cạnh của tam giác vuông, và $d$ là cạnh huyền. Vậy quãng đường đi thêm từ khe này sang khe kia là $d\sin\theta$. Ánh sáng của mọi khe cộng lại với nhau khi đoạn này bằng đúng một bước sóng:
$$ d\,\sin\theta = \lambda. $$ {#eq:lin-grating}
Ở những góc khác, rất nhiều sóng lệch nhịp nhau và triệt tiêu. Bước sóng dài hơn cần góc lớn hơn, nên màu đỏ lệch xa điểm giữa hơn màu lam. Cách tử xếp ánh sáng theo bước sóng, mà góc là thứ bạn đo được.

Quy tắc này dùng được khi $\lambda$ nhỏ hơn $d$ nhưng không nhỏ hơn quá nhiều. Nếu $d$ nhỏ hơn $\lambda$ thì không có góc nào hợp, vì sin không bao giờ lớn hơn 1. Nếu $d$ gấp nghìn lần $\lambda$ thì mọi màu đều nằm gần như sát đường đi thẳng. Ở xa hơn còn có những dải yếu hơn, nơi quãng đường đi thêm là hai hay ba bước sóng. Ta dùng dải thứ nhất.

Có thể nhà bạn cũng có một hàng vạch như thế. Nếu bạn đưa nó ra trước ánh sáng, hãy dùng một ngọn đèn, không bao giờ dùng mặt trời hay tia laser, vì nó là một tấm gương, và ánh sáng như vậy có thể làm hại mắt bạn suốt đời. Một đĩa [CD]{.idx} có một rãnh dài xoắn từ trong ra ngoài, và các vòng của rãnh cách nhau 1600 nm, sai lệch cho phép là 100 nm [@ecma1996]. (1 nm là một phần triệu milimét.) Đĩa hắt ánh sáng trở lại chứ không cho đi qua, còn tam giác thì vẫn thế. Những dải màu trên mặt bạc của nó chính là @eq:lin-grating đang làm việc.

::: example ex:lin-disc (Hai vạch trên một tấm bìa)
Một ngọn đèn đứng sau tấm bìa có khe. Ánh sáng của nó chiếu thẳng vào một cái đĩa cách tấm bìa 500 mm. Vạch đỏ và vạch lục lam của hydrogen hiện ra ở đâu trên tấm bìa? Xem @fig:lin-disc-on-the-wall.

Với vạch đỏ, $\lambda = \qty{656.28}{nm}$ và $d = \qty{1600}{nm}$,
$$ \sin\theta = \frac{\lambda}{d} = \frac{\qty{656.28}{}}{1600} = \qty{0.4102}{}, \qquad \theta = \qty{24.2}{}^\circ. $$
Vạch nằm cách khe $500 \times \tan 24{,}2^\circ = 225$ mm. Với vạch lục lam, 486,13 nm, góc là $17{,}7^\circ$ và khoảng cách là 159 mm.

Bây giờ hãy làm ngược lại. Bạn đo 225 mm và 500 mm bằng thước kẻ học sinh, và thế là bạn biết bước sóng của một màu. Kết quả chính xác ngang với giá trị bạn dùng cho rãnh đĩa, tức là sai vài phần trăm.
:::

::: figure fig:lin-disc-on-the-wall {fig=p1-05-disc-on-the-wall width=0.85}
Một tấm bìa, một cái khe, một cái đĩa và một cây thước, nhìn từ trên xuống. Phía bên kia khe cũng có những dải như thế; ở đây không vẽ. Các góc được tính cho rãnh cách nhau 1600 nm.
:::

Nếu bạn thử với cái đĩa của mình, hãy dùng đèn, không bao giờ dùng mặt trời hay tia laser. Hãy để đĩa nguyên vẹn: đĩa vỡ có cạnh sắc như dao.

## Từ sóng vô tuyến đến tia gamma {#sec:lin-from-radio-to-gamma}

Trong chân không, mọi loại ánh sáng có cùng một tốc độ, $\const{c}$. Mỗi giây có $\nu$ sóng rời ngọn đèn, mỗi sóng dài $\lambda$. Vậy sau một giây, đầu sóng đã đi được $\nu$ lần $\lambda$:
$$ c = \lambda\,\nu. $$ {#eq:lin-speed}
Ở đây $\nu$, chữ cái Hy Lạp nuy, là [tần số]{.idx}, tính bằng héc, nghĩa là "trong mỗi giây". Sóng dài có tần số thấp, sóng ngắn có tần số cao. Vạch đỏ của hydrogen có bước sóng 656,46 nm trong chân không, nên
$$ \nu = \frac{c}{\lambda} = \frac{\const[5]{c}}{\qty{656.46}{nm}} = \qty{4.5668e14}{Hz}, $$
tức là hơn bốn trăm nghìn tỉ sóng trong một giây.

Những màu bạn thấy nằm trong các bước sóng từ chừng 380 nm, màu tím, đến chừng 750 nm, màu đỏ. Hai đầu ấy không rõ nét, và cũng không giống nhau ở mọi người. Từ đầu này sang đầu kia, bước sóng còn chưa tăng gấp đôi, trên một thang không có điểm cuối, như @fig:lin-spectrum-ruler cho thấy. Ở cả hai phía còn có ánh sáng cùng bản chất, mang những tên khác.

::: figure fig:lin-spectrum-ruler {fig=p1-05-spectrum-ruler width=1}
Ánh sáng ở mọi bước sóng. Ở đây màu đỏ nằm bên trái, khác với các dải khác trong sách, vì sóng ngắn dần về bên phải. Mỗi vạch chia ở thang dưới ngắn hơn vạch bên trái nó mười lần. Các chữ cho biết ánh sáng ấy làm gì với vật chất. Ranh giới giữa các tên là quy ước, không phải định luật của tự nhiên, và mỗi cuốn sách vẽ chúng ở một chỗ khác.
:::

Nhà hoá học dùng gần như tất cả, và mỗi phần trả lời một câu hỏi khác. Sóng vô tuyến tìm ra các nguyên tử hydrogen của một phân tử đặt trong nam châm mạnh. Tia hồng ngoại cho biết những nguyên tử nào liên kết với nhau. Tia X đo xem các nguyên tử nằm ở đâu trong tinh thể. Ánh sáng nhìn thấy và tia tử ngoại trò chuyện với các electron ngoài cùng, mà chính những electron này tạo ra liên kết. Vì vậy chương này ở lại trong ô cửa nhỏ ấy và một chút hai bên.

## Ba ngọn đèn {#sec:lin-three-lamps}

Bây giờ hãy nhìn các ngọn đèn qua một cách tử, như trong @fig:lin-three-lamps, nhưng không bao giờ nhìn mặt trời hay nhìn vào tia laser.

::: figure fig:lin-three-lamps {fig=p1-05-three-lamps width=1}
Ánh sáng của ba ngọn đèn, xếp theo bước sóng. Cây nến và đèn LED trắng là hình vẽ cho thấy dáng của quang phổ, không phải kết quả đo. Các vạch của hydrogen là số đo thật [@sansonetti2005].
:::

Ngọn nến cho một dải liền không có khoảng trống. Ánh sáng của nó phát ra từ những hạt muội nhỏ xíu đang nóng, trong mỗi hạt có hàng triệu nguyên tử chạm vào nhau. Chất rắn nóng và chất lỏng nóng đều như thế, dù làm bằng gì, và dải màu cho bạn biết chúng nóng đến đâu, ngoài ra chẳng cho biết gì mấy.

Đèn trắng của điện thoại không phải là một thứ ánh sáng duy nhất. Nó có một phần lam hẹp và một dải rộng từ lục đến đỏ, ở giữa là một chỗ tối. Với mắt bạn, tổng của chúng trông trắng, như ánh sáng mặt trời. Trong mắt không có cách tử, nên mắt không phân biệt được một hỗn hợp với dải màu đầy đủ.

Ngọn đèn thứ ba là hydrogen, một chất khí loãng, trong đó nguyên tử nào cũng ở xa nguyên tử bên cạnh. Dòng điện làm nhiều phân tử của nó vỡ ra thành nguyên tử, và các nguyên tử cho bốn vạch. (Những phân tử còn lại góp thêm một ánh sáng yếu gồm rất nhiều vạch mảnh. Hình bỏ phần ấy đi.) Dải liền là của một đám đông nguyên tử chạm vào nhau, còn vạch là của từng nguyên tử riêng lẻ.

Ánh sáng mà một chất phát ra, xếp theo bước sóng, là **quang phổ phát xạ** của nó. Với khí loãng của một nguyên tố, đó là một [quang phổ vạch]{.idx}, và không có hai nguyên tố nào có quang phổ giống nhau. Người ta đo được chúng tới nhiều chữ số. Vạch đỏ của hydrogen ở 656,28 nm trong không khí. Trong chân không nó ở 656,46 nm, vì trong không khí ánh sáng đi chậm hơn ba phần vạn, nên các sóng ở đó sát nhau hơn. Trong chương này, những bước sóng mà mắt thấy được đều ghi theo giá trị trong không khí, như các bảng số vẫn ghi, còn những bước sóng dưới 200 nm thì ghi theo giá trị trong chân không, vì ánh sáng ấy không đi qua được không khí.

Bây giờ bạn có bốn con số: 656,28; 486,13; 434,05 và 410,17 nm. Trông chúng chẳng có quy luật gì. Trước khi đi tìm quy luật, bạn cần biết một bước sóng có ý nghĩa gì với một electron, và mục sau bắt đầu bằng một ngọn đèn quá yếu mà vẫn làm được việc.

::: check chk:light-with-a-ruler
1. Một màu nằm cách khe 150 mm, khi đĩa cách tấm bìa 500 mm. Bước sóng của nó là bao nhiêu? Đó là màu gì?
2. Thay cho đĩa, bạn dùng một tấm phim có 1000 khe trong mỗi milimét. Vạch đỏ dịch ra xa hay lại gần điểm giữa? Hãy tìm góc của nó.
3. Ánh sáng lam và tia hồng ngoại, loại nào có tần số cao hơn? Loại nào có sóng dài hơn?
4. Một ngọn đèn trông trắng. Từ đó có nói được rằng nó phát ra đủ mọi màu không? Bạn kiểm tra bằng cách nào?
5. Khí neon và một mẩu sắt nóng đều sáng màu đỏ cam. Trong mỗi trường hợp, bạn thấy gì qua cách tử?
:::
