---
title: Lời giải
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/solutions.md
source_hash: 3a4b1580
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bal-machine
Hàng của nitơ là $2, 0, 1$ và hàng của hydrogen là $0, 2, 3$. Nitơ cho $2 \cdot (-1) + 0 \cdot (-2) + 1 \cdot 2 = 0$. Hydrogen cho $0 \cdot (-1) + 2 \cdot (-2) + 3 \cdot 2 = 2$. Bên phải thừa hai nguyên tử hydrogen. Với $-3$ cho $\ce{H2}$, tổng là $-6 + 6 = 0$, và phương trình là $\ce{N2 + 3H2 -> 2NH3}$.
:::

::: answer chk:bal-steps
Hai bước. Chia hàng thứ nhất cho 2: $1, 0, 1$. Chia hàng thứ hai cho 2: $0, 1, \tfrac12$. Vậy $\nu_1 = -\nu_3$ và $\nu_2 = -\tfrac12 \nu_3$, còn số phân tử nước thì tự do. Với $\nu_3 = 2$, bạn được $(-2, -1, 2)$: hai $\ce{H2}$ và một $\ce{O2}$ cho hai $\ce{H2O}$.
:::

::: answer chk:bal-coal
Có bốn chất và hai nguyên tố, C và O. Theo thứ tự $\ce{C}$, $\ce{O2}$, $\ce{CO}$, $\ce{CO2}$, hàng của carbon là $1, 0, 1, 1$ và hàng của oxygen là $0, 2, 1, 2$. Không hàng nào là bội của hàng kia, nên hạng là 2, và có $4 - 2 = 2$ số tự do. Một bộ hai phản ứng là $\ce{2C + O2 -> 2CO}$ và $\ce{C + O2 -> CO2}$. Có thể bạn đã viết $\ce{2CO + O2 -> 2CO2}$ hoặc $\ce{C + CO2 -> 2CO}$. Chúng cũng đúng, vì cả hai đều được tạo từ hai phản ứng trên. Lấy hai phản ứng bất kì trong bốn cũng được.
:::

::: answer chk:bal-iron
Các nguyên tử khớp: mỗi phía có một Fe, một Mn, bốn O và tám H. Điện tích thì không. Bên trái là $2 - 1 + 8 = 9$ và bên phải là $3 + 2 = 5$. Mỗi $\ce{Fe^2+}$ cho một electron, còn một $\ce{MnO4-}$ nhận năm. Vậy cần năm $\ce{Fe^2+}$:
$$ \ce{5Fe^2+ + MnO4- + 8H+ -> 5Fe^3+ + Mn^2+ + 4H2O}. $$
Bây giờ hai phía có cùng điện tích $10 - 1 + 8 = 17 = 15 + 2$. Có sáu chất. Các hàng là Fe, Mn, O, H và điện tích, và cả năm đều nói được điều mới. Có một số tự do, tức là một phương trình. Không cần thí nghiệm nào lựa chọn. Người bạn đã bỏ quên hàng điện tích. Thiếu nó thì hạng là 4 và có hai số tự do, vì thế một phương trình sai có thể lọt qua.
:::

::: answer chk:bal-carbonate
Mỗi bước lấy đi một trong bốn chất và tạo ra chất tiếp theo. Vậy tổng $n(\ce{CO2}) + n(\ce{H2CO3}) + n(\ce{HCO3-}) + n(\ce{CO3^2-})$ giữ nguyên. Trong mỗi cột của ba cột, ở các hàng này có một $-1$ và một $+1$. Cái bảng đúng, còn danh sách thì chưa đủ. Trong một cốc để hở, $\ce{CO2}$ rời khỏi nước và bay vào không khí. Đó là bước thứ tư, nó lấy bớt của tổng mà không trả lại gì. Cái tổng đang hụt cho bạn biết rằng danh sách của bạn thiếu một bước như thế.
:::

