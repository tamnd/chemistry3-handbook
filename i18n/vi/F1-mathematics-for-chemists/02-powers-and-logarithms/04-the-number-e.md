---
title: Số e
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/04-the-number-e.md
source_hash: bf179631
translator: agent:vi-2026-12
reviewed_by: ""
---

Radon-222 là một chất khí phóng xạ. Các bảng số liệu hạt nhân cho hai con số về sự phân rã của nó. Con số thứ nhất là chu kì bán rã, 3,8232 ngày [@lnhb]. Con số thứ hai là một hằng số, và nó nói rằng radon mất đi 18,13 % mỗi ngày.

Hãy lấy 1000 nguyên tử radon và đợi một ngày. Bao nhiêu nguyên tử mất đi? Nghe thì là 181. Nhưng nếu đếm, ta được khoảng 166. Chu kì bán rã khớp với số 166. Vậy 18,13 % có sai không?

Nó đúng. Chính hai chữ "mỗi ngày" đã đưa ta vào bẫy. Một chiếc xe rời thành phố với tốc độ 50 kilômét mỗi giờ, rồi cứ chậm dần. Sau một giờ, nó chưa đi được 50 km. Số 50 là một *tốc độ*, và nó chỉ đúng lúc khởi hành. Con số 18,13 % mỗi ngày cũng là một tốc độ. Đó là tỉ lệ của số nguyên tử có mặt *lúc này*, mà trong ngày số ấy cứ ít dần.

## Những bước ngày càng nhỏ {#sec:lgs-steps}

Làm sao tính với một tốc độ thay đổi liên tục? Hãy cắt ngày thành nhiều khúc, và làm như thể tốc độ chỉ thay đổi ở chỗ nối giữa hai khúc.

Trước hết là hai khúc. Trong nửa ngày, tỉ lệ là một nửa của 18,13 %, tức là 9,065 %. Phần còn lại là $1 - 0{,}09065 = 0{,}90935$ số nguyên tử. Nửa ngày sau bắt đầu với ít nguyên tử hơn, và cũng để lại cùng một tỉ lệ:

$$ \qty{0.90935}{} \times \qty{0.90935}{} = \qty{0.8269}{}. $$

Vậy còn 827 nguyên tử. Nếu chỉ có một khúc thì còn 819. Cứ thế làm tiếp, với bốn khúc, với 24 giờ, với một nghìn khúc:

| Số khúc của một ngày | 1 | 2 | 4 | 24 | 1000 |
| --- | --- | --- | --- | --- | --- |
| Còn lại từ 1000 nguyên tử | 818,7 | 826,9 | 830,7 | 833,6 | 834,2 |

Các con số tăng lên, nhưng không tăng mãi. Chúng dừng ở 834,2. Vậy trung bình có 165,8 nguyên tử mất đi, đúng như khi đếm.

Cách cắt này dùng được cho mọi tốc độ là một tỉ lệ cố định của lượng đang có. Tốt nhất là làm một lần cho mãi mãi. Vậy hãy lấy trường hợp đơn giản nhất. Một thứ lớn lên với tốc độ 100 % mỗi ngày, và ta bắt đầu với một phần của nó. @fig:lgs-steps-to-e cho thấy việc cắt khúc làm nên điều gì.

::: derivation der:lgs-e (Lớn lên theo những bước ngày càng nhỏ) {lean="none: thư viện Mathlib có sẵn giới hạn này"}
*Một bước.* Cả ngày giữ tốc độ lúc đầu: 1 thành $1 + 1 = 2$.

*Hai bước.* Mỗi nửa ngày thêm một nửa của lượng đang có. Thừa số là $1 + \frac12$, và nó xuất hiện hai lần: $1{,}5^2 = 2{,}25$.

*Mười hai bước.* Mỗi bước thêm một phần mười hai, làm mười hai lần: $\left(1 + \frac{1}{12}\right)^{12} = 2{,}6130$.

*$n$ bước.* Mỗi bước thêm một phần $n$, làm $n$ lần. Kết quả là
<!-- chb:allow U003, U004 n is a count of steps, a pure number -->
$$ \left(1 + \frac{1}{n}\right)^n. $$

| $n$ | 1 | 2 | 12 | 365 | 1 000 000 |
| --- | --- | --- | --- | --- | --- |
| Kết quả | 2 | 2,25 | 2,6130 | 2,7146 | 2,71828 |

Càng nhiều bước thì kết quả luôn lớn hơn một chút, vì mỗi bước được cộng thêm trên những bước trước. Nhưng phần thêm ngày càng nhỏ. Các con số tiến đến một giới hạn, 2,718281828 và cứ thế tiếp. Chứng minh rằng có giới hạn này nằm ở tập math3:N1. Giới hạn ấy có tên là $\mathrm{e}$.
:::

