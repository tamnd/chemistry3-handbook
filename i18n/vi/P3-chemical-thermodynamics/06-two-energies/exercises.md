---
title: Bài tập
source: content/P3-chemical-thermodynamics/06-two-energies/exercises.md
source_hash: 25a9f53c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần các con số lấy từ hình. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần đáp án. Lấy $R = 8{,}314$ J/(mol K) và 25 °C = 298,15 K. Mọi phép tính đều làm trên giấy: không phải pha, nén hay kéo thứ gì cả.

## Những bước đầu tiên

::: exercise exr:gib-signs {level=1 kind=context}
Bốn biến đổi, mỗi biến đổi ở 1 bar và viết cho một mol của chất đứng đầu:

1. Sắt trong túi nóng thành gỉ: $\Delta H^\circ = -412{,}1$ kJ, $\Delta S^\circ = -137{,}4$ J/K.
2. Muối của túi lạnh tan ra: $+25{,}7$ kJ, $+108{,}7$ J/K.
3. Hydrogen peroxide phân huỷ thành nước và oxygen: $-98{,}1$ kJ, $+62{,}9$ J/K.
4. Oxygen thành ozone: $+142{,}7$ kJ cho một mol ozone, $-68{,}8$ J/K.

Đường nào ở @fig:gib-problem-four-lines thuộc về biến đổi nào? Biến đổi nào xảy ra được ở 25 °C? Biến đổi nào không bao giờ tự xảy ra ở 1 bar, dù ở nhiệt độ nào? Vậy sao sét và đèn vẫn làm ra được ozone?
:::

::: figure fig:gib-problem-four-lines {fig=p3-06-problem-four-lines width=1}
Cho @exr:gib-signs. Bốn đường của $\Delta G^\circ$ theo nhiệt độ, với các chữ của chúng.
:::

::: exercise exr:gib-steam-at-two {level=1 kind=computation}
Một mol nước thành hơi ở 1 bar. Lấy $\Delta H^\circ = 44{,}0$ kJ và $\Delta S^\circ = 118{,}9$ J/K cho mọi nhiệt độ. Tính $\Delta G^\circ$ ở 25 °C và ở 110 °C. Ở nhiệt độ nào thì nó bằng không? Câu trả lời thật là 99,6 °C. Chỗ chênh ấy từ đâu ra? Và vì sao quần áo khô được ở 25 °C?
:::

::: exercise exr:gib-tangent-to-table {level=1 kind=data views=true}
@fig:gib-problem-tangent-to-table vẽ năng lượng $U$ của một khối kim loại nhỏ theo entropy $S$ của nó, với ba tiếp tuyến. Hãy đọc độ dốc và chân của mỗi tiếp tuyến. Lập một bảng có các cột $T$, $U$, $S$ và $A$. Rồi thử lại các số đọc được bằng $A = U - TS$. Nói trong một câu xem các nguyên tử của khối kim loại làm gì trên đường từ điểm đầu đến điểm cuối.
:::

::: figure fig:gib-problem-tangent-to-table {fig=p3-06-problem-tangent-to-table width=1}
Cho @exr:gib-tangent-to-table. Entropy được đếm từ 200 K.
:::

## Hai ý cùng một lúc

::: exercise exr:gib-kilogram {level=2 kind=computation}
Một chiếc xe buýt chở 1,00 kg hydrogen, tức 496 mol. Ở 25 °C, cái pin tốt nhất lấy được bao nhiêu công từ đó, và một ngọn lửa sẽ cho bao nhiêu nhiệt? Một chiếc xe buýt 12 tấn leo núi. Với một kilôgam này, cái pin tốt nhất nâng được nó lên cao bao nhiêu, nếu không có gì khác tốn công? Một cái pin thật trong một chiếc xe thật biến được khoảng một nửa công tốt nhất thành chuyển động. Khi ấy cao bao nhiêu?
:::

::: exercise exr:gib-steel-vessel {level=2 kind=derivation}
Một phản ứng xảy ra ở nhiệt độ không đổi giữa các khí lí tưởng, các chất lỏng và các chất rắn. Lượng khí thay đổi $\Delta n$. Hãy chứng minh rằng $\Delta G - \Delta A = \Delta n\,RT$, nếu bỏ qua thể tích của chất lỏng và chất rắn. Tính $\Delta A^\circ$ cho $\ce{H2 + 1/2 O2 -> H2O(l)}$ với $\Delta G^\circ = -237{,}1$ kJ, và cho $\ce{C + 1/2 O2 -> CO}$ với $\Delta G^\circ = -137{,}2$ kJ. Ở phản ứng nào thì công lớn nhất thuộc mọi loại lớn hơn công lớn nhất không kể công đẩy không khí? Hãy nói bằng lời vì sao.
:::

