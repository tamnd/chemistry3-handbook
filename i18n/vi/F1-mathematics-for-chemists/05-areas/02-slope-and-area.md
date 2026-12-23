---
title: Độ dốc và diện tích
source: content/F1-mathematics-for-chemists/05-areas/02-slope-and-area.md
source_hash: 3e3a520f
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một phòng thí nghiệm, một tấm lưới platinum treo trong dung dịch copper(II) sulfate màu xanh, và một dòng điện đưa electron đến tấm lưới. Các ion copper nhận electron, và một lớp đồng đỏ lớn dần trên lưới. Một thiết bị giữ cho điện áp không đổi. Dòng điện nhỏ dần, nhỏ mãi, vì số ion copper còn lại ngày càng ít. Sau mười phút, ampe kế chỉ 0,18 A.

Lúc này trên lưới có bao nhiêu đồng?

Ampe kế không nói cho bạn biết được. Nó nói bao nhiêu electron đang đến *trong giây này*. Còn đồng trên lưới đến từ mọi electron kể từ lúc bắt đầu. Trong một khoảng thời gian ngắn $\Delta t$, điện tích đi qua là $I\,\Delta t$, tức là một dải dưới đường cong của dòng điện. Tất cả các dải gộp lại là diện tích. Vậy bạn cần biết dòng điện trong suốt mười phút vừa rồi, và 600 dải rộng một giây là đủ.

Hoặc có người tìm ra một đường ngắn hơn. Muốn thế, ta hãy xem một diện tích lớn lên như thế nào.

## Cho điểm cuối di chuyển {#sec:are-end-moves}

Hãy trở lại với nước đá. Nhiệt từ 20 K đến 270 K là một diện tích. Nhiệt từ 20 K đến 170 K, hay đến bất kì nhiệt độ nào khác, cũng thế. Hãy cho điểm cuối đi sang phải. Diện tích lớn lên, và bạn có thể vẽ chính nó thành một đường cong riêng, như trong @fig:are-area-function. Ta gọi đó là *hàm diện tích*. Nó cho biết tính đến đây đã có bao nhiêu.

::: figure fig:are-area-function {fig=f1-05-area-function width=1 interactive=area-grows}
Trái: nhiệt dung của một mol nước đá, cùng diện tích từ 20 K đến 170 K. Phải: diện tích ấy cho mỗi nhiệt độ cuối. Đến 170 K, nó là 2,17 kJ, một điểm của đường cong mới.
:::

Hãy so hai đường cong. Bên trái, lúc đầu độ cao còn nhỏ, nên một bước sang phải chỉ thêm một dải thấp, và đường cong bên phải leo chậm. Về sau, độ cao lớn. Cũng bước ấy lại thêm một dải cao, và đường cong bên phải trở nên dốc. *Độ cao* bên trái là *độ dốc* bên phải.

