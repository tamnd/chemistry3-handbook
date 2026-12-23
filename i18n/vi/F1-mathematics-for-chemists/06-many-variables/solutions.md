---
title: Lời giải
source: content/F1-mathematics-for-chemists/06-many-variables/solutions.md
source_hash: e98b4e3c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-surface-and-its-cuts
1. Hàng dưới cùng tăng 76 mbar trên 20 K, tức là 3,8 mbar/K. Thể tích được giữ, ở 22 L.
2. Cột cuối giảm 260 mbar trên 4 L, tức là −65 mbar/L. Nhiệt độ được giữ, ở 310 K. Độ dốc là $-p/V$, và ở cùng thể tích thì khí nóng hơn có áp suất cao hơn.
3. $-nRT/p^2$. Nó âm: nén mạnh hơn thì khí nhỏ lại.
4. Trong bình là $\left(\frac{\partial p}{\partial T}\right)_V$, trong quả bóng bay là $\left(\frac{\partial V}{\partial T}\right)_p$.
5. Cái được giữ. Một độ dốc của áp suất cần một chữ cái nhỏ, ở đây là chữ $V$ của một cái chai kín. Cũng thiếu cả nhiệt độ, vì độ dốc này ở 5 °C và ở 25 °C không như nhau.
:::

::: answer chk:a-small-total-change
1. $4{,}16 \times 2 + (-62{,}4) \times (-0{,}5) = 8{,}3 + 31{,}2 = 39{,}5$ mbar. Hai phần cùng đẩy áp suất lên: khí nóng hơn trong chỗ hẹp hơn.
2. $\qty{0.0667}{L/K} \times \qty{5}{K} = \qty{0.333}{L}$. Cách khác: $V/T$ giữ nguyên, nên $V = 20 \times 305/300 = 20{,}333$ L.
3. Khoảng 100 lần: từ 1,98 mbar xuống 0,020 mbar. Mười lần vì bước nhỏ hơn, và mười lần nữa vì phần sai cũng nhỏ hơn.
4. $10^{-3}/10^{-4} = 10$ bar/K. Nó nguy hiểm hơn nước, với 5,7 bar/K ở 25 °C.
5. Nước lại lấy 3,0 mL, nên còn 2,0 mL, và áp suất là $1 \times (5/2{,}0) \times (308/298)$, khoảng 2,6 bar. Với 30 mL, nó là 1,15 bar.
:::

::: answer chk:state-or-path
1. Khí cho 2479 J trên đường B và nhận 1239 J trên đường C. Tổng cộng nó đã cho 1240 J dưới dạng công, và đã nhận từng ấy nhiệt.
2. Khối lượng riêng và nhiệt độ.
3. Bước thứ nhất đạt, vì cả hai độ dốc đều bằng 1. Đó là độ biến thiên của $xy$. Ở bước thứ hai, hai độ dốc là 1 và −1, nên không có hàm nào.
4. "Một chất khí nóng có nhiều năng lượng." Công chỉ có trên đường đi.
5. Không. Thể tích là một hàm trạng thái. Nếu hai con số khác nhau thì có người đã đo sai, hoặc hai trạng thái không giống nhau.
:::

::: answer chk:what-is-held
1. Bị khoá: $\qty{100}{J}/\qty{12.47}{J/K} = \qty{8.0}{K}$. Tự do: $\qty{100}{J}/\qty{20.79}{J/K} = \qty{4.8}{K}$.
2. $29{,}2 - 8{,}3 = 20{,}9$ J/K. Một phân tử nitơ có thể vừa bay vừa quay, và việc quay cũng cần năng lượng. Một nguyên tử argon thì chỉ có thể bay.
3. Không. Trong cả hai trường hợp nó là $nR$, 16,6 J/K, và trong đó không có áp suất.
4. $\left(\frac{\partial f}{\partial p}\right)_V = \left(\frac{\partial f}{\partial p}\right)_T + \left(\frac{\partial f}{\partial T}\right)_p \left(\frac{\partial T}{\partial p}\right)_V$.
5. $\left(\frac{\partial p}{\partial T}\right)_V$. Thép giữ thể tích, và cái van đóng giữ lượng chất.
:::

