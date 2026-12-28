---
title: Sáu đỉnh, sáu tổ hợp
source: content/F7-symmetry-and-group-theory-in-chemistry/11-octahedra/02-six-corners-six-combinations.md
source_hash: 78669056
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến các quả cầu. Mỗi phối tử trong sáu phối tử mang đến một đám mây nhìn vào giữa. Đám mây ấy tròn quanh đường nối đến kim loại. Nó có thể là cặp electron riêng của một phân tử nước hay của ammonia. Đám mây như thế gọi là đám mây σ, và ta viết $\sigma$ kèm chỗ đứng bằng chữ nhỏ: $\sigma_z$ và $\sigma_{-z}$ đứng trên trục $z$, và cứ như thế.

## Ai ở nguyên chỗ? {#sec:oct-six-balls}

::: figure fig:oct-six-balls {fig=f7-11-six-balls-under-moves width=1 interactive=six-balls-under-moves}
Một phép của mỗi lớp có để ít nhất một quả cầu ở nguyên chỗ. Những quả cầu ở nguyên chỗ có một vòng tròn bao quanh.
:::

::: example ex:oct-six-sigma (Dãy số của sáu quả cầu)
Hãy đếm những quả cầu ở nguyên chỗ, cho mười lớp phép.

*Các phép quay.* $E$: cả 6. $C_3$, quanh điểm giữa của một mặt: 0. $C_2'$, quanh điểm giữa của một cạnh: 0. $C_4$ và $C_2$, quanh một đỉnh: 2, là hai quả nằm trên trục.

*Có thêm tâm.* $i$ đổi chỗ các quả cầu đối nhau: 0. $S_6$ không để quả nào yên. Gương $\sigma_\mathrm d$ đi qua hai quả cầu và đi giữa các quả còn lại: 2. $S_4$ không để quả nào yên. Gương $\sigma_\mathrm h$ chứa bốn quả cầu: 4.

Dãy số là 6; 0; 0; 2; 2; 0; 0; 2; 0; 4. Hãy tách nó ra. Với $\mathrm{A_{1g}}$, bạn cộng tất cả, mỗi số nhân với cỡ của lớp:
$$ (6 + 6\cdot2 + 3\cdot2 + 6\cdot2 + 3\cdot4)/48 = 48/48 = 1 . $$
Với $\mathrm{E_g}$ chỉ có $E$, $C_2$ và $\sigma_\mathrm h$ đáng kể, mỗi lớp với số 2: $(12 + 12 + 24)/48 = 1$. Với $\mathrm{T_{1u}}$ bạn được $(18 + 12 - 6 + 12 + 12)/48 = 1$. *Kiểm tra:* $1 + 2 + 3 = 6$. Không còn thừa gì.
$$ \text{sáu đám mây} = \mathrm{a_{1g}} + \mathrm{e_g} + \mathrm{t_{1u}} $$
:::

::: figure fig:oct-one-two-three {fig=f7-11-six-into-one-two-three width=1}
Dãy số của sáu quả cầu, và ba hàng cộng lại thành dãy ấy.
:::

## Vẽ chúng ra {#sec:oct-draw-six}

::: definition def:oct-ligand-group-orbital (Tổ hợp của các phối tử) {lean="none: một tên gọi"}
Một tổ hợp thích ứng đối xứng của các đám mây thuộc mọi phối tử quanh một nguyên tử ở giữa là một **orbital nhóm phối tử**.
:::

::: derivation der:oct-six-combinations (Sáu tổ hợp mà không cần tổng dài) {lean="none: giá trị của sáu hàm ở sáu chỗ, kiểm tra ngay trên trang này"}
**Kim loại chỉ đường.** Kim loại có orbital thuộc cả ba hàng: s là $\mathrm{a_{1g}}$, ba orbital p là $\mathrm{t_{1u}}$, và hai trong các orbital d là $\mathrm{e_g}$. Hãy lấy một orbital và đi đến sáu chỗ của các phối tử. Ở mỗi chỗ, ghi lại giá trị của hàm. Sáu con số ấy là một hình mẫu trên các phối tử.

**Hình mẫu thuộc cùng một hàng.** Một phép đưa hàm đến những chỗ khác, và đưa các phối tử đến chính những chỗ ấy. Vậy hình mẫu làm điều mà hàm làm.

**Các con số,** theo thứ tự $z$, $-z$, $x$, $-x$, $y$, $-y$:

| Hàng | orbital của kim loại | hình mẫu | thừa số để có độ dài 1 |
| ---- | ------ | ------------------ | ---- |
| $\mathrm{a_{1g}}$ | s | 1; 1; 1; 1; 1; 1 | $1/\sqrt6$ |
| $\mathrm{t_{1u}}$ | $\mathrm p_z$ | 1; −1; 0; 0; 0; 0 | $1/\sqrt2$ |
| | $\mathrm p_x$ | 0; 0; 1; −1; 0; 0 | $1/\sqrt2$ |
| | $\mathrm p_y$ | 0; 0; 0; 0; 1; −1 | $1/\sqrt2$ |
| $\mathrm{e_g}$ | $z^2$ | 2; 2; −1; −1; −1; −1 | $1/\sqrt{12}$ |
| | $x^2-y^2$ | 0; 0; 1; 1; −1; −1 | $1/2$ |

