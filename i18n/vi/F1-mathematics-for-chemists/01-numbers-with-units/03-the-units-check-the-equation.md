---
title: Đơn vị kiểm tra phương trình
source: content/F1-mathematics-for-chemists/01-numbers-with-units/03-the-units-check-the-equation.md
source_hash: e53b7099
translator: agent:vi-2026-12
reviewed_by: ""
---

An và Bình vẫn đang chờ câu trả lời. $D$ của nước là $2{,}296 \times 10^{9}$ m²/s hay $2{,}296 \times 10^{-9}$ m²/s? Trong tay không có bảng nào khác. Nhưng đơn vị thì có, và mục này sẽ rút câu trả lời ra từ đó.

## Hai vế cùng một loại {#sec:uni-two-sides}

Một lít bar bằng 100 lần một jun, một torr bằng 133 lần một pascal. Nhưng không thừa số nào biến được mét thành jun. Vậy các đơn vị chia thành từng họ. Mét, dặm và nanômét thuộc một họ, còn mọi năng lượng thuộc một họ khác. Họ ấy gọi là **thứ nguyên** của đại lượng: độ dài, thời gian, khối lượng, lượng chất, hoặc một thứ ghép từ chúng. Với $D$, đó là bình phương độ dài chia cho thời gian, dù bạn chọn đơn vị nào.

@fig:uni-unit-blocks vẽ vài thứ nguyên thành những chồng khối. Hãy đặt chồng của thể tích lên chồng của áp suất. Một mét ở trên giản ước với một mét ở dưới, và bạn có chồng của năng lượng. Đó lại là lít bar.

::: figure fig:uni-unit-blocks {fig=f1-01-unit-blocks width=1}
Sáu đại lượng vẽ thành chồng khối. Khối nằm trên vạch là thừa số ở tử số, khối nằm dưới vạch là thừa số ở mẫu số. Muốn nhân hai đại lượng, hãy ghép hai chồng lại. Hai khối giống nhau, một trên một dưới, thì giản ước.
:::

::: law law:uni-same-dimension (Chỉ so được những thứ cùng loại) {lean="none: một quy tắc về đại lượng"}
Hai vế của một phương trình có cùng thứ nguyên. Các số hạng của một tổng cũng vậy.
:::

Vì sao phải thế? Giả sử có phương trình nói rằng "ba mét bằng ba giây". Bây giờ hãy đo độ dài bằng xentimét. Vế trái thành 300, còn vế phải vẫn là 3. Một phương trình chỉ đúng với những ai dùng thước mét thì không phải là định luật tự nhiên. Tự nhiên không biết thước của chúng ta.

@mod:usi-dimensions dùng quy tắc này để thử một công thức mà bạn chỉ nhớ lơ mơ. Ở đây ta làm ngược lại. Quy tắc ấy có *tìm* được công thức không?

## Tìm thời gian từ đơn vị {#sec:uni-time-from-a-unit}

Một phân tử cần bao lâu để đi hết quãng đường $x$? Ta không có lí thuyết nào cho việc này. Ta có quãng đường $x$, là một độ dài, và hệ số khuếch tán $D$, là bình phương độ dài trên thời gian. Và ta biết kết quả phải là gì: một khoảng thời gian.

