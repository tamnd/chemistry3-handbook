---
title: Một trạm chung cho tất cả
source: content/P2-general-chemistry-reactions-and-energy/03-where-does-the-heat-come-from/05-formation.md
source_hash: 7eb4fc5a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn lại một phương trình, phương trình của ngọn lửa bếp ga: $\ce{CH4 + 2O2 -> CO2 + 2H2O}$. Hai vế của nó có gì chung? Các phân tử thì khác, và ngay cả số phân tử cũng có thể thay đổi. Nhưng các nguyên tử thì vẫn thế, đúng những loại ấy với đúng những số lượng ấy. Một phương trình đã cân bằng hứa với ta điều đó.

Vậy trên con đường giữa hai vế bất kì có một trạm không bao giờ sai. Hãy tháo rời mọi thứ thành đơn chất: carbon ở dạng graphite, hydrogen và oxygen ở thể khí. Rồi lắp các chất mới từ chúng. @fig:hea-formation-route làm việc này cho ngọn lửa. Ở giữa đường không thừa thứ gì và cũng không thiếu thứ gì, vì phương trình đã cân bằng.

::: figure fig:hea-formation-route {fig=p2-03-formation-route width=1}
Hai con đường từ methane đến những gì bay ra khỏi ngọn lửa của nó. Đường phía trên đi qua các đơn chất. Một nguyên tử carbon ở đây thay cho graphite, vốn là một chất rắn trải dài không có điểm dừng. Đây chỉ là con đường trên giấy: không ngọn lửa nào cháy theo lối ấy.
:::

Đường phía trên cần hai con số, mỗi mũi tên một số. Và cái lợi nằm ở đây. Tháo methane thành các đơn chất là việc ngược lại của việc tạo ra nó từ các đơn chất. Vậy với mỗi chất bạn chỉ cần một con số: biến thiên enthalpy khi nó hình thành từ các đơn chất. Đo một lần, ghi vào bảng, và mọi phản ứng có chất ấy đều dùng được.

::: definition def:hea-formation (Enthalpy tạo thành) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Enthalpy tạo thành** $\Delta_\mathrm{f}H^\circ$ của một chất là $\Delta H^\circ$ của phản ứng tạo ra một mol chất ấy, và không tạo ra gì khác, từ các đơn chất. Mỗi chất ở trạng thái chuẩn của nó, và mỗi đơn chất ở dạng bền ở 25 °C. Đơn vị là kJ/mol.
:::

Các bảng có một ngoại lệ. Phosphorus (photpho) được nhận số không ở dạng phosphorus trắng, dù đó không phải là dạng bền nhất [@wagman1968, Introduction].

Bạn đã biết hai giá trị như thế. Hydrogen cháy thành nước lỏng có $-285{,}83$ kJ/mol, và carbon cháy thành carbon dioxide có $-393{,}51$ kJ/mol. Chúng vừa là nhiệt của sự cháy, vừa là enthalpy tạo thành.

Một đơn chất tạo ra từ chính nó thì chẳng có gì xảy ra. Vì vậy $\Delta_\mathrm{f}H^\circ$ của khí oxygen bằng không, của graphite cũng vậy. Điều này không có nghĩa là oxygen không có năng lượng. Các đơn chất là mực nước biển của ta. Ta tính mọi độ cao từ đó, và vì các đơn chất bị triệt tiêu trong mọi phương trình đã cân bằng, không kết quả nào phụ thuộc vào cách chọn này. Chỉ dạng bền mới được nhận số không. Ozone cũng là một đơn chất, nhưng giá trị của nó là $+142{,}7$ kJ/mol.

## Sản phẩm trừ chất phản ứng {#sec:hea-products-minus-reactants}

Bây giờ ta biến con đường ấy thành một công thức. Chương 1 đã gán cho mỗi chất J một số $\nu_\mathrm{J}$ trong phương trình: dương với chất hình thành, âm với chất bị dùng hết.

::: derivation der:hea-formation (Tính một phản ứng từ các giá trị trong bảng) {lean="none: một tổng gồm hai phần, còn phần vật lí nằm trong định luật Hess"}
Cho phản ứng xảy ra với độ tiến triển một mol.