::: answer chk:the-lowest-point
1. Hai độ dốc là $2x - 4$ và $2y + 2$, nên điểm ấy là $(2, -1)$. Ở đây $a = c = 2$ và $b = 0$, và đó là một cái bát.
2. Hai độ dốc là $y$ và $x$, nên điểm ấy là $(0, 0)$. Ở đây $a = c = 0$ và $b = 1$. Mặt đi lên dọc theo $x = y$ và đi xuống dọc theo $x = -y$. Đó là một con đèo.
3. $A = \frac{1}{N}\sum y_i$, trung bình của mọi $y$. Nếu không có gì phụ thuộc vào $x$ thì đường tốt nhất nằm ngang ở độ cao trung bình.
4. Chưa chắc. Ở đó cả hai độ dốc bằng không, nhưng anh ấy mới nhìn theo hai hướng. Chỗ ấy có thể là một con đèo nằm chéo, hoặc đỉnh của một quả đồi nhỏ hơn. Anh ấy phải thay đổi cả hai cùng lúc, một chút về mỗi phía.
5. Không, chúng khác không, và định lí vẫn đứng vững. Nó nói về những điểm nằm bên trong miền. Ở mép, mặt vẫn có thể tiếp tục đi xuống, chỉ có cái bảng là hết.
:::

## Bài tập

::: answer exr:var-two-slopes
12,4 L. Hai độ dốc là $\left(\frac{\partial V}{\partial T}\right)_p$ = +41,6 mL/K và $\left(\frac{\partial V}{\partial p}\right)_T$ = −6,2 L/bar.
:::

::: solution exr:var-two-slopes
$V = nRT/p = 0{,}08314 \times 298/2{,}0 = 12{,}39$ L. Khi giữ $p$, $V$ là một số nhân với $T$, và độ dốc là $nR/p = 0{,}08314/2{,}0 = 0{,}0416$ L/K. Khi giữ $T$, độ dốc là $-nRT/p^2 = -V/p = -12{,}39/2{,}0 = -6{,}19$ L/bar. Thêm trọn một bar thì thể tích không giảm 6,19 L mà chỉ giảm 4,13 L, vì đường cong này cong nhiều.
:::

::: answer exr:var-nine-numbers
$0{,}30 \times 10^{-3}$ mol/(L s) cho mỗi kelvin, khi giữ nồng độ. $20 \times 10^{-3}$ mỗi giây, khi giữ nhiệt độ. Từ 20 đến 40 °C, độ dốc thứ hai lớn lên gấp bốn, từ 10 đến $40 \times 10^{-3}$ mỗi giây.
:::

::: solution exr:var-nine-numbers
Từ ô ở giữa, hãy đi lên và đi xuống: $(8{,}0 - 2{,}0)/20 = 0{,}30$, tính bằng $10^{-3}$ mol/(L s) cho mỗi kelvin. Đi sang trái và sang phải: $(6{,}0 - 2{,}0)/0{,}20 = 20$. Đơn vị là $10^{-3}$ mol/(L s) chia cho mol/L, tức là $10^{-3}\,\mathrm{s^{-1}}$. Trong hàng 20 °C, độ dốc là $(3{,}0 - 1{,}0)/0{,}20 = 10$, và trong hàng 40 °C nó là $(12{,}0 - 4{,}0)/0{,}20 = 40$. Độ dốc theo nồng độ chính là hằng số tốc độ phản ứng, và nó tăng gấp đôi sau mỗi 10 kelvin. Để được độ dốc của độ dốc, bạn có thể lấy các hàng trước hoặc các cột trước. Cả hai cách đều cho $12{,}0 - 4{,}0 - 3{,}0 + 1{,}0 = 6{,}0$, chia cho 20 K và 0,20 mol/L.
:::

::: answer exr:var-open-pot
1. $p$, $\left(\frac{\partial V}{\partial T}\right)_p$. 2. $V$, $\left(\frac{\partial p}{\partial T}\right)_V$. 3. $p$, gần đúng, $\left(\frac{\partial V}{\partial T}\right)_p$. 4. $T$, $\left(\frac{\partial V}{\partial p}\right)_T$.
:::

::: solution exr:var-open-pot
Không khí ép lên nồi canh, và áp suất này giữ nguyên. Bình xịt thì cứng. Vỏ quả bóng bay kéo mạnh hơn một chút khi bị căng, nên áp suất bên trong không giữ nguyên hoàn toàn. Cái xô nhận lấy nhiệt của khí bị nén, nhưng chỉ khi bạn đẩy từ từ. Trong 2, 3 và 4, lượng chất cũng được giữ, còn trong 1 chỉ khi bạn bỏ qua hơi nước.
:::

