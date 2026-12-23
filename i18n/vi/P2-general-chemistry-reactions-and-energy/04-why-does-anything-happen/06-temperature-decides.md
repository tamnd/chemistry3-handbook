---
title: Khi nhiệt độ quyết định
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/06-temperature-decides.md
source_hash: 60e531e3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tảng đá vôi nằm trên đồi. Nó đã là đá vôi suốt hàng triệu năm, qua bao mùa hè nóng và mùa đông lạnh. Rồi người ta đưa nó vào một lò nung ở 1000 °C, và hôm sau chỉ còn một cục trắng, nhẹ hơn. Cục ấy là vôi sống, còn carbon dioxide đã bay lên ống khói. Từ ngọn đồi đến lò nung, phương trình không đổi. Nhiệt độ thì đổi.

## Bốn trường hợp {#sec:why-four-cases}

Trong $\Delta G = \Delta H - T\,\Delta S$, nhiệt độ chỉ nhân vào một trong hai số hạng. Ở nhiệt độ thấp, $T\,\Delta S$ nhỏ, và dấu của $\Delta H$ quyết định. Ở nhiệt độ cao, $T\,\Delta S$ lớn, và dấu của $\Delta S$ quyết định. Khi cả hai cùng đòi một chiều thì tăng nhiệt độ cũng chẳng đổi được gì. Khi chúng đòi hai chiều khác nhau thì đến một chỗ nào đó câu trả lời đổi. Hai đại lượng, mỗi đại lượng có hai dấu, làm thành bốn trường hợp, và @fig:why-four-cases có một phản ứng cho mỗi trường hợp.

::: figure fig:why-four-cases {fig=p2-04-four-cases width=1}
Bốn phản ứng, và $\Delta G^\circ$ của mỗi phản ứng theo nhiệt độ, tính từ bảng [@wagman1968] với $\Delta H^\circ$ và $\Delta S^\circ$ không đổi. Chỗ nào đường thẳng nằm trong phần tô bóng, dưới số không, thì phản ứng có thể tự xảy ra. Bốn đồ thị có thang khác nhau.
:::

- Hydrogen peroxide phân huỷ thành nước và oxygen. Nó toả nhiệt và sinh ra khí. Phản ứng có thể tự xảy ra ở mọi nhiệt độ.
- Đá vôi thu nhiệt và sinh ra khí. Nó cần nhiệt độ cao.
- Nitơ và hydrogen tạo thành ammonia. Phản ứng toả nhiệt, và bốn mol khí còn lại hai. Nó cần nhiệt độ thấp.
- Oxygen biến thành ozone. Nó thu nhiệt, và ba mol khí còn lại hai. Việc này không tự xảy ra ở nhiệt độ nào cả. Ozone tạo thành ở chỗ có thứ khác thúc đẩy biến đổi, như tia lửa điện hay ánh sáng tử ngoại.

Nhiều người nghĩ rằng đun nóng thì phản ứng nào cũng đi xa hơn. Trường hợp thứ ba cho thấy điều đó sai. Ammonia nóng phân huỷ thành các đơn chất. Đun nóng làm phản ứng nhanh hơn, nhưng đó là chuyện khác, và Chương 6 nói về nó.

## Câu trả lời đổi ở đâu {#sec:why-turning-point}

