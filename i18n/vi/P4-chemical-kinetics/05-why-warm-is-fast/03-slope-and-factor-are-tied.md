---
title: Độ dốc và thừa số buộc vào nhau
source: content/P4-chemical-kinetics/05-why-warm-is-fast/03-slope-and-factor-are-tied.md
source_hash: a06cd61b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nhóm đo cùng một phản ứng. Nhóm thứ nhất báo cáo $E_\mathrm{a} = 102$ kJ/mol và $A = \qty{2.7e13}{s^{-1}}$. Nhóm thứ hai có $E_\mathrm{a} = 105$ kJ/mol và $A = \qty{8.3e13}{s^{-1}}$. Hai thừa số khác nhau ba lần. Nhóm nào đã làm sai?

Trước khi trả lời, bạn hãy tính hằng số ở 45 °C từ mỗi cặp. Cặp thứ nhất cho $\qty{4.8e-4}{s^{-1}}$, và cặp thứ hai cho $\qty{4.8e-4}{s^{-1}}$. Chúng khớp nhau. Vậy họ không bất đồng về phản ứng. Họ bất đồng về một nơi mà chưa ai từng đứng.

## Cánh tay đòn dài {#sec:war-long-lever}

Chúng ta lấy năm hằng số của Daniels và Johnston cho $\ce{N2O5}$ ở thể khí, ở 25, 35, 45, 55 và 65 °C [@daniels1921]. Bạn đã biết đường thẳng này từ P2, và ở đó chỉ cần độ dốc là đủ. Bây giờ hãy hỏi về $A$. Trong @eq:war-arrhenius, $\ln A$ là độ cao của đường thẳng ở chỗ $1/T = 0$. Chỗ ấy không phải là 0 °C, cũng không phải là 0 K. Đó là chỗ mà $T$ lớn vô hạn.

::: figure fig:war-long-lever {fig=p4-05-long-lever width=1}
Năm điểm của năm 1921 và con đường đến $1/T = 0$. Mọi thứ đã đo nằm trong cái hộp nhỏ ở bên phải. Thừa số $A$ đọc ở mép bên trái. Dải màu nhạt cho thấy đường thẳng có thể xoay đi bao nhiêu.
:::

Năm điểm nằm giữa $2{,}957 \times 10^{-3}$ và $3{,}354 \times 10^{-3}\ \mathrm{K}^{-1}$. Điểm giữa của chúng ở $3{,}149 \times 10^{-3}$. Vậy từ điểm giữa đến mép bên trái xa gấp tám lần từ điểm đầu đến điểm cuối. Hãy cầm một cây thước ở một đoạn ngắn tại đầu của nó, và nhúc nhích tay một chút. Đầu kia vung đi.

Nó vung đi bao nhiêu? Đường thẳng xoay quanh điểm giữa của các điểm. Nếu $E_\mathrm{a}$ tăng 1 kJ/mol thì $\ln A$ tăng
$$ \frac{1000}{\qty{8.314}{}} \times \qty{3.149e-3}{} = \qty{0.379}{}, $$
và $A$ tăng theo thừa số $\mathrm{e}^{0{,}379} = 1{,}46$. Một kilojoule ở độ dốc đáng giá 46 phần trăm ở thừa số. Đó là toàn bộ bí mật của hai nhóm.

::: example ex:war-n2o5 (Độ dốc, thừa số và mối buộc giữa chúng)
Năm điểm của năm 1921 cho điều gì, nếu năm logarit có trọng số bằng nhau?

Các công thức là của F3 (@eq:fit-slope, @der:fit-slope-error, @eq:fit-constant-error), với $x = 1/T$ và $y = \ln k$. Độ phân tán của các điểm quanh đường thẳng là $u = 0{,}039$, khoảng 4 phần trăm của một hằng số.

- Độ dốc: $E_\mathrm{a} = 103{,}6 \pm 1{,}0$ kJ/mol. Đó là một con số tốt, 1 phần trăm.
- Thừa số: $\ln(A\,\mathrm{s}) = 31{,}5 \pm 0{,}4$. Vậy $A$ là $\qty{4.8e13}{s^{-1}}$, nhưng thay 4,8 bằng số nào từ 3,3 đến 7,2 cũng tốt như thế.
- Mối buộc: sai số của hai số đi cùng nhau. Con số đo điều này, hệ số tương quan, là $-0{,}999$ giữa độ dốc của đường thẳng và độ cao của nó ở mép. Nếu rào năng lượng thật cao hơn một kilojoule thì $\ln A$ thật cao hơn 0,38, gần như chắc chắn.

Mỗi dấu ± ở đây là một độ không đảm bảo đo chuẩn lấy từ năm điểm. Với ba khoảng cách tự do, một khoảng bắt được giá trị thật 95 lần trong một trăm thì rộng gấp 3,2 lần (F3, @sec:fit-n-minus-two).
:::