::: answer exr:var-three-ways-down
Trên đường B. Trên đường A, khí lạnh dần suốt đường đi. Trên đường C, nó nóng lên trước, và ở cuối đường nó lại ấm như lúc đầu.
:::

::: solution exr:var-three-ways-down
Khi giữ $T$, $pV$ không đổi. Trên B bạn đọc được 2,5; 1,67 và 1,25 bar tại 10, 15 và 20 L, và tích nào cũng bằng 25. Trên A các tích là 25, 19 và 16, nên số kelvin giảm còn 63 phần trăm. Trên C chúng là 25, 28 và 25. Ở khoảng giữa, đường thẳng nằm cao hơn đường có nhiệt độ không đổi, nhiều nhất là một phần tám.
:::

::: answer exr:var-linear-rule
Ước lượng −0,080 L, chính xác −0,078 L. Nó lệch 2 mL, khoảng 3 phần trăm của độ biến thiên.
:::

::: solution exr:var-linear-rule
$\left(\frac{\partial V}{\partial T}\right)_p = V/T = 24{,}79/298{,}15 = 0{,}0831$ L/K, và 5 K cho +0,416 L. $\left(\frac{\partial V}{\partial p}\right)_T = -V/p = -24{,}79$ L/bar, và 0,020 bar cho −0,496 L. Tổng là −0,080 L. Phương trình khí cho $0{,}083145 \times 303{,}15/1{,}020 = 24{,}711$ L, tức là −0,078 L. Hai phần gần như bù trừ cho nhau, và khi đó một sai số nhỏ trong mỗi phần trông rất lớn trong tổng.
:::

::: answer exr:var-equal-volume
Những đường thẳng đi qua điểm không. 1 và 3 nằm trên cùng một đường, ở 20,8 L. Độ dốc là $\left(\frac{\partial p}{\partial T}\right)_V$. Các nguyên tử của 1 và 3 cách nhau như nhau, còn của 2 và 3 thì bay nhanh như nhau, và của 1 và 4 cũng vậy.
:::

:::: solution exr:var-equal-volume
Khi giữ $V$, $p = (nR/V)\,T$ là một số nhân với $T$. Vậy mỗi đường đi qua điểm không, và thể tích càng nhỏ thì đường càng dốc. @fig:var-ans-equal-volume có bản đồ và các xi lanh. Từ 1 đến 2, khí nóng lên dưới cùng một áp suất, và pit-tông lên cao gấp đôi. Từ 1 đến 3, pit-tông bị khoá. Các nguyên tử vẫn cách nhau như trước, nhưng chúng đập vào thành mạnh hơn và thường xuyên hơn. Nhanh như nhau có nghĩa là cùng nhiệt độ, và có hai cặp như thế: 1 và 4, 2 và 3.

::: figure fig:var-ans-equal-volume {fig=f1-06-ans-equal-volume width=1}
Đáp án của @exr:var-equal-volume. Bên trái: những đường có thể tích bằng nhau. Bên phải: bốn trạng thái, vẽ thành chất khí dưới một pit-tông.
:::
::::

::: answer exr:var-full-of-propane
$\alpha_V = 3{,}33 \times 10^{-3}$ cho mỗi kelvin, $\kappa_T = 6{,}3 \times 10^{-4}$ cho mỗi bar, và 5,2 bar cho mỗi kelvin. Sau 15 K, áp suất sẽ khoảng 90 bar.
:::

::: solution exr:var-full-of-propane
Trên hai kelvin, khối lượng riêng giảm 3,277 kg/m³, nên $\alpha_V = 3{,}277/(2 \times 492{,}51) = 3{,}33 \times 10^{-3}\,\mathrm{K^{-1}}$. Trên hai bar, nó tăng 0,624 kg/m³, nên $\kappa_T = 0{,}624/(2 \times 492{,}51) = 6{,}34 \times 10^{-4}\,\mathrm{bar^{-1}}$. Theo @eq:var-bottle, tỉ số là 5,2 bar/K. Trong 15 K, áp suất tăng thêm 79 bar, nếu cả hai con số giữ nguyên. Propane nở nhiều gấp 13 lần nước và cũng dễ nén gấp 14 lần, nên tỉ số gần bằng tỉ số của nước. Khi có khí ở phía trên chất lỏng, propane có chỗ để nở ra. Khi đó áp suất chỉ là áp suất của hơi, dưới 10 bar ở 25 °C.
:::