::: exercise exr:gib-cold-water {level=2 kind=data}
Một mol nước có các thể tích sau. Ở 1 bar: 18,01705 cm³ ở 1 °C và 18,01587 cm³ ở 3 °C. Ở 100 bar: 17,92842 cm³ ở 1 °C và 17,92845 cm³ ở 3 °C. Tính độ biến thiên entropy của nó ở 2 °C khi đi từ 1 đến 100 bar, kèm dấu. So sánh với @fig:gib-water-below-four. Ở 100 bar, độ dốc gần bằng không. Điều này nói gì về nhiệt độ mà ở đó nước bị nén có thể tích nhỏ nhất?
:::

::: exercise exr:gib-from-enthalpy {level=2 kind=derivation}
Bắt đầu từ $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$ và suy ra một hệ thức Maxwell. Nói bằng lời xem mỗi vế có gì. Bây giờ nén nước ở 25 °C nhanh đến mức không có nhiệt nào kịp ra ngoài. Hãy chứng minh rằng nhiệt độ của nó thay đổi theo
$$ \left(\frac{\partial T}{\partial p}\right)_S = \frac{T}{C_p}\left(\frac{\partial V}{\partial T}\right)_p $$
và tính độ thay đổi cho 100 bar, với $4{,}7\times10^{-3}$ cm³/K và $C_p = 75{,}3$ J/K cho một mol. Ở 2 °C thì điều gì xảy ra?
:::

::: exercise exr:gib-sugar-lamp {level=2 kind=estimation}
Một bóng đèn 5 W sáng được bao lâu với một gam glucose, nếu một cái pin hoàn hảo biến nó thành công điện? Hãy đoán trước: vài giây, vài phút, vài giờ hay vài ngày? Lấy $\Delta G^\circ = -2883$ kJ/mol và 180 g/mol. Bóng đèn ấy sáng được bao lâu trên một chiếc xe đạp, nếu bắp cơ của người đạp biến một phần tư thành công?
:::

::: exercise exr:gib-diamond {level=2 kind=computation}
Ở 25 °C và 1 bar, một mol than chì có năng lượng Gibbs thấp hơn kim cương 2,90 kJ. Kim cương có thể tích 3,417 cm³ và than chì 5,312 cm³ cho một mol [@handbookdiamond; @trucano1975]. Ở áp suất nào thì hai dạng có cùng $G$, nếu các thể tích giữ nguyên? Ở độ sâu nào trong lòng Trái Đất thì có áp suất này, nếu bên trên là đá 3300 kg/m³? Với kim cương thật, câu trả lời chỉ là một giới hạn dưới. Theo độ sâu, còn điều gì khác cũng thay đổi?
:::

::: exercise exr:gib-air-in-the-bottle {level=2 kind=context}
Chai nước và chai nước quả lúc nào cũng có một ít không khí dưới nắp. Lấy một cái chai cứng có 1,000 L nước ở 10 °C. Dưới nắng, nó lên 40 °C, và khi ấy một lít nước sẽ có thể tích 1,0075 L nếu không có gì ngăn lại. Tính áp suất cho hai chai: một chai có 20 mL không khí ở 1 bar phía trên nước, và một chai đầy đến tận nắp. Với chai đầy, lấy 5,7 bar cho mỗi kelvin, giá trị ở 25 °C (@ex:gib-heated-shut-bottle). Vì sao nhà sản xuất chịu trả tiền cho khoảng trống ấy?
:::

::: exercise exr:gib-pressed-ice {level=2 kind=computation}
@fig:gib-problem-pressed-ice vẽ năng lượng Gibbs của nước đá và nước lỏng ở −1 °C theo áp suất. Ở 1 bar, nước đá thấp hơn 22,0 J cho một mol. Các thể tích là 19,65 cm³ với nước đá và 18,02 cm³ với nước lỏng. Ở áp suất nào thì nước đá tan? Có một câu chuyện cũ kể rằng mặt băng trơn là vì lưỡi giày trượt làm nó tan bằng áp suất. Một người nặng 700 N đứng trên một lưỡi giày chạm mặt băng ở 3 cm². Áp suất này hạ điểm nóng chảy xuống bao nhiêu? Hãy phán xét câu chuyện ấy cho một ngày −5 °C.
:::

::: figure fig:gib-problem-pressed-ice {fig=p3-06-problem-pressed-ice width=0.85}
Cho @exr:gib-pressed-ice. Cả hai đường đều đi lên, và đường của nước đá dốc hơn. $G$ của nước lỏng ở 1 bar được lấy làm số không.
:::

## Cho một buổi tối dài

::: exercise exr:gib-cell-or-engine {level=3 kind=computation}
Hydrogen có thể sinh công theo hai cách: trong cái pin tốt nhất ở 25 °C, hoặc trong một ngọn lửa nuôi động cơ tốt nhất làm việc giữa ngọn lửa và một dòng sông 25 °C. Lấy $\Delta H = -285{,}8$ kJ và $\Delta S = -163{,}3$ J/K cho một mol, như nhau ở mọi nhiệt độ.