::: answer chk:bal-three-readings
(a) Được. 44 g propane là một mol, năm mol $\ce{O2}$ đi với nó, tức là 160 g. (b) Không. Trong phương trình không có thời gian. (c) Không. Phương trình biết tỉ lệ của các thay đổi, không biết trong bình có gì. (d) Không. Nó cho biết điều gì xảy ra nếu chỉ có bốn chất này. Trong một ngọn lửa thật còn có thể sinh ra một ít muội than và một ít $\ce{CO}$. Khi đó cái bảng có thêm hai cột, và có nhiều hơn một số tự do.
:::

## Bài tập

::: answer exr:bal-ethanol
$\ce{C2H6O + 3O2 -> 2CO2 + 3H2O}$, vậy $\nu = (-1, -3, 2, 3)$.
:::

::: solution exr:bal-ethanol
Các hàng là C: $2, 0, 1, 0$; H: $6, 0, 0, 2$; O: $1, 2, 2, 1$. Với một ethanol, hàng của carbon cho hai $\ce{CO2}$, và hàng của hydrogen cho ba $\ce{H2O}$. Hàng của oxygen là $-1 + 2\nu_2 + 4 + 3 = 0$, nên $\nu_2 = -3$. Thử lại: $1 \cdot (-1) + 2 \cdot (-3) + 2 \cdot 2 + 1 \cdot 3 = 0$. Đừng quên một nguyên tử oxygen mà ethanol mang theo. Bỏ nó thì bạn sẽ được 3,5 phân tử $\ce{O2}$.
:::

::: answer exr:bal-draw-box
Các cột cho $\ce{CO}$, $\ce{O2}$, $\ce{CO2}$ là $(4, 3, 0)$, rồi $(2, 2, 2)$, rồi $(0, 1, 4)$. Không thể có lần thứ ba.
:::

::: solution exr:bal-draw-box
Mỗi lần phản ứng cộng thêm $\nu = (-2, -1, 2)$. Sau hai lần thì hết $\ce{CO}$, và còn lại một $\ce{O2}$. Lần thứ ba sẽ cho $(-2, 0, 6)$, mà không có cái hộp nào chứa âm hai phân tử. Hãy so sánh hình vẽ với phương trình. Không hộp nào trong ba hộp có "hai $\ce{CO}$ và một $\ce{O2}$". Phương trình là *bước đi* giữa hai cái hộp. Hãy đếm cả nguyên tử trong mỗi hộp: 4 C và 10 O, cả ba lần.
:::

::: answer exr:bal-three-tables
Bảng thứ ba. Iodine (iot), $\ce{I2}$, không có điện tích, mà cái bảng cho nó $-2$. Với bảng ấy bạn sẽ được $\ce{2I-}$ → $\ce{I2}$, và không có sắt nào cả. Phương trình đúng là $\ce{2Fe^3+ + 2I- -> 2Fe^2+ + I2}$.
:::

::: solution exr:bal-three-tables
Hãy đi dọc các hàng cuối, tay cầm sẵn các công thức. Ở bảng thứ nhất, $-2, 1, 3, 0$ khớp với $\ce{Cr2O7^2-}$, $\ce{H+}$, $\ce{Cr^3+}$ và $\ce{H2O}$. Ở bảng thứ hai, $2, -2, 0$ khớp với $\ce{Ba^2+}$, $\ce{SO4^2-}$ và $\ce{BaSO4}$. Ở bảng thứ ba, hai dấu trừ của các ion iodide đã bị chép luôn sang $\ce{I2}$. Hàng của iodine nói rằng số $\ce{I2}$ bằng một nửa số ion iodide, nên với hàng điện tích sai ấy thì điện tích của iodine đã tự cân bằng. Khi đó $3\nu_1 + 2\nu_3 = 0$, còn hàng của sắt nói $\nu_1 = -\nu_3$. Hai điều này gộp lại chỉ để cho sắt số không. Cái bảng sai nói rằng iodide tự biến thành iodine, $\ce{2I-}$ thành $\ce{I2}$, và hai electron mất đi không để lại dấu vết.

Bảng thứ nhất đúng, vậy mà nó không có đáp án nào ngoài số không. Hai nguyên tử chromium đi từ $+6$ xuống $+3$, và sáu electron cho việc ấy phải từ đâu đó mà đến. Danh sách thiếu chất cho các electron này.
:::

