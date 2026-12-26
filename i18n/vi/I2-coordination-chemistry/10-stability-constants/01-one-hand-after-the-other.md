---
title: Từng phân tử một
source: content/I2-coordination-chemistry/10-stability-constants/01-one-hand-after-the-other.md
source_hash: 4d86fc8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu phân tử không đến cùng một lúc. Muốn thế, bảy hạt phải gặp nhau ở cùng một chỗ. Chúng đến lần lượt, và mỗi lần như vậy một phân tử nước ra đi.

## Sáu bước {#sec:stb-six-steps}

Phân tử ammonia thứ nhất làm việc này:

$$\ce{[Ni(H2O)6]^2+ + NH3 <=> [Ni(NH3)(H2O)5]^2+ + H2O}$$

Phân tử thứ hai làm y như vậy với ion mà phân tử thứ nhất để lại, và cứ thế cho đến phân tử thứ sáu. Cuối cùng ở kim loại không còn nước, và ta có ion $\ce{[Ni(NH3)6]^2+}$.

::: figure fig:stb-three-views {fig=i2-10-three-views-nickel-ammonia width=1}
Nickel với ammonia trong ba góc nhìn. (a) Cái bạn thấy: một dung dịch có một màu. Màu trong hình vẽ không phải màu đo được. (b) Cái có trong đó: những ion mang số ammonia khác nhau, nằm cạnh nhau. (c) Cái mà kí hiệu nói: sáu bước, mỗi bước có hằng số riêng.
:::

Phân tử nước ra đi chỉ là thêm một phân tử giữa vô vàn phân tử nước khác. Lượng nước hầu như không đổi, nên không ai viết nó vào hằng số. Để cho gọn, người ta bỏ nó cả trong công thức, và viết M cho ion kim loại cùng với nước của nó, viết L cho phối tử.

Hằng số cân bằng cho biết một ion kim loại nhận phối tử đến mức nào được gọi là **hằng số bền**. Mỗi bước có một hằng số.

<!-- chb:allow Q003 M stands for any metal ion and L for any ligand -->
::: definition def:stb-stepwise-constant (Hằng số bền từng nấc) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số bền từng nấc** $K_n$ thuộc về bước đưa phối tử thứ $n$ vào:

$$\ce{ML_{n-1} + L <=> ML_n} \qquad K_n = \frac{[\ce{ML_n}]}{[\ce{ML_{n-1}}]\,[\ce{L}]}$$

$[\ce{L}]$ là phối tử *tự do* trong nước. Đó không phải là toàn bộ phối tử mà người ta đã cho vào. Mỗi nồng độ được chia cho 1 mol/L, nên $K_n$ không có đơn vị.
:::

Đây là sáu hằng số của nickel(II) với ammonia [@bjerrum1945]:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $\log K_n$ | 2,795 | 2,24 | 1,73 | 1,19 | 0,75 | 0,03 |

::: figure fig:stb-six-constants {fig=i2-10-six-constants width=1}
Sáu hằng số của nickel(II) với ammonia. Đi lên là $\log K_n$, nên mỗi vạch của lưới là mười lần. Phân tử ammonia sau bao giờ cũng được giữ lỏng hơn phân tử trước. Hằng số cuối cùng là $10^{0{,}03}$, tức là 1,07.
:::

Một con số như thế có nghĩa gì? Hãy viết định nghĩa theo cách khác: $[\ce{ML_n}]/[\ce{ML_{n-1}}] = K_n[\ce{L}]$. Hằng số thứ nhất là 624. Vậy khi có 0,0016 mol/L ammonia tự do, số ion mang một ammonia bằng số ion không mang ammonia nào. Với bước thứ sáu, phải đến 0,93 mol/L mới được như vậy. *Con số $1/K_n$ là nồng độ tự do mà ở đó bước $n$ đi được một nửa.*

## Tất cả các bước cùng một lúc {#sec:stb-all-steps}

Nhiều khi ta muốn biết toàn bộ, từ ion chỉ có nước đến ion có $n$ phối tử.

