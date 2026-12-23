---
title: Cái gì được giữ nguyên?
source: content/F1-mathematics-for-chemists/06-many-variables/04-what-is-held.md
source_hash: b2c41a6c
translator: agent:vi-2026-12
reviewed_by: ""
---

Có hai xi lanh đứng cạnh nhau. Trong mỗi xi lanh có một mol argon ở 1 bar và 25 °C. Ở xi lanh thứ nhất, pit-tông bị khoá bằng hai cái chốt, còn ở xi lanh thứ hai, nó di chuyển được. Một dây đốt làm cả hai chất khí ấm thêm 10 K. Dây đốt thứ nhất cần 124,7 J cho việc này. Dây đốt thứ hai cần 207,9 J, như @fig:var-held-volume-pressure cho thấy.

::: figure fig:var-held-volume-pressure {fig=f1-06-held-volume-pressure width=0.8}
Vẫn chất khí ấy, vẫn mười kelvin ấy, nhưng nhiệt thì khác. Đường nét đứt là chỗ của pit-tông lúc trước. Nó đã dịch đi một phần ba mươi độ cao của mình, còn trong hình thì vẽ nhiều hơn.
:::

Hai chất khí giống nhau, và lúc cuối chúng ấm như nhau. Có phải dây đốt thứ hai đã đánh mất chừng 83 J? Câu "Argon cần bao nhiêu nhiệt để ấm thêm một kelvin?" cũng giống như câu hỏi về cái chai. Nó chưa có câu trả lời, chừng nào bạn chưa nói cái gì được giữ nguyên.

## Hai nhiệt dung {#sec:var-two-capacities}

Trước hết hãy xét pit-tông bị khoá. Khí không thực hiện công, nên toàn bộ nhiệt ở lại bên trong và làm tăng nội năng $U$. Nhiệt cho mỗi kelvin là độ dốc của $U$ khi thể tích được giữ nguyên.

Khi pit-tông tự do, khí còn thực hiện công nữa. Cho trường hợp này, Tập P2 đã lập ra enthalpy $H = U + pV$ (@def:hea-enthalpy). Ở áp suất không đổi, độ biến thiên của nó chính là nhiệt, nên nhiệt cho mỗi kelvin là độ dốc của $H$ khi áp suất được giữ nguyên.

