---
title: Cùng một hàng, hoặc không có gì
source: content/F7-symmetry-and-group-theory-in-chemistry/10-combining-orbitals/01-the-same-row-or-nothing.md
source_hash: 91a28f76
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử đến gần nhau. Nguyên tử này có một đám mây tròn, orbital s. Nguyên tử kia có một orbital p đứng vuông góc với đường nối hai nguyên tử, nửa cộng ở trên và nửa trừ ở dưới. Hai đám mây chạm nhau. Chúng còn lấn vào nhau một phần khá lớn. Chúng có tạo thành liên kết không?

## Chạm nhau chưa đủ {#sec:cmb-touch}

Hãy nhìn vùng không gian có cả hai đám mây. Ở một điểm phía trên đường nối, tích của hai sóng là cộng nhân cộng. Ở cùng khoảng cách phía dưới, đó là cộng nhân trừ, với cùng độ lớn. Với mỗi điểm ở trên, có một điểm ở dưới triệt tiêu nó. Tổng trên cả không gian bằng 0, và nó vẫn bằng 0 khi bạn đẩy hai nguyên tử lại gần nhau hơn.

::: figure fig:cmb-cannot-meet {fig=f7-10-touches-but-cannot-meet width=1}
Một đám mây tròn bên cạnh một đám mây p đứng ngang. Mỗi mẩu của tích ở phía trên đường nối có một mẩu ngược dấu ở phía dưới.
:::

Tập P1 đã giao cho tổng này một việc: nó cho biết sóng này giống sóng kia đến đâu, và nếu nó bằng 0 thì hai sóng không kết hợp (@sec:waves-add-or-cancel). Tập Q1 gọi nó là độ xen phủ và tính nó cho hai đám mây tròn (@der:ion-overlap):
$$ S = \int f \, g \, \mathrm{d}V . $$

Bây giờ hãy quay orbital p cho đến khi nó nằm dọc theo đường nối, nửa cộng hướng về phía quả cầu. Quả cầu gặp phần lớn là dấu cộng. Không có gì triệt tiêu nó, và độ xen phủ khác 0.

::: figure fig:cmb-two-that-meet {fig=f7-10-two-that-meet width=1}
Hai cặp gặp nhau được. Một quả cầu với một đám mây p nằm dọc theo đường nối, và hai đám mây p đứng cạnh nhau.
:::