::: figure fig:war-tied {fig=p4-05-tied-slope-and-factor width=0.85}
Mọi cặp độ dốc và thừa số khớp với năm điểm tốt gần như nhau. Chúng lấp đầy một chiếc lá mảnh, chứ không phải cái hộp mà hai dấu ± sẽ vẽ ra. Hai chấm là hai nhóm ở phần mở đầu.
:::

Hãy nhìn cái hộp trong @fig:war-tied. Nếu bạn chỉ in hai độ không đảm bảo đo mà không in gì thêm, bạn nói với người đọc rằng mọi cặp trong hộp đều có thể. Gần như tất cả chúng đều không thể. Góc hộp với 104,6 kJ/mol và $\ln A = 31{,}1$ cho những hằng số nhỏ hơn 55 phần trăm so với mức đúng, ngay ở giữa các điểm.

## Dời trục {#sec:war-move-the-axis}

Có một cách chữa đơn giản, và bạn đã gặp nó ở F3 (@sec:fit-move-to-the-middle). Hãy đặt trục đứng vào giữa các điểm. Gọi $T_\mathrm{m}$ là nhiệt độ ở đó, với $1/T_\mathrm{m}$ là trung bình của mọi $1/T$, và gọi $k_\mathrm{m}$ là hằng số mà đường thẳng có ở chỗ này.

