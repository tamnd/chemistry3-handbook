---
title: Những vôn ấy đi đâu
source: content/P7-electrochemistry/13-boxes-of-charge/02-where-the-volts-go.md
source_hash: 02204e17
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một viên pin với các con số đẹp trên giấy. Bạn nối một bóng đèn, và điện áp giảm. Bạn nối bóng thứ hai, và nó giảm nữa. Phần nào của pin lấy đi những vôn này?

## Ba chương trong một đường cong {#sec:pwr-one-curve}

Để chạy qua một pin, dòng điện phải làm xong ba việc nối tiếp nhau. Điện tích phải *bước qua* một ranh giới ở mỗi điện cực. Nó phải *đi xuyên* qua chất lỏng hay bức tường ở giữa. Và chất phản ứng mới phải *đi tới* ranh giới từ xa. Bạn đã biết giá của từng việc.

::: figure fig:pwr-three-losses {fig=p7-13-three-losses width=1}
Một pin đang làm việc, vẽ ba lần. Trên: thứ bạn thấy. Giữa: những chỗ mà vôn ở lại. Dưới: hình dạng của mỗi phần mất khi dòng điện lớn dần. Hình phác.
:::

- *Bước qua* lấy tiền ngay từ đầu. Dòng điện nhỏ đầu tiên đã lấy hàng trăm milivôn, rồi mỗi hệ số mười lại lấy thêm chừng ấy nữa so với hệ số mười trước (@law:btv-tafel).
- *Đi xuyên* là phần thật thà. Dòng điện gấp đôi tốn số vôn gấp đôi (Chương 1).
- *Quãng đường* gần như không tốn gì trong một thời gian dài. Rồi chất phản ứng ở sát kim loại cạn, và cái giá không còn giới hạn (@sec:way-lack).

