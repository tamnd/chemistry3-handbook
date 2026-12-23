---
title: Bài tập
source: content/F1-mathematics-for-chemists/06-many-variables/exercises.md
source_hash: b6e31093
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần bút chì, thước kẻ và một máy tính bỏ túi có $\ln$. Trước khi lấy một độ dốc, hãy nói cái gì được giữ, và viết nó thành một chữ cái nhỏ. Thiếu chữ ấy, con số chẳng có giá trị gì. Một sao là bước đầu. Hai sao cần hai ý. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải.

## Những bước đầu

::: exercise exr:var-two-slopes {level=1 kind=computation}
Một mol khí lí tưởng ở 298 K và 2,0 bar. Hãy viết $V$ thành công thức theo $T$ và $p$. $V$ lớn bao nhiêu? Tìm độ dốc của $V$ theo $T$ và độ dốc của $V$ theo $p$, mỗi độ dốc kèm chữ cái nhỏ, đơn vị và dấu của nó.
:::

::: exercise exr:var-nine-numbers {level=1 kind=data}
@fig:var-prob-nine-numbers có chín tốc độ của một phản ứng. Tại 30 °C và 0,20 mol/L, hãy ước lượng độ dốc của tốc độ theo nhiệt độ, và độ dốc của nó theo nồng độ. Hãy dùng các ô ở hai bên. Trong mỗi trường hợp, cái gì được giữ?

Sau đó hãy nhìn bốn ô ở góc. Từ 20 °C đến 40 °C, độ dốc theo nồng độ thay đổi bao nhiêu?
:::

::: figure fig:var-prob-nine-numbers {fig=f1-06-prob-nine-numbers width=0.65}
Cho @exr:var-nine-numbers. Tốc độ theo hai đầu vào. Các con số là tự đặt ra.
:::

::: exercise exr:var-open-pot {level=1 kind=context}
Mỗi vật chứa giữ cái gì, và độ dốc nào cho bạn biết điều sẽ xảy ra?

1. Nồi canh ấm lên khi không đậy nắp. Bạn hỏi canh nở ra bao nhiêu.
2. Một bình xịt nằm ngoài nắng. Bạn hỏi áp suất trong bình thay đổi thế nào.
3. Một quả bóng bay được mang từ ngoài phố lạnh vào phòng ấm. Bạn hỏi nó to ra bao nhiêu.
4. Bạn lấy ngón tay bịt đầu một ống tiêm, giữ ống dưới nước trong một cái xô lớn, rồi đẩy từ từ. Bạn hỏi thể tích nhỏ đi thế nào.
:::

::: exercise exr:var-three-ways-down {level=1 kind=data}
Một chất khí bắt đầu ở 2,5 bar và 10 L, rồi nở đến 20 L theo một trong ba đường, như trong @fig:var-prob-three-ways. Trên đường nào nhiệt độ được giữ không đổi? Hãy thử bằng vài giá trị đọc từ đồ thị. Trên hai đường kia, nhiệt độ thay đổi thế nào?
:::

::: figure fig:var-prob-three-ways {fig=f1-06-prob-three-ways width=0.8}
Cho @exr:var-three-ways-down và @exr:var-order-of-works. Ba đường của cùng một chất khí.
:::

::: exercise exr:var-linear-rule {level=1 kind=computation}
Một mol khí lí tưởng ở 298,15 K và 1,000 bar, tức là chiếm 24,79 L. Khí nóng thêm 5 K, và áp suất tăng lên 1,020 bar. Hãy ước lượng độ biến thiên của thể tích từ hai độ dốc. Sau đó tính nó từ phương trình khí. Giá trị ước lượng lệch bao nhiêu?
:::

::: exercise exr:var-equal-volume {level=1 kind=data views=true}
Trong @fig:var-contour-map, hai tay điều khiển là $T$ và $V$. Bây giờ hãy lấy $T$ và $p$. Trên giấy kẻ ô của @fig:var-prob-empty-map, hãy vẽ những đường có thể tích bằng nhau của một mol khí đi qua các điểm 1, 2, 3 và 4. Độ dốc của một đường như thế tên là gì?

Sau đó hãy rời bản đồ và nhìn vào chất khí. Với mỗi điểm trong bốn điểm, hãy vẽ một xi lanh có pit-tông với độ cao đúng. Ở hai điểm nào các nguyên tử cách nhau như nhau, và ở hai điểm nào chúng bay nhanh như nhau?
:::

::: figure fig:var-prob-empty-map {fig=f1-06-prob-empty-map width=0.8}
Cho @exr:var-equal-volume. Bốn trạng thái của một mol khí.
:::

::: exercise exr:var-full-of-propane {level=1 kind=context}
Trong bình gas của bếp nướng có propane lỏng, và phía trên nó là khí propane. Giả sử có người đã đổ đầy chất lỏng đến tận miệng một bình, rồi đóng kín ở 25 °C và 10 bar. Đây là các khối lượng riêng của chất lỏng [@nistfluid2026]:

| | 24 °C | 25 °C | 26 °C |
| --- | --- | --- | --- |
| ở 10 bar | 494,145 kg/m³ | 492,514 kg/m³ | 490,867 kg/m³ |
| ở 12 bar | | 493,138 kg/m³ | |

Hãy tìm $\alpha_V$ và $\kappa_T$. Như vậy là bao nhiêu bar cho mỗi kelvin? Áp suất sẽ là bao nhiêu sau một buổi sáng ấm, khi nhiệt độ đã tăng 15 K? Vì sao không bao giờ người ta nạp đầy bình?
:::

## Hai ý cùng lúc

::: exercise exr:var-exact-three {level=2 kind=computation}
Hãy thử ba bước nhỏ sau. Với mỗi bước đạt phép thử, hãy tìm hàm.

1. $2xy\,\mathrm{d}x + x^2\,\mathrm{d}y$
2. $xy\,\mathrm{d}x + x^2\,\mathrm{d}y$
3. $\dfrac{1}{p}\,\mathrm{d}T - \dfrac{T}{p^2}\,\mathrm{d}p$

Bây giờ hãy chia bước thứ hai cho $x$ rồi thử lại. Phép chia đã làm được gì? Trong phòng thí nghiệm, bạn đã biết gì về hàm thứ ba?
:::

::: exercise exr:var-order-of-works {level=2 kind=data}
Hãy trở lại @fig:var-prob-three-ways. Xếp thứ tự ba công mà không dùng con số nào. Sau đó ước lượng từng công bằng bốn dải có đỉnh nghiêng.

Một cỗ máy đưa khí đi theo đường C và về theo đường B. Mỗi vòng nó cho bao nhiêu công? Còn ai so sánh B với A thì không được quên điều gì?
:::

::: exercise exr:var-cyclic-check {level=2 kind=derivation}
Hãy tính ba độ dốc của @eq:var-cyclic từ $p = nRT/V$ rồi nhân chúng với nhau. Bạn có được −1 không?

Bây giờ hãy lấy một chất khí mà các nguyên tử cần một ít chỗ cho chính chúng. Phương trình của nó là $p = nRT/(V - nb)$ với một hằng số $b$. Hãy làm lại. Kết quả có buộc phải như cũ không?
:::

::: exercise exr:var-upside-down {level=2 kind=context}
"Một mol khí lí tưởng ở 300 K và 20 L nở thêm 67 mL cho mỗi kelvin. Vậy phải thêm 15 K để thể tích tăng một lít. Bây giờ mình cho khí tràn sang một bình trống, trong một cái hộp không cho nhiệt đi qua, và thể tích tăng một lít. Vậy khí nóng thêm 15 K." Con số nào cũng đúng. Lỗi nằm ở đâu? Thật ra chất khí làm gì? Hãy viết cả hai độ dốc với chữ cái nhỏ của chúng.
:::

::: exercise exr:var-one-percent {level=2 kind=estimation}
@fig:var-prob-one-percent cho thấy viên gạch phẳng nhìn từ bên cạnh, với nhiệt độ được giữ ở 300 K. Từ 20 L, pit-tông được đi bao xa nếu độ biến thiên của áp suất trên viên gạch phải đúng trong vòng một phần trăm? Hãy đoán trước. Sau đó hãy tìm một quy tắc cho mọi bước, từ công thức của cả hai đường.
:::

::: figure fig:var-prob-one-percent {fig=f1-06-prob-one-percent width=0.8}
Cho @exr:var-one-percent. Áp suất của một mol khí ở 300 K, và đường thẳng tiếp xúc với nó tại 20 L.
:::

::: exercise exr:var-calibration-line {level=2 kind=computation}
Bốn dung dịch có 0, 1, 2 và 3 mmol/L cho các độ hấp thụ 0,02; 0,21; 0,39 và 0,62. Các con số là tự đặt ra. Hãy tìm đường thẳng tốt nhất từ hai điều kiện của @eq:var-normal.

Một đồng nghiệp nói rằng không có chất thì không có độ hấp thụ, nên đường thẳng phải đi qua số không. Anh ấy còn lại điều kiện nào trong hai điều kiện, và anh ấy được độ dốc nào? Tổng các bình phương của ai nhỏ hơn? Bạn có biết điều ấy trước khi có các con số không?
:::

::: exercise exr:var-gas-thermometer {level=2 kind=context}
Một bầu thuỷ tinh kín chứa một ít khí có thể dùng làm nhiệt kế, như trong @fig:var-prob-thermometer. Ở nơi nước đá, nước và hơi nước cùng tồn tại, tại 273,16 K, áp kế của nó chỉ 1000,0 mbar. Trong nước sôi nó chỉ 1366 mbar. Nhiệt kế này dùng độ dốc nào? Độ dốc ấy lớn bao nhiêu, và nước nóng bao nhiêu?