::: derivation der:uni-spread-time (Thời gian để đi một quãng đường) {lean="none: một quy tắc về đơn vị, chỉ dùng chứ không chứng minh"}
1. Giả sử thời gian phụ thuộc vào $x$ và $D$, ngoài ra không phụ thuộc gì nữa. Hãy thử một tích các luỹ thừa, với một con số thuần tuý $C$ đứng trước:
$$ t = C\,x^{a} D^{b}. $$
2. Thay đơn vị vào. Số $C$ không có đơn vị:
$$ \mathrm{s} = \mathrm{m}^{a} \times \left(\frac{\mathrm{m^2}}{\mathrm{s}}\right)^{b} = \mathrm{m}^{a + 2b}\ \mathrm{s}^{-b}. $$
3. So số mũ của giây ở hai vế: $1 = -b$, vậy $b = -1$.
4. So số mũ của mét. Vế trái không có mét: $0 = a + 2b$, vậy $a = 2$.
5. Chỉ còn lại một tích:
$$ t = C\,\frac{x^2}{D}. $$ {#eq:uni-spread-time}
:::

Trong @fig:uni-match-powers, bạn có thể tìm xem có cặp số mũ nào khác cũng cho ra giây không. Không có cặp nào.

::: figure fig:uni-match-powers {fig=f1-01-match-powers width=1 interactive=match-the-powers}
Bốn tích của quãng đường $x$ và hệ số $D$, kèm đơn vị. Chỉ một tích là thời gian.
:::

Giờ bạn cũng hiểu cái diện tích ở đầu chương. Chẳng ai quét sơn cả. Bình phương ấy là bình phương của *quãng đường*. Viết ngược @eq:uni-spread-time lại, ta thấy $x^2$ tăng đều theo $t$. Mỗi giây, bình phương quãng đường lớn thêm chừng ấy, và $D$ cho biết là bao nhiêu.

## An, Bình và ánh sáng {#sec:uni-anna-ben-light}

Lấy $x = 1$ cm $= 0{,}01$ m, và tạm lấy $C = 1$. Con số của Bình cho
$$ t = \frac{(\qty{0.01}{}\,\mathrm{m})^2}{\qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}} = \qty{4.4}{} \times 10^{4}\,\mathrm{s}, $$
tức là 12 giờ. Con số của An cho
$$ t = \frac{(\qty{0.01}{}\,\mathrm{m})^2}{\qty{2.296}{} \times 10^{9}\,\mathrm{m^2/s}} = \qty{4.4}{} \times 10^{-14}\,\mathrm{s}. $$

Trong chừng ấy thời gian, phân tử có đi hết một xentimét được không? Tốc độ của nó sẽ là 0,01 m chia cho $4{,}4 \times 10^{-14}$ s, tức là $2{,}3 \times 10^{11}$ m/s. Ánh sáng chỉ đi $3{,}0 \times 10^{8}$ m/s. Phân tử sẽ nhanh gấp khoảng 770 lần ánh sáng. @fig:uni-two-answers đặt hai kết quả lên cùng một thang. Bình đúng.

::: figure fig:uni-two-answers {fig=f1-01-two-answers width=1}
Thời gian để đi một xentimét, trên một thang mà mỗi vạch là một nghìn lần. Con số của An nằm rất xa về bên trái so với thời gian ánh sáng cần.
:::

Để kết luận như vậy, không ai phải biết trước giá trị đúng. Đơn vị cho công thức, công thức cho thời gian, và khoảng thời gian ấy không thể có. Ở đầu chương ta đã nói đơn vị là một phần của phép tính, và ý nghĩa của câu ấy là đây.

## Đường dài gấp đôi {#sec:uni-twice-the-way}

Bây giờ hãy xem lại hai dự đoán của bạn. Một xentimét mất khoảng nửa ngày. Còn hai xentimét? Trong @eq:uni-spread-time, quãng đường được bình phương, nên đường dài gấp đôi thì cần thời gian gấp bốn, tức là hai ngày. Nhiều bạn đọc viết "một ngày", vì trên đường đi, quãng đường gấp đôi thì mất thời gian gấp đôi.

| Quãng đường | Thời gian $x^2/D$ |
| --- | ---: |
| 1 nm, ba hay bốn phân tử | $4{,}4 \times 10^{-10}$ s |
| 1 µm, một vi khuẩn nhỏ | 0,44 ms |
| 0,1 mm, một sợi tóc dày | 4,4 s |
| 1 mm | 7 phút |
| 1 cm | 12 giờ |
| 10 cm, một cốc nước | 50 ngày |
| 1 m | 14 năm |

Tế bào có thể chờ các phân tử tự tìm đến. Cái cây thì không, và người nấu bếp cũng không. @fig:uni-time-against-way cho thấy thời gian tăng nhanh đến mức nào. Vì thế bạn phải khuấy.

::: figure fig:uni-time-against-way {fig=f1-01-time-against-way width=1}
Thời gian $x^2/D$ với nước ở 25 °C theo quãng đường. Trên cả hai trục, mỗi vạch là mười lần. Quãng đường thêm một vạch thì thời gian thêm hai vạch.
:::

## Điều đơn vị không thấy {#sec:uni-cannot-see}

Ta đã lấy $C = 1$. Đơn vị không nói vậy, vì một con số thuần tuý không có đơn vị. Ở Tập F2, @ex:bat-a-day-or-a-second dùng $t = x^2/(2D)$. Công thức đó hợp với quãng đường dọc theo một đường thẳng. Nếu phân tử được đi theo cả ba chiều của không gian thì số 2 thành số 6. Cả ba công thức đều qua được phép thử đơn vị. Vậy hãy hiểu 12 giờ của chúng ta là "vài giờ, chứ không phải vài giây hay vài năm", đừng dùng nó để đặt đồng hồ.

