---
title: Những chỗ đã có người ngồi
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/01-places-that-are-taken.md
source_hash: 2180ca3d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tắt lực hút đi. Còn lại là một chất khí gồm những quả cầu cứng, và với chất khí này bạn chỉ cần đếm.

## Hai cái que trên mười chỗ {#sec:vir-rods}

Hãy bắt đầu bằng một đường thẳng. Trên đó có mười chỗ nằm cạnh nhau. Một cái que phủ hai chỗ, nên nó nằm được theo chín cách: đầu trái ở chỗ 1, chỗ 2, cứ thế đến chỗ 9. Bạn có hai cái que, một xanh và một đỏ. Có bao nhiêu cách đặt cả hai?

Nếu hai que không để ý đến nhau thì có $9\times9 = 81$ cách. Nhưng chúng không đè lên nhau được. @fig:vir-rods vẽ cả 81 cặp thành các ô. Trong dải tô đậm, hai que sẽ đè lên nhau.

::: figure fig:vir-rods {fig=p6-10-balls-in-one-dimension width=1}
Hai cái que trên một đường có mười chỗ. Trái: một trong các cách. Phải: mỗi ô là một cặp vị trí. Ở 25 ô gạch chéo, hai que sẽ đè lên nhau, và còn lại 56 ô.
:::

Hãy đếm dải ấy. Có chín ô mà que đỏ nằm đúng chỗ que xanh. Có tám ô mà nó lệch một chỗ sang phải, và tám ô mà nó lệch một chỗ sang trái. Vậy mất 25 ô, và còn lại $81 - 25 = 56$.

Hãy nhìn lại dải ấy lần nữa. Với một que xanh ở đâu đó quãng giữa, có *ba* chỗ mà que đỏ không bắt đầu được, dù que xanh chỉ phủ hai chỗ. Dải rộng hơn cái que. Vì sao? Đầu trái của que đỏ phải tránh que xanh ở cả hai phía. Chi tiết nhỏ này lát nữa sẽ cho ta một thừa số bốn.

Với một đường có $n$ chỗ, số cách là $(n-2)(n-3)$. Khi $n = 10$, đó là $8\times7 = 56$, đúng như phải có. Hai điểm không có chiều dài sẽ có $n^2$ cách.

::: example ex:vir-rods-push (Hai cái que đẩy mạnh hơn)
Áp suất bằng $kT$ nhân với độ dốc của logarit của số cách (@der:mon-gas-law). Trên một đường thẳng, đó là độ dốc theo $n$. Hai điểm có $\ln n^2 = 2\ln n$, và độ dốc là
$$ \frac{2}{10} = \qty{0.200}{}. $$
Hai que có $\ln(n-2) + \ln(n-3)$, và độ dốc là
$$ \frac{1}{10-2} + \frac{1}{10-3} = \qty{0.268}{}. $$
Vậy hai que đẩy đầu đường thẳng mạnh hơn 34 %. Không que nào nhanh hơn một điểm. *Chúng có ít cách hơn, và mỗi chỗ mới cho chúng thêm một phần lớn hơn.*
:::

## Một quả cầu không cho ai lại gần {#sec:vir-keep-out}

Bây giờ hãy vào không gian. Một nguyên tử là một quả cầu cứng có đường kính $d$. Hai quả chạm nhau khi hai tâm cách nhau $d$. Vậy tâm của quả thứ hai không vào được bên trong quả cầu có *bán kính* $d$ quanh tâm thứ nhất. @fig:vir-keep-out vẽ quả cầu này. Hãy xoay nó, và bạn thấy phần chỗ cấm lớn hơn nguyên tử rất nhiều.

::: figure fig:vir-keep-out {fig=p6-10-ball-that-keeps-out width=1 interactive=ball-that-keeps-out}
Quả cầu nhỏ là một nguyên tử. Quả cầu lớn là phần chỗ cấm đối với *tâm* của mọi nguyên tử khác. Trong hình động, bạn xoay nó, và đưa nguyên tử thứ hai đi quanh nguyên tử thứ nhất.
:::