*Bước thứ nhất, đi xuống các đơn chất.* Một chất phản ứng J có $\nu_\mathrm{J}$ âm, và có $-\nu_\mathrm{J}$ mol của nó bị tháo rời. Tạo ra một mol thì cần $\Delta_\mathrm{f}H^\circ_\mathrm{J}$. Tháo nó ra thì dấu ngược lại. Vậy bước này có
$$ \Delta H^\circ_1 = \sum_\text{chất phản ứng} (-\nu_\mathrm{J})\,(-\Delta_\mathrm{f}H^\circ_\mathrm{J}) = \sum_\text{chất phản ứng} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$
*Bước thứ hai, đi lên các sản phẩm.* Mỗi sản phẩm hình thành $\nu_\mathrm{J}$ mol, từ các đơn chất của bước thứ nhất:
$$ \Delta H^\circ_2 = \sum_\text{sản phẩm} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$
Phương trình đã cân bằng, nên những đơn chất mà bước thứ nhất để lại đúng là những đơn chất mà bước thứ hai cần. Hai bước cộng lại thành phản ứng, và theo định luật Hess, enthalpy của chúng cũng cộng lại:
$$ \Delta H^\circ = \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$ {#eq:hea-formation}
:::

Với các dấu của $\nu_\mathrm{J}$, công thức này nói: cộng các sản phẩm lại, rồi trừ đi các chất phản ứng. Ở các mục trước ta đã lặng lẽ dùng nó. Bây giờ hãy thử với ngọn lửa.

::: example ex:hea-methane (Ngọn lửa bếp ga, tính từ bảng)
Với \ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}, bảng cho \qty{-393.51}{kJ/mol} với carbon dioxide, \qty{-285.83}{kJ/mol} với nước lỏng, \qty{-74.81}{kJ/mol} với methane, và số không với oxygen. Bao nhiêu nhiệt thoát ra?
$$ \Delta H^\circ = \qty{-393.51}{kJ/mol} + 2 \times (\qty{-285.83}{kJ/mol}) - (\qty{-74.81}{kJ/mol}) = \qty{-890.36}{kJ/mol}. $$
Mỗi mol methane cho ra 890 kJ, nếu nước cuối cùng ở thể lỏng.
:::

@fig:hea-methane-ladder vẽ cũng những con số ấy thành độ cao. Phần lớn nhiệt thuộc về hai bậc ở bên phải, tức là về carbon và hydrogen khi gặp oxygen. Methane bắt đầu thấp hơn các đơn chất của nó một chút, nên nó cho ít hơn chúng một chút.

::: figure fig:hea-methane-ladder {fig=p2-03-methane-ladder width=0.8}
Ngọn lửa methane, bên trái đi thẳng, bên phải đi qua các đơn chất. $\Delta H^\circ$ theo kJ/mol ở 25 °C, đúng tỉ lệ [@wagman1968].
:::

## Cái bảng ấy trông thế nào {#sec:hea-the-table}

@fig:hea-formation-bars cho thấy hai mươi hàng của bảng. Phần lớn hợp chất nằm dưới các đơn chất của chúng, và khi chúng hình thành thì nhiệt đã thoát ra. Một vài chất nằm trên. Muốn tạo ra nitrogen dioxide hay ethyne (axetilen) từ các đơn chất, bạn phải bỏ năng lượng vào.

::: figure fig:hea-formation-bars {fig=p2-03-formation-table-bars width=1}
Hai mươi enthalpy tạo thành ở 25 °C [@wagman1968]. Vài chất quen thuộc không vừa trang giấy: calcite, $\ce{CaCO3}$, có $-1207$ kJ/mol, còn aluminium oxide (nhôm oxit), $\ce{Al2O3}$, có $-1676$ kJ/mol.
:::

Ethyne là khí của đèn hàn. Khi nó cháy, carbon và hydrogen của nó cho đúng những gì chúng sẽ cho nếu là đơn chất, và 227 kJ mà ai đó đã bỏ vào lúc điều chế nó cũng ra theo, cộng thêm lên trên. Đó là một lí do khiến ngọn lửa của nó nóng đến thế.

::: pitfall pit:hea-above-zero (Nằm trên số không không có nghĩa là tự phân huỷ)
Kim cương nằm trên graphite, vậy mà nó vẫn là kim cương. Cái bảng cho biết các đơn chất nằm thấp hơn bao xa. Nó không cho biết một chất đi đến đó nhanh thế nào, hay có đi đến đó không. Cũng vậy, nằm thấp không làm cho một chất trở nên trơ: ethanol nằm ở $-278$ kJ/mol mà vẫn cháy tốt, vì carbon dioxide và nước còn nằm thấp hơn nữa.
:::

## Các con số đến từ đâu {#sec:hea-where-numbers-come-from}

Trong một nhiệt lượng kế ở 25 °C, graphite và hydrogen không biến thành methane. Vậy phải tìm con số $-74{,}81$ theo chiều ngược lại. Một phòng thí nghiệm đốt methane và đo nhiệt, rồi bạn giải @eq:hea-formation để tìm con số duy nhất chưa biết. Thế thì ví dụ ngọn lửa bếp ga của ta đã đi một vòng tròn: ta lấy ra đúng cái mà ai đó đã bỏ vào.

Cái lợi đến với những phản ứng chưa ai đo. Một bảng có 100 chất thì có 100 con số, và với các chất ấy ta viết được hàng nghìn phương trình đã cân bằng. Mọi phép đo nhiệt từ thời Hess đến nay đã đem lại cho ta điều đó. Đằng sau mỗi hàng là một chuỗi phép đo. Những người làm ra bảng của ta đã quay về các bài báo gốc và dùng cùng những giá trị phụ trợ trong mọi chuỗi [@wagman1968, Introduction]. Nhờ vậy một tổng không phụ thuộc vào con đường bạn đi trong bảng.

Nhưng họ đã cố ý làm cho nó như thế, nên đây không phải là một phép thử. Muốn thử, bạn cần một con số đến từ một loại dụng cụ khác. @sec:ele-two-tables đem các giá trị nhiệt so với một vôn kế, và chúng khớp nhau.

