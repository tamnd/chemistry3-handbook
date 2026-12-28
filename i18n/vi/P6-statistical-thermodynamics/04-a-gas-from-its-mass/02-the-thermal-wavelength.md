---
title: Bước sóng nhiệt
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/02-the-thermal-wavelength.md
source_hash: 11044ba1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết các trạng thái của một nguyên tử nằm thế nào. Bây giờ hãy cộng các thừa số Boltzmann của chúng, và bạn có $q$. Có $10^{29}$ thừa số. Không ai cộng từng số một, và cũng không cần làm thế.

## Một cái tổng thành một diện tích {#sec:mon-sum-area}

Trước hết hãy lấy một chiều. Với @eq:mon-one-level, cái tổng là
$$ q_1 = \sum_{j=1}^{\infty}\mathrm{e}^{-aj^2}, \qquad a = \frac{h^2}{8mL^2kT}. $$ {#eq:mon-sum-one}

Hãy vẽ mỗi số hạng thành một cột rộng 1. Khi ấy cái tổng là diện tích của mọi cột. @fig:mon-sum-area cho thấy các cột với ba giá trị của $a$, và phía trên là đường cong $\mathrm{e}^{-ax^2}$. Với $a = 1$, các cột là những bậc cầu thang thô. Với $a = 0{,}01$, chúng lấp chỗ dưới đường cong khít đến mức bạn hầu như không thấy bậc nào. Với argon trong một cái hộp 1 cm, $a$ là $2\times10^{-18}$.

::: figure fig:mon-sum-area {fig=p6-04-sum-becomes-area width=1 interactive=sum-becomes-area}
Các số hạng của cái tổng vẽ thành cột, với $a$ = 1; 0,1 và 0,01. Phía trên là đường cong tương ứng. $a$ càng nhỏ thì cái tổng càng gần diện tích. Trong hình động, bạn chọn $a$.
:::

Đường cong là một nửa của một quả chuông. F1 đã tìm ra diện tích của quả chuông và hứa một chứng minh với "các diện tích trên một mặt phẳng" (@der:are-gauss). Bạn đã có mặt phẳng ấy rồi. Đó là tờ giấy kẻ ô của mục trước.

::: derivation der:mon-bell (Diện tích dưới nửa quả chuông) {lean="none: giải tích trên một phần tư mặt phẳng; các con số ở sau thử lại kết quả"}
1. Gọi diện tích ấy là $q_1$. Lấy một nguyên tử trên mặt sàn. Hai chiều độc lập với nhau, nên cái tổng của nguyên tử là tích $q_1\times q_1$ (@law:prt-product).
2. Bây giờ hãy cộng *cũng* những trạng thái ấy theo một thứ tự khác: hết vành này đến vành khác. Mọi trạng thái cách góc một khoảng $r$ đều có thừa số $\mathrm{e}^{-ar^2}$. Giữa $r$ và $r + \mathrm{d}r$ là một phần tư của một vành. Phần ấy dài $\tfrac12\pi r$ và rộng $\mathrm{d}r$, nên chứa $\tfrac12\pi r\,\mathrm{d}r$ trạng thái. Khi đó
$$ q_1^2 = \int_0^\infty \mathrm{e}^{-ar^2}\;\tfrac12\pi r\,\mathrm{d}r. $$
3. Tích phân này có công thức, nhờ có $r$. Độ dốc của $-\mathrm{e}^{-ar^2}/(2a)$ đúng bằng $r\,\mathrm{e}^{-ar^2}$. Từ không đến tận cùng, hàm ấy tăng từ $-1/(2a)$ lên 0. Vậy
$$ q_1^2 = \frac{\pi}{2}\times\frac{1}{2a} = \frac{\pi}{4a}. $$
4. Lấy căn:
$$ q_1 = \frac12\sqrt{\frac{\pi}{a}}. $$ {#eq:mon-bell}
:::

Cái tổng cách diện tích bao xa? Một chương trình đã cộng các cột. Với $a = 0{,}01$, cái tổng là 8,362 còn diện tích là 8,862. Với $a = 0{,}0001$, hai số là 88,12 và 88,62. Cái tổng luôn nhỏ hơn một nửa đơn vị. Trong một cái hộp 1 cm, $q_1$ của argon là 625 triệu. Ở đó, thêm hay bớt nửa trạng thái chẳng có nghĩa lí gì.

::: figure fig:mon-three-bells {fig=p6-04-bell-in-three-directions width=1}
Ba chiều, ba cái tổng. Mỗi cái tổng là diện tích dưới một nửa quả chuông, và cái tổng của nguyên tử trong phòng là tích của cả ba.
:::

## Một chiều dài nói lên tất cả {#sec:mon-wavelength}

Đặt $a$ vào kết quả:
$$ q_1 = \frac12\sqrt{\frac{\pi\times8mL^2kT}{h^2}} = L\,\frac{\sqrt{2\pi mkT}}{h}. $$

Hãy nhìn hình thức của nó. Vế trái là một số thuần tuý, còn vế phải có $L$. Vậy phần còn lại phải là một chia cho một chiều dài.

::: definition def:mon-wavelength (Bước sóng nhiệt) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Bước sóng nhiệt** của một hạt có khối lượng $m$ ở nhiệt độ $T$ là
$$ \Lambda = \frac{h}{\sqrt{2\pi mkT}}. $$ {#eq:mon-wavelength}
:::

Khi ấy $q_1 = L/\Lambda$. Số trạng thái mở trong một chiều cho biết chiều dài này đặt vừa bao nhiêu lần giữa hai vách. Với một căn phòng, bạn nhân ba chiều với nhau, như trong @fig:mon-three-bells.

::: law law:mon-q (Cái tổng của một nguyên tử đang bay) {lean="none: tích của ba diện tích, cho một cái hộp lớn hơn bước sóng rất nhiều"}
Một hạt bay tự do trong thể tích $V$ có **tổng thống kê tịnh tiến**
$$ q = \frac{V}{\Lambda^3}. $$ {#eq:mon-q}
:::

Vậy $q$ là thể tích, đếm bằng những hình lập phương nhỏ có cạnh $\Lambda$. Ở Chương 1, ta cắt căn phòng thành các ô mà không biết cỡ của chúng. *Cỡ ấy đây.* Ô của một chất khí có thể tích $\Lambda^3$, và thiên nhiên đã chọn như thế.

::: example ex:mon-argon-wavelength (Argon và helium)
Với argon ở $T = \qty{298.15}{K}$,
$$ \Lambda = \frac{\qty{6.62607e-34}{J.s}}{\sqrt{2\pi\times\qty{6.6339e-26}{kg}\times\qty{1.380649e-23}{J/K}\times\qty{298.15}{K}}} = \qty{1.600e-11}{m}, $$
tức là 16,0 pm. Nguyên tử helium có khối lượng nhỏ hơn 9,98 lần. Căn của 9,98 là 3,16, nên helium có $3{,}16\times\qty{16.0}{pm} = \qty{50.5}{pm}$.

*Nhìn lại.* Hai nguyên tử argon chạm nhau thì hai tâm cách nhau 376 pm (@mod:sti-well). Sóng của một nguyên tử argon ngắn hơn bề rộng của nguyên tử 20 lần.
:::

Đó là loại sóng nào? Trong P1, mỗi vật chuyển động có một bước sóng, $h/(mv)$ (@law:orb-de-broglie). Với năng lượng $\varepsilon = \tfrac12mv^2$, bước sóng ấy là $h/\sqrt{2m\varepsilon}$. Hãy so sánh với $\Lambda$. Hai bên bằng nhau ở nguyên tử có năng lượng $\pi kT$. Năng lượng này bằng chừng hai lần năng lượng trung bình, $\tfrac32kT$. Vậy $\Lambda$ là sóng của một nguyên tử khá nhanh so với nhiệt độ của mình. Các nguyên tử khác có sóng cùng cỡ ấy.

::: figure fig:mon-wave-size {fig=p6-04-thermal-wavelength width=1}
Ba chiều dài trong khí argon ở 25 °C và 1 bar. Sóng dài 16 pm, nguyên tử rộng 376 pm, và khoảng cách trung bình đến nguyên tử kế bên là 3450 pm. Sóng được vẽ lớn hơn 50 lần so với thang của phần còn lại.
:::

::: figure fig:mon-heavier {fig=p6-04-heavier-more-states width=1}
Hai nguyên tử trong cùng một cái hộp, nguyên tử bên phải nặng gấp bốn. Các mức của nó nằm sát nhau hơn bốn lần, nên trong một chiều, số mức nằm dưới $kT$ nhiều gấp đôi.
:::

Hai điều làm cho $\Lambda$ ngắn: khối lượng lớn và nhiệt độ cao. @fig:mon-heavier cho thấy vì sao khối lượng làm được việc ấy. Nguyên tử nặng có các mức nằm sát nhau hơn, nên có nhiều mức hơn ở dưới cùng một năng lượng. Hãy nhớ điều này. Nó sẽ lật ngược một ý nghĩ mà nhiều người có.

::: figure fig:mon-table {fig=p6-04-wavelength-table width=1}
Bước sóng nhiệt của sáu chất khí ở 25 °C và ở điểm sôi, cùng số trạng thái cho mỗi nguyên tử ở điểm sôi và 1 atm. Tính từ các khối lượng; điểm sôi lấy từ [@webbook2026].
:::

## Bao nhiêu trạng thái cho mỗi nguyên tử {#sec:mon-states-per-atom}

Bây giờ hãy so sánh hai con số lớn của lít khí. Nó có $q = 2{,}44\times10^{29}$ trạng thái mở và $N = 2{,}43\times10^{22}$ nguyên tử. Thương của hai số không phụ thuộc vào cỡ của bình. Với $V = NkT/p$, thương ấy là
$$ \frac{q}{N} = \frac{kT}{p\,\Lambda^3}. $$ {#eq:mon-states-per-atom}

::: example ex:mon-chairs (Mười triệu cái ghế)
Với argon ở 25 °C và 1 bar, mỗi nguyên tử có một khoảng rộng
$$ \frac{kT}{p} = \frac{\qty{4.1164e-21}{J}}{\qty{1.0e5}{Pa}} = \qty{4.116e-26}{m^3}. $$
Đó là một hình lập phương cạnh 3,45 nm. Hình lập phương nhỏ của bước sóng có $(\qty{1.600e-11}{m})^3 = \qty{4.093e-33}{m^3}$. Vậy
$$ \frac{q}{N} = \frac{\qty{4.1164e-26}{m^3}}{\qty{4.0933e-33}{m^3}} = \qty{1.0056e7}{}. $$

*Nhìn lại.* Hãy nghĩ đến một hội trường có mười triệu cái ghế cho mỗi người khách. Khách đổi ghế liên tục. Khi nào hai người gặp nhau trên một cái ghế? Hầu như không bao giờ. Đó là lí do mục sau có thể ngắn.
:::

::: figure fig:mon-chairs {fig=p6-04-states-for-each-atom width=1}
Mười triệu cái ghế và một người khách. Hình vuông lớn có 100 × 100 ô. Mỗi ô thay cho một nghìn trạng thái của một nguyên tử. Một ô trong số đó được đánh dấu.
:::

::: check chk:mon-which-wavelength
@fig:mon-check-wavelength cho thấy bước sóng nhiệt của bốn mẫu khí, không ghi tên. Các mẫu là hydrogen và helium ở 25 °C, helium ở 100 °C và krypton ở 25 °C. Cột nào thuộc về mẫu nào?
:::

::: figure fig:mon-check-wavelength {fig=p6-04-check-which-wavelength width=1}
Bốn bước sóng nhiệt, tính bằng pm. Hai trong số đó thuộc về cùng một chất khí.
:::