**Đó là tất cả.** Hai hình mẫu bất kì trong sáu hình đều vuông góc với nhau: nhân chúng từng chỗ một rồi cộng lại thì được 0. Sáu đám mây làm được sáu tổ hợp độc lập và không hơn. Vậy danh sách đã đủ.
:::

Trong hình mẫu thứ nhất, mọi phối tử cùng một dấu. Nếu bạn nghĩ đám mây là một quả bóng bay, thì nó đang thở: cả sáu phía cùng phồng ra. Trong bộ thứ hai, một phía là cộng và phía đối diện là trừ, và nhìn từ bên ngoài thì orbital p trông đúng như thế.

::: figure fig:oct-breathing {fig=f7-11-breathing-combination width=1 interactive=breathing-combination}
Tổ hợp $\mathrm{a_{1g}}$: sáu dấu giống nhau. Nó gặp orbital s của kim loại.
:::

::: figure fig:oct-opposite-pairs {fig=f7-11-three-opposite-pairs width=1 interactive=three-opposite-pairs}
Ba tổ hợp $\mathrm{t_{1u}}$: cộng trên một phối tử, trừ trên phối tử đối diện. Mỗi tổ hợp gặp một orbital p.
:::

Cặp $\mathrm{e_g}$ mới là cặp thú vị. Hai hình mẫu của nó trông khác nhau chẳng kém gì hai orbital d. Hình thứ nhất dùng cả sáu phối tử, với các cỡ 2 và 1. Hình thứ hai chỉ dùng bốn phối tử. Bạn cũng có thể tìm ra cặp này mà không cần kim loại, bằng tổng trên các phép:

::: example ex:oct-the-pair-of-the-ligands (Cặp tìm từ một phối tử)
Hãy bắt đầu từ $\sigma_z$ và lấy hàng $\mathrm{E}$ với 2; −1; 0; 0; 2 cho 24 phép quay.

*Phối tử đi đến đâu?* Bốn phép quay để nó ở $z$: $E$, hai phép quay một phần tư vòng và một phép nửa vòng quanh $z$. Đặc biểu của chúng cộng lại thành $2 + 0 + 0 + 2 = 4$. Bốn phép quay đưa nó đến $-z$: hai phép nửa vòng $C_2$ quanh $x$ và $y$, và hai phép nửa vòng $C_2'$. Chúng cộng lại thành $2 + 2 + 0 + 0 = 4$. Bốn phép quay đưa nó đến $x$: hai phép $C_3$, một phép $C_4$ và một phép $C_2'$, và chúng cho $-1 - 1 + 0 + 0 = -2$. Ba chỗ còn lại cũng như $x$.

*Tổng* là (4, 4, −2, −2, −2, −2). Bỏ qua một thừa số thì đó là 2; 2; −1; −1; −1; −1.

*Người bạn.* Bắt đầu từ $\sigma_x$ thì được −1; −1; 2; 2; −1; −1. Bắt đầu từ $\sigma_y$ thì được −1; −1; −1; −1; 2; 2. Hiệu của hai dãy này là 0; 0; 3; 3; −3; −3. Thừa số không quan trọng, nên người bạn là 0; 0; 1; 1; −1; −1.
:::

::: figure fig:oct-two-of-e {fig=f7-11-the-two-of-e width=1 interactive=the-two-of-e}
Cặp $\mathrm{e_g}$ của các phối tử, mỗi hình đứng cạnh orbital d mà nó gặp. Quả cầu lớn là phần đóng góp lớn.
:::

## Không có ai cho ba orbital {#sec:oct-nobody}

Hãy so sánh hai danh sách. Các phối tử có $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ và $\mathrm{e_g}$. Kim loại có cả ba tên ấy, và còn có $\mathrm{t_{2g}}$. Ở phía bên kia, không ai mang tên này.

::: proposition prop:oct-no-partner-no-bond (Không có bạn thì không có liên kết) {lean="none: đó là quy tắc cùng hàng hoặc không gì cả, dùng cho một nguyên tử ở giữa"}
Nếu hàng của một orbital kim loại không có mặt trong các tổ hợp của phối tử, thì orbital ấy không tham gia vào các liên kết này. Nó giữ nguyên năng lượng của mình, trong chừng mực do các đám mây này quyết định.
:::

Đây lại là @prop:cmb-same-row, và nó đã được chứng minh ở đó. Nhưng hãy nhìn cả bằng mắt. Đặt $xy$ vào giữa. Quả cầu trên trục $x$ đứng giữa một thuỳ cộng và một thuỳ trừ. Nó gặp thuỳ này nhiều bằng thuỳ kia. Gương $xz$ cho thấy điều đó: gương để quả cầu yên và đổi chỗ hai thuỳ. Còn các quả cầu trên $z$ thì nhìn vào nơi bốn thuỳ gặp nhau, và ở đó chẳng có gì.