::: derivation der:why-turning-temperature (Nhiệt độ đổi chiều)
Giả sử $\Delta H$ và $\Delta S$ không thay đổi theo nhiệt độ. Câu trả lời đổi ở chỗ $\Delta G$ bằng không, nên
$$ 0 = \Delta H - T\,\Delta S, \qquad T = \frac{\Delta H}{\Delta S}. $$ {#eq:why-turning-temperature}
Nếu $\Delta H$ và $\Delta S$ cùng dấu thì nhiệt độ này dương, và đường thẳng đi qua số không ở đó. Nếu chúng trái dấu, công thức cho một số âm. Theo kelvin không có nhiệt độ nào như thế, và câu trả lời không bao giờ đổi.
:::

::: lean der:why-turning-temperature
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng $\Delta G$ bằng không ở $\Delta H/\Delta S$ và không ở nhiệt độ nào khác. Nếu entropy tăng thì $\Delta G$ âm ở phía trên nhiệt độ này, và chỉ ở đó. Nếu entropy giảm thì $\Delta G$ âm ở phía dưới nhiệt độ này, và chỉ ở đó. Nếu $\Delta H$ và $\Delta S$ trái dấu thì $\Delta G$ giữ nguyên dấu ở mọi nhiệt độ trên 0 K. Lean coi như đã cho trước rằng $\Delta H$ và $\Delta S$ không thay đổi theo nhiệt độ.
:::

Bạn đã biết một nhiệt độ như vậy. Với nước đá nó là $6007/21{,}99 = 273{,}2$ K, nhiệt độ nóng chảy. Bây giờ đến lượt đá vôi.

::: example ex:why-limestone (Lò nung vôi phải nóng đến đâu?) {assume="constant-H-S"}
Phản ứng là
$$ \ce{CaCO3(cr, \text{calcite}) -> CaO(cr) + CO2(g)}. $$
Với bảng ở 25 °C [@wagman1968],
$$ \Delta H^\circ = (\qty{-635.09}{} - \qty{393.51}{} + \qty{1206.92}{})\ \unit{kJ/mol} = \qty{178.32}{kJ/mol}, $$
và @sec:why-standard-entropies đã tìm được $\Delta S^\circ = \qty{160.6}{J/(mol K)}$. Với đá vôi trên đồi, ở 25 °C,
$$ \Delta G^\circ = \qty{178.32}{kJ/mol} - \qty{298.15}{K} \times \qty{0.1606}{kJ/(mol K)} = \qty{130.4}{kJ/mol}. $$
Đá vôi vẫn là đá vôi. Câu trả lời đổi ở
$$ T = \frac{\qty{178.32}{kJ/mol}}{\qty{0.1606}{kJ/(mol K)}} = \qty{1110}{K}, $$
tức là khoảng 840 °C.
:::

Kết quả này tốt đến đâu? Chúng ta đã dùng các giá trị ở 25 °C cho một lò nung đỏ rực. Người ta cũng đã đo nhiệt dung của ba chất lên đến nhiệt độ cao, và một bảng làm từ các số đo ấy có $\Delta G^\circ$ ở 1100 K và ở 1200 K [@stern1969]. Giữa hai nhiệt độ này, nó đi qua số không ở gần 1158 K. Lại có một phép thử trực tiếp: một phòng thí nghiệm nung đá vôi trong một bình kín làm riêng cho việc đó, và đọc áp suất của khí. Trong các phép đo của Johnston, theo một báo cáo về lò nung, áp suất ấy đạt một atmosphere ở 898 °C, tức là 1171 K [@emley1913, page 12].

Vậy ước lượng từ hai con số ở nhiệt độ phòng thấp hơn 5 phần trăm. Để nhìn qua lần đầu thì thế là đủ tốt, và @fig:why-limestone-turn cho thấy vì sao. Các điểm của bảng tốt hơn nằm gần như ngay trên đường thẳng của ta. Chúng rời nó rất chậm, vì $\Delta H$ và $\Delta S$ đều thay đổi chút ít, và trong $\Delta G$ hai thay đổi ấy bù trừ nhau một phần.

::: figure fig:why-limestone-turn {fig=p2-04-limestone-turn width=1}
Nung vôi. Đường thẳng có $\Delta H^\circ$ và $\Delta S^\circ$ không đổi và đi qua số không ở 1110 K. Các chấm đến từ nhiệt dung đo được [@stern1969]. Vạch ở 1171 K là phép đo trực tiếp. Dải màu cho biết các lò trong một báo cáo năm 1913 nóng đến đâu ở bên trong [@emley1913].
:::

Người viết báo cáo ấy cũng đã đến thăm các lò vôi ở Hoa Kỳ và ghi nhiệt độ bên trong nhiều lò: từ khoảng 1000 °C đến khoảng 1425 °C. Tất cả đều cao hơn nhiệt độ đổi chiều. Lò phải nóng hơn giới hạn ấy, vì nhiệt còn phải vào được đến giữa mỗi viên đá trong một thời gian chấp nhận được.

Hãy dùng giới hạn này cho cẩn thận. Nó dành cho carbon dioxide ở 1 bar. Nếu luồng gió của ống khói cuốn khí đi, áp suất của khí thấp hơn, mỗi phân tử có chỗ rộng hơn, và đá vôi phân huỷ được cả ở nhiệt độ thấp hơn. Vậy ống khói không chỉ để dẫn khói đi. Nó còn giúp đá vôi phân huỷ.

## Một chất khí ở lưng chừng {#sec:why-half-way}

Khí $\ce{NO2}$ màu nâu ghép đôi thành $\ce{N2O4}$, một chất không màu. Biến đổi ngược lại thu nhiệt và từ một mol khí làm ra hai mol:
$$ \ce{N2O4(g) -> 2 NO2(g)}. $$
Bảng cho $\Delta H^\circ = \qty{57.20}{kJ/mol}$ và $\Delta S^\circ = \qty{175.8}{J/(mol K)}$. Câu trả lời đổi ở 325 K, tức là 52 °C, bằng nhiệt độ của nước nóng từ vòi. Khí này độc, nên phòng thí nghiệm hàn kín nó trong một ống thuỷ tinh, và đây không phải là việc của nhà bếp. Ống có màu nhạt trong nước đá và nâu sẫm trong nước nóng. Nó đổi đi đổi lại bao nhiêu lần cũng được. @fig:why-n2o4-turn có đường thẳng ấy.

::: figure fig:why-n2o4-turn {fig=p2-04-n2o4-turn width=0.9}
$\Delta G^\circ$ của $\ce{N2O4}$ khi tách thành hai $\ce{NO2}$. Dưới 325 K các cặp đôi có lợi thế, trên đó là các phân tử đơn. Màu chỉ là phác hoạ, không phải phép đo.
:::

Nhưng ở đây có điều gì không ổn. Ở 25 °C, $\Delta G^\circ$ là +4,78 kJ/mol. Nó lớn hơn không, nên đáng ra $\ce{N2O4}$ không được tách. Vậy mà ống ở 25 °C có màu nâu, tức là một phần đã tách. Lối ra lại là vòng tròn nhỏ. $\Delta G^\circ$ so $\ce{N2O4}$ tinh khiết ở 1 bar với $\ce{NO2}$ tinh khiết ở 1 bar, còn trong ống là một hỗn hợp. Chương sau hỏi một biến đổi như thế đi được bao xa rồi mới dừng.

## Chiếc nhẫn đáng ra phải là ruột bút chì {#sec:why-diamond}

::: example ex:why-diamond (Viên kim cương trên chiếc nhẫn)
Kim cương và graphite đều là carbon:
$$ \ce{C(cr, \text{diamond}) -> C(cr, \text{graphite})}. $$
Bảng cho [@wagman1968]
$$ \Delta H^\circ = \qty{-1.90}{kJ/mol}, \qquad \Delta S^\circ = (\qty{5.74}{} - \qty{2.38}{})\ \unit{J/(mol K)} = \qty{3.36}{J/(mol K)}. $$
Ở 25 °C, tích $T\,\Delta S^\circ$ là \qty{1.00}{kJ/mol}, và
$$ \Delta G^\circ = \qty{-1.90}{kJ/mol} - \qty{1.00}{kJ/mol} = \qty{-2.90}{kJ/mol}. $$
Nhiệt và entropy cùng đòi một chiều. Ở áp suất 1 bar, kim cương có thể tự biến thành graphite, ở mọi nhiệt độ.
:::

Không người bán nữ trang nào nói với bạn điều này, và cũng chẳng ai cần nói. Viên kim cương trên chiếc nhẫn vẫn là kim cương lâu hơn thời gian mà bất kì ai đợi được. Dấu của $\Delta G$ cho biết bên nào của ngọn đồi thấp hơn. Nó không cho biết ngọn đồi ở giữa cao bao nhiêu. Trong @fig:why-diamond-ledger, phần ấy mang một dấu hỏi, và Chương 6 sẽ trả lời.

::: figure fig:why-diamond-ledger {fig=p2-04-diamond-ledger width=0.9}
Kim cương nằm cao hơn graphite 2,90 kJ/mol ở 25 °C và 1 bar. Bảng biết hai mức ấy. Nó không biết gì về bức tường ở giữa.
:::

::: check chk:temperature-decides
1. Một phản ứng có $\Delta H = \qty{-50}{kJ/mol}$ và $\Delta S = \qty{-100}{J/(mol K)}$. Nó có thể tự xảy ra ở những nhiệt độ nào?
2. Với hydrogen peroxide, một bạn tính được nhiệt độ đổi chiều là −1559 K. Con số này nói gì về phản ứng?
3. Ammonia tạo thành với $\Delta H^\circ = \qty{-92.22}{kJ/mol}$ và $\Delta S^\circ = \qty{-198.75}{J/(mol K)}$ cho hai mol. Câu trả lời đổi ở đâu? Vì sao một nhà máy vẫn muốn thiết bị phản ứng nóng?
4. Một lò nung đá vôi ngoài trời, nơi không khí có ít carbon dioxide. Đá bắt đầu phân huỷ ở dưới hay trên 1171 K?
:::
