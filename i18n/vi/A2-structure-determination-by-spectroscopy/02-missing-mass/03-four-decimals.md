---
title: Bốn chữ số thập phân
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/03-four-decimals.md
source_hash: 183a28d9
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cộng một không phải là hai {#sec:mas-not-a-count}

Nếu nguyên tử được xếp từ những viên gạch nặng đúng một đơn vị, thì mọi khối lượng đều là số nguyên, và chương này sẽ hết ở đây. Thật ra không phải vậy. Dưới đây là khối lượng của những đồng vị nhẹ mà bạn cần nhiều nhất, tính bằng u [@nistisotopes2015].

| Đồng vị | Khối lượng, u | Cao hơn hay thấp hơn số nguyên, phần nghìn |
| --- | --- | --- |
| ¹H | 1,007825 | cao hơn 7,8 |
| ¹²C | 12 | 0 |
| ¹⁴N | 14,003074 | cao hơn 3,1 |
| ¹⁶O | 15,994915 | thấp hơn 5,1 |
| ¹⁹F | 18,998403 | thấp hơn 1,6 |
| ³²S | 31,972071 | thấp hơn 27,9 |
| ³⁵Cl | 34,968853 | thấp hơn 31,1 |

Carbon là đúng 12, vì người ta đã chọn như thế (@def:iso-atomic-mass-unit). Với các đồng vị khác thì không ai được chọn. Sáu proton, sáu neutron và sáu electron nặng 12,0989 u nếu bạn cân từng hạt một. Gộp lại thành một nguyên tử carbon, chúng nặng 12. Khi một hạt nhân hình thành, nó toả ra năng lượng, và năng lượng ấy có khối lượng. Mỗi hạt nhân toả ra một lượng khác nhau. Vì thế mỗi đồng vị có một phần lẻ nhỏ của riêng mình, và @fig:mas-not-a-count cho thấy các phần lẻ ấy.

::: figure fig:mas-not-a-count {fig=a2-02-mass-is-not-a-count width=1}
Mỗi đồng vị cách số nguyên của nó bao xa. Hydrogen ở trên, oxygen và chlorine ở dưới, còn carbon nằm đúng trên vạch theo quy ước. Số liệu: [@nistisotopes2015].
:::

Đó là một món quà. Nếu mọi phần lẻ đều bằng không thì không thể nhờ cân mà phân biệt propane với carbon dioxide. Nhưng propane có tám nguyên tử hydrogen, và mỗi nguyên tử thêm vào 7,8 phần nghìn. Carbon dioxide có hai nguyên tử oxygen, và mỗi nguyên tử bớt đi 5,1. Vậy phần thập phân của một khối lượng là dấu vết của các nguyên tử có trong đó.

## Khối lượng của một ion {#sec:mas-exact-mass}

::: definition def:mas-exact-mass (Khối lượng chính xác) {lean="none: định nghĩa của một tổng"}
**Khối lượng chính xác** của một phân tử hay một ion là tổng khối lượng các nguyên tử của nó, mỗi nguyên tử lấy theo một đồng vị đã nói rõ. Nếu không nói gì thêm, đó là đồng vị phổ biến nhất của mỗi nguyên tố. Với ion dương thì trừ đi các electron bị thiếu.
:::

Một electron nặng 0,00055 u. Trông như chẳng là gì. Nhưng so với 44 u thì đó là 12,5 phần triệu, mà trong chương này ta sẽ phải tranh nhau từng năm phần triệu. Vậy hãy trừ nó đi. @fig:mas-electron tính tổng ấy cho carbon dioxide, còn bảng có đủ bốn khí.

::: figure fig:mas-electron {fig=a2-02-electron-counts width=1}
Khối lượng chính xác của ion $\ce{CO2^{.+}}$ dưới dạng một phép cộng ba dòng. Dòng cuối là một electron, và nó đáng kể.
:::

| Khí | Công thức | Khối lượng theo công thức, u | Khối lượng của ion, u |
| --- | --- | --- | --- |
| carbon dioxide | $\ce{CO2}$ | 43,9898 | 43,9893 |
| dinitrogen monoxide | $\ce{N2O}$ | 44,0011 | 44,0005 |
| ethanal | $\ce{C2H4O}$ | 44,0262 | 44,0257 |
| propane | $\ce{C3H8}$ | 44,0626 | 44,0621 |

Đây là bốn con số ở đầu chương. Nhiều bảng và nhiều chương trình in ra cột thứ ba. Thiết bị không bao giờ cân con số ấy. Nó cân ion, nên hãy so pic đo được với cột cuối, và hãy đọc kĩ tiêu đề cột trong một bảng do người khác làm.

## Số trung bình không ở đâu cả {#sec:mas-average}

Thế còn khối lượng mol trong bảng tuần hoàn? Đó là số trung bình trên các đồng vị của rất nhiều nguyên tử, mà trong một phân tử thì không có số trung bình nào. Với phân tử gồm carbon, hydrogen và oxygen, chỗ khác nhau là nhỏ: với ethanal, số trung bình là 44,053 còn ion là 44,026. Với bromine thì chỗ khác nhau đập ngay vào mắt.

::: figure fig:mas-average {fig=a2-02-average-is-nowhere width=1}
Trái: chloromethane. Phải: các ion phân tử của dibromomethane. Các đường gạch đứt là khối lượng mol. Số liệu đo: Empa, các bản ghi CH3CL và CH2BR2 của MassBank, CC BY; chúng tôi vẽ lại các cột từ các danh sách.
:::

Dibromomethane, $\ce{CH2Br2}$, có khối lượng mol 173,83 g/mol. Các ion phân tử của nó đứng ở 171,8514; 173,8489 và 175,8482. Ion ở giữa nằm gần số trung bình, và đó là tình cờ: hai đồng vị của bromine phổ biến gần như nhau, nên số trung bình rơi vào gần ion có mỗi đồng vị một nguyên tử. Hãy xem chloromethane, $\ce{CH3Cl}$, để thấy trường hợp thường gặp. Khối lượng mol của nó là 50,49 g/mol, còn các ion đứng ở 49,99 và 51,99. Ở 50,49 hoàn toàn không có gì.

Vậy hãy dùng khối lượng mol khi cân một thìa chất, và dùng khối lượng chính xác khi đọc phổ. Chương 3 biến những cặp hai và bộ ba này thành một manh mối riêng.

## Một bướu hay hai bướu {#sec:mas-resolving}

Có phải thiết bị nào cũng phân biệt được bốn khí không? Trong số liệu thô, một pic không phải là một vạch mảnh. Nó là một ngọn đồi, vì các ion cùng khối lượng không đến vào đúng cùng một thời điểm. Hai ngọn đồi đứng quá gần nhau thì nhập thành một.

::: definition def:mas-resolving-power (Năng suất phân giải khối) {lean="none: định nghĩa của một tỉ số"}
**Năng suất phân giải khối** của một máy đo phổ khối lượng là $R = m/\Delta m$. Ở đây $m$ là khối lượng của một pic, và $\Delta m$ là bề rộng của pic ở nửa chiều cao.
:::

Người ta còn dùng một định nghĩa thứ hai, với hai pic cạnh nhau có một thung lũng ở giữa [@wikipediaresolutionms2026]. Một giá trị của $R$ chẳng nói được mấy nếu không ai cho biết nó theo định nghĩa nào. Trong sách này ta luôn lấy bề rộng ở nửa chiều cao.

::: example ex:mas-four-gases (Hai khí ở 44)
Thiết bị cần năng suất phân giải bao nhiêu để cho thấy carbon dioxide và dinitrogen monoxide thành hai pic?

Hai ion nặng 43,98928 u và 44,00051 u. Chúng cách nhau 0,01123 u. Tính theo phần triệu của khối lượng, đó là
$$ \frac{\qty{0.01123}{}}{44} = 255 \times 10^{-6} , $$
tức 255 ppm. Trong chương này, ppm là một phần triệu của khối lượng, và nó không dính gì đến nồng độ.

Hai ngọn đồi cao bằng nhau bắt đầu có chỗ trũng ở giữa khi khoảng cách của chúng xấp xỉ bề rộng của chúng. Vậy $\Delta m$ không được lớn hơn 0,0112 u, và
$$ R = \frac{44}{\qty{0.0112}{}} = 3900 . $$

Một thiết bị có $R = 1000$ cho những pic rộng 0,044 u. Nó thấy một bướu duy nhất. Ethanal và propane cách nhau 0,036 u, và với chúng, năng suất phân giải khoảng 1200 là đủ.
:::

::: figure fig:mas-lens {fig=a2-02-four-under-the-lens width=1 interactive=resolve-slider}
Một hỗn hợp có số ion của bốn khí bằng nhau, nhìn qua ba thiết bị. Đây là kết quả tính, với những ngọn đồi hình chuông. Trên màn hình bạn có thể tăng năng suất phân giải và xem một bướu tách thành hai.
:::

## Không nét mà vẫn chính xác {#sec:mas-centre}

Thiết bị của Empa có năng suất phân giải 3000. Ở 44 u, pic của nó rộng 0,0147 u. Vậy sao danh sách lại ghi được 44,02619, với năm chữ số thập phân?

Hãy nghĩ đến một ngọn đồi trên bản đồ. Ngọn đồi có thể rộng cả kilômet, mà bạn vẫn nói được đỉnh của nó ở đâu, chỉ sai mười mét. Khi hàng nghìn ion làm thành một pic, ta biết tâm của pic chính xác hơn nhiều so với bề rộng của nó. Vậy có hai câu hỏi khác nhau. *Tôi có thấy hai pic cạnh nhau là hai không?* Đó là năng suất phân giải. *Tâm của pic cách giá trị đúng bao xa?* Đó là sai số của khối lượng, và ta ghi nó theo ppm:

$$ \Delta = \frac{m_\text{đo} - m_\text{tính}}{m_\text{tính}} \times 10^{6}\ \text{ppm} . $$ {#eq:mas-ppm}

::: example ex:mas-ppm (Có phải ethanal không?)
Bản ghi của ethanal có ion phân tử ở 44,02619. Hãy so nó với cả bốn khí ở đầu chương.

Ion của ethanal nặng 44,02567 u. Vậy
$$ \Delta = \frac{\qty{44.02619}{} - \qty{44.02567}{}}{\qty{44.02567}{}} \times 10^{6} = \frac{\qty{0.00052}{}}{\qty{44.02567}{}} \times 10^{6} = 12\ \text{ppm} . $$

Phép tính ấy cho cả ba khí còn lại:

| Ion | Khối lượng tính, u | $\Delta$ của khối lượng đo được, ppm |
| --- | --- | --- |
| $\ce{CO2^{.+}}$ | 43,98928 | +839 |
| $\ce{N2O^{.+}}$ | 44,00051 | +584 |
| $\ce{C2H4O^{.+}}$ | 44,02567 | +12 |
| $\ce{C3H8^{.+}}$ | 44,06205 | −814 |

Hầu hết các pic đã biết của thiết bị này lệch chưa đến 40 ppm. Nó không lệch đến 584 ppm. Vậy manh mối này loại ba trong bốn khí, và ethanal vẫn còn trong danh sách.
:::

Hãy để ý điều mà manh mối *không* nói. Một tổng khối lượng không nhớ gì về cách các nguyên tử nối với nhau. Oxirane, một chất khí có vòng gồm hai nguyên tử carbon và một nguyên tử oxygen, cũng là $\ce{C2H4O}$ và có cùng khối lượng chính xác đến chữ số cuối. Không năng suất phân giải nào trên đời tách được hai chất. Muốn tách, bạn cần một nhân chứng khác, hoặc cần đến các mảnh.
