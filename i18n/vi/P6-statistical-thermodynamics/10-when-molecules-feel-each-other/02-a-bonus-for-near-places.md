---
title: Phần thưởng cho những chỗ ở gần
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/02-a-bonus-for-near-places.md
source_hash: 23e13a18
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chỗ đã có người ngồi được tính là không. Một chỗ ở xa được tính là một. Còn một chỗ mà nguyên tử kia hút tới thì được tính là bao nhiêu?

## Hai hạt cườm trên một vòng {#sec:vir-ring}

Hãy lấy mười chỗ trên một vòng, một hạt cườm xanh và một hạt cườm đỏ. Chúng không ngồi chung một chỗ được. Khi chúng ngồi cạnh nhau, năng lượng thấp hơn ở những chỗ khác một lượng nhỏ $\varepsilon$. Cái tổng theo mọi cách lớn bao nhiêu?

Một trạng thái có năng lượng $E$ được tính là $\mathrm{e}^{-E/(kT)}$, như ở Chương 3. Năng lượng của hai hạt cạnh nhau là $-\varepsilon$, nên một cách như thế được tính là $\mathrm{e}^{+\varepsilon/(kT)}$. Con số này *lớn hơn* một. Với argon, ta sẽ tìm ra $\varepsilon/k = 93$ K. Ở 150 K, điều đó cho $\mathrm{e}^{93/150} = 1{,}86$.

Hãy đặt hạt xanh vào một chỗ nào đó. Hạt đỏ có mười chỗ:

- chỗ của hạt xanh: được tính là 0;
- hai chỗ ở hai bên: mỗi chỗ được tính là 1,86;
- bảy chỗ còn lại: mỗi chỗ được tính là 1.

Cộng lại được $0 + 3{,}72 + 7 = 10{,}72$. Hạt xanh có mười chỗ, nên cái tổng là $10\times10{,}72 = 107{,}2$. Hai điểm không có kích thước và không hút nhau thì có 100.

::: figure fig:vir-bonus {fig=p6-10-room-with-a-bonus width=1}
Mỗi chỗ được tính là bao nhiêu đối với nguyên tử thứ hai, ở 150 K. Trong nguyên tử: không. Ngay bên cạnh: 1,86. Xa hơn: một. Ở dưới là cái vòng trong bài, trải ra thành một đường thẳng.
:::

*Vậy lực hút không lấy bớt gì của các cú va vào thành bình. Nó thay đổi phép đếm các chỗ.* Tập P1 kể chuyện này như một cái kéo giật vào nguyên tử sắp va vào thành, và hình ảnh ấy không sai. Nhưng đếm thì dễ làm cho đúng hơn.

Hãy so từng chỗ với một. Chỗ đã có người ngồi mất 1. Mỗi chỗ bên cạnh được thêm 0,86. Tính gộp là $-1 + 2\times0{,}86 = +0{,}72$, và chính con số này đứng sau số 10 trong 10,72.

::: example ex:vir-ring-cold-and-hot (Vẫn cái vòng ấy, nóng hơn)
Ở nhiệt độ nào thì phần gộp ấy biến mất? Hai chỗ bên cạnh phải được thêm mỗi chỗ 0,5, nên $\mathrm{e}^{\varepsilon/(kT)} = 1{,}5$. Với $\varepsilon/k = \qty{93}{K}$
$$ T = \frac{\qty{93}{K}}{\ln\qty{1.5}{}} = \qty{229}{K}. $$
Ở nhiệt độ này, hai hạt cườm có tổng bằng 100, như thể chúng là hai điểm. Ở vòng lạnh hơn, những chỗ gần thắng, còn ở vòng nóng hơn, chỗ đã có người ngồi thắng.

*Nhìn lại.* Ở 229 K, các hạt cườm vẫn có kích thước, và chúng vẫn hút nhau. Hai điều ấy chỉ triệt tiêu nhau trong cái tổng.
:::

## Năng lượng của một cặp {#sec:vir-pair-energy}

Nguyên tử thật không ngồi trên những chỗ có đánh số. Chúng cách nhau một khoảng $r$ bất kì. Vì thế năng lượng của một cặp là một đường cong.

