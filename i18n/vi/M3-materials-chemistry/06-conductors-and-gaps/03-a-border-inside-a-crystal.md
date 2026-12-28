---
title: Một ranh giới bên trong tinh thể
source: content/M3-materials-chemistry/06-conductors-and-gaps/03-a-border-inside-a-crystal.md
source_hash: ffee9cc7
translator: agent:vi-2026-12
reviewed_by: ""
---
Một mẩu silicon có chất cho là một điện trở. Một mẩu có chất nhận cũng là một điện trở. Bây giờ hãy lấy *một* tinh thể có phần bên trái là loại n và phần bên phải là loại p. Ở ranh giới xuất hiện một điều mới, và nó là trái tim của mọi điốt, mọi pin mặt trời và mọi con chip.

::: definition def:jnc-junction (Lớp tiếp giáp p-n) {concept=p-n-junction lean="none: định nghĩa một vật, không có gì để chứng minh"}
**Lớp tiếp giáp p-n** là ranh giới bên trong một tinh thể, giữa một phần có chất cho và một phần có chất nhận. Các liên kết đi qua nó mà không bị đứt chỗ nào. Chỉ các nguyên tử lạ thay đổi.
:::

Hai mẩu ép vào nhau thì không phải là lớp tiếp giáp. Giữa hai mặt lúc nào cũng có không khí, bụi bẩn và một lớp nguyên tử thiếu hàng xóm. Phải là một tinh thể duy nhất.

## Chuyện gì xảy ra khi hai bên gặp nhau {#sec:jnc-meet}

Ở bên trái, tinh thể có $10^{17}$ electron trong mỗi xentimét khối và gần như không có lỗ trống. Ở bên phải thì ngược lại. Những hạt tải điện rung lắc về mọi hướng sẽ làm gì? Chúng lan ra, như mực lan trong nước. Electron đi lạc sang phải, và lỗ trống đi lạc sang trái. Khi hai thứ gặp nhau, electron rơi vào chỗ trống, và cả hai biến mất (@fig:jnc-two-sides).

::: figure fig:jnc-two-sides {fig=m3-06-two-sides-meet width=1 interactive=two-sides-meet}
Ranh giới của một lớp tiếp giáp trong năm bước, một mô hình có ít hạt. Chấm đặc là electron và vòng tròn là lỗ trống. Các dấu trong ô vuông thuộc về những nguyên tử lạ, và chúng không di chuyển được.
:::

Chúng có đi tiếp cho đến khi hết sạch không? Không, và lí do nằm ở những gì chúng để lại. Bên trái có những chất cho đã mất hẳn electron của mình. Mỗi chất cho ấy là một ion *dương*, bị giữ tại chỗ. Bên phải có những chất nhận thừa một electron, và mỗi chất nhận ấy là một ion *âm*. Vì vậy một điện trường lớn dần lên ngang qua ranh giới. Nó đẩy electron trở lại bên trái và lỗ trống trở lại bên phải. Cứ mỗi hạt tải điện vượt qua, điện trường lại mạnh thêm. Chẳng bao lâu, sức đẩy lại mạnh bằng xu hướng lan ra, và việc vượt qua dừng lại.

Còn lại một lớp mỏng không có hạt tải điện. Chúng tôi gọi nó là *lớp nghèo*. Trong sách khác, bạn gặp *vùng nghèo* hay *vùng điện tích không gian*. "Nghèo" ở đây chỉ có nghĩa là thiếu hạt tải điện. Mọi nguyên tử vẫn ở đó, và các ion trong lớp ấy mang điện tích. Hai điện tích lớn bằng nhau, nên cả tinh thể vẫn trung hoà.

## Bậc ấy cao bao nhiêu? {#sec:jnc-step}

Điện trường ngang qua một lớp thì tạo ra một điện áp trên lớp ấy. Ta tìm được điện áp này bằng một công cụ mà bạn đã có, hàm mũ của Boltzmann (@eq:cha-boltzmann).

::: derivation der:jnc-built-in (Bậc điện áp) {lean="none: áp dụng định luật Boltzmann, một mô hình cho trường hợp ít hạt tải điện"}
*Ta muốn gì.* Điện áp $U_\mathrm{b}$ giữa hai bên khi chưa nối với thứ gì.

*Ý tưởng.* Electron ở bên phải có năng lượng cao hơn một lượng $e U_\mathrm{b}$. Khi cân bằng, hai bên chia nhau electron như Boltzmann nói:
$$ \frac{n_\text{phải}}{n_\text{trái}} = \mathrm{e}^{-eU_\mathrm{b}/k_\mathrm{B}T} . $$

*Đặt vào các con số của hai bên.* Bên trái, mỗi chất cho đã giao một electron, nên $n_\text{trái} = N_\mathrm{D}$. Bên phải có $N_\mathrm{A}$ lỗ trống, và theo @eq:jnc-product thì số electron là $n_\text{phải} = n_\mathrm{i}^2/N_\mathrm{A}$.