Giữa hai vị trí ấy thì sao? Hãy cho quả cầu đi vòng quanh đám mây p trên một đường tròn. Orbital p là một mũi tên, và một mũi tên ở góc $\theta$ có phần $\cos\theta$ dọc theo đường nối và phần $\sin\theta$ vuông góc với nó. Phần vuông góc không cho gì cả. Vậy độ xen phủ là
$$ S(\theta) = S_0 \cos\theta , $$ {#eq:cmb-cosine}
trong đó $S_0$ là độ xen phủ trên trục. Trên đường đi từ đầu cộng của mũi tên đến đầu trừ, nó chỉ bằng 0 ở một chỗ, tại 90°. Trên đường về, nó bằng 0 một lần nữa, tại 270°. Cách chỗ như thế hai độ thì nó bằng 3 phần trăm của $S_0$. Như vậy là nhỏ, nhưng không phải là không có gì.

::: figure fig:cmb-round-the-p {fig=f7-10-overlap-of-equal-rows width=1 interactive=overlap-of-equal-rows}
Một quả cầu đi vòng quanh một đám mây p ở khoảng cách không đổi. Độ xen phủ đi theo đường cosin. Tại 90° và 270° có một cái gương chứa quả cầu và đổi chỗ phần cộng với phần trừ của đám mây p. Chỉ ở hai chỗ này độ xen phủ mới bằng 0.
:::

Chỗ 90° có gì đặc biệt? Ở đó có một mặt gương chứa quả cầu và cắt đám mây p vào giữa hai nửa của nó. Qua cái gương này, quả cầu không thay đổi, còn đám mây p đổi dấu. Cùng một phép mà hai bên xử sự khác nhau. Toàn bộ lí do chỉ có thế.

## Một câu cho mọi cặp {#sec:cmb-same-row}

::: proposition prop:cmb-same-row (Cùng một hàng, hoặc không có gì) {lean="none: suy ra từ trung bình trên các phép và từ tích của các hàng"}
Cho $f$ và $g$ là hai orbital của một phân tử, mỗi cái thuộc về một hàng trong bảng của phân tử ấy. Nếu hai hàng khác nhau thì độ xen phủ $\int f g\,\mathrm dV$ bằng 0. Năng lượng tương tác $\int f \hat H g\,\mathrm dV$ cũng bằng 0. Hai orbital không kết hợp, dù ở khoảng cách nào.

Nếu hai hàng là một thì cả hai con số *có thể* khác 0.
:::

::: derivation der:cmb-same-row (Vì sao hai hàng khác nhau cho số 0) {lean="none: bốn bước trên trang này"}
**Tích phân không quan tâm đến một phép.** Hãy quay hoặc soi gương cả hai đám mây cùng một lúc. Tổng trên cả không gian vẫn là tổng ấy, theo thứ tự khác. Vậy $S$ bằng trung bình của chính nó trên cả $h$ phép.

**Đưa trung bình vào trong.** Trung bình của tích phân là tích phân của trung bình các tích $fg$.

**Trung bình chỉ giữ lại những gì đứng yên.** Các tích của những hàm thuộc hàng $i$ với những hàm thuộc hàng $j$ làm thành một bộ, và đặc biểu của nó là tích của hai đặc biểu (@def:apt-row-times-row). Trung bình trên mọi phép bằng 0, trừ khi bộ này có chứa hàng toàn số 1 (@prop:chr-mean-is-zero).

**Muốn có hàng toàn số 1 thì phải có hai lần cùng một hàng.** Đó là @prop:apt-only-with-itself. Nếu $i$ và $j$ khác nhau thì trung bình của $fg$ bằng 0, và $S$ cũng vậy.

**Với năng lượng.** Toán tử năng lượng $\hat H$ chứa vị trí của các hạt nhân, và một phép của phân tử đưa các hạt nhân giống nhau đến chỗ của nhau. Vậy không phép nào làm thay đổi $\hat H$. Hàm $\hat H g$ thuộc cùng hàng với $g$, và bốn bước trên lại dùng được.
:::

*Điều này được chứng minh cho mọi nhóm có bảng mà bạn tin được.* Nó dựa vào việc các hàng vuông góc với nhau, điều bạn kiểm tra trong từng bảng. Chương 9 có câu này ở dạng chung, và dùng nó cho ánh sáng. Ở đây nó quyết định chuyện liên kết.

Với các cặp thì có thêm một điều nhỏ. Các hàng $\mathrm{E}$ và $\mathrm{T}$ chứa mỗi lần hai hoặc ba hàm, chẳng hạn $x$ và $y$. Khi đó $x$ của bộ này chỉ gặp $x$ của bộ kia, không bao giờ gặp $y$. Nếu có một cái gương giữ nguyên $x$ và đảo ngược $y$ thì bạn thấy ngay: trong cùng một phép ấy, hai hàm xử sự khác nhau.

::: figure fig:cmb-rows-on-both-sides {fig=f7-10-rows-on-both-sides width=1}
Bên trái là các orbital của nguyên tử oxygen trong nước, bên phải là hai tổ hợp của các nguyên tử hydrogen, xếp theo hàng. Chỉ những hàng giống nhau mới đứng đối diện nhau. Một orbital của oxygen không có ai ở phía bên kia.
:::

## Dùng nó thế nào {#sec:cmb-how-to-use}

Với một cặp thì bạn không cần cả cái bảng. Hãy tìm *một* phép của phân tử giữ nguyên đám mây thứ nhất và đảo ngược đám mây thứ hai. Tìm được là xong: cặp này cho số 0.

::: example ex:cmb-one-move-is-enough (Một phép là đủ)
Hai nguyên tử giống nhau đứng trên trục $z$. Orbital s của nguyên tử bên trái có gặp được orbital d loại $xz$ của nguyên tử bên phải không?

Hãy lấy gương $yz$. Nó đảo ngược $x$ và giữ nguyên $y$ và $z$. Cả hai nguyên tử nằm trong gương và đứng yên. Orbital s không thay đổi. Hàm $xz$ thành $-xz$. Một phép giữ nguyên cái thứ nhất và đảo ngược cái thứ hai. Độ xen phủ bằng 0.

Orbital s có gặp được $x^2 - y^2$ không? Cả hai gương đều giữ nguyên hàm này, vì bình phương không để ý đến dấu. Hãy tìm một phép khác. Phép quay một phần tư vòng quanh trục $z$ đưa $x^2$ thành $y^2$ và $y^2$ thành $x^2$. Vậy nó đảo ngược $x^2 - y^2$, và nó giữ nguyên đám mây tròn. Độ xen phủ lại bằng 0.
:::

Nửa sau của ví dụ có một lời nhắc. Nếu hai phép đầu không tìm ra gì thì chưa thể kết luận rằng cặp ấy gặp nhau được. Bạn phải xem hết các phép, hoặc xem bảng.

::: misconception mis:cmb-touch (Các orbital chạm nhau thì kết hợp)
**Ý nghĩ ấy:** Hai đám mây của hai nguyên tử cạnh nhau lấn vào nhau. Vậy chúng kết hợp, và có một liên kết.

**Sự thật:** Độ xen phủ là một tổng có dấu. Nếu có một phép của phân tử giữ nguyên đám mây này và đảo ngược đám mây kia thì phần cộng và phần trừ lớn bằng nhau, và tổng bằng 0 ở mọi khoảng cách (@sec:cmb-touch). Chiều ngược lại thì đúng: những đám mây ở xa nhau gần như không xen phủ, kể cả khi thuộc cùng một hàng. Vậy hàng cho biết chúng *có thể* kết hợp không, còn khoảng cách cho biết nhiều hay ít. Chúng tôi không biết nghiên cứu nào về lỗi này.
:::

::: figure fig:cmb-error-neighbours {fig=f7-10-error-neighbour-only width=0.95}
Bên trái là ý nghĩ rằng cứ hai nguyên tử cạnh nhau mà chạm nhau thì có một orbital ở giữa. Bên phải là chính ba nguyên tử ấy với các dấu của chúng.
:::

::: figure fig:cmb-check-twelve {fig=f7-10-check-can-they-meet width=1}
Cho phần tự kiểm tra: mười hai cặp đám mây trên hai nguyên tử giống nhau.
:::

::: check chk:cmb-twelve
1. Trong @fig:cmb-check-twelve, các nguyên tử đứng trên trục $z$. Những cặp nào trong mười hai cặp cho số 0? Với mỗi cặp như thế, hãy nêu một phép cho thấy điều đó.
2. Quả cầu ở @fig:cmb-round-the-p đứng tại 60°. So với khi nằm trên trục, độ xen phủ lớn bằng bao nhiêu?
3. Hai orbital thuộc cùng một hàng mà vẫn gần như không kết hợp. Hãy nêu một lí do không phải là đối xứng.
4. Vì sao $\int f \hat H g\,\mathrm dV$ bằng 0 khi hai hàng khác nhau? Bạn cần tính chất nào của $\hat H$?
:::