::: answer exr:var-exact-three
1. Đạt, $x^2y$. 2. Không đạt. 3. Đạt, $T/p$. Sau phép chia, bước thứ hai là $y\,\mathrm{d}x + x\,\mathrm{d}y$, và nó đạt, với $xy$.
:::

::: solution exr:var-exact-three
1. Độ dốc của $2xy$ theo $y$ là $2x$, và độ dốc của $x^2$ theo $x$ là $2x$.
2. Hai độ dốc là $x$ và $2x$.
3. Độ dốc của $1/p$ theo $p$ là $-1/p^2$, và độ dốc của $-T/p^2$ theo $T$ cũng là $-1/p^2$. Hàm là $T/p$. Với một mol khí lí tưởng, nó là thể tích chia cho $R$, nên nó buộc phải đạt.

Một bước không thuộc về hàm nào có thể trở thành bước của một hàm khi bạn chia nó cho đúng thứ. @exr:var-entropy-factor làm điều ấy với nhiệt, và kết quả là một trong những đại lượng lớn của hoá học.
:::

::: answer exr:var-order-of-works
A cho ít nhất và C cho nhiều nhất. Khoảng 1400, 1740 và 1880 J. Mỗi vòng cỗ máy cho khoảng 140 J.
:::

::: solution exr:var-order-of-works
Công là diện tích dưới đường cong. C nằm cao nhất, và A nằm thấp nhất. Với các dải rộng 2,5 L, các đỉnh nghiêng cho 1404 J với A, 1744 J với B và 1876 J với C. Diện tích chính xác là 1388, 1733 và 1875 J. Với một đường cong võng xuống như sợi dây xích, các đỉnh nghiêng cho hơi nhiều, còn với đường thẳng, chúng cho đúng diện tích. Sau mỗi vòng, cỗ máy giữ lại $1875 - 1733 = 142$ J, diện tích giữa hai đường. Đường A kết thúc ở một trạng thái khác, lạnh hơn và ở áp suất thấp hơn. Vậy công nhỏ hơn của nó không phải là ví dụ cho "cùng hai đầu, công khác nhau". Muốn thế bạn cần B và C.
:::

::: answer exr:var-cyclic-check
Có, cả hai lần. Kết quả buộc phải như vậy.
:::

::: solution exr:var-cyclic-check
Với khí lí tưởng, $T = pV/(nR)$ và $V = nRT/p$:
$$ \frac{nR}{V} \times \frac{p}{nR} \times \left(-\frac{nRT}{p^2}\right) = -\frac{nRT}{pV} = -1. $$
Với chất khí kia, $T = p(V - nb)/(nR)$ và $V = nRT/p + nb$. Các độ dốc là $nR/(V - nb)$, $p/(nR)$ và $-nRT/p^2$, và tích là $-nRT/\bigl(p(V - nb)\bigr) = -1$. Phép dẫn ra @eq:var-cyclic không dùng phương trình khí nào. Nó đúng với ba đại lượng bất kì mà trong đó hai đại lượng quyết định đại lượng thứ ba, nếu không độ dốc nào bằng không.
:::

::: answer exr:var-upside-down
Trong độ dốc của bạn ấy, áp suất được giữ, còn trong cái hộp thì năng lượng được giữ. Khí lí tưởng vẫn ở 300 K.
:::

::: solution exr:var-upside-down
Lật ngược lại, $\left(\frac{\partial V}{\partial T}\right)_p$ = 67 mL/K cho $\left(\frac{\partial T}{\partial V}\right)_p$ = 15 K/L. Con số này cho biết phải làm khí nóng thêm bao nhiêu để nó nở dưới một pit-tông có áp suất không đổi. Trong cái hộp, không ai đun nóng khí, và khí không đẩy pit-tông nào. Không nhiệt và không công, nên $U$ được giữ, và câu hỏi là về $\left(\frac{\partial T}{\partial V}\right)_U$. Với khí lí tưởng, $U$ chỉ phụ thuộc vào $T$. Nếu $U$ giữ nguyên thì $T$ giữ nguyên, và độ dốc này bằng 0. Bạn được phép lật ngược một độ dốc, nhưng chữ cái nhỏ vẫn ở nguyên chỗ của nó.
:::

::: answer exr:var-one-percent
Từ 19,8 đến 20,2 L. Tính theo phần trăm, sai số lớn bằng bước đi.
:::

