---
title: Si-rô giữa hai tấm phẳng
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/01-syrup-between-two-plates.md
source_hash: 51ac2073
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm thế nào để cho chữ "đặc" một con số? Cái thìa không phải là chỗ tốt để đo. Si-rô trên đó chẳng có hình dạng đơn giản nào, lại luôn luôn thay đổi. Vậy ta lấy hình dạng đơn giản nhất có thể có.

## Lực trên mỗi đơn vị diện tích {#sec:vsc-two-plates}

Đặt một tấm phẳng lên bàn. Phết lên đó một lớp si-rô dày một milimét, rồi đặt tấm thứ hai lên trên. Bây giờ hãy kéo tấm trên sang ngang với tốc độ đều. Bạn phải kéo bằng một lực không đổi. Ngừng kéo thì tấm ấy dừng lại gần như ngay lập tức.

::: figure fig:vsc-two-plates {fig=t2-02-two-plates width=1}
Tấm trên bị kéo, tấm dưới đứng yên. Si-rô bám vào cả hai, nên tốc độ của nó đi từ số không ở dưới cùng đến tốc độ của tấm ở trên cùng.
:::

Có bốn con số có thể quan trọng: lực $F$, diện tích $A$ của tấm, bề dày $d$ của khe và tốc độ $u$. Hãy nghĩ trước khi tính.

- Tấm có diện tích gấp đôi thì cần lực gấp đôi. Vậy chỉ có $F/A$ là quan trọng.
- Tốc độ gấp đôi cần lực gấp đôi. Đây là điều người ta đo thấy, và nó đúng với nước, dầu, si-rô và không khí.
- Khe hẹp còn một nửa thì vẫn tốc độ ấy bị dồn vào một nửa bề dày. Lực cũng tăng gấp đôi.

Vậy điều quan trọng không phải là tốc độ, mà là tốc độ *tính cho mỗi milimét của khe*. Đó là độ dốc của đường cong tốc độ. Ta gọi nó là *tốc độ cắt*. Đơn vị của nó là mét trên giây cho mỗi mét, tức là 1/s.

::: definition def:vsc-shear-stress (Ứng suất cắt) {lean="none: một định nghĩa"}
**Ứng suất cắt** $\tau_\mathrm{s}$ là lực dọc theo một bề mặt, tính cho mỗi mét vuông của bề mặt ấy. Đơn vị của nó là pascal. Áp suất đẩy vuông góc với bề mặt, còn ứng suất cắt kéo dọc theo bề mặt.
:::

Bây giờ đến lượt chính chất lỏng, với một con số.

