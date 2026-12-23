---
title: Từ đường cong đến đường thẳng
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/05-straight-lines-from-curves.md
source_hash: ae85cf5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhìn chính đường cong thì bạn không biết được. Mắt đánh giá đường cong rất kém. Nhưng mắt đánh giá đường thẳng thì giỏi, và cây thước còn giỏi hơn. Vì vậy ta tìm một trục mà trên đó sự phân rã là đường thẳng.

Hãy lấy chất trong @fig:lgs-same-curve, cứ 10 giờ mất chín phần mười. Đây là lượng còn lại từ 100 mg. Hàng cuối là logarit thập phân của số miligam.

| Thời gian, h | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Còn lại, mg | 100 | 63,1 | 39,8 | 25,1 | 15,8 | 10,0 |
| Logarit | 2,0 | 1,8 | 1,6 | 1,4 | 1,2 | 1,0 |

Ở hàng thứ hai, các bước nhỏ dần: 36,9 mg, rồi 23,3 mg, rồi 14,7 mg. Ở hàng thứ ba, bước nào cũng là 0,2. Cái gì giảm cùng một bước sau những khoảng thời gian bằng nhau thì là một đường thẳng.

## Tờ giấy cho sự phân rã {#sec:lgs-paper}

Đó không phải là chuyện tình cờ. Cứ hai giờ thì mất đi cùng một *tỉ lệ*, nên lượng chất đổi cùng một số lần. Trên cây thước luỹ thừa của mười, cùng một số lần là cùng một bước. Đó là điều đầu tiên ta tìm ra về cây thước này.

Vậy hãy vẽ thời gian trên một trục thường, và lượng chất trên một cây thước luỹ thừa của mười.

::: definition def:lgs-paper (Đồ thị nửa logarit) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Đồ thị nửa logarit** có một trục thường, trên đó những bước bằng nhau là những hiệu bằng nhau, và một trục logarit, trên đó những bước bằng nhau là những số lần bằng nhau. Một lượng đổi cùng một số lần sau những khoảng thời gian bằng nhau thì cho một đường thẳng trên đồ thị này.
:::

Bây giờ bạn có thể đặt hai kẻ tình nghi cạnh nhau, như trong @fig:lgs-lin-log. Cả hai chất bắt đầu với 100 mg, và sau 10 giờ cả hai còn 10 mg. Trên giấy thường, cả hai đi xuống, lúc đầu nhanh rồi chậm dần. Chất nào là sự phân rã? Trên tờ giấy kia, câu hỏi tự trả lời. Một đường thì thẳng, đường kia thì cong. Chất thứ hai theo một định luật khác. Tốc độ của nó giảm theo *bình phương* của lượng đang có, và Tập P2, Chương 6 gọi đó là bậc hai.

::: figure fig:lgs-lin-log {fig=f1-02-lin-log width=1}
Hai chất trên hai tờ giấy. Bên trái, cả hai là những đường cong đi xuống. Bên phải, trục của lượng chất là cây thước luỹ thừa của mười, và chỉ sự phân rã là đường thẳng.
:::

Bạn đọc được chu kì bán huỷ từ đường thẳng mà không cần tính gì. Hãy tìm thời điểm nó đi qua 100 mg, rồi thời điểm nó đi qua 50 mg. Hai thời điểm cách nhau 3,0 h. Từ 50 đến 25 mg lại là 3,0 h, và bạn bắt đầu ở đâu cũng được.

Độ dốc cho hằng số $k$. Hãy lấy $\ln$ hai vế của @eq:lgs-decay. Tích thành tổng, và logarit gỡ luỹ thừa ra:

