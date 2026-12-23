---
title: Tiếp tuyến thế chỗ
source: content/F1-mathematics-for-chemists/12-approximation/01-the-tangent-stands-in.md
source_hash: 2c5e537a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn lại hai người với nguồn polonium, và cho họ 200 ngày thay vì 30. @fig:apx-polonium cho thấy hai đường của họ tách nhau ra sao. Đường thẳng và hàm mũ cùng rời đỉnh theo một hướng. Rồi hàm mũ cong dần ra, vì số polonium còn có thể phân rã ngày một ít đi. Đường thẳng không biết điều đó. Ngày nào nó cũng bớt đi nửa phần trăm của lượng *ban đầu*.

::: figure fig:apx-polonium {fig=f1-12-polonium width=1}
Vẫn hai đường ấy, trong 300 ngày. Ô xám là phần của @fig:apx-first-month. Đường thẳng về không sau 200 ngày, rồi xuống dưới không, điều mà không lượng chất nào làm được.
:::

Đường thẳng ấy từ đâu ra? Chu kì bán rã của polonium-210 là 138,376 ngày [@lnhb], nên
$$ k = \frac{\ln 2}{\qty{138.376}{d}} = \qty{0.0050091}{1/d}. $$
Phần còn lại là $\mathrm{e}^{-kt}$. Tại $t = 0$, độ cao của nó là 1 và độ dốc là $-k$. Đường $1 - kt$ có cùng độ cao và cùng độ dốc ở đó. Nó là tiếp tuyến của đường cong tại lúc đầu.

## Một đường thẳng thay cho đường cong {#sec:apx-tangent}

Ở @sec:slo-zoom bạn đã nhìn một đường cong qua kính lúp, và nó thành ra thẳng. Bây giờ hãy lật ngược điều đó lại. Nếu ở gần một điểm, đường cong gần như trùng với tiếp tuyến của nó, thì ở đó bạn có thể *tính* bằng tiếp tuyến. Với một đường thẳng, bạn cần hai con số, độ cao và độ dốc. Mọi giá trị khác chỉ còn là một phép nhân và một phép cộng.

