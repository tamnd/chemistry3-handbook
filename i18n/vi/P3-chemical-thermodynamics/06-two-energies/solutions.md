---
title: Đáp án
source: content/P3-chemical-thermodynamics/06-two-energies/solutions.md
source_hash: 4843461b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gib-room
1. Khí màu nâu, nước đá và carbon, vì $\Delta G$ của chúng là −4,8; −0,5 và −394,4 kJ. Nước lỏng thì không thành hơi ở 1 bar tại 25 °C: $+8{,}6$ kJ. Trong ba biến đổi tự xảy ra, chỉ nước đá thu nhiệt, nên chỉ ở đó căn phòng mất entropy.
2. Thể tích được giữ, nên $A$ giảm.
3. Không. Đường của $\Delta G$ đi lên theo nhiệt độ. Nếu chỉ kể đến chiều của biến đổi thì làm lạnh mới giúp.
4. $\Delta G$ không phải là nhiệt. Chiếc túi thậm chí đã thu 25,7 kJ. Con số −6,72 kJ cho biết entropy của chiếc túi và căn phòng tăng bao nhiêu, nhân với $-T$.
:::

::: answer chk:gib-work
1. 180 kJ thì được, vì nó nhỏ hơn 200 kJ. 210 kJ thì không.
2. Chậm hết mức: $230 - 200 = 30$ kJ. Không sinh công nào: cả 230 kJ.
3. Không cho được công nào. Nó đang đứng yên.
4. Một cái pin không có hai nguồn nhiệt. Nó làm việc ở một nhiệt độ, và giới hạn của nó là $-\Delta G$.
:::

::: answer chk:gib-tangents
1. Độ dốc khoảng 400 K, và chân ở khoảng 6,4 kJ.
2. Bình ở Q, vì ở đó đường cong dốc hơn.
3. $A$ giảm. Khi đến đích, nó có giá trị thấp nhất, và không còn gì thay đổi nữa.
4. Không. Một thể tích luôn lớn hơn không.
:::

::: answer chk:gib-ruler
1. Câu A: một cái thước và một cái nhiệt kế, ở áp suất không đổi. Câu B: một cái áp kế và một cái nhiệt kế gắn vào bình cứng. Câu C: một cái thước và một cái nhiệt kế, với quả nặng không đổi. Ở đây không ai cần đến vôn kế.
2. Entropy giảm. Chất khí nở ra khi ấm lên, nên $(\partial V/\partial T)_p$ lớn hơn không và $(\partial S/\partial p)_T$ nhỏ hơn không.
3. Gần như không làm gì cả. Ở đó độ dốc bằng không.
4. Lạnh đi. Khi bị kéo nhanh thì nó ấm lên, và đường về đổi dấu.
:::

::: answer chk:gib-moves
1. Đường 3 đi xuống dốc nhất, vậy đó là chất khí. Chất lỏng bền giữa hai chỗ cắt nhau, từ 180 K đến 240 K.
2. Một nghìn là mười nhân mười nhân mười, nên $3\times5{,}71 = 17{,}1$ kJ.
3. Theo áp suất, $G$ tăng nhanh bằng thể tích. Than chì có thể tích lớn hơn, nên $G$ của nó lên nhanh hơn và ở rất sâu thì vượt $G$ của kim cương.
4. Độ dốc là $\Delta H$ và nó nhỏ hơn không, nên biến đổi ấy toả nhiệt.
:::

## Những bước đầu tiên

::: answer exr:gib-signs
1 là C, 2 là A, 3 là D, 4 là B. Ba biến đổi đầu xảy ra được ở 25 °C. Ozone không thể tự hình thành ở bất cứ nhiệt độ nào.
:::

::: solution exr:gib-signs
Đường bắt đầu ở $\Delta H$ tại 0 K và có độ dốc $-\Delta S$. Gỉ sắt bắt đầu ở rất thấp dưới không và đi lên: C. Muối bắt đầu ở trên không và đi xuống: A. Hydrogen peroxide bắt đầu ở dưới và đi xuống: D. Ozone bắt đầu ở trên và đi lên: B.

