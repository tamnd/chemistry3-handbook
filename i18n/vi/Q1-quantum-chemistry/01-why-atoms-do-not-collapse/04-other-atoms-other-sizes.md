---
title: Nguyên tử khác, kích thước khác
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/04-other-atoms-other-sizes.md
source_hash: 91b8268d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lí thuyết cho đúng một con số thì có thể chỉ là gặp may một lần. Vì vậy ta thay đổi những gì thay đổi được, là điện tích của hạt nhân và khối lượng của hạt, rồi xem thiên nhiên có đi theo không.

## Hạt nhân mạnh hơn {#sec:col-stronger-nucleus}

Cho hạt nhân điện tích $Ze$ và để lại một electron. Chỉ có lực hút thay đổi: $B$ thành $ZB$. Kích thước tốt nhất $2A/B$ nhỏ đi $Z$ lần, và năng lượng $-B^2/(4A)$ lớn lên $Z^2$ lần.

::: example ex:col-helium-ion (Helium còn lại một electron)
$\ce{He+}$, tức nguyên tử helium (heli) đã mất một electron, lớn bao nhiêu, và lấy nốt electron cuối cùng của nó thì tốn bao nhiêu?

$Z = 2$, nên kích thước là $52{,}9/2 = 26{,}5$ pm, và năng lượng là $4 \times 13{,}6 = 54{,}4$ eV. P1 đã tìm được chính con số này từ quy tắc của Bohr (@ex:lin-helium-ion). Lí thuyết chính xác ngày nay cho 54,418 eV [@kramida2024].
:::

::: figure fig:col-charges {fig=q1-01-charge-two-three-four width=1}
Tổng của hai khoản cho ba điện tích. Điểm thấp nhất dời vào trong theo $1/Z$ và dời xuống dưới theo $Z^2$.
:::

Vì sao là $Z^2$ chứ không phải $Z$? Vì electron được lợi hai lần. Ở mỗi khoảng cách, lực hút mạnh gấp $Z$ lần, mà electron lại còn ở gần hơn $Z$ lần.

## Electron nặng hơn {#sec:col-heavier-electron}

Có một hạt giống electron về mọi mặt, trừ một mặt. Muon mang điện tích $-e$ và nặng gấp 207 lần. Nó sống được hai phần triệu giây, rồi biến thành một electron và hai hạt không mang điện [@pdg2024]. Như thế là ngắn, nhưng đủ dài cho một thí nghiệm. Người ta đã tạo ra những nguyên tử gồm một proton và một muon, và đo ánh sáng của chúng bằng laser [@antognini2013].

Trong cái giá, khối lượng nằm ở mẫu số, $A = \hbar^2/(2m)$. Với cùng một căn phòng, muon trả ít hơn 207 lần. Vậy nó phải ở gần hơn 207 lần, tại 0,256 pm, và bị giữ bằng 2,81 keV. (Đó là câu trả lời cho câu hỏi ở trang mở đầu, hay đúng hơn là gần như thế.)

Gần như thôi, vì có một chỗ nhỏ chưa đúng. Ta đã đóng đinh hạt nhân tại chỗ. Proton nặng gấp 1836 lần electron, nên với electron thì cái đinh ấy vô hại. Nhưng nó chỉ nặng gấp 8,9 lần muon. Khi muon sang trái thì proton sang phải.

