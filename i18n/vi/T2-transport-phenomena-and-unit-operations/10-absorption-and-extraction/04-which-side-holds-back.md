---
title: Bên nào giữ lại?
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/04-which-side-holds-back.md
source_hash: f066a1d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái tháp ở mục trước cao 3,8 m, và nhà xưởng không đủ cao cho nó. Chiều cao của một đơn vị phải giảm xuống. Bạn có thể chia nước thành những dòng mảnh hơn, hoặc làm cho khí xoáy lên. Cái nào đáng tiền?

## Hai lớp màng trong mỗi lát {#sec:abx-two-films}

Hai lớp màng đứng yên của @sec:mfx-two-films nằm trên mọi cái vòng ướt. Bây giờ cả hai bên đều chảy, nên không ai biết các màng dày bao nhiêu. Hãy viết các hệ số đo được vào chỗ của chúng: $k_\mathrm{g}$ cho màng khí và $k_\mathrm{w}$ cho màng lỏng, thay cho $D_\mathrm{g}/\delta_\mathrm{g}$ và $D_\mathrm{w}/\delta_\mathrm{w}$. Khi ấy @eq:mfx-two-films nói
$$ \frac{1}{k_\mathrm{o}} = \frac{1}{k_\mathrm{g}} + \frac{1}{s\,k_\mathrm{w}} . $$ {#eq:abx-overall}
Bên trái là toàn bộ trở lực, nhìn từ phía khí. Bên phải là trở lực của màng khí và trở lực của màng lỏng. Tỉ số hoà tan $s$ nằm trong số hạng thứ hai. Chất khí mà nước giữ chặt thì có $s$ lớn, và khi ấy màng lỏng hầu như không đáng kể.

$s$ đi với $K$ trong hình ra sao? Cả hai nói cùng một điều, một bên bằng nồng độ, một bên bằng phần mol. Một mét khối nước có 55 300 mol, và một mét khối khí ở 25 °C và 1 bar có 40,3 mol. Vậy ở đó $s = 1370/K$. $K$ bằng 1,2 ứng với $s$ bằng 1140.

## Ba chất khí, một cái tháp {#sec:abx-three-gases}

::: example ex:abx-side (Ammonia, carbon dioxide và oxygen)
Trong một cái tháp có vòng, giả sử $k_\mathrm{g}$ = 0,02 m/s và $k_\mathrm{w}$ = 1,0 × 10⁻⁴ m/s. Đó là các số tròn của chúng tôi, dùng chung cho cả ba chất khí. Ở 25 °C, $s$ là 1460 với ammonia, 0,84 với carbon dioxide và 0,032 với oxygen [@sander2023]. Màng nào giữ lại?

*Màng khí* có trở lực $1/0{,}02 = 50$ s/m cho cả ba chất.

*Màng nước:*

| Chất khí | $s$ | $1/(s\,k_\mathrm{w})$, s/m | Phần của nước |
| --- | ---: | ---: | ---: |
| ammonia | 1460 | 6,8 | 12 phần trăm |
| carbon dioxide | 0,84 | 11 900 | 99,6 phần trăm |
| oxygen | 0,032 | 310 000 | 99,98 phần trăm |

*Toàn bộ.* Với ammonia, $k_\mathrm{o} = 1/(50 + 6{,}8) = 0{,}018$ m/s. Với carbon dioxide, nó là $1/11\,950 = 8{,}4\times10^{-5}$ m/s, nhỏ hơn hai trăm lần.

*Nhìn lại.* Với ammonia, bạn có thể tăng gấp đôi $k_\mathrm{w}$ mà chỉ được thêm 6 phần trăm. Tăng gấp đôi $k_\mathrm{g}$ thì được thêm 79 phần trăm. Với carbon dioxide thì ngược lại.
:::

::: figure fig:abx-two-sides-three-gases {fig=t2-10-two-sides-three-gases width=1}
Phần của màng nước trong toàn bộ trở lực, theo tỉ số hoà tan, với các số tròn của @ex:abx-side. Ở $s$ = 200, hai màng bằng nhau. Ba chất khí ngồi ở ba chỗ trên cùng một đường cong. Do tính ra.
:::

Đường cong trong @fig:abx-two-sides-three-gases có một ranh giới ở $s = k_\mathrm{g}/k_\mathrm{w}$, ở đây là 200. Xa về bên trái thì nước quyết định, xa về bên phải thì khí quyết định. Phần lớn chất khí nằm xa ranh giới ấy, nên trong phần lớn trường hợp, một bên chiếm gần hết trở lực. *Nhìn $s$ một cái là bạn biết nên bỏ tiền vào đâu.*

## Giọt hay bọt {#sec:abx-spray-or-bubble}

Một cái máy có thể khuấy tốt một bên và khuấy kém bên kia (@fig:abx-spray-or-bubble).

::: figure fig:abx-spray-or-bubble {fig=t2-10-spray-or-bubble width=1}
Bên trái là một vòi phun sương: những giọt nhỏ rơi qua khí. Khí lúc nào cũng chảy quanh chúng, còn nước ở trong giọt thì gần như đứng yên. Bên phải là một bể có bọt: nước chảy quanh các bọt, còn khí ở trong thì gần như đứng yên.
:::

- *Giọt trong khí.* Khí lướt qua các giọt, và màng của nó mỏng. Ở trong giọt, nước hầu như không động. Cách này tốt khi *khí* là bên giữ lại, như với ammonia.
- *Bọt trong chất lỏng.* Nước lướt qua các bọt, và màng của nó mỏng. Cách này tốt khi *nước* là bên giữ lại, như với oxygen. Bể cá làm đúng như thế.
- *Các vòng* nằm giữa hai cách ấy. Nước chảy thành một lớp mỏng, và ở chỗ nào hai cái vòng chạm nhau thì nó lại được trộn.

Còn một cách nữa để giúp màng nước. Hãy cho vào nước một thứ *phản ứng* với chất khí. Khi ấy khí bị dùng hết ngay gần mặt phân cách, và đường đi qua màng ngắn lại. Mục sau nói về chuyện đó, và Tập T6 tính nó.

Dù là bên nào, nhiều bề mặt hơn cũng giúp, vì $a_\mathrm{p}$ tính cho cả hai. Vòng nhỏ hơn thì có nhiều bề mặt hơn. Vậy sao không đổ đầy cát vào tháp? Mục 10.6 có câu trả lời.

::: check chk:which-side-holds-back
1. Trong một cái tháp, trở lực của màng khí là 50 s/m và của màng nước là 5000 s/m. Nếu khí chảy nhanh đến mức màng của nó mỏng đi một nửa thì mật độ dòng tăng bao nhiêu phần trăm?
2. Một chất khí có $s$ = 5000. Bạn sẽ dùng giọt hay bọt?
3. Với carbon dioxide, $k_\mathrm{o}$ nhỏ hơn hai trăm lần so với ammonia. Hãy nêu hai cách để tháp không phải cao gấp hai trăm lần.
:::
