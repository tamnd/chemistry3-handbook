---
title: Các quy tắc
source: content/F1-mathematics-for-chemists/04-slopes/03-the-rules.md
source_hash: 765be6b0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bệnh viện có một lọ muối của technetium-99m, dùng để chụp hình cho bệnh nhân. Trong lọ có một nanôgam kim loại này. Mắt bạn không thấy được, và chẳng cân nhà bếp nào cảm nhận được. Nhưng một máy đếm đặt cạnh lọ thì nhận ra. Mỗi hạt nhân rơi một lần xuống trạng thái thấp hơn, và khi rơi, phần lớn chúng phát ra một tia gamma.

Sau 6,0067 giờ, một nửa số hạt nhân đã rơi [@lnhb]. Có bao nhiêu hạt nhân rơi trong *giây đầu tiên*?

Bạn có một công thức cho phần còn lại. Lúc đầu có $N_0$ hạt nhân, thì đến thời điểm $t$ còn

$$ N = N_0\,\mathrm{e}^{-kt} $$ {#eq:slo-decay}

hạt nhân (Chương 2). Câu hỏi hỏi về độ dốc của nó tại $t = 0$. Bạn có thể khai triển rồi cho bước nhỏ dần, như ở @sec:the-slope-at-a-point. Nhưng đến công thức sau, bạn lại phải làm chừng ấy việc một lần nữa. Hãy nhìn xem các công thức của hoá học làm bằng gì. Chúng có vài mảnh đơn giản, như $1/V$ và $\mathrm{e}^x$. Các mảnh ấy được cộng lại, nhân với nhau, hoặc đặt mảnh này vào trong mảnh kia. Vậy bạn cần độ dốc của các mảnh, và một quy tắc cho mỗi cách trong ba cách ghép.

## Hai thay đổi cùng lúc: tổng {#sec:slo-sum}

Không khí ở Mauna Loa làm hai việc cùng một lúc. Từ năm này sang năm khác nó thêm $\ce{CO2}$, còn theo mùa thì nó lên rồi xuống. @fig:slo-sum-rule tách đường cong đo được thành hai phần. Đường thẳng tăng 2,8 ppm mỗi năm, tức là trung bình của hai mức tăng hằng năm 3,04 và 2,51 ở @sec:slo-two-friends. Bỏ đường thẳng ấy đi thì cái còn lại là mùa.

::: figure fig:slo-sum-rule {fig=f1-04-sum-rule width=1}
Không khí ở Mauna Loa là một xu hướng cộng với một mùa. Tháng nào các độ cao cũng cộng với nhau, và các độ dốc cũng thế. Số liệu: [@scripps2026].
:::

Từ tháng 5 đến tháng 9 năm 2025, riêng phần mùa giảm 19,3 ppm mỗi năm. Cũng trong những tháng ấy, xu hướng tăng 2,8. Gộp lại là $-19{,}3 + 2{,}8 = -16{,}5$ ppm mỗi năm, đúng độ dốc của người bạn thứ nhất. Hai độ dốc cộng với nhau.

::: derivation der:slo-sum (Độ dốc của một tổng) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Cho đại lượng $s$ là tổng của $f$ và $g$. Trong một bước $\Delta x$, phần thứ nhất thay đổi $\Delta f$ và phần thứ hai thay đổi $\Delta g$. Tổng thay đổi bằng cả hai cộng lại:
<!-- chb:allow U003 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \Delta s = \Delta f + \Delta g. $$
Chia cho bước rồi cho nó nhỏ dần:
<!-- chb:allow U003 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \frac{\mathrm{d}s}{\mathrm{d}x} = \frac{\mathrm{d}f}{\mathrm{d}x} + \frac{\mathrm{d}g}{\mathrm{d}x}. $$ {#eq:slo-sum}
Một con số cố định $a$ đứng trước $f$ làm mọi thay đổi lớn gấp $a$ lần, nên độ dốc của $a\,f$ bằng $a$ lần độ dốc của $f$. Một con số cố định đứng một mình thì không thay đổi. Độ dốc của nó là 0.
:::

Bạn đã dùng phần thứ hai rồi. Trong định luật khí, $nRT$ là một con số cố định, và ta cứ mang nó theo. Phần thứ ba cho biết vì sao với một tốc độ, điểm không của thang đo có đúng hay không cũng chẳng sao. Một cái cân lúc nào cũng hiện thừa 5 g vẫn cho độ dốc đúng.

## Hai cạnh cùng lớn lên: tích {#sec:slo-product}

Một bát nước muối để ngoài nắng. Nước bay đi, muối ở lại. Thể tích $V$ giảm trong khi nồng độ $c$ tăng. Lượng muối $n = c\,V$ thay đổi thế nào? Không đổi, vì muối chẳng đi đâu cả. Hai sự thay đổi làm thế nào mà bù trừ được cho nhau?

Hãy vẽ lượng muối thành diện tích của một hình chữ nhật, với $V$ là cạnh đáy và $c$ là chiều cao, như trong @fig:slo-product-rule. Cho cả hai lớn thêm một chút. Bạn đã biết hình này từ hình vuông: hai dải và một góc. Chỉ khác là bây giờ hai dải không giống nhau.

::: figure fig:slo-product-rule {fig=f1-04-product-rule width=0.85}
Lượng chất tan là một diện tích. Nó lớn thêm một dải do thể tích mới, một dải do nồng độ cao hơn, và một góc nhỏ hơn cả hai dải rất nhiều khi các bước nhỏ.
:::

::: derivation der:slo-product (Độ dốc của một tích) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Diện tích mới trừ diện tích cũ là
$$ \Delta n = c\,\Delta V + V\,\Delta c + \Delta c\,\Delta V. $$
Chia cho bước thời gian $\Delta t$:
$$ \frac{\Delta n}{\Delta t} = c\,\frac{\Delta V}{\Delta t} + V\,\frac{\Delta c}{\Delta t} + \Delta c\,\frac{\Delta V}{\Delta t}. $$
Cho bước nhỏ dần. Hai số hạng đầu tiến về các độ dốc. Trong số hạng cuối, $\Delta V/\Delta t$ cũng tiến về một độ dốc, nhưng nó nhân với $\Delta c$, mà $\Delta c$ tiến về không. Cái góc biến mất:
$$ \frac{\mathrm{d}n}{\mathrm{d}t} = c\,\frac{\mathrm{d}V}{\mathrm{d}t} + V\,\frac{\mathrm{d}c}{\mathrm{d}t}. $$ {#eq:slo-product}
:::

Nói bằng lời: các thừa số lần lượt thay đổi, thừa số này thay đổi thì thừa số kia đứng yên, rồi cộng hai kết quả. Độ dốc của một tích *không phải* là tích của các độ dốc. Các đơn vị nói ngay điều đó. Tích của các độ dốc sẽ có phút nhân phút ở mẫu số.

::: example ex:slo-salt-bowl (Nước muối ngoài nắng)
Một bát có $V = \qty{1.00}{L}$ nước muối với $c = \qty{0.60}{mol/L}$. Mỗi ngày nắng lấy đi 10 mL nước, nên thể tích thay đổi $-0{,}010$ L mỗi ngày. Nồng độ tăng nhanh bao nhiêu?

Muối không mất đi, nên $\mathrm{d}n/\mathrm{d}t = 0$. Khi đó @eq:slo-product cho
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = -c\,\frac{\mathrm{d}V}{\mathrm{d}t}, \qquad \frac{\mathrm{d}c}{\mathrm{d}t} = -\frac{c}{V}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$
Thay các con số của cái bát vào:
$$ \frac{\qty{0.60}{mol/L}}{\qty{1.00}{L}} \times \qty{0.010}{L/d} = \qty{0.0060}{mol/(L d)}. $$
Thử lại: sau một ngày, vẫn 0,60 mol ấy nằm trong 0,99 L, và $0{,}60/0{,}99 = 0{,}6061$ mol/L. Mức tăng là 0,0061. Độ dốc nói 0,0060, vì trong nó thiếu cái góc.
:::

Quy tắc của tích còn cho bạn mọi luỹ thừa. $x^3$ là $x^2$ nhân $x$, nên độ dốc của nó là $2x \cdot x + x^2 \cdot 1 = 3x^2$. Luỹ thừa tiếp theo cho $4x^3$. Còn $1/x^2$ là $1/x$ nhân $1/x$, nên độ dốc của nó là hai lần $\frac{1}{x} \cdot \left(-\frac{1}{x^2}\right)$, tức là $-2/x^3$. Một dòng gom được tất cả:

<!-- chb:allow U003, U004 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \text{độ dốc của } x^n \text{ là } n\,x^{n-1}. $$ {#eq:slo-power}

Nó cũng đúng với $n = -1$, vì $1/x$ là $x^{-1}$, và @der:slo-inverse đã cho $-x^{-2}$. Trong một chất khí thật, các phân tử kéo nhau, và điều đó làm áp suất giảm đi một số hạng $a/V^2$. Độ dốc của số hạng ấy theo thể tích là $-2a/V^3$. Hãy nén khí còn một nửa thể tích: số hạng ấy lớn gấp 4 lần, còn độ dốc của nó lớn gấp 8 lần.

## Cái này trong cái kia: dây chuyền {#sec:slo-chain}

Thứ Wilhelmy muốn không phải là độ. Ông muốn đường. Ở phút 60, góc thay đổi khoảng $-0{,}17$ độ mỗi phút. Như thế là bao nhiêu đường?

Theo chính phép tính của ông, góc sẽ đi từ 46,75° đến $-18{,}54$° khi toàn bộ đường đã phản ứng [@leicester1952]. 65,29 độ ấy ứng với toàn bộ đường, nên một độ ứng với $100/65{,}29 = 1{,}53$ phần trăm lượng đường. Bây giờ hãy đi theo @fig:slo-chain-rule từ trái sang phải.

::: figure fig:slo-chain-rule {fig=f1-04-chain-rule width=0.9}
Một phút làm góc thay đổi, và góc thay cho lượng đường. Hai độ dốc nhân với nhau: $-0{,}17$ nhân 1,53 là $-0{,}26$ phần trăm lượng đường cho mỗi phút.
:::

Mỗi phút ứng với $-0{,}17$ độ, và mỗi độ ứng với 1,53 phần trăm. Vậy mỗi phút ứng với $-0{,}17 \times 1{,}53 = -0{,}26$ phần trăm lượng đường có lúc đầu. Độ giản ước mất. Khi đổi tiền hai lần liên tiếp, bạn cũng làm y như vậy.

::: derivation der:slo-chain (Một hàm nằm trong một hàm) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Cho $y$ phụ thuộc vào $u$, và $u$ phụ thuộc vào $x$. Với một bước nhỏ của $x$, hãy viết độ dốc trung bình có $\Delta u$ ở cả mẫu số lẫn tử số:
$$ \frac{\Delta y}{\Delta x} = \frac{\Delta y}{\Delta u} \cdot \frac{\Delta u}{\Delta x}. $$
Đây chỉ là một phân số được nhân cả tử lẫn mẫu với cùng một số. Khi $\Delta x$ nhỏ dần thì $\Delta u$ cũng nhỏ dần, và mỗi thừa số tiến về độ dốc của riêng nó:
$$ \frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\mathrm{d}y}{\mathrm{d}u} \cdot \frac{\mathrm{d}u}{\mathrm{d}x}. $$ {#eq:slo-chain}
Còn một kẽ hở: với một số bước, $\Delta u$ có thể bằng không, và khi ấy ta không được chia cho nó. Tập math3:N1, Chương 7, lấp kẽ hở này, và quy tắc vẫn giữ nguyên.
:::

Đó là *quy tắc dây chuyền*, hay quy tắc đạo hàm của hàm hợp. Các độ dốc dọc theo dây chuyền nhân với nhau: độ dốc ngoài nhân độ dốc trong. Với $\mathrm{e}^{-kt}$, phần trong là $u = -kt$, một đường thẳng có độ dốc $-k$. Phần ngoài là $\mathrm{e}^u$, và độ dốc của nó là thứ ta còn thiếu.

## Đường cong có độ cao bằng độ dốc {#sec:slo-exp}

Hãy lấy một luỹ thừa có ẩn số ở trên số mũ, chẳng hạn $2^x$. Với một bước $\Delta x$, độ cao mới $2^{x+\Delta x}$ bằng $2^x$ nhân $2^{\Delta x}$. Vậy độ dốc trung bình là

$$ \frac{2^{x+\Delta x} - 2^x}{\Delta x} = 2^x \cdot \frac{2^{\Delta x} - 1}{\Delta x}. $$

Hãy nhìn thừa số cuối. Trong đó không có $x$. Nó là một con số duy nhất cho cả đường cong, và nó so sánh độ dốc với độ cao. Con số nào? Hãy cho bước nhỏ dần:

| Bước $\Delta x$ | Thừa số của $2^x$ | Thừa số của $\mathrm{e}^x$ | Thừa số của $3^x$ |
| --- | --- | --- | --- |
| 0,1 | 0,7177 | 1,0517 | 1,1612 |
| 0,01 | 0,6956 | 1,0050 | 1,1047 |
| 0,001 | 0,6934 | 1,0005 | 1,0992 |

Với cơ số 2, độ dốc bằng khoảng 0,69 lần độ cao, và với cơ số 3 là khoảng 1,10 lần. @fig:slo-three-bases vẽ điều đó tại $x = 0$, nơi cả ba đường cong đều có độ cao 1. Đâu đó giữa 2 và 3 phải có một cơ số mà ở đó con số này đúng bằng 1. Cơ số ấy là $\mathrm{e} = 2{,}71828\ldots$, và đó là lí do khoa học dùng một con số kì lạ đến thế.

::: figure fig:slo-three-bases {fig=f1-04-three-bases width=1}
Ba luỹ thừa cùng tiếp tuyến của chúng ở độ cao 1. Đường nét đứt có độ dốc 1. Ở đó, đường cong $2^x$ thoải hơn, đường cong $3^x$ dốc hơn, còn với $\mathrm{e}^x$ thì đường nét đứt chính là tiếp tuyến.
:::

::: derivation der:slo-exp (Độ dốc của $\mathrm{e}^x$) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Viết độ dốc trung bình rồi đưa thừa số chung ra ngoài:
$$ \frac{\mathrm{e}^{x+\Delta x} - \mathrm{e}^x}{\Delta x} = \mathrm{e}^x \cdot \frac{\mathrm{e}^{\Delta x} - 1}{\Delta x}. $$
Người ta chọn số $\mathrm{e}$ sao cho thừa số cuối tiến về 1 khi $\Delta x$ tiến về 0. Còn lại là
$$ \frac{\mathrm{d}\,\mathrm{e}^x}{\mathrm{d}x} = \mathrm{e}^x. $$ {#eq:slo-exp}
Tại mỗi điểm, độ dốc của đường cong bằng độ cao của nó ở đó.
:::

@fig:slo-exp-slope cho thấy điều đó tại hai điểm. Khi độ dốc của một đường thẳng bằng độ cao của điểm nó đi qua, đường thẳng ấy gặp trục ngang ở đúng một đơn vị về bên trái. Đó là cách thử nhanh cho mọi đường cong mà ai đó gọi là hàm mũ.

::: figure fig:slo-exp-slope {fig=f1-04-exp-slope width=0.7}
Đường cong $\mathrm{e}^x$ với các tiếp tuyến tại 0 và tại 1. Ở độ cao 1, độ dốc là 1, và ở độ cao 2,72, độ dốc là 2,72.
:::

Bây giờ hãy dùng quy tắc dây chuyền. Độ dốc ngoài lại là $\mathrm{e}^{-kt}$, và độ dốc trong là $-k$. Con số $N_0$ đứng trước thì cứ mang theo:

$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -k\,N_0\,\mathrm{e}^{-kt} = -k\,N. $$ {#eq:slo-decay-rate}

Hãy đọc to phần cuối: mỗi giây mất đi một tỉ lệ cố định của số đang có. Số hạt nhân còn một nửa thì mỗi giây số lần rơi cũng còn một nửa. Dòng ấy cũng đúng cho nồng độ trong một phản ứng bậc một, $\mathrm{d}c/\mathrm{d}t = -k\,c$.

::: example ex:slo-technetium (Giây đầu tiên)
Trước hết là hằng số. Sau chu kì bán rã $t_{1/2} = \qty{6.0067}{h}$, thừa số $\mathrm{e}^{-kt}$ bằng một nửa, nên $k\,t_{1/2} = \ln 2$ và
$$ k = \frac{\ln 2}{\qty{6.0067}{h}} = \qty{3.205e-5}{1/s}. $$
Mỗi giây, cứ 31 200 hạt nhân thì có một hạt rơi. Có tất cả bao nhiêu hạt? Một mol technetium-99m có khối lượng 98,9 g, nên
$$ N_0 = \frac{\qty{1.00e-9}{g}}{\qty{98.9}{g/mol}}\,\const[4]{N_A} = \qty{6.09e12}{}. $$
Độ dốc lúc đầu là
$$ -k\,N_0 = -\qty{3.205e-5}{1/s} \times \qty{6.09e12}{} = \qty{-1.95e8}{1/s}. $$
Trong giây đầu tiên có 195 triệu hạt nhân rơi.
:::

Có thể trả lời vội: 6 giờ thì mất một nửa, vậy cứ chia. Cách đó cho 141 triệu mỗi giây. Nó là tốc độ *trung bình* của sáu giờ đầu, tức là độ dốc của một cát tuyến. Lúc đầu tốc độ lớn hơn, lúc cuối nhỏ hơn. @fig:slo-decay-and-rate vẽ cả hai đường cong. Chúng có cùng một dạng, và giảm còn một nửa vào cùng những thời điểm, vì đường này bằng $k$ lần đường kia. Nhờ thế, con số trên máy đếm cho biết còn lại bao nhiêu.

::: figure fig:slo-decay-and-rate {fig=f1-04-decay-and-rate width=0.85}
Một nanôgam technetium-99m trong một ngày. Trên: số hạt nhân còn lại. Dưới: độ lớn của độ dốc của đường cong trên. Các điểm cách nhau một chu kì bán rã.
:::

::: pitfall pit:slo-power-or-exponential (Ẩn số nằm ở đâu?)
Trong $x^3$, ẩn số nằm ở cơ số, và độ dốc là $3x^2$. Trong $\mathrm{e}^{3x}$, ẩn số nằm trên số mũ, và độ dốc là $3\,\mathrm{e}^{3x}$. Nếu bạn viết $3x\,\mathrm{e}^{3x-1}$ thì bạn đã đem quy tắc của luỹ thừa áp vào một thứ không phải luỹ thừa. Trước hết hãy nhìn xem ẩn số đứng ở đâu, rồi mới chọn quy tắc.
:::

## Lật đồ thị lại: logarit {#sec:slo-ln}

Logarit là $\mathrm{e}^x$ đọc ngược. Nếu $y = \ln x$ thì $x = \mathrm{e}^y$. Đó vẫn là đường cong ấy với hai trục đổi chỗ cho nhau, như trong @fig:slo-ln-slope. Phần lên và phần ngang đổi chỗ, nên độ dốc cũng bị lật ngược thành nghịch đảo.

::: figure fig:slo-ln-slope {fig=f1-04-ln-slope width=1}
Trái: $x = \mathrm{e}^y$ có độ dốc 2,72 ở độ cao 2,72. Phải: hai trục đổi chỗ. Vẫn tam giác ấy nhưng nằm nghiêng, và độ dốc của $\ln x$ tại 2,72 là $1/2{,}72$.
:::

::: derivation der:slo-ln (Độ dốc của $\ln x$) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Với $x = \mathrm{e}^y$, độ dốc theo $y$ bằng độ cao, theo @eq:slo-exp:
$$ \frac{\mathrm{d}x}{\mathrm{d}y} = \mathrm{e}^y = x. $$
Đổi chỗ hai trục thì tử số và mẫu số đổi chỗ:
$$ \frac{\mathrm{d}\ln x}{\mathrm{d}x} = \frac{1}{x}. $$ {#eq:slo-ln}
:::

Điều đó có ích gì? Hãy đặt một nồng độ vào chỗ của $x$ và để nó thay đổi theo thời gian.

::: derivation der:slo-relative (Tốc độ tương đối)
Độ dốc ngoài là $1/c$, và độ dốc trong là tốc độ biến thiên của $c$. Quy tắc dây chuyền cho
<!-- chb:allow U004 the logarithm takes the pure number of c; the text says why the unit does not matter for the slope -->
$$ \frac{\mathrm{d}\ln c}{\mathrm{d}t} = \frac{1}{c}\,\frac{\mathrm{d}c}{\mathrm{d}t}. $$ {#eq:slo-relative}
Bên trong logarit là con số thuần tuý của nồng độ, tức là nồng độ chia cho đơn vị của nó. Đơn vị là một thừa số cố định. Nó cộng thêm một con số cố định vào logarit và không thêm gì vào độ dốc.
:::

::: lean der:slo-relative
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:slo-relative cho mọi nồng độ lớn hơn không và có độ dốc tại thời điểm $t$. Nó chia nồng độ cho một đơn vị trước, và trong kết quả không còn đơn vị ấy nữa. Tại nồng độ không thì không có logarit, và phát biểu này không nói gì.
:::

Vế phải là độ biến thiên chia cho số đang có: *tỉ lệ* bị mất trong mỗi giây. Vậy độ dốc của một logarit là một tốc độ tương đối. Với technetium, nó luôn bằng $-k$. Đường cong của $N$ ngày càng thoải, còn $\ln N$ là một đường thẳng. Vì thế các nhà hoá học hay vẽ logarit.

## Mười độ làm được gì {#sec:slo-ten-degrees}

Bây giờ là một công thức có đủ mọi thứ. Hằng số tốc độ của một phản ứng tăng theo nhiệt độ như sau:

$$ k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}, $$

và Tập P2, Chương 6, cho biết vì sao. $E_\mathrm{a}$ là năng lượng hoạt hoá, một năng lượng cho mỗi mol, riêng của từng phản ứng. $A$ là một thừa số cố định có cùng đơn vị với $k$. Ấm thêm một kelvin thì phản ứng nhanh hơn bao nhiêu? Trước hết hãy lấy logarit. Nó biến tích thành tổng: $\ln k = \ln A - E_\mathrm{a}/RT$. Số hạng thứ nhất cố định. Trong số hạng thứ hai, ẩn số nằm trong $1/T$, mà độ dốc của $1/T$ là $-1/T^2$. Trừ nhân trừ thành cộng:

<!-- chb:allow U004 the logarithm takes the pure number of k; the text says why the unit does not matter for the slope -->
$$ \frac{\mathrm{d}\ln k}{\mathrm{d}T} = \frac{E_\mathrm{a}}{R\,T^2}. $$ {#eq:slo-arrhenius}

::: example ex:slo-arrhenius (Có nhanh gấp đôi không?)
Một phản ứng có $E_\mathrm{a} = \qty{50}{kJ/mol}$, và phòng có $T = \qty{298.15}{K}$. Độ dốc tương đối là
$$ \frac{E_\mathrm{a}}{\const[4]{R}\,T^2} = \qty{0.0676}{1/K}. $$
Mỗi kelvin làm phản ứng nhanh thêm 6,8 phần trăm. Với mười kelvin, độ dốc của logarit cho mức tăng 0,676, và $\mathrm{e}^{0{,}676} = 1{,}97$. Chính công thức, từ 25 lên 35 °C, cho 1,92.
:::

"Thêm mười độ, nhanh gấp đôi" là quy tắc bạn sẽ còn nghe nhiều lần. Bây giờ bạn thấy nó đúng cho ai: cho những phản ứng ở gần nhiệt độ phòng, có năng lượng hoạt hoá khoảng 50 kJ/mol. Với 103 kJ/mol, như trong sự phân huỷ $\ce{N2O5}$, độ dốc tương đối là 0,139 trên kelvin, và hằng số tốc độ đo được tăng gấp bốn trong mười độ [@daniels1921].

@fig:slo-arrhenius-slope chỉ ra một mẹo trong nghề. Tiếp tuyến vẽ trên chính $k$ lệch xa giá trị thật ở 35 °C: 1,68 so với 1,92. Tiếp tuyến vẽ trên $\ln k$ gần như không lệch. Độ dốc dẫn đường tốt chừng nào đường cong còn gần thẳng, nên các nhà hoá học đi tìm thang đo làm cho nó thẳng.

::: figure fig:slo-arrhenius-slope {fig=f1-04-arrhenius-slope width=1}
Hằng số tốc độ với 50 kJ/mol, so với giá trị của nó ở 25 °C. Trái: chính con số ấy và tiếp tuyến. Phải: logarit của nó và tiếp tuyến.
:::

## Tấm thẻ {#sec:slo-card}

@fig:slo-rules-map có đủ mọi quy tắc. Bốn dòng đầu là các mảnh, bốn dòng cuối là các cách ghép chúng. Hãy chép tay tấm thẻ, che cột giữa lại, rồi tự điền vào. Ngày mai làm lại, và tuần sau thêm một lần nữa.

::: figure fig:slo-rules-map {fig=f1-04-rules-map width=1}
Các độ dốc của chương này. Trong những năm đầu học hoá, công thức nào không có ở đây thì gần như luôn ghép được từ các dòng này.
:::

::: check chk:the-rules
1. Độ dốc của $5x^2 - 3x + 7$ tại $x = 2$ là bao nhiêu?
2. Mười hai giờ sau lúc đầu, mỗi giây có bao nhiêu hạt nhân trong lọ rơi? Bạn không cần công thức nào mới.
3. Góc của một dung dịch đường giảm 0,10 độ mỗi phút, và 40 độ ứng với toàn bộ đường. Mỗi phút có bao nhiêu phần trăm đường phản ứng? Đơn vị nào giản ước?
4. Nồng độ của một thứ thuốc trong máu giảm 8 phần trăm mỗi giờ. Lúc này độ dốc của $\ln c$ khoảng bao nhiêu, kèm đơn vị?
5. Có người viết độ dốc của $\mathrm{e}^{-kt}$ là $-kt\,\mathrm{e}^{-kt-1}$. Hãy thử đơn vị của đáp án này và tìm chỗ sai.
:::

Tất cả những điều trên cần một công thức. Một ống thuỷ tinh trên bàn không đưa cho bạn công thức nào. Nó đưa cho Wilhelmy hai mươi con số, số nào cũng hơi sai. Từ những con số hơi sai, có lấy được độ dốc không?