::: answer exr:bal-same-or-not
(a) và (b) là cùng một phản ứng. (c) là cũng đường thẳng ấy theo chiều kia. (d) là một phản ứng khác.
:::

::: solution exr:bal-same-or-not
Theo thứ tự $\ce{H2}$, $\ce{O2}$, $\ce{H2O}$, cột của phương trình thứ nhất là $(-2, -1, 2)$. (a) gấp đôi cột này và (b) bằng một nửa. Chúng là những điểm của cùng một đường thẳng qua gốc, và ở đâu tỉ lệ cũng như nhau. (c) là $-1$ lần cột ấy. Nó cũng nằm trên đường thẳng, ở phía bên kia của số không: nước bị tách ra. Mọi thứ thuộc về một lần phản ứng đều nhân theo cùng một số. Nhiệt của (b) bằng một nửa nhiệt của phương trình đầu, và nhiệt của (c) có dấu ngược lại. (d) có một chất không hề có trong danh sách. Nó cần một cột mới trong bảng, và $\nu$ của nó là $(-1, -1, 0, 1)$ với $\ce{H2O2}$ ở chỗ cuối. Nhân phương trình đầu với số nào cũng không ra nó.
:::

::: answer exr:bal-engine-gases
Hạng là 2, và có hai phản ứng độc lập. Một bộ là $\ce{N2 + O2 -> 2NO}$ và $\ce{2NO + O2 -> 2NO2}$.
:::

::: solution exr:bal-engine-gases
Hàng của N là $2, 0, 1, 1$ và hàng của O là $0, 2, 1, 2$. Hàng thứ nhất có số không ở chỗ hàng thứ hai có số 2, nên không hàng nào là bội của hàng kia. Hạng là 2, và $4 - 2 = 2$. Mỗi lần hãy bỏ một chất ra ngoài: không có $\ce{NO2}$ thì được $(-1, -1, 2, 0)$, không có $\ce{N2}$ thì được $(0, -1, -2, 2)$. Tổng của chúng là $\ce{N2 + 2O2 -> 2NO2}$, đúng mà không đem lại điều gì mới.
:::

::: answer exr:bal-two-sums
Với $\mathrm{A} \rightleftharpoons \mathrm{B}$, đó là $n_\mathrm{A} + n_\mathrm{B}$. Với $\mathrm{2A} \rightleftharpoons \mathrm{B}$, đó là $n_\mathrm{A} + 2n_\mathrm{B}$.
:::

::: solution exr:bal-two-sums
Cột thứ nhất là $(-1, 1)$. Hai hệ số 1 cho $-1 + 1 = 0$. Cột thứ hai là $(-2, 1)$. Với hệ số 1 và 1, bạn được $-2 + 1 = -1$: mỗi lần phản ứng, số hạt giảm đi một. Với 1 và 2, bạn được $-2 + 2 = 0$. Nói bằng lời: mỗi B chứa hai đơn vị A, nên được tính hai lần. Với chiều ngược lại cũng thế, vì cột đổi hết dấu cũng cho không. Tổng $2n_\mathrm{A} + 4n_\mathrm{B}$ cũng đúng. Nó vẫn là tổng ấy, đếm gấp đôi.
:::

::: answer exr:bal-five-and-five
Hạng là 4 chứ không phải 5. Hàng của oxygen không nói được điều gì mới. Vậy có một số tự do: $\ce{NaHCO3 + HCl -> NaCl + H2O + CO2}$.
:::

::: solution exr:bal-five-and-five
Theo thứ tự các chất trong đề bài, các hàng là Na: $1, 0, 1, 0, 0$; H: $1, 1, 0, 2, 0$; C: $1, 0, 0, 0, 1$; O: $3, 0, 0, 1, 2$; Cl: $0, 1, 1, 0, 0$. Hãy làm các bước, và một hàng trở thành toàn số không. Bạn cũng thấy điều đó qua tổng sau: một nửa hàng Na, cộng một nửa hàng H, cộng hai lần hàng C, trừ một nửa hàng Cl. Ở cột thứ nhất nó cho $\tfrac12 + \tfrac12 + 2 - 0 = 3$, ở cột thứ hai $0 + \tfrac12 + 0 - \tfrac12 = 0$, ở cột thứ ba $\tfrac12 - \tfrac12 = 0$, ở cột thứ tư $1$, ở cột thứ năm $2$. Đó chính là hàng của O. Vậy chỉ có bốn hàng được tính, và $5 - 4 = 1$.
:::

