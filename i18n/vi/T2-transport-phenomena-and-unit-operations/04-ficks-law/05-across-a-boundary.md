---
title: Qua mặt phân cách
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/05-across-a-boundary.md
source_hash: 0197602d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bọt khí nổi lên trong bể cá, và oxygen đi từ không khí vào nước. Từ đầu đến giờ, hơi nước của chúng ta đi từ phía này sang phía kia mà vẫn ở trong một chất khí. Oxygen thì phải sang nhà khác. Ở chỗ cửa ra vào, đường phân bố của nó trông thế nào?

## Cân bằng mà không bằng nhau {#sec:mfx-jump}

Hãy lấy một cái chai đậy kín có nước và không khí ở 25 °C, rồi chờ vài ngày. Mọi thứ đã đứng yên. Bây giờ hãy đếm oxygen trong một lít không khí và trong một lít nước. Trong không khí nhiều gấp ba mươi lần. Vậy hai nồng độ rất xa nhau, mà vẫn không có gì đi từ bên này sang bên kia.

Vậy cái gì bằng nhau? Bạn đã biết từ Tập P3: [[chemical-potential|thế hoá học]]. Nước giữ phân tử oxygen rất kém. Vì thế, một ít phân tử trong nước cũng sẵn sàng rời đi như số phân tử gấp ba mươi lần ở trong không khí. Khi đã cân bằng, bao nhiêu phân tử vào thì bấy nhiêu phân tử ra.

::: figure fig:mfx-jump-at-the-boundary {fig=t2-04-jump-at-the-boundary width=1}
Bốn chất khí trong không khí và trong nước ở 25 °C, khi đã cân bằng. Nồng độ trong không khí của mỗi chất được đặt bằng 1. Trong nước, nồng độ thấp hơn hoặc cao hơn, và mỗi chất có bước nhảy riêng. Thang chia theo bước gấp mười.
:::

::: figure fig:mfx-no-jump-in-potential {fig=t2-04-no-jump-in-potential width=1}
Oxygen trên đường từ không khí vào nước, vẽ hai lần. Nồng độ có bước nhảy ở mặt phân cách. Thế hoá học thì không: nó giảm suốt quãng đường và không có bậc nào.
:::

Trong chương này, tỉ số của hai nồng độ khi đã cân bằng có một cái tên. *Tỉ số hoà tan* là $s = c_\mathrm{water}/c_\mathrm{air}$. Đó là định luật Henry (@law:mix-henry) mặc áo khác, và nó không có đơn vị.

| Chất khí ở 25 °C | $s$ | Nói bằng lời |
| ------------ | ---: | --- |
| oxygen | 0,032 | trong nước ít hơn ba mươi lần |
| carbon dioxide | 0,84 | hai bên gần như nhau |
| ammonia | 1460 | gần như tất cả ở trong nước |

Các con số lấy từ những hằng số Henry đã đo [@sander2023]. Với ammonia và carbon dioxide, chúng chỉ đếm những phân tử tan, không đếm những gì các phân tử ấy tạo ra với nước.

Khi có thứ đang đi qua, cả khối không khí và cả khối nước không cân bằng với nhau. Nhưng ngay ở mặt phân cách thì có.

::: definition def:mfx-interface-equilibrium (Cân bằng tại mặt phân cách) {lean="none: một định nghĩa"}
Hai pha chạm nhau, và một chất đi từ pha này sang pha kia. Ta nói có **cân bằng tại mặt phân cách** nếu hai lớp mỏng chạm nhau đã cân bằng với nhau, dù phần còn lại thì chưa. Ở đó, thế hoá học của chất ấy như nhau ở cả hai phía. *Nồng độ nhảy theo hệ số $s$, còn thế hoá học thì không nhảy.*
:::

Vì sao chúng ta được phép nói thế? Hãy nghĩ đến chiếc đồng hồ. Hai lớp ở mặt phân cách không cách nhau chút nào, nên chúng không cần thời gian. Phân tử qua bề mặt với số lượng khổng lồ theo cả hai chiều, và mật độ dòng toàn phần là hiệu rất nhỏ của hai dòng ấy. Đây là một mô hình tốt cho bề mặt sạch. Một lớp dầu mỡ hay một lớp xà phòng trên mặt nước có thể làm nó không còn đúng.

## Hai màng xếp thành hàng {#sec:mfx-two-films}

Ở mỗi phía của mặt phân cách có một lớp mỏng mà không cách khuấy nào chạm tới: một màng không khí đứng yên và một màng nước đứng yên (@fig:mfx-two-films). Bề dày của chúng là $\delta_\mathrm{g}$ và $\delta_\mathrm{w}$, các hệ số là $D_\mathrm{g}$ và $D_\mathrm{w}$. Ra khỏi hai màng thì mọi thứ đã trộn đều, với $c_\mathrm{g}$ trong không khí và $c_\mathrm{w}$ trong nước.