::: definition def:apx-linear (Phép gần đúng tuyến tính) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho một đại lượng $f$ phụ thuộc vào $x$, có đạo hàm tại điểm $x_0$. Với một bước nhỏ $\Delta x$ tính từ điểm ấy, **phép gần đúng tuyến tính** là
$$ f(x_0 + \Delta x) \approx f(x_0) + \frac{\mathrm{d}f}{\mathrm{d}x}\,\Delta x, $$ {#eq:apx-tangent}
với đạo hàm lấy tại $x_0$. Nó đặt tiếp tuyến tại $x_0$ vào chỗ của đường cong.
:::

Với $f = \mathrm{e}^{-kt}$ và điểm $t = 0$, ta được $\mathrm{e}^{-kt} \approx 1 - kt$. Dấu lượn sóng $\approx$ đọc là "xấp xỉ". Đó là một dấu trung thực, nhưng nó không nói xấp xỉ đến mức nào. Hãy thay vài số ngày vào:

| Số ngày $t$ | $kt$ | Đường thẳng $1 - kt$ | Đường cong $\mathrm{e}^{-kt}$ | Độ lệch |
| --- | --- | --- | --- | --- |
| 10 | 0,050 | 0,9499 | 0,9511 | 0,0012 |
| 20 | 0,100 | 0,8998 | 0,9047 | 0,0049 |
| 40 | 0,200 | 0,7996 | 0,8184 | 0,0188 |
| 80 | 0,401 | 0,5993 | 0,6698 | 0,0706 |
| 160 | 0,801 | 0,1985 | 0,4487 | 0,2501 |

Hãy nhìn cột cuối. Thời gian ở mỗi hàng gấp đôi hàng trên. Độ lệch có gấp đôi không? Không. Nó gần như gấp bốn, ít nhất là ở mấy hàng đầu. Thời gian gấp hai, độ lệch gấp bốn: một *bình phương* lớn lên như vậy.

@fig:apx-three-views đặt nguồn polonium bên cạnh hai công thức.

::: figure fig:apx-three-views {fig=f1-12-tangent-three-views width=1}
Một nguồn có 100 nguyên tử, thay cho vô số nguyên tử của nguồn thật. Sau 100 ngày còn khoảng 61. Đường thẳng nói 50, vì ngày cuối nó cũng lấy đi nhiều nguyên tử như ngày đầu. Nguyên tử nào phân rã là chuyện ngẫu nhiên.
:::

## Độ lệch lớn chừng nào? {#sec:apx-gap}

Muốn thấy độ lệch, bạn phải có đường cong chính xác. Nhưng dùng đường thẳng chính là để khỏi cần đến nó. Vậy ta muốn có một *giới hạn*: một con số đơn giản mà độ lệch không thể vượt qua. Nó đến từ một ý duy nhất. Khi hai đại lượng xuất phát cùng một chỗ và một bên lúc nào cũng tăng nhanh hơn, thì bên ấy luôn ở phía trên.

::: derivation der:apx-tangent (Độ lệch giữa $\mathrm{e}^{-kt}$ và tiếp tuyến của nó)
Viết $u = kt$, một con số thuần tuý lớn hơn không, và gọi độ lệch là $D$:
<!-- chb:allow U003 D is the gap here, a pure number, and not a length -->
$$ D = \mathrm{e}^{-u} - (1 - u). $$
Tại $u = 0$, nó bằng $1 - 1 = 0$. Độ dốc của nó là
$$ \frac{\mathrm{d}D}{\mathrm{d}u} = 1 - \mathrm{e}^{-u}. $$
*Bước thứ nhất.* Với $u > 0$, hàm mũ nhỏ hơn 1, nên độ dốc này lớn hơn không. Độ lệch bắt đầu từ không và tăng lên, nên $D > 0$. Nói cách khác, đường cong nằm trên tiếp tuyến của nó:
$$ \mathrm{e}^{-u} > 1 - u. $$
*Bước thứ hai.* Chuyển vế dòng ấy, ta được $1 - \mathrm{e}^{-u} < u$. Vế trái là độ dốc của độ lệch. Vậy độ lệch tăng chậm hơn mọi đại lượng có độ dốc $u$. Đại lượng $u^2/2$ có độ dốc ấy, và nó cũng bắt đầu từ không. Vậy $D$ luôn nằm dưới nó. Gộp cả hai:
$$ 0 \;<\; \mathrm{e}^{-kt} - (1 - kt) \;<\; \frac{(kt)^2}{2} \qquad \text{với } kt > 0. $$ {#eq:apx-gap}
:::

::: lean der:apx-tangent
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra cả hai phía của @eq:apx-gap với mọi $kt$ lớn hơn không. Chứng minh nói về hàm mũ. Một chất có thật có phân rã theo hàm mũ hay không là câu hỏi dành cho thí nghiệm.
:::

Dòng này nói hai điều. Nó cho biết bạn sai về phía nào: đường thẳng luôn quá thấp. Và nó cho biết sai nhiều nhất bao nhiêu: một nửa bình phương của $kt$. Bạn tính được số này mà không cần đến hàm mũ nào. Với 20 ngày, nó là $0{,}1002^2/2 = 0{,}0050$, còn bảng ghi 0,0049. @fig:apx-gap vẽ độ lệch cùng giới hạn của nó.

::: figure fig:apx-gap {fig=f1-12-gap width=1 interactive=tangent-gap}
(a) Độ lệch ở 40 và ở 80 ngày, vẽ thành một thanh đứng giữa đường thẳng và đường cong. (b) Riêng các thanh ấy, phóng to, cứ mười ngày một thanh. Đường nét đứt là giới hạn $(kt)^2/2$.
:::

Vì sao lại là bình phương? Một thừa số $kt$ có mặt vì độ dốc của đường thẳng đã cũ. Sau thời gian $t$, độ dốc thật đã thay đổi chừng $k \cdot kt$. Thừa số kia có mặt vì độ dốc sai ấy đã tác động suốt thời gian $t$. Còn một nửa là do độ dốc không sai ngay từ đầu: nó sai đi từng chút một, nên tính trung bình trên cả chặng đường, nó chỉ sai bằng một nửa lúc cuối.

Đây không phải chuyện riêng của polonium. Ở gần một điểm, *mọi* đường cong trơn tru đều rời tiếp tuyến của nó theo bình phương, và con số đứng trước là một nửa độ dốc của độ dốc, tức là độ cong ở @sec:slo-bend. Tập math3:N1 có chứng minh. Trên giấy có hai trục logarit, bình phương là một đường thẳng cứ sang phải một nấc thì lên hai nấc, như trong @fig:apx-gap-loglog.

::: figure fig:apx-gap-loglog {fig=f1-12-gap-loglog width=0.85}
Độ lệch trên hai trục logarit. Số ngày ít hơn mười lần thì độ lệch nhỏ hơn một trăm lần. Ở gần 100 ngày, đường cong bắt đầu tụt xuống dưới giới hạn của nó.
:::

Hãy đọc hình từ phải sang trái, và nó cho bạn biết vì sao tiếp tuyến có ích đến thế. Lấy bước nhỏ đi mười lần. Độ biến thiên mà bạn muốn tính nhỏ đi mười lần, còn sai số thì nhỏ đi một trăm lần.

## Đường thẳng dùng được trong bao lâu? {#sec:apx-how-long}

Câu hỏi này không có câu trả lời, chừng nào chưa ai nói "dùng được" nghĩa là gì. Vậy hãy nói điều đó trước. Ta coi đường thẳng là đủ tốt chừng nào nó sai dưới 1 phần trăm của giá trị đúng.

::: example ex:apx-polonium (Một phần trăm với nguồn polonium)
*Ước lượng từ giới hạn.* Độ lệch nhiều nhất là $u^2/2$, với $u = kt$. Giá trị thì không xa 1. Vậy ta đòi $u^2/2 = 0{,}01$. Từ đó $u = \sqrt{0{,}02} = 0{,}141$.

*Kiểm tra.* Tại $u = 0{,}141$, đường thẳng cho 0,8590 và hàm mũ cho 0,8685. Độ lệch là 0,0095, bằng 1,09 phần trăm của 0,8685. Hơi quá một chút, vì giá trị lúc ấy đã tụt xuống dưới 1. Tại 0,135, đường thẳng cho 0,8650 và hàm mũ cho 0,8737. Độ lệch là 0,0087, bằng 1,00 phần trăm. Vậy mức cuối cùng là $kt = 0{,}135$.

*Số ngày.* $t = 0{,}135/(\qty{0.0050091}{1/d}) = \qty{27}{d}$. Đường thẳng dùng được trong bốn tuần. Sau 30 ngày nó sai 1,2 phần trăm, sau 60 ngày 5,5 phần trăm, và sau 100 ngày 18 phần trăm.
:::

Mức cuối ấy là một giá trị của $kt$ chứ không phải một khoảng thời gian. Với technetium-99m, có $k = 0{,}1154$ mỗi giờ, cùng số 0,135 ấy ứng với 70 phút. Với 5730 năm của carbon-14, nó là hơn một nghìn năm. "Nhỏ" bao giờ cũng là nhỏ so với một cái gì, và ở đây cái ấy là $1/k$, thời gian sống trung bình của @def:are-mean-life. Đường $1 - kt$ về đúng số không sau một thời gian sống trung bình.

Cũng hãy để ý mấy chữ "phần trăm của giá trị đúng". Ở 200 ngày, độ lệch là 0,37 của lượng ban đầu. Nhưng nó là *toàn bộ* phần còn lại, vì đường thẳng nói là không còn gì. Cùng một độ lệch có thể là phần nhỏ của con số này và phần lớn của con số khác.

## Một bảng nhỏ các đường thay thế {#sec:apx-small-table}

Bạn sẽ còn gặp đi gặp lại vài đường cong quen thuộc. Với mỗi đường, nên thuộc lòng tiếp tuyến tại một điểm dễ tính. @fig:apx-tangent-table có năm đường. Bạn chỉ cần độ cao tại điểm ấy và độ dốc lấy từ @sec:the-rules.

::: figure fig:apx-tangent-table {fig=f1-12-tangent-table width=1}
Năm đường cong và tiếp tuyến của chúng tại $x = 0$, kèm các giá trị tại $x = 0{,}10$. Trong hàng của sin, góc tính bằng radian, nên 0,10 là góc 5,7°.
:::

Hãy xem hàng thứ ba. Độ cao của $\sqrt{1+x}$ tại $x = 0$ là 1. Căn là luỹ thừa một phần hai, nên độ dốc là $\tfrac{1}{2}(1+x)^{-1/2}$, và tại không thì bằng $\tfrac{1}{2}$. Công thức thay thế là $1 + x/2$. Vậy căn của 1,10 vào khoảng 1,05, còn máy tính bỏ túi nói 1,0488.

Với mỗi đường, bạn được đi xa đến đâu? @fig:apx-range-strips trả lời cho mức 1 phần trăm của giá trị. Các dải dài ngắn rất khác nhau. Với căn, $x$ được thay đổi đến một phần tư và hơn nữa. Với logarit thì chỉ đến 0,02. Có phải nó cong mạnh đến thế không? Không, nó chỉ cong bằng $\mathrm{e}^x$. Lí do nằm ở chính giá trị. Ở gần $x = 0$, hàm mũ vào khoảng 1, còn $\ln(1+x)$ vào khoảng $x$, một con số nhỏ. Độ lệch $x^2/2$ là một phần rất bé của 1. Nó là một phần lớn hơn nhiều của $x$, cụ thể là $x/2$.

::: figure fig:apx-range-strips {fig=f1-12-range-strips width=0.95}
Đi cách $x = 0$ bao xa thì tiếp tuyến vẫn còn trong vòng 1 phần trăm của giá trị đúng.
:::

::: example ex:apx-percent (Các phần trăm nhỏ cộng với nhau)
Bạn pha loãng một dung dịch. Pipet cho dư 0,6 phần trăm, còn bình định mức thì đổ thiếu 0,3 phần trăm. Nồng độ mới là $c\,V_1/V_2$, nên nó thay đổi theo thừa số
$$ \frac{1 + \qty{0.006}{}}{1 - \qty{0.003}{}} \approx (1 + \qty{0.006}{})(1 + \qty{0.003}{}) \approx 1 + \qty{0.006}{} + \qty{0.003}{} = \qty{1.009}{}. $$
Nó cao hơn 0,9 phần trăm. Thừa số chính xác là 1,00903. Bước thứ nhất dùng hàng $1/(1+x)$ của bảng với $x = -0{,}003$. Bước thứ hai bỏ tích $0{,}006 \times 0{,}003 = 0{,}000018$, cái góc nhỏ trong @fig:slo-square-strips. Chừng nào các phần trăm còn nhỏ, bạn cứ cộng nhẩm chúng.

*pH.* Một máy đo chỉ cao hơn 0,01. Với nồng độ $h$ của ion oxonium thì điều đó nghĩa là gì? pH là $-\ln h/\ln 10$. Khi $h$ thay đổi một phần $x$, pH thay đổi $-\ln(1+x)/2{,}303 \approx -x/2{,}303$. Vậy $x \approx -0{,}01 \times 2{,}303 = -0{,}023$. pH lệch 0,01 thì $h$ lệch 2,3 phần trăm, và bạn có thể nhớ điều này suốt đời.
:::

## Khi nào thì hết? {#sec:apx-gone}

Bạn còn nợ chủ cái hộp một câu trả lời. Đường thẳng nói 200 ngày, và điều đó sai. Hàm mũ nói không bao giờ, vì $\mathrm{e}^{-kt}$ không bao giờ bằng không. Có thể như thế được không? Số nguyên tử chỉ có hạn.

Lấy một nguồn có một miligam. Với 210 g/mol, đó là $2{,}87\times10^{18}$ nguyên tử. Cứ một chu kì bán rã thì số ấy còn một nửa, và $2^{61{,}3} = 2{,}9\times10^{18}$. Vậy sau 61 chu kì bán rã, theo dự tính còn khoảng một nguyên tử. Đó là $61{,}3 \times 138{,}4$ ngày, tức là 23 năm. Ngay cả khi ấy, không ai nói được đó là ngày nào. Công thức cho giá trị trung bình của rất nhiều nguyên tử. Khi chỉ còn vài nguyên tử thì ngẫu nhiên quyết định, như trong Chương 11.

Vậy hàm mũ cũng chỉ là một đường thay thế. Nó đặt một đường cong trơn tru vào chỗ của một con số giảm từng bậc một. Với $10^{18}$ nguyên tử, mỗi bậc nhỏ đến mức không thể thấy. Với mười nguyên tử cuối cùng, đường cong cũng chẳng hơn gì thước kẻ ở 200 ngày.

::: check chk:the-tangent-stands-in
1. Technetium-99m có $k = 0{,}1154$ mỗi giờ. Đường $1 - kt$ cho kết quả gì sau 1 giờ và sau 6 giờ? Chu kì bán rã là 6,0 giờ. Trong hai đáp số, bạn sẽ dùng số nào?
2. Với nguồn polonium, độ lệch ở 10 ngày là 0,0012. Hãy ước lượng nhẩm độ lệch ở 30 ngày mà không dùng $\mathrm{e}^x$.
3. Tìm $\sqrt{1{,}06}$ mà không dùng máy tính bỏ túi. Đáp số của bạn quá cao hay quá thấp, và làm sao bạn biết?
4. Một người bạn nói: "Với $\mathrm{e}^x$ và với $\ln(1+x)$, độ lệch đều khoảng $x^2/2$. Vậy hai tiếp tuyến tốt như nhau." Bạn ấy quên điều gì?
:::

Giới hạn đã cho bạn biết đường thẳng quá thấp, và thấp bao nhiêu: ít hơn $(kt)^2/2$ một chút. Một sai số thật lạ. Nếu đã biết dấu của nó và gần như biết cả độ lớn, sao bạn vẫn để nguyên nó? Hãy cộng phần còn thiếu vào.