Còn một giới hạn thứ hai, nằm ngay ở dòng đầu của phép suy ra. Ta đã giả sử không có gì khác tham gia. Nếu một bên cốc ấm hơn, nước sẽ chảy và phân tử trôi theo dòng. Khi đó có thêm một tốc độ, mà có tốc độ thì có một cách khác để tạo ra thời gian: $x$ chia cho tốc độ. Đơn vị chỉ cho bạn công thức khi bạn đưa cho chúng đúng danh sách.

::: remark rem:uni-one-unit-two-things (Một đơn vị, hai thứ)
Cùng một đơn vị chưa chắc là cùng một đại lượng. Hằng số khí, entropy mol và nhiệt dung mol đều có đơn vị J/(mol K). Cộng nhiệt dung với entropy thì qua được phép thử, nhưng vẫn vô nghĩa. Đơn vị sai thì chắc chắn có lỗi. Đơn vị đúng thì mới chỉ là một dấu hiệu tốt.
:::

## Hằng số này có đơn vị gì? {#sec:uni-unit-of-a-constant}

Hoá học có rất nhiều hằng số, mỗi hằng số nằm trong một phương trình. Bạn không phải học thuộc đơn vị của chúng. Phương trình sẽ cho bạn biết: hãy giải nó để tìm hằng số, rồi thay đơn vị của mọi thứ còn lại vào.

::: example ex:uni-absorption (Hằng số của một phẩm màu đo cái gì?)
*Độ hấp thụ của một dung dịch là* $A = \varepsilon\,c\,l$ *(@sec:light-as-a-meter), trong đó* $A$ *là một con số thuần tuý,* $c$ *tính bằng mol/L và quãng đường* $l$ *của ánh sáng tính bằng cm.* $\varepsilon$ *có đơn vị gì? Với một loại màu thực phẩm xanh lam, trong ánh sáng đỏ, nó bằng* $1{,}30 \times 10^{5}$ *[@vernier2025]. Điều đó nói gì về một phân tử?*

Tìm $\varepsilon$, như trong @fig:uni-cell-as-area (a):
$$ \varepsilon = \frac{A}{c\,l}, \qquad\text{với đơn vị}\qquad \frac{1}{\mathrm{(mol/L)\,cm}} = \frac{\mathrm{L}}{\mathrm{mol\,cm}}. $$

Đơn vị này nhìn chẳng ra cái gì. Nhưng một lít là 1000 cm³, và một trong ba xentimét bị giản ước:
$$ \qty{1.30}{} \times 10^{5}\,\frac{\mathrm{L}}{\mathrm{mol\,cm}} \times \frac{1000\,\mathrm{cm^3}}{1\,\mathrm{L}} = \qty{1.30}{} \times 10^{8}\,\frac{\mathrm{cm^2}}{\mathrm{mol}}. $$
Đó là *diện tích* của mỗi mol. Chia cho hằng số Avogadro, bạn được diện tích của một phân tử: $2{,}2 \times 10^{-16}\,\mathrm{cm^2}$, hay 0,022 nm². Vậy $\varepsilon$ cho biết phân tử trông to chừng nào đối với ánh sáng, sai khác một con số thuần tuý.

*Thử lại:* Một phân tử phẩm màu to cỡ một nanômét, vậy diện tích của nó gần 1 nm². Ánh sáng thấy vài phần trăm của chừng ấy. Như thế là nhỏ hơn cả phân tử, nhưng không nhỏ hơn đến một triệu lần. Có thể như vậy.
:::

::: figure fig:uni-cell-as-area {fig=f1-01-cell-as-area width=1}
Cùng một hằng số, đọc theo hai cách. (a) Viết là L/(mol cm), nó thuộc về cái cuvet trong máy đo. (b) Viết là diện tích của một phân tử, nó là tấm bia nhỏ mà ánh sáng bắn vào.
:::

Có những hằng số đổi đơn vị theo từng trường hợp. Hằng số tốc độ phản ứng $k$ là một ví dụ, như @fig:uni-orders cho thấy.