::: solution exr:var-one-percent
Trên viên gạch, độ biến thiên là $-(p_0/V_0)\,\Delta V$. Trên đường cong, nó là
$$ \frac{p_0V_0}{V_0 + \Delta V} - p_0 = -\frac{p_0}{V_0}\,\Delta V \times \frac{V_0}{V_0 + \Delta V}. $$
Vậy viên gạch cho $1 + \Delta V/V_0$ lần độ biến thiên thật. Thừa một phần trăm nghĩa là một bước bằng một phần trăm của thể tích, 0,2 L. Khi thể tích nhỏ đi, viên gạch cho thiếu một phần trăm tại −0,2 L. Hình cũng cho thấy điều này, vì ở cả hai bên đường thẳng đều nằm thấp hơn đường cong. Với 1 L, sai số là 5 phần trăm, và nhiều người đoán ít hơn.
:::

::: answer exr:var-calibration-line
$y = 0{,}013 + 0{,}198\,x$. Khi đi qua số không: còn lại điều kiện thứ hai, và độ dốc là 0,204. Tổng các bình phương của đường tự do nhỏ hơn, 0,0006 so với 0,0008.
:::

::: solution exr:var-calibration-line
Các tổng là $\sum x_i = 6$, $\sum y_i = 1{,}24$, $\sum x_i^2 = 14$ và $\sum x_iy_i = 2{,}85$. Các điều kiện là $4A + 6B = 1{,}24$ và $6A + 14B = 2{,}85$. Lấy điều kiện thứ hai trừ đi 1,5 lần điều kiện thứ nhất: $5B = 0{,}99$, nên $B = 0{,}198$ và $A = (1{,}24 - 1{,}188)/4 = 0{,}013$. Người đồng nghiệp giữ $A$ ở số không và chỉ có một tay điều khiển. Với anh ấy, $\left(\frac{\partial Q}{\partial B}\right)_A = 0$ cho $14B = 2{,}85$ và $B = 0{,}2036$. Đường của anh ấy là một trong những đường mà bạn đã tìm qua, nên tổng của nó không thể nhỏ hơn tổng của đường tốt nhất. Bạn biết điều ấy trước mọi con số. Nhưng nó không nói rằng đường của bạn gần sự thật hơn. Người đồng nghiệp đã dùng một sự thật không có trong bốn số đo.
:::

::: answer exr:var-gas-thermometer
$\left(\frac{\partial p}{\partial T}\right)_V = p/T$ = 3,661 mbar/K, và 373,1 K. Với bầu to hơn, nhiệt độ tính được thấp hơn 0,37 K.
:::

::: solution exr:var-gas-thermometer
Thuỷ tinh giữ thể tích và chỗ hàn kín giữ lượng chất, nên $p$ là một số nhân với $T$. Độ dốc là $1000{,}0/273{,}16 = 3{,}661$ mbar/K. Nước sôi có $1366/3{,}661 = 373{,}1$ K. Nếu bầu nóng to hơn một phần nghìn thì áp suất thấp hơn một phần nghìn. Nếu bầu cứng thì áp suất sẽ là 1367,4 mbar, tức là 373,5 K. Ai muốn chính xác đến phần trăm của một kelvin thì phải hiệu chỉnh cho thuỷ tinh.
:::

::: answer exr:var-van-der-waals
4\. 8,35 J/(K mol). 5. 0,79 J/(K mol), và các bảng có cùng hiệu ấy.
:::

::: hint exr:var-van-der-waals
Ở phần 3, hãy viết $u = V - b$. Độ dốc của $1/u$ theo $V$ là $-1/u^2$, và của $1/V^2$ là $-2/V^3$. Ở phần 5, hãy trở lại @eq:var-bottle.
:::