Ở 25 °C, các giá trị là −371,1; −6,7; −116,8 và $+163{,}2$ kJ. Với ozone, $\Delta H$ lớn hơn không và $\Delta S$ nhỏ hơn không, nên $\Delta H - T\,\Delta S$ lớn hơn không ở mọi nhiệt độ. Tia sét hay ngọn đèn sinh công lên oxygen hoặc chiếu ánh sáng vào nó. Đó là một cú đẩy từ bên ngoài, và @eq:gib-both-fall không nói về một biến đổi như thế.
:::

::: answer exr:gib-steam-at-two
$+8{,}55$ kJ ở 25 °C, −1,56 kJ ở 110 °C, bằng không ở 370 K, tức 97 °C. Quần áo khô được vì trong không khí có ít hơi nước hơn 1 bar rất nhiều.
:::

::: solution exr:gib-steam-at-two
$44{,}0 - 298{,}15\times0{,}1189 = +8{,}55$ kJ và $44{,}0 - 383{,}15\times0{,}1189 = -1{,}56$ kJ. Nó bằng không ở $44000/118{,}9 = 370{,}1$ K, tức 97 °C. Giá trị thật 99,6 °C cao hơn một chút, vì từ 25 °C trở lên cả $\Delta H$ và $\Delta S$ đều nhỏ dần, mà ta đã coi chúng là không đổi.

Con số $+8{,}55$ kJ thuộc về hơi nước ở 1 bar. Trong phòng, hơi nước có lẽ chỉ có 0,015 bar. Theo @eq:gib-g-gas, $G$ của một chất khí thấp hơn khi áp suất nhỏ hơn, ở đây là $8{,}314\times298{,}15\times\ln(1/0{,}015) = 10{,}4$ kJ. Vậy $\Delta G$ nhỏ hơn không, và quần áo khô.
:::

::: answer exr:gib-tangent-to-table
250 K, 6,25 kJ, 5,6 J/K, 4,86 kJ; 300 K, 7,5 kJ, 10,1 J/K, 4,46 kJ; 400 K, 10 kJ, 17,3 J/K, 3,07 kJ.
:::

::: solution exr:gib-tangent-to-table
Độ dốc là đoạn đi lên của tiếp tuyến chia cho đoạn nó đi sang phải. Tiếp tuyến nóng nhất đi từ 3,07 kJ ở $S = 0$ lên 10 kJ ở 17,3 J/K, nên độ dốc của nó là $6930/17{,}3 = 400$ K. Hai tiếp tuyến kia cho 300 K và 250 K.

| $T$, K | $U$, kJ | $S$, J/K | $A$, kJ | $U - TS$, kJ |
| ----: | ----: | ----: | ----: | ----: |
| 250 | 6,25 | 5,6 | 4,86 | 4,85 |
| 300 | 7,50 | 10,1 | 4,46 | 4,47 |
| 400 | 10,00 | 17,3 | 3,07 | 3,08 |

Các nguyên tử của khối kim loại lắc ngày càng rộng, và càng ngày càng có nhiều cách chia chuyển động ấy cho nhau.
:::

## Hai ý cùng một lúc

::: answer exr:gib-kilogram
117,6 MJ công và 141,8 MJ nhiệt. Chừng ấy đủ để nâng chiếc xe buýt lên 1,00 km, và lên 0,50 km với một cái pin thật.
:::

::: solution exr:gib-kilogram
$496\times237{,}14 = 117\,600$ kJ và $496\times285{,}83 = 141\,800$ kJ. Nâng 12 t lên độ cao $h$ tốn $12\,000\times9{,}81\times h$ jun, tức 117 700 J cho mỗi mét. Vậy $h = 117{,}6\times10^6/117\,700 = 999$ m. Với một nửa công thì được 500 m. Một kilôgam chất khí đưa mười hai tấn lên núi: vì thế mà người ta chịu khó với hydrogen.
:::

::: answer exr:gib-steel-vessel
−233,4 kJ với nước và −138,4 kJ với carbon monoxide. Ở carbon monoxide, công thuộc mọi loại lớn hơn.
:::

::: solution exr:gib-steel-vessel
$G - A = H - U = pV$. Với chất lỏng và chất rắn ta bỏ qua $pV$, còn với khí lí tưởng nó là $nRT$. Khi $T$ không đổi, hiệu là $\Delta G - \Delta A = \Delta(pV) = \Delta n\,RT$, và $RT = 2{,}479$ kJ/mol.

