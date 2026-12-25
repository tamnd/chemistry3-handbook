---
title: Ngọn lửa có thể nóng đến đâu?
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/04-how-hot-can-a-flame-be.md
source_hash: b49e8099
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngọn lửa khí đốt cháy trong không khí bình thường. Nó có thể nóng đến đâu? Bạn có thể tra cứu. Nhưng bạn đã có đủ mọi thứ để tính ra, và câu trả lời đến từ một hình duy nhất: một cái hộp không cho nhiệt thoát ra.

## Nhiệt không có chỗ nào để đi {#sec:enr-nowhere}

Trong nồi hơi, nước lấy nhiệt đi. Bây giờ hãy bỏ nước ra, và bọc ngọn lửa kín đến mức không chút nhiệt nào thoát được (@fig:enr-heat-has-nowhere-to-go). Phản ứng vẫn cho 802,3 kJ với mỗi mol methane. Nhiệt ấy đi đâu?

Chỉ còn một chỗ. Nó ở lại trong chất khí mà phản ứng tạo ra, và làm chất khí ấy nóng lên từ 25 °C đến một nhiệt độ nào đó. Nhiệt độ nào? Nhiệt độ mà ở đó phần làm ấm đã dùng hết 802,3 kJ.

::: figure fig:enr-heat-has-nowhere-to-go {fig=t1-09-heat-has-nowhere-to-go width=1}
Ngọn lửa là một cái hộp không có lối ra cho nhiệt. Mọi thứ phản ứng cho ra đều phải ở lại trong khói.
:::

