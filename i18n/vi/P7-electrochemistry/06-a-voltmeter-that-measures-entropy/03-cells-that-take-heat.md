---
title: Những cái pin lấy nhiệt
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/03-cells-that-take-heat.md
source_hash: cfac4740
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phản ứng cho 359 kJ nhiệt khi nó chạy ngoài pin. Cũng phản ứng ấy, ở trong pin, cho 371 kJ công. 12 kJ còn lại từ đâu đến?

## Bốn cái pin, bốn bản kê {#sec:ent-four-cells}

Mỗi cái pin có ba con số. Phản ứng cho đi tất cả bao nhiêu, đó là $-\Delta H$. Bao nhiêu có thể thành công, đó là $-\Delta G$. Và bao nhiêu phải đổi chủ dưới dạng nhiệt, đó là $T\Delta S$.

| Phản ứng, ở 25 °C | $z$ | $E^\circ$, V | $\mathrm{d}E^\circ/\mathrm{d}T$, mV/K | $\Delta H^\circ$ | $\Delta G^\circ$ | $T\Delta S^\circ$ |
| --------------------------------- | --- | --- | --- | --- | --- | --- |
| $\ce{1/2 H2 + AgCl -> Ag + H+ + Cl-}$ | 1 | 0,222 | −0,648 | −40,1 | −21,5 | −18,6 |
| $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$ | 2 | 1,101 | −0,109 | −218,7 | −212,5 | −6,3 |
| $\ce{H2 + 1/2 O2 -> H2O(l)}$ | 2 | 1,229 | −0,846 | −285,8 | −237,2 | −48,7 |
| $\ce{Pb + PbO2 + 2 H+ + 2 HSO4- -> 2 PbSO4 + 2 H2O}$ | 2 | 1,925 | +0,207 | −359,4 | −371,4 | +11,9 |

Các năng lượng tính bằng kJ/mol, và tất cả đến từ cùng các bảng [@wagman1968; @wagman1969]. Pin chì chứa acid và chì. Chúng ta chỉ dùng các con số của nó, và không mở cái nào ra.

::: figure fig:ent-four-cells-four-bars {fig=p7-06-four-cells-four-bars width=1}
Nhiệt của phản ứng và công lớn nhất của bốn cái pin, cho một mol electron. Ở ba cái pin, cột công ngắn hơn. Ở pin chì, nó dài hơn. Tính từ [@wagman1968; @wagman1969].
:::

Hãy đọc @fig:ent-four-cells-four-bars từ trái sang phải. Pin bạc cho ra dưới dạng công hơn một nửa nhiệt của phản ứng một chút. Đồng và kẽm cho 97 phần trăm, vì ở đó hai kim loại và hai ion cùng điện tích đổi chỗ cho nhau, và ít entropy di chuyển. Hydrogen và oxygen cho 83 phần trăm: một mol rưỡi khí biến mất. Còn chì cho 103 phần trăm.

## Pin chì lấy nhiệt {#sec:ent-lead-takes-heat}

Công nhiều hơn nhiệt thì trông như một trò ảo thuật. Bạn đã gặp chuyện này ở carbon (@sec:gib-heat-is-no-limit). Còn đây là chuyện ấy trong mỗi chiếc xe có ắc quy chì.

::: figure fig:ent-lead-takes-heat {fig=p7-06-lead-takes-heat width=1}
Bản kê của một pin chì làm việc với dòng điện rất nhỏ, cho hai mol electron. Phản ứng hoá học cho 359,4 kJ, căn phòng cho 11,9 kJ, và cả hai đi ra dưới dạng công. Tính cho các trạng thái chuẩn từ [@wagman1968; @wagman1969].
:::

Entropy của phản ứng là +40,0 J/(K mol). Vậy các chất *nhận thêm* entropy, và một cái pin đứng yên ở 25 °C phải lấy entropy ấy từ căn phòng, cùng với nhiệt:

| | định luật thứ nhất, theo kJ | định luật thứ hai, theo J/K |
| ------------ | ------------ | ------------ |
| phản ứng hoá học | cho 359,4 | nhận 40,0 |
| căn phòng | cho 11,9 | mất 40,0 |
| sợi dây | nhận 371,4 | không có gì: công không có entropy |
| tổng | không mất gì | 0 |

Cả hai cột đều ổn. (Cột thứ nhất khớp đến 0,1 kJ, vì các số đã làm tròn.) Định luật thứ nhất chỉ đòi năng lượng phải cộng lại cho đủ, ai trả cũng được. Định luật thứ hai đòi entropy của thế giới không được giảm. Ở đây nó giữ nguyên, và điều đó được phép với một con đường chậm có thể quay ngược lại.