Nước: $\Delta n = -1{,}5$, nên $\Delta A^\circ = -237{,}1 + 1{,}5\times2{,}479 = -233{,}4$ kJ. Carbon monoxide: $\Delta n = 1 - 0{,}5 = 0{,}5$, nên $\Delta A^\circ = -137{,}2 - 0{,}5\times2{,}479 = -138{,}4$ kJ.

Khi carbon monoxide hình thành, khí nhiều lên và đẩy lùi không khí. Cú đẩy ấy là công, và $\Delta A$ có tính nó. Khi nước hình thành, không khí ép vào và sinh công lên hệ. Vì vậy cái pin có thể cho công điện nhiều hơn 3,7 kJ so với mức mà độ biến thiên của $A$ cho phép đối với công thuộc mọi loại.
:::

::: answer exr:gib-cold-water
$+0{,}0029$ J/K. Bảng có $+0{,}0028$. Ở 100 bar, thể tích nhỏ nhất nằm gần 2 °C.
:::

::: solution exr:gib-cold-water
Các độ dốc là $(18{,}01587 - 18{,}01705)/2 = -0{,}00059$ cm³/K và $(17{,}92845-17{,}92842)/2 = +0{,}000015$ cm³/K. Trung bình là $-0{,}00029$ cm³/K. Vậy $\Delta S = +0{,}00029\times99\times0{,}1 = +0{,}0029$ J/K. Dấu là dương: nước lạnh được thêm entropy dưới áp suất.

Ở thể tích nhỏ nhất, độ dốc bằng không. Ở 100 bar, chỗ ấy nằm gần 2 °C, còn ở 1 bar thì ở 4 °C. Áp suất dời nó về phía nước lạnh hơn. Áp suất phá vỡ cái trật tự rộng rãi đã làm cho nước lạnh nở ra.
:::

::: answer exr:gib-from-enthalpy
$(\partial T/\partial p)_S = (\partial V/\partial S)_p$. Nước ấm lên 0,18 K. Ở 2 °C, nó lạnh đi một chút xíu.
:::

::: solution exr:gib-from-enthalpy
Độ dốc của $H$ là $T$ theo $S$, và $V$ theo $p$. Thứ tự không quan trọng, nên $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. Vế trái: một vật ấm lên bao nhiêu khi bị nén mà không có nhiệt đi qua. Vế phải: nó nở ra bao nhiêu cho mỗi đơn vị entropy nhận được ở áp suất không đổi.

Ở áp suất không đổi, $\mathrm{d}S = C_p\,\mathrm{d}T/T$. Vậy $(\partial V/\partial S)_p = (\partial V/\partial T)_p\,T/C_p$, và đó là công thức cần tìm. Thay số, cho 99 bar:
$$ \Delta T = \frac{\qty{298.15}{}}{\qty{75.3}{}}\times\qty{4.7e-3}{}\times99\times\qty{0.1}{} = \qty{0.18}{K}. $$
Ở 2 °C, độ dốc của thể tích ở 1 bar nhỏ hơn không, nên nước lạnh đi một chút.
:::

::: answer exr:gib-sugar-lamp
53 phút với cái pin hoàn hảo và 13 phút với bắp cơ.
:::

::: solution exr:gib-sugar-lamp
Một gam cho $2883/180 = 16{,}0$ kJ. Bóng đèn 5 W cần 5 J mỗi giây, nên nó sáng được $16\,000/5 = 3200$ s, tức 53 phút. Một phần tư của chừng ấy là 13 phút. Một gam đường chỉ là một phần tư viên đường. Ít ai đoán được là lâu đến thế.
:::

::: answer exr:gib-diamond
1,53 GPa, tức 15 300 bar. Đó là độ sâu khoảng 47 km.
:::

::: solution exr:gib-diamond
$G$ tăng $V\,\Delta p$. Than chì lên nhanh hơn, hơn $5{,}312 - 3{,}417 = 1{,}895$ cm³ cho một mol. Nó phải đuổi kịp 2900 J:
$$ \Delta p = \frac{\qty{2900}{J}}{\qty{1.895e-6}{m^3}} = \qty{1.53e9}{Pa}. $$
Đá đè xuống với áp suất $\rho g h$, nên $h = 1{,}53\times10^9/(3300\times9{,}81) = 47$ km. Sâu trong lòng Trái Đất thì nóng. Than chì có entropy lớn hơn, 5,74 so với 2,38 J/K, nên $G$ của nó giảm nhanh hơn theo nhiệt độ. Phải có thêm áp suất để bù lại, và kim cương thật đến từ những độ sâu lớn hơn.
:::