::: definition def:vsc-viscosity (Độ nhớt) {lean="none: một định nghĩa"}
**Độ nhớt** $\eta$ là ứng suất cắt chia cho tốc độ cắt,
$$ \tau_\mathrm{s} = \eta\,\frac{u}{d} . $$ {#eq:vsc-plates}
Đơn vị của nó là pascal giây, viết là Pa s. Với chất lỏng thì dùng milipascal giây tiện hơn, vì nước có độ nhớt khoảng 1 mPa s.
:::

::: example ex:vsc-two-plates (Kéo một tấm trên si-rô)
*Câu hỏi.* Một tấm 10 cm × 10 cm nằm trên lớp si-rô dày 1,0 mm, có độ nhớt 58,5 mPa s. Lực nào làm nó chuyển động với tốc độ 0,10 m/s? Tốc độ cắt là $0{,}10/0{,}0010 = 100$, tính bằng 1/s. Vậy
$$ \tau_\mathrm{s} = \qty{0.0585}{Pa s}\times\qty{100}{1/s} = \qty{5.9}{Pa},\qquad F = \qty{5.9}{Pa}\times\qty{0.010}{m^2} = \qty{0.059}{N} . $$
Đó là trọng lượng của 6 g. Nếu trong khe là nước thì lực chỉ là 0,0010 N, bằng trọng lượng của một phần mười gam.

*Nhìn lại.* Khe mỏng thì ngay cả chất lỏng loãng cũng giữ chặt được. Hai tấm kính ướt, ở giữa có lớp nước dày một phần trăm milimét, cần lực gấp một trăm lần so với lớp nước ở trên.
:::

Bạn có để ý điều này trong hình không? Si-rô sát tấm dưới không hề chuyển động, còn si-rô sát tấm trên đi nhanh đúng bằng tấm ấy. *Chất lỏng bám vào thành.* Nó không trượt dọc theo thành. Điều này đúng với nước cũng như với si-rô, và đúng trong cả chương này. Bạn thấy được nó trong bếp: tia nước chảy nhanh không cuốn đi được lớp bụi nằm sát mặt đĩa. Phải dùng khăn lau.

## Từ không khí đến hắc ín {#sec:vsc-ladder}

::: figure fig:vsc-ladder-of-viscosity {fig=t2-02-ladder-of-viscosity width=1}
Mười bốn luỹ thừa của mười trên một vạch. Không khí ở đầu bên trái. Ở đầu bên phải là hắc ín, trông như chất rắn, mà để nhiều năm thì nhỏ giọt.
:::

@fig:vsc-ladder-of-viscosity ghi độ nhớt của những thứ bạn quen. Không khí có khoảng 0,018 mPa s, còn nước có 1,0 ở 20 °C [@iapws2011]. Dầu ô liu có 56 ở 29 °C, và mật ong có từ 2000 đến 10 000 [@wikipediaviscosities2026]. Các con số cho đồ ăn chỉ là gần đúng, vì chẳng có hai hũ nào giống nhau.

Ở tận cùng bên kia là hắc ín, một thứ nhựa đen. Ở nhiệt độ phòng nó trông và sờ như chất rắn. Năm 1927, Thomas Parnell ở Brisbane rót hắc ín nóng vào một cái phễu và để yên ba năm cho nó lắng xuống. Rồi ông cắt cuống phễu ra. Giọt thứ tám rơi vào năm 2000. Từ các giọt, người ta tính ra độ nhớt gấp 230 tỉ lần nước [@wikipediapitchdrop2026]. Vậy hắc ín có phải là chất lỏng không? Có, nếu bạn đủ thời gian để ngồi xem.

::: figure fig:vsc-stress-against-rate {fig=t2-02-stress-against-rate width=1}
Ứng suất theo tốc độ cắt của nước, của dầu ô liu và của si-rô có một nửa là đường. Mỗi chất cho một đường thẳng qua số không, và độ dốc của đường ấy là độ nhớt. Đường của nước nằm gần như sát trục.
:::

Hãy vẽ ứng suất theo tốc độ cắt. Với các chất lỏng này, bạn được một đường thẳng qua số không (@fig:vsc-stress-against-rate). Độ dốc của đường ấy là độ nhớt. Đường càng dốc thì chất lỏng càng nhớt. Chất lỏng có đường như thế chỉ có *một* độ nhớt, dù bạn khuấy chậm hay khuấy nhanh. Ở @sec:vsc-four-curves, bạn sẽ gặp những chất lỏng không cho đường thẳng.

## Si-rô ấm thì chảy {#sec:vsc-warm}

Ai hay làm bánh cũng biết: mật ong để trong phòng lạnh không chịu rời thìa, còn mật ong ấm thì chảy. Nhiệt độ làm được đến đâu?

| $t$, °C | 0 | 10 | 20 | 30 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| nước, mPa s | 1,79 | 1,31 | 1,00 | 0,80 | 0,65 |
| si-rô 60 % đường, mPa s | 237 | 112 | 58,9 | 34,1 | 21,2 |

Hàng của nước được tính từ một phương trình khớp với rất nhiều số đo [@iapws2011]. Hàng của si-rô là số đo của Cục Tiêu chuẩn Quốc gia Hoa Kì ở Washington [@nbs440]. Từ 0 đến 40 °C, nước loãng đi 2,7 lần, còn si-rô loãng đi 11 lần.

::: figure fig:vsc-cold-and-warm-syrup {fig=t2-02-cold-and-warm-syrup width=1}
Nước và si-rô từ 0 đến 40 °C. Mỗi nấc đi lên là gấp mười. Các chấm của si-rô là số đo, còn đường của nước lấy từ phương trình. Đường của si-rô dốc hơn hẳn.
:::

Các phân tử làm gì? Trong chất lỏng, mỗi phân tử ngồi trong một cái lồng gồm các phân tử bên cạnh. Muốn lách qua, nó phải đợi một khe hở. Phân tử ấm rung mạnh hơn, nên khe hở mở ra thường hơn. Trong si-rô, các phân tử đường to và giữ lấy nước quanh mình bằng nhiều liên kết yếu. Vì thế ở đó khe hở hiếm hơn, và hơi ấm giúp được nhiều hơn.

Từ đây có hai quy tắc ngắn cho việc của chính bạn. Hãy ghi nhiệt độ bên cạnh mỗi độ nhớt, vì không có nhiệt độ thì con số ấy vô giá trị. Và đừng đoán độ nhớt của hỗn hợp bằng cách lấy trung bình. Nước có 1,0 mPa s. Với 20 % đường là 1,96; với 40 % là 6,2; và với 60 % là 59 [@nbs440]. Bước từ 40 lên 60 % làm nó đặc lên gần mười lần. Tất cả số đường trước đó chỉ làm nó đặc lên sáu lần.

> **Ta lấy con số nào?** Năm 1918, chính phòng thí nghiệm ấy đã đo được 56,5 mPa s cho si-rô 60 % đường ở 20 °C [@binghamjackson1918]. Về sau họ đo được 58,9 [@nbs440]. Tập này tính với 58,5, một giá trị nằm giữa hai số. Lượng đường lệch đi một phần trăm là độ nhớt lệch đi 18 %, nên chẳng si-rô nào làm trong bếp chính xác hơn thế được.

::: check chk:syrup-between-two-plates
1. Giữa hai tấm phẳng có dầu. Bạn làm khe rộng gấp ba và kéo nhanh gấp ba. Lực thay đổi thế nào?
2. Ứng suất cắt là 2 Pa và tốc độ cắt là 40, tính bằng 1/s. Độ nhớt là bao nhiêu, và đó có thể là chất lỏng nào trong @fig:vsc-ladder-of-viscosity?
3. Một người bạn nói: "Nước không nhớt, nên nó trượt dọc theo thành cốc." Bạn trả lời thế nào?
:::