::: definition def:vir-pair-potential (Thế tương tác cặp) {concept=pair-potential lean="none: một định nghĩa, không có gì để chứng minh"}
**Thế tương tác cặp** $u(r)$ là năng lượng của hai phân tử ở khoảng cách $r$, trừ đi năng lượng của chúng khi ở xa nhau. Nó âm ở nơi hai phân tử hút nhau. Với các phân tử không tròn, đó là giá trị trung bình theo mọi hướng.
:::

@fig:vir-pair-curve có một đường cong cho argon. Dạng của nó là dạng mà Tập P1 đã dùng (@mod:sti-well), còn hai con số của nó lấy từ chín điểm, như Mục 4 sẽ kể. Hãy so độ sâu của thung lũng với năng lượng của nhiệt. Ở 300 K, nó chỉ bằng bốn phần mười của $kT$. Hai nguyên tử gặp nhau thì không ở lại với nhau. Chúng chỉ ghé qua nhau nhiều hơn một chút so với ngẫu nhiên.

::: figure fig:vir-pair-curve {fig=p6-10-pair-curve-of-argon width=1}
Năng lượng của hai nguyên tử argon theo khoảng cách giữa hai tâm, chia cho $k$. Đường cong là phép khớp của chính chúng tôi ở Mục 4. Các đường gạch là $kT$ ở 100 K và 300 K, vẽ thành độ cao tính từ đáy thung lũng.
:::

Bây giờ hãy cho mỗi khoảng cách thừa số của nó, $\mathrm{e}^{-u(r)/(kT)}$. @fig:vir-factor vẽ thừa số này ở ba nhiệt độ. Bên trong bức tường nó bằng 0. Trong thung lũng nó lớn hơn 1, và chất khí càng lạnh thì nó càng lên cao. Ở xa nó bằng 1.

::: figure fig:vir-factor {fig=p6-10-factor-at-each-distance width=1}
Một chỗ ở khoảng cách $r$ được tính là bao nhiêu, ở 100, 300 và 700 K. Bức tường gần như giống nhau ở cả ba nhiệt độ. Phần thưởng thì không.
:::