::: answer exr:gib-air-in-the-bottle
Khoảng 1,8 bar khi có không khí, và khoảng 170 bar khi không có.
:::

::: solution exr:gib-air-in-the-bottle
Có không khí: nước chiếm thêm 7,5 mL, nên không khí chỉ còn 12,5 mL. Áp suất của nó là $1\times\dfrac{20}{12{,}5}\times\dfrac{313{,}15}{283{,}15} = 1{,}77$ bar. Ta đã bỏ qua chuyện một ít không khí tan vào nước và một ít hơi nước thoát ra.

Đầy đến tận nắp: $30\times5{,}7 = 171$ bar. Không cái chai nào và không cái nắp nào chịu nổi. Chai sẽ vỡ hoặc nắp sẽ bật ra từ trước đó lâu rồi. Khoảng trống ấy chỉ làm nhà sản xuất mất vài giọt, và nó là cái lò xo của chai.
:::

::: answer exr:gib-pressed-ice
Ở khoảng 136 bar. Lưỡi giày ép với 23 bar và hạ điểm nóng chảy 0,17 K. Ở −5 °C, câu chuyện ấy sai.
:::

::: solution exr:gib-pressed-ice
Nước đá lên nhanh hơn, hơn $19{,}65 - 18{,}02 = 1{,}63$ cm³ cho một mol, nên nó cần thêm $22{,}0/(1{,}63\times10^{-6}) = 1{,}35\times10^7$ Pa, tức 135 bar, ngoài bar đầu tiên. Vậy 1 K phải trả bằng 135 bar.

Lưỡi giày: $700/(3\times10^{-4}) = 2{,}3\times10^6$ Pa, tức 23 bar. Chừng ấy cho $23/135 = 0{,}17$ K. Ở −5 °C phải có khoảng 670 bar mới làm tan được nước đá, gấp 29 lần. Những ngày như thế người ta vẫn trượt băng, vậy áp suất không phải là lí do.
:::

## Cho một buổi tối dài

::: hint exr:gib-cell-or-engine
Viết công của động cơ là $285{,}8\,(1 - 298{,}15/T)$. Ở câu 2, cho nó bằng $-\Delta G$ và thay $\Delta G = \Delta H - T_0\,\Delta S$ vào.
:::

::: answer exr:gib-cell-or-engine
1. Cái pin cho 237,1 kJ và động cơ cho 229,0 kJ.
2. Ở 1750 K. Đó là $\Delta H/\Delta S$, nhiệt độ mà ở đó $\Delta G$ của phản ứng bằng không.
3. Chỉ khi ngọn lửa nóng hơn 1750 K. Nhưng ở đó, với các giá trị không đổi này, nước lại tan rã, vì phản ứng chạy theo chiều ngược lại. Vậy ngọn lửa không thể thắng.
:::

::: hint exr:gib-two-heat-capacities
Viết $S$ như một hàm của $T$ và $V$, rồi để chính $V$ phụ thuộc vào $T$ khi $p$ không đổi. Khi ấy $(\partial S/\partial T)_p = (\partial S/\partial T)_V + (\partial S/\partial V)_T(\partial V/\partial T)_p$. Thay $(\partial S/\partial V)_T$ bằng @eq:gib-maxwell-a, và dùng $(\partial p/\partial T)_V = \alpha_V/\kappa_T$.
:::

::: answer exr:gib-two-heat-capacities
Một khí lí tưởng có $\alpha_V = 1/T$ và $\kappa_T = 1/p$, nên hiệu là $pV/T = nR$. Với nước, nó là $298{,}15\times18{,}07\times10^{-6}\times(2{,}57\times10^{-4})^2/(4{,}53\times10^{-10}) = 0{,}79$ J/K, và bảng cho $75{,}33 - 74{,}54 = 0{,}79$ J/K. Hai nhiệt dung bằng nhau ở 4 °C, nơi $\alpha_V$ bằng không.
:::