Lớn hơn bao nhiêu? Nguyên tử có bán kính $\tfrac12d$, còn quả cầu cấm có bán kính $d$. Bán kính gấp đôi thì thể tích gấp tám. Vậy một nguyên tử đóng lại, đối với nguyên tử kế tiếp, tám lần thể tích của chính mình.

Nhưng đó là chuyện của *hai* nguyên tử. Phần chỗ ấy bị đóng vì cả hai cùng có mặt, và mỗi bên đều có quyền nói "bạn đang cản đường tôi". Nếu chia cho mỗi nguyên tử phần của nó thì được một nửa của tám: bốn lần thể tích của chính nó. @fig:vir-four-times vẽ cách chia số tám.

::: figure fig:vir-four-times {fig=p6-10-four-times-the-ball width=1}
Vì sao là bốn mà không phải tám. Quả cầu cấm có thể tích của tám nguyên tử. Nó thuộc về một cặp, nên mỗi nguyên tử trong cặp chịu trách nhiệm một nửa.
:::

## Đếm chỗ của một chất khí {#sec:vir-count-places}

::: derivation der:vir-hard-balls (Chất khí gồm những quả cầu cứng) {lean="none: tích của nhiều thừa số gần bằng một, trong giới hạn của khí loãng; mô hình là một chất khí gồm những quả cầu cứng"}
Hãy lấy $N$ quả cầu trong thể tích $V$, đặt vào lần lượt từng quả. Mỗi quả đóng phần chỗ $v = \tfrac43\pi d^3$ đối với tâm của những quả đến sau.