::: figure fig:lgs-steps-to-e {fig=f1-02-steps-to-e width=1}
Lớn lên với tốc độ 100 % mỗi ngày, khi tốc độ được chỉnh lại một lần, hai lần, bốn lần mỗi ngày, và khi nó được chỉnh không ngừng. Chỉnh càng thường xuyên thì càng đến gần đường cong trơn. Sau một ngày, đường cong ấy ở $\mathrm{e}$.
:::

Vậy $\mathrm{e}$ là cái mà số một trở thành khi nó lớn lên không ngừng với tốc độ 100 % trong một đơn vị thời gian. Bây giờ hãy trở lại với các tốc độ khác. Ở 200 % mỗi ngày, một ngày làm được bằng hai ngày ở 100 %, nên 1 thành $\mathrm{e} \times \mathrm{e} = \mathrm{e}^2$. Ở 40 % trong một ngày, nó thành $\mathrm{e}^{0{,}4}$. Mất đi là lớn lên với dấu trừ. Với tốc độ $k$, sau thời gian $t$,

$$ N = N_0\,\mathrm{e}^{-kt}. $$ {#eq:lgs-decay}

Ở đây $N_0$ là lượng lúc đầu, và $N$ là lượng còn lại. Hãy thử với radon: $k = \qty{0.1813}{1/d}$ và $t = \qty{1}{d}$ cho $\mathrm{e}^{-0{,}1813} = 0{,}8342$. Đó đúng là con số mà dãy trong bảng dừng lại.

::: pitfall pit:lgs-units (Số mũ là một con số thuần tuý)
Một luỹ thừa như $\mathrm{e}^{3\,\mathrm{d}}$ không có nghĩa, nên trong $kt$ các đơn vị phải được giản ước. Nếu $k$ cho theo ngày mà thời gian cho theo giờ, hãy đổi một trong hai trước. Mười hai giờ là 0,5 d, và $kt = 0{,}1813 \times 0{,}5 = 0{,}0907$. Ai thay số 12 vào thì được $\mathrm{e}^{-2{,}18} = 0{,}11$, như thể chín phần mười lượng radon đã mất trước bữa tối. Máy tính bỏ túi không hề phàn nàn.
:::

## Cơ số có độ dốc bằng một {#sec:lgs-slope-one}

Nhưng sao lại lấy một con số lạ như thế làm cơ số? Bạn có thể viết cũng sự phân rã ấy với 10 hay với 2. Hãy nhìn chỗ bắt đầu của các đường cong trong @fig:lgs-slope-one. Đường nào cũng đi qua 1 ở $x = 0$, vì số nào mũ 0 cũng bằng 1. Ở đó chúng dốc bao nhiêu? Hãy lấy một bước nhỏ, $x = 0{,}01$:

$$ 2^{\qty{0.01}{}} = \qty{1.0070}{}, \qquad \mathrm{e}^{\qty{0.01}{}} = \qty{1.0101}{}, \qquad 3^{\qty{0.01}{}} = \qty{1.0110}{}. $$

Với cơ số 2, đường cong lên thêm 0,0070 trong một bước 0,01, nên độ dốc của nó khoảng 0,70. Với cơ số 3, độ dốc khoảng 1,10. Với $\mathrm{e}$ độ dốc bằng 1, và phần lẻ nhỏ kia mất dần khi bước nhỏ đi.

::: figure fig:lgs-slope-one {fig=f1-02-slope-one width=1}
Ba đường cong đi qua cùng một điểm, với tiếp tuyến của chúng ở đó. Cơ số $\mathrm{e}$ là cơ số mà tiếp tuyến lên một đơn vị khi bạn sang phải một đơn vị.
:::

Đó là cái được của cơ số này. Với $x$ nhỏ, bạn có thể viết

$$ \mathrm{e}^x \approx 1 + x, $$ {#eq:lgs-small-x}

và tốc độ hiện ra ngay trong số mũ. Trong $\mathrm{e}^{-0{,}1813\,t/\mathrm{d}}$ bạn *đọc được* rằng sự mất đi bắt đầu với 18,13 % mỗi ngày. Viết với cơ số 10 thì cũng sự phân rã ấy là $10^{-0{,}0787\,t/\mathrm{d}}$. Nó cho cùng những con số, nhưng 7,87 % không phải là tốc độ của cái gì cả. Cơ số $\mathrm{e}$ không giúp tính dễ hơn. Nó giúp đọc dễ hơn.

## Logarit tự nhiên {#sec:lgs-ln}

Mỗi cơ số có câu hỏi riêng. Với cơ số 10, câu hỏi là "số này là mười mũ mấy?". Với cơ số $\mathrm{e}$, câu hỏi là "số này là $\mathrm{e}$ mũ mấy?".

::: definition def:lgs-ln (Logarit tự nhiên) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Logarit tự nhiên** của một số dương $x$ là số mũ biến $\mathrm{e}$ thành $x$. Ta viết nó là $\ln x$:
$$ y = \ln x \qquad\text{nghĩa là}\qquad \mathrm{e}^y = x. $$
:::

Vậy $\ln \mathrm{e} = 1$, $\ln 1 = 0$, và $\ln \mathrm{e}^{-3} = -3$. Bạn không phải học quy tắc mới nào. Ba quy tắc ở @sec:lgs-rules đi ra từ câu "các số mũ cộng với nhau", mà câu ấy đúng với mọi cơ số. Hãy đọc $\ln$ thay cho $\log_{10}$, và chúng lại đúng.

Bạn cũng không phải mua cây thước thứ hai. Hai loại logarit là cùng một cây thước với hai kiểu vạch, như cây thước có inch ở mép này và xentimét ở mép kia (@fig:lgs-two-bases).

::: derivation der:lgs-change-of-base (Từ logarit này sang logarit kia) {lean="none: thư viện Mathlib có sẵn quy tắc này"}
Một bước mười dài bao nhiêu, nếu đo bằng những bước $\mathrm{e}$? Đó là câu hỏi "10 là $\mathrm{e}$ mũ mấy?", và máy tính bỏ túi cho
$$ \ln 10 = \qty{2.302585}{}. $$

Lấy một số dương $x$ bất kì và gọi logarit thập phân của nó là $y$. Khi đó $x = 10^y$. Lấy $\ln$ hai vế, rồi dùng quy tắc cho luỹ thừa, @eq:lgs-power:
$$ \ln x = \ln 10^y = y \ln 10. $$

Đặt $\log_{10} x$ trở lại chỗ của $y$:
$$ \ln x = \qty{2.302585}{}\,\log_{10} x. $$ {#eq:lgs-change}

*Thử lại.* $\ln 100$ phải bằng $2 \times 2{,}3026 = 4{,}605$. Và $\mathrm{e}^{4{,}605}$ là 100, đúng như máy tính bỏ túi cho biết.
:::

::: figure fig:lgs-two-bases {fig=f1-02-two-bases width=1}
Một cây thước với hai hàng vạch. Ở trên là các vị trí của logarit thập phân, ở dưới là của logarit tự nhiên. Một bước ở trên dài bằng 2,303 bước ở dưới.
:::

Bây giờ hai câu đố ở @sec:the-logarithm-of-a-quantity có lời giải. Câu thứ nhất là số 230. Một bước pH 0,01 là $10^{0{,}01}$ lần, và với cơ số $\mathrm{e}$ thì đó là $\mathrm{e}^{0{,}02303}$. Với số mũ nhỏ, @eq:lgs-small-x cho ta $1 + 0{,}0230$. Vậy một bước 0,01 là 2,3 %, và một bước 0,02 là 4,6 %. Thừa số 230 là $\ln 10$, tính bằng phần trăm.

Câu thứ hai là số 5,708 kJ/mol. Trong Tập P2, định luật này được viết với logarit tự nhiên:

$$ \Delta_\mathrm{r}G^\circ = -RT \ln K. $$

Ở đây $R$ là hằng số khí và $T$ là nhiệt độ. Ở 25 °C, tức là 298,15 K, một bước của $\ln K$ ứng với
$$ RT = \const[5]{R} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}. $$
Một bước của $\log_{10} K$ dài gấp 2,3026 lần bước ấy, và $2{,}479 \times 2{,}3026 = 5{,}708$. Vẫn là định luật ấy, đọc ở mép bên kia của cây thước.

## Chu kì bán rã {#sec:lgs-half-life}

Bạn có thể nhìn thấy sự phân rã mà không cần công thức nào. Trong @fig:lgs-half-lives có 32 chấm. Sau một chu kì bán rã còn 16, sau hai chu kì còn 8, rồi 4, 2 và 1. Lần nào cũng mất đi một nửa của số *đang có*.

::: figure fig:lgs-half-lives {fig=f1-02-half-lives width=1}
Ba mươi hai nguyên tử và năm chu kì bán rã. Hình này gọn gàng hơn thiên nhiên. Với ít nguyên tử thật như vậy, số đếm được sẽ không đều, và chỉ khi có một đám đông khổng lồ thì một nửa mới đúng là một nửa.
:::

Sau $n$ chu kì bán rã, tỉ lệ còn lại là $\left(\frac12\right)^n$. Đó là cách để nghĩ, còn $\mathrm{e}^{-kt}$ là cách để tính. Hai cách phải cho cùng một đường cong.

::: derivation der:lgs-half-life (Từ hằng số đến chu kì bán rã) {lean="none: mệnh đề cho sự phân rã là der:fas-half-life trong Tập P2"}
Sau một chu kì bán rã $t_{1/2}$ thì còn lại một nửa. Hãy thay điều đó vào @eq:lgs-decay:
$$ \frac12 = \mathrm{e}^{-k t_{1/2}}. $$

Thời gian nằm trên số mũ. Lấy $\ln$ hai vế để đưa nó xuống. Ở vế trái, $\ln\frac12 = -\ln 2$, vì lấy nghịch đảo của một số thì logarit của nó đổi dấu. Ở vế phải, logarit gỡ luỹ thừa ra:
$$ -\ln 2 = -k t_{1/2}. $$

Vậy
$$ t_{1/2} = \frac{\ln 2}{k} = \frac{\qty{0.6931}{}}{k}. $$ {#eq:lgs-half-life}

Trong kết quả không có lượng ban đầu $N_0$. Dù nhiều hay ít, một nửa mất đi sau cùng một khoảng thời gian.
:::

Nhờ công thức này bạn kiểm tra được bảng số liệu ở đầu mục. Với radon, $k = 0{,}6931/(\qty{3.8232}{d}) = \qty{0.1813}{1/d}$. Hai con số trong bảng nói cùng một điều.

::: example ex:lgs-radon (Radon còn được bao lâu?)
Một bầu thuỷ tinh kín chứa radon-222. *Sau 10 ngày còn lại bao nhiêu phần?* Với $k = \qty{0.1813}{1/d}$, tích $kt = 1{,}813$, và
$$ \frac{N}{N_0} = \mathrm{e}^{-\qty{1.813}{}} = \qty{0.163}{}. $$
Vậy còn 16,3 %. Hãy đếm chu kì bán rã để xem có thể đúng không: 10 ngày là $10/3{,}8232 = 2{,}6$ chu kì. Sau hai chu kì còn một phần tư, và sau ba chu kì còn một phần tám, tức là 12,5 %. Kết quả nằm ở giữa.

<!-- chb:allow U003 n is a count of half-lives, a pure number -->
*Khi nào còn lại một phần nghìn?* Ta cần $\left(\frac12\right)^n = \frac{1}{1000}$. Lấy logarit thập phân hai vế: $-0{,}3010\,n = -3$, nên $n = 9{,}97$ chu kì bán rã. Tức là $9{,}97 \times \qty{3.8232}{d} = \qty{38.1}{d}$. Điều này đáng nhớ cho mọi sự phân rã: sau mười chu kì bán rã còn lại khoảng một phần nghìn, vì $2^{10} = 1024$.
:::

@fig:lgs-same-curve là một sự phân rã viết theo ba cách. Chất ấy mất chín phần mười sau 10 giờ. Theo số mười, nó là $10^{-t/10\,\mathrm{h}}$. Theo chu kì bán rã, nó là $\left(\frac12\right)^{t/3{,}01\,\mathrm{h}}$, vì $0{,}301 \times 10 = 3{,}01$. Khi để lộ tốc độ, nó là $\mathrm{e}^{-0{,}2303\,t/\mathrm{h}}$. Cả ba vẽ ra cùng một đường.

::: figure fig:lgs-same-curve {fig=f1-02-same-curve width=1}
Một đường cong và ba cách viết. Mỗi cơ số có dấu riêng trên đường cong: thời gian để còn một nửa, để còn một phần $\mathrm{e}$, và để còn một phần mười.
:::

::: check chk:the-number-e
1. Không dùng máy tính bỏ túi: $\ln \mathrm{e}^5$, $\ln 1$, $\ln \frac{1}{\mathrm{e}}$.
2. Logarit thập phân của một số là 4. Logarit tự nhiên của nó là bao nhiêu?
3. Một chất tan phân huỷ với $k = \qty{0.0231}{1/min}$. Chu kì bán huỷ của nó là bao nhiêu? Sau một giờ còn lại bao nhiêu phần?
4. Tế bào trong một môi trường nuôi cấy lớn lên không ngừng với tốc độ 40 % mỗi giờ. Sau một giờ chúng đã tăng thêm bao nhiêu phần trăm?
5. Có người nói: "Chu kì bán rã là 4 ngày, vậy sau 8 ngày thì hết sạch." Sau 8 ngày còn lại bao nhiêu, và người ấy đã làm gì thay vì chia đôi?
:::

Bây giờ bạn đã có một công thức cho sự phân rã. Nhưng một công thức là một lời khẳng định. Phòng thí nghiệm đưa cho bạn tám điểm trên một tờ giấy, và chúng đi xuống, lúc đầu nhanh rồi chậm dần. Nhiều đường cong cũng như vậy. Làm sao thấy được đó có phải là *đường này* không?