::: answer exr:bal-copper
Có hai số tự do. $\ce{Cu + 4H+ + 2NO3- -> Cu^2+ + 2NO2 + 2H2O}$ và $\ce{3Cu + 8H+ + 2NO3- -> 3Cu^2+ + 2NO + 4H2O}$. Với lượng bằng nhau: $\ce{2Cu + 6H+ + 2NO3- -> 2Cu^2+ + NO + NO2 + 3H2O}$.
:::

::: solution exr:bal-copper
Có bảy loại hạt. Các hàng là Cu, H, N, O và điện tích, và hàng nào cũng nói được điều mới. Vậy $7 - 5 = 2$. Khi chỉ có $\ce{NO2}$: một Cu cho hai electron, và một nitơ trên đường từ $\ce{NO3-}$ đến $\ce{NO2}$ nhận một. Vậy hai ion nitrate đi với một Cu. Hai trong sáu O của chúng đi vào hai $\ce{H2O}$, và hai phân tử nước này cần bốn $\ce{H+}$. Điện tích: $4 - 2 = 2$. Khi chỉ có $\ce{NO}$: mỗi nitơ nhận ba electron, nên ba Cu đi với hai ion nitrate. Điện tích là $8 - 2 = 6$ ở bên trái và $3 \cdot 2 = 6$ ở bên phải.

Muốn có lượng bằng nhau, hãy cộng hai cột. Được $(-4, -12, -4, 4, 2, 2, 6)$, với $\ce{NO}$ và $\ce{NO2}$ ở chỗ thứ năm và thứ sáu, và bạn chia được nó cho 2. Cái bảng cho phép mọi cách pha trộn. Khí nào sinh ra là do độ đặc của acid: nitric acid đặc cho chủ yếu $\ce{NO2}$, còn acid loãng cho chủ yếu $\ce{NO}$. Đó là hoá học, và không hàng nào của bảng biết điều ấy.
:::

::: answer exr:bal-covered
X là $\ce{C4H10O}$.
:::

::: solution exr:bal-covered
Hàng nào cũng phải cho không. Carbon: $-x_\mathrm{C} + 4 = 0$. Hydrogen: $-x_\mathrm{H} + 2 \cdot 5 = 0$. Oxygen: $-x_\mathrm{O} - 2 \cdot 6 + 2 \cdot 4 + 5 = 0$, nên $x_\mathrm{O} = 1$. Công thức $\ce{C4H10O}$ là của nhiều chất lỏng, trong đó có butanol và diethyl ether (đietyl ete). Cái bảng đếm nguyên tử mà không biết chúng nối với nhau như thế nào.

Nếu số của $\ce{O2}$ cũng bị che thì vẫn tìm được carbon và hydrogen. Hàng của oxygen khi đó có hai ẩn, và công thức $\ce{C4H10O_n}$ nào cũng khớp. Trong phòng thí nghiệm cũng vậy: oxygen của một chất chưa biết được tìm ra sau cùng, là phần còn thiếu.
:::

::: answer exr:bal-charcoal
$\ce{8C + 7O2 -> 2CO + 6CO2}$. Mỗi mol carbon cần 0,875 mol $\ce{O2}$. Con số này luôn nằm giữa 0,5 và 1.
:::

::: solution exr:bal-charcoal
Lấy một $\ce{CO}$ và ba $\ce{CO2}$. Đó là bốn C và bảy O, vậy 3,5 $\ce{O2}$. Nhân đôi lên thì được phương trình. $7/8 = 0{,}875$. Nếu chỉ có $\ce{CO}$ thì mỗi carbon cần nửa $\ce{O2}$, nếu chỉ có $\ce{CO2}$ thì cần cả một $\ce{O2}$. Mọi hỗn hợp nằm giữa hai giá trị ấy. Vậy phép phân tích khí cho bạn biết số tự do thứ hai, và cái bảng làm phần còn lại. Bạn cũng có thể làm ngược lại. Người nào đo được 0,875 mol $\ce{O2}$ cho mỗi mol carbon thì biết hỗn hợp mà không cần phân tích: đi ba phần tư quãng từ 0,5 đến 1 nghĩa là ba phần tư $\ce{CO2}$.
:::

