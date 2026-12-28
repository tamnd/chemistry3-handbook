---
title: Cái giá của việc tách ra
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/02-the-price-of-parting.md
source_hash: db2d3cd9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai tấm kính ướt nằm chồng lên nhau thì khó mà kéo rời ra được. Hai tấm kính khô thì tự rời nhau. Nước ở giữa không phải keo dán. Nó không hoá rắn, và nó không có những phân tử dài. Làm sao một chất lỏng giữ được hai tấm kính với nhau?

## Một mặt trở thành hai {#sec:wtn-one-edge-becomes-two}

Lấy một mét vuông nơi nước chạm vào một chất rắn. Bây giờ hãy nhấc nước ra, thẳng lên trên, như nhấc một cái nắp. Trước đó có một mặt chung. Sau đó có hai bề mặt: mặt chất rắn khô và mặt nước trần.

::: figure fig:wtn-parting-makes-two {fig=p8-03-parting-makes-two width=1}
Trước và sau. Bên trái, nước nằm trên một chất rắn và hai bên dùng chung một mặt. Bên phải, mỗi bên có bề mặt riêng. Ở hàng dưới, cũng việc ấy được làm bên trong khối nước.
:::

Cộng trừ các cái giá, và bạn có công.

::: definition def:wtn-work-of-adhesion (Công bám dính) {lean="none: một định nghĩa của một đại lượng đo được"}
**Công bám dính** $W_\mathrm{a}$ là công nhỏ nhất trên mỗi mét vuông để tách một chất lỏng khỏi một chất rắn, sao cho một mặt chung trở thành hai bề mặt:
$$ W_\mathrm{a} = \gamma_\mathrm{sg} + \gamma - \gamma_\mathrm{sl}. $$ {#eq:wtn-dupre}
:::

Trông như chúng ta chẳng được gì. Hai sức căng không ai cân được lại có mặt ở đây. Nhưng chúng đến dưới dạng chính hiệu số lúc trước, và một góc cho ta hiệu số ấy. Đặt @eq:wtn-young vào @eq:wtn-dupre, và cả hai con số chưa biết biến mất.

::: theorem thm:wtn-adhesion (Sự bám dính tính từ một góc) {lean="none: dựa trên sự cân bằng ở mép giọt, là một định luật về các sức căng đo được"}
Một chất lỏng có sức căng $\gamma$ và góc tiếp xúc $\theta_\mathrm{c}$ trên một chất rắn thì có công bám dính
$$ W_\mathrm{a} = \gamma\,(1+\cos\theta_\mathrm{c}). $$ {#eq:wtn-adhesion}
:::

::: proof
Từ @eq:wtn-young, $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}=\gamma\cos\theta_\mathrm{c}$. Đặt vào @eq:wtn-dupre, ta được $W_\mathrm{a}=\gamma\cos\theta_\mathrm{c}+\gamma$.
:::

Bây giờ bạn thấy một góc là gì. Nó là một phép so sánh. Tách nước khỏi nước tạo ra hai mặt nước mới, nên tốn $2\gamma$. Đó là *công cố kết*. Góc cho biết chất rắn giữ nước mạnh bao nhiêu, đo bằng sức mà nước giữ chính mình:

$$ \frac{W_\mathrm{a}}{2\gamma} = \frac{1+\cos\theta_\mathrm{c}}{2}. $$ {#eq:wtn-share}

Ở 0°, phần này bằng một. Chất rắn giữ nước mạnh bằng nước giữ chính mình, hoặc mạnh hơn. Ở 90°, phần này là một nửa. Ở 180°, nó sẽ bằng 0.

::: example ex:wtn-adhesion (Bốn góc và bốn công)
Công bám dính của nước, 72 mN/m, lớn bao nhiêu ở 0°, 60°, 110° và 150°?

*Tính.* $72\times(1+1) = 144$, $72\times(1+0{,}5) = 108$, $72\times(1-0{,}342) = 47$ và $72\times(1-0{,}866) = \qty{9.6}{mJ/m^2}$.

*Nhìn lại.* Ở 110°, nước "không thấm ướt" chất rắn. Vậy mà một phần ba của sự giữ trọn vẹn vẫn còn. Chưa có góc nào đo được trên một chất rắn nhẵn là 180°, nên không có chất rắn nhẵn nào mà không giữ nước chút nào.
:::

::: figure fig:wtn-adhesion-curve {fig=p8-03-adhesion-curve width=0.95}
Công bám dính của nước theo góc tiếp xúc của nó. Các điểm là thuỷ tinh, thuỷ tinh hữu cơ, nylon và Teflon, tính từ các góc trong [@saini2026].
:::

Trong @fig:wtn-adhesion-curve, Teflon ở mức 51 mJ/m². Ít có chất rắn nhẵn nào rẻ hơn Teflon, mà thế vẫn còn là một phần ba của sự giữ trọn vẹn. Muốn xuống thấp hơn nhiều, một chất rắn phải làm một việc không liên quan gì đến phân tử của nó. Hãy giữ ý này cho đến @sec:wtn-on-the-tops.

## Vì sao cái cốc ướt dính vào bàn {#sec:wtn-why-the-wet-glass-sticks}

::: figure fig:wtn-wet-sticks-dry-does-not {fig=p8-03-wet-sticks-dry-does-not width=1}
Một cái cốc khô trên bàn, một cái cốc ướt, và vòng nước giữa cốc và bàn khi nhìn từ gần. Vẽ tay.
:::

Nhấc một cái cốc ướt khỏi mặt bàn nhẵn, và cái bàn giữ nó lại một lát. Nói rằng bạn trả $W_\mathrm{a}$ cho cả đáy cốc thì sai. Bạn không gỡ nước ra. Nước ở lại cả hai bên và bị xé ở giữa. Vậy cái giá là của chính nước, nhiều nhất là $2\gamma$.

Mà ngay cả cái giá ấy cũng không phải là lực bạn cảm thấy. Vài xentimét vuông nhân với 0,144 J/m² được khoảng một phần mười nghìn jun. Đó là một công nhỏ. Nhưng nó được trả trên một quãng đường ngắn. *Một công nhỏ trên một quãng đường ngắn là một lực lớn.* Quãng đường ấy là bề dày của lớp màng nước.

Hãy nhìn rìa của lớp màng trong @fig:wtn-wet-sticks-dry-does-not. Giữa hai tấm được thấm ướt, mặt nước lõm. Nó là nửa cái đường hầm, rộng bằng khe hở $d$. Phía sau một mặt lõm, áp suất thấp hơn, và ở đây thấp hơn $2\gamma/d$ (@eq:crv-young-laplace, với $d/2$ là bán kính duy nhất có tác dụng). Vậy không khí bên ngoài ép hai tấm vào nhau.

::: example ex:wtn-two-plates (Hai tấm kính và một lớp màng mỏng)
Hai tấm kính 5 cm nhân 5 cm có ở giữa một lớp nước dày 10 µm. Nước thấm ướt kính hoàn toàn. Không khí ép hai tấm vào nhau mạnh bao nhiêu?

*Áp suất.* Áp suất trong nước thấp hơn bên ngoài $2\gamma/d = 2\times0{,}072/(1{,}0\times10^{-5}) = \qty{1.4e4}{Pa}$, bằng một phần bảy áp suất của không khí.

*Lực.* $1{,}44\times10^{4}\times 2{,}5\times10^{-3} = \qty{36}{N}$. Đó là trọng lượng của 3,7 kg.

*Công.* Kéo hai tấm ra xa thêm 10 µm. Lực giảm dần trên đường đi, nên công nhỏ hơn $36\times10^{-5}$ J. Như vậy là chưa tới một phần nghìn jun.

*Nhìn lại.* Bạn không thể kéo thẳng hai tấm rời ra, nhưng bạn có thể cho tấm này trượt khỏi tấm kia. Áp suất này không chống lại sự trượt. Đặt cả hai tấm chìm trong nước, và mặt lõm biến mất, lực cũng mất theo.
:::

Vậy nước giữ hai tấm kính bằng hai bước. Chất rắn phải giữ nước, đó là sự bám dính. Và lớp màng phải mỏng, có rìa lõm. Nếu hai tấm dính mỡ, tức là góc lớn hơn 90°, thì rìa phồng ra ngoài. Khi đó áp suất trong màng cao hơn bên ngoài, và hai tấm bị đẩy ra xa nhau.

::: pitfall pit:wtn-adhesion-is-not-friction (Công bám dính không đo sức bám theo chiều ngang)
$W_\mathrm{a}$ cho biết việc nhấc thẳng một chất lỏng ra tốn bao nhiêu. Nó không cho biết đẩy một giọt *dọc theo* nền thì khó bao nhiêu. Một giọt đang trượt để lộ ở phía sau đúng bằng phần nó phủ thêm ở phía trước. Trên một cái nền hoàn hảo, việc ấy không tốn gì, dù $W_\mathrm{a}$ lớn đến đâu. Vì sao giọt nước lại bám được trên cửa sổ là câu hỏi của @sec:wtn-what-holds-the-rim.
:::

::: check chk:the-price-of-parting
1. Một loại dầu 32 mN/m có góc tiếp xúc 60° trên một chất dẻo. Hãy tính công bám dính và công cố kết.
2. Bạn nhấc một giọt khỏi một tấm phẳng, và một lớp màng chất lỏng ở lại trên tấm. Công nào trong hai công nhỏ hơn?
3. Với góc nào thì công bám dính bằng đúng một nửa công cố kết?
4. Hai tấm giữ nhau nhờ một lớp màng 10 µm. Áp suất thay đổi thế nào khi bạn ép lớp màng xuống còn 5 µm?
:::