::: figure fig:oct-nobody {fig=f7-11-nobody-for-t2g width=1 interactive=nobody-for-t2g}
Orbital d $xy$ giữa sáu quả cầu. Mỗi quả cầu nằm trong mặt phẳng của nó gặp một thuỳ của mỗi dấu, và hai phần triệt tiêu nhau.
:::

Bây giờ bạn vẽ được sơ đồ. Quy tắc là quy tắc của nước: đường nối chỉ đi giữa những tên giống nhau (@sec:cmb-water).

::: figure fig:oct-diagram {fig=f7-11-octahedron-diagram-by-rows width=1}
Các mức của một kim loại có sáu phối tử σ. Bên trái là các orbital của kim loại, bên phải là các tổ hợp của phối tử. Tên suy ra từ đối xứng. Chiều cao chỉ là phác hoạ.
:::

Sáu cặp electron của các phối tử đi vào sáu mức ở dưới cùng: $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ và $\mathrm{e_g}$. Mỗi mức là một tổ hợp phối tử được một người bạn trên kim loại đẩy xuống. Còn chính người bạn ấy thì đi lên. Vậy các orbital d $z^2$ và $x^2 - y^2$ giờ là phía trên của một liên kết, còn $xy$, $xz$ và $yz$ vẫn ở chỗ cũ. Đó là lí do của thứ tự. *Hai cái nằm trên ba cái, vì chúng gặp các phối tử.*

Điều này trả lời câu hỏi mà Tập I2 đã để ngỏ (@sec:cfs-why-it-works). Ở đó, các điện tích điểm đẩy hai orbital lên. Ở đây bạn thấy rằng không cần điện tích nào: độ xen phủ làm việc ấy.

## Chín chỗ {#sec:oct-nine}

Hãy đếm các mức cho đến $\mathrm{t_{2g}}$. Sáu mức giữ các liên kết, và ba mức thuộc về kim loại. Đó là chín chỗ cho 18 electron.

::: figure fig:oct-nine-pairs {fig=f7-11-nine-pairs width=1}
Chín chỗ: sáu cho các liên kết và ba cho các electron của kim loại.
:::

Nếu mức tiếp theo nằm cao, thì phức chất có 18 electron có mọi chỗ thấp đều đầy và mọi chỗ cao đều trống. Nhiều hợp chất của kim loại với carbon monoxide đếm được 18. Nhưng đó không phải là định luật. Chính cuốn sách kể ra những trường hợp tốt ấy đã nêu ba hợp chất có 17, 19 và 20 electron [@libretextssaitocarbonyls2024]. Nếu các phối tử chỉ đẩy một chút, cặp ở trên nằm thấp và cũng có thể giữ electron. Ion nickel với sáu phân tử nước có tám electron d, hai trong số đó nằm ở cặp phía trên (@sec:cfs-sorted).

::: example ex:oct-sf6-without-d (Sáu liên kết và bốn người bạn)
Trong sulfur hexafluoride, $\ce{SF6}$, sáu nguyên tử fluorine đứng quanh một nguyên tử sulfur. Cả sáu liên kết đều bằng nhau. Sáu liên kết giữ mười hai electron. Sulfur có buộc phải dùng orbital d không?

*Sáu cặp* thuộc các hàng $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ và $\mathrm{e_g}$. Sulfur có 3s cho hàng thứ nhất và 3p cho ba tổ hợp của hàng thứ hai. Với $\mathrm{e_g}$, lớp ngoài của nó không có gì, trừ khi một orbital d giúp vào.

*Hãy bỏ các orbital d ra.* Khi đó cặp $\mathrm{e_g}$ ở lại trên các nguyên tử fluorine, và không có gì đẩy nó xuống. Bốn tổ hợp giữ sáu liên kết. Cả sáu liên kết vẫn bằng nhau, vì hình bát diện đòi như thế.

*Bảng quyết định được gì?* Bảng nói rằng một phần d nhỏ *có thể* trộn vào $\mathrm{e_g}$, còn s và p thì không. Bảng không nói phần ấy lớn bao nhiêu. Phải tính mới biết, và Tập P1 kể một phép tính đã tìm ra điều gì (@sec:lew-too-many).
:::

::: figure fig:oct-check-partner {fig=f7-11-check-who-has-a-partner width=0.85}
Cho phần tự kiểm tra: bảy orbital f trong hình bát diện, xếp theo hàng, và các tổ hợp của sáu phối tử.
:::

::: check chk:oct-partners
1. Trong hình bát diện, bảy orbital f là $\mathrm{a_{2u}} + \mathrm{t_{1u}} + \mathrm{t_{2u}}$ (@fig:oct-check-partner). Những orbital nào trong đó gặp được sáu phối tử σ?
2. Phép nào cho thấy ngay rằng một quả cầu trên trục $z$ không thể gặp $yz$?
3. Vì sao không có đường nối nào đi từ các orbital p của kim loại đến các orbital d của chính kim loại ấy?
4. Hãy nhân hình mẫu của $z^2$ với hình mẫu của $\mathrm p_z$, từng chỗ một, rồi cộng lại. Bạn được gì, và vì sao phải như thế?
:::