Với chất khí, ta muốn so mỗi chỗ với "một". Vậy hãy trừ đi một. Phần còn lại bằng không ở hầu hết mọi nơi. Kí hiệu của nó là $f(r)$:
$$ f(r) = \mathrm{e}^{-u(r)/(kT)} - 1. $$ {#eq:vir-f}
@fig:vir-from-energy vẽ bước đi từ năng lượng đến $f(r)$. Bức tường dốc cao vô tận biến thành một cái hố sâu đúng bằng một. Thung lũng biến thành một ngọn đồi.

::: figure fig:vir-from-energy {fig=p6-10-from-energy-to-f width=1}
Trái: năng lượng của cặp. Phải: thừa số trừ một, ở 300 K. Bức tường đã thành một cái hố, và thung lũng đã thành một ngọn đồi.
:::

## Cái tổng theo mọi chỗ {#sec:vir-sum-over-places}

Với cả chất khí, ta cần cái tổng theo mọi trạng thái của mọi nguyên tử. Năng lượng có hai phần: một phần của chuyển động bay, phần kia của các chỗ. Chuyển động bay không hỏi nguyên tử ở đâu, nên các trạng thái của nó nhân với các chỗ (@law:prt-product). Với các điểm, các chỗ cho thừa số $V$ cho mỗi nguyên tử, và cho tất cả là $V^N$ (@law:mon-q). Bây giờ các chỗ có năng lượng, và thừa số $V^N$ trở thành một cái tổng có thừa số.

::: definition def:vir-configurational-integral (Tích phân cấu hình) {concept=configurational-integral lean="none: một định nghĩa, không có gì để chứng minh"}
Gọi $U(1, 2, \dots, N)$ là năng lượng của $N$ nguyên tử ngồi ở các chỗ $1, 2, \dots, N$. **Tích phân cấu hình**
$$ Z = \int\mathrm{d}V_1\int\mathrm{d}V_2\cdots\int\mathrm{d}V_N\;\mathrm{e}^{-U(1,2,\dots,N)/(kT)} $$ {#eq:vir-z}
đếm các chỗ của mọi nguyên tử, mỗi cách xếp với thừa số của nó. [[partition-function|Tổng thống kê]] của chất khí là
$$ Q = \frac{Z}{N!\,\Lambda^{3N}}. $$ {#eq:vir-q-from-z}
:::

Nếu $U = 0$ ở mọi nơi thì mỗi tích phân cho $V$, và $Z = V^N$. Đó là chất khí của Chương 4. *Mọi điều mới của một khí thực đều nằm trong $Z/V^N$.*

(Ta coi các chỗ như nằm liền nhau, không có khe hở. Được phép làm thế khi bước sóng $\Lambda$ ngắn hơn nguyên tử nhiều. Với argon ở 100 K, nó là 28 pm, còn nguyên tử có 300. Với helium khi lạnh thì không được phép.)

Một cái tổng theo $10^{23}$ chỗ cùng một lúc trông như không có hi vọng. Có hai điều giúp ta. Thứ nhất, ta coi năng lượng của chất khí là tổng năng lượng của các cặp. Thứ hai, chất khí loãng.

::: derivation der:vir-pairs (Chỉ các cặp là đáng kể) {lean="none: tích của các cặp độc lập, đúng cho khí loãng; trong bài có nói điều gì đã bị bỏ qua"}
1. *Hai nguyên tử.* Hãy đặt nguyên tử thứ nhất vào bất cứ đâu. Điều này cho $V$. Với nguyên tử thứ hai, hãy cộng mọi chỗ, mỗi chỗ với thừa số của nó. Nếu chỗ nào cũng được tính là một thì bạn được $V$. Phần còn lại là tổng của $f(r)$:
$$ Z_2 = V\left(V + v_\mathrm{x}\right), \qquad v_\mathrm{x} = \int f(r)\,\mathrm{d}V. $$
2. Ta gọi $v_\mathrm{x}$ là *phần chỗ thêm* của một cặp. Đó là con số 0,72 của cái vòng, bây giờ là một thể tích. Với quả cầu cứng, nó bằng $-\tfrac43\pi d^3$. Khi phần thưởng thắng, nó dương.
3. *Nhiều nguyên tử.* Vậy mỗi cặp thay đổi số đếm theo thừa số $1 + v_\mathrm{x}/V$. Có $\tfrac12N(N-1)$ cặp, và đó là $\tfrac12N^2$ khi $N$ lớn. Nếu các cặp độc lập với nhau thì các thừa số nhân với nhau:
$$ \frac{Z}{V^N} = \left(1 + \frac{v_\mathrm{x}}{V}\right)^{N^2/2}. $$
4. Logarit của $1 + x$ là $x$ khi $x$ nhỏ. Vậy
$$ \ln\frac{Z}{V^N} = \frac{N^2v_\mathrm{x}}{2V}. $$ {#eq:vir-ln-z}

*Các cặp có độc lập không?* Không hoàn toàn. Nếu nguyên tử 1 ở gần 2 và 2 ở gần 3 thì 1 không thể ở xa 3. Trong khí loãng, hiếm khi có ba nguyên tử ở sát nhau, và khi ấy sai sót là nhỏ. Nó đi theo bình phương của mật độ, và thuộc về hệ số virial thứ ba (@sec:vir-not-enough).
:::

::: figure fig:vir-pairs-only {fig=p6-10-pairs-only width=1}
Một khí loãng và một khí đặc, mô phỏng. Mỗi đoạn thẳng nối hai nguyên tử ở gần nhau hơn 1,7 lần đường kính. Trong khí loãng chỉ có các cặp. Trong khí đặc, phần lớn nguyên tử thuộc về nhiều cặp.
:::

::: check chk:vir-bonus
1. @fig:vir-check-far có bốn đường cong. Đường nào cũng tự nhận là thừa số của một chỗ ở khoảng cách $r$. Ở xa, thừa số phải bằng bao nhiêu? Những đường nào không thể có?
2. Trên cái vòng, lực hút mạnh gấp đôi, và nhiệt độ cao gấp đôi. Cái tổng thay đổi thế nào?
3. Hai nguyên tử cách nhau 0,32 nm, trên bức tường của @fig:vir-pair-curve. Ở đó thừa số bằng không, hay chỉ nhỏ thôi?
:::

::: figure fig:vir-check-far {fig=p6-10-check-far-away width=0.9}
Cho câu hỏi thứ nhất. Bốn đường cong cho thừa số của một chỗ.
:::

Chất khí có một con số mới, $v_\mathrm{x}$, và đó là tổng của một đường cong theo không gian quanh một nguyên tử. Cộng một đường cong như thế bằng cách nào?