::: solution exr:var-van-der-waals
1. $T \times \frac{R}{V} \times \frac{R}{p} = \frac{R \times RT}{pV} = R$, như trong @eq:var-cp-cv với một mol.
2. $C_p - C_V = -T\left(\frac{\partial p}{\partial T}\right)_V^2 \Big/ \left(\frac{\partial p}{\partial V}\right)_T$. Độ dốc ở mẫu số âm, nên hiệu dương.
3. Các độ dốc là $\left(\frac{\partial p}{\partial T}\right)_V = \frac{R}{V - b}$ và $\left(\frac{\partial p}{\partial V}\right)_T = -\frac{RT}{(V - b)^2} + \frac{2a}{V^3}$. Hãy thay chúng vào, rồi nhân cả tử và mẫu với $(V - b)^2/(RT)$.
4. $2a(V - b)^2/(RTV^3)$ là $2 \times 1{,}36 \times 24{,}77^2/(0{,}08314 \times 298 \times 24{,}8^3) = 0{,}00442$. Vậy hiệu là $8{,}314/(1 - 0{,}00442) = 8{,}351$ J/(K mol). Lực hút của các nguyên tử thêm vào nửa phần trăm, còn chỗ trống $b$ hầu như không có tác dụng. Các bảng cho 8,355.
5. $\left(\frac{\partial p}{\partial T}\right)_V = \alpha_V/\kappa_T$ và $\left(\frac{\partial V}{\partial T}\right)_p = \alpha_V V$, và tích của chúng với $T$ là $TV\alpha_V^2/\kappa_T$. Với nước, $\kappa_T = 4{,}52 \times 10^{-10}\,\mathrm{Pa^{-1}}$ và $V = 1{,}807 \times 10^{-5}\,\mathrm{m^3}$, nó là 0,79 J/(K mol). Các bảng cho $75{,}33 - 74{,}54 = 0{,}79$. Chỉ từ các khối lượng riêng mà bạn biết được hiệu của hai nhiệt dung.
:::

::: answer exr:var-entropy-factor
2\. $C_V \ln T + nR\ln V$, cộng một hằng số bất kì. 3. Nhiệt: 1718 J trên A và 2479 J trên B. Nhiệt chia cho nhiệt độ: 5,76 J/K trên cả hai. 4. Với nhiệt là diện tích của vòng, với đại lượng kia là không.
:::

::: hint exr:var-entropy-factor
Trên đường B, trước hết áp suất được giữ, sau đó là thể tích. Với phần đầu hãy dùng $C_p\,\mathrm{d}T$, với phần sau là $C_V\,\mathrm{d}T$. Diện tích dưới $1/T$ là một logarit (@eq:are-log).
:::

:::: solution exr:var-entropy-factor
1. Với chất khí này, $C_V$ là hằng số, nên độ dốc của nó theo $V$ bằng 0. Độ dốc của $nRT/V$ theo $T$ là $nR/V$. Chúng không bằng nhau.
2. Bây giờ hai số ấy là $C_V/T$ và $nR/V$. Trong số thứ nhất không có $V$, và trong số thứ hai không có $T$. Cả hai độ dốc bằng 0, và bước này đạt. Hàm của nó là $C_V\ln T + nR\ln V$.
3. Đường A chỉ có phần thứ hai. Nhiệt là $nRT\ln 2 = 1718$ J, và chia cho 298,15 K thì được 5,763 J/K. Trên đường B, khí đi từ 298,15 K đến 596,3 K dưới áp suất không đổi và nhận $\frac{5}{2}R \times 298{,}15 = 6197$ J. Sau đó nó nguội đi khi pit-tông bị khoá và trả lại $\frac{3}{2}R \times 298{,}15 = 3718$ J. Tổng là 2479 J. Chia cho nhiệt độ, tổng là $\frac{5}{2}R\ln 2 - \frac{3}{2}R\ln 2 = R\ln 2 = 5{,}763$ J/K. @fig:var-ans-heat-over-t cho thấy cả hai tổng.
4. Nhiệt của một vòng là diện tích bên trong nó, 761 J với vòng của @fig:var-loop. Tổng của nhiệt chia cho nhiệt độ bằng không với mọi vòng, vì hàm trở về giá trị cũ.

Một jun ở nhiệt độ cao được tính nhẹ hơn một jun ở nhiệt độ thấp, và khi tính như thế thì đường đi không còn quan trọng nữa. Hàm ấy là entropy. Trong @sec:why-cold-counts-more bạn gặp chính thừa số này từ phía hoá học.

::: figure fig:var-ans-heat-over-t {fig=f1-06-ans-heat-over-t width=1}
Đáp án của @exr:var-entropy-factor. Các vạch đậm là tổng của hai đường. Nhiệt thì khác nhau, còn nhiệt chia cho nhiệt độ thì không.
:::
::::

::: answer exr:var-how-much-air
Khoảng 25 mL. Với 11 mL, không còn chỗ cho không khí, và áp suất tăng vọt như trong một chai đầy. Với 50 mL, nó là 1,4 bar.
:::