::: hint exr:gib-ideal-band
Từ $\mathrm{d}A = -S\,\mathrm{d}T + f\,\mathrm{d}L$ suy ra $(\partial S/\partial L)_T = -(\partial f/\partial T)_L$. Ở câu 3, tích $T(\lambda - 1/\lambda^2)$ giữ nguyên.
:::

::: answer exr:gib-ideal-band
1. Khi chiều dài không đổi, $f$ tỉ lệ với $T$, nên $(\partial f/\partial T)_L = f/T$, và hệ thức cho $-f/T$.
2. $(\partial U/\partial L)_T = T(\partial S/\partial L)_T + f = -f + f = 0$. Khí lí tưởng cũng xử sự như vậy: năng lượng của nó không phụ thuộc vào thể tích.
3. Dấu ngoặc bằng $3 - 1/9 = 2{,}889$ ở 293,15 K và phải bằng $2{,}889\times293{,}15/278{,}15 = 3{,}045$ ở 278,15 K. Giá trị này ứng với $\lambda = 3{,}15$. Dây cao su dài thêm 5 %.
4. Đường cho 7 pound chỉ đi xuống một chút, còn đường cho 42 pound đi xuống nhanh gấp mười. Mô hình đã bỏ qua chuyện cao su cũng nở ra khi ấm lên như mọi chất rắn. Với lực kéo nhỏ, sự nở này thắng.
:::

::: hint exr:gib-heat-from-pressures
$\Delta G^\circ/T = R\ln(\qty{1}{bar}/p)$. Ở câu cuối, nhiệt của một phản ứng thay đổi theo nhiệt độ một lượng bằng hiệu của các nhiệt dung. Hai độ dốc thuộc về điểm giữa của mỗi chặng, khoảng 12 °C và 88 °C.
:::

::: answer exr:gib-heat-from-pressures
42,4; 28,7; 17,4; 7,9 và −0,1 J/K. Các độ dốc là 44,6 kJ/mol từ 0 đến 25 °C và 41,7 kJ/mol từ 75 đến 100 °C. Nhiệt giảm 2,85 kJ trên 75 K, tức 38 J/(mol K). Các nhiệt dung cho $75 - 36 = 39$.
:::

::: hint exr:gib-baker
Tiền lãi là $Pn - K(n)$. Độ cao của một tiếp tuyến tại $n = 0$ là $K(n) - Pn$.
:::

::: answer exr:gib-baker
1. Các tiếp tuyến chạm ở 80, 100 và 120 ổ, và chân của chúng ở $+8$; −10 và −32 đồng xu.
2. Nướng thêm một ổ thì lãi còn tăng, chừng nào ổ bánh ấy tốn ít hơn $P$. Vậy lãi lớn nhất ở chỗ độ dốc bằng $P$. Cái chân là tiền lãi đổi dấu: lỗ 8, lãi 10 và lãi 32 đồng xu.
3. Dưới 0,894 đồng xu, khi cái chân ở đúng mức không.
4. $K$ đóng vai $U$, số ổ bánh $n$ đóng vai $S$, giá $P$ đóng vai $T$, và cái chân đóng vai $A$. Độ dốc của khoản lãi lớn nhất theo giá là số ổ bánh, cũng như $-S$ là độ dốc của $A$ theo $T$.
:::

::: hint exr:gib-claim
Tính $\Delta G^\circ/\Delta H^\circ$ cho mỗi nhiên liệu. Các con số nằm ở @ex:gib-hydrogen, @ex:gib-methane và @sec:gib-heat-is-no-limit.
:::

::: answer exr:gib-claim
1. Không đúng được với hydrogen (nhiều nhất 83 %) và với methane (92 %). Với carbon thành carbon monoxide thì giới hạn là 124 %, nên định luật thứ hai cho phép. Lí do mà người bạn đưa ra là sai.
2. Từ căn phòng, dưới dạng nhiệt: $0{,}2\times110{,}5 = 22{,}1$ kJ cho một mol carbon. Sờ vào cái pin sẽ thấy lạnh.
3. Không. Nó cho $1{,}2\times110{,}5 = 132{,}6$ kJ, trong khi một mol carbon đi hết cả đường có thể cho 394,4 kJ. Phần còn lại vẫn nằm trong carbon monoxide, mà khí này thì độc.
4. Phương trình của phản ứng kèm $\Delta G$ của nó, và lượng công cùng lượng nhiên liệu mà họ đo được trong cùng một lúc.
:::