::: figure fig:mfx-two-films {fig=t2-04-two-films width=1}
Hai màng đứng yên và một mặt phân cách. Cùng một mật độ dòng đi qua cả hai. Trong mỗi màng, đường phân bố thẳng, và ở mặt phân cách nồng độ có bước nhảy. Vẽ cho một chất khí có $s$ = 2.
:::

::: theorem thm:mfx-two-films (Hai màng) {lean="none: một cân bằng trên mô hình có hai màng, không phải một mệnh đề thuần tuý toán học"}
Một chất khí đi qua một màng không khí rồi qua một màng nước, có cân bằng tại mặt phân cách và không có phản ứng. Ở trạng thái dừng, mật độ dòng là
$$ J = \frac{c_\mathrm{g} - c_\mathrm{w}/s}{\dfrac{\delta_\mathrm{g}}{D_\mathrm{g}} + \dfrac{\delta_\mathrm{w}}{s\,D_\mathrm{w}}} . $$ {#eq:mfx-two-films}
:::

::: derivation der:mfx-two-films (Hai trở lực và một bước nhảy) {for=thm:mfx-two-films lean="none: các bước là những cân bằng của một mô hình"}
1. Gọi nồng độ ở mặt phân cách là $c_\mathrm{g}'$ trong không khí và $c_\mathrm{w}'$ trong nước. Không có gì ở lại mặt phân cách, nên mật độ dòng trong hai màng như nhau:
$$ J = \frac{D_\mathrm{g}}{\delta_\mathrm{g}}(c_\mathrm{g} - c_\mathrm{g}') = \frac{D_\mathrm{w}}{\delta_\mathrm{w}}(c_\mathrm{w}' - c_\mathrm{w}) . $$
2. Hai lớp chạm nhau đã cân bằng: $c_\mathrm{w}' = s\,c_\mathrm{g}'$.
3. Đọc mỗi màng như một độ chênh:
$$ c_\mathrm{g} - c_\mathrm{g}' = J\,\frac{\delta_\mathrm{g}}{D_\mathrm{g}} , \qquad c_\mathrm{g}' - \frac{c_\mathrm{w}}{s} = J\,\frac{\delta_\mathrm{w}}{s\,D_\mathrm{w}} . $$
Ở đẳng thức thứ hai, chúng ta đã chia cho $s$. Phép chia ấy đổi nước thành "nồng độ mà không khí sẽ có, nếu nó cân bằng với nước này".
4. Cộng hai dòng lại. Nồng độ ở mặt phân cách biến mất.
:::

Đây là bức tường hai lớp ở @sec:cdc-series, có thêm một điều mới. Bạn không được lấy $c_\mathrm{g}$ trừ $c_\mathrm{w}$. Chúng không cùng một loại tiền. Trước hết hãy đổi tiền, theo tỉ giá $s$, rồi mới trừ.

## Phía nào giữ lại? {#sec:mfx-who-holds-back}

Hai trở lực có thể cách nhau rất xa. Hãy lấy 1 mm không khí đứng yên và 0,1 mm nước đứng yên. Đây là số tròn của chúng tôi cho một mặt nước yên tĩnh.

::: example ex:mfx-gas-into-water (Carbon dioxide đi vào ao)
*Câu hỏi.* Trong ao chưa có carbon dioxide, còn không khí có 0,04 phần trăm. Bao nhiêu khí đi vào, và màng nào quyết định? Lấy 25 °C, $D_\mathrm{g} = 1{,}60\times10^{-5}$ và $D_\mathrm{w} = 1{,}92\times10^{-9}$ m²/s [@wikipediadiffusivity2026].

*Màng không khí.* $\delta_\mathrm{g}/D_\mathrm{g} = 10^{-3}/(1{,}60\times10^{-5}) = 63$ s/m.

*Màng nước.* $\delta_\mathrm{w}/(s\,D_\mathrm{w}) = 10^{-4}/(0{,}84\times1{,}92\times10^{-9}) = 62\,000$ s/m.

*Mật độ dòng.* Không khí có $40{,}9\times0{,}0004 = 0{,}0164$ mol/m³. Vậy
$$ J = \frac{\qty{0.0164}{mol/m^3}}{\qty{6.2e4}{s/m}} = \qty{2.6e-7}{mol/(m^2 s)} , $$
tức là một gam carbon dioxide cho mỗi mét vuông trong một ngày.

*Nhìn lại.* Nước giữ lại nhiều gấp một nghìn lần không khí. Gió mà chỉ làm mỏng màng không khí thì chẳng thay đổi được gì. Gió làm nổi sóng thì có ích, vì nó khuấy *nước*. Trong ao thật, chất khí còn phản ứng với nước, và đó là câu chuyện của Tập E2.
:::

::: figure fig:mfx-who-holds-back {fig=t2-04-who-holds-back width=1}
Phần của mỗi màng trong toàn bộ trở lực, cho 1 mm không khí và 0,1 mm nước ở 25 °C. Với oxygen và carbon dioxide thì nước quyết định. Với ammonia thì cả hai đều quan trọng.
:::

Bước nhảy làm nên sự khác nhau (@fig:mfx-who-holds-back). Chất khí mà nước hầu như không nhận, như oxygen, có $s$ nhỏ, và màng nước là một bức tường cao. Với ammonia thì $s$ lớn. Một chút ammonia trong không khí có thể cho nước rất nhiều, nên màng nước không còn là trở ngại. Với những chất khí còn dễ tan hơn thì không khí quyết định.

Còn chính nước, khi nó khô đi? Nó không cần đi xuyên qua nước, vì chỗ nào cũng là nước rồi. Vậy toàn bộ trở lực nằm trong không khí. Đó là lí do gió làm khô quần áo.

*Trước khi khuấy, hãy hỏi phía nào giữ lại.* Hỏi thì không mất tiền. Một cái máy khuấy nhầm phía thì ngày nào cũng tốn tiền.

## Thêm mặt phân cách {#sec:mfx-more-boundary}

Nếu màng đã mỏng hết mức thì còn một cách: thêm bề mặt. Một lít không khí thành một quả cầu duy nhất có bề mặt 0,05 m². Cũng một lít ấy thành những bọt 2 mm thì có $6V/d = 6\times0{,}001/0{,}002 = 3$ m². Vì vậy máy bơm trong bể cá tạo ra thật nhiều bọt nhỏ, và cũng vì vậy các tháp ở Chương 10 chứa đầy những chiếc vòng nhỏ (@fig:mfx-bubble-and-foam).

::: figure fig:mfx-bubble-and-foam {fig=t2-04-bubble-and-foam width=1}
Cùng một lít khí vẽ ba lần: thành một bọt, thành những bọt 2 cm, và thành những bọt 2 mm. Kích thước giảm bao nhiêu lần thì bề mặt tăng bấy nhiêu lần.
:::

Chiếc lá làm việc đó bằng những cái lỗ. Lớp da của nó có sáp và gần như không cho nước qua. Trên đó có các khí khổng, tức là những lỗ khí dài từ 10 đến 80 µm và rộng từ vài µm đến 50 µm, và hai tế bào có thể khép mỗi lỗ lại [@wikipediastoma2026]. Carbon dioxide vào qua các lỗ ấy, và hơi nước đi ra (@fig:mfx-leaf-pores).

::: figure fig:mfx-leaf-pores {fig=t2-04-leaf-pores width=1}
Một khí khổng trên da lá, cắt đôi. Đó là một cái ống ngắn có khí đứng yên, và hai chất khí đi qua nó theo hai chiều ngược nhau. Hình vẽ, không đúng tỉ lệ.
:::

Khí khổng là một cái cốc ngắn của Mục 4.2. Cả hai chất khí đi qua cùng một màng. Với nước thì độ chênh lớn, từ không khí đầy hơi trong lá đến 50 phần trăm ở ngoài: 0,48 mol/m³ ở 20 °C. Với carbon dioxide thì nhiều nhất là 0,017 mol/m³, tức là tất cả những gì không khí có. Với hai hệ số 2,4 và 1,6 × 10⁻⁵ m²/s
$$ \frac{J_\text{nước}}{J_\text{carbon dioxide}} = \frac{\qty{2.4}{}\times\qty{0.48}{}}{\qty{1.6}{}\times\qty{0.017}{}} \approx 40 . $$
Vậy với mỗi phân tử carbon dioxide, chiếc lá phải trả ít nhất bốn mươi phân tử nước. Không cây nào mặc cả được với cái giá ấy. Cây chỉ có thể chọn lúc mở cửa.

::: figure fig:mfx-check-jump {fig=t2-04-check-jump width=1}
Dùng cho câu 1 của phần tự kiểm tra. Một chất khí có $s$ = 3 đi từ không khí vào nước. Nửa hình của nước còn trống.
:::

::: check chk:across-a-boundary
1. Hãy chép lại @fig:mfx-check-jump và vẽ nửa còn thiếu. Đường trong nước bắt đầu ở đâu, và nó dốc về phía nào?
2. Một cái chai đậy kín đã đứng một tuần. Nước trong chai có 0,26 mol/m³ oxygen, và $s$ = 0,032. Nồng độ trong không khí ở trên là bao nhiêu?
3. Một chất khí có $s$ = 100 000. Bạn muốn nó vào nước nhanh hơn. Bạn thổi trên mặt nước, hay bạn khuấy nước?
4. Máy bơm đưa 1 L không khí vào bể thành những bọt 4 mm. Tổng bề mặt của chúng là bao nhiêu?
:::
