---
title: Thêm một số hạng
source: content/F1-mathematics-for-chemists/12-approximation/02-one-more-term.md
source_hash: 4e6a4a53
translator: agent:vi-2026-12
reviewed_by: ""
---

Đường $1 - kt$ quá thấp, thấp hơn một lượng kém $(kt)^2/2$ một chút. Vậy hãy cộng thêm $(kt)^2/2$. Với nguồn polonium sau 100 ngày, $kt = 0{,}5009$, đường thẳng nói 0,4991. Giá trị mới là
$$ 1 - \qty{0.5009}{} + \frac{\qty{0.5009}{}^2}{2} = \qty{0.6245}{}, $$
còn giá trị đúng là 0,6060. Đường thẳng lệch 0,107. Giá trị mới lệch 0,019, và bây giờ nó quá *cao*. Ta đã bù hơi nhiều.

Bạn đoán được chuyện gì xảy ra tiếp theo. Nếu đường thẳng phải sửa bằng bình phương của $kt$, thì biết đâu chỗ sửa ấy lại phải sửa bằng lập phương. @fig:apx-terms cho thấy việc này đi tiếp ra sao.

::: figure fig:apx-terms {fig=f1-12-terms width=1 interactive=count-the-terms}
Đường cong $\mathrm{e}^{-kt}$ của nguồn polonium, và các tổng gồm 2, 3, 4 và 5 số hạng. Thêm mỗi số hạng, đường thay thế bám theo đường cong được lâu hơn. Các chấm là giá trị ở 100 ngày.
:::

## Cùng độ cao, cùng độ dốc, cùng độ cong {#sec:apx-taylor}

Các con số đứng trước từ đâu mà có? Tiếp tuyến có cùng độ cao và cùng độ dốc với đường cong. Parabol có thêm một con số để chọn, nên nó có thể có cùng cả *độ cong*. Thêm lập phương thì cả sự thay đổi của độ cong cũng giống được. Hãy đòi hỏi tất cả những điều ấy tại một điểm, và không còn gì để chọn nữa.

::: derivation der:apx-taylor (Các số hạng của $\mathrm{e}^x$) {lean="none: thư viện Mathlib có sẵn chuỗi này, và các chứng minh của chương dùng những số hạng đầu của nó"}
Ta tìm một tổng các luỹ thừa bắt chước $\mathrm{e}^x$ tại $x = 0$:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ p(x) = a_0 + a_1x + a_2x^2 + a_3x^3 + \dots $$
Lấy độ dốc hết lần này đến lần khác, và mỗi lần đặt $x = 0$. Mọi luỹ thừa của $x$ còn lại đều biến mất, chỉ còn một con số.

- Độ cao của $p$ là $a_0$.
- Độ dốc là $a_1 + 2a_2x + 3a_3x^2 + \dots$, và tại không nó bằng $a_1$.
- Độ dốc của độ dốc là $2a_2 + 6a_3x + \dots$, và tại không nó bằng $2a_2$.
- Lần tiếp theo bắt đầu bằng $6a_3$, với $6 = 3 \cdot 2 \cdot 1$.