::: hint exr:var-how-much-air
Trước hết hãy tìm xem nước nở thêm mấy phần từ 25 đến 55 °C. Sau đó hãy hỏi bọt khí được co lại còn mấy phần của thể tích ban đầu, ở 55 °C và 2,0 bar.
:::

::: solution exr:var-how-much-air
Nước nở thêm $997{,}05/985{,}69 - 1 = 1{,}15$ phần trăm, tức là khoảng 11 mL. Một bọt khí có 1,00 bar ở 298 K được phép có 2,0 bar ở 328 K, nên nó được co lại còn $(1/2{,}0) \times (328/298) = 0{,}55$ thể tích của nó. Vậy 45 phần trăm của bọt khí phải đủ chỗ cho nước: $11{,}2/0{,}45 = 25$ mL. Sau khi nóng lên, bọt khí còn 13,8 mL. Với 50 mL thì còn 39 mL, và áp suất là $(50/39{,}05) \times (328/298) = 1{,}41$ bar. Với 11 mL, nước cần 11,4 mL, và không còn bọt khí nào nữa. Từ đó trở đi, mỗi kelvin thêm vào vài bar.

Nước nóng đưa hơi của nó vào bọt khí, và hơi này làm áp suất tăng thêm. Vậy bọt khí phải lớn hơn mức ta đã tính. Nếu không khí tan vào nước, hoặc thép nở ra một chút, thì áp suất thấp hơn. Ta đã tính mà bỏ qua việc nước bị nén. Ở 2 bar thì như vậy là ổn: phần ấy chỉ là 0,05 mL.
:::

::: answer exr:var-flat-points-of-a-reaction
1. $(-1, 0)$, $(0, 0)$ và $(1, 0)$. 2. Hai điểm ngoài là hai cái bát, điểm giữa là một con đèo. 3. Lên cao 1. 5. Dọc theo $y = \pm 1{,}12\,x$.
:::

::: hint exr:var-flat-points-of-a-reaction
Một tích bằng không khi một thừa số của nó bằng không. Ở phần 5, hãy viết $f = 1$ ở gần điểm giữa, nơi $x^4$ nhỏ đến mức có thể bỏ đi.
:::

:::: solution exr:var-flat-points-of-a-reaction
1. $\left(\frac{\partial f}{\partial x}\right)_y = 4x(x^2 - 1)$ bằng không khi $x = -1$, 0 và 1. $\left(\frac{\partial f}{\partial y}\right)_x = 3{,}2\,y$ bằng không khi $y = 0$.
2. Các độ cong là $a = 12x^2 - 4$ và $c = 3{,}2$, còn số hỗn hợp $b$ bằng 0. Tại $x = \pm 1$, $a = 8$ và $ac > 0$, nên đó là hai cái bát. Tại $x = 0$, $a = -4$, nên một đường đi xuống còn đường kia đi lên. Đó là một con đèo. Định lí đòi hỏi $a > 0$, nên hãy đổi chỗ hai trục, và khi đó nó cho $ac < b^2$.
3. Hai chỗ trũng có độ cao 0 và đèo có độ cao 1. Mọi đường từ trái sang phải đều phải cắt đường $x = 0$. Trên đường này, độ cao là $1 + 1{,}6\,y^2$, nên không ai qua được với độ cao nhỏ hơn 1, và tại $y = 0$ thì không cần hơn.
4. @fig:var-ans-three-atoms có các hình vẽ. Ở đèo, B thuộc về A một nửa và thuộc về C một nửa. Không có gì giữ cách sắp xếp này. Chỉ một cú đẩy rất nhẹ là B ngả về một phía.
5. Bỏ $x^4$ đi: $1 - 2x^2 + 1{,}6y^2 = 1$, nên $y^2 = 1{,}25\,x^2$ và $y = \pm 1{,}12\,x$. Trên một sườn dốc, viên gạch không nằm ngang. Trên một viên gạch không nằm ngang, chỉ có một hướng giữ nguyên độ cao, nên chỉ có một đường cùng độ cao đi qua điểm ấy. Muốn có chỗ cắt nhau thì cần hai hướng nằm ngang, và khi đó cả viên gạch nằm ngang.

::: figure fig:var-ans-three-atoms {fig=f1-06-ans-three-atoms width=1}
Đáp án của @exr:var-flat-points-of-a-reaction, phần 4. Ba nguyên tử tại ba điểm phẳng.
:::
::::
