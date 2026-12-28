---
title: Một pin được cho ăn
source: content/P7-electrochemistry/13-boxes-of-charge/03-a-cell-that-is-fed.md
source_hash: ef41ac8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên pin mang sẵn chất phản ứng trong hộp. Khi chúng phản ứng hết, công việc chấm dứt. Bây giờ hãy hình dung chiếc hộp có hai lỗ. Qua một lỗ ta đưa hydrogen vào, qua lỗ kia là không khí, và nước đi ra. Pin này không bao giờ cạn, chừng nào còn có người cho nó ăn.

## Khí vào, nước ra {#sec:pwr-gas-in}

::: definition def:pwr-fuel-cell (Pin nhiên liệu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Pin nhiên liệu** là một pin Galvani mà chất phản ứng đi vào từ bên ngoài trong lúc nó làm việc, và sản phẩm rời khỏi nó. Với hydrogen và một bức tường có tính acid, hai điện cực làm
$$ \ce{H2 -> 2H+ + 2e-} \qquad\text{và}\qquad \ce{1/2O2 + 2H+ + 2e- -> H2O}. $$
Hydrogen nhường electron ở anode, và oxygen nhận chúng ở cathode.
:::

Trong đó không có gì cháy. Hydrogen và oxygen không bao giờ gặp nhau ở dạng khí. Hãy nhìn @fig:pwr-inside-a-fuel-cell và đi theo một phân tử hydrogen. Nó len qua một lớp nỉ bằng sợi carbon đến một hạt platinum, và ở đó nó tách ra. Các electron của nó đi theo kim loại và qua động cơ của bạn. Hai ion $\ce{H+}$ của nó đi xuyên bức tường, một tấm polymer mỏng có nước ở trong. Sang phía bên kia, chúng gặp lại electron và một oxygen.

::: figure fig:pwr-inside-a-fuel-cell {fig=p7-13-inside-a-fuel-cell width=1}
Một pin trong chồng pin, cắt mở ra, không đúng tỉ lệ. Khí vào qua các rãnh và toả ra trong lớp nỉ. Việc bước qua xảy ra ở các hạt platinum trên hai mặt của bức tường. Ion đi xuyên bức tường, còn electron phải đi vòng.
:::

Mỗi bộ phận của pin thuộc về một phần mất của mục trước. Platinum có mặt vì bước qua, trước hết vì bước chậm của oxygen. Bức tường mỏng vì việc đi xuyên. Lớp nỉ giữ cho quãng đường của khí ngắn.

Trong hình có một điều mới. Bức tường chỉ cho ion đi qua khi nó ướt, mà nó khô ở góc này và ngập ở góc kia (@fig:pwr-water-in-the-wall). Mỗi $\ce{H+}$ đi xuyên mang theo nước sang phía oxygen, và ở đó lại sinh thêm nước. Nếu quá nhiều nước ở lại, các giọt bịt lớp nỉ, và quãng đường dài ra. Nếu quá ít nước ở lại, bức tường khô, và điện trở của nó leo lên [@wikipediapemfuelcell2026]. Vì thế pin nhiên liệu cần có ai trông nước cho nó, ở mỗi mức tải lại trông một cách. Đó là một lí do có thể có của vòng cung trong @fig:pwr-fit-and-left-over, mà ở đây chúng ta không kiểm tra được.

::: figure fig:pwr-water-in-the-wall {fig=p7-13-water-in-the-wall width=1}
Nước trong bức tường. Mỗi ion đi sang phía oxygen mang nước theo mình, và một phần nước tự đi ngược về. Số phân tử nước quanh một ion chỉ là ví dụ.
:::

## Một điểm, mọi con số {#sec:pwr-one-point}

Hãy lấy một chấm của đường cong: 1,442 A/cm² ở 0,655 V. Pin có diện tích 280 cm², nên dòng điện là 403 A. Bây giờ bạn chỉ cần định luật Faraday và @law:ent-heat-of-a-cell.

::: example ex:pwr-one-point (Lít, gam và oát ở một chấm)
*Hydrogen.* Hai electron cho mỗi phân tử: $403{,}8/(2\times96{\,}485) = 2{,}09\times10^{-3}$ mol mỗi giây. Đó là 4,2 mg.

*Công.* $0{,}655\times403{,}8 = \qty{264}{W}$.

*Nhiệt.* $(1{,}481 - 0{,}655)\times403{,}8 = \qty{333}{W}$, nếu nước đi ra ở thể lỏng.

*Nước.* Số mol bằng số mol hydrogen: $2{,}09\times10^{-3}\times60\times18{,}02 = \qty{2.26}{g}$ mỗi phút.
:::

| Trong một phút | đi vào | đi ra |
| --- | --- | --- |
| hydrogen | 3,1 L | không, nếu khí được đưa vòng lại |
| oxygen | 1,6 L | phần pin không dùng |
| nước | phần các khí mang theo | thêm 2,3 g |
| năng lượng | 35,9 kJ trong hydrogen | 15,9 kJ công và 20,0 kJ nhiệt |

Table: Một pin trong chồng ở 403 A. Thể tích ở 25 °C và 1 bar. Tính từ điện tích.

Hãy nhìn dòng cuối. Pin tốt này sưởi còn giỏi hơn chạy động cơ. Ô tô dùng nó cần một bộ tản nhiệt lớn, còn một ngôi nhà thì dùng được nhiệt ấy.

Mối nguy nằm ở dòng đầu. Hydrogen không có mùi. Trong không khí nó bắt cháy từ 4 đến 75 phần trăm thể tích, tia lửa nhỏ nhất cũng đủ, và ngọn lửa của nó khó thấy [@wikipediahydrogensafety2026]. Trong chỗ kín, một hỗn hợp như thế phát nổ. Vì vậy hydrogen là việc của các nhà máy và phòng thí nghiệm có cảm biến và có không khí lưu thông. Trong cuốn sách này không ai tạo ra nó, thu nó hay châm lửa nó.

## Công suất lớn nhất hay dùng tốt nhất? {#sec:pwr-most-or-best}

Cái thang cho 1,18 V, còn pin cho 0,655 V. Như thế tốt đến đâu? Trước hết bạn phải nói mình so với cái gì.

::: definition def:pwr-efficiency (Hiệu suất của một pin) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Hiệu suất]{.idx} của một pin đang làm việc là công điện của nó chia cho nhiệt mà chính phản ứng ấy sẽ toả ra nếu nó chỉ sinh nhiệt. Với một pin, đó là
$$ \frac{\text{công}}{\text{nhiệt của phản ứng}} = \frac{U}{E_\mathrm{tn}}, $$ {#eq:pwr-efficiency}
với $E_\mathrm{tn} = -\Delta H/zF$ là điện áp mà ở đó pin không toả nhiệt. Với hydrogen và oxygen nó là 1,481 V, khi nước được tính ở thể lỏng.
:::

Với 0,655 V, đó là 44 phần trăm. Nếu ai tính nước ở thể hơi thì dưới vạch phân số là 1,253 V, và vẫn pin ấy có 52 phần trăm. Ở đây chúng ta lấy thể lỏng, và lần nào cũng nói rõ như vậy.

Bây giờ hãy hỏi về công suất. Công suất trên mỗi xentimét vuông là $jU$. Dòng điện lớn hơn làm nó tăng, mà dòng điện lớn hơn cũng kéo $U$ xuống. Bên nào thắng?

::: derivation der:pwr-power-peak (Công suất lớn nhất ở đâu) {lean="none: điểm cao nhất của một parabol"}
*Một nguồn đơn giản.* Lấy một pin có điện áp lúc nghỉ $U_0$ và một điện trở $R$ không đổi. Vậy $U = U_0 - IR$, và dòng điện là $I = (U_0 - U)/R$.

*Công suất của nó.*
$$ P = UI = \frac{U\,(U_0 - U)}{R}. $$ {#eq:pwr-power}

*Đỉnh.* Đây là một parabol theo $U$, bằng không ở $U = 0$ và ở $U = U_0$. Đỉnh của nó nằm chính giữa, ở $U = U_0/2$, và
$$ P_\mathrm{max} = \frac{U_0^2}{4R}. $$

*Cái giá.* Ở đỉnh, một nửa số vôn ở lại bên trong. Pin tự làm nóng mình bằng đúng công suất mà nó đưa cho bạn.
:::

Vậy câu trả lời cho câu hỏi ở phần Dự đoán là B. Hiệu suất đi theo $U$, mà $U$ giảm suốt dọc đường. Ở điểm công suất lớn nhất, nó thấp hơn ở mọi dòng điện nhỏ hơn.

::: example ex:pwr-power (Pin nhiên liệu ở ba mức tải)

| $j$, A/cm² | $U$, V | Công suất, W/cm² | Phần của nhiệt phản ứng |
| --- | --- | --- | --- |
| 0,033 | 0,872 | 0,029 | 0,59 |
| 1,442 | 0,655 | 0,945 | 0,44 |
| 1,80 | 0,617 | 1,11 | 0,42 |

Từ dòng đầu đến dòng cuối, công suất tăng 38 lần, còn phần ấy giảm từ 0,59 xuống 0,42.
:::

::: figure fig:pwr-power-and-efficiency {fig=p7-13-power-and-efficiency width=1}
Công suất và hiệu suất của chính pin ấy. Chấm: từ các điện áp đo được. Đường mảnh sau chấm cuối: hai phép khớp trùng nhau trên các chấm trong khoảng 5 mV, nhưng một phép đặt đỉnh ở 2,2, phép kia ở 5,0 A/cm². Số liệu: [@fensterle2026].
:::

Đỉnh của pin này ở đâu? Chấm cuối chưa tới đó. Phép khớp có cái trần đặt đỉnh ở 2,2 A/cm², phép khớp không có cái trần đặt nó ở 5,0 (@fig:pwr-power-and-efficiency). Cả hai đều đi qua các chấm. Vậy từ số liệu này không ai nói được. Một đường cong đáng tin ở giữa các chấm của nó, và ít đáng tin sau chấm cuối.

Người chủ chọn gì? Hai chồng pin chạy ở nửa dòng điện dùng ít hydrogen hơn một chồng chạy hết tải, và chúng đắt gấp đôi. Đó lại là lựa chọn của @sec:cor-overvoltage, nhìn từ phía kia.

## Vẫn pin ấy, chạy ngược {#sec:pwr-backward}

Hãy đẩy dòng điện theo chiều kia, và pin tách nước. Bây giờ cả ba phần mất chồng lên trên 1,23 V. Tập P2 đã kể chuyện chiếc máy này và hoá đơn của nó, 37 phần trăm cho cả đi lẫn về (@sec:cor-there-and-back). Trong hình của chúng ta, đó là một trục có hai nửa.

::: figure fig:pwr-same-cell-backward {fig=p7-13-same-cell-backward width=1}
Một trục cho dòng điện, hai chiều. Bên phải số không, pin cho; bên trái số không, pin nhận. Chấm: pin nhiên liệu của chương này. Ô vuông: mức của các máy điện phân dùng màng vào năm 2022 [@doe2026]. Đường nét đứt chỉ dẫn mắt. Khoảng hở giữa hai nửa là giá của chuyến đi và về.
:::

Ở khoảng 2 A/cm², một electron trả 1,9 V lúc đi vào và mang ra 0,6 V lúc trở lại. Đó là một phần ba. Ở dòng điện nhỏ hơn, cả hai nửa lại gần 1,2 V, và bạn nhận về nhiều hơn. Chậm thì rẻ, ở cả hai phía.

::: check chk:a-cell-that-is-fed
1. Một pin nhiên liệu làm việc ở 0,65 V và 100 A. Nó cho công suất điện bao nhiêu, và bao nhiêu nhiệt? Trong số nhiệt ấy, bao nhiêu là phần không pin nhiên liệu nào tránh được ở 25 °C?
2. Một người bạn nói: "Ô tô ấy đốt hydrogen, chỉ là không có ngọn lửa." Điều gì đúng, và điều gì sai?
3. Một chồng có 100 pin mắc nối tiếp, và 400 A chạy qua nó. So với một pin, nó cần bao nhiêu hydrogen? Còn gì lớn gấp 100 lần, và gì thì không?
4. Nhà sản xuất nói 60 phần trăm, còn bạn tính ra 51 phần trăm từ cùng một điện áp. Làm sao cả hai cùng đúng?
:::