::: answer exr:bal-three-to-one
Lấy phản ứng thứ nhất theo chiều ngược lại, một lần; phản ứng thứ hai ba lần và phản ứng thứ ba hai lần. Nhiệt vào khoảng $\qty{-2220}{kJ/mol}$.
:::

::: solution exr:bal-three-to-one
Các cột là
$$ r_1 = (-3, -4, 0, 1, 0, 0), \quad r_2 = (-1, 0, -1, 0, 1, 0), \quad r_3 = (0, -2, -1, 0, 0, 2). $$
Ngọn lửa là $(0, 0, -5, -1, 3, 4)$. Propane phải là $-1$, mà chỉ $r_1$ có nó, vậy lấy $-r_1$. $\ce{CO2}$ phải là 3, vậy lấy $3r_2$. Nước phải là 4, vậy lấy $2r_3$. Bây giờ thử các chất còn lại. C: $3 - 3 = 0$. $\ce{H2}$: $4 - 4 = 0$. $\ce{O2}$: $-3 - 2 = -5$. Tất cả đều khớp. Nhiệt cũng tính như thế: $104 + 3 \cdot (-393{,}5) + 2 \cdot (-571{,}6) = -2219{,}7$. Lượng nhiệt thứ nhất không có chữ số thập phân, nên hãy viết $\qty{-2220}{kJ/mol}$. Carbon và hydrogen không hề có mặt trong ngọn lửa. Chúng chỉ là con đường mà phép tính đi qua.
:::

::: answer exr:bal-slip
Quặng sắt có dấu cộng và sắt có dấu trừ, nghĩa là quặng đi ra và sắt đi vào. Và hàng của oxygen cho 12 chứ không phải số không. Chỗ nhầm là một cái dấu, ở bước từ bảng thứ hai sang bảng thứ ba. Phương trình đúng là $\ce{2Fe2O3 + 3C -> 4Fe + 3CO2}$.
:::

::: solution exr:bal-slip
Hãy thử cột ấy trong bảng *đầu tiên*. Fe: $2 \cdot 2 + 1 \cdot (-4) = 0$. C: $-3 + 3 = 0$. O: $3 \cdot 2 + 2 \cdot 3 = 12$. Hai trong ba hàng đúng, vậy chỉ thử một hàng thì chưa đủ. Bây giờ đến các bước. Trong bảng thứ hai, hàng cuối là $0, 0, -\tfrac32, 2$. Chia cho $-\tfrac32$ thì được $0, 0, 1, -\tfrac43$, mà người bạn lại viết $+\tfrac43$. Với dấu đúng, cột cuối của bảng cuối là $\tfrac23, 1, -\tfrac43$. Vậy $\nu = t\,(-\tfrac23, -1, \tfrac43, 1)$, và $t = 3$ cho $(-2, -3, 4, 3)$. Oxygen: $3 \cdot (-2) + 2 \cdot 3 = 0$.
:::

::: answer exr:bal-catalyst
Ba tổng: K + KA + KAB, rồi A + KA + KAB + P, và B + KAB + P.
:::

::: solution exr:bal-catalyst
Theo thứ tự K, A, B, KA, KAB, P, các cột là $(-1, -1, 0, 1, 0, 0)$, $(0, 0, -1, -1, 1, 0)$ và $(1, 0, 0, 0, -1, 1)$. Không cột nào tạo ra được từ hai cột kia: chỉ cột thứ nhất có A, chỉ cột thứ hai có B, chỉ cột thứ ba có P. Theo @eq:bal-count thì có $6 - 3 = 3$ tổng.