<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
Độ dốc của đường cong $\mathrm{e}^x$ là chính nó, nên tại không mọi độ dốc của nó đều là $\mathrm{e}^0 = 1$. Từ đó $a_0 = 1$, $a_1 = 1$, $a_2 = \tfrac{1}{2}$ và $a_3 = \tfrac{1}{6}$. Con số đứng trước $x^n$ là một chia cho $n! = 1\cdot2\cdot3\cdots n$:
$$ \mathrm{e}^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \dots $$ {#eq:apx-exp-series}
:::

Ở đây không có gì là của riêng hàm mũ, trừ giá trị của các độ dốc. Với một đại lượng trơn tru $f$ bất kì ở gần điểm $x_0$, cùng các bước ấy cho
$$ f(x_0 + \Delta x) \approx f(x_0) + \frac{\mathrm{d}f}{\mathrm{d}x}\,\Delta x + \frac{1}{2}\,\frac{\mathrm{d}^2f}{\mathrm{d}x^2}\,(\Delta x)^2, $$ {#eq:apx-second}
với cả hai đạo hàm lấy tại $x_0$. Tổng có đủ mọi số hạng gọi là [chuỗi Taylor]{.idx} của $f$. Khi nào nó cho lại đúng $f$, và sau mỗi số hạng phần còn lại lớn bao nhiêu, bạn sẽ thấy trong Tập math3:N1.

Đây là các đường cong của @fig:apx-tangent-table với thêm một số hạng. Cột cuối cho biết vẫn còn thiếu gì.

| Đường cong | Tiếp tuyến và thêm một số hạng | Số hạng tiếp theo |
| --- | --- | --- |
| $\mathrm{e}^x$ | $1 + x + \tfrac{1}{2}x^2$ | $+\tfrac{1}{6}x^3$ |
| $\ln(1+x)$ | $x - \tfrac{1}{2}x^2$ | $+\tfrac{1}{3}x^3$ |
| $\sqrt{1+x}$ | $1 + \tfrac{1}{2}x - \tfrac{1}{8}x^2$ | $+\tfrac{1}{16}x^3$ |
| $1/(1+x)$ | $1 - x + x^2$ | $-x^3$ |
| $\sin x$ | $x$ | $-\tfrac{1}{6}x^3$ |

Hàm sin không có số hạng bình phương. Độ cong của nó tại không bằng không, nên chỉ tiếp tuyến đã làm được việc của hai số hạng. Vì thế $\sin x \approx x$ mới tốt đến vậy trong @fig:apx-range-strips.

## Kẹp giữa hai tổng {#sec:apx-between}

Đường thẳng quá thấp, còn với ba số hạng thì giá trị quá cao. Đó không phải là tình cờ. Cách lập luận "bên nào tăng nhanh hơn" ở @der:apx-tangent lại dùng được, và mỗi lần nó dùng kết quả của lần trước.

::: derivation der:apx-bound (Giới hạn cho ba số hạng)
Viết $u = kt > 0$, và gọi độ lệch mới là $M$:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ M = 1 - u + \frac{u^2}{2} - \mathrm{e}^{-u}. $$
Tại $u = 0$, nó bằng không. Độ dốc của nó là $-1 + u + \mathrm{e}^{-u}$. Đó là một người quen cũ: độ lệch giữa đường cong và tiếp tuyến của nó. Từ @eq:apx-gap ta biết nó lớn hơn không và nhỏ hơn $u^2/2$.

Vậy $M$ tăng, và nó lớn hơn không. Nhưng nó tăng chậm hơn $u^3/6$, đại lượng có độ dốc $u^2/2$ và cũng bắt đầu từ không. Gộp lại:
$$ 0 \;<\; 1 - u + \frac{u^2}{2} - \mathrm{e}^{-u} \;<\; \frac{u^3}{6}. $$ {#eq:apx-three}
:::

Làm như thế với kết quả này, bạn được bốn số hạng với giới hạn $u^4/24$, lần này thì quá thấp. Cứ thế mãi không dừng. Các tổng nhảy qua giá trị đúng, từ bên này sang bên kia, và chúng lệch ít hơn số hạng tiếp theo.

Với nhà hoá học, điều này quý hơn chính chuỗi ấy. Bạn chỉ cần hai tổng liền nhau, và giá trị đúng nằm ở giữa. Sau 100 ngày, ba số hạng nói 0,6245 và bốn số hạng nói 0,6036. Vậy phần còn lại nằm giữa hai số đó, và chẳng ai phải hỏi máy tính bỏ túi về $\mathrm{e}^x$. Năm số hạng nói 0,6062, và khoảng kẹp chỉ còn rộng 0,0026.

::: example ex:apx-series (Tính tay $\mathrm{e}^{-1}$)
Sau một thời gian sống trung bình, còn lại phần $\mathrm{e}^{-1}$. Các số hạng là $1$; $1$; $\tfrac{1}{2}$; $\tfrac{1}{6}$; $\tfrac{1}{24}$; $\tfrac{1}{120}$, với dấu đổi luân phiên. Cộng từng số một:
$$ 1, \quad 0, \quad \qty{0.5}{}, \quad \qty{0.3333}{}, \quad \qty{0.3750}{}, \quad \qty{0.3667}{}. $$
@fig:apx-zigzag vẽ chúng. Giá trị đúng nằm giữa hai số cuối, nên nó là 0,37 với hai chữ số tốt. Máy tính bỏ túi nói 0,3679.

*Một nửa thời gian.* Với $\mathrm{e}^{-0{,}5}$, các số hạng là $1$; $0{,}5$; $0{,}125$; $0{,}0208$; $0{,}0026$, và các tổng là 1; 0,5; 0,625; 0,6042; 0,6068. Giá trị đúng là 0,6065. Sau năm số hạng bạn có ba chữ số tốt, vì bước nhỏ đi một nửa thì luỹ thừa bậc năm của nó nhỏ đi 32 lần.
:::

::: figure fig:apx-zigzag {fig=f1-12-zigzag width=1}
Các tổng của $\mathrm{e}^{-1}$ và của $\mathrm{e}^{-0{,}5}$, thêm dần từng số hạng. Các đường nét đứt là giá trị đúng. Bước nhảy nào cũng quá đà, nhưng mỗi lần một ít hơn.
:::

Các bước nhảy gợi ra một quy tắc để dùng hằng ngày. *Số hạng đầu tiên mà bạn bỏ đi cho biết độ lớn của sai số.* Khi dấu đổi từ số hạng này sang số hạng kế tiếp và các số hạng nhỏ dần, đó là một giới hạn thật sự, như trong @eq:apx-three. Khi mọi dấu đều giống nhau, như trong $\mathrm{e}^{0{,}5}$, sai số lớn hơn số hạng đầu tiên còn thiếu một chút. Khi ấy hãy lấy gấp đôi số hạng đó, và với $x$ nhỏ thì bạn yên tâm.

@fig:apx-repair xếp các lần sửa ở 100 ngày thành từng hàng, hàng này dưới hàng kia.

::: figure fig:apx-repair {fig=f1-12-repair width=1}
Mỗi số hạng làm được gì cho nguồn polonium ở 100 ngày. Mỗi thanh cho thấy tổng còn cách giá trị đúng bao xa, về bên trái khi nó quá thấp. Ba hàng cuối được vẽ lại ở bên phải, phóng to 20 lần.
:::

Tổng dài hơn đưa bạn đi xa thêm được bao nhiêu? Trong @ex:apx-polonium, đường thẳng dùng được 27 ngày với sai số dưới 1 phần trăm. Ba số hạng dùng được 71 ngày. Thế là tốt, nhưng ít hơn điều bạn có thể đã mong. Thêm một số hạng thì được thêm nhiều *chữ số* ở gần điểm ấy, nhưng *phạm vi* không rộng ra bao nhiêu.

Hãy lấy $kt = 5$ làm lời cảnh báo. Các tổng bắt đầu bằng 1; −4; 8,5; −12,3 và 13,7, còn giá trị đúng là 0,0067. Các số hạng lớn lên trước khi nhỏ đi, và bạn cần 20 số hạng để sai số xuống dưới 1 phần trăm. @eq:apx-three vẫn đúng, nhưng giới hạn $5^3/6 = 21$ chẳng giúp được ai. Cả ý tưởng này chỉ dùng được khi $x$ nhỏ. Nếu ở xa điểm ấy, hãy chọn một điểm khác.

## Vì sao liên kết là một lò xo {#sec:apx-bond}

Bây giờ hãy nhìn một nơi mà số hạng thứ nhất hoàn toàn vắng mặt. Trong @fig:bon-valley-of-two-atoms bạn đã thấy năng lượng của hai nguyên tử hydrogen ở từng khoảng cách giữa hai hạt nhân. Ở 74 pm có một điểm thấp nhất, và phân tử nằm ở gần đó. Ở đấy, cái gì thay được cho đường cong?

Tại điểm thấp nhất, độ dốc bằng không (@sec:slo-flat). Vậy trong @eq:apx-second, số hạng ở giữa biến mất. Ta tính năng lượng $E$ từ đáy thung lũng và gọi độ dãn là $x$. Khi đó độ cao cũng bằng không, và chỉ còn một số hạng:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ E \approx \frac{1}{2}k_\mathrm{s}x^2, \qquad k_\mathrm{s} = \frac{\mathrm{d}^2E}{\mathrm{d}x^2} \text{ tại điểm thấp nhất}. $$ {#eq:apx-spring}
Đó là năng lượng của một lò xo khi bạn kéo dãn nó thêm $x$. Con số $k_\mathrm{s}$, độ cong của thung lũng, là độ cứng của lò xo. Chữ s là chữ đầu của từ tiếng Anh *spring*, nghĩa là lò xo, vì $k$ đã có việc khác trong chương này. @fig:apx-bond-well vẽ parabol vào thung lũng của hydrogen.

::: figure fig:apx-bond-well {fig=f1-12-bond-well width=1}
(a) Năng lượng của hai nguyên tử hydrogen, tính từ điểm thấp nhất, và parabol có cùng độ cong. (b) Phần thấp nhất, phóng to. Đường xám là năng lượng thấp nhất mà phân tử có thể có, cao hơn đáy 26 kJ/mol. Năng lượng tính toán [@pachucki2010].
:::

Hãy đọc lại hình lần nữa. Không ai bảo phân tử hydrogen phải là lò xo. *Mọi* thung lũng trơn tru đều là một parabol ở sát đáy. Liên kết trong $\ce{HCl}$, góc trong phân tử nước, một con lắc và một nguyên tử trong tinh thể đều nằm trong thung lũng. Vậy tất cả đều dao động như lò xo, chừng nào chúng chỉ dao động nhẹ. Vì thế Chương 9 mới vẽ được phân tử thành những quả cầu và lò xo.

Một lò xo như thế mạnh đến đâu? Độ cong của đường hydrogen là 0,347 kJ/mol cho mỗi picômét vuông. Với một phân tử, tính theo đơn vị của xưởng thợ, đó là 576 N/m. Nếu treo được một túi 1 kg vào lò xo mạnh cỡ ấy, nó sẽ dài thêm 17 mm. Liên kết không cứng hơn một cái lò xo trong ngăn kéo. Nó dao động nhanh như vậy chỉ vì nguyên tử quá nhẹ.

## Lò xo hết đúng ở đâu {#sec:apx-spring-ends}

@fig:apx-bond-well cũng cho thấy hai đường sớm tách nhau. Sớm đến mức nào? Muốn biết, bạn cần số hạng tiếp theo. Một công thức đơn giản có dáng của thung lũng như thế giúp ta tìm ra nó dễ dàng.

::: derivation der:apx-well (Một thung lũng và parabol của nó)
Lấy một thung lũng sâu $D$ với
<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
$$ E = D\left(1 - \mathrm{e}^{-ax}\right)^2. $$
Ở rất xa về bên phải, $\mathrm{e}^{-ax}$ tiến về không, nên $E$ tiến về $D$: liên kết đã vỡ. Với $x = 0$, nó bằng không. Với $x$ âm, hàm mũ lớn lên rất nhanh, và đó là vách đứng. Công thức này được gọi là [đường cong Morse]{.idx}.

Thay hai số hạng của chuỗi vào, với $u = ax$:
<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
$$ 1 - \mathrm{e}^{-ax} \approx ax - \frac{(ax)^2}{2} = ax\left(1 - \frac{ax}{2}\right). $$
Bình phương lên. Khi $ax$ nhỏ, bình phương của dấu ngoặc vào khoảng $1 - ax$, theo quy tắc ở @ex:apx-percent:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ E \approx D\,a^2x^2\,(1 - ax). $$ {#eq:apx-well}
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
Phần thứ nhất là parabol, với $\tfrac{1}{2}k_\mathrm{s} = Da^2$. Dấu ngoặc cho biết nó sai bao nhiêu: sai một phần bằng $ax$.
:::

::: lean der:apx-well
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra parabol sai về phía nào. Khi kéo dãn, $E$ đúng nằm dưới parabol nhưng nằm trên vế phải của @eq:apx-well. Vậy parabol quá cao, và phần dư ít hơn $ax$ lần chính nó. Khi liên kết bị nén lại, $E$ đúng nằm trên cả hai. Đường cong Morse được đưa vào nguyên như thế, còn một liên kết thật chỉ đi theo nó một cách thô. Lean cũng đã kiểm tra @der:apx-bound, với số số hạng bất kì. Các tổng nhảy qua giá trị đúng từ bên này sang bên kia, và mỗi tổng lệch ít hơn số hạng đầu tiên bị bỏ đi.
:::

Với hydrogen, $D = 458$ kJ/mol, và $k_\mathrm{s} = 0{,}347$ kJ/mol cho mỗi pm² cho $a = \sqrt{k_\mathrm{s}/2D} = 0{,}0195$ mỗi picômét. Vậy $ax$ là $x$ chia cho 51 pm. Dãn 5 pm thì lò xo sẽ sai khoảng một phần mười, và dãn 10 pm thì sai khoảng một phần năm. Bảng sau lấy đường cong thật chứ không lấy công thức:

| Độ dãn $x$, pm | Lò xo, kJ/mol | Liên kết, kJ/mol | Lò xo so với liên kết |
| --- | --- | --- | --- |
| −10 | 17,3 | 21,8 | quá thấp 20 phần trăm |
| −5 | 4,3 | 4,8 | quá thấp khoảng 10 phần trăm |
| +5 | 4,3 | 3,9 | quá cao 11 phần trăm |
| +10 | 17,3 | 14,1 | quá cao 23 phần trăm |
| +40 | 277 | 132 | hơn gấp đôi |

Ước lượng ấy tốt. Ngay cả dấu cũng đúng: liên kết khó nén hơn lò xo của nó, và dễ kéo dãn hơn.

Bây giờ là câu hỏi của cả chương: nhỏ so với cái gì? Hãy nhìn hai hàng đầu của @fig:apx-spring. Phân tử hydrogen không bao giờ nằm yên được ở đáy. Nó có ít nhất 26 kJ/mol, như bạn đã thấy ở @sec:bon-two-numbers. Trên đường cong thật, năng lượng này trải từ 11 pm ở phía ngắn đến 14 pm ở phía dài. Với lò xo thì sẽ là 12 pm ở cả hai phía. Vậy ngay phân tử hydrogen yên tĩnh nhất cũng là một lò xo tồi, sai một phần ba ở chỗ dãn nhất. Các nguyên tử nặng xê dịch ít hơn nhiều, và với chúng thì lò xo thay thế rất tốt.

::: figure fig:apx-spring {fig=f1-12-spring width=1}
Một cặp nguyên tử hydrogen ở bốn khoảng cách, cùng năng lượng mà lò xo đòi và năng lượng mà liên kết đòi. Khoảng cách vẽ đúng tỉ lệ, cỡ của các vòng tròn thì không. Lò xo không bao giờ vỡ. Liên kết thì có.
:::

@fig:apx-spring cho thấy chỗ hết đúng cuối cùng. Lò xo càng dài thì kéo càng mạnh. Liên kết thì buông ra. Độ cứng không cho bạn biết cần bao nhiêu năng lượng để phá liên kết, vì con số này nằm ở rất xa điểm thấp nhất. Tiếp tuyến không biết cả đường cong, và parabol cũng không.

Con lắc kể lại đúng câu chuyện ấy, và bạn thấy được bằng mắt. Lực đưa nó trở về là trọng lượng nhân $\sin\theta$, và gần như cuốn sách nào cũng thay bằng $\theta$. Số hạng còn thiếu là $\theta^3/6$, nên sai số tương đối là $\theta^2/6$. Ở 10°, góc tính bằng radian là 0,1745, và sai số là nửa phần trăm. Ở 30° nó là gần 5 phần trăm. @fig:apx-pendulum vẽ cả hai.

::: figure fig:apx-pendulum {fig=f1-12-pendulum width=1}
(a) Một dao động nhỏ và một dao động lớn của cùng một con lắc. Đường nét đứt thẳng đứng là vị trí lúc đứng yên. (b) Góc $\theta$ lớn hơn sin của nó bao nhiêu phần trăm. Đường nét đứt là ước lượng $\theta^2/6$ lấy từ số hạng đầu tiên còn thiếu.
:::

::: check chk:one-more-term
1. Tìm $\mathrm{e}^{-0{,}2}$ bằng ba số hạng, không dùng máy tính bỏ túi. Giá trị đúng nằm giữa hai số nào?
2. Chuỗi của $\cos x$ bắt đầu bằng $1 - \tfrac{1}{2}x^2$. Nó cho bạn biết hai điều gì về đường cong tại $x = 0$?
3. Bạn cần $\ln(1{,}05)$ với sai số dưới 0,0001. $x - \tfrac{1}{2}x^2$ có đủ không?
4. Hai phân tử có cùng độ cứng $k_\mathrm{s}$. Phá chúng có cần cùng một năng lượng không?
5. Trong một phân tử nóng, liên kết dãn ra nhiều hơn là co lại. Vì thế, tính trung bình, nó dài hơn khoảng cách ở điểm thấp nhất một chút. Với một lò xo hoàn hảo, điều này có đúng không?
:::

Trong mục này, đường cong đã cho sẵn, và ta chọn giữ lại bao nhiêu số hạng. Trong hoá học thường là ngược lại. Một phương trình nằm trên giấy với đủ mọi số hạng, nó khó giải, và bạn muốn vứt bớt một số hạng. Vứt số nào thì được?
