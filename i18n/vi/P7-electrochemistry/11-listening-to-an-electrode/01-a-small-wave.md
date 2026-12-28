---
title: Một sóng nhỏ
source: content/P7-electrochemistry/11-listening-to-an-electrode/01-a-small-wave.md
source_hash: d40629d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một người bạn trên xích đu. Bạn đẩy nhẹ, hết lần này đến lần khác, và xích đu đáp lại cùng một nhịp. Nhưng lúc nó lên cao nhất không trùng với lúc bạn đẩy. Lúc ấy đến muộn hơn. Muốn tả câu trả lời, bạn cần hai điều: nó lớn bao nhiêu, và nó lệch nhịp bao nhiêu.

## Hai sóng, hai con số {#sec:imp-two-waves}

Ta làm như thế với một điện cực. Nó đang nghỉ ở điện thế của mình. Bây giờ một dụng cụ thêm một sóng nhỏ vào điện thế ấy và ghi lại dòng điện.
$$ \Delta E(t) = E_1\cos(\omega t), \qquad j(t) = j_1\cos(\omega t + \varphi). $$ {#eq:imp-two-waves}
Ở đây $E_1$ và $j_1$ là độ cao của hai sóng. Ta viết $\omega = 2\pi\nu$, trong đó $\nu$ là tần số tính bằng héc. Góc $\varphi$ nói dòng điện *đi trước* điện áp bao xa. Trọn một dao động là 360°.

::: figure fig:imp-wave-and-late-wave {fig=p7-11-wave-and-late-wave width=1}
Một phép đo nhìn theo ba cách. Trái: điện cực với lớp của nó, và dụng cụ gửi sóng đi. Giữa: điện áp và dòng điện theo thời gian. Dòng điện lên đến đỉnh trước. Phải: chính hai sóng ấy vẽ thành một điểm. Khoảng cách từ điểm đến góc là tỉ số của hai độ cao, và góc của điểm là góc giữa hai sóng. Hình tính ra.
:::

Đừng ngạc nhiên khi dòng điện đến trước. Lớp nhận nhiều điện tích nhất vào lúc điện áp *thay đổi* nhanh nhất, và đó là lúc điện áp đi qua 0. Ở đỉnh của điện áp, trong một thoáng chẳng có gì thay đổi, và dòng điện đi vào lớp đã trở về 0 rồi.

::: example ex:imp-one-point (Từ hai sóng đến một điểm)
Một sóng 5,0 mV với 310 dao động trong một giây đi vào một điện cực. Dòng điện có độ cao 0,227 mA/cm², và đỉnh của nó đến trước đỉnh của điện áp 0,32 ms. Tỉ số là bao nhiêu, và góc là bao nhiêu?

*Lời giải.* Tỉ số của hai độ cao là $5{,}0\ \text{mV}/(0{,}227\ \text{mA/cm}^2) = 22{,}0$ ôm cm², hay $2{,}20\times10^{-3}$ ôm m². Một dao động kéo dài $1/310 = 3{,}23$ ms. Dòng điện đi trước $0{,}32/3{,}23 \times 360 = 36$ độ.

*So sánh.* Với dòng điện một chiều, điện cực này có 30,7 ôm cm². Vậy nó cho sóng đi qua dễ hơn. Ta sẽ thấy vì sao.
:::

## Một mũi tên cho cả hai {#sec:imp-one-arrow}

Mỗi tần số có hai con số, một độ dài và một góc: đó là một mũi tên. Trong Tập F1, cả một nốt đã trở thành một mũi tên đang quay, xem @eq:wav-turning-tone. Ở đây ta có hai nốt, và cả hai mũi tên quay cùng một nhịp. Vậy hình của cả hai quay như một khối, và trong đó có một thứ giữ nguyên: *tỉ số* của chúng.

::: definition def:imp-impedance (Tổng trở) {lean="none: một định nghĩa"}
Hãy viết sóng nhỏ của điện áp và sóng của dòng điện thành hai mũi tên đang quay, $E_1\mathrm{e}^{\mathrm{i}\omega t}$ và $j_1\mathrm{e}^{\mathrm{i}(\omega t+\varphi)}$. Tỉ số của chúng là **tổng trở điện hoá** của điện cực ở tần số này,
$$ Z(\omega) = \frac{E_1\,\mathrm{e}^{\mathrm{i}\omega t}}{j_1\,\mathrm{e}^{\mathrm{i}(\omega t+\varphi)}} = \frac{E_1}{j_1}\,\mathrm{e}^{-\mathrm{i}\varphi} = Z' + \mathrm{i}Z''. $$ {#eq:imp-impedance}
:::

Thời gian đã biến mất. Cái mẹo chỉ có thế. $Z$ là một điện trở biết cả chuyện lệch nhịp. Tính cho một xentimét vuông thì đơn vị của nó là ôm cm². Với cả một pin, ta chia điện áp cho dòng điện $I$ và được ôm.

::: figure fig:imp-turn-the-pointer {fig=p7-11-turn-the-pointer width=1 interactive=turn-the-pointer}
Hai mũi tên quay cùng một nhịp, và hai cái bóng nằm ngang của chúng là hai sóng. Góc giữa hai mũi tên không bao giờ thay đổi. Vì thế chỉ cần một mũi tên cho tỉ số là đủ. Tính cho điện cực của @ex:imp-one-point.
:::

Hai cái bóng của mũi tên $Z$ có tên. $Z'$ là *phần thực*. Nó thuộc về phần của dòng điện cùng nhịp với điện áp. $Z''$ là *phần ảo*. Nó thuộc về phần lệch đi một phần tư dao động. Cả hai đều đọc trên dụng cụ, tính bằng ôm. Nếu chữ "ảo" làm bạn băn khoăn, hãy nhìn lại @fig:wav-ghost.

Khi dòng điện đi trước, dấu trừ trong @eq:imp-impedance làm cho $Z''$ âm. Gần như điện cực nào cũng vậy. Vì thế các nhà hoá học vẽ $-Z''$ lên trên, và các đường cong đứng trên trục chứ không treo dưới trục.

::: figure fig:imp-minus-on-the-axis {fig=p7-11-minus-on-the-axis width=1}
Một điểm nằm về phía nào, và điều đó nói gì. Trong các sách về mạch điện, trục này quay ngược lại, nên hãy nhìn nhãn trước khi đọc một đường cong.
:::

Đồ thị này còn một quy tắc nữa: hai trục có *cùng một thang*. Nếu không, nửa vòng tròn trông như quả trứng, và 45° trông như một góc khác. Đường cong gồm những điểm như thế, mỗi tần số một điểm, gọi là [đồ thị Nyquist]{.idx}. Ta nói gọn là "phổ".

## Đủ nhỏ {#sec:imp-small-enough}

Vì sao phải là một sóng *nhỏ*? Vì tỉ số phải thuộc về điện cực chứ không thuộc về sóng của ta. Dòng điện qua ranh giới đi theo $\mathrm{e}^{\alpha f\eta}$, và đó là một đường cong. Một đoạn nhỏ của đường cong thì coi như thẳng. Trên một đường thẳng, đẩy gấp đôi thì được câu trả lời gấp đôi, và sóng sạch cho ra sóng sạch.

::: figure fig:imp-small-enough {fig=p7-11-small-enough width=1}
Đường cong Butler-Volmer, và ba sóng đu đưa trên nó. Sóng nhỏ thấy một đường thẳng. Sóng lớn thấy chỗ cong, và câu trả lời của nó không còn là một sóng sạch. Tính với $\alpha = 0{,}5$ và không có lớp.
:::

Nhỏ là bao nhiêu? Chúng tôi đưa một sóng sạch vào phương trình Butler-Volmer rồi tìm trong câu trả lời phần sóng có cùng tần số. Với độ cao 10 mV, nó lớn hơn so với trên đường thẳng 0,5 phần trăm. Với 50 mV, nó lớn hơn 12 phần trăm, và với 100 mV là 55 phần trăm. Vậy 5 hoặc 10 mV là lựa chọn tốt. Bạn cũng có thể thử mà không cần lí thuyết nào. Hãy gửi một sóng cao bằng một nửa. Nếu $Z$ giữ nguyên thì sóng đã đủ nhỏ.

## Ba bộ phận {#sec:imp-three-parts}

Bây giờ ta cần biết các bộ phận đơn giản của một điện cực trả lời ra sao. Chỉ có hai bộ phận, và một quy tắc để mắc chúng nối tiếp.

::: law law:imp-three-parts (Điện trở, lớp, và cả hai nối tiếp) {lean="none: định luật Ohm, định luật của tụ điện, và một phép cộng điện áp"}
$$ Z_R = R, \qquad Z_C = \frac{1}{\mathrm{i}\omega C}, \qquad Z_\text{nối tiếp} = Z_1 + Z_2. $$ {#eq:imp-three-parts}
*Đúng khi* sóng nhỏ, và $R$ cùng $C$ không thay đổi theo tần số.
:::

*Điện trở.* Lúc nào dòng điện cũng là $\Delta E/R$, nên hai sóng cùng nhịp. Mũi tên nằm trên trục ngang, ở cùng một chỗ với mọi tần số.

*Lớp.* Nó nhận điện tích $C\,\Delta E$ cho mỗi xentimét vuông. Dòng điện là độ dốc của điện tích này theo thời gian. Độ dốc của một mũi tên đang quay là chính mũi tên ấy, đi trước một phần tư vòng và dài gấp $\omega$ lần (@sec:wav-euler). Vậy $j = \mathrm{i}\omega C\,\Delta E$, và tỉ số là $1/(\mathrm{i}\omega C)$. Với một sóng nhanh, lớp là cánh cửa mở, và với một sóng chậm, lớp là bức tường. Mũi tên vẽ theo $-Z''$ chỉ thẳng lên trên, với độ dài $1/(\omega C)$.

*Nối tiếp.* Một dòng điện đi qua cả hai bộ phận, và các điện áp cộng lại. Vậy các mũi tên cộng lại, gốc nối vào ngọn.

::: example ex:imp-a-row (Chất lỏng và lớp nối tiếp)
Một kim loại mà trên đó không có gì phản ứng có 20 µF/cm². Chất lỏng trước nó có 5,0 ôm cm². $Z$ là bao nhiêu ở 1000 Hz và ở 10 Hz?

*Lời giải.* Ở 1000 Hz, $\omega C = 6283 \times 2{,}0\times10^{-5} = 0{,}126$, nên lớp có $1/0{,}126 = 8{,}0$ ôm cm². Điểm nằm ở $Z' = 5{,}0$ và $-Z'' = 8{,}0$. Ở 10 Hz, lớp có nhiều gấp một trăm lần, 796 ôm cm², và điểm nằm ở 5,0 và 796.

*Vậy* phổ là một vạch đứng thẳng trên trục, ở chỗ 5,0. Nó không bao giờ trở xuống. Một kim loại mà trên đó không có gì phản ứng thì không cho cái cung nào.
:::

::: figure fig:imp-check-two-waves {fig=p7-11-check-two-waves width=1}
Ba cặp sóng cho các câu hỏi bên dưới. Nét liền là điện áp, và nét đứt là dòng điện. Hình tính ra.
:::

::: check chk:a-small-wave
1. Trong @fig:imp-check-two-waves, cặp nào thuộc về một điện trở, cặp nào thuộc về một lớp, và cặp nào thuộc về cả hai nối tiếp?
2. Một điểm nằm ở $Z' = 30$ và $-Z'' = 40$ ôm cm². Mũi tên dài bao nhiêu? Với một sóng 5 mV, dòng điện có độ cao bao nhiêu? Nó đi trước hay đi sau?
3. Bạn tăng tần số gấp đôi. Mũi tên của một điện trở ra sao, và mũi tên của một lớp ra sao?
4. Có người gửi một sóng 80 mV. Bạn sẽ hỏi gì trước khi tin cái điểm ấy?
:::