Tổng thứ nhất đếm chất xúc tác ở cả ba dạng của nó. Tổng thứ hai đếm các phân tử A, dù chúng ở đâu: tự do, trong KA, trong KAB hay trong P. Tổng thứ ba đếm các phân tử B cũng như thế, và không có KA, vì trong KA không có B. Hãy thử tổng thứ ba với phản ứng thứ hai: B cho $-1$ và KAB cho $+1$. Tổng nào pha từ ba tổng này cũng được bảo toàn, nhưng nó không phải là tổng thứ tư.
:::

::: answer exr:bal-peroxide-bottle
\qty{0.860}{mol/L}, tức là 29,2 g/L. Nhãn chai khớp. Với phương trình thứ nhất, kết quả sẽ nhỏ hơn năm lần, 5,85 g/L.
:::

::: solution exr:bal-peroxide-bottle
Lượng permanganate là $17{,}2 \times 0{,}0200 = \qty{0.344}{mmol}$. Năm peroxide đi với hai permanganate, nên lượng peroxide là $\tfrac52 \times 0{,}344 = \qty{0.860}{mmol}$. Nó nằm trong \qty{1.00}{mL}, vậy trong chai có \qty{0.860}{mol/L}. Nước đã thêm vào không làm thay đổi gì, vì nó không đem peroxide đến và cũng không lấy peroxide đi. Với \qty{34.01}{g/mol}, đó là 29,2 g/L, ít hơn nhãn chai 3 %. Peroxide phân huỷ chậm, nên một cái chai để đã lâu có thể có ít hơn con số ghi trên nhãn.

Phương trình thứ nhất có một peroxide cho hai permanganate. Nó sẽ cho 0,172 mol/L và 5,85 g/L. Trên giấy, một phương trình như thế trông không có gì sai. Trong bình thì nó sai năm lần.
:::

::: hint exr:bal-whole
Hãy cộng, trừ, nhân và chia các phân số tuỳ ý. Được cái gì? Rồi nghĩ đến tích của mọi mẫu số.
:::

::: answer exr:bal-whole
Các bước chỉ dùng bốn phép tính, nên mọi số vẫn là phân số. Chọn 1 cho một số tự do và 0 cho các số tự do khác. Khi đó mọi số của đáp án đều là phân số, và nhân với tích các mẫu số thì chúng thành số nguyên.
:::

::: solution exr:bal-whole
Bảng đầu tiên có toàn số nguyên. Đổi chỗ hai hàng không làm thay đổi số nào. Hai phép biến đổi kia nhân, chia và cộng. Tổng, tích và thương của các phân số lại là phân số, miễn là bạn không chia cho không, mà các bước không bao giờ làm thế. Vậy bảng cuối cùng chỉ có phân số.

Bây giờ hãy chọn các số tự do: 1 cho một số và 0 cho các số còn lại. Khi đó mỗi số cố định bằng một số trong bảng cuối đổi dấu, theo phần suy ra ở @sec:bal-new-rows. Vậy mọi số của cột này đều là phân số. Cột không phải toàn số không, vì có một số bằng 1. Hãy nhân nó với tích của tất cả các mẫu số. Nó vẫn là đáp án, vì bội của một đáp án là một đáp án, và bây giờ nó gồm toàn số nguyên. Chia cho ước chung lớn nhất, và bạn có bộ số nguyên nhỏ nhất.

Có một điều chưa được chứng tỏ ở đây. Các số thì nguyên, nhưng dấu có thể không đúng ý. Nếu một chất bạn đã đặt ở bên trái lại ra dấu cộng thì phản ứng có những chất ấy ở bên trái không tồn tại, kể cả trên giấy.
:::

::: hint exr:bal-hidden-sums
Hãy nhìn các hiệu, đừng nhìn các lượng. Từ lúc đầu đến thời điểm 2, C mất bao nhiêu và D được bao nhiêu? Sau đó thử một tổng trong đó B hoặc D được tính hai lần.
:::

::: answer exr:bal-hidden-sums
$n_\mathrm{C} + n_\mathrm{D} = 1{,}5$ và $n_\mathrm{A} + 2n_\mathrm{B} + 2n_\mathrm{D} = 4$. Hai phản ứng khớp là 2A → B và B + C → D. Còn có bộ khác cũng khớp.
:::

