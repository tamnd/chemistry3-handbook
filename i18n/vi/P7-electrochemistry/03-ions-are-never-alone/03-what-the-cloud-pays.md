---
title: Đám mây trả bao nhiêu
source: content/P7-electrochemistry/03-ions-are-never-alone/03-what-the-cloud-pays.md
source_hash: 22602901
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ion ngồi trong đám mây ngược dấu thì ngồi thoải mái. Năng lượng của nó thấp hơn so với trong nước sạch. Thấp hơn bao nhiêu? Bạn có thể nghĩ rằng phải cộng rất vất vả hết điện tích trong làn sương. Thật ra chỉ cần một dòng, vì ta đã có sẵn điện thế.

## Ion cảm thấy gì {#sec:com-what-it-feels}

Điện thế trong @eq:com-cloud thuộc về ion *và* đám mây của nó. Ion không cảm thấy chính mình. Vậy hãy bỏ ion trần đi, và nhìn phần còn lại tại chỗ $r \to 0$:
$$ \frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0}\cdot\frac{\mathrm{e}^{-r/\lambda_\mathrm{D}} - 1}{r} \;\longrightarrow\; -\frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}. $$ {#eq:com-cloud-at-ion}

Hãy đọc vế phải. Đó là điện thế của điện tích $-z_\mathrm{B}e$ ở khoảng cách $\lambda_\mathrm{D}$. *Đối với ion ở giữa, cả làn sương có tác dụng như toàn bộ điện tích của nó nằm trên một mặt cầu ở độ dài Debye.* Bây giờ chữ "bề dày" có một nghĩa thật rõ.

::: figure fig:com-charge-step-by-step {fig=p7-03-charge-step-by-step width=1}
Một ion nhận điện tích của mình thành mười phần bằng nhau. Đám mây lớn lên cùng với nó. Các cột cho thấy đám mây trả lại bao nhiêu cho mỗi phần: ít cho phần đầu, và nhiều nhất cho phần cuối.
:::

Vậy năng lượng là điện tích nhân với điện thế này ư? Chưa phải. Đám mây có ở đó là vì ion có ở đó. Hãy đem điện tích đến từng phần nhỏ (@fig:com-charge-step-by-step). Với phần đầu tiên chưa có đám mây nào, và chẳng có gì được trả lại. Với phần cuối cùng đám mây đã gần đủ. Tính trung bình thì nó đủ một nửa. Vậy năng lượng là *một nửa* của tích ấy. Bạn đã biết số một nửa này từ chỗ giáp ranh tích điện ở Chương 2 và từ mọi tụ điện.

::: derivation der:com-limiting-law (Căn bậc hai) {lean="none: suy ra từ định luật của đám mây"}
Năng lượng điện của một ion trong đám mây của nó là
$$ w = \tfrac12\,z_\mathrm{B}e\cdot\left(-\frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}\right) = -\frac{z_\mathrm{B}^2e^2}{8\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}. $$ {#eq:com-energy}
Một ion được tính ít hơn một thì thế hoá học của nó thấp hơn $RT\ln\gamma_\mathrm{B}$. Ta nói rằng đám mây là lí do *duy nhất*. Khi ấy $\ln\gamma_\mathrm{B} = w/(k_\mathrm{B}T)$, và với cái thước $r_\mathrm{c}$ của @eq:com-reach
$$ \ln\gamma_\mathrm{B} = -z_\mathrm{B}^2\,\frac{r_\mathrm{c}}{2\lambda_\mathrm{D}}. $$ {#eq:com-two-lengths}
Độ dài ở mẫu số tỉ lệ với $1/\sqrt{I_m}$, nên cả biểu thức tỉ lệ với $\sqrt{I_m}$. Với con số của nước ở 25 °C và logarit cơ số mười,
$$ \lg\gamma_\mathrm{B} = -A\,z_\mathrm{B}^2\sqrt{I_m}, \qquad A = \qty{0.510}{}. $$ {#eq:com-limiting}
Ở đây $I_m$ là con số tính theo mol/kg.
:::

@eq:com-two-lengths đáng được nhìn lại lần nữa. Hệ số hoạt độ, cái thừa số lạ lùng trong các bảng, đến từ một nửa tỉ số của hai độ dài (@fig:com-half-of-two-lengths). Độ dài thứ nhất cho biết một điện tích đơn với được xa đến đâu khi phải chống lại nhiệt, 0,715 nm trong nước. Độ dài thứ hai cho biết đám đông đứng xa đến đâu. Chừng nào đám đông còn xa so với tầm với, một ion vẫn được tính gần bằng một.

::: figure fig:com-half-of-two-lengths {fig=p7-03-half-of-two-lengths width=1}
Hai độ dài, vẽ đúng tỉ lệ cho ba dung dịch. Thanh trên là tầm với $r_\mathrm{c}$, thanh dưới là $\lambda_\mathrm{D}$. Một nửa tỉ số của chúng là $-\ln\gamma$ cho một điện tích đơn.
:::

A1 đã cho bạn định luật này với $A = 0{,}509$ và không nêu lí do (@law:act-limiting-law). Đây là lí do. Việc ta tìm được 0,510 không có ý nghĩa gì sâu xa. Hai con số lấy $\varepsilon_\mathrm{r}$ của nước từ hai bảng khác nhau. Không số nào dùng đến phép đo trên một muối. Bạn đưa vào điện tích của electron, nhiệt độ và việc nước làm yếu điện trường. Kết quả là cách muối ăn cư xử trong dung dịch loãng. Lí thuyết năm 1923 này tên là **thuyết Debye-Hückel**.

::: example ex:com-price (Giá của một đám mây)
Ở 0,010 mol/kg, đám mây lấy đi bao nhiêu năng lượng của một mol ion một điện tích? $\gamma$ bằng bao nhiêu?

*Lời giải.* $\ln\gamma = -0{,}715/(2 \times 3{,}045) = -0{,}1174$, nên $\gamma = 0{,}889$. Năng lượng là $0{,}1174\,RT = 0{,}1174 \times 2{,}479 = \qty{0.29}{kJ/mol}$. Số này chưa bằng một phần tám của $RT$.

*Cách thứ hai.* $10^{-0{,}510\times\sqrt{0{,}010}} = 10^{-0{,}0510} = 0{,}889$.
:::

Nó bé tí. Làm chảy một mol nước đá tốn gấp hai mươi lần, 6,01 kJ. Ta nhận ra 0,29 kJ/mol chỉ vì nó nằm ở số mũ. Cái pin ở đầu chương nhận ra nó dưới dạng milivôn.

::: example ex:com-two-and-three (Hai điện tích và ba điện tích)
Hệ số hoạt độ của $\ce{Mg^2+}$ và của $\ce{La^3+}$ ở lực ion 0,010 mol/kg là bao nhiêu?

*Lời giải.* Số mũ của điện tích đơn là −0,1174. Với hai điện tích nó lớn gấp bốn, −0,470, và $\gamma = 0{,}625$. Với ba điện tích nó lớn gấp chín, −1,057, và $\gamma = 0{,}35$.

*Nhìn các con số.* Trong một dung dịch trông như nước máy, một ion có ba điện tích chỉ được tính một phần ba. Ở đây lí thuyết đã đến giới hạn của nó, như bạn đã thấy ở @sec:com-straight-line. Trang sau sẽ sửa 0,35 thành 0,40.
:::

::: figure fig:com-charges-two-and-three {fig=p7-03-charges-two-and-three width=1}
Hệ số hoạt độ của các ion có một, hai và ba điện tích theo định luật giới hạn. Các đường gạch đứt có phần sửa của trang sau, với cỡ 0,50 nm. Số tính ra.
:::

## Không ai có riêng một ion {#sec:com-pairs}

Không có cái lọ nào chỉ đựng $\ce{Na+}$, và không thí nghiệm nào cho $\gamma$ của riêng một loại ion. Cái mà bảng có là số trung bình cho cả muối (@def:act-mean-activity-coefficient). Với một muối có $\nu_+$ ion dương và $\nu_-$ ion âm trong công thức, đó là
$$ \ln\gamma_\pm = \frac{\nu_+\ln\gamma_+ + \nu_-\ln\gamma_-}{\nu_+ + \nu_-}. $$ {#eq:com-mean}
Đưa định luật giới hạn vào đó và dùng điều kiện muối trung hoà, $\nu_+z_+ = \nu_-|z_-|$. Khi ấy tổng các bình phương thành một tích:
$$ \lg\gamma_\pm = -A\,|z_+z_-|\sqrt{I_m}. $$ {#eq:com-limiting-salt}
Hãy thử với $\ce{CaCl2}$: $(1\times4 + 2\times1)/3 = 2$, và $|z_+z_-| = 2$.

## Trở lại cái pin {#sec:com-back-to-the-cell}

Cái pin ở đầu chương có hydrogen ở bên trái và silver chloride ở bên phải. Theo định luật Nernst, viết bằng hoạt độ, sức điện động của nó là
$$ E = E^\circ - \frac{2RT}{F}\ln\frac{m}{m^\circ} - \frac{2RT}{F}\ln\gamma_\pm, $$ {#eq:com-cell}
trong đó $m^\circ$ là 1 mol/kg. Hai phần đầu là ion được tính là một. Phần cuối là chỗ chênh, và lí thuyết cho biết nó lớn bao nhiêu: $\frac{2RT}{F}\cdot\frac{r_\mathrm{c}}{2\lambda_\mathrm{D}}$.

| $m$, mol/kg | đo được, mV | nếu mỗi ion tính là một, mV | chỗ chênh, mV | định luật giới hạn nói, mV |
| --- | --- | --- | --- | --- |
| 0,001 | 579,09 | 577,30 | 1,79 | 1,91 |
| 0,002 | 544,18 | 541,68 | 2,50 | 2,70 |
| 0,005 | 498,40 | 494,59 | 3,81 | 4,27 |
| 0,01 | 464,12 | 458,98 | 5,14 | 6,03 |
| 0,05 | 385,79 | 376,28 | 9,51 | 13,49 |
| 0,1 | 352,33 | 340,66 | 11,67 | 19,08 |

::: figure fig:com-limit-tested {fig=p7-03-limit-tested width=1}
Chỗ chênh của pin theo căn của nồng độ molan. Chấm: số đo [@bates1954]. Đường thẳng: định luật giới hạn, không khớp một con số nào. Ở đầu loãng các chấm nhập vào đường thẳng, ở phía kia chúng rời nó. Đường gạch đứt có thêm cỡ của ion, lấy từ trang sau.
:::

Ở 0,001 mol/kg lí thuyết đúng đến một phần tám milivôn, còn ở 0,1 nó lệch hơn bảy milivôn. "Định luật giới hạn" là một cái tên hay. Nó là *hướng* mà mọi muối đi khi rời giá trị một, chứ không phải cả con đường.

Trong phép thử này có một vòng luẩn quẩn nhỏ, và bạn nên thấy nó. Con số $E^\circ = \qty{222.34}{mV}$ là sức điện động khi $\gamma = 1$. Không ai đo được ở đó. Các tác giả đã kéo dài các điểm của mình về 0 nhờ chính lí thuyết này. Vậy đây là một phép thử không cần $E^\circ$. Hãy lấy hai hàng trừ cho nhau. Từ 0,01 đến 0,001 mol/kg, sức điện động tăng 114,97 mV. Các ion được tính là một sẽ cho $2 \times 59{,}16 = \qty{118.32}{mV}$. Chỗ khác nhau là 3,35 mV. Định luật giới hạn nói 4,12, và với cỡ 0,50 nm bạn được 3,37. Đám mây qua được phép thử.

::: figure fig:com-time-line-1923 {fig=p7-03-time-line-1923 width=1}
Từ Arrhenius đến đám mây chuyển động. Các năm là năm của những bài báo.
:::

Năm 1923 điều này mới đến đâu? Từ hơn ba mươi năm trước, các nhà hoá học đã biết rằng acid mạnh và muối không được tính đủ số của chúng. Nhiều người coi đó là dấu hiệu rằng một phần muối chưa tách ra. Với những ý tưởng của Arrhenius thì đó là một suy nghĩ hợp lí, và với giấm thì nó đúng. Debye và Hückel lật ngược câu hỏi. *Tất cả đã tách ra, và các ion níu giữ lẫn nhau.*

::: check chk:what-the-cloud-pays
1. Vì sao năng lượng chỉ là một nửa của "điện tích nhân điện thế của đám mây"? Hãy nói trong một câu không có công thức.
2. Lực ion lớn lên gấp bốn. $\ln\gamma$ thay đổi thế nào, và $\gamma = 0{,}96$ thì thành bao nhiêu?
3. Trong một chất lỏng có $\varepsilon_\mathrm{r}$ nhỏ hơn, tầm với $r_\mathrm{c}$ dài ra hay ngắn lại? Ở đó định luật cho dung dịch loãng tốt trong một khoảng rộng hơn hay hẹp hơn?
4. Hệ số hoạt độ của một dung dịch $\ce{HCl}$ là 0,80. Một người bạn nói: "Vậy là 20 phần trăm acid chưa tách ra." Hãy nêu một quan sát trong tập này chống lại câu ấy.
:::