::: derivation der:war-centred-line (Đường thẳng không có cánh tay đòn) {lean="none: một đường thẳng viết từ một điểm khác, và quy tắc cộng các sai số độc lập"}
1. Viết @eq:war-arrhenius cho $T$ và cho $T_\mathrm{m}$, rồi trừ:
$$ \ln k = \ln k_\mathrm{m} - \frac{E_\mathrm{a}}{R}\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right). $$ {#eq:war-centred}
2. Trong một đường thẳng bình phương tối thiểu, độ cao ở điểm trung bình và độ dốc có những sai số không biết gì về nhau. Với độ dốc $B = -E_\mathrm{a}/R$ ta có $u_B = u/\sqrt{S_{xx}}$, và với độ cao ta có $u_\mathrm{m} = u/\sqrt{N}$ (@der:fit-constant-error).
3. Vậy ở nhiệt độ nào thì các bình phương cũng cộng lại, và
$$ u_{\ln k}^2 = u_\mathrm{m}^2 + \left(\frac{u_{E}}{R}\right)^2\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right)^2. $$ {#eq:war-band}
4. Thừa số là cùng công thức ấy ở $1/T = 0$. Ở đó dấu ngoặc là $1/T_\mathrm{m}$, cánh tay đòn dài nhất.
:::

Với năm 1921, điểm giữa ở $T_\mathrm{m} = 317{,}5$ K, tức là 44,4 °C. Ở đó $\ln(k_\mathrm{m}\,\mathrm{s}) = -7{,}728 \pm 0{,}018$. Hãy so sánh: độ cao ở mép chỉ biết được đến $\pm 0{,}4$, còn độ cao ở giữa biết được đến $\pm 0{,}018$. Vẫn là đường thẳng ấy với năm điểm ấy. Chỉ có câu hỏi là hay hơn.

::: figure fig:war-shift-the-axis {fig=p4-05-shift-the-axis width=1}
Cùng một đường thẳng, được hỏi ở hai chỗ. Bên trái, trục đứng ở $1/T = 0$, và độ cao ở đó không chắc chắn theo thừa số 1,48. Bên phải, trục đứng ở giữa các điểm, và độ cao không chắc chắn 2 phần trăm.
:::

Vì vậy, nếu bạn muốn nói cho ai biết bạn đã đo được gì, hãy đưa ra ba con số: độ dốc với độ không đảm bảo đo của nó, hằng số ở điểm giữa với độ không đảm bảo đo của nó, và nhiệt độ của điểm giữa. Hai độ không đảm bảo đo này độc lập với nhau, và @eq:war-band lo phần còn lại. Nếu bạn in cả $A$ theo thói quen, hãy cho biết mối buộc, hoặc in thêm một hay hai chữ số so với mức mà dấu ± cho phép. Nghe như thế là phạm lỗi với F3. Đây là lí do vì sao nó không phải là lỗi. Nếu bạn làm tròn 103,6 kJ/mol thành 104 và để nguyên $A$ là $\qty{4.8e13}{s^{-1}}$, hằng số ở 45 °C sẽ nhỏ hơn 15 phần trăm so với mức đúng. Từng con số riêng lẻ được làm tròn trong phạm vi độ không đảm bảo đo của nó. Cùng nhau, chúng đã ra khỏi chiếc lá.

::: figure fig:war-lever {fig=p4-05-lever-in-your-hand width=1 interactive=lever-in-your-hand}
Nghiêng đường thẳng đi. Chừng nào nó còn đi giữa các điểm, các hằng số hầu như không đổi. Hãy theo dõi con số ở mép bên trái.
:::

## Dự báo ở bên trong và bên ngoài {#sec:war-forecast}

Một đường thẳng dùng để làm gì? Bạn đọc hằng số ở một nhiệt độ mà chưa ai đo. @eq:war-band nói việc đó tốt đến đâu.

::: figure fig:war-line-with-a-band {fig=p4-05-line-with-a-band width=0.85}
Điều mà đường thẳng biết. Độ cao so với trục là độ không đảm bảo đo của đường thẳng, theo phần trăm, theo nhiệt độ. Năm điểm nằm ở chỗ dải hẹp. Đường cong là @eq:war-band với các con số của năm 1921.
:::

::: example ex:war-forecast-zero (Một dự báo ở điểm băng tan)
Đường thẳng từ 25 đến 65 °C nói gì cho 0 °C?

Theo @eq:war-centred, $1/273{,}15 - 1/317{,}52 = 5{,}116 \times 10^{-4}\ \mathrm{K}^{-1}$. Nhân với $E_\mathrm{a}/R = 12\,459$ K được 6,374. Vậy $\ln k = -7{,}728 - 6{,}374 = -14{,}102$ và $k = \qty{7.5e-7}{s^{-1}}$.

*Chắc chắn đến đâu?* Theo @eq:war-band, độ dốc góp $\frac{1039}{8{,}314} \times 5{,}116 \times 10^{-4} = 0{,}064$ và điểm giữa góp 0,018. Cộng lại là 0,066, tức là 7 phần trăm. (Một điểm mới đơn lẻ còn có độ phân tán riêng của nó. Tính cả phần ấy, bạn được 8 phần trăm của P2.)

*Nếu bạn quên mối buộc.* Hãy coi $A$ và $E_\mathrm{a}$ là hai số độc lập, và độ không đảm bảo đo tính ra là 0,61, tức là thừa số 1,8. Vẫn những dữ liệu ấy, mà nghi ngờ nhiều gấp chín lần, từ chỗ không có gì.

*Câu trả lời của năm 1921.* Các tác giả có một giá trị ở 0 °C, cho $\ce{N2O5}$ rắn: $\qty{7.9e-7}{s^{-1}}$. Nó nằm trên đường thẳng 5 phần trăm, ở hẳn bên trong dải.
:::

Điều này có chứng tỏ chất rắn phản ứng giống như chất khí không? Không. Nó nói rằng năm điểm trong chất khí không phân biệt được hai thứ ấy. Một dải là một công cụ hay, vì nó cũng cho bạn biết khi nào bạn *không* được phép ngạc nhiên.

::: figure fig:war-forecast {fig=p4-05-forecast-inside-outside width=1}
Các hằng số đo được chia cho đường thẳng, cùng với dải của nó. Ở 0 °C là giá trị của chất rắn, vòng tròn rỗng. Mép bên phải cho thấy cũng dải ấy sẽ nói gì cho 100 °C.
:::

Ở bên ngoài các điểm, dải rộng dần ra, và @eq:war-band nói rộng ra bao nhiêu. Nó không nói được cho bạn về mối nguy thứ hai: chính đường thẳng có thể không còn là đường thẳng nữa. Dải được tính như thể định luật đúng ở khắp nơi. Ở 0 °C chúng ta ở ngoài 25 độ, và có một giá trị khớp. Ở 150 °C, cũng công thức ấy nói 10 phần trăm. Bạn có dám đánh cược vào nó không? Ở đó, những cách phản ứng khác có thể chiếm chỗ, và không điểm nào giữa 25 và 65 °C báo trước được cho bạn. Độ không đảm bảo đo từ một phép khớp là một lời hứa có điều kiện: *nếu định luật vẫn tiếp tục*.

::: check chk:slope-and-factor-are-tied
1. Các điểm của bạn nằm giữa 20 và 40 °C. Đường thẳng của bạn chắc chắn nhất ở khoảng nhiệt độ nào?
2. Một bài báo cho $E_\mathrm{a} = 87{,}4 \pm 0{,}9$ kJ/mol và $A = 1{,}3 \times 10^{11}\ \mathrm{s}^{-1}$, với các điểm quanh 300 K. $A$ không chắc chắn theo thừa số khoảng bao nhiêu?
3. Hai bài báo khác nhau 10 lần ở $A$, cho cùng một phản ứng ở gần 320 K. Độ dốc của họ có thể khác nhau bao nhiêu, nếu cả hai đều có hằng số tốt?
4. Thừa số trong @fig:war-check-digits nên viết như thế nào?
:::

::: figure fig:war-check-digits {fig=p4-05-check-digits-of-a width=1}
Cho câu hỏi kiểm tra số 4. Bốn cách in cùng một phép khớp.
:::

Vậy độ dốc là một con số có độ không đảm bảo đo. Nhưng nó là con số *của cái gì*? Người ta nói "độ cao của ngọn đồi". Chúng ta hãy xem.