1. Tâm thứ nhất có cả thể tích $V$. Tâm thứ hai có $V - v$. Tâm thứ ba có $V - 2v$, cứ thế tiếp. Điều này đúng nếu các quả cầu cấm không chồng lên nhau, nên chất khí phải loãng.
2. Vậy số cách đặt tất cả nhỏ hơn số cách của các điểm, theo thừa số
$$ \left(1 - \frac{v}{V}\right)\left(1 - \frac{2v}{V}\right)\cdots\left(1 - \frac{(N-1)v}{V}\right). $$
3. Lấy logarit. Với $x$ nhỏ, logarit của $1-x$ là $-x$. Vậy bạn cộng $v/V$ nhân với $1 + 2 + \dots + (N-1)$, và tổng này là $\tfrac12N^2$ khi $N$ lớn. Logarit của thừa số là $-\tfrac12N^2v/V$.
4. Áp suất bằng $kT$ nhân với độ dốc của logarit theo $V$. Các điểm cho $N/V$. Thừa số cho $+\tfrac12N^2v/V^2$:
$$ p = kT\left(\frac NV + \frac{N^2v}{2V^2}\right). $$ {#eq:vir-hard-pressure}
5. Lấy một mol, $N = N_\mathrm{A}$ và $V = V_\mathrm{m}$, rồi chia cho $RT/V_\mathrm{m}$:
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{N_\mathrm{A}v}{2}\times\frac{1}{V_\mathrm{m}}. $$
Hãy so với @eq:fug-virial. Con số đứng trước $1/V_\mathrm{m}$ là hệ số virial thứ hai.
:::

::: law law:vir-hard-balls (Những quả cầu cứng) {lean="none: phần dẫn ra ở ngay trước"}
Một chất khí gồm những quả cầu cứng có đường kính $d$ có hệ số virial thứ hai
$$ B = \tfrac23\pi N_\mathrm{A}d^3. $$ {#eq:vir-hard-balls}
Đó là bốn lần thể tích của chính các quả cầu. Nó không phụ thuộc vào nhiệt độ. Ta gọi con số này là $b$.
:::

::: example ex:vir-hard-balls (Kích thước của một nguyên tử argon)
Lấy $d = \qty{0.307}{nm}$. Mục 4 cho biết con số này từ đâu ra. Khi ấy
$$ b = \tfrac23\pi\times\const[6]{N_A}\times(\qty{3.07e-10}{m})^3 = \qty{3.65e-5}{m^3/mol}, $$
tức là 36,5 cm³/mol.

*Nhìn lại.* Một mol khí ở 300 K và 1 bar chiếm 24 943 cm³. Kích thước của các nguyên tử thêm vào đó 36, tức là một phần bảy trăm. Con số này lớn hơn nhiều so với chính các quả cầu, vì chúng chỉ có 9,1 cm³.
:::

Vậy đây là câu trả lời cho câu hỏi ở trước mục này. *Quả cầu cứng khó nén hơn khí lí tưởng, ở mọi nhiệt độ.* Phép đếm không dùng đến năng lượng nào. Cách nào có hai quả đè lên nhau thì đơn giản là mất, dù lạnh hay nóng.

@fig:vir-throw cho thấy cùng phép đếm ấy bằng ngẫu nhiên. Các quả cầu được gieo vào những chỗ ngẫu nhiên trong một cái hộp phẳng. Với 2 quả, 96 trong 100 lần gieo không có quả nào đè lên nhau. Với 8 quả, bốn lần gieo mới được một lần. Với 20 quả, một trăm nghìn lần gieo được chừng ba lần, tính từ hai triệu lần gieo của một chương trình. (Hình chỉ gieo 1000 lần cho mỗi số quả. Nếu bạn thấy một lần gieo đẹp với 20 quả, đó là may.) Mỗi quả cầu mới lấy đi một phần số cách lớn hơn quả đến trước nó.

::: figure fig:vir-throw {fig=p6-10-throw-balls-into-a-box width=1 interactive=throw-balls-into-a-box}
Những quả cầu ở các chỗ ngẫu nhiên, mô phỏng. Hai quả đè lên nhau thì được đánh dấu, và lần gieo ấy không được tính là một cách. Trong hình động, bạn chọn số quả cầu rồi gieo lại.
:::

Phép đếm này đi được bao xa? Bước 1 nói chất khí phải loãng. Trong chất khí đặc, ta mắc hai lỗi. Bước 3 đã bỏ các bình phương, và chúng sẽ làm áp suất tăng. Bước 1 đã lấy đi hai lần những phần chỗ mà hai quả cầu cấm chồng lên nhau, và điều này làm áp suất giảm. Lỗi thứ nhất lớn hơn. @fig:vir-hard-gas so số hạng duy nhất của ta với một chương trình cho 64 quả cầu chuyển động. Khi các quả cầu lấp đầy 5 % chỗ, hai bên khớp nhau đến khoảng 3 %. Ở 30 %, áp suất cao gần gấp đôi số hạng của ta.

::: figure fig:vir-hard-gas {fig=p6-10-hard-ball-gas width=1}
Áp suất của các quả cầu cứng chia cho áp suất của khí lí tưởng, theo phần chỗ mà các quả cầu lấp đầy. Đường liền là @eq:vir-hard-pressure. Các điểm được mô phỏng với 64 quả cầu, mỗi điểm đúng đến khoảng 5 %.
:::

::: check chk:vir-taken
1. Một quả cầu có đường kính gấp đôi quả khác. Phần chỗ mà nó đóng lại đối với một quả cùng loại lớn hơn bao nhiêu? @fig:vir-check-double có hình vẽ.
2. @fig:vir-check-sign có hai khí thực ở cùng một nhiệt độ, và một khí lí tưởng. Khí nào trong hai khí ấy có thể là quả cầu cứng? Làm sao bạn thấy được?
3. Hai *điểm* bay trong cùng một cái bình như hai quả cầu cứng, ở cùng nhiệt độ. Cặp nào có động năng lớn hơn?
:::

::: figure fig:vir-check-double {fig=p6-10-check-double-diameter width=0.9}
Cho câu hỏi thứ nhất. Hai loại quả cầu, với phần chỗ mà mỗi loại đóng lại đối với tâm của quả cùng loại.
:::

::: figure fig:vir-check-sign {fig=p6-10-check-sign width=0.9}
Cho câu hỏi thứ hai. Con số $pV_\mathrm{m}/(RT)$ của ba chất khí theo áp suất.
:::

Quả cầu cứng giải thích được đầu bên phải của @fig:vir-nine-numbers, nơi $B(T)$ ở trên số không và hầu như không đổi. Chúng không giải thích được đầu bên trái. Đếm những chỗ đã mất thì không bao giờ ra −183. Muốn thế, một chỗ phải được tính *nhiều* hơn một.