$$ \ln N = \ln N_0 - kt. $$ {#eq:lgs-line}

Một đường thẳng có dạng $y = b + mx$. Ở đây $y$ là $\ln N$, $x$ là thời gian, và độ dốc $m$ là $-k$. Trong bảng của ta, $\ln N$ giảm từ $\ln 100 = 4{,}605$ xuống $\ln 10 = 2{,}303$ trong 10 giờ. Vậy $k = 2{,}303/(\qty{10}{h}) = \qty{0.2303}{1/h}$, và chu kì bán huỷ là $0{,}6931/0{,}2303 = 3{,}01$ giờ.

Nhưng logarit chỉ nhận con số thuần tuý, mà $N$ có đơn vị. Vậy $\ln N$ là cách viết ngắn của $\ln (N/\qty{1}{mg})$. Nếu dùng gam thay cho miligam thì con số nào trong hàng cũng nhỏ đi $\ln 1000 = 6{,}9$. Cả đường thẳng hạ xuống, còn độ dốc vẫn như cũ. Chu kì bán huỷ không quan tâm đến đơn vị của bạn.

::: pitfall pit:lgs-paper (Các điểm thấp nói to quá)
Giả sử một cái cân lệch 1 mg. Ở 100 mg bạn không nhận ra: $\ln 101 - \ln 100 = 0{,}01$. Ở 2 mg, cùng sai số ấy có thể cho ra 3 mg, và $\ln 3 - \ln 2 = 0{,}41$. Trên tờ giấy này, các điểm cuối của sự phân rã nhảy lên nhảy xuống, tuy không ai đo chúng kém cẩn thận hơn (@fig:lgs-low-points). Đường thẳng nào coi mọi điểm như nhau thì sẽ bị những điểm tệ nhất kéo đi. Còn số đo bằng không thì không có chỗ nào trên tờ giấy. Không có luỹ thừa nào của mười bằng không.
:::

::: figure fig:lgs-low-points {fig=f1-02-low-points width=1}
Cùng một sự phân rã vẽ hai lần, với một dải rộng 1 mg ở phía trên và phía dưới nó. Trên giấy nửa logarit, dải ấy mở rộng dần về phía cuối.
:::

## Ba tờ giấy {#sec:lgs-three-papers}

Không phải định luật nào cũng là sự phân rã. Nhưng mẹo này dùng được cả cho những định luật khác. Hãy lấy logarit, xem được gì, rồi chọn các trục sao cho nó có dạng $y = b + mx$.

::: derivation der:lgs-lines (Ba đường cong được làm thẳng) {lean="none: ba lần dùng các quy tắc của der:lgs-rules"}
<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*Biến số nằm trong số mũ*, $y = a\,\mathrm{e}^{bx}$. Đó là sự lớn lên, hoặc sự phân rã khi $b$ âm. Logarit của tích là một tổng:
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a + b\,x. $$
Hãy vẽ $\ln y$ theo $x$. Độ dốc là $b$.

<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*Biến số mang một số mũ cố định*, $y = a\,x^n$. Quy tắc cho luỹ thừa đưa $n$ xuống:
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a + n \ln x. $$
Hãy vẽ $\ln y$ theo $\ln x$. Bây giờ cả hai trục đều là trục logarit, và độ dốc là số mũ $n$.

<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*Biến số là một nhiệt độ nằm dưới gạch phân số*, $y = a\,\mathrm{e}^{-B/T}$. Nhiều định luật về nhiệt có dạng này, và $T$ tính bằng kelvin. Logarit cho
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a - B\,\frac{1}{T}. $$
Hãy vẽ $\ln y$ theo $1/T$. Độ dốc là $-B$.

Trong cả ba trường hợp, độ dốc giữ con số mà bạn đang tìm, còn $\ln a$ chỉ là độ cao của đường thẳng.
:::

@fig:lgs-three-papers vẽ ba định luật và những tờ giấy của chúng. Hãy dùng cả theo chiều ngược lại. Khi chưa biết định luật, hãy thử từng tờ giấy. Tờ nào làm cho các điểm của bạn thẳng hàng thì cho bạn biết mình có định luật nào.

::: figure fig:lgs-three-papers {fig=f1-02-three-papers width=1}
Ở trên là ba đường cong, ở dưới là từng đường ấy trên các trục làm cho nó thẳng. Nhãn ở mỗi đường cho biết độ dốc của nó là gì.
:::

Đây là tờ giấy thứ hai khi làm việc. Một viên đường tan chậm hơn nhiều so với cùng lượng đường cát mịn. Nước chỉ lấy đường được từ bề mặt. Có bao nhiêu bề mặt?

Một khối lập phương cạnh $a$ có thể tích $a^3$. Nó có sáu mặt, nên diện tích bề mặt là $6a^2$. Trong @fig:lgs-log-log, một bước sang phải làm cho cạnh dài gấp mười lần. Đường của diện tích lên hai bước, đường của thể tích lên ba bước. Độ dốc chính là các số mũ, 2 và 3.

Bây giờ hãy đi sang trái. Cắt một khối lập phương 1 cm thành các khối 0,1 mm. Cạnh ngắn đi 100 lần, nên có $100^3$ khối nhỏ, tức là một triệu. Mỗi khối có diện tích \qty{6e-4}{cm^2}. Tất cả cộng lại là 600 cm², thay cho 6 cm² của viên đường. Đó là khoảng một mặt của tờ giấy A4, mà vẫn là chừng ấy đường.

::: figure fig:lgs-log-log {fig=f1-02-log-log width=1}
Diện tích bề mặt và thể tích của một khối lập phương theo cạnh của nó, với luỹ thừa của mười trên cả hai trục. Độ dốc là 2 và 3. Ở khối nhỏ, sau mỗi mẩu bề mặt chỉ có ít thể tích.
:::

## Một năng lượng từ một độ dốc {#sec:lgs-vapour}

Quần áo ướt khô nhanh hơn vào ngày ấm. Trong nước ấm, số phân tử đủ năng lượng để rời khỏi các phân tử bên cạnh nhiều hơn. Trong một cái chai đóng kín, chúng tụ lại phía trên mặt nước cho đến khi số quay về bằng số rời đi. Áp suất mà chúng gây ra lúc ấy là *áp suất hơi*. Các giá trị sau lấy từ công thức của hiệp hội quốc tế về tính chất của nước và hơi nước [@iapws1992]:

| Nhiệt độ, °C | 20 | 25 | 40 | 60 | 80 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| Áp suất hơi $p$, Pa | 2339 | 3170 | 7385 | 19 947 | 47 416 | 101 418 |
| $1000\,\mathrm{K}/T$ | 3,4112 | 3,3540 | 3,1934 | 3,0017 | 2,8317 | 2,6799 |
| $\ln (p/\mathrm{Pa})$ | 7,7575 | 8,0615 | 8,9072 | 9,9008 | 10,7667 | 11,5270 |

Từ 20 đến 100 °C, áp suất tăng 43 lần. Tập P3 suy ra định luật cho nó, còn ở đây ta cứ tin đã. Nó là định luật thứ ba trong ba định luật của ta:

$$ \ln p = \text{hằng số} - \frac{\Delta_\mathrm{vap}H}{R}\,\frac{1}{T}. $$ {#eq:lgs-vapour}

Ở đây $\Delta_\mathrm{vap}H$ là nhiệt mà bạn phải đưa vào để biến một mol chất lỏng thành hơi. Vậy một bảng áp suất có chứa một năng lượng, và năng lượng ấy ẩn trong một độ dốc.

::: example ex:lgs-vapour (Năng lượng cho một mol hơi nước)
*Bảng nói gì về năng lượng cần để giải phóng một mol phân tử nước?*

Hãy vẽ hàng cuối theo hàng ngay trên nó (@fig:lgs-vapour-line). Sáu điểm trông như nằm trên một đường thẳng. Trước hết lấy độ dốc từ hai đầu:
$$ \frac{\qty{11.5270}{} - \qty{7.7575}{}}{(\qty{2.6799}{} - \qty{3.4112}{}) \times 10^{-3}\,\mathrm{1/K}} = \qty{-5155}{K}. $$

Đường thẳng tốt nhất qua cả sáu điểm có độ dốc $-5160$ K. Nó phải bằng $-\Delta_\mathrm{vap}H/R$. Vậy
$$ \Delta_\mathrm{vap}H = \qty{5160}{K} \times \const[5]{R} = \qty{42.9}{kJ/mol}. $$

Một mol là 18 g, khoảng một thìa canh nước. Ta tìm ra năng lượng này bằng một nhiệt kế và một áp kế, và không ai đo lượng nhiệt nào cả.
:::

::: figure fig:lgs-vapour-line {fig=f1-02-vapour-line width=1}
Logarit của áp suất hơi của nước theo $1/T$, ở sáu nhiệt độ của bảng [@iapws1992]. Phía ấm nằm bên trái. Độ dốc của đường thẳng cho nhiệt hoá hơi.
:::

Đường ấy có thẳng không? Trông thì thẳng. Nhưng hãy xem còn lại gì khi bạn lấy các điểm trừ đi đường thẳng (@fig:lgs-vapour-residuals). Những phần còn lại ấy gọi là *phần dư*:

$$ -\qty{0.013}{}, \quad -\qty{0.004}{}, \quad +\qty{0.012}{}, \quad +\qty{0.017}{}, \quad +\qty{0.006}{}, \quad -\qty{0.017}{}. $$

Chúng nhỏ. Phần dư 0,017 ở $\ln p$ là 1,7 % của áp suất. Nhưng chúng có quy luật. Chúng âm ở hai đầu và dương ở giữa. Sai số đo thì nhảy lên nhảy xuống không theo ý đồ nào. Còn một hình vòm là một lời nhắn. Nó nói rằng các điểm nằm trên một đường hơi cong.

::: figure fig:lgs-vapour-residuals {fig=f1-02-vapour-residuals width=1}
Phần còn lại của sáu điểm khi trừ đi đường thẳng. Thang đo mịn hơn một trăm lần so với hình trước. Các phần dư làm thành hình vòm, nên định luật không hẳn là một đường thẳng.
:::

Chỗ cong ấy có nghĩa gì? Hãy lấy độ dốc chỉ từ hai điểm cạnh nhau. Giữa 20 và 25 °C được 44,2 kJ/mol, còn giữa 80 và 100 °C được 41,7 kJ/mol. Năng lượng này không phải là một con số cố định. Nó nhỏ dần khi nước ấm lên, còn @eq:lgs-vapour thì coi nó là cố định. Với phần lớn mục đích, một đường thẳng đúng đến 2 % là đủ tốt. Nhưng phải biết có chỗ cong ở đó thì bạn mới nói được như vậy.

Vậy công việc có ba bước, luôn theo thứ tự này. Chọn tờ giấy. Kẻ đường thẳng. Rồi xem phần dư.

::: check chk:straight-lines-from-curves
1. Mỗi hàm sau là đường thẳng trên những trục nào? (a) $y = 3x^2$, (b) $y = 5 \times 2^x$, (c) $y = 7x + 2$.
2. Trên đồ thị nửa logarit, một đường thẳng đi từ 80 mg xuống 10 mg trong 12 giờ. Chu kì bán huỷ là bao nhiêu?
3. Cả hai trục của một đồ thị là trục logarit. Một đường thẳng lên ba bước mười trong khi sang phải hai bước. Đó là số mũ nào?
4. Số đọc cuối cùng của một sự phân rã là không. Có người vẽ nó lên mép dưới của tờ giấy nửa logarit. Sai ở chỗ nào?
5. Hai bộ phần dư lớn ngang nhau. Từ trái sang phải, một bộ có các dấu $+--+-+$, bộ kia có $--+++-$. Bộ nào nói rằng định luật có thể sai?
:::

Bây giờ bạn đã có cách kiểm tra một sự phân rã. Nhưng sáu điểm trong bảng của ta gọn gàng, vì chúng do ta tính ra. Mùa đông năm 1900, một tạp chí in tám điểm mà không ai làm cho gọn. Một nhà vật lí ở Montreal đã cho một luồng không khí dừng lại, rồi suốt sáu phút ông nhìn kim của một dụng cụ. Tám con số của ông nói lên điều gì?
