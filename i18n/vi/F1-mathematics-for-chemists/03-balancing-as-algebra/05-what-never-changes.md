---
title: Những gì không bao giờ thay đổi
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/05-what-never-changes.md
source_hash: 028e00ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Một enzyme bắt lấy một phân tử, biến đổi nó, thả nó ra rồi bắt phân tử tiếp theo. Trong lúc ấy, bốn nồng độ cùng lúc lên lên xuống xuống. Một người bạn đã đo chúng và đưa bạn xem một cột số. Không biết gì về tốc độ, bạn có nói được rằng một trong các số ấy chắc chắn sai không?

## Các phản ứng thành một cái bảng {#sec:bal-reaction-table}

Cho đến giờ, mỗi cột là một phản ứng, và ta đi tìm nó. Bây giờ ta đã biết các phản ứng, và có vài phản ứng. Viết các cột của chúng cạnh nhau, bạn được một cái bảng mới, mỗi chất một hàng và mỗi phản ứng một cột. Ta gọi nó là $N$.

Enzyme E bắt lấy phân tử S, gọi là cơ chất. Hợp lại, chúng là ES. ES có thể tách trở lại thành E và S, hoặc nó thả ra một phân tử đã biến đổi, là sản phẩm P:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES}, \qquad \mathrm{ES} \longrightarrow \mathrm{E} + \mathrm{P}. $$

| | 1: E bắt lấy S | 2: ES cho P |
| --- | --- | --- |
| E | −1 | +1 |
| S | −1 | 0 |
| ES | +1 | −1 |
| P | 0 | +1 |

Chiều ngược lại của phản ứng thứ nhất không cần một cột riêng. Nó là cột thứ nhất với mọi dấu đã đổi, nên được tính là phản ứng thứ nhất chạy một số lần âm.

Hãy nhìn @fig:bal-enzyme-loop. Enzyme đi vòng tròn. Cơ chất đi vào ở một chỗ, và sản phẩm đi ra ở chỗ khác.

::: figure fig:bal-enzyme-loop {fig=f1-03-enzyme-loop width=1}
Một vòng của enzyme. Enzyme E hoặc đang tự do, hoặc đang ở trong ES, và không có chỗ thứ ba cho nó. Phân tử thì đi qua một lần: nó là S, rồi nó ở trong ES, rồi nó là P.
:::

## Những tổng không phản ứng nào thay đổi được {#sec:bal-sums}

Hãy đếm enzyme. Nó tự do, hoặc nó ở trong ES. Khi phản ứng 1 chạy một lần, E giảm một và ES tăng một. Vậy tổng E + ES đứng yên. Khi phản ứng 2 chạy một lần, E tăng và ES giảm, và tổng lại đứng yên. Chỉ có hai phản ứng này. Vậy tổng ấy mãi mãi giữ nguyên giá trị lúc đầu.

Trong bảng, bạn thấy ngay điều đó. Hãy cộng hàng của E và hàng của ES, từng cột một: $-1 + 1 = 0$ và $1 - 1 = 0$. Tổng của hai hàng là một hàng toàn số không.

