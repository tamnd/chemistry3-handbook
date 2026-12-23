---
title: Tích và thương
source: content/F3-measurement-and-statistics-for-chemists/06-combining/02-products-and-quotients.md
source_hash: 13dd2c9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tờ giấy nhôm dùng trong bếp dài 30,0 cm và rộng 30,0 cm, vậy diện tích của nó là 900 cm². Giờ bạn mới biết chiều dài lớn hơn bạn tưởng 1 phần trăm, và chiều rộng lớn hơn 2 phần trăm. Diện tích lớn hơn bao nhiêu?

@fig:prp-area cho thấy điều đó. Một dải thêm vào ở bên cạnh và một dải thêm vào ở trên. Hai dải ấy bằng 1 và 2 phần trăm diện tích. Còn có một góc nhỏ, nơi hai dải gặp nhau, và nó bằng 1 phần trăm của 2 phần trăm: 0,02 phần trăm. Tất cả, diện tích tăng 3,02 phần trăm. Nếu bỏ góc ấy đi, bạn nói 3 phần trăm, và chẳng ai phàn nàn.

::: figure fig:prp-area {fig=f3-06-area width=0.9}
Một tờ giấy dài thêm 1 phần trăm và rộng thêm 2 phần trăm. Hai dải được vẽ rộng gấp mười lần, nếu không bạn chẳng thấy chúng. Góc nhỏ sẫm màu là phần ta bỏ đi.
:::

Vậy trong một tích, các thay đổi *tương đối* cộng lại. Toàn bộ bí mật của phần trăm ở Chương 5 nằm ở đó.

## Phần trăm cộng như gam {#sec:prp-relative}

