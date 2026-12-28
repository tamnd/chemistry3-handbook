---
title: Sự tự do mất đi
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/02-freedom-lost.md
source_hash: d7099853
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu sự lớn lên lúc nào cũng toả nhiệt thì vì sao có lúc nó dừng lại? Vì monomer trả giá bằng một thứ khác.

Hãy nghĩ đến một đám monomer trong chất lỏng. Mỗi phân tử trôi đây đó, và mỗi phân tử lộn vòng không ngừng. Bây giờ một phân tử nối vào mạch. Nó bị giữ ở hai chỗ, bởi hàng xóm bên trái và hàng xóm bên phải. Nó vẫn rung được, và nhóm bên của nó vẫn đung đưa được. Nhưng nó không đi khỏi được, và không tự mình lộn vòng được nữa.

::: figure fig:cei-free-and-tied {fig=m1-08-free-and-tied width=1}
Trước và sau. Bên trái, 40 phân tử tự do, và phân tử nào muốn đi đâu thì đi. Bên phải, cũng 40 phân tử ấy, giờ là các đơn vị của một mạch. Số lượng như nhau, nhưng số cách xếp chúng thì ít hơn rất nhiều. Không theo tỉ lệ.
:::

## Mất bao nhiêu {#sec:cei-size-of-the-loss}

Entropy đo sự tự do như thế (Tập P3, Chương 5), và nó đo được. Người ta làm lạnh một chất xuống gần 0 K, làm nó ấm lên từng bước, và cộng nhiệt mà mỗi bước nhận vào, chia cho nhiệt độ của bước ấy. Việc này đã được làm cho các monomer lỏng và cho polymer của chúng.

::: example ex:cei-entropy-from-two-tables (Entropy của sự lớn lên từ hai nhiệt lượng kế)
Một mol styrene lỏng có entropy 237,57 J/K ở 25 °C [@nistmonomers2026]. Một mol đơn vị trong polystyrene rắn có 133,7 J/K [@gaur1982styrene, page 323]. Vậy sự lớn lên từ chất lỏng nguyên chất đến chất rắn có
$$ \Delta S = \qty{133.7}{} - \qty{237.6}{} = \qty{-103.9}{}\ \text{J/(mol K)}. $$
Một bài tổng quan năm 2024 dùng $-104$ J/(mol K) cho styrene [@lohmann2024]. Hai con số khớp nhau. Monomer mất gần một nửa entropy của mình.
:::

Con số này có riêng cho styrene không? Hãy làm như vậy với ba monomer nữa.

| Monomer | chất lỏng, J/(mol K) | polymer, J/(mol K) | hiệu số |
| ------------------------ | ------------ | ------------ | ------------ |
| styrene | 237,6 | 133,7 | −103,9 |
| methyl methacrylate | 266,2 | 146,3 | −119,9 |
| α-methylstyrene | 243,8 | 136,8 | −107,0 |
| isoprene (isopren) | 229,3 | 130,4 | −98,9 |

Các chất lỏng lấy từ WebBook [@nistmonomers2026], và các polymer từ ba bảng của cùng một loạt bài [@gaur1982styrene, page 323] [@gaur1982acrylic, page 1073] [@gaur1983carbon, pages 42 and 58].

::: figure fig:cei-entropy-same {fig=m1-08-entropy-nearly-the-same width=1}
Nhiệt và entropy của sự lớn lên ở bốn monomer, mỗi giá trị vẽ thành phần của giá trị ở styrene. Nhiệt đi từ khoảng một nửa giá trị ấy đến nhỉnh hơn giá trị ấy. Entropy thì nằm sát nhau. Entropy là số đo; nhiệt của ba monomer đầu là số đo, còn nhiệt của isoprene được tính từ trần của nó, 466 °C, và entropy của nó.
:::

