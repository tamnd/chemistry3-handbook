---
title: Điểm sương
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/05-the-dew-point.md
source_hash: 5e3c5c80
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã làm không khí ấm lên, và cái khung dài ra. Giờ hãy đi chiều ngược lại. Lấy không khí ngày hè, 25 °C và 60 phần trăm, rồi làm lạnh mà không đụng đến nước của nó. Cái khung co lại quanh 1,90 kPa. Ở 20 °C là 81 phần trăm. Ở 17 °C là 98 phần trăm. Ở 16,7 °C thì khung vừa khít. Còn lạnh thêm một độ nữa thì sao?

Không còn đủ chỗ cho tất cả nước nữa. Một phần phải rời khỏi không khí, và nó đậu lại trên thứ lạnh nhất mà nó gặp. Đó chính là giọt nước trên cốc của bạn (@fig:vap-cool-until-it-gives).

::: definition def:vap-dew-point (Điểm sương) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Điểm sương** $T_\mathrm{dew}$ của không khí là nhiệt độ mà ở đó hơi nước của nó vừa bão hoà, khi không khí được làm lạnh ở cùng áp suất toàn phần:
$$ p^*(T_\mathrm{dew}) = p_\mathrm{w} . $$ {#eq:vap-dew-point}
:::

::: figure fig:vap-cool-until-it-gives {fig=t1-06-cool-until-it-gives width=1}
Đường đi của không khí ngày hè. Làm lạnh là đi sang trái, áp suất của nước không đổi, cho đến khi gặp đường cong của bảng. Dưới điểm sương, trạng thái đi theo đường cong, và phần nước thiếu đi đã thành giọt.
:::

Muốn tìm điểm sương, bạn tra bảng từ phải sang trái, như đã làm với sự sôi (@sec:vap-read-both-ways). Không phải chia gì cả, chỉ tra một lần.

Bây giờ đến hai cái cốc. Cốc có nước đá có thành cốc 2 °C, thấp hơn 16,7 °C nhiều: nó ướt. Cốc đựng nước trong phòng có 24 °C: nó khô. Câu trả lời cho câu hỏi ở trang đầu là một phép so sánh. **Một vách bị ướt khi nó lạnh hơn điểm sương của không khí.** Chỉ lạnh hơn không khí thôi thì chưa đủ.

::: figure fig:vap-three-views-dew {fig=t1-06-three-views-dew width=1}
Một sự việc, ba cách nhìn. Bạn thấy gì: một cái cốc ướt. Các phân tử làm gì: ở vách lạnh, số ở lại nhiều hơn số rời đi. Các kí hiệu nói gì: vách nằm bên trái điểm sương trên đường cong.
:::

::: example ex:vap-dew-from-glass (Cái cốc làm dụng cụ đo)
*Câu hỏi.* Trong phòng 22 °C, bạn làm lạnh dần một cái cốc bằng nước đá. Đến 14 °C thì lớp sương đầu tiên hiện ra ở mặt ngoài. Độ ẩm của phòng là bao nhiêu?

*Ở thành cốc,* hơi nước bão hoà ở 14 °C, nên $p_\mathrm{w} = p^*(14\,°\mathrm{C}) = \qty{1.60}{kPa}$.

*Trong phòng,* vẫn lượng nước ấy nằm trong cái khung của 22 °C, là 2,65 kPa:
$$ \varphi = \frac{\qty{1.60}{}}{\qty{2.65}{}} = \qty{0.60}{} . $$

*Nhìn lại.* Bạn đã tìm được độ ẩm nhờ một cái cốc, ít nước đá, một cái nhiệt kế và một cái bảng. Trước khi có dụng cụ điện, người ta đã đi con đường này suốt một thời gian dài. Ở @sec:vap-lab-glass bạn có thể thử.
:::

## Chỗ nào bị ướt {#sec:vap-where-wet}

Phép so sánh này giải thích nhiều thứ bị ướt (@fig:vap-where-it-gets-wet). Mùa đông, cửa sổ là vách lạnh nhất của căn phòng, nên nó ướt trước tiên. Mùa hè, ống nước lạnh nhỏ giọt, tuy ống không hề rò. Bạn từ ngoài đường lạnh bước vào căn phòng ấm, và mắt kính mờ trắng. Cây cầu mất nhiệt ở cả hai mặt, bên dưới lại không có đất ấm, nên sáng sớm mặt cầu ướt hoặc đóng băng trong khi mặt đường bên cạnh vẫn khô.

::: figure fig:vap-where-it-gets-wet {fig=t1-06-where-it-gets-wet width=1}
Bốn vách lạnh: cửa sổ, ống nước lạnh, mắt kính trong mùa đông, cây cầu buổi sáng. Ở chỗ nào vách cũng lạnh hơn điểm sương của không khí bên cạnh.
:::

Trong nhà ở, vách đáng lo lại là vách bạn không nhìn tới (@fig:vap-wall-with-a-cold-spot). Không khí trong phòng có 20 °C và 60 phần trăm. Điểm sương của nó là 12,0 °C. Góc tường sau tủ có 13 °C, vì tường ngoài ở đó mỏng và không khí ấm không tới được. Góc này nằm trên điểm sương. Nó không đọng giọt nào. Nhưng lớp không khí sát mặt tường vẫn có 1,40 kPa nước như trong phòng, trong một cái khung chỉ còn 1,50 kPa, tức là 94 phần trăm. Ở đó ngày đêm đều ẩm, mà nấm mốc thì không đợi đến khi có giọt.

::: figure fig:vap-wall-with-a-cold-spot {fig=t1-06-wall-with-a-cold-spot width=1}
Một góc nhà trong mùa đông, với các nhiệt độ do chúng tôi chọn. Các con số màu xanh lam là độ ẩm tương đối của không khí sát tường. Trong phòng là 60 phần trăm, ở góc là 94.
:::

Vậy lời khuyên của các cơ quan y tế có một lí do mà bây giờ bạn tính được. Cơ quan môi trường của Hoa Kỳ nói: hãy giữ độ ẩm trong nhà dưới 60 phần trăm, tốt nhất là từ 30 đến 50, và hãy nhìn các cửa sổ, vì có nước đọng trên đó có thể là dấu hiệu trong nhà ẩm quá [@epamould2026]. Nếu trong phòng là 45 phần trăm thì chính góc tường ấy có 70 phần trăm.

## Cái hộp lấy nước ra khỏi không khí {#sec:vap-cold-coil}

Vách lạnh đã lấy nước khỏi không khí được thì ta có thể cố ý làm thế. Đó là *dàn lạnh*: một bó ống lạnh đặt trong dòng không khí. Máy điều hoà nào cũng có một dàn, máy hút ẩm cho tầng hầm cũng vậy.

::: figure fig:vap-coil-with-streams {fig=t1-06-coil-with-streams width=1}
Dàn lạnh vẽ thành cái hộp. Một dòng đi vào, hai dòng đi ra: không khí có ít nước hơn, và nước lỏng. Không khí khô đi qua mà không thay đổi.
:::

::: example ex:vap-cold-coil (Bao nhiêu nước chảy ra?)
*Câu hỏi.* Không khí 30 °C và 70 phần trăm thổi qua một dàn lạnh, khi ra thì bão hoà ở 10 °C. Bao nhiêu nước chảy ra?

*Cái hộp và cơ sở tính toán:* đường bao vòng quanh dàn lạnh. Ta tính cho 1 kg không khí *khô*, vì nó đi vào bao nhiêu thì đi ra bấy nhiêu. Lấy không khí ẩm làm cơ sở thì không tốt: dọc đường nó mất khối lượng.

*Đi vào:* $p_\mathrm{w} = 0{,}70 \times 4{,}25 = 2{,}97$ kPa, và $\omega_1 = 0{,}622 \times 2{,}97/(101{,}3 - 2{,}97) = 18{,}8$ g/kg.

*Đi ra dưới dạng hơi:* bão hoà ở 10 °C, $\omega_2 = 0{,}622 \times 1{,}23/(101{,}3 - 1{,}23) = 7{,}6$ g/kg.

*Phép cân bằng cho nước:* thứ gì đi vào thì đi ra, dưới dạng hơi hoặc dạng lỏng.
$$ m_\text{lỏng} = \qty{18.8}{} - \qty{7.6}{} = \qty{11.2}{g} \quad \text{cho mỗi kilôgam không khí khô.} $$

*Trong một giờ:* 1000 m³ không khí ấm có 1130 kg không khí khô. Vậy có 12,6 kg nước chảy ra, hơn một xô.

*Cách thứ hai, không dùng dung ẩm:* 1000 m³ ở 30 °C với 2,97 kPa nước chứa $n = pV/(RT) = 1180$ mol nước, tức là 21,2 kg. 1130 kg không khí khô, mỗi kilôgam mang 7,6 g ra khỏi hộp, tất cả là 8,6 kg. Hiệu số lại là 12,6 kg.

*Nhìn lại.* Dàn lạnh phải ở 10 °C hoặc lạnh hơn. Với một dàn 25 °C thì chẳng có giọt nào, dù nó to đến đâu, vì điểm sương của không khí này là 23,9 °C.
:::

Không khí sau dàn lạnh thì lạnh và có 100 phần trăm. Bạn có gọi thế là khô không? Làm nó ấm lên 22 °C, và vẫn 7,6 g/kg ấy bây giờ là 46 phần trăm, ai cũng thấy dễ chịu. Máy chạy như thế: *làm lạnh để lấy nước ra, rồi làm ấm để dùng*. Việc ấy tốn bao nhiêu nhiệt là câu hỏi dành cho Chương 8.

::: figure fig:vap-check-dew {fig=t1-06-check-dew width=1}
Cho câu 1 dưới đây. Trạng thái của một căn phòng và đường cong của nước, cùng ba vách có ghi nhiệt độ.
:::

::: check chk:vap-dew-point
1. Hãy đọc điểm sương của căn phòng trong @fig:vap-check-dew. Trong ba vách, vách nào bị ướt?
2. Một căn phòng có 22 °C và 50 phần trăm. Điểm sương của nó là bao nhiêu? Nếu là 60 phần trăm thì sao?
3. Bạn làm ấm một căn phòng mà không thêm nước. Điểm sương của nó có thay đổi không?
4. Dự báo thời tiết nói: "đêm nay không khí lạnh xuống 8 °C, điểm sương là 10 °C." Sáng mai bạn sẽ thấy gì trên cỏ?
:::