::: solution exr:bal-hidden-sums
Hãy đọc các điểm trên đồ thị.

| Thời điểm | A | B | C | D |
| --- | --- | --- | --- | --- |
| 0 | 4,0 | 0 | 1,5 | 0 |
| 2 | 2,0 | 0,5 | 1,0 | 0,5 |
| 8 | 0,8 | 0,4 | 0,3 | 1,2 |

C mất bao nhiêu thì D được bấy nhiêu: 0,5 đến thời điểm 2, và 1,2 đến thời điểm 8. Vậy $n_\mathrm{C} + n_\mathrm{D}$ giữ ở 1,5. Với tổng thứ hai, hãy thử $n_\mathrm{A} + b\,n_\mathrm{B} + d\,n_\mathrm{D}$. Lúc đầu nó là 4. Ở thời điểm 2, nó nói $2 + 0{,}5b + 0{,}5d = 4$, nên $b + d = 4$. Ở thời điểm 8, nó nói $0{,}8 + 0{,}4b + 1{,}2d = 4$, nên $b + 3d = 8$. Trừ đi thì $d = 2$ và $b = 2$. Nói bằng lời: A tính là một đơn vị, còn B và D mỗi thứ chứa hai đơn vị.

Bốn chất và hai tổng thì còn $4 - 2 = 2$ phản ứng, theo @eq:bal-count. Một phản ứng khớp không được làm thay đổi tổng nào. Nếu trong đó không có D thì tổng thứ nhất nói rằng cũng không có C, và tổng thứ hai cho 2A → B. Nếu trong đó không có A thì một D cần một C và một B: B + C → D.

Đây không phải là bộ duy nhất. 2A + C → D là tổng của hai phản ứng ấy, và nó để yên cả hai tổng. Vậy 2A → B cùng với 2A + C → D cũng khớp với các lượng chất. Các tổng không lựa chọn được. Các đường cong thì cho một gợi ý. Sau thời điểm 2, B ít dần đi. Với bộ thứ hai, chuyện ấy chỉ xảy ra khi B trở lại thành A. Với bộ thứ nhất thì phải như vậy, vì B được dùng hết trên đường đến D. Quả thật chúng tôi đã vẽ các đường cong bằng bộ thứ nhất.
:::

::: hint exr:bal-how-large
Viết hai hàng là $p_1, p_2, p_3$ và $q_1, q_2, q_3$. Hãy thử xem $\nu_1 = p_2q_3 - p_3q_2$, $\nu_2 = p_3q_1 - p_1q_3$, $\nu_3 = p_1q_2 - p_2q_1$ có cho không ở cả hai hàng không.
:::

::: answer exr:bal-how-large
(a) Mỗi số là hiệu của hai tích, và mỗi tích không lớn hơn $a^2$. (b) Giới hạn là 100, còn các số thật là 4, 5 và 4. (c) Sáu tích, ba tích có dấu cộng và ba tích có dấu trừ. (d) Vào khoảng $10^{20}$. Cái bảng gần như trống, và các số có những ước chung lớn.
:::

::: solution exr:bal-how-large
(a) Đưa ba số của phần gợi ý vào hàng thứ nhất: $p_1p_2q_3 - p_1p_3q_2 + p_2p_3q_1 - p_1p_2q_3 + p_1p_3q_2 - p_2p_3q_1$. Tất cả giản ước hết. Hàng thứ hai cũng thế. Không số nào trong bảng âm và không số nào lớn hơn $a$, nên mỗi tích nằm giữa 0 và $a^2$. Hiệu của hai tích như thế nằm giữa $-a^2$ và $a^2$. Nếu các số có ước chung thì chia cho nó chúng còn nhỏ hơn nữa. (Nếu cả ba số bằng không thì một hàng là bội của hàng kia, và có hai số tự do.)

(b) Các hàng là P: $4, 0, 4$ và S: $0, 8, 10$. Số lớn nhất trong bảng là 10, nên giới hạn là 100. Công thức cho $0 \cdot 10 - 4 \cdot 8 = -32$, rồi $4 \cdot 0 - 4 \cdot 10 = -40$, rồi $4 \cdot 8 - 0 = 32$. Chia cho 8: $\ce{4P4 + 5S8 -> 4P4S10}$. Vậy giới hạn ấy đúng, và còn xa.