Để viết điều này ra, bạn cần hai chữ, một cho điểm cuối và một cho chặng đường đi đến đó. Nếu điểm cuối là $x$, hãy gọi chặng đường là $u$:
$$ A(x) = \int_a^x f(u)\,\mathrm{d}u. $$ {#eq:are-area-function}
Đọc là "A của x là tổng của mọi dải từ a đến x". Chữ $u$ chỉ sống bên trong tổng. Cộng xong thì nó biến mất, và dùng chữ nào khác cũng được.

## Dải cuối cùng {#sec:are-last-strip}

Đường cong của diện tích dốc bao nhiêu? Hãy bước thêm $\Delta x$ ở điểm cuối. Phần diện tích cũ giữ nguyên, và chỉ có một dải là mới. @fig:are-last-strip chỉ vẽ riêng dải này.

::: figure fig:are-last-strip {fig=f1-05-last-strip width=0.8}
Điểm cuối đi từ $x$ đến $x + \Delta x$. Dải mới lớn hơn ô màu xanh lá và nhỏ hơn ô có nét đứt ở trên.
:::

::: theorem thm:are-fundamental (Độ dốc của diện tích là độ cao) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Cho $A(x)$ là diện tích dưới $f$ từ một điểm đầu cố định đến $x$, và giả sử $f$ không nhảy tại $x$. Khi ấy
$$ \frac{\mathrm{d}A}{\mathrm{d}x} = f(x). $$ {#eq:are-fundamental}
:::

::: proof
Ta làm cho một đường cong đi lên. Dải mới rộng $\Delta x$. Nó cao ít nhất bằng đầu bên trái và nhiều nhất bằng đầu bên phải:
$$ f(x)\,\Delta x \;\le\; \Delta A \;\le\; f(x + \Delta x)\,\Delta x. $$
Chia cho bước. Bước dương, nên các dấu giữ nguyên:
$$ f(x) \;\le\; \frac{\Delta A}{\Delta x} \;\le\; f(x + \Delta x). $$
Bây giờ cho bước nhỏ dần. Con số bên phải hạ xuống đến $f(x)$, vì đường cong không nhảy. Độ dốc trung bình của diện tích bị kẹp giữa hai con số ấy, nên cũng phải đi về $f(x)$. Với một đường cong đi xuống, hai dấu quay ngược lại. Với một bước sang trái, chính dải ấy bị lấy đi, và thương số vẫn như thế.
:::

Hãy thử với nước đá. Từ 260 K đến 270 K, nhiệt là 367 J, nên ở đó hàm diện tích có độ dốc trung bình 36,7 J/K. Các độ cao ở hai đầu là 36,03 và 37,35 J/K, và 36,7 nằm giữa chúng.

Định lí này là cây cầu nối Chương 4 với chương này. Tập math3:N1 có chứng minh cho mọi đường cong không có bước nhảy. Ở đây, nó là một dòng nói về một dải.

## Những dải bạn không bao giờ phải cộng {#sec:are-no-strips}

Điều đó dùng được vào việc gì? Bạn đã có một bảng độ dốc ở @sec:slo-card. Đọc ngược lại, nó là một bảng diện tích.

::: derivation der:are-ends (Diện tích từ hai đầu mút) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Bạn muốn diện tích dưới $f$ từ $a$ đến $b$. Giả sử bạn biết một công thức $F$ nào đó có độ dốc là $f$. Theo @thm:are-fundamental, hàm diện tích $A$ cũng có độ dốc $f$. Vậy hiệu $A - F$ có độ dốc bằng không ở mọi nơi, và nó không bao giờ thay đổi. Lúc bắt đầu chưa có dải nào, nên $A(a) = 0$, và hiệu là $-F(a)$. Đến điểm cuối, hiệu vẫn như thế:
<!-- chb:allow U003 F is any formula with the slope f here, not the Faraday constant -->
$$ A(b) - F(b) = -F(a). $$
Chuyển $F(b)$ sang vế kia. $A(b)$ là diện tích từ $a$ đến $b$, nên
<!-- chb:allow U003 F is any formula with the slope f here, not the Faraday constant -->
$$ \int_a^b f\,\mathrm{d}x = F(b) - F(a). $$ {#eq:are-ends}
Hai giá trị của $F$ là đủ. Các dải đã biến mất.
:::

Người ta hay viết vế phải là $\bigl[F\bigr]_a^b$. Hãy đọc "F tại b trừ F tại a".

Hãy thử với một diện tích mà bạn đã biết. Đường thẳng $f = 2x$ từ 0 đến 3 làm thành một tam giác rộng 3, cao 6, có diện tích 9. Độ dốc của $x^2$ là $2x$, vậy $F = x^2$, và @eq:are-ends cho $3^2 - 0^2 = 9$.

::: example ex:are-charge (Đồng trên lưới)
Dòng điện bắt đầu ở 0,50 A và giảm theo $I = I_0\,\mathrm{e}^{-t/\tau}$ với $\tau = \qty{600}{s}$. ($\tau$ là chữ Hi Lạp tau.) Các con số này là tự đặt ra, nhưng những dòng điện như thế giảm đúng theo cách ấy, chừng nào dung dịch còn được khuấy đều.

Ta tìm một công thức có độ dốc là dòng điện này. Độ dốc của $\mathrm{e}^{-t/\tau}$ là chính nó nhân với $-1/\tau$. Vậy hãy nhân với $-\tau$, và thừa số ấy mất đi:
$$ -I_0\,\tau\,\mathrm{e}^{-t/\tau} \qquad\text{có độ dốc}\qquad I_0\,\mathrm{e}^{-t/\tau}. $$
Bây giờ đến hai đầu mút, từ 0 đến $t$. Lúc bắt đầu, luỹ thừa của e bằng 1, và trừ của trừ là cộng:
$$ Q = -I_0\,\tau\,\mathrm{e}^{-t/\tau} + I_0\,\tau = I_0\,\tau\,\bigl(1 - \mathrm{e}^{-t/\tau}\bigr). $$ {#eq:are-charge}
Sau mười phút, $t/\tau = 1$, và
$$ Q = \qty{0.50}{A} \times \qty{600}{s} \times (1 - \qty{0.368}{}) = \qty{190}{C}. $$
Hai electron làm nên một nguyên tử đồng, và một mol electron có điện tích $\const[4]{F}$ (@law:cor-faraday). Với $\qty{63.55}{g/mol}$, ta được 62 mg đồng.
:::

190 C có phải là con số hợp lí không? Dòng điện nhiều nhất là 0,50 A, nên trong 600 s nhiều nhất 300 C đi qua được. Nó không bao giờ xuống dưới 0,18 A, nên ít nhất đã có 110 C. Câu trả lời nằm giữa hai số ấy. @fig:are-current-and-charge vẽ dòng điện và điện tích, cái này ở trên cái kia.

::: figure fig:are-current-and-charge {fig=f1-05-current-and-charge width=0.85}
Trên: dòng điện của @ex:are-charge, cùng diện tích của mười phút đầu. Dưới: điện tích đã đi qua. Ở phút thứ mười, độ dốc của nó là 0,18 C trong mỗi giây, và đó chính là dòng điện lúc ấy.
:::

Đường cong phía dưới còn nói một điều nữa. Dù bạn đợi bao lâu, điện tích cũng không bao giờ vượt quá 300 C. Con số ấy ứng với 99 mg đồng, tức là tất cả đồng của dung dịch này. Về cuối, dòng điện gần bằng không, và đường cong phía dưới gần như nằm ngang.

Còn đường về? Có những thiết bị đếm điện tích mà không chỉ dòng điện. Khi đó, hãy lấy độ dốc của số chúng đếm được, và bạn có dòng điện.

## Dưới trục {#sec:are-below}

Một pin sạc thắp một bóng đèn nhỏ trong 30 phút với 0,40 A. Rồi đèn tắt mười phút. Sau đó, một bộ sạc đưa 0,30 A trở vào pin trong 20 phút. Dòng điện của bộ sạc tính ngược lại. Tính bù trừ thì bao nhiêu điện tích đã đi qua pin? Trong @fig:are-below, dòng điện chạy ra nằm trên trục, và dòng điện chạy vào nằm dưới trục.

::: figure fig:are-below {fig=f1-05-below-the-axis width=1}
Dòng điện chạy ra khỏi pin. Trong lúc sạc, dòng điện chạy theo chiều ngược lại, và đường của nó nằm dưới trục. Các dải ở đó được tính với dấu trừ.
:::

Độ cao ở dưới trục là một số âm. Nhân với bề rộng, nó cho một dải âm, và tổng tính đúng như thế:

$$ Q = \qty{0.40}{A} \times \qty{1800}{s} - \qty{0.30}{A} \times \qty{1200}{s} = \qty{720}{C} - \qty{360}{C} = \qty{360}{C}. $$

Tính bù trừ thì 360 C đã đi qua pin, và pin còn thiếu chừng ấy mới đầy lại. Pin không mất điện tích nào: ra ở cực này bao nhiêu thì vào ở cực kia bấy nhiêu. Một câu hỏi khác thì có câu trả lời khác. Nếu bạn hỏi bao nhiêu điện tích đã chạy trong dây theo chiều này hoặc chiều kia, bạn phải cộng hai diện tích mà bỏ dấu đi, và được 1080 C. Tích phân trả lời câu hỏi thứ nhất. Với câu hỏi thứ hai, bạn cắt chặng đường ở chỗ gặp trục rồi lật phần dưới lên.

Còn một chỗ thứ hai sinh ra dấu trừ. Hãy cho nước đá nguội từ 273 K xuống 20 K. Bây giờ mọi bước đều đi sang trái, nên mỗi $\Delta T$ là số âm, và tổng cũng vậy:
$$ \int_b^a f\,\mathrm{d}x = -\int_a^b f\,\mathrm{d}x. $$ {#eq:are-turned}
Nhiệt là −5,4 kJ. Nước đá trả ra đúng phần nó đã nhận vào.

## Con số mà độ dốc không biết {#sec:are-constant}

Hai thiết bị đếm điện tích trên cùng một dây dẫn. Một cái được đặt về không sáng nay, cái kia chạy từ tuần trước. Chúng chỉ hai con số khác nhau. Nhưng chúng leo lên song song, và độ dốc của chúng bằng nhau (@fig:are-two-counters).

::: figure fig:are-two-counters {fig=f1-05-two-counters width=0.85}
Hai bộ đếm trên cùng một dây dẫn, với dòng điện của @ex:are-charge. Ở mỗi thời điểm, cả hai có cùng độ dốc, vì độ dốc là dòng điện. Chỉ có độ cao khác nhau, ở đây là 200 C.
:::

Vậy từ độ dốc, bạn lấy lại được đường cong, nhưng không lấy lại được độ cao của nó. $x^2$ và $x^2 + 5$ có cùng độ dốc $2x$. Vì thế các bảng tích phân viết "+ C" ở cuối mỗi hàng. Chữ C này là con số mà bộ đếm đang chỉ lúc bạn bước vào. Nó phải đến từ nơi khác: một số đo ban đầu, một bình đầy, một lần cân trước khi bắt đầu. Với diện tích giữa hai đầu mút, bạn không cần nó, vì nó có mặt ở cả hai đầu và triệt tiêu.

Hoá học luôn sống chung với một chữ C chưa biết. Không thiết bị nào đo được toàn bộ enthalpy của một cốc nước, mà chỉ đo được độ biến thiên của nó. Vì thế các bảng phải chọn một mốc không (@sec:hea-the-table).

::: check chk:slope-and-area
1. Diện tích dưới đường tốc độ, từ 0 đến $t$, là nồng độ đã phản ứng. Tại thời điểm $t$, độ dốc của hàm diện tích này là gì?
2. Dòng điện là 0,50 A trong 100 s, rồi có người ngắt công tắc. Hãy vẽ điện tích đã đi qua, từ 0 đến 200 s. Ở thời điểm nào bạn không nói được độ dốc của nó, và điều kiện nào của @thm:are-fundamental không thoả ở đó?
3. Tìm diện tích dưới $2x$ từ 1 đến 4 bằng @eq:are-ends. Rồi tìm lại nó như một hình có các cạnh thẳng.
4. Có người nói: "Bây giờ dòng điện bằng không, vậy trên lưới không có đồng." Người ấy đã lẫn hai điều gì với nhau?
:::

Bạn có một cái bảng đọc được theo cả hai chiều. Hoá học dùng nhiều nhất những hàng nào của nó? Chỉ có vài hàng, và một hàng có một chỗ trống ở giữa.