Thuỷ tinh nóng thì to ra một chút. Nhiệt độ tính được sai bao nhiêu kelvin nếu bầu đã to ra một phần nghìn? Sai về phía nào?
:::

::: figure fig:var-prob-thermometer {fig=f1-06-prob-thermometer width=1}
Cho @exr:var-gas-thermometer. Cùng một bầu khí trong hai bể.
:::

## Những bài dài hơn

::: exercise exr:var-van-der-waals {level=3 kind=derivation}
Tập P3 sẽ chỉ ra rằng với một mol của *bất kì* chất tinh khiết nào,
$$ C_p - C_V = T\left(\frac{\partial p}{\partial T}\right)_V \left(\frac{\partial V}{\partial T}\right)_p. $$

1. Hãy thử công thức này với khí lí tưởng.
2. Dùng @eq:var-third-slope để viết vế phải chỉ với các độ dốc của $p$.
3. Một mol của một chất khí mà các nguyên tử chiếm chỗ và hút nhau tuân theo phương trình van der Waals $p = RT/(V - b) - a/V^2$. Hãy chứng tỏ rằng khi đó
$$ C_p - C_V = \frac{R}{1 - \dfrac{2a(V - b)^2}{RTV^3}}. $$
4. Với argon, điểm mà ở đó chất lỏng và chất khí trở thành một, 150,69 K và 48,63 bar [@nistfluid2026], cho $a$ = 1,36 L² bar/mol² và $b$ = 0,032 L/mol. Hãy tính hiệu ấy ở 298 K và 24,8 L. Trong @sec:var-two-capacities, các bảng cho 8,35 J/(K mol).
5. Hãy chứng tỏ rằng vế phải của công thức đầu tiên là $TV\alpha_V^2/\kappa_T$. Tính nó cho một mol nước ở 25 °C, 18,07 mL, với các con số của @fig:var-water-tables. Các bảng cho 74,54 và 75,33 J/(K mol).
:::

::: exercise exr:var-entropy-factor {level=3 kind=derivation}
Khi pit-tông chuyển động chậm, một lượng nhiệt nhỏ mà khí lí tưởng nhận vào là $C_V\,\mathrm{d}T + \dfrac{nRT}{V}\,\mathrm{d}V$.

1. Dùng phép thử để chứng tỏ rằng không có hàm nào của $T$ và $V$ mà lượng này là độ biến thiên của nó.
2. Hãy chia lượng ấy cho $T$, rồi thử lại. Tìm hàm.
3. Lấy các đường A và B của @fig:var-two-paths, cho một mol của một chất khí như argon. Trên cả hai đường, hãy tính nhiệt, rồi tính tổng của mọi lượng nhiệt chia cho nhiệt độ.
4. Với một vòng trọn vẹn, bạn được gì cho nhiệt, và được gì cho nhiệt chia cho nhiệt độ?
:::

::: exercise exr:var-how-much-air {level=3 kind=estimation}
Một chai thép một lít được đổ nước, chừa lại một bọt không khí, ở 25 °C và 1,00 bar, rồi đóng kín. Nó có thể nóng lên đến 55 °C. Bọt khí phải lớn bao nhiêu để áp suất vẫn dưới 2,0 bar? Khối lượng riêng của nước là 997,05 kg/m³ ở 25 °C và 985,69 kg/m³ ở 55 °C [@nistfluid2026]. Điều gì xảy ra với một bọt khí 11 mL, và với một bọt 50 mL? Hãy bỏ qua hơi nước và phần không khí tan vào nước, rồi nói xem vì thế bọt khí của bạn quá nhỏ hay quá lớn.
:::

::: exercise exr:var-flat-points-of-a-reaction {level=3 kind=derivation views=true}
Mặt của @fig:var-saddle có công thức $f = (x^2 - 1)^2 + 1{,}6\,y^2$. @fig:var-prob-map-of-pass là bản đồ của nó.

1. Tìm mọi điểm mà ở đó cả hai độ dốc bằng không.
2. Dùng @thm:var-bowl-or-pass cho từng điểm.
3. Từ một chỗ trũng, phải leo cao bao nhiêu để sang chỗ trũng kia, và vì sao không ai cần đi qua một chỗ cao hơn?
4. Hãy coi mặt này là năng lượng của ba nguyên tử, A + BC → AB + C. Số $x$ cho biết B đã đi từ C sang A được bao xa, còn $y$ là một chuyển động không tham gia vào phản ứng. Hãy vẽ ba nguyên tử ở từng điểm bạn đã tìm.
5. Hai đường có năng lượng bằng nhau cắt nhau ở đèo. Chúng đi theo những hướng nào? Vì sao trên một sườn dốc, không đường có cùng độ cao nào có thể cắt một đường khác?
:::

::: figure fig:var-prob-map-of-pass {fig=f1-06-prob-map-of-pass width=0.8}
Cho @exr:var-flat-points-of-a-reaction. Những đường có cùng độ cao, tại 0,1; 0,3; 0,6; 1,0 và 1,4.
:::
