---
title: Tính hỗn hợp
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/03-compute-the-mixture.md
source_hash: 5fe78fcc
translator: agent:vi-2026-12
reviewed_by: ""
---

$K$ cho bạn biết một điều về lúc cuối của phản ứng. Những gì bạn cho vào bình cho biết một điều khác. Hai điều ấy cộng lại là đủ: bạn tính được mỗi thứ có bao nhiêu khi hỗn hợp đã yên. Mục này làm việc đó bốn lần: với một căn bậc hai, với một phương trình bậc hai, bằng cách dò, và bằng một lối tắt mà bạn phải kiểm tra.

## Một bảng với một ẩn {#sec:far-one-unknown}

Một phòng thí nghiệm nung nóng hydrogen và iodine trong một bình cầu kín đến 700 K. Ở nhiệt độ ấy cả hai đều là khí, và chúng tạo thành hydrogen iodide:
$$ \ce{H2(g) + I2(g) <=> 2HI(g)}, \qquad K = 55. $$ {#eq:far-iodide}
Giá trị này là của 700 K, và Chương 7 tìm ra nó từ hai tốc độ đo được [@hinshelwood1929]. Bình bắt đầu với một mol hydrogen và một mol iodine. Lúc cuối trong bình có gì?

Có vẻ như có ba lượng chưa biết. Nhưng chúng buộc vào nhau. Cho $x$ mol hydrogen phản ứng. Khi ấy $x$ mol iodine cũng phản ứng, và $2x$ mol $\ce{HI}$ tạo thành. Số $x$ này chính là độ tiến triển $\xi$ của Chương 1. Hãy viết ra thành ba hàng:

| Lượng, mol | $\ce{H2}$ | $\ce{I2}$ | $\ce{HI}$ |
|:-----------|------:|------:|------:|
| Lúc đầu | 1 | 1 | 0 |
| Thay đổi | $-x$ | $-x$ | $+2x$ |
| Lúc cuối | $1 - x$ | $1 - x$ | $2x$ |

Trong tiếng Anh, ba hàng này thường được gọi là *initial*, *change* và *equilibrium* (ban đầu, thay đổi, cân bằng), nên đây là một [bảng ICE]{.idx}. Hàng giữa luôn theo các hệ số. Hàng cuối là tổng của hai hàng trên, và nó chỉ có một ẩn.

::: derivation der:far-ice-table (Lúc cuối từ lúc đầu)
Lúc cuối, thương số phải bằng $K$. Bình có thể tích $V$, và mỗi nồng độ là một lượng chất chia cho $V$. Trên có hai thừa số và dưới cũng có hai, nên $V$ triệt tiêu, và ta có thể đặt thẳng các lượng chất vào:
$$ \frac{(2x)^2}{(1 - x)(1 - x)} = 55. $$
Cả hai vế đều là bình phương. Hãy lấy căn. Mọi lượng chất đều dương, nên ta cần căn dương:
$$ \frac{2x}{1 - x} = \sqrt{55} = \qty{7.416}{}, \qquad x = \frac{\qty{7.416}{}}{2 + \qty{7.416}{}} = \qty{0.788}{}. $$
:::

::: lean der:far-ice-table
**Máy tính đã kiểm tra điều này.** Lean lấy một hằng số $K$ bất kì lớn hơn không và hai lượng bằng nhau $a$ bất kì của hai khí. Khi đó $x = a\sqrt{K}/(2 + \sqrt{K})$, và không có $x$ nào khác giữa 0 và $a$ thoả mãn. Nó cũng kiểm tra rằng một phản ứng có nhiều nhất một lúc cuối cho mỗi lúc đầu, dù phương trình của nó là gì. Ở dưới, trong cùng mục này, có @eq:far-alpha cho khí nâu. Lean cũng đã kiểm tra nó, và cả việc áp suất lớn hơn thì phần bị tách nhỏ hơn. Lean coi các khí là khí lí tưởng.
:::

Vậy lúc cuối bình có 0,212 mol hydrogen, 0,212 mol iodine và 1,575 mol hydrogen iodide. Hãy đặt các con số trở lại để kiểm tra: $1{,}575^2/0{,}212^2 = 55$. Bước cuối này mất mười giây, và nó bắt được phần lớn các lỗi.

Bây giờ hãy bắt đầu từ phía bên kia, với 2 mol $\ce{HI}$ và không có gì khác. Các nguyên tử vẫn như trước. Nếu $y$ mol hydrogen tạo thành thì hàng cuối là $y$, $y$ và $2 - 2y$, và $(2 - 2y)^2/y^2 = 55$ cho $y = 0{,}212$. Bình này kết thúc y như bình đầu. @fig:far-ice-table-bars cho thấy cả hai, và một bình thứ ba.

::: figure fig:far-ice-table-bars {fig=p2-05-ice-table-bars width=1}
Ba bình ở 700 K, lượng chất tính bằng mol. Cột nét đứt là lúc đầu, cột đặc là lúc cuối. Hai bình đầu có cùng số nguyên tử, và chúng kết thúc như nhau.
:::

## Khi căn bậc hai không giúp được {#sec:far-quadratic}

Bình thứ ba nhận một mol hydrogen và hai mol iodine. Lúc cuối có $1 - x$, $2 - x$ và $2x$, và
$$ \frac{(2x)^2}{(1 - x)(2 - x)} = 55. $$ {#eq:far-odd-bulb}
Bây giờ mẫu số không phải là một bình phương. Nhân hai vế với nó rồi thu gọn: $51x^2 - 165x + 110 = 0$. Công thức nghiệm của phương trình bậc hai cho hai kết quả,
$$ x = \frac{165 \pm \sqrt{165^2 - 4 \times 51 \times 110}}{2 \times 51} = \frac{165 \pm \qty{69.17}{}}{102}, $$
là 0,939 và 2,30. Số nào là của bình? Với $x = 2{,}30$ sẽ có $1 - 2{,}30 = -1{,}30$ mol hydrogen. Không bình nào chứa ít hơn không có gì, nên $x = 0{,}939$.

Lúc này hydrogen đã phản ứng đến 94 phần trăm. Với hai lượng bằng nhau thì chỉ 79 phần trăm. Đó là nhờ phần iodine lấy thêm, tuy nó nằm lại trong bình gần như không dùng đến. Người ta hay dùng mẹo này. Nếu một chất đắt và chất kia rẻ, hãy lấy nhiều chất rẻ hơn.

Có phải lúc nào cũng có một kết quả đúng và không bao giờ có hai? @fig:far-root-finding cho thấy vì sao. Cho $x$ tăng từ 0 đến 1, chừng nào còn hydrogen. Trên vạch phân số, $\ce{HI}$ nhiều lên; dưới vạch, hai đơn chất ít đi; nên thương số chỉ có thể tăng. Nó bắt đầu từ không. Khi hydrogen cạn, nó vượt qua mọi giới hạn. Trên đường đi, nó phải qua 55, và chỉ qua một lần. Vậy các lượng lúc đầu và $K$ quyết định lúc cuối. Vì thế bạn đi đến đó bằng cách nào cũng không quan trọng.

::: figure fig:far-root-finding {fig=p2-05-root-finding width=0.8}
Thương số @eq:far-odd-bulb trên đường đi từ $x = 0$ đến $x = 1$. Thang bên trái nhân mười ở mỗi vạch. Đường cong cắt mức $K$ nét đứt đúng một lần.
:::

## Chia đôi rồi nhìn {#sec:far-halving}

Với phần lớn các phản ứng, phương trình cho $x$ khó hơn phương trình bậc hai, và không có công thức nào tiện dùng. Bạn không cần công thức. Bạn biết rằng thương số tăng theo $x$. Vậy hãy đoán điểm giữa, tính $Q_\mathrm{r}$, và xem nó quá nhỏ hay quá lớn. Khi đó bạn biết đáp số nằm trong nửa nào. Lấy điểm giữa của nửa ấy, rồi tiếp tục. Đó là [phương pháp chia đôi]{.idx}.

Trong @fig:far-halving, lần đoán đầu là $x = 0{,}5$. Ở đó $Q_\mathrm{r} = 1/(0{,}5 \times 1{,}5) = 1{,}3$. Số này quá nhỏ, nên đáp số nằm phía trên. Lần đoán sau là 0,75, và cứ thế. Sau sáu lần đoán, đáp số nằm giữa 0,9375 và 0,9531. Mỗi bước giảm một nửa phần chưa biết. Mười bước làm nó nhỏ đi một nghìn lần, và một máy tính bỏ túi có bộ nhớ làm xong trong vài phút. Máy tính thì làm năm mươi bước trước khi bạn kịp chớp mắt, và với mọi phản ứng của chương này nó không cần cách nào khác.

::: figure fig:far-halving {fig=p2-05-halving width=1}
Phương pháp chia đôi cho @eq:far-odd-bulb. Mỗi thanh là phần còn lại sau bước trước, và vạch ngắn là lần đoán tiếp theo. Bên phải là thương số ở đó, để so với 55.
:::

## Phần bị tách {#sec:far-part-split}

Với khí nâu, người ta hỏi một câu khác: bao nhiêu phần của $\ce{N2O4}$ đã tách? Phần ấy gọi là [độ phân li]{.idx} $\alpha$. Nó bằng 0 khi mọi cặp còn nguyên và bằng 1 khi không còn cặp nào. Một áp kế gắn với ống cho biết áp suất tổng cộng $p$, nên ta hãy tìm $\alpha$ từ $K$ và $p$.

::: derivation der:far-alpha (Phần bị tách và áp suất)
Trước khi tách, có một mol $\ce{N2O4}$. Phần $\alpha$ tách ra, nên bây giờ có $1 - \alpha$ mol $\ce{N2O4}$ và $2\alpha$ mol $\ce{NO2}$, tất cả là $1 + \alpha$. Mỗi khí có phần của mình trong áp suất tổng cộng. Ta tính $p$ bằng bar:
$$ p(\ce{N2O4}) = \frac{1 - \alpha}{1 + \alpha}\,p, \qquad p(\ce{NO2}) = \frac{2\alpha}{1 + \alpha}\,p. $$
Đặt chúng vào $K = p(\ce{NO2})^2/p(\ce{N2O4})$. Một thừa số $1 + \alpha$ triệt tiêu, và $(1 + \alpha)(1 - \alpha) = 1 - \alpha^2$:
$$ K = \frac{4\alpha^2}{1 - \alpha^2}\,p, \qquad\text{nên}\qquad \alpha = \sqrt{\frac{K}{K + 4p}}. $$ {#eq:far-alpha}
:::

Ở 25 °C và 1 bar, $\alpha = \sqrt{0{,}148/4{,}148} = 0{,}189$. Đó là cái ống ở những trang đầu, với 3 trong 16 cặp đã tách. Ở 0,1 bar là 0,52, và ở 10 bar là 0,061. Khi khí có nhiều chỗ hơn thì phần bị tách nhiều hơn. @fig:far-alpha-against-pressure cho thấy điều đó ở hai nhiệt độ, và ở nhiệt độ cao hơn có số đo để so.

::: figure fig:far-alpha-against-pressure {fig=p2-05-alpha-against-pressure width=0.8}
Phần bị tách của $\ce{N2O4}$, tính với $K = 0{,}148$ ở 25 °C và $K = 0{,}88$ ở 49,7 °C. Các chấm là số đo của hai anh em Natanson ở 49,7 °C [@nernst1904, p. 440]. Giá trị 0,88 là trung bình của năm số đo này, nên một con số khớp với năm điểm.
:::

## Một lối tắt, và cách kiểm tra nó {#sec:far-shortcut}

Trong Chương 1 có một chiếc hộp với một nghìn phân tử acetic acid, còn gọi là ethanoic acid, và 13 phân tử trong đó đã phân li. Bây giờ bạn tìm được con số này. Trong nước, acid phân li theo
$$ \ce{CH3COOH(aq) <=> CH3COO-(aq) + H+(aq)}, \qquad K = \qty{1.74e-5}{} $$ {#eq:far-acid}
ở 25 °C [@iupac2026]. Một lít giấm loãng có 0,1 mol acid. Hàng cuối của bảng là $0{,}1 - x$, $x$ và $x$, nên
$$ \frac{x^2}{\qty{0.1}{} - x} = \qty{1.74e-5}{}. $$
$K$ nhỏ, nên $x$ sẽ nhỏ. Khi ấy $0{,}1 - x$ gần bằng 0,1. Hãy bỏ $x$ ở chỗ đó đi, và phương trình trở nên dễ: $x^2 = 1{,}74\times10^{-6}$, nên $x = 0{,}0013$. Cứ 1000 phân tử thì 13 phân tử đã phân li.

Bạn đã bỏ đi một thứ, vậy hãy xem bạn có được phép không. Số $x$ bị bỏ là 0,0013, đứng cạnh 0,1, tức là 1,3 phần trăm. Phương trình đầy đủ cho 0,00131, còn lối tắt cho 0,00132. Thế là đủ tốt.

Bây giờ hãy thử như vậy với khí nâu. Nếu $\alpha$ nhỏ thì $1 - \alpha^2$ gần bằng 1, và @eq:far-alpha trở thành $\alpha = \sqrt{K/4p}$. Ở 1 bar nó cho 0,192 thay vì 0,189. Tốt. Ở 0,1 bar nó cho 0,61 thay vì 0,52. Không tốt, và chính kết quả đã nói ra điều đó: 0,61 không phải là số nhỏ. Vậy việc kiểm tra chẳng tốn gì. Hãy dùng lối tắt, nhìn kết quả, và nếu phần bạn bỏ đi lớn hơn vài phần trăm thì quay lại phương trình đầy đủ. @fig:far-shortcut-error cho thấy hai cách tính rời nhau ra sao khi áp suất giảm.

::: figure fig:far-shortcut-error {fig=p2-05-shortcut-error width=0.8}
Phần bị tách của $\ce{N2O4}$ ở 25 °C, với phương trình đầy đủ và với lối tắt. Trên 1 bar, hai đường nằm chồng lên nhau. Xa về bên trái, lối tắt đòi nhiều cặp hơn số cặp đang có.
:::

::: simulation sim:far-mixture (Hỗn hợp nào cũng được) {sim=mixture}
Chương trình làm việc chia đôi thay bạn. Hãy đưa cho nó một phản ứng, $K$ của phản ứng ấy và các lượng lúc đầu, và nó tìm ra lúc cuối, nơi $Q_\mathrm{r} = K$. Nếu bạn không thay đổi gì thì nó lấy một mol $\ce{N2O4}$ ở 25 °C và 1 bar. Mỗi lần chạy còn cần `-out` và tên một thư mục, để nó ghi các đường cong vào đó.

- Cho chương trình ép mạnh hơn với `-p 5`, hoặc nhẹ hơn với `-p 0.1`. Hỗn hợp đi về phía nào?
- Cho nó bắt đầu từ phía bên kia với `-start 'NO2=2'`. Lúc cuối có gì khác?
- Cho nó thêm một khí không tham gia phản ứng, với `-start 'N2O4=1,Ar=3'`. Chạy một lần như thế, và một lần với `-p 0 -v 25`, cách này giữ nguyên thể tích. Vì sao hai kết quả khác nhau?
:::

::: check chk:compute-the-mixture
1. Bạn bắt đầu với 1 mol $\ce{N2}$ và 3 mol $\ce{H2}$ cho $\ce{N2 + 3H2 <=> 2NH3}$. Viết hàng cuối của bảng, và tổng số mol.
2. Một phản ứng $\ce{A <=> B}$ có $K = 3$. Bạn bắt đầu với 1 mol A. Lúc cuối có bao nhiêu B? Còn nếu bạn bắt đầu với 1 mol B?
3. Trong ví dụ có 1 mol hydrogen và 2 mol iodine, một bạn lấy đáp số $x = 2{,}30$. Làm sao chỉ ra trong một dòng rằng nó sai?
4. Ở 0 °C, $K$ của khí nâu là 0,018. Tìm $\alpha$ ở 1 bar, có dùng lối tắt và không dùng.
:::
