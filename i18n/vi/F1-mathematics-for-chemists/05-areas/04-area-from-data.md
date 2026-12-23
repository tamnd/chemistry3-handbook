---
title: Diện tích từ số liệu
source: content/F1-mathematics-for-chemists/05-areas/04-area-from-data.md
source_hash: 92feadb7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một hỗn hợp, mỗi chất có bao nhiêu? Một thiết bị trả lời câu hỏi này là máy sắc kí khí. Một dòng khí mang hỗn hợp đi qua một ống dài và mảnh, gọi là *cột*. Có những phân tử nán lại ở thành cột lâu hơn những phân tử khác, nên các chất tách xa nhau ra và lần lượt rời khỏi ống. Ở cuối cột, một máy dò cho điện áp chừng nào còn có chất đi ra. @fig:are-chromatogram là hình mà nó vẽ.

::: figure fig:are-chromatogram {fig=f1-05-chromatogram width=1}
Trên: hai chất trên đường đi qua cột. Chất A nhanh hơn và đến trước. Dưới: tín hiệu của máy dò. A cho một đỉnh cao và hẹp, còn B cho một đỉnh thấp bằng một nửa và rộng hơn. Các con số là tự đặt ra.
:::

Đây là câu hỏi từ đầu chương. Đỉnh nào ứng với nhiều chất hơn?

Ở mỗi thời điểm, độ cao của tín hiệu cho biết chất đang đi ra nhanh bao nhiêu. Vậy một dải, độ cao nhân với một giây, ứng với lượng chất đi ra trong giây ấy. Tất cả những gì đã đi ra là diện tích. Ở đây ta giả sử máy dò trả lời hai chất như nhau. Máy dò thật nhiều khi không như thế, và khi đó mỗi chất cần một hệ số riêng, đo bằng một mẫu đã biết lượng.

Máy dò không cho ra công thức nào. Nó cho một danh sách các số đo, và diện tích phải lấy từ danh sách ấy.

## Nóc nghiêng {#sec:are-slanted-tops}

Ở @sec:strips, mỗi dải có nóc bằng, và ta cần rất nhiều dải. Nhưng giữa hai số đo, hầu như không đường cong nào nằm ngang rồi nhảy lên. Một đoạn thẳng nối số đo này với số đo sau là lần đoán tốt hơn. Dải trở thành một *hình thang*, tức là hình có nóc nghiêng, như ở giữa của @fig:are-trapezoid.

::: figure fig:are-trapezoid {fig=f1-05-trapezoid width=1}
Diện tích dưới $1/x$ từ 1 đến 3 là $\ln 3$, tức là 1,099. Ba kiểu nóc cho cùng một dải cho ra ba con số. Phần màu nâu là chỗ mà dải có thừa.
:::

Diện tích của hình thang là bề rộng nhân với trung bình của hai độ cao ở hai bên. Hãy đặt nhiều hình thang cạnh nhau, cái nào cũng rộng $\Delta x$, với các số đo $f_0, f_1, \dots, f_n$. Mỗi số đo ở bên trong hàng là cạnh chung của hai dải và góp cho mỗi dải một nửa, nên nó được tính một lần. Số đo đầu và số đo cuối chỉ tính một nửa:

$$ A \approx \Delta x\left(\frac{f_0}{2} + f_1 + f_2 + \dots + f_{n-1} + \frac{f_n}{2}\right). $$ {#eq:are-trapezoid}

Bạn đã dùng quy tắc này rồi. Trung bình của tổng dưới và tổng trên cũng chính là nó, và 5250 J của nước đá là tổng của 25 hình thang.

Nếu các số đo không cách đều nhau, hãy lấy mỗi dải với bề rộng của riêng nó. Quy tắc vẫn dùng được như cũ.

## Lệch bao xa? {#sec:are-how-far-off}

Ta cần một trường hợp đã biết đáp án. Khí của @ex:are-work cho 1718,3 J. Với một hình thang từ 10 L đến 20 L, bạn được 1859,2 J; với hai hình thang, 1755,9 J; với bốn hình thang, 1727,9 J. Các sai số là 140,9; 37,6 và 9,6 J. Hãy nhìn hai số cuối. Số dải gấp đôi, và sai số còn lại một phần tư.

::: derivation der:are-trapezoid (Nửa bề rộng, một phần tư sai số)
1. Trong một dải mỏng, một đường cong trơn trông như một đường thẳng cộng thêm một độ cong nhỏ, $c\,x^2$. Phần thẳng không sinh sai số, vì nóc của hình thang cũng là một đường thẳng. Vậy hãy xét $c\,x^2$ từ 0 đến $\Delta x$.
2. Hai độ cao là 0 và $c\,\Delta x^2$. Hình thang có diện tích $c\,\Delta x^3/2$.
3. Diện tích thật là $c\,\Delta x^3/3$, theo @eq:are-power. Vậy dải thừa ra $c\,\Delta x^3/6$.
4. Hãy cho các dải hẹp lại một nửa. Sai số của một dải xuống còn một phần tám. Nhưng bây giờ có gấp đôi số dải, nên tất cả gộp lại còn giữ $2 \times 1/8 = 1/4$ của sai số (@fig:are-strip-error).

Ta còn nói được sai số lớn bao nhiêu. Trong dải này, độ dốc tăng từ 0 đến $2c\,\Delta x$. Vậy sai số $c\,\Delta x^3/6$ bằng $\Delta x^2/12$ nhân với mức tăng của độ dốc. Hãy cộng mọi dải từ $a$ đến $b$. Các mức tăng cộng lại thành toàn bộ độ biến thiên của độ dốc:
$$ \text{sai số} \approx \frac{\Delta x^2}{12}\,\bigl(f'(b) - f'(a)\bigr). $$ {#eq:are-rule-error}
Ở đây $f'$ là độ dốc của đường cong.
:::

::: figure fig:are-strip-error {fig=f1-05-strip-error width=1}
Một dải dưới chỗ cong $c\,x^2$. Phần màu đỏ là phần thừa. Với một dải, nó bằng 1/6 của hình chữ nhật bao quanh dải, và với hai dải thì bằng 1/24.
:::

Hãy thử với chất khí và hai dải. Độ dốc của $nRT/V$ là $-nRT/V^2$. Tính bằng jun trên lít, rồi trên lít một lần nữa, nó là −24,79 ở 10 L và −6,20 ở 20 L. Độ dốc tăng thêm 18,59. Nhân với $5^2/12$ thì được 38,7 J, mà ta đã thấy 37,6 J.

Công thức còn nói nhiều hơn. Nó có dấu. Một đường cong cong lên (@sec:slo-bend), như một sợi xích treo, cho tổng quá lớn, vì nóc nghiêng nào cũng nằm trên nó. Một đường cong cong xuống, tức là phồng lên trên như đường của nước đá, cho tổng quá nhỏ.

## Dùng sai số chống lại sai số {#sec:are-simpson}

Nếu bạn biết một sai số nhỏ đi như thế nào, bạn có thể bỏ nó đi. Mẹo này còn đáng giá hơn cả quy tắc mà nó sinh ra.

::: derivation der:are-simpson (Từ hai tổng xấu đến một tổng tốt)
1. Gọi $S$ là tổng với các dải rộng $\Delta x$, và $\varepsilon$ (epsilon) là sai số của nó. Diện tích thật là $A$, nên $S = A + \varepsilon$.
2. Hãy bỏ đi cứ hai số đo một số. Các dải rộng gấp đôi, và sai số lớn gấp bốn: $S' = A + 4\varepsilon$.
3. Trừ đi: $S' - S = 3\varepsilon$. Vậy bạn nhìn thấy sai số, dù bạn không biết $A$.
4. Bỏ nó đi:
$$ A \approx S - \frac{S' - S}{3}. $$ {#eq:are-better}
5. Hãy làm cho hai dải, với các số đo $f_0$, $f_1$ và $f_2$. Khi đó $S = \Delta x\,(f_0/2 + f_1 + f_2/2)$ và $S' = \Delta x\,(f_0 + f_2)$. Gộp lại:
$$ A \approx \frac{\Delta x}{3}\,\bigl(f_0 + 4f_1 + f_2\bigr). $$ {#eq:are-simpson}
:::

Đây là [quy tắc Simpson]{.idx}. Nó cũng là diện tích dưới parabol đi qua ba số đo, như ở bên phải của @fig:are-trapezoid. Với chất khí, các tổng có một dải và hai dải cho 1755,9 J trừ đi một phần ba của 103,3 J, tức là 1721,5 J. Ba số đo, và sai số là 0,2 phần trăm. Đây là các con số cho cả ba kiểu nóc. Giá trị thật là 1718,3 J.

| Số dải | nóc bằng (thấp) | nóc nghiêng | parabol |
|---:|---:|---:|---:|
| 1 | 1239 J | 1859,2 J | |
| 2 | 1446 J | 1755,9 J | 1721,5 J |
| 4 | 1573 J | 1727,9 J | 1718,5 J |
| 10 | 1658 J | 1719,8 J | 1718,3 J |

@fig:are-error-of-the-rule vẽ các sai số trên hai trục logarit. Trên những trục như thế, một luỹ thừa là một đường thẳng, và độ dốc của đường thẳng là số mũ.

::: figure fig:are-error-of-the-rule {fig=f1-05-error-of-the-rule width=0.8}
Các sai số cho chất khí. Số dải gấp đôi thì sai số còn lại một nửa với nóc bằng, một phần tư với nóc nghiêng, và khoảng một phần mười sáu với parabol.
:::

Có phải lúc nào cũng nên lấy parabol không? Với một công thức trơn thì có. Với số đo của một thiết bị thì hãy nhìn trước đã. Số đo nào cũng tản mát một chút, và một parabol qua ba điểm đi theo sự tản mát ấy cũng trung thành như đi theo đường cong. Ở chỗ đường cong có góc gãy hay bước nhảy thì không parabol nào khớp. Với đa số danh sách từ phòng thí nghiệm, nóc nghiêng cùng đủ nhiều số đo là công cụ đúng, và giới hạn là do sự tản mát của các số đo đặt ra.

::: pitfall pit:are-fence (Số đo nhiều hơn số dải một cái)
Năm dải có sáu số đo. Nếu bạn cộng mọi số đo rồi nhân với bề rộng, bạn đã tính thừa nửa dải ở mỗi đầu. Quy tắc @eq:are-trapezoid lo việc ấy bằng hai cái một nửa của nó.
:::

## Diện tích của một đỉnh {#sec:are-peak}

::: definition def:are-peak-area (Diện tích đỉnh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Diện tích đỉnh** là diện tích nằm giữa tín hiệu và đường mà tín hiệu sẽ đi nếu không có chất. Đường ấy gọi là [đường nền]{.idx}.
:::

::: example ex:are-peaks (Đỉnh nào nhiều hơn?)
Đỉnh A được đọc cứ 2 giây một lần, và đỉnh B cứ 5 giây một lần. Đường nền ở số không. @fig:are-height-and-area vẽ các số đo thành chấm.

| Số đo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A (mV) | 0,0 | 1,1 | 13,5 | 60,7 | 100,0 | 60,7 | 13,5 | 1,1 | 0,0 |
| B (mV) | 0,0 | 0,6 | 6,8 | 30,3 | 50,0 | 30,3 | 6,8 | 0,6 | 0,0 |

Số đo đầu và số đo cuối bằng không, nên hai cái một nửa không quan trọng. Hãy cộng rồi nhân:
$$ A_\text{A} = \qty{2}{s} \times \qty{250.6}{mV} = \qty{501}{mV.s}, \qquad A_\text{B} = \qty{5}{s} \times \qty{125.4}{mV} = \qty{627}{mV.s}. $$
Đỉnh B chỉ cao bằng một nửa, mà diện tích lại nhiều hơn một phần tư. Nếu máy dò trả lời cả hai như nhau thì chất B có nhiều hơn.
:::

::: figure fig:are-height-and-area {fig=f1-05-height-and-area width=1 interactive=peak-widths}
Hai đỉnh cùng các số đo của chúng. B cao bằng một nửa A. Nếu nó rộng gấp đôi thì hai diện tích bằng nhau, nhưng nó rộng gấp hai lần rưỡi.
:::

Bạn đã dự đoán gì? Nhiều người trả lời theo độ cao, và mắt cũng làm như thế. Độ cao chỉ cho biết chất đi ra nhanh bao nhiêu ở lúc nhanh nhất. Chất nào ở lâu hơn trong cột thì trải rộng ra hơn, nên các đỉnh đến sau thấp hơn và rộng hơn, ngay cả khi lượng chất như nhau.

Chín số đo có đủ không? Ở đây @eq:are-rule-error có một món quà cho bạn. Một đỉnh bắt đầu nằm ngang và kết thúc nằm ngang. Độ dốc bằng không ở cả hai đầu, vậy trên cả chặng đường nó không thay đổi, và sai số gần như không có. Các dải ở hai sườn thì thừa, các dải ở đỉnh thì thiếu, và hai phần ấy triệt tiêu nhau. Với một đỉnh trơn, bạn không cần parabol. Chỉ cần có vài số đo trên đỉnh và đi xuống đến đường nền ở cả hai phía.

## Một đỉnh từ hai con số {#sec:are-gauss}

Các đỉnh nhiều khi có hình gần giống một quả chuông. Công thức của hình ấy là [đường cong Gauss]{.idx},
$$ f = h\,\mathrm{e}^{-(t - t_0)^2/(2\sigma^2)}. $$ {#eq:are-gauss-curve}
Ở đây $h$ là độ cao và $t_0$ là thời điểm của chỗ cao nhất. Chữ Hi Lạp $\sigma$, đọc là xích-ma, cũng là một thời gian, và nó cho biết quả chuông rộng bao nhiêu. Hai đỉnh A và B có $\sigma$ = 2 s và 5 s.

::: derivation der:are-gauss (Diện tích dưới quả chuông)
1. Lấy $\sigma$ làm đơn vị thời gian, và đếm từ chỗ cao nhất: $x = (t - t_0)/\sigma$. Như trong @eq:are-substitution, mỗi bước $\mathrm{d}t$ trở thành $\sigma\,\mathrm{d}x$:
$$ A = h\,\sigma \int \mathrm{e}^{-x^2/2}\,\mathrm{d}x. $$
2. Tích phân đi qua cả quả chuông. Nó không có đơn vị, và là cùng một con số cho mọi quả chuông trên đời. Theo @rem:are-no-formula, không có công thức nào dẫn đến nó từ hai đầu mút. Nhưng bạn đã biết nó rồi, vì các số đo của đỉnh A chính là quả chuông này nhân với 100 mV. Tổng của chúng là 250,6 mV, vậy con số ấy khoảng 2,506.
3. Với *cả* quả chuông thì có một giá trị chính xác, $\sqrt{2\pi} = 2{,}5066$. Chứng minh điều đó cần đến diện tích trên mặt phẳng, và tập math3:N2 có nó. Vậy
$$ A = \sqrt{2\pi}\;h\,\sigma \approx \qty{2.507}{}\,h\,\sigma. $$ {#eq:are-gauss}
:::

::: lean der:are-gauss
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra giá trị chính xác $\sqrt{2\pi}\,h\,\sigma$ cho mọi độ cao, mọi vị trí của chỗ cao nhất và mọi $\sigma$ lớn hơn không. Trong chương này, Lean còn kiểm tra @der:are-trapezoid cho parabol, và @der:are-simpson cho mọi đường cong có luỹ thừa đến bậc ba. Còn việc đỉnh của một thiết bị có hình quả chuông thì không thuộc về chứng minh.
:::

Trên giấy, bạn không nhìn thấy $\sigma$. Bạn đo được bề rộng ở nửa độ cao, $w$. Tại đó $\mathrm{e}^{-x^2/2} = 1/2$, nên $x^2 = 2\ln 2$ và $x = 1{,}177$ về mỗi phía. Bề rộng là $w = 2{,}355\,\sigma$, và với @eq:are-gauss
$$ A \approx \qty{1.064}{}\,h\,w. $$ {#eq:are-half-width}
Bạn có thể kiểm tra điều này bằng mắt. Một tam giác có cùng độ cao và cùng bề rộng ở nửa độ cao thì có diện tích $h\,w$. Trong @fig:are-gauss-peak, nó được vẽ bằng nét đứt. Quả chuông có hơn 6 phần trăm, phần lớn ở hai vai, phía trên nửa độ cao.

::: figure fig:are-gauss-peak {fig=f1-05-gauss-peak width=0.85}
Một quả chuông với độ cao $h$, với $\sigma$, và với bề rộng $w$ ở nửa độ cao. Tam giác nét đứt có diện tích $h\,w$.
:::

Với đỉnh B, $w$ là 2,355 × 5 s = 11,8 s, và $1{,}064 \times \qty{50}{mV} \times \qty{11.8}{s}$ là 628 mV s. Kết quả tốt ngang với các dải. Nhưng đó là một điều nói về quả chuông. Đỉnh thật hay nghiêng sang một bên và kéo theo một cái đuôi, và khi đó chỉ có các dải mới tính đúng những gì có ở đó.

## Đỉnh đứng trên cái gì? {#sec:are-baseline}

Sai số lớn nhất của một diện tích đỉnh nhiều khi chẳng liên quan gì đến các dải. Ngay cả khi không có chất nào, máy dò vẫn cho một tín hiệu nhỏ, và tín hiệu ấy trôi. Trong @fig:are-baseline, nó leo từ 10 mV lên 14 mV trong lúc một đỉnh đi ra. Dưới đỉnh phải kẻ đường nào?

::: figure fig:are-baseline {fig=f1-05-baseline width=1}
Cùng một tín hiệu với ba đường ở dưới, và diện tích phía trên mỗi đường, tính bằng mV s. Phần màu xanh lá là của chất, 501 mV s. Phần màu nâu không phải của chất.
:::

Tính xuống đến số không thì diện tích là 741 mV s, thừa 48 phần trăm. Tính xuống một đường nằm ngang ở độ cao đầu tiên thì là 541 mV s, vẫn thừa 8 phần trăm. Đường nối chân này với chân kia cho 501 mV s. Nó giả sử rằng dưới đỉnh, độ trôi đi theo một đường thẳng, mà điều đó thì không ai nhìn thấy được. Đây là một lựa chọn, nên hãy ghi nó cùng với kết quả.

Phần sai cũng là một dải. Nó rộng bằng đỉnh và cao bằng chỗ lệch, bất kể đỉnh cao bao nhiêu. 40 mV s của hình ở giữa là 8 phần trăm của đỉnh này. Dưới một đỉnh thấp hơn mười lần thì chúng là 80 phần trăm. Vậy hãy cẩn thận nhất ở những đỉnh nhỏ.

::: check chk:area-from-data
1. Một đỉnh nhỏ được đọc cứ 3 giây một lần: 0, 4, 10, 4, 0 mV. Diện tích của nó là bao nhiêu?
2. Đường cong của nước đá phồng lên trên trên phần lớn chặng đường. Ở đó, tổng của các hình thang quá nhỏ hay quá lớn?
3. Một tổng với mười hình thang lệch 2 phần trăm. Với 20 và với 40 hình thang thì còn lệch khoảng bao nhiêu?
4. Một đỉnh cao 80 mV, rộng 6,0 s ở nửa độ cao, và trông như quả chuông. Hãy ước lượng diện tích của nó.
5. Có người kẻ đường nền cao quá 1 mV dưới một đỉnh kéo dài 30 s từ chân này đến chân kia. Mất bao nhiêu diện tích? Đó là phần nào của một đỉnh có 300 mV s?
:::

Đến giờ, diện tích nào cũng có hai đầu mút. Nhưng bao giờ thì một thứ thuốc rời hẳn cơ thể, hay hạt nhân cuối cùng phân rã xong? Có những đường cong hạ xuống phía số không mà không bao giờ chạm tới.