::: derivation der:col-both-move (Cả hai cùng trả) {lean="none: tổng của hai phân số"}
Hãy nhìn từ điểm ở giữa, là điểm đứng yên. Hai hạt luôn chạy ngược chiều nhau với *cùng* một động lượng $p$. Hạt nào cũng có năng lượng chuyển động của mình, nên cái giá là
$$ \frac{p^2}{2m} + \frac{p^2}{2M} = \frac{p^2}{2}\left(\frac1m + \frac1M\right) = \frac{p^2}{2m_\mathrm{r}}, \qquad m_\mathrm{r} = \frac{mM}{m+M}. $$ {#eq:col-reduced-mass}
Lực hút chỉ phụ thuộc khoảng cách giữa hai hạt. Vậy mọi thứ giữ nguyên như cũ, chỉ cần lấy *khối lượng rút gọn* $m_\mathrm{r}$ thay cho $m$, và hiểu $r$ là khoảng cách giữa hai hạt.
:::

::: example ex:col-muon (Một proton với một muon)
*Khối lượng.* Lấy khối lượng electron làm đơn vị, $m_\mathrm{r} = 206{,}77 \times 1836{,}15/(206{,}77 + 1836{,}15) = 185{,}8$.

*Kích thước.* $52{,}92/185{,}8 = 0{,}285$ pm. Nguyên tử này nhỏ hơn hydrogen 186 lần. Nó vẫn còn lớn gấp 340 lần proton nằm trong nó, có bán kính 0,84 fm. Con số ấy đến từ ánh sáng của chính những nguyên tử này [@antognini2013].

*Năng lượng.* $185{,}8 \times 13{,}606 = 2528$ eV. Ánh sáng của một nguyên tử như thế là tia X.
:::

::: figure fig:col-muon {fig=q1-01-muon-and-electron width=1}
Hydrogen, và nguyên tử có muon thế chỗ electron. Bên trái, cả hai vẽ cùng tỉ lệ, và nguyên tử thứ hai chỉ là một chấm. Bên phải là chấm ấy phóng to 186 lần.
:::

Với chính hydrogen, chỉnh sửa này nhỏ, nhưng bạn thấy được nó. $m_\mathrm{r}$ bằng $1836{,}15/1837{,}15$ khối lượng của electron. Năng lượng từ 13,6057 giảm còn 13,5983 eV. Đó chính là 0,007 eV còn dư trong @fig:col-found-measured.

::: check chk:sizes-by-hand
1. $\ce{Li^2+}$ lớn bao nhiêu, và electron cuối cùng của nó có giá bao nhiêu?
2. Một proton và một antiproton (phản proton) giữ lấy nhau. Chúng có cùng khối lượng. $m_\mathrm{r}$ bằng bao nhiêu?
3. Không dùng máy tính, hãy xếp bốn nguyên tử trong @fig:col-check-heavy từ lớn nhất đến nhỏ nhất.
:::

::: figure fig:col-check-heavy {fig=q1-01-check-heavy-brother width=1}
Dùng cho câu 3 của phần tự kiểm tra. Bốn nguyên tử, mỗi nguyên tử gồm hai hạt. Trong hình chúng vẽ bằng nhau, và điều đó không nói lên gì cả.
:::

## Hạt nhân nhẹ bằng electron {#sec:col-positron}

Positron là phản hạt của electron, mang điện tích $+e$ và có cùng khối lượng. Trước khi huỷ nhau, hai hạt có thể tạo thành một nguyên tử, gọi là *positronium*. Hạt nào là hạt nhân? Không hạt nào cả. Chúng chạy quanh điểm ở chính giữa hai hạt (@fig:col-positron).

::: figure fig:col-positron {fig=q1-01-positron-as-a-nucleus width=0.9}
Hai hạt nặng bằng nhau. Điểm đứng yên nằm ở chính giữa, và cả hai trả cùng một giá.
:::

Ở đây $m_\mathrm{r} = \tfrac12 m_\mathrm{e}$. Vậy khoảng cách là $2 \times 52{,}9 = 105{,}8$ pm, và năng lượng bằng một nửa của 13,606, tức 6,803 eV. Điều này đã được thử. Người ta đo bước nhảy từ mức thứ nhất lên mức thứ hai bằng laser, và được tần số 1 233 607 216 MHz [@fee1993]. Đổi ra năng lượng thì là 5,102 eV. P1 đã cho thấy bước nhảy này bằng ba phần tư quãng đường đi hẳn ra ngoài, vì các mức đi theo $1/n^2$. Vậy cả quãng là $\tfrac43 \times 5{,}102 = 6{,}802$ eV. Ta có 6,803, chỉ từ hai khoản và một cây bút chì.

::: law law:col-scaling (Một hạt nhân, một hạt nhẹ) {lean="none: suy ra từ der:col-best-size khi thay B bằng ZB và thay khối lượng bằng khối lượng rút gọn"}
Một nguyên tử gồm hai hạt có điện tích $+Ze$ và $-e$, với khối lượng rút gọn $m_\mathrm{r}$, có
$$ \text{kích thước } \frac{a_0}{Z}\cdot\frac{m_\mathrm{e}}{m_\mathrm{r}} \qquad \text{và năng lượng } -\qty{13.606}{eV}\cdot Z^2\cdot\frac{m_\mathrm{r}}{m_\mathrm{e}}. $$ {#eq:col-scaling}
Điều này đúng chừng nào tốc độ còn thấp hơn nhiều so với tốc độ ánh sáng, và hạt nhân còn nhỏ hơn nhiều so với nguyên tử.
:::

::: figure fig:col-scale-any {fig=q1-01-scale-any-atom width=1 interactive=scale-any-atom}
Hãy chọn điện tích và hai khối lượng. Đường cong dời đến điểm thấp nhất mới. Hãy tìm một ion có một electron, giữ electron ấy chặt như proton giữ muon.
:::

## Chỗ đường thẳng bắt đầu cong {#sec:col-line-bends}

Hãy đọc lại câu cuối của định luật. Electron nhanh đến đâu? Tại điểm thấp nhất, năng lượng chuyển động của nó là $Z^2 \times 13{,}6$ eV, và từ $\tfrac12 m_\mathrm{e}v^2$ bạn được
$$ v = \frac{Z}{137}\,c. $$ {#eq:col-speed}
Trong hydrogen, tốc độ này chưa bằng một phần trăm tốc độ ánh sáng $c$. Trong argon (agon) còn một electron, nó là 13 phần trăm. Ở lớp trong cùng của vàng (gold), $Z$ = 79, nó là 58 phần trăm (@fig:col-speed).

::: figure fig:col-speed {fig=q1-01-speed-against-light width=0.8}
Tốc độ tại điểm thấp nhất, tính theo phần của tốc độ ánh sáng, cho hạt nhân có một electron. Đường thẳng là @eq:col-speed. Từ chừng một nửa trở lên thì bạn không nên tin nó.
:::

Hạt chạy nhanh không theo $p^2/(2m)$. Điều đó lộ ra trong ánh sáng. Nếu định luật đúng mãi mãi thì năng lượng chia cho $Z^2$ phải như nhau ở mọi nguyên tử. Trong @fig:col-over-z, lúc đầu nó gần như không đổi, rồi nó đi lên. Ở argon, nó cao hơn chừng nửa phần trăm, mà các chấm được đo chính xác hơn thế nhiều. Vậy ở đây bạn *nhìn thấy* công thức có giới hạn, và thấy nhờ ánh sáng của những nguyên tử chỉ còn một electron. Trong bài thực hành với số liệu của chương này, bạn sẽ tự tìm ra điều ấy. Bộ sách Q trở lại chuyện này trong tập Q6.

::: figure fig:col-over-z {fig=q1-01-energies-over-z-squared width=0.9}
Năng lượng của bước nhảy từ mức 1 lên mức 2, chia cho $Z^2$. Các chấm là số đo của tám nguyên tử, còn đường cong lấy từ lí thuyết đầy đủ [@kramida2024]. Đường nằm ngang là @eq:col-scaling.
:::

::: check chk:other-atoms-other-sizes
1. Một nguyên tử có kích thước bằng của hydrogen chia cho 3, và có một electron. Năng lượng của nó là bao nhiêu?
2. Muon nặng hơn, vậy vì sao nguyên tử có muon lại nhỏ hơn?
3. Hạt nhân deuterium (đơteri) nặng gấp đôi proton. Nguyên tử ấy lớn hơn hay nhỏ hơn hydrogen thường? Chênh nhau có nhiều không?
4. Với $Z$ nào thì @eq:col-speed cho đúng tốc độ ánh sáng? Bạn nghĩ gì về điều đó?
:::

Từ positronium đến argon, hai khoản đều biết đường đi. Còn chúng không biết điều gì?