::: definition def:var-heat-capacities (Hai nhiệt dung) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Nhiệt dung đẳng tích]{.idx} và [nhiệt dung đẳng áp]{.idx} là
$$ C_V = \left(\frac{\partial U}{\partial T}\right)_V, \qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p. $$ {#eq:var-heat-capacities}
Đơn vị của chúng là jun trên kelvin.
:::

Ở đây chữ cái nhỏ là một phần của tên gọi. Hai nhiệt dung này cách nhau bao xa? Với khí lí tưởng, ta tính được điều đó nhờ biến thiên toàn phần.

::: derivation der:var-heat-capacities (Hai nhiệt dung của khí lí tưởng) {lean="none: phần cốt lõi là bước 2, mà bước ấy là vật lí, còn lại chỉ là một độ dốc của phương trình khí"}
1. Với $T$ và $V$ là hai tay điều khiển, biến thiên toàn phần của nội năng là
$$ \mathrm{d}U = \left(\frac{\partial U}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial U}{\partial V}\right)_T \mathrm{d}V. $$
2. Các hạt của khí lí tưởng không hút nhau. Năng lượng của chúng không phụ thuộc vào việc chúng ở cách nhau bao xa, nên độ dốc thứ hai bằng không. Chỉ còn lại $\mathrm{d}U = C_V\,\mathrm{d}T$, trên mọi đường.
3. Nhiệt phải đủ cho phần này và cho công, nên trong một bước nhỏ nó là $C_V\,\mathrm{d}T + p\,\mathrm{d}V$.
4. Bây giờ hãy giữ áp suất rồi chia cho $\mathrm{d}T$. Trên đường này, thương $\mathrm{d}V/\mathrm{d}T$ là độ dốc khi $p$ không đổi:
$$ C_p = C_V + p\left(\frac{\partial V}{\partial T}\right)_p. $$
5. Từ $V = nRT/p$, độ dốc này là $nR/p$. Áp suất triệt tiêu:
$$ C_p - C_V = nR. $$ {#eq:var-cp-cv}
:::

Dù khí lí tưởng ấy là khí gì, dù áp suất là bao nhiêu, một mol vẫn cần thêm 8,31 J cho mỗi kelvin nếu nó được đẩy pit-tông. Những jun ấy không mất đi đâu cả. Chúng đã nâng pit-tông lên và đẩy lùi phần không khí phía trên.

::: example ex:var-heating (Mười kelvin cho một mol argon)
Một nguyên tử argon chỉ có thể tích trữ năng lượng bằng cách bay nhanh hơn. Khi đó thuyết động học của chất khí, mà Tập P3 sẽ dẫn ra, cho $U = \frac{3}{2}nRT$, và do đó $C_V = \frac{3}{2}nR$.

*Pit-tông bị khoá.* $\frac{3}{2} \times \qty{8.314}{J/K} \times \qty{10}{K} = \qty{124.7}{J}$.

*Pit-tông tự do.* Thể tích tăng $nR\,\Delta T/p = \qty{0.831}{L}$, và ở 1 bar việc ấy cần \qty{83.1}{J}. Cùng với phần thứ nhất, ta có \qty{207.9}{J}, như trong @fig:var-energy-shares.
:::

::: figure fig:var-energy-shares {fig=f1-06-energy-shares width=0.8}
Nhiệt đi về đâu. Phần thứ nhất như nhau ở cả hai xi lanh, vì khí ở hai bên ấm lên như nhau.
:::

Argon thật cũng cho như vậy. Với một mol ở 25 °C và 1 bar, các bảng ghi 12,48 J/K ở thể tích không đổi và 20,83 J/K ở áp suất không đổi [@nistfluid2026]. Hiệu của chúng là 8,35, lớn hơn một chút so với @eq:var-cp-cv. Phần dư ấy cho thấy các nguyên tử argon có hút nhau, nhưng yếu thôi.

Với nước thì bạn dễ quên chữ cái nhỏ ấy hơn. Một mol nước có 74,54 J/K ở thể tích không đổi và 75,33 J/K ở áp suất không đổi [@nistfluid2026]. Chênh lệch chỉ là một phần trăm, vì nước hầu như không nở. Trong phần ấy hầu như không có gì là công đẩy không khí. Nó đi vào các phân tử, vốn hút nhau và bây giờ ở cách nhau xa hơn một chút. Ở nước, độ dốc thứ hai của bước 1 khác không. Nhưng một phần trăm là ít, và vì thế trong bếp chẳng ai hỏi cái gì được giữ nguyên. Với argon, phần chênh lệch ấy bằng hai phần ba của $C_V$.

## Từ chữ cái này sang chữ cái kia {#sec:var-bridge}

Bước 4 không chỉ nói về chất khí. Nó là cây cầu đi từ độ dốc khi giữ một thứ sang độ dốc khi giữ một thứ khác. Hãy lấy một đại lượng $f$ bất kì phụ thuộc vào $T$ và $V$, viết biến thiên toàn phần của nó, rồi chia cho $\mathrm{d}T$ trên một đường có $p$ không đổi:

$$ \left(\frac{\partial f}{\partial T}\right)_p = \left(\frac{\partial f}{\partial T}\right)_V + \left(\frac{\partial f}{\partial V}\right)_T \left(\frac{\partial V}{\partial T}\right)_p. $$ {#eq:var-bridge}

Hãy đọc nó như một người đi trên sườn núi. Nếu bạn tiến lên một kelvin ở áp suất không đổi thì thể tích cũng thay đổi. Vậy bạn không chỉ leo theo cái dốc ở ngay trước mặt. Bạn còn leo sang bên, và độ dốc cuối cùng cho biết bạn đi sang bên bao xa.

Có đúng không? Hãy đặt chính áp suất vào chỗ của $f$. Ở vế trái là độ biến thiên của áp suất trong khi áp suất được giữ nguyên, và nó phải bằng không. Ở vế phải là ba con số mà ta đã biết từ @sec:a-surface-and-its-cuts:
$$ \qty{4.157}{mbar/K} + (\qty{-62.36}{mbar/L}) \times \qty{0.06667}{L/K} = 0. $$
@fig:var-slope-directions vẽ hai hướng ấy trên mặt. Hướng này thì đi lên, còn hướng kia giữ nguyên độ cao, vì phía trước bạn được bao nhiêu thì sang bên bạn mất bấy nhiêu. Chúng xuất phát từ cùng một điểm, và trên cả hai hướng nhiệt độ đều tăng.

::: figure fig:var-slope-directions {fig=f1-06-slope-directions width=0.65}
Một trạng thái và hai hướng. Nâu đỏ: thể tích được giữ nguyên, và áp suất tăng 4,16 mbar cho mỗi kelvin. Tím: áp suất được giữ nguyên, nên độ dốc của nó bằng 0.
:::

## Chữ cái của bạn là chữ nào? {#sec:var-which-held}

Không ai ngồi ở bàn mà chọn chữ cái ấy. Cái bình của bạn chọn nó. Thành bình dày thì giữ thể tích. Không khí bên ngoài thì giữ áp suất. Một bể nước lớn thì giữ nhiệt độ, nếu bạn làm đủ chậm. @fig:var-which-held điểm qua vài thí nghiệm.

::: figure fig:var-which-held {fig=f1-06-which-held width=1}
Năm thí nghiệm. Hãy che hai cột cuối lại và tìm xem mỗi cái bình giữ cái gì.
:::

Phần lớn việc hoá học làm trong bình hở, nên phần lớn các bảng số liệu giữ áp suất. Khi bạn lấy một con số trong bảng để dùng cho bình kín, trước hết hãy nhìn chữ cái ấy. Với chất lỏng, sai số thường nhỏ. Với chất khí, @eq:var-cp-cv cho biết nó lớn đến đâu.

::: check chk:what-is-held
1. Một dây đốt cung cấp 100 J cho một mol argon. Khí ấm thêm bao nhiêu khi pit-tông bị khoá, và bao nhiêu khi pit-tông tự do?
2. Với nitơ, các bảng ghi $C_p = \qty{29.2}{J/K}$ cho một mol ở 25 °C và 1 bar [@nistfluid2026]. Hãy tìm $C_V$. Vì sao nó lớn hơn của argon?
3. Với hai mol khí, $C_p - C_V$ ở 5 bar có lớn hơn ở 1 bar không?
4. Hãy viết cây cầu từ $\left(\frac{\partial f}{\partial p}\right)_T$ sang $\left(\frac{\partial f}{\partial p}\right)_V$, với $f$ phụ thuộc vào $p$ và $T$.
5. Một bình thép kín chứa argon để trong một nhà kho nóng. Độ dốc nào cho bạn biết áp suất trong bình thay đổi thế nào? Cái gì được giữ nguyên?
:::

Đến đây, chúng ta đã leo trên các mặt và so sánh các độ dốc của chúng. Nhưng nhiều khi bạn chẳng muốn leo chút nào. Bạn tìm điểm thấp nhất, mà bạn lại không nhìn được mặt ấy từ trên cao.