::: law law:pwr-three-losses (Ba phần mất) {lean="none: một định luật của tự nhiên; đó là định nghĩa của các phần mất cùng với sự bảo toàn điện tích"}
Một pin có điện áp lúc nghỉ $E$ và cho dòng điện $I$ thì ở hai đầu của nó có điện áp
$$ U = E - \eta_\text{bước} - IR - \eta_\text{đường}. $$ {#eq:pwr-three-losses}
Ở đây cả ba phần mất đều là số dương. $\eta_\text{bước}$ gồm việc bước qua ở cả hai điện cực, $R$ là điện trở của mọi thứ nằm giữa chúng, và $\eta_\text{đường}$ là giá của việc thiếu chất phản ứng.
:::

Khi bạn sạc pin hoặc cho nó chạy ngược, cả ba phần đổi bên. Khi ấy $U = E + \eta_\text{bước} + IR + \eta_\text{đường}$. Bạn nhận được ít hơn $E$ và phải trả nhiều hơn $E$, dù đi chiều nào.

Hãy cẩn thận với một từ. *Mất vôn* không phải là mất electron. Vẫn một dòng điện ấy chạy qua chỗ bước, qua bức tường và qua sợi dây. Thứ mất dọc đường là năng lượng của mỗi electron, và nó thành nhiệt (@law:ent-heat-of-a-cell).

## Tháo rời một đường cong {#sec:pwr-take-apart}

Bây giờ đến các chấm của một pin thật. Một phòng thí nghiệm ở Đức đã đo một chồng mười pin nhiên liệu ở mười lăm mức tải [@fensterle2026]. Trong Chương 7, chúng ta khớp mười mức đầu bằng một logarit và một điện trở, @eq:btv-fuel-cell-curve. Năm mức cuối nằm thấp hơn đường cong ấy. Bây giờ bạn biết phần mất thứ ba, nên ta lấy được tất cả.

Ta cần giá của quãng đường khi bước qua chậm.

::: derivation der:pwr-price-of-the-way (Quãng đường đứng sau một bước chậm) {lean="none: định luật Tafel với nồng độ ở sát kim loại"}
*Còn lại gì ở kim loại.* Ở mật độ dòng điện $j$, chất phản ứng ở sát kim loại còn phần $1 - j/j_\mathrm{lim}$ của nồng độ đầy đủ, theo @eq:way-straight và @eq:way-limit.

*Một bước chậm tỉ lệ với phần ấy.* Ít chất phản ứng hơn thì cùng một lực đẩy cho dòng điện nhỏ hơn đúng bằng hệ số này.

*Giữ nguyên dòng điện.* Vậy lực đẩy phải lớn như cho dòng điện $j/(1 - j/j_\mathrm{lim})$ ở nồng độ đầy đủ. Theo định luật Tafel, việc này tốn thêm
$$ \eta_\text{đường} = b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}. $$ {#eq:pwr-way}
:::

Ở đây $b$ là độ dốc của bước qua, tức số vôn cho một hệ số mười. Nếu bước qua ở trạng thái nghỉ thì số đứng trước logarit sẽ nhỏ hơn, xem @eq:way-lack. Vậy cả đường cong là
$$ U = U_1 - b\,\lg\frac{j}{1\ \text{A/cm}^2} - Rj - b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}. $$ {#eq:pwr-whole-curve}

::: example ex:pwr-fit (Bốn con số cho mười lăm chấm)
*Trước hết là hai phần mất.* Khớp @eq:btv-fuel-cell-curve với cả mười lăm mức tải cho
$$ U = \qty{0.763}{} - \qty{0.0756}{}\,\lg j - \qty{0.0674}{}\,j, $$
với $U$ tính bằng vôn và $j$ bằng A/cm². Nó lệch khỏi các chấm tới 4,6 mV.

*Ba phần mất.* @eq:pwr-whole-curve cho $U_1 = \qty{0.751}{V}$, $b = \qty{84}{mV}$, $R = 0{,}034$ ôm cm² và $j_\mathrm{lim} = 2{,}41$ A/cm². Bây giờ chỗ lệch lớn nhất là 3,2 mV.

*Các phần ở 1,80 A/cm².* Lúc nghỉ, một pin dùng hydrogen và không khí ở 70 °C phải có 1,18 V. Số đo là 0,617 V, vậy thiếu 0,562 V:

- quãng đường: $0{,}0843\,\lg\bigl(1/(1 - 1{,}80/2{,}41)\bigr) = \qty{0.050}{V}$;
- điện trở: $0{,}0343\times1{,}80 = \qty{0.062}{V}$;
- bước qua: phần còn lại, 0,450 V.
:::

::: figure fig:pwr-stack-of-losses {fig=p7-13-stack-of-losses width=1}
Đường cong của một pin nhiên liệu cùng các phần của nó. Chấm: số đo, trung bình của lượt đi xuống và lượt đi lên. Đường: @eq:pwr-whole-curve. Mỗi dải là một phần mất, đếm xuống từ 1,18 V. Số liệu: Fensterle và những người khác, 2026, CC BY 4.0 [@fensterle2026]; giá trị trung bình và phép khớp là của chúng tôi.
:::

Phần đông người ta đoán rằng điện trở là phần mất chính, vì họ biết định luật Ohm. @fig:pwr-stack-of-losses nói khác. Bước qua dẫn đầu ở khắp nơi, từ chấm đầu đến chấm cuối. Ở 0,033 A/cm² nó đã lấy 0,304 V, còn hai phần kia cộng lại chưa tới hai milivôn. Một phần của bước qua đã mất trước khi có dòng điện nào chạy: lúc nghỉ, chồng pin chỉ có 0,955 V (@lab:btv-logarithm-in-a-fuel-cell).

::: figure fig:pwr-volts-in-a-row-again {fig=p7-13-volts-in-a-row-again width=1}
**Những vôn ấy ở đâu?** Chính pin ấy ở ba dòng điện. Mỗi hàng dài 1,18 V, và mỗi khối là một phần của nó. Tính từ phép khớp.
:::

Nhưng *dẫn đầu* và *lớn thêm* là hai chuyện. Từ 0,9 đến 1,8 A/cm², bước qua lấy thêm 26 mV, điện trở 31 mV và quãng đường 34 mV. Một kĩ sư muốn pin tốt hơn ở dòng điện lớn thì phải nhìn cả phần lớn thêm. Một chất xúc tác tốt hơn nâng cả đường cong lên. Một bức tường mỏng hơn làm nó bớt dốc.

## Phép khớp tốt đến đâu? {#sec:pwr-left-over}

Một đường cong có bốn con số tự do thì đi theo được nhiều chấm. Vì thế hãy nhìn những gì nó bỏ lại.

::: figure fig:pwr-fit-and-left-over {fig=p7-13-fit-and-left-over width=1}
Số đo trừ đi số tính cho mười lăm mức tải. Ô vuông rỗng: hai phần mất. Chấm đặc: ba phần mất. Mỗi số đọc chỉ dao động chưa tới nửa milivôn. Tính từ số liệu của [@fensterle2026].
:::

Các chỗ lệch trong @fig:pwr-fit-and-left-over nhỏ, nhưng không phải là nhiễu. Số đọc dao động chưa tới nửa milivôn, còn các chỗ lệch thì xếp thành một vòng cung. Vậy pin làm điều gì đó mà phương trình không biết. Ở bốn mức tải nhỏ nhất, nó được nhiều không khí hơn cho mỗi ampe, và bức tường ẩm ở giờ này có thể khô hơn ở giờ sau. Nó cũng không trở về y như cũ: ở lượt đi lên, điện áp thấp hơn lượt đi xuống tới 14 mV, và chúng tôi dùng giá trị trung bình.

Phép khớp tốt nào cũng ở tình trạng này: *phù hợp với* ba phần mất, chứ không chứng minh được chúng. Một công thức khác có cùng hình dạng cũng làm được như vậy. Trên các chấm này, phép khớp không có cái trần tốt gần bằng, và hai phép khớp nói khác nhau về những chấm tiếp theo. @lab:pwr-where-the-volts-go cho bạn thấy mình được giữ lại con số nào.

::: figure fig:pwr-fuel-cell-dial {fig=p7-13-fuel-cell-dial width=1 interactive=fuel-cell-losses}
Mỗi lần thay đổi một điều. Đường đậm là pin nhiên liệu của bài. Bước qua nhanh gấp mười nâng cả đường lên. Điện trở còn một nửa thì xoay nó. Cái trần thấp hơn bẻ cong phần cuối. Hình tính ra.
:::

## Hai câu hỏi cho mọi pin {#sec:pwr-two-questions}

Bạn có thể hỏi đúng hai câu này với bất cứ pin nào làm bạn thất vọng. *Những vôn ấy ở đâu?* Một đường cong và một phổ trả lời bạn. Trên phổ, đi xuyên, bước qua và quãng đường đứng cạnh nhau, vì chúng cần những khoảng thời gian khác nhau (@sec:imp-read-the-circle). *Phần nào chậm?* Hãy thay đổi một điều rồi nhìn. Khuấy chỉ giúp quãng đường. Hơi ấm giúp cả ba. Bột mịn hơn giúp bước qua.

::: figure fig:pwr-step-line-way {fig=p7-13-step-line-way width=1}
Ba phần, ba dấu hiệu. Mỗi phần tự lộ ra thế nào trên đường cong, trên phổ, và khi bạn thay đổi một điều.
:::

::: figure fig:pwr-check-which-loss {fig=p7-13-check-which-loss width=1}
Cho câu hỏi tự kiểm tra. Đường xám lần nào cũng là chính một pin. Ở P, Q và R, có một thứ đã bị thay đổi.
:::

::: check chk:where-the-volts-go
1. Trong @fig:pwr-check-which-loss, thứ gì đã thay đổi ở P, ở Q và ở R: bước qua, đi xuyên hay quãng đường?
2. Một pin mất 0,30 V ở 0,1 A/cm² và 0,40 V ở 1 A/cm². Đó có thể chỉ là một điện trở không? Có thể chỉ là bước qua không?
3. Một viên pin cho 1,45 V ở dòng điện nhỏ. Bạn tăng diện tích của nó lên gấp đôi và giữ nguyên dòng điện. Những phần mất nào nhỏ đi?
4. Bạn lấy dòng điện bằng 95 phần trăm cái trần. Quãng đường tốn bao nhiêu nếu $b = \qty{84}{mV}$? Và ở 99 phần trăm?
:::