Bốn phân tử trông khác nhau, và hai trong số chúng có vòng benzene (benzen). Vậy mà bốn phần mất đi đều nằm giữa 99 và 120. Vì sao? Phân tử tự do nào cũng có cùng những loại tự do để mất, dù nó trông thế nào. Nó đi được theo ba hướng, và quay được quanh ba trục. Tổng cộng là sáu. Còn những gì xảy ra *bên trong* phân tử thì thay đổi ít hơn nhiều khi nó nối vào. Vậy phần mất đi liên quan nhiều đến con số sáu và ít đến các nhóm.

::: pitfall pit:cei-glass-at-zero (Thuỷ tinh giữ lại một ít lộn xộn)
Các bảng của polymer bắt đầu ở 0 K với giá trị bằng không. Với một tinh thể hoàn hảo thì điều đó đúng. Polystyrene rắn là một thứ thuỷ tinh, và thuỷ tinh giữ lại một phần sự lộn xộn của nó ngay cả trong cái lạnh sâu nhất. Vì thế entropy thật của polymer lớn hơn một chút, và phần mất đi thật thì nhỏ hơn một chút, cỡ vài J/(mol K). Chúng tôi không cộng phần này vào, và các bảng cũng không.
:::

## Ai thắng? {#sec:cei-who-wins}

Bây giờ sự lớn lên có hai mặt. Nó cho môi trường xung quanh nhiệt, và điều này ủng hộ nó. Nó lấy đi sự tự do của các monomer, và điều này chống lại nó. Năng lượng Gibbs đặt cả hai lên cùng một cái cân: $\Delta G = \Delta H - T\Delta S$.

::: example ex:cei-gibbs-of-one-step (Một bước ở năm nhiệt độ)
Hãy lấy $\Delta H = -70$ kJ/mol và $\Delta S = -104$ J/(mol K) cho styrene, và coi cả hai là không đổi. $\Delta G$ ở 25, 100, 200, 300 và 400 °C là bao nhiêu?

Ở 25 °C, nó là $-70 + 298{,}15 \times 0{,}104 = -70 + 31{,}0 = -39{,}0$ kJ/mol. Bốn số còn lại tính theo cùng cách:

| Nhiệt độ, °C | $-T\Delta S$, kJ/mol | $\Delta G$, kJ/mol |
| --- | --- | --- |
| 25 | 31,0 | −39,0 |
| 100 | 38,8 | −31,2 |
| 200 | 49,2 | −20,8 |
| 300 | 59,6 | −10,4 |
| 400 | 70,0 | 0,0 |

Ở hàng nào nhiệt cũng như nhau. Cái tăng lên là giá của sự tự do đã mất, cứ mỗi 10 K thì thêm hơn 1 kJ/mol một chút. Ở 400 °C hai bên bằng nhau.
:::

::: figure fig:cei-two-lines-cross {fig=m1-08-two-lines-cross width=1}
Hai mặt của sự lớn lên với các con số của styrene. Nhiệt toả ra là một đường nằm ngang. Giá của sự tự do đã mất, tức $T$ nhân với phần entropy mất đi, thì đi lên. Bên trái chỗ cắt nhau, mạch lớn lên; bên phải, mạch mở ra. Tính từ $-70$ kJ/mol và $-104$ J/(mol K).
:::

Vậy khi nóng lên, không cần phá một liên kết mạnh nào mới xoay chuyển được tình thế. Nhiệt độ cao làm cho sự tự do đáng giá hơn. Với nước cũng như thế: nước đá chịu thua ở 0 °C, không phải vì nhiệt đã phá các phân tử nước, mà vì ở nhiệt độ ấy sự tự do của chất lỏng nặng hơn phần nhiệt mà tinh thể giữ lại (@der:why-turning-temperature, Chương 4).

::: figure fig:cei-check-signs {fig=m1-08-check-sign-of-both width=1}
Cho câu 2 của phần tự kiểm tra. Bốn loại biến đổi, theo dấu của $\Delta H$ và $\Delta S$. Cột cuối dành cho bạn.
:::