Một chuỗi phép đo cũng truyền cả sai số của nó đi. Bảng không cho độ không đảm bảo của từng giá trị. Nó nói rằng độ không đảm bảo tổng cộng thường nằm giữa 2 và 20 đơn vị của chữ số cuối. Bảng in theo kilôcalo, với $-17{,}88$ kcal/mol cho methane, và ở đó một đơn vị là 0,01 kcal, tức 0,042 kJ. Vậy con số $-74{,}81$ của ta có độ không đảm bảo vào khoảng 0,08 đến 0,8 kJ/mol. Và nếu bạn cần chữ số cuối, đừng trộn hàng của hai bảng khác nhau trong một tổng.

## Nhiên liệu nào cho nhiều nhất? {#sec:hea-fuels}

Với một nhà hoá học, mol là một thước đo công bằng. Người lái xe hay người nấu bếp thì trả tiền theo cân nặng.

::: example ex:hea-ethanol (Cồn trong bếp cồn)
Ethanol cháy theo \ce{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}. Một gam cho bao nhiêu nhiệt? Bảng cho \qty{-277.69}{kJ/mol} với ethanol lỏng, nên
$$ \Delta H^\circ = 2 \times (\qty{-393.51}{kJ/mol}) + 3 \times (\qty{-285.83}{kJ/mol}) - (\qty{-277.69}{kJ/mol}) = \qty{-1366.82}{kJ/mol}. $$
Một mol nặng \qty{46.069}{g}. Mỗi gam ethanol cho ra
$$ \frac{\qty{1366.82}{kJ/mol}}{\qty{46.069}{g/mol}} = \qty{29.67}{kJ/g}. $$
:::

@fig:hea-fuels đặt nó cạnh năm nhiên liệu khác. Hydrogen dẫn đầu rất xa, vì các nguyên tử của nó quá nhẹ. (Nó cũng là một chất khí cần một bình chứa to và nặng, mà cái thanh trong hình không biết điều đó.) Những nhiên liệu còn lại theo một quy tắc. Hãy so octane với ethanol. Trong phân tử ethanol đã có sẵn một nguyên tử oxygen. Nguyên tử ấy làm nó nặng thêm. Và nó đã liên kết với carbon và hydrogen rồi, nên phần nhiệt của nó đã toả ra từ trước khi bạn mua nhiên liệu. Có thể nói ethanol là một nhiên liệu đã cháy sẵn một phần. Gỗ có nhiều oxygen hơn nữa, và cho ít nhiệt hơn nữa.

::: figure fig:hea-fuels {fig=p2-03-fuels-per-gram width=0.8}
Nhiệt của mỗi gam nhiên liệu, khi sản phẩm là nước lỏng. Octane đại diện cho xăng, vốn là hỗn hợp của nhiều chất lỏng như thế. Năm giá trị đầu là tính ra, từ [@wagman1968], riêng octane từ [@nistoctane2026]. Gỗ vân sam thì được đốt trong một nhiệt lượng kế kín: 18,7 ± 0,4 kJ/g [@xu2022, table 1].
:::

Oxygen của không khí không nằm trên bàn cân này. Ngọn lửa của một gam methane còn lấy vào 4 g oxygen, và không có chỗ oxygen ấy thì cái thanh bằng không.

::: check chk:formation
1. Chất nào trong số này có $\Delta_\mathrm{f}H^\circ = 0$ ở 25 °C: $\ce{N2(g)}$, $\ce{O3(g)}$, $\ce{Fe(s)}$, $\ce{H(g)}$, kim cương, $\ce{Br2(l)}$?
2. Viết phương trình ứng với $\Delta_\mathrm{f}H^\circ$ của ethanol lỏng.
3. Đá vôi biến thành vôi sống trong lò nung: $\ce{CaCO3(s) -> CaO(s) + CO2(g)}$. Bảng cho $-1206{,}92$; $-635{,}09$ và $-393{,}51$ kJ/mol. Lò cần nhiệt cho chính phản ứng, hay chỉ cần để nóng lên?
4. Methanol (metanol), $\ce{CH3OH(l)}$, có $\Delta_\mathrm{f}H^\circ = -238{,}66$ kJ/mol. Trước hết hãy đoán xem thanh của nó đứng ở đâu trong @fig:hea-fuels, rồi hãy tính.
5. Một học sinh viết cho hydrogen khi cháy: $\Delta H^\circ = 0 + 0 - (-285{,}83) = +285{,}83$ kJ/mol. Hãy tìm chỗ sai. Làm sao bạn ấy có thể thấy ra mà không cần bảng nào?
:::

Cái bảng trả lời câu "bao nhiêu" cho mọi phản ứng mà các chất đều có trong đó. Nó không trả lời câu "tại sao". Tại sao carbon dioxide và nước nằm thấp đến thế, còn methane và oxygen lại cao đến thế? Muốn thấy điều đó, ta phải đi sâu hơn các đơn chất, xuống đến chính các nguyên tử.