Bây giờ bạn trả lời được câu hỏi ở trang mở đầu. Pin lấy nhiệt. Nếu căn phòng không mang nhiệt đến đủ nhanh, pin lạnh đi một chút. Câu trả lời là B.

"Một chút" là một chữ còn yếu. Với một ampe, pin lấy 62 mW. Ở mục sau bạn sẽ thấy dòng điện thật nào cũng sinh nhiệt nữa, và chỉ vài ampe là đủ che mất hiệu ứng này. Vì thế người lái xe không bao giờ cảm thấy một ắc quy đang làm việc mà lạnh đi. Nhưng một nhiệt kế tốt trong phòng thí nghiệm thì có thể.

## Điện áp không có nhiệt {#sec:ent-no-heat}

Có điện áp nào mà ở đó pin không lấy nhiệt cũng không cho nhiệt không? Khi ấy toàn bộ $-\Delta H$ phải đi ra theo sợi dây.

::: definition def:ent-thermoneutral-voltage (Điện áp trung hoà nhiệt) {lean="none: một định nghĩa"}
**Điện áp trung hoà nhiệt** của một phản ứng trong pin là điện áp mà ở đó công điện lớn đúng bằng nhiệt của phản ứng:
$$ E_\mathrm{tn} = -\frac{\Delta H}{zF} = E - T\frac{\mathrm{d}E}{\mathrm{d}T}. $$ {#eq:ent-thermoneutral}
Ở điện áp này, pin không trao đổi nhiệt với căn phòng.
:::

Với bốn cái pin của chúng ta, đó là 0,416; 1,133; 1,481 và 1,863 V. Ở ba cái pin, nó nằm *trên* điện áp lúc nghỉ. Không cái pin nào đang làm việc tới được đó, vì khi làm việc, pin có nhiều nhất là điện áp lúc nghỉ. Vậy các pin này cho nhiệt với mọi dòng điện. Với chì, nó nằm dưới, và ở đó một cái pin chậm có thể làm việc mà không có nhiệt.

::: figure fig:ent-no-heat-voltage {fig=p7-06-no-heat-voltage width=1}
Nhiệt của một cái pin có hydrogen, oxygen và nước, cho một ampe, theo điện áp. Bên trái 1,229 V, pin cho dòng điện và nhiệt. Bên phải 1,481 V, việc tách nước cho nhiệt. Ở giữa hai số ấy, việc tách nước vẫn chạy và *lấy* nhiệt. Tính cho 25 °C.
:::

Hãy nhìn phần giữa của @fig:ent-no-heat-voltage. Nếu bạn đẩy dòng điện chạy ngược, nước tách ra. Muốn vậy bạn cần ít nhất 1,229 V. Nhưng phản ứng đòi nhiều năng lượng hơn thế: nó cần $T\Delta S$ dưới dạng nhiệt. Ở 1,30 V, sợi dây mang đến một phần, và căn phòng phải mang đến 0,18 J cho mỗi culông. Chỉ từ 1,481 V trở lên, sợi dây mới trả đủ mọi thứ.

Vậy 1,481 V là cái giá thật của việc tách nước, khi không ai mang nhiệt đến. (Đây là chuyện của các nhà máy. Tách nước thì sinh ra một chất khí gây nổ, và đó không phải việc cho nhà bếp.)

Một ắc quy đang được nạp cũng thế. Pin nào cho nhiệt khi làm việc chậm thì lấy nhiệt khi bạn nạp nó chậm, còn pin chì thì ngược lại. Lúc nghỉ, cả hai chiều có cùng một $T\Delta S$, chỉ khác dấu.

::: figure fig:ent-check-cold-or-warm {fig=p7-06-check-cold-or-warm width=1}
Cho câu hỏi 1 và 2. Bốn cái pin. Dấu đặc là điện áp lúc nghỉ, và dấu rỗng là điện áp trung hoà nhiệt. Các pin này do chúng tôi tự nghĩ ra.
:::

::: check chk:cells-that-take-heat
1. Những pin nào trong @fig:ent-check-cold-or-warm lạnh đi khi làm việc với một dòng điện rất nhỏ?
2. Pin nào lạnh đi khi bạn *nạp* nó bằng một dòng điện rất nhỏ? Và pin nào thì chiều nào cũng vậy?
3. Có người nói: "Pin chì tạo ra 12 kJ từ hư không." Hãy trả lời bằng một câu.
4. Một cái pin có độ dốc dương 0,1 mV/K và một electron. Điện áp trung hoà nhiệt của nó cách điện áp ở 25 °C bao xa, và về phía nào?
:::