(c) Với ba nguyên tố, mỗi số là tổng của sáu tích, mỗi tích gồm ba số trong bảng, ba tích có dấu cộng và ba tích có dấu trừ. (Nó được gọi là định thức.) Vậy nó nằm giữa $-3a^3$ và $3a^3$.

(d) Với tám nguyên tố, cũng cách đếm ấy cho $8!/2 = 20\,160$ tích có dấu cộng, mỗi tích có tám thừa số. Số lớn nhất trong bảng là 96. Vậy giới hạn là $20\,160 \times 96^8 = 1{,}5 \times 10^{20}$. Đáp án thật là 1879. Trong @fig:bal-long-table, hơn một nửa các số là số không, và một số không là đủ để làm mất cả một tích. Phần lớn các số khác là 1, 2 hay 4 chứ không phải 96. Và cuối cùng bạn còn chia cho ước chung. Một giới hạn như thế thì chắc chắn mà vô dụng. Nó nói rằng các số không thể lớn vô cùng. Nó không nói chúng lớn bao nhiêu.
:::

::: hint exr:bal-two-loops
Trong phản ứng thứ tư không có $\ce{O2}$, và trong phản ứng thứ năm không có $\ce{NH3}$. Nhân hai phản ứng đầu với những số nào thì $\ce{O2}$ giản ước hết, và với những số nào thì $\ce{NH3}$ giản ước hết?
:::

::: answer exr:bal-two-loops
Ba. Phản ứng thứ tư là $-\tfrac32$ lần phản ứng thứ nhất cộng $\tfrac52$ lần phản ứng thứ hai. Phản ứng thứ năm là một nửa phản ứng thứ nhất trừ một nửa phản ứng thứ hai.
:::

::: solution exr:bal-two-loops
*Bằng các nguyên tử.* Sáu chất là $\ce{NH3}$, $\ce{O2}$, $\ce{NO}$, $\ce{N2}$, $\ce{NO2}$ và $\ce{H2O}$, và các nguyên tố là N, H và O. Hạng là 3, vì $\ce{N2}$ chỉ có N, $\ce{O2}$ chỉ có O, còn $\ce{H2O}$ đem H đến. Vậy nhiều nhất là $6 - 3 = 3$ phản ứng độc lập.

*Bằng các phản ứng.* Theo thứ tự các chất vừa nêu, hai cột đầu là $(-4, -5, 4, 0, 0, 6)$ và $(-4, -3, 0, 2, 0, 6)$.

$\ce{O2}$ giản ước hết nếu bạn lấy $-3$ lần cột thứ nhất và 5 lần cột thứ hai. Được $(12 - 20,\ 0,\ -12,\ 10,\ 0,\ -18 + 30) = (-8, 0, -12, 10, 0, 12)$, tức là hai lần phản ứng thứ tư. $\ce{NH3}$ giản ước hết nếu bạn lấy cột thứ nhất trừ cột thứ hai: $(0, -2, 4, -2, 0, 0)$, tức là hai lần phản ứng thứ năm.

Chỉ phản ứng thứ ba có $\ce{NO2}$, nên không thể tạo ra nó từ hai phản ứng đầu. Phản ứng thứ nhất có $\ce{NO}$ mà không có $\ce{N2}$, phản ứng thứ hai có $\ce{N2}$ mà không có $\ce{NO}$, nên chúng không phải là bội của nhau. Vậy còn lại ba phản ứng độc lập, đúng con số lúc nãy. Năm mũi tên trừ ba mũi tên độc lập là hai vòng khép kín.

Mỗi vòng là một món quà. Nhiệt của phản ứng thứ tư và thứ năm suy ra được từ ba phản ứng đầu mà không cần đo. Nếu có ai vẫn đo chúng thì đó là một phép thử. Gọi $H_1$ đến $H_5$ là nhiệt của một lần phản ứng, thì phải được $H_5 = \tfrac12(H_1 - H_2)$. Nếu không được, một trong các số ấy sai. Cái bảng không nói số nào.
:::