::: definition def:bal-conserved (Đại lượng bảo toàn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đại lượng bảo toàn** của một tập hợp phản ứng là một tổng các lượng chất, mỗi lượng nhân với một số cố định, mà không phản ứng nào trong đó làm thay đổi. Bạn tìm ra nó từ bảng $N$: nhân các hàng với chính những số ấy rồi cộng lại thì được một hàng toàn số không.
:::

Có tổng thứ hai không? Ta đoán được nó từ hình vẽ: phân tử là S, hoặc ở trong ES, hoặc là P. Nhưng ta đã có phương pháp, vậy đoán làm gì?

::: derivation der:bal-enzyme (Hai tổng của enzyme)
Cho mỗi chất một hệ số chưa biết: $w_\mathrm{E}$, $w_\mathrm{S}$, $w_\mathrm{ES}$ và $w_\mathrm{P}$. Mỗi phản ứng phải để yên tổng. Như thế mỗi cột của $N$ cho một phương trình:
$$ -w_\mathrm{E} - w_\mathrm{S} + w_\mathrm{ES} = 0, \qquad w_\mathrm{E} - w_\mathrm{ES} + w_\mathrm{P} = 0. $$
Phương trình thứ nhất nói $w_\mathrm{ES} = w_\mathrm{E} + w_\mathrm{S}$. Đưa vào phương trình thứ hai: $w_\mathrm{P} = w_\mathrm{ES} - w_\mathrm{E} = w_\mathrm{S}$. Vậy $w_\mathrm{E}$ và $w_\mathrm{S}$ tự do, và có hai tổng.

Với $w_\mathrm{E} = 1$ và $w_\mathrm{S} = 0$, các hệ số là $1, 0, 1, 0$:
$$ [\mathrm{E}] + [\mathrm{ES}] = \text{không đổi}. $$ {#eq:bal-enzyme-total}
Với $w_\mathrm{E} = 0$ và $w_\mathrm{S} = 1$, các hệ số là $0, 1, 1, 1$:
$$ [\mathrm{S}] + [\mathrm{ES}] + [\mathrm{P}] = \text{không đổi}. $$ {#eq:bal-substrate-total}
Mọi tổng bảo toàn khác đều được pha từ hai tổng này.
:::

Tổng thứ nhất là toàn bộ enzyme. Tổng thứ hai là toàn bộ phân tử bị biến đổi. Chưa ai nói các phản ứng nhanh đến đâu, vậy mà hai dòng ấy đúng ở mọi thời điểm (@fig:bal-enzyme-totals).

::: lean der:bal-enzyme
**Máy tính đã kiểm tra điều này.** Lean cho hai phản ứng chạy với tốc độ tuỳ ý, kể cả tốc độ thay đổi từng lúc một. Nó đã kiểm tra rằng ở mọi thời điểm về sau, cả hai tổng có giá trị như lúc đầu, và mọi tổng khác mà cả hai phản ứng đều không thay đổi được là pha trộn của hai tổng này. Có hai điều được đưa vào nguyên như đã có: thể tích không đổi, và chỉ có hai phản ứng này. Nếu ES còn tách theo một cách thứ ba thì phát biểu này không nói gì về chuyện ấy.
:::

::: figure fig:bal-enzyme-totals {fig=f1-03-enzyme-totals width=1}
Bốn nồng độ thay đổi, tính bằng những tốc độ do chúng tôi đặt ra. Các đường đứt nét là hai tổng. Chúng nằm ngang từ lúc đầu đến lúc cuối. Đơn vị là toàn bộ enzyme.
:::

::: example ex:bal-enzyme-check (Số nào sai?)
Lúc đầu trong cốc có \qty{1.00}{\micro mol/L} enzyme và \qty{5.00}{\micro mol/L} cơ chất, ngoài ra không có gì. Về sau người bạn báo, theo cùng đơn vị ấy, E = 0,40; S = 2,10; ES = 0,60 và P = 2,90.

Enzyme: $0{,}40 + 0{,}60 = 1{,}00$. Khớp. Phân tử: $2{,}10 + 0{,}60 + 2{,}90 = 5{,}60$. Con số này lớn hơn 5,00 đã cho vào. Một trong ba số bị sai, hoặc lúc đầu trong cốc đã có sẵn thứ gì đó. Nếu S và ES đúng thì sản phẩm là $5{,}00 - 2{,}10 - 0{,}60 = \qty{2.30}{\micro mol/L}$. Ta không cần tốc độ nào, cũng không cần mô hình nào, chỉ cần cái bảng (@fig:bal-friends-column).
:::

::: figure fig:bal-friends-column {fig=f1-03-friends-column width=1}
Bốn con số của người bạn, đặt nối tiếp nhau. Enzyme kết thúc đúng ở lượng đã có lúc đầu. Phân tử thì vượt quá.
:::

Những ngày không có gì sai, các tổng ấy cũng có ích. Có bốn nồng độ và hai tổng: bạn chỉ cần đo hai trong bốn, hai số kia tự suy ra. Trong Tập P2 bạn đã làm như thế với một acid yếu, khi viết rằng acid và base của nó cộng lại đúng bằng lượng bạn đã cân.

## Một chuỗi phản ứng, và một chỗ rò {#sec:bal-chain}

::: example ex:bal-chain (A thành B, và B thành C)
Mỗi phân tử A biến thành một phân tử B, và mỗi B thành một C. Các cột là $(-1, 1, 0)$ và $(0, -1, 1)$. Cột nào cộng lại cũng bằng không, nên $n_\mathrm{A} + n_\mathrm{B} + n_\mathrm{C}$ không đổi. Bắt đầu với \qty{1.000}{mol} A. Sau một thời gian còn lại \qty{0.368}{mol} A và có \qty{0.264}{mol} C. Có bao nhiêu B?
$$ \qty{1.000}{} - \qty{0.368}{} - \qty{0.264}{} = \qty{0.368}{mol}. $$
Chất ở giữa thường là chất khó bắt được. Cái tổng cho bạn biết nó (@fig:bal-chain-total).
:::

::: figure fig:bal-chain-total {fig=f1-03-chain-total width=0.95}
Một chuỗi hai bước. Ba lớp lúc nào cũng lấp đầy cùng một độ cao. Ở thời điểm đánh dấu, A và B bằng nhau, và C là phần còn thiếu cho đủ tổng.
:::

Nếu ba lớp không lấp đầy độ cao ấy thì sao? Khi đó danh sách phản ứng chưa đủ. Có thứ gì đó bay đi thành khí, bám vào thành bình, hoặc biến thành một chất D mà chưa ai nghĩ đến. Một cái tổng đang hụt dần là một trong những chuông báo động tốt nhất của nhà hoá học. Nó không nói chỗ rò ở đâu. Nó nói rằng có rò (@fig:bal-leak).

::: figure fig:bal-leak {fig=f1-03-leak width=1}
Vẫn chuỗi ấy nhưng có chỗ rò, tính bằng một tốc độ do chúng tôi đặt ra. Một phần B biến thành thứ mà không ai đo. A, B và C không còn lấp đầy độ cao nữa.
:::

::: pitfall pit:bal-totals (Khi một tổng không giữ nguyên)
Tổng không đổi là tổng của các *lượng chất*, tính bằng mol. Nếu trong lúc làm thí nghiệm bạn thêm nước, hoặc một khí chiếm chỗ rộng hơn, thì mọi nồng độ đều giảm, và tổng các nồng độ giảm theo. Không phân tử nào biến mất cả. Hãy nhân với thể tích trước khi đi tìm chỗ rò.
:::

## Một con số cho cả chương {#sec:bal-one-number}

Đây là bước cuối, và nó đưa ta trở về với cái bình tím.

Các nguyên tử cũng là đại lượng bảo toàn. Với ngọn lửa propane, hàng của carbon nói: ba lần propane cộng $\ce{CO2}$ thì không đổi. Các hệ số 3, 0, 1, 0 của nó chính là hàng trong bảng nguyên tử. Vậy bốn chất của ngọn lửa có ba tổng bảo toàn, C, H và O, và một phản ứng. Ba cộng một là bốn. Enzyme có bốn chất, hai tổng và hai phản ứng. Hai cộng hai là bốn. Lúc nào cũng thế:

$$ \text{số chất} = \text{số phản ứng độc lập} + \text{số tổng bảo toàn độc lập}. $$ {#eq:bal-count}

Đó là phép đếm của @eq:bal-free, đọc từ phía bên kia (@fig:bal-count-rule). Một tổng được bảo toàn là một hàng nói được điều mới.

::: figure fig:bal-count-rule {fig=f1-03-count-rule width=1}
Mỗi chất một ô. Ô xanh lam là phản ứng độc lập, ô xanh lục là tổng giữ nguyên. Hai hàng cuối là cùng một cái bình, và phần chữ sau hình cho biết ô đỏ là gì.
:::

Bây giờ hãy đếm cho bình tím. Có bảy chất và năm tổng: K, Mn, S, H và O. Vậy các nguyên tử cho phép hai phản ứng. Nhưng trong bình chỉ có một phản ứng xảy ra. Theo @eq:bal-count thì phải có một tổng thứ sáu không đổi. Bạn có nhìn thấy nó trong các số $(-2, -5, -3, 1, 2, 5, 8)$ không? Năm $\ce{H2O2}$ đi và năm $\ce{O2}$ đến:

$$ n(\ce{H2O2}) + n(\ce{O2}) = \text{không đổi}. $$ {#eq:bal-sixth}

Nó đây rồi. Nó nói rằng hai nguyên tử oxygen của một peroxide ở lại với nhau, khi là peroxide cũng như khi là khí. Không bảng nguyên tử nào có được hàng này, vì nó không nói về nguyên tử. Nó nói về một cặp nguyên tử và liên kết giữa chúng (@fig:bal-pairs-stay). Đó là điều bốn đồng nghiệp đã không viết ra, và là điều thí nghiệm phải nói cho ta. Vậy câu thứ ba ở đầu chương là đúng. Cả bốn phương trình đều cân bằng, và trên giấy không thể chọn. Thêm một tổng nữa, lấy từ phòng thí nghiệm, thì chọn được.

::: figure fig:bal-pairs-stay {fig=f1-03-pairs-stay width=1}
Bình tím trong lúc phương trình thứ ba diễn ra. Mỗi cặp nguyên tử oxygen của peroxide vẫn là một cặp, lúc đầu có hai hydrogen, về sau thì không. Thời điểm nào cũng có mười cặp. Nước, acid và permanganate không được vẽ.
:::

::: check chk:bal-carbonate
Carbon dioxide trong nước tham gia ba bước: $\ce{CO2 + H2O -> H2CO3}$, rồi $\ce{H2CO3 -> HCO3- + H+}$, rồi $\ce{HCO3- -> CO3^2- + H+}$. Các bước này để yên tổng của bốn nồng độ nào? Một cốc nước ngọt có ga mở nắp để một ngày, và tổng ấy đã nhỏ đi. Có phải cái bảng sai không?
:::
