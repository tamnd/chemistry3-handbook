---
title: Một con số
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/02-one-number.md
source_hash: 39381266
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mol acid và một mol alcohol dừng ở 0,67 mol ester. Còn nếu bạn lấy nửa mol alcohol, hay tám mol? Mỗi lần nó dừng ở một chỗ khác. Có điều gì giống nhau ở tất cả các lần không?

## Bảy hỗn hợp {#sec:far-seven-mixtures}

Berthelot và Péan de Saint-Gilles thử bảy hỗn hợp, lần nào cũng với một mol acid [@nernst1904, p. 449]. Cứ mỗi mol ester tạo thành thì cũng có một mol nước tạo thành, một mol acid mất đi và một mol alcohol mất đi. Vậy một con số đo được, lượng ester $x$, cho biết cả hỗn hợp. Bảng này có sáu trong bảy hỗn hợp. Ở hỗn hợp nhỏ nhất, với 0,05 mol alcohol, toàn bộ alcohol đã phản ứng hết, trong phạm vi sai số của phép đo.

| Alcohol lúc đầu, mol | Ester $x$ | Acid còn lại | Alcohol còn lại | Ester trên acid | ? |
|------:|------:|------:|------:|------:|------:|
| 0,18 | 0,171 | 0,829 | 0,009 | 0,21 | 3,9 |
| 0,33 | 0,293 | 0,707 | 0,037 | 0,41 | 3,3 |
| 0,50 | 0,414 | 0,586 | 0,086 | 0,71 | 3,4 |
| 1,00 | 0,667 | 0,333 | 0,333 | 2,0 | 4,0 |
| 2,00 | 0,858 | 0,142 | 1,142 | 6,0 | 4,5 |
| 8,00 | 0,966 | 0,034 | 7,034 | 28 | 3,9 |