::: derivation der:prp-product (Sai số tương đối trong tích và thương) {lean="none: một phép gần đúng cho a và b nhỏ; các số hạng chính xác đã viết ra đủ"}
1. Cho các đại lượng đầu vào lệch đi những phần $a$ và $b$. Khi đó tích là
$$ x(1 + a) \cdot y(1 + b) = xy\,(1 + a + b + ab). $$ {#eq:prp-product}
2. Nếu $a$ và $b$ là 0,01 và 0,02 thì $ab$ là 0,0002. Hãy bỏ nó đi. Tích lệch một phần bằng $a + b$.
3. Với thương ta cần $1/(1 + b)$. Nhân ra: $(1 - b)(1 + b) = 1 - b^2$. Với $b = 0{,}02$ số này là 0,9996, gần bằng 1. Vậy $1/(1 + b)$ gần bằng $1 - b$, và thương lệch một phần bằng $a - b$.
4. Bây giờ $a$ và $b$ là những sai số cộng vào hoặc trừ đi, đúng trường hợp của @law:prp-squares. Khi nguyên nhân riêng rẽ, bình phương của chúng cộng lại, và dấu không quan trọng.
:::

Viết $u(x)/x$ cho độ không đảm bảo tương đối, thì tích và thương có cùng một quy tắc:
$$ \left(\frac{u(z)}{z}\right)^2 = \left(\frac{u(x)}{x}\right)^2 + \left(\frac{u(y)}{y}\right)^2 \quad\text{với}\quad z = xy \ \text{ và }\ z = \frac{x}{y}. $$ {#eq:prp-relative}

Một con số thuần tuý như 2 hay $\pi$ không có gì chưa chắc, nên nó không làm thay đổi gì trong các phần trăm.

Bấy nhiêu là đủ để tính nhẩm phần lớn các bảng thành phần. Một khối lượng tốt đến 0,1 phần trăm và một thể tích tốt đến 1 phần trăm. Khối lượng riêng tốt đến đâu? Các bình phương là 0,01 và 1, vậy tất cả là 1,005 phần trăm. Không cần máy tính bạn cũng nói được "một phần trăm", và biết ngay phải trách dụng cụ nào (@fig:prp-density-in-the-head).

::: figure fig:prp-density-in-the-head {fig=f3-06-density-in-the-head width=0.85}
Ba khối lượng riêng. Các thanh là khối lượng, thể tích và kết quả, tính bằng phần trăm. Chỉ khi hai đại lượng đầu vào cỡ bằng nhau thì bạn mới phải tính.
:::

## Một độ không đảm bảo, ba lần {#sec:prp-powers}

Giờ đến viên bi ở đầu chương. Thể tích của nó là $\frac{\pi}{6}d^3$, và $d$ tốt đến 1 phần trăm. Công thức nhân $d$ với $d$ với $d$. Ba dòng, mỗi dòng 1 phần trăm, và bình phương của chúng cộng lại thành $\sqrt{3} = 1{,}7$ phần trăm chăng?

Hãy nghĩ xem chuyện gì xảy ra ở viên bi thật. Nó to hơn bạn tưởng một chút, 1 phần trăm. Thế thì nó dài hơn 1 phần trăm, rộng hơn 1 phần trăm và cao hơn 1 phần trăm, cả ba cùng một lúc. Ở đây không có may rủi nào để triệt tiêu, vì chỉ có một $d$. Ba thừa số không có ba sai số. Chúng có một sai số, ba lần.

::: derivation der:prp-power (Quy tắc cho luỹ thừa) {lean="none: trường hợp b = a của der:prp-product, dùng đi dùng lại"}
1. Nếu $d$ lệch một phần $a$ thì $d \cdot d$ lệch $a + a = 2a$, theo @eq:prp-product. Thừa số tiếp theo đưa nó lên $3a$.
2. Vậy $d^n$ lệch $n$ lần phần $a$. Điều này đúng cho mọi sai số mà $d$ có thể có, nên cũng đúng cho sai số điển hình:
$$ \frac{u(d^n)}{d^n} = |n|\,\frac{u(d)}{d}. $$ {#eq:prp-power}
3. Với căn thì đọc ngược lại. Nếu $y = \sqrt{x}$ thì $x = y^2$ có số phần trăm gấp đôi $y$. Vậy căn có nửa số phần trăm của $x$.
4. Với $1/d$, số mũ là $-1$ và kết quả lệch $-a$, theo bước 3 của @der:prp-product. Sai số đổi hướng mà giữ độ lớn. Vì thế $|n|$ trong quy tắc là $n$ bỏ dấu.
:::

::: example ex:prp-ball (Một viên bi thép)
Một viên bi có đường kính $30{,}0 \pm 0{,}3$ mm và khối lượng 110,3 g. Khối lượng riêng của nó là bao nhiêu?

*Thể tích.* $V = \frac{\pi}{6}(\qty{3.00}{cm})^3 = \qty{14.14}{cm^3}$.

*Phần trăm.* Đường kính có 1 phần trăm, vậy thể tích có $3 \times 1 = 3$ phần trăm. Khối lượng hầu như không có gì.

*Thử lại.* Với 30,3 mm thể tích là 14,57 cm³, nhiều hơn 3,03 phần trăm. Quy tắc đúng, và 0,03 phần trăm kia là những góc mà nó bỏ đi.

Khối lượng riêng là $7{,}80 \pm 0{,}23$ g/cm³.
:::

Vậy câu trả lời thứ ba đúng: 3 phần trăm. @fig:prp-ball-layers cho thấy chúng nằm ở đâu. Một lớp vỏ dày 0,15 mm quanh cả viên bi trông chẳng là gì, thế mà nó chứa 3 phần trăm lượng thép.

::: figure fig:prp-ball-layers {fig=f3-06-ball-layers width=0.9}
Một viên bi to thêm một chút. (a) Lớp vỏ dày 0,15 mm, trong khi bán kính là 15 mm. (b) Vẫn lớp vỏ ấy, trải phẳng ra: diện tích của viên bi nhân với bề dày. Nó có 3 phần trăm thể tích.
:::

Ai đo đường kính của một viên bi thì nên đo cho kĩ. Lời chỉ dẫn cho những việc như thế rất ngắn: hãy dành thời gian cho đại lượng đầu vào có số mũ cao nhất. @fig:prp-powers xếp vài số mũ cạnh nhau.

::: figure fig:prp-powers {fig=f3-06-powers width=0.9}
Một phần trăm biến thành gì. Bình phương làm nó gấp đôi, luỹ thừa bậc ba làm nó gấp ba, và căn làm nó còn một nửa. Số mũ $-1$ giữ nguyên độ lớn, chỉ đổi hướng.
:::

Bạn còn nhớ những giọt dầu của Millikan không? Điện tích phụ thuộc vào độ nhớt của không khí với số mũ 3/2 (@sec:bud-five-viscosities). Vì thế sai số 0,41 phần trăm trong độ nhớt đã thành 0,61 phần trăm trong điện tích.

## Trả bằng loại tiền nào? {#sec:prp-two-moneys}

Giờ có hai quy tắc, và chúng tiêu hai loại tiền. Một tổng thì trả bằng gam, còn một tích thì trả bằng phần trăm. Phần lớn công thức có cả hai. Khi đó hãy đi qua công thức theo đúng thứ tự bạn tính, và ở mỗi bước, cần thì đổi tiền (@fig:prp-two-moneys).

::: figure fig:prp-two-moneys {fig=f3-06-two-moneys width=1}
Khối lượng riêng của nước trong ca, từng bước một. Hiệu tính bằng gam, thương tính bằng phần trăm. Ở giữa là chỗ đổi tiền: số gam được chia cho khối lượng của nước.
:::

::: example ex:prp-order (Hiệu trước, thương sau)
Một cái ca nặng 142 g, và khi có nước đến vạch thì nặng 649 g. Mỗi số hiện có $u = 0{,}29$ g. Vạch ở 500 mL với $u = 7{,}3$ mL, tính cả vạch lẫn mắt (@lab:bud-density). Khối lượng riêng là bao nhiêu? Ta bỏ qua sức nâng của không khí, nó chỉ có 0,1 phần trăm.

*Hiệu, tính bằng gam.* $m = 507$ g với $u(m) = \sqrt{0{,}29^2 + 0{,}29^2} = 0{,}41$ g.

*Đổi tiền.* $0{,}41/507 = 0{,}08$ phần trăm, và $7{,}3/500 = 1{,}46$ phần trăm.

*Thương, tính bằng phần trăm.* $\sqrt{0{,}08^2 + 1{,}46^2} = 1{,}46$ phần trăm.

*Đổi trở lại.* $\rho = 507/500 = 1{,}014$ g/mL, và 1,46 phần trăm của số này là 0,015 g/mL.
:::

Nếu ai đó trả nhầm loại tiền thì sao? Dùng phần trăm trong phép trừ, cái ca rỗng sẽ có $0{,}29/142 = 0{,}20$ phần trăm và ca đầy 0,04 phần trăm. Gộp lại là 0,21 phần trăm của 507 g, tức 1,06 g, hơn gấp đôi con số đúng 0,41 g. Ở trường hợp khác, kết quả lại quá nhỏ. Với hai khối lượng ở đầu chương, cách ấy cho 0,02 thay vì 4,6.

Cách đi từng bước này có một cái bẫy. Nó chỉ dùng được khi mỗi đại lượng đầu vào xuất hiện *một lần*. Trong $\frac{x}{x + y}$, chữ $x$ đứng cả trên lẫn dưới gạch phân số, và nếu $x$ quá lớn thì cả hai cùng quá lớn. Khi đó các bước có chung một nguyên nhân, và các bình phương cho kết quả sai. Mục sau có một cách làm không rơi vào bẫy này.

::: check chk:products-and-quotients
1. Một nồng độ được tính từ một khối lượng (0,3 phần trăm) và một thể tích (0,4 phần trăm). Nó tốt đến đâu?
2. Diện tích của một tờ giấy lọc tròn được tìm từ đường kính, biết đến 2 phần trăm. Diện tích tốt đến đâu? Còn đường kính, nếu bạn đo được diện tích đến 2 phần trăm?
3. Thời gian một hòn đá rơi hết 1 m tỉ lệ với căn bậc hai của độ cao. Bạn biết độ cao đến 1 phần trăm. Thời gian tính ra tốt đến đâu?
4. Trong $\frac{a - b}{c}$ bạn biết cả ba số đến 1 phần trăm. $a$ là 10, $b$ là 9 và $c$ là 50. Đại lượng đầu vào nào quyết định kết quả?
:::