::: derivation der:uni-order (Đơn vị của hằng số tốc độ phản ứng) {lean="none: phép tính số học với đơn vị"}
Tốc độ phản ứng là nồng độ chia cho thời gian, mol/(L s). Phản ứng bậc $m$ có tốc độ $r = k\,c^{m}$ (@sec:how-an-order-is-found). Tìm $k$:
$$ k = \frac{r}{c^{m}}, \qquad\text{với đơn vị}\qquad \frac{\mathrm{mol/L}}{\mathrm{s}} \times \left(\frac{\mathrm{L}}{\mathrm{mol}}\right)^{m} = \left(\frac{\mathrm{L}}{\mathrm{mol}}\right)^{m - 1} \frac{1}{\mathrm{s}}. $$ {#eq:uni-order}
:::

Vậy đơn vị cho bạn biết bậc phản ứng. Đọc thấy "$3{,}38 \times 10^{-5}\,\mathrm{s^{-1}}$" trong một bảng là bạn biết $m = 1$, dù không ai nói ra. Trong @ex:uni-rate là L/(mol s), nên ở đó $m = 2$. Và hai hằng số có đơn vị khác nhau thì không so sánh được. Hỏi hằng số nào lớn hơn là hỏi một câu không có câu trả lời.

::: figure fig:uni-orders {fig=f1-01-orders width=1}
Bốn bậc phản ứng, bốn đơn vị. Hàng nào tốc độ cũng có cùng một đơn vị. $c^m$ thừa hay thiếu gì thì hằng số phải bù lại.
:::

Trường hợp cuối là một tổng. Ở đây mỗi số hạng đều phải hợp, và nhờ thế bạn tìm được nhiều đơn vị cùng lúc. @fig:uni-vdw-terms là một ví dụ.

::: derivation der:uni-vdw (Hai hằng số của van der Waals) {lean="none: phép tính số học với đơn vị"}
Trong phương trình của khí thực (@sec:real-gases)
$$ \left(p + \frac{a n^2}{V^2}\right)(V - nb) = nRT $$
có hai hằng số ta chưa biết, $a$ và $b$.

1. Trong ngoặc thứ hai, $nb$ được trừ khỏi một thể tích. Vậy $nb$ là thể tích, và $b$ có đơn vị L/mol.
2. Trong ngoặc thứ nhất, $a n^2/V^2$ được cộng vào một áp suất. Vậy nó là áp suất, và
$$ a = \text{áp suất} \times \frac{V^2}{n^2}, \qquad\text{với đơn vị}\qquad \frac{\mathrm{L^2\,bar}}{\mathrm{mol^2}}. $$
:::

::: figure fig:uni-vdw-terms {fig=f1-01-vdw-terms width=1}
Phương trình của khí thực, vẽ thành từng ô. Trong mỗi ngoặc, hai số hạng phải cùng một loại, và từ đó có đơn vị của $a$ và $b$.
:::

Đơn vị còn nói được nhiều hơn. $a$ chia cho $b$ là gì? Là L bar/mol, mà lít bar là năng lượng. Vậy $a/b$ là năng lượng cho mỗi mol. Với carbon dioxide, $a = 3{,}66$ L² bar/mol² và $b = 0{,}0428$ L/mol, ta có
$$ \frac{a}{b} = \qty{85.5}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol}} \times \frac{100\,\mathrm{J}}{1\,\mathrm{L\,bar}} = \qty{8.55}{}\,\frac{\mathrm{kJ}}{\mathrm{mol}}. $$
Người ta đưa hằng số $a$ vào phương trình vì các phân tử hút nhau. Mà đã hút nhau thì ta chờ đợi một năng lượng cho mỗi mol. Đơn vị vừa nhắc ta hằng số ấy dùng để làm gì.

::: check chk:the-units-check-the-equation
1. Vẫn quãng đường 1 cm, nhưng trong nước ấm 60 °C, với $D = 4{,}772 \times 10^{-9}$ m²/s. Mất khoảng bao lâu?
2. Một người bạn nhớ là $t = D/x^2$. Đơn vị nói gì?
3. Nhiệt để làm nóng một vật là $q = C\,\Delta T$, với $q$ tính bằng J và $\Delta T$, độ tăng nhiệt độ, tính bằng K. $C$ có đơn vị gì?
4. Một hằng số tốc độ phản ứng được ghi là $0{,}013\,\mathrm{L^2/(mol^2\,s)}$. Bậc phản ứng là bao nhiêu?
5. Trong $c = c_0\,\mathrm{e}^{-kt}$, số mũ là một con số thuần tuý. $k$ có đơn vị gì khi $t$ tính bằng giờ?
:::