::: definition def:stb-beta (Hằng số bền tổng cộng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số bền tổng cộng** $\beta_n$ thuộc về tất cả các bước, từ bước thứ nhất đến bước $n$, gộp lại:

$$\ce{M + n L <=> ML_n} \qquad \beta_n = \frac{[\ce{ML_n}]}{[\ce{M}]\,[\ce{L}]^n} = K_1 K_2 \cdots K_n$$

Với logarit, tích trở thành tổng: $\log\beta_n = \log K_1 + \log K_2 + \dots + \log K_n$.
:::

Vì sao lại là một tích? Trong $K_1K_2$, nồng độ của $\ce{ML}$ đứng một lần trên vạch và một lần dưới vạch, nên nó triệt tiêu. Mọi ion ở giữa đường đều như vậy. Một ion triệt tiêu trong công thức không có nghĩa là nó không có trong cốc. Chỉ vì chuyện nhỏ ấy của đại số mà rất nhiều người quên mất nó.

::: figure fig:stb-k-and-beta {fig=i2-10-k-and-beta width=1}
Bước và tổng. Mỗi $K$ đi từ một tầng lên tầng kế tiếp. Mỗi $\beta$ đều bắt đầu từ tầng trệt.
:::

::: example ex:stb-six-steps (Từ sáu bước đến một con số)
*Câu hỏi.* $\beta_6$ của nickel với ammonia là bao nhiêu, và ở 30 °C có bao nhiêu năng lượng đi với nó?

*Tổng.* $2{,}795 + 2{,}24 + 1{,}73 + 1{,}19 + 0{,}75 + 0{,}03 = 8{,}735$. Vậy $\beta_6 = 10^{8{,}735} = 5{,}4 \times 10^8$.

<!-- chb:allow N007 the temperature is that of the table by Bjerrum, cited above -->
*Năng lượng.* Ở 30 °C, một luỹ thừa của mười đáng giá $2{,}303\,RT = 5{,}80$ kJ/mol. $\Delta G^\circ = -5{,}80 \times 8{,}735 = -50{,}7$ kJ/mol.

*Thử lại từng bước.* Sáu bước cho $-16{,}2$, $-13{,}0$, $-10{,}0$, $-6{,}9$, $-4{,}4$ và $-0{,}2$ kJ/mol. Tổng của chúng là $-50{,}7$.

*Kết quả này nói gì?* Toàn bộ phản ứng đi rất xa về bên phải, còn bước cuối thì hầu như không đi. Một con số cho cả sáu bước giấu mất điều ấy.
:::

::: figure fig:stb-stair {fig=i2-10-six-steps-on-a-stair width=1}
Cũng sáu bước ấy, vẽ thành bậc thang năng lượng. Bên cạnh mỗi bậc là $\Delta G^\circ$ của nó, tính bằng kJ/mol, ở 1 mol/L ammonia tự do và 30 °C.
:::

::: check chk:stb-beta-three
Hãy nhìn @fig:stb-check-beta. Trong đó có các số cho nickel(II) với ethane-1,2-diamine, gọi tắt là "en", một phân tử giữ kim loại bằng hai nguyên tử nitrogen. (Trên giấy thì nó vô hại. Còn chất lỏng thật làm bỏng da và mắt, xem @sec:stb-hazards.) Ba phân tử en lấp đầy sáu chỗ. Hai ô còn trống.

1. Điền vào hai ô trống.
2. Cần bao nhiêu en tự do để số ion mang ba en bằng số ion mang hai?
3. Có người viết $\ce{Ni^2+ + 3 en <=> [Ni(en)3]^2+}$ với $K = 10^{4{,}55}$. Sai ở đâu?
:::

::: figure fig:stb-check-beta {fig=i2-10-check-beta-three width=1}
Cho @chk:stb-beta-three. Các bước và các tổng của nickel(II) với en trong dung dịch có 1 mol/L một hợp chất của potassium, ở 30 °C [@bjerrum1945].
:::

## Dòng chữ nhỏ {#sec:stb-small-print}

Bjerrum không đo trong nước tinh khiết. Mọi dung dịch với ammonia của ông đều có 2 mol/L một muối ammonium, còn các dung dịch với en có 1 mol/L một muối của potassium. Ông không làm ẩu. Ion của một muối như thế làm nước đầy điện tích, lúc nào cũng nhiều như nhau, và nhờ vậy các hệ số hoạt độ đứng yên trong khi mọi thứ khác thay đổi. Không có muối ấy, "hằng số" của ông đã chẳng phải là hằng số.

Nhưng con số đo trong nước muối thì thuộc về nước muối. Đây là cùng một hằng số lấy từ hai bảng:

::: figure fig:stb-two-tables {fig=i2-10-two-tables-two-numbers width=1}
Nickel(II) với en trong hai bảng. Hàng trên được đo trong 1 mol/L một muối của potassium ở 30 °C. Hàng dưới là cho lực ion 0 và 25 °C [@bjerrum1945; @phreeqcminteq2024].
:::

18,61 và 17,6. Cùng một phản ứng mà chênh nhau mười lần. Không ai làm sai cả. Có phải tại năm độ chênh lệch? Không. Phản ứng này toả nhiệt, nên trong nước ấm hơn hằng số phải nhỏ hơn, và đáng lẽ số thứ nhất mới là số nhỏ. Chính muối làm ra khác biệt ấy.

::: law law:stb-name-the-ionic-strength (Gọi tên thứ nước) {lean="none: một quy tắc về cách ghi con số"}
Hằng số bền thuộc về một lực ion (@def:act-ionic-strength), một nhiệt độ và một loại muối. Hãy ghi những điều ấy cạnh con số. Chỉ lấy hiệu của hai con số khi chúng thuộc cùng một thứ nước.
:::

Với ammonia thì có khi gặp may. Cho sáu ammonia trên nickel, một bảng ở lực ion 0 ghi 8,73 [@phreeqcllnl2026], còn Bjerrum có 8,735. Trông như khớp hoàn hảo, mà đó chỉ là tình cờ. Hai con số thuộc về hai thứ nước và hai nhiệt độ khác nhau, và đáng lẽ chúng *không* bằng nhau. Khi hai con số khớp nhau, hãy hỏi xem chúng có lí do gì để khớp không.