1. Mỗi cách cho bao nhiêu công, nếu động cơ nhận toàn bộ nhiệt ở 1500 K?
2. Ngọn lửa phải ở nhiệt độ nào thì hai cách cho như nhau? So sánh với $\Delta H/\Delta S$, và giải thích tỉ số này có nghĩa gì với phản ứng.
3. Con đường qua ngọn lửa có bao giờ thắng được không? Ở nhiệt độ như thế, hydrogen và oxygen sẽ làm gì?
:::

::: exercise exr:gib-two-heat-capacities {level=3 kind=derivation}
Nhiệt dung ở áp suất không đổi là $T(\partial S/\partial T)_p$ và ở thể tích không đổi là $T(\partial S/\partial T)_V$. Hãy chứng minh rằng
$$ C_p - C_V = \frac{TV\alpha_V^2}{\kappa_T}, $$
với $\alpha_V = \frac1V(\partial V/\partial T)_p$ và $\kappa_T = -\frac1V(\partial V/\partial p)_T$. Thử nó với một khí lí tưởng. Rồi tính hiệu ấy cho một mol nước ở 25 °C, với $\alpha_V = 2{,}57\times10^{-4}$ K⁻¹ và $\kappa_T = 4{,}53\times10^{-10}$ Pa⁻¹, và so sánh với bảng của NIST, 75,33 và 74,54 J/K. Ở nhiệt độ nào thì hai nhiệt dung của nước bằng nhau?
:::

::: exercise exr:gib-ideal-band {level=3 kind=derivation}
Với cao su lí tưởng, lực kéo là $f = CT(\lambda - 1/\lambda^2)$, trong đó $\lambda = L/L_0$. Trên một đường chậm, $\mathrm{d}U = T\,\mathrm{d}S + f\,\mathrm{d}L$.

1. Suy ra một hệ thức Maxwell từ $A = U - TS$, và chứng minh rằng $(\partial S/\partial L)_T = -f/T$.
2. Chứng minh rằng năng lượng của cao su lí tưởng không phụ thuộc vào chiều dài của nó khi nhiệt độ không đổi. Chất khí nào cũng xử sự như vậy?
3. Một quả nặng kéo nó đến $\lambda = 3$ ở 20 °C. Tính $\lambda$ ở 5 °C với cùng quả nặng ấy.
4. So sánh hai đường của Joule cho 7 và cho 42 pound ở @fig:gib-metal-wire-is-other. Với những lực kéo rất nhỏ, cao su thật lại *dài ra* khi được làm ấm. Mô hình đã bỏ qua điều gì?
:::

::: exercise exr:gib-heat-from-pressures {level=3 kind=data}
Áp suất hơi của nước là 6,11; 31,70; 123,5; 386,0 và 1014 mbar ở 0, 25, 50, 75 và 100 °C [@iapws1992]. Tính $\Delta G^\circ/T$ cho biến đổi từ nước lỏng thành hơi ở 1 bar, tại năm nhiệt độ ấy. Tìm $\Delta H^\circ$ từ độ dốc cho chặng từ 0 đến 25 °C và chặng từ 75 đến 100 °C. Hai giá trị không bằng nhau. Hãy dùng hiệu của chúng để tìm xem nhiệt dung của hơi nhỏ hơn nhiệt dung của chất lỏng bao nhiêu, rồi so sánh với 36 và 75 J/(mol K).
:::

::: exercise exr:gib-baker {level=3 kind=computation views=true}
Một người thợ bánh nướng $n$ ổ bánh mỗi ngày thì tốn $K(n) = 40 + 0{,}005\,n^2$ đồng xu. Mỗi ổ bán được với giá $P$, và nướng bao nhiêu bán hết bấy nhiêu.

1. Vẽ $K$ theo $n$ từ 0 đến 140 ổ. Vẽ các tiếp tuyến có độ dốc 0,8; 1,0 và 1,2, rồi đọc chân của chúng.
2. Chứng minh rằng với giá $P$, cô lãi nhiều nhất khi độ dốc của đường cong bằng $P$. Chân của tiếp tuyến ấy cho cô biết điều gì?
3. Giá xuống dưới mức nào thì cô nên đóng cửa?
4. Lập một bảng: ở đây đại lượng nào đóng vai $U$, vai $S$, vai $T$ và vai $A$? Độ dốc của khoản lãi lớn nhất theo giá là gì? So sánh với @eq:gib-slopes.
:::

::: exercise exr:gib-claim {level=3 kind=context}
Một công ti viết: "Pin nhiên liệu của chúng tôi biến 120 % nhiệt của nhiên liệu thành công điện. Nó làm việc ở 25 °C và chỉ cần nhiên liệu với không khí." Một người bạn nói: "Hơn 100 %, vậy là lừa đảo." Hãy phán xét cả hai.

1. Điều đó có thể đúng với hydrogen không? Với methane? Với carbon thành carbon monoxide?
2. 20 % dư ra ấy từ đâu đến? Tính nó ra kilôjun cho một mol carbon, và nói xem sờ vào thành pin sẽ thấy thế nào.
3. Cái pin của công ti có phải là cách tốt để dùng carbon không? So sánh với carbon cháy hết thành carbon dioxide.
4. Bạn sẽ hỏi công ti hai con số nào?
:::