::: definition def:enr-flame-temperature (Nhiệt độ ngọn lửa đoạn nhiệt) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Nhiệt độ ngọn lửa đoạn nhiệt** là nhiệt độ của các sản phẩm khi nhiên liệu cháy hoàn toàn mà không có nhiệt rời khỏi chúng và không có công nào được thực hiện. Với các dòng đi vào ở 25 °C, nó là nghiệm $T$ của
$$ \sum_\mathrm{out} \dot n_i\,\Delta h_i(T) = -\,\dot\xi\,\Delta_\mathrm{r}H . $$ {#eq:enr-flame}
:::

*Đoạn nhiệt* nghĩa là nhiệt bị chặn lại. Tiếng Anh gọi là "adiabatic", từ một chữ Hi Lạp có nghĩa là "không đi qua được". Từ này dùng cho một bức vách không cho nhiệt đi qua. @eq:enr-flame không có gì mới. Nó là @eq:enr-flow với vế trái bằng 0.

Ở đây hãy lấy nhiệt trị thấp. Trong ngọn lửa, toàn bộ nước là hơi, cao hơn mọi điểm sương rất nhiều.

## Tìm bằng một cái bảng và một lần đoán {#sec:enr-guess}

Bạn không giải được @eq:enr-flame để tìm $T$ trong một bước, vì phần làm ấm của mỗi chất khí là một đường cong chứ không phải đường thẳng. Bạn làm như mọi người vẫn làm: đoán, tính, xem thừa hay thiếu, rồi đoán lại.

::: example ex:enr-flame (Ngọn lửa trong lượng không khí vừa đủ)
*Câu hỏi.* Methane cháy với đúng lượng không khí nó cần. Tất cả đi vào ở 25 °C, và không có nhiệt thoát ra. Chất khí nóng đến đâu?

*Khói* là 1 mol carbon dioxide, 2 mol nước và $2 \times 3{,}76 = 7{,}52$ mol nitơ.

*Đoán lần một: 1500 °C.* Theo bảng ở @sec:enr-sea-level
$$ \qty{77.8}{} + 2 \times \qty{61.4}{} + \qty{7.52}{} \times \qty{48.0}{} = \qty{562}{kJ} . $$
Phải có chỗ chứa 802 kJ, nên chất khí nóng hơn thế.

*Đoán lần hai: 2000 °C.*
$$ \qty{108.0}{} + 2 \times \qty{87.0}{} + \qty{7.52}{} \times \qty{66.0}{} = \qty{778}{kJ} . $$
Vẫn thiếu 24 kJ.

*Phần còn lại.* Trong 500 độ cuối đã dùng $778 - 562 = 216$ kJ, nên mỗi độ cần 0,43 kJ. Với 24 kJ thì thêm 55 độ nữa, và câu trả lời là khoảng 2055 °C. Một cái bảng mịn hơn cho 2053 °C.

*Nhìn lại.* Ở lần đoán thứ hai, 496 trong 778 kJ nằm ở nitơ. Nó không cháy, mà nó lấy hơn một nửa số nhiệt.
:::

::: figure fig:enr-enthalpy-of-the-smoke {fig=t1-09-enthalpy-of-the-smoke width=1}
Lần đoán vẽ thành hình. Đường cong là nhiệt nằm trong khói của một mol methane. Đường ngang là nhiệt mà phản ứng cho ra. Chúng cắt nhau ở nhiệt độ ngọn lửa.
:::

@fig:enr-enthalpy-of-the-smoke làm được việc này mà không cần đoán. Vẽ đường cong một lần, rồi bạn dùng nó cho lượng nhiệt nào cũng được. Nếu nồi hơi đã lấy một nửa của 802 kJ thì hãy đến mức 401 kJ trên trục bên trái và đọc nhiệt độ của khói ở đó. Nó vào khoảng 1115 °C.

## Không khí làm nguội ngọn lửa {#sec:enr-air-cools}

Bây giờ đến câu hỏi lúc đầu. Có người cho ngọn lửa nhiều không khí gấp đôi mức nó cần. Điều gì xảy ra?

Trước hay sau thì toàn bộ methane cũng cháy hết, nên nhiệt vẫn là 802 kJ. Nhưng bây giờ nó phải làm nóng nhiều khí hơn. Khói của lượng không khí vừa đủ là 10,52 mol, còn khói khi có gấp đôi không khí là 20,05 mol. *Cũng chừng ấy nhiệt, trong lượng khí nhiều gấp đôi:* ngọn lửa nguội đi rất nhiều. Nó có 1207 °C chứ không phải 2053 (@fig:enr-flame-against-air).

::: figure fig:enr-flame-against-air {fig=t1-09-flame-against-air width=1}
Nhiệt độ của một ngọn lửa methane không mất nhiệt, theo lượng không khí. Đỉnh nằm ở chỗ không khí vừa đủ. Phía bên trái, khi thiếu không khí, là một phép tính khác và không được vẽ ở đây.
:::

| Không khí dư, % | 0 | 20 | 50 | 100 |
| ------------------ | ---: | ---: | ---: | ---: |
| khói, mol cho 1 mol methane | 10,5 | 12,4 | 15,3 | 20,0 |
| ngọn lửa không mất nhiệt, °C | 2053 | 1796 | 1515 | 1207 |

Bạn đã dự đoán "nóng hơn"? Câu trả lời ấy có lí do của nó. Bạn thổi vào than hồng, và than rực lên. Đúng vậy, nhưng đó là một trường hợp khác. Than có quá *ít* không khí, và mỗi chút không khí thêm vào lại cho thêm carbon cháy, nên mỗi giây sinh ra nhiều nhiệt hơn. Ngọn lửa khí đốt trong câu hỏi của chúng ta thì đã đủ rồi. Không khí thêm vào chẳng còn gì để đốt, nó chỉ lấy nhiệt để nóng lên.

::: figure fig:enr-nitrogen-warms-too {fig=t1-09-nitrogen-warms-too width=1}
Những gì ngọn lửa của hai phân tử methane phải làm nóng, vẽ bằng phân tử. Với không khí vừa đủ, có 15 phân tử nitơ bên cạnh 6 phân tử do phản ứng tạo ra. Với không khí gấp đôi thì có 30, và còn thừa bốn phân tử oxygen.
:::

Còn nếu không có nitơ? Người thợ hàn cho ngọn lửa oxygen tinh khiết. Khi ấy ngoài chính các sản phẩm ra thì hầu như chẳng còn gì phải làm nóng, và ngọn lửa nóng hơn hẳn (@fig:enr-nitrogen-warms-too cho thấy phần không còn nữa). Nóng hơn bao nhiêu? Mục sau cần đến câu hỏi này.

## Ngọn lửa thật nguội hơn {#sec:enr-real-flame}

Với ngọn lửa trong oxygen tinh khiết, cuốn sổ của chúng ta nói 4936 °C. Một bảng các ngọn lửa đã đo, in năm 1911, ghi 2200 °C cho khí đốt thành phố với oxygen [@britannica1911flame]. Sai ở đâu?

Các số trong bảng thì đúng. *Phản ứng* mới sai. Chúng ta đã nói rằng toàn bộ methane thành carbon dioxide và nước. Nhưng ở những nhiệt độ như thế, các phân tử va vào nhau mạnh đến nỗi một số lại vỡ ra, thành carbon monoxide, hydrogen, oxygen và các nguyên tử lẻ. Vỡ ra thì tốn nhiệt. Vậy nhiệt đi vào các mảnh phân tử chứ không đi vào nhiệt độ.

::: remark rem:enr-real-flame (Điều cuốn sổ không biết)
Cuốn sổ của chương này cho phản ứng chạy đến hết. Đến khoảng 1500 °C thì gần như đúng. Trên mức đó, càng lúc càng nhiều phân tử vỡ ra, và ngọn lửa thật nguội hơn con số cuốn sổ nói. Trong không khí, chênh lệch là khoảng 100 độ ở đỉnh đường cong. Với oxygen tinh khiết thì cuốn sổ này không dùng được nữa.

Và chẳng có ngọn lửa thật nào được bọc kín. Nó phát sáng, nó chạm vào kim loại, và nó truyền nhiệt đi ngay trong lúc cháy. Người ta cần ngọn lửa chính là để làm việc đó.
:::

Với một ngọn lửa đã có người đo, chênh lệch là bao nhiêu? Một phòng thí nghiệm ở Đức đốt methane và không khí trên một tấm kim loại được làm mát, rồi đo nhiệt độ bằng tia laser, ở phía trên tấm ấy 15 mm [@dlrflames2026]. @fig:enr-real-flame-is-colder vẽ các điểm đo bên cạnh đường cong của chúng ta.

::: figure fig:enr-real-flame-is-colder {fig=t1-09-real-flame-is-colder width=1}
Cuốn sổ của chúng ta, một cuốn sổ tốt hơn, và các ngọn lửa đã đo. Trong cuốn sổ tốt hơn, các phân tử được phép vỡ ra. Các điểm là những ngọn lửa trên một tấm được làm mát, và với cùng tỉ lệ không khí người ta đo ở vài lưu lượng khí khác nhau.
:::

Với không khí vừa đủ, cuốn sổ của chúng ta nói 2053 °C. Chương trình của phòng thí nghiệm cho phép các phân tử vỡ ra, và nó nói 1953 °C. Điểm đo nóng nhất có 1827 °C, và điểm nguội nhất có 1517. Vì sao khác nhau nhiều thế? Tấm được làm mát lấy nhiệt của ngọn lửa. Khi ít khí chảy qua, tấm lấy một phần lớn của nhiệt, và ngọn lửa nguội. Khi nhiều khí chảy qua, nó lấy một phần nhỏ. Vì vậy các điểm leo dần về phía cuốn sổ tốt hơn mà không tới nơi. Đó không phải là phép đo hỏng. Các điểm ấy cho biết tấm kim loại đã lấy bao nhiêu nhiệt.

::: figure fig:enr-history-measured-flame {fig=t1-09-history-measured-flame width=1}
Ngọn lửa đã có con số của mình như thế nào. Bốn lần đo với khí than trong đèn Bunsen, theo một bảng in năm 1911, và cặp dây được dùng nhiều nhất.
:::

*Ngọn lửa đã có con số của mình như thế nào.* Nhiệt kế nào sống sót được trong ngọn lửa? Một bách khoa toàn thư năm 1911 kể hai loại. Một loại đọc ánh sáng của ngọn lửa. Loại kia, được dùng nhiều nhất, mang tên Le Chatelier và có hai sợi dây, một sợi bằng platinum và một sợi bằng platinum có một phần mười rhodium [@britannica1911flame]. Ở chỗ hai sợi dây chạm nhau xuất hiện một điện áp nhỏ, và nó tăng theo nhiệt độ. Với khí than trong đèn Bunsen, bài viết có bốn kết quả: 1770 °C của năm 1896, 1830 của năm 1899, 1780 của năm 1902 và 1871 của năm 1905 (@fig:enr-history-measured-flame). Không thể *tính* ra con số ấy sao? Bài viết nói rằng số liệu để tính vẫn còn thiếu. Người ta chưa biết đủ rõ các chất khí nóng nhận bao nhiêu nhiệt, cũng chưa biết các phân tử vỡ ra đến mức nào. Đó chính là hai điều mà mục này nói đến.

Hãy nghĩ một chút về sợi dây. Nó nằm trong ngọn lửa và nóng sáng lên. Vậy nó phát nhiệt đi, và nó nguội hơn chất khí quanh nó. Một nhiệt kế đo nhiệt độ của chính nó, ngoài ra không đo gì khác.

::: figure fig:enr-check-flame {fig=t1-09-check-flame width=1}
Câu hỏi tự kiểm tra. Ba đường cong cho nhiệt nằm trong khói, một đường cho không khí vừa đủ, một đường cho nhiều hơn 50 phần trăm và một đường cho gấp đôi. Đường nào là đường nào, và tìm các nhiệt độ ngọn lửa bằng cách nào?
:::

::: check chk:enr-flame
1. Trả lời câu hỏi của @fig:enr-check-flame.
2. Khói làm ấm không khí lên 200 °C trước khi nó gặp khí đốt. Nhiệt độ ngọn lửa tăng, giảm hay giữ nguyên?
3. Vì sao với ngọn lửa ta lấy nhiệt trị thấp, ngay cả khi đó là nồi hơi ngưng tụ?
4. Theo cuốn sổ của chúng ta, ngọn lửa có 20 phần trăm không khí dư đạt 1796 °C, còn khói rời nồi hơi ở 150 °C. Phần nhiệt giữa hai con số ấy ở đâu?
:::