## Rộng chỗ hơn, tự do hơn {#sec:cei-more-room}

Còn thiếu một điều. Số −104 thuộc về *chất lỏng nguyên chất*. Trong đó styrene có nồng độ 8,7 mol/L, vì một lít nặng 909 g [@wikipediastyrene2026] và một mol nặng 104,15 g. Pha loãng nó bằng một dung môi, và mỗi phân tử có nhiều chỗ hơn. Nhiều chỗ hơn là tự do hơn, nên có nhiều hơn để mất.

Với một phân tử nằm rải thưa thì bạn biết là bao nhiêu: với hằng số khí $R$, 8,314 J/(mol K), entropy tăng thêm $R\ln 2$ mỗi khi chỗ rộng gấp đôi (Tập P3, Chương 5). Nếu dùng quy tắc này suốt từ chất lỏng nguyên chất trở đi thì entropy của sự lớn lên ở nồng độ $[\mathrm{M}]$ là
$$ \Delta S_{[\mathrm{M}]} = \Delta S + R\,\ln\frac{[\mathrm{M}]}{c_\mathrm{pure}}. $$ {#eq:cei-entropy-and-room}
Ở đây $\Delta S$ là giá trị của chất lỏng nguyên chất và $c_\mathrm{pure}$ là nồng độ của nó. Với styrene ở 1 mol/L, số hạng thứ hai là $-8{,}314 \times \ln 8{,}7 = -18{,}0$. Vậy phần mất đi là 122 J/(mol K) chứ không phải 104.

::: pitfall pit:cei-which-concentration (Một entropy không có nồng độ)
Nguồn của chúng tôi cho −104 J/(mol K) với styrene và đặt nó vào một công thức dành cho 1 mol/L [@lohmann2024]. Hai nhiệt lượng kế của @ex:cei-entropy-from-two-tables nói rằng con số này thuộc về chất lỏng nguyên chất. Nếu bạn lấy nó cho 1 mol/L thì trần của styrene ở 1 mol/L ra cao hơn 100 K, và trần của chất lỏng nguyên chất cao hơn 140 K. Khi gặp một entropy của sự lớn lên trong một bài báo, hãy tìm các chữ "nguyên chất" (pure), "khối" (bulk) hoặc "1 mol/L" bên cạnh nó. Nếu không có chữ nào thì hãy cẩn thận.

Chuyện này có xảy ra trên giấy in. Một bài tổng quan năm 2023 có 205 °C cho methyl methacrylate ở 1,0 mol/L và 296 °C cho chất lỏng nguyên chất [@deng2023]. Hai nhiệt lượng kế của chúng ta dẫn đến 181 °C cho chất lỏng nguyên chất (@ex:cei-three-ceilings), và một bảng có 198 °C. Số 205 trông như một giá trị của chất lỏng nguyên chất bị dán nhầm nhãn. Đây là điều chúng tôi đoán từ các con số, vì bài tổng quan không cho xem phép tính của mình.
:::

@eq:cei-entropy-and-room là một ước lượng. Nó coi các monomer trong một chất lỏng chật như thể chúng không để ý đến nhau. Với một dung dịch loãng thì như thế là tốt. Với một chất lỏng nửa monomer nửa dung môi, nó có thể lệch vài J/(mol K), và nó không hỏi bạn đã lấy dung môi nào.

::: check chk:freedom-lost
1. Một monomer mất sự tự do nào khi nối vào mạch, và giữ lại sự tự do nào?
2. Trong @fig:cei-check-signs, hàng nào là sự lớn lên của polystyrene? Hàng nào không thể tự xảy ra ở bất cứ nhiệt độ nào?
3. Vì sao một vòng benzene trên monomer làm entropy của sự lớn lên thay đổi ít như vậy?
4. Bạn pha loãng một monomer từ 1 xuống 0,1 mol/L. Entropy của sự lớn lên thay đổi bao nhiêu?
:::