*Giải.* Lấy logarit:
$$ U_\mathrm{b} = \frac{k_\mathrm{B}T}{e}\,\ln\frac{N_\mathrm{D}N_\mathrm{A}}{n_\mathrm{i}^{2}} . $$ {#eq:jnc-built-in}

*Nhìn lại.* Nhiều nguyên tử lạ hơn thì bậc cao hơn, nhưng chỉ theo logarit. Ở một bên nhiều gấp mười lần thì thêm 0,06 V. Vùng cấm lớn hơn làm $n_\mathrm{i}$ nhỏ đi rất nhiều, nên làm bậc cao hơn. Hãy giữ điều này cho đèn xanh lam.
:::

Còn lớp ấy rộng bao nhiêu? Hai điều quyết định. Bậc cao thì cần nhiều điện tích ở cả hai bên. Khi có nhiều nguyên tử lạ, một lớp mỏng đã chứa đủ điện tích ấy. Với hai bên có cùng con số $N$, bề rộng là

$$
w = \sqrt{\frac{4\,\varepsilon_\mathrm{r}\varepsilon_0\,U_\mathrm{b}}{e N}} ,
$$ {#eq:jnc-width}

và bạn có thể tự dẫn ra nó ở @exr:jnc-thinner. Ở đây $\varepsilon_\mathrm{r}$ là hằng số điện môi tương đối, với silicon là 11,7 [@wikipediapermittivity2026].

::: example ex:jnc-empty-zone (Lớp nghèo mỏng đến đâu?)
*Một tinh thể silicon có $10^{17}$ chất cho trong một xentimét khối ở bên trái, và cũng chừng ấy chất nhận ở bên phải. Ở 300 K, bậc cao bao nhiêu, và lớp nghèo rộng bao nhiêu?*

*Bậc.* $N_\mathrm{D}N_\mathrm{A}/n_\mathrm{i}^2 = 10^{34}/10^{20} = 10^{14}$, và $\ln 10^{14} = 32{,}2$. Với $k_\mathrm{B}T/e = 0{,}02585$ V, ta được $U_\mathrm{b} = 0{,}83$ V.

*Bề rộng.* Tính theo mét, $N = 10^{23}\ \mathrm{m}^{-3}$. Tử số của phân số là $4 \times 11{,}7 \times 8{,}854 \times 10^{-12} \times 0{,}833 = 3{,}45 \times 10^{-10}$, và mẫu số là $1{,}602 \times 10^{-19} \times 10^{23} = 1{,}602 \times 10^{4}$. Căn của tỉ số ấy là $1{,}47 \times 10^{-7}$ m, tức là 147 nm.

*Tính theo ô mạng.* Ô mạng của silicon rộng 0,543 nm, và $147/0{,}543 = 270$. Vậy lớp nghèo rộng 270 ô mạng.

*Nhìn lại.* Bậc nhỏ hơn vùng cấm 1,12 eV. Nó phải như thế, chừng nào các mức của nguyên tử lạ chưa đầy hết. Và hãy nhìn điện trường: 0,83 V trên 147 nm là trung bình 5,7 triệu vôn trên mỗi mét. Không có tia lửa nào phóng qua, vì quãng ấy quá ngắn.
:::

::: figure fig:jnc-empty-zone {fig=m3-06-empty-zone width=1}
Bề rộng của lớp nghèo trong silicon ở 300 K theo số nguyên tử lạ, bằng nhau ở hai bên. Một mô hình, với luỹ thừa của mười trên cả hai thang.
:::

Bạn có thể đặt một vôn kế vào hai đầu và đọc được 0,83 V không? Không. Nó sẽ chỉ số 0. Bậc thì có đó, nhưng không có gì chảy, vì xu hướng lan ra giữ cho nó cân bằng. Nếu bậc ấy chạy được một đồng hồ đo thì tinh thể sẽ là một viên pin không bao giờ cạn.

## Khi có điện áp {#sec:jnc-with-voltage}

Bây giờ ta nối một nguồn điện vào. Có hai cách nối, và chúng chẳng giống nhau chút nào (@fig:jnc-bands).

*Cực dương ở phía loại p.* Nguồn điện chống lại bậc và làm nó thấp xuống. Lớp nghèo mỏng đi. Nhiều electron hơn có đủ năng lượng để vượt lên bậc, và nhiều lỗ trống hơn đi theo hướng ngược lại. Có dòng điện chạy. Đó là *chiều thuận*.

*Cực dương ở phía loại n.* Bây giờ nguồn điện làm bậc cao lên. Nó kéo các hạt tải điện ra xa ranh giới, và lớp nghèo rộng ra. Với 5 V, lớp nghèo trong ví dụ của ta tăng từ 147 lên 388 nm. Electron ở bên trái không có cơ hội nào trèo lên. Đó là *chiều ngược*.

::: figure fig:jnc-bands {fig=m3-06-bands-before-and-after width=1 interactive=bands-before-and-after}
Hai vùng ngang qua một lớp tiếp giáp: điện áp ngược, không có điện áp, điện áp thuận. Trong hình động, bạn vặn điện áp và thấy bậc, lớp nghèo và dòng điện.
:::

Hãy đọc hình này như đồi và thung lũng. Electron là những viên bi lăn xuống. Lỗ trống thì như bọt khí dưới trần nhà, và chúng nổi lên. Khi không có điện áp, cả hai đều gặp một bậc. Điện áp thuận lấy bậc ấy đi từng chút một.

## Con phố một chiều {#sec:jnc-one-way}

Dòng điện tăng như thế nào? Lúc nào cũng có hai dòng hạt đi qua ranh giới. Dòng nhỏ đi *xuống* bậc. Nó không cần ai đẩy, nên điện áp không làm nó thay đổi. Nó nhỏ vì chỉ gồm vài hạt tải điện nằm ở sai bên. Hãy gọi nó là $I_0$. Dòng lớn đi *lên* bậc, và Boltzmann cai quản nó. Khi không có điện áp, hai dòng bằng nhau. Điện áp thuận $U$ hạ bậc xuống một lượng $eU$ và nhân dòng thứ hai với $\mathrm{e}^{eU/k_\mathrm{B}T}$. Dòng điện là hiệu của hai dòng,

$$
I = I_0\left(\mathrm{e}^{eU/k_\mathrm{B}T} - 1\right) .
$$ {#eq:jnc-ideal}

Đây là lớp tiếp giáp *lí tưởng*, một mô hình. Lớp tiếp giáp thật thường cần một con số từ 1 đến 2 ở dưới điện áp, vì một số cặp gặp nhau ngay trong lớp nghèo [@wikipediashockleydiode2026]. Khi dòng điện lớn, phần còn lại của tinh thể và các sợi dây cũng lấy phần của chúng trong điện áp.

::: figure fig:jnc-one-way {fig=m3-06-one-way-street width=1}
Dòng điện theo điện áp, tính bằng @eq:jnc-ideal, theo đơn vị $I_0$. Về bên phải nó vọt lên. Về bên trái nó dừng ở $-1$, dù bạn kéo mạnh đến đâu.
:::

Trên bàn thí nghiệm, một hàm mũ có nghĩa là gì? Hãy hỏi điện áp nào làm dòng điện lớn gấp mười. Đó là $(k_\mathrm{B}T/e)\ln 10$, và ở 300 K thì nó bằng 59,5 mV. Bạn nhớ một con số gần như thế. Trong một pin điện hoá, 59 mV ứng với một luỹ thừa của mười trong nồng độ. Đó không phải là tình cờ. Trong cả hai trường hợp, một hạt mang một điện tích trèo lên một bậc, và nhiệt quyết định có bao nhiêu hạt lên được.

::: figure fig:jnc-sixty {fig=m3-06-sixty-millivolts width=1}
Phía thuận của @fig:jnc-one-way, với luỹ thừa của mười trên thang đứng. Đường cong thành đường thẳng, và cứ gấp mười lần thì tốn 59,5 mV.
:::

Vậy thêm 0,1 V thì dòng điện lớn gấp 48 lần. Vì thế không ai nối thẳng một điốt vào nguồn điện. Điện áp cao quá một chút thôi, và dòng điện lớn quá năm mươi lần. Trong chiếc đèn nào cũng có một thứ khác quyết định dòng điện: một điện trở hoặc một mạch nhỏ.

::: check chk:jnc-border
::: figure fig:jnc-check-side {fig=m3-06-check-which-side width=1}
Hai lớp tiếp giáp giữa hai sợi dây. Chữ cái cho biết mỗi phần thuộc loại nào, và các dấu cho biết nguồn điện được nối ra sao.
:::

1. Trong hai mạch ở @fig:jnc-check-side, mạch nào có dòng điện chạy? Trong mạch kia, chuyện gì xảy ra với lớp nghèo?
2. Vì sao phía trái của lớp nghèo mang điện dương? Đã có hai dòng hạt vượt qua ranh giới. Với mỗi dòng, hãy nói nó đã làm gì với điện tích ở bên trái.
3. Điện áp thuận của một lớp tiếp giáp lí tưởng ở 300 K tăng từ 0,40 lên 0,52 V. Dòng điện lớn gấp bao nhiêu lần?
4. Chuyện gì xảy ra với bậc khi bạn làm cả hai bên với số nguyên tử lạ nhiều gấp mười?
:::
