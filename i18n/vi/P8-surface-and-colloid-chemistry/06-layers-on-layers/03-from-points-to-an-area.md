---
title: Từ các điểm đến một diện tích
source: content/P8-surface-and-colloid-chemistry/06-layers-on-layers/03-from-points-to-an-area.md
source_hash: bbdc51c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương trình BET có hai số chưa biết và một đường cong uốn lượn. Bạn có thể thử hết cặp số này đến cặp số khác cho đến khi đường cong khớp. *Có cách nào tìm ra chúng chỉ bằng cây thước và cây bút chì không?*

## Làm cho nó thẳng {#sec:bet-make-it-straight}

Trong Chương 5 ta đã biến định luật Langmuir thành một đường thẳng (@der:sts-line). Mẹo ấy dùng được cả ở đây. Hãy lấy @eq:bet-equation, lật ngược nó, rồi chuyển $1-x$ sang:

::: derivation der:bet-line (Đường thẳng BET) {lean="none: hai bước biến đổi đại số"}
*Lật ngược.* Một phần $n$ bằng
$$ \frac{1}{n} = \frac{(1-x)(1-x+Cx)}{n_\mathrm{m}\,C\,x}. $$

*Chuyển thừa số.* Nhân cả hai vế với $x/(1-x)$:
$$ \frac{x}{n\,(1-x)} = \frac{1 + (C-1)\,x}{n_\mathrm{m}\,C} = \underbrace{\frac{1}{n_\mathrm{m}C}}_{\text{tung độ gốc}} + \underbrace{\frac{C-1}{n_\mathrm{m}C}}_{\text{độ dốc}}\,x. $$ {#eq:bet-line}

*Trở lại hai con số.* Cộng độ dốc với tung độ gốc thì $C$ mất đi:
$$ n_\mathrm{m} = \frac{1}{\text{độ dốc}+\text{tung độ gốc}}, \qquad C = 1 + \frac{\text{độ dốc}}{\text{tung độ gốc}}. $$ {#eq:bet-two-numbers}
:::

Mọi thứ ở vế trái đều đo được. Mọi thứ ở vế phải làm thành một đường thẳng. Vậy ta tính $y = x/[n(1-x)]$ cho từng điểm, vẽ nó theo $x$, rồi lấy thước (@fig:bet-straight-form).

::: figure fig:bet-straight-form {fig=p8-06-straight-form width=1}
Silica ở dạng thẳng. Giữa 0,05 và 0,30, các điểm nằm trên một đường thẳng. Sau đó chúng đi lên nhanh hơn.
:::

Hãy nhìn xem tung độ gốc lớn bao nhiêu. Nó nhỏ, chỉ 0,022 bên cạnh độ dốc 0,43. Chất rắn nào có $C$ lớn cũng thế. Điều đó có nghĩa là $C$ treo vào một số nhỏ gần 0. *Số chỗ ngồi tính ra thì tốt, vì nó cần một tổng. $C$ tính ra thì kém, vì nó cần một thương với số nhỏ ở mẫu.*

## Mỗi phân tử nitơ một viên gạch {#sec:bet-one-tile}

Ta có số chỗ ngồi mà lại muốn mét vuông. Vậy ta hỏi một phân tử nitơ phủ bao nhiêu nền. Giá trị thường dùng là $a = 0{,}162\ \mathrm{nm^2}$ [@betsi2026].

::: figure fig:bet-one-tile {fig=p8-06-size-of-one-nitrogen width=1}
Các phân tử nitơ nằm cạnh nhau, sát hết mức mà những quả cầu có thể nằm. Mỗi phân tử có một viên gạch 0,162 nm², và do đó có bề rộng 0,43 nm. Nhìn từ trên xuống.
:::

Con số ấy từ đâu ra? Chưa ai đặt một phân tử lên cái cân đo diện tích. Người ta coi lớp này như thể nó là một mẩu chất lỏng, với các phân tử xếp như những quả cầu. Khi đó khối lượng riêng của chất lỏng cho ta viên gạch. Đó là một ý hay, nhưng vẫn chỉ là một ý nghĩ. Trên chất rắn này nitơ có thể nằm, trên chất rắn khác nó có thể đứng. Con số 0,162 là một *quy ước*. Ai cũng dùng cùng một số, nên các kết quả so sánh được với nhau, dù cho tất cả có cùng sai theo một tỉ lệ.

::: theorem thm:bet-area (Từ một lớp đến một diện tích) {lean="none: tích của ba con số"}
Một gam chất rắn có dung lượng đơn lớp $n_\mathrm{m}$ thì có diện tích
$$ A_\mathrm{s} = n_\mathrm{m}\,N_\mathrm{A}\,a. $$ {#eq:bet-area}
Với nitơ và $a = 0{,}162\ \mathrm{nm^2}$, đó là 97,6 m² cho mỗi milimol.
:::

Con số 97,6 đáng để nhớ. Một milimol nitơ, trải dày một lớp, phủ khoảng 100 mét vuông.

::: figure fig:bet-molecules-to-metres {fig=p8-06-molecules-to-metres width=1}
Ba bước từ milimol đến mét vuông. Hãy để ý các luỹ thừa của mười: $1\ \mathrm{nm^2} = 10^{-18}\ \mathrm{m^2}$.
:::

## Tính silica bằng bút chì {#sec:bet-silica-sum}

::: example ex:bet-silica (Diện tích của một gam silica)
*Câu hỏi.* Các điểm giữa $x = 0{,}05$ và 0,30 nằm trong bảng. Silica có diện tích bao nhiêu?

| $x$ | $n$, mmol/g | $x/[n(1-x)]$, g/mmol |
| ---: | ---: | ---: |
| 0,0686 | 1,466 | 0,0502 |
| 0,0892 | 1,631 | 0,0600 |
| 0,1103 | 1,784 | 0,0695 |
| 0,1314 | 1,927 | 0,0785 |
| 0,1534 | 2,063 | 0,0878 |
| 0,1755 | 2,197 | 0,0969 |
| 0,1982 | 2,325 | 0,1064 |
| 0,2388 | 2,539 | 0,1236 |
| 0,2871 | 2,778 | 0,1450 |

*Đoán trước.* Chỗ gập ở đâu đó giữa 1,6 và 2,3 mmol/g. Vậy ta nghĩ sẽ được từ 160 đến 230 m².

*Đường thẳng.* Một chương trình cho độ dốc 0,4288 và tung độ gốc 0,0217 g/mmol, với $R^2 = 0{,}9998$. Nếu dùng thước, hãy lấy điểm đầu và điểm cuối: $(0{,}1450 - 0{,}0502)/(0{,}2871 - 0{,}0686) = 0{,}434$, và tung độ gốc là $0{,}0502 - 0{,}434 \times 0{,}0686 = 0{,}0204$.

*Hai con số.* $n_\mathrm{m} = 1/(0{,}4288 + 0{,}0217) = 2{,}22$ mmol/g, và $C = 1 + 0{,}4288/0{,}0217 = 20{,}8$. Cây thước cho 2,20 và 22.

*Diện tích.* $2{,}22 \times 97{,}6 = 217\ \mathrm{m^2/g}$.

*Kiểm tra.* Tại chỗ gập $x_\mathrm{m} = 1/(1+\sqrt{20{,}8}) = 0{,}18$, và ở đó bảng có 2,2 mmol/g. Hai bên khớp nhau.

*Ý nghĩa.* Một gam có nền rộng bằng một ngôi nhà lớn. Hai điểm và một cây thước chỉ sai 1 phần trăm về diện tích, và sai 7 phần trăm về $C$.
:::

::: figure fig:bet-four-lines {fig=p8-06-sum-in-four-lines width=1}
Cả phép tính trong bốn dòng. Cạnh mỗi mũi tên là phép toán của nó.
:::

Làm sao một gam lại có nhiều nền đến thế? Hạt của nó phải mịn. Một quả cầu có ít diện tích so với khối lượng của nó, trừ khi nó nhỏ.

::: example ex:bet-ball (Các quả cầu phải nhỏ đến mức nào?)
*Câu hỏi.* Những quả cầu silica có khối lượng riêng $\rho = 2{,}2\ \mathrm{g/cm^3}$ và không có lỗ. Chúng rộng bao nhiêu nếu một gam có 217 m²?

*Tính.* Một quả cầu có bề rộng $d$ thì có diện tích $\pi d^2$ và khối lượng $\rho\,\pi d^3/6$. Vậy
$$ A_\mathrm{s} = \frac{6}{\rho\,d}, \qquad d = \frac{6}{\rho A_\mathrm{s}} = \frac{6}{\qty{2.2}{}\times10^{6}\ \mathrm{g/m^3}\times 217\ \mathrm{m^2/g}} = \qty{1.3}{}\times10^{-8}\ \mathrm{m}. $$

*Ý nghĩa.* 13 nm. Những quả cầu cỡ này có thể cho diện tích ấy. Cũng có thể các hạt lớn hơn nhiều và đầy lỗ. Diện tích không nói được là trường hợp nào. Đoạn cuối của đường cong trong @fig:bet-silica-points biết nhiều hơn, và Chương 7 sẽ đọc nó.
:::

Bây giờ bạn thấy cái giá của bề mặt trong chương này. Với mỗi mét vuông, một số liên kết đã bị bỏ ngỏ. Trong thứ bột này, một gam trả giá cho bề mặt của cả một ngôi nhà, còn nitơ chỉ hoàn lại một khoản nhỏ nhất.

::: check chk:bet-area
1. Một chất rắn có độ dốc 0,19 và tung độ gốc 0,010 g/mmol. Tính $n_\mathrm{m}$, $C$ và diện tích.
2. Trong @fig:bet-check-units, ai đó được một diện tích bằng $2\times10^{20}$. Thiếu thừa số nào?
3. Giả sử viên gạch là 0,15 nm² chứ không phải 0,162. Diện tích sẽ thay đổi thế nào, và thứ tự của mười loại bột sẽ thay đổi thế nào?
4. Bạn chia mỗi quả cầu của một thứ bột thành tám quả cầu nhỏ bằng nhau. Diện tích của một gam thay đổi thế nào?
:::

::: figure fig:bet-check-units {fig=p8-06-check-units width=1}
Dành cho câu hỏi 2. Một thừa số đã rơi mất trên đường đi.
:::