Không lượng nào giống nhau từ hàng này sang hàng kia. Tỉ số ester trên acid đi từ 0,21 đến 28. Nhưng hãy nhìn cột cuối. Nó cứ ở gần 4. Đó là thương số này:
<!-- chb:allow U003 the 1 is one mole of acid -->
$$ \frac{n(\ce{CH3COOC2H5})\, n(\ce{H2O})}{n(\ce{CH3COOH})\, n(\ce{C2H5OH})} = \frac{x \cdot x}{(1 - x)(n_0 - x)}, $$ {#eq:far-ester-quotient}
ester nhân nước, chia cho acid nhân alcohol. Ở đây $n_0$ là số mol alcohol lúc đầu. Với $n_0 = 2$, nó là $0{,}858^2/(0{,}142 \times 1{,}142) = 4{,}5$.

3,3 và 4,5 có thể là cùng một số không? Các con số năm 1862 không tốt đến mức phân biệt được. Với $n_0 = 0{,}33$, muốn thương số bằng 4 thì cần $x = 0{,}298$, và họ tìm được 0,293. Một sai số một phần sáu mươi ở lượng ester biến 4 thành 3,3. Trong @fig:far-same-k-many-mixtures bạn thấy điều đó theo chiều ngược lại. Đường cong được tính với một con số duy nhất là 4, và cả bảy điểm nằm trên đó, đúng đến mức nét vẽ cho phép.

::: figure fig:far-same-k-many-mixtures {fig=p2-05-same-k-many-mixtures width=0.8}
Ester lúc cuối, với một mol acid và các lượng alcohol khác nhau. Các điểm được đo năm 1862, còn đường cong được tính với $K = 4$.
:::

Vì sao lại là thương số này? Hãy nhìn lại hai tốc độ ở @sec:far-rates-meet. Tốc độ thuận tỉ lệ với acid nhân alcohol, còn tốc độ nghịch tỉ lệ với ester nhân nước. Ở nơi hai tốc độ bằng nhau, tích này bằng một số cố định nhân với tích kia. Ester phân huỷ chậm hơn bốn lần, nên tích của nó phải lớn gấp bốn.

## Số 2 trong phương trình làm gì {#sec:far-power}

Với khí nâu, mỗi vế chỉ có một loại phân tử, nhưng phương trình có số 2. Hãy thử tỉ số đơn giản trước. Hai anh em Natanson đo chất khí này ở 49,7 °C, ở năm áp suất. Khi các cặp tách ra, khối khí nhẹ đi so với thể tích của nó, nên khối lượng của nó cho biết bao nhiêu cặp đã tách. Từ các con số của họ [@nernst1904, p. 440] ta suy ra áp suất do riêng mỗi khí gây ra, tức là [áp suất riêng phần]{.idx} $p(\ce{N2O4})$ và $p(\ce{NO2})$. Hai cột cuối được tính trước khi làm tròn:

| $p(\ce{N2O4})$, bar | $p(\ce{NO2})$, bar | $p(\ce{NO2})/p(\ce{N2O4})$ | bình phương của $p(\ce{NO2})$ trên $p(\ce{N2O4})$ |
|--------:|--------:|------------:|--------------------:|
| 0,0013 | 0,0344 | 26,6 | 0,91 |
| 0,0147 | 0,1102 | 7,5 | 0,82 |
| 0,0447 | 0,1989 | 4,5 | 0,89 |
| 0,0791 | 0,2694 | 3,4 | 0,92 |
| 0,2254 | 0,4383 | 1,9 | 0,85 |

Tỉ số đơn giản giảm từ 27 xuống 2. Cột cuối luôn ở gần 0,88, trong khi áp suất chung tăng từ 0,036 lên 0,66 bar. Ở hàng thứ tư, nó là $0{,}2694^2/0{,}0791 = 0{,}92$. Vậy số 2 của phương trình trở lại dưới dạng số mũ, và @fig:far-why-the-square cho thấy nó làm gì.

::: figure fig:far-why-the-square {fig=p2-05-why-the-square width=0.8}
Hai cột cuối của bảng. Mỗi vạch của thang là một lần nhân mười. Không có bình phương thì các điểm giảm mười bốn lần. Có bình phương thì chúng ở cùng một mức.
:::

Bạn có thể thấy bình phương từ đâu ra. Một cặp tách ra mà không cần ai giúp, nên số cặp gấp đôi thì số cặp tách cũng gấp đôi. Để ghép lại, hai phân tử đơn phải gặp nhau. Hãy cho vào hộp số phân tử đơn gấp đôi. Có gấp đôi số phân tử, và mỗi phân tử gặp gấp đôi số phân tử khác, nên chúng ghép lại thường xuyên gấp bốn lần. Tốc độ của chiều nghịch tỉ lệ với bình phương số phân tử đơn.

::: law law:far-mass-action (Định luật tác dụng khối lượng) {evidence=lab:far-one-constant lean="none: một định luật rút ra từ thí nghiệm"}
Ở trạng thái cân bằng, tại một nhiệt độ, mọi hỗn hợp của phản ứng $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ đều có cùng một giá trị của
<!-- chb:allow U004 a, b, c and d are the coefficients of the equation -->
$$ K = \frac{[\ce{C}]^c\,[\ce{D}]^d}{[\ce{A}]^a\,[\ce{B}]^b}. $$
Ở đây $[\ce{A}]$ là nồng độ của A chia cho 1 mol/L. Với một chất khí, người ta lấy áp suất riêng phần của nó chia cho 1 bar.
:::

Các sản phẩm đứng ở tử số, các chất phản ứng đứng ở mẫu số, và mỗi hệ số trở thành một số mũ. $K$ là **hằng số cân bằng** của phản ứng. Vì mỗi nồng độ được chia cho 1 mol/L và mỗi áp suất cho 1 bar, $K$ là một số không có đơn vị. $K$ lớn nghĩa là hỗn hợp có nhiều sản phẩm, $K$ nhỏ nghĩa là hỗn hợp có ít. Với ester, $K = 4$. Với khí nâu, $K = 0{,}88$ ở 49,7 °C, còn ở 25 °C nó là 0,148. Vì vậy khi đưa ra một $K$, hãy nói rõ nhiệt độ.

Hai tốc độ giải thích được định luật này cho một phản ứng xảy ra trong một giai đoạn, như khí nâu. Phần lớn các phản ứng đi qua nhiều giai đoạn, và khi ấy tốc độ không nhất thiết theo các hệ số, như Chương 6 cho thấy. Định luật tác dụng khối lượng vẫn đúng. Lí do thật của nó không phụ thuộc vào các giai đoạn, và bạn sẽ gặp nó ở @sec:far-equation.

## Những gì đứng ngoài thương số {#sec:far-left-out}

Đậy kín một cái lọ có một ít nước, ở 25 °C. Nước đi vào phần không khí phía trên cho đến khi lượng quay về bằng lượng rời đi. Khi ấy hơi có áp suất 3,17 kPa [@iapws1992]. Bây giờ lấy một cái lọ đầy hơn một nửa, như ở @fig:far-water-in-two-jars. Áp suất hơi trong đó có lớn hơn không? Không, vẫn là 3,17 kPa. Muốn nhả ra nhiều phân tử hơn thì nước phải có bề mặt lớn hơn, mà bề mặt lớn hơn thì cũng bắt lại nhiều hơn. Lượng chất lỏng không có ảnh hưởng gì.

::: figure fig:far-water-in-two-jars {fig=p2-05-water-in-two-jars width=0.8}
Hai lọ kín ở 25 °C, một lọ có ít nước và một lọ có nhiều. Trong mỗi đơn vị thể tích phía trên mặt nước, cả hai có số phân tử như nhau. Số phân tử là vẽ ra, không phải tính ra.
:::

Vậy với $\ce{H2O(l) <=> H2O(g)}$, hằng số là
$$ K = \frac{p(\ce{H2O})}{\qty{1}{bar}} = \qty{0.0317}{}, $$ {#eq:far-vapour}
và chất lỏng không xuất hiện. Một chất lỏng tinh khiết chỉ có một nồng độ ở 25 °C, với nước là khoảng 55 mol/L, dù bạn có một giọt hay một cái hồ. Cái gì không bao giờ thay đổi thì đã nằm sẵn trong $K$. Chất rắn tinh khiết cũng thế. Với đá vôi trong một lò kín, $\ce{CaCO3(s) <=> CaO(s) + CO2(g)}$, hằng số là áp suất của carbon dioxide tính bằng bar, và không có gì khác. Hòn đá to hơn không cho áp suất lớn hơn.

Trong một dung dịch loãng, nước gần như tinh khiết, nên nó cũng đứng ngoài. Chương 8 làm như thế với các acid. Nhưng hãy nhìn lại ester. Ở đó nước không phải là dung môi. Nó được tạo ra trong phản ứng, lượng của nó cũng cỡ như các chất khác, và lượng ấy thay đổi. Vì vậy nó ở lại trong thương số, và @eq:far-ester-quotient có nó.

::: pitfall pit:far-k-has-an-equation (Một K không có phương trình)
"$K$ của khí nâu là 0,148." Cho phương trình nào? Cho $\ce{N2O4 <=> 2NO2}$ ở 25 °C thì đúng. Lật phương trình lại thành $\ce{2NO2 <=> N2O4}$, và tử số thành mẫu số: $K = 1/0{,}148 = 6{,}8$. Viết nó cho một nửa lượng, $\ce{1/2 N2O4 <=> NO2}$, và mỗi số mũ giảm một nửa: $K = \sqrt{0{,}148} = 0{,}38$. Cả ba mô tả cùng một ống, và @fig:far-three-constants đặt chúng trên một đường thẳng. Vậy hãy viết phương trình bên cạnh mỗi $K$, và khi bạn cộng hai phương trình thì hãy nhân các hằng số của chúng.
:::

::: figure fig:far-three-constants {fig=p2-05-three-constants width=1}
Một ống ở 25 °C và ba cách viết phương trình của nó. Mỗi vạch của thang là một lần nhân mười. Phương trình lật ngược nằm bên phải số 1 xa đúng bằng phương trình đầu nằm bên trái.
:::

## Nó sẽ đi về phía nào? {#sec:far-which-way}

Bạn có thể tính thương số ấy cho bất cứ hỗn hợp nào, cả một hỗn hợp chưa yên. Khi ấy kết quả không phải là $K$, và ta cho nó một tên khác.

::: definition def:far-quotient (Thương số phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Thương số phản ứng]{.idx} $Q_\mathrm{r}$ được tính như $K$, với các nồng độ hay áp suất mà hỗn hợp đang có lúc này.
:::

@fig:far-q-against-k so ba hỗn hợp khí nâu với $K$. Nếu $Q_\mathrm{r}$ quá nhỏ thì có quá ít sản phẩm. Phản ứng thuận nhanh hơn, sản phẩm tạo thành, và $Q_\mathrm{r}$ lớn lên cho đến khi bằng $K$. Nếu $Q_\mathrm{r}$ quá lớn thì có quá nhiều sản phẩm, và phản ứng đi ngược lại. Khi $Q_\mathrm{r} = K$ thì không có gì thay đổi.

::: figure fig:far-q-against-k {fig=p2-05-q-against-k width=1}
Ba hỗn hợp $\ce{N2O4}$ và $\ce{NO2}$ ở 25 °C và 1 bar. Chấm là thương số lúc này, còn mũi tên cho thấy nó đi về đâu.
:::

::: example ex:far-which-way (Hai hỗn hợp khí nâu)
Một ống ở 25 °C có 0,90 bar $\ce{N2O4}$ và 0,10 bar $\ce{NO2}$. Thương số của nó là $Q_\mathrm{r} = 0{,}10^2/0{,}90 = 0{,}011$. Số này nhỏ hơn 0,148, nên các cặp tách ra và khối khí sẫm lên.

Với 0,10 bar $\ce{N2O4}$ và 0,90 bar $\ce{NO2}$, ta có $Q_\mathrm{r} = 0{,}90^2/0{,}10 = 8{,}1$. Số này lớn hơn 0,148, nên các phân tử ghép lại và khối khí nhạt đi.
:::

Hãy để ý điều mà phép so sánh này không nói. Nó cho biết chiều, không cho biết tốc độ. Acid và alcohol với $Q_\mathrm{r} = 0$ ở xa chỗ dừng của chúng hết mức có thể, vậy mà chúng cần nhiều tháng.

Định luật có giới hạn. Nó coi mỗi phân tử như thể các phân tử khác không tác dụng gì lên nó. Trong một chất khí ở 100 bar hay trong nước biển, các phân tử và ion ở gần nhau đến mức chúng tác dụng lên nhau, và thương số lúc cân bằng lệch dần đi. Trong chương này bạn sẽ thấy độ lệch ấy trong các số đo của ammonia. Tập P3 thay nồng độ thường bằng một nồng độ đã hiệu chỉnh, và khi ấy định luật lại đúng.

::: check chk:one-number
1. Viết $K$ cho $\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$ và cho $\ce{C(s) + CO2(g) <=> 2CO(g)}$.
2. Bạn trộn acid, alcohol, ester và nước, mỗi thứ 1,0 mol. $K$ bằng 4. Ester nhiều lên hay ít đi?
3. Với $\ce{H2 + I2 <=> 2HI}$ ở 700 K, $K$ bằng 55. $K$ của $\ce{2HI <=> H2 + I2}$ ở 700 K bằng bao nhiêu?
4. Một lọ kín ở 25 °C có nước, và không khí trong lọ có hơi nước với áp suất 2,0 kPa. Phản ứng đi về phía nào, và dừng ở đâu?
:::
