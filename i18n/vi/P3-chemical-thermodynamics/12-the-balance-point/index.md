---
title: Điểm cân bằng
source: content/P3-chemical-thermodynamics/12-the-balance-point/index.md
source_hash: 6e1c197b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ext-opening-sour-water {fig=p3-12-opening-sour-water width=1}
Nước có gas với một dải giấy chỉ thị, trong một chiếc cốc để thử chứ không để uống, và bước làm cho nước chua. Bước này lên dốc. Đây là hình vẽ, với các giá trị của @sec:ext-carbonic.
:::

Một ngụm nước có gas làm đầu lưỡi râm ran, và nó hơi chua, dù trên nhãn chỉ có nước, vài muối và carbon dioxide. Trong đó không có chanh. Một dải giấy chỉ thị trong chiếc cốc thứ hai, chiếc cốc không ai uống, đồng ý với lưỡi bạn và cho thấy pH gần 4.

Một chất khí làm nước chua. Một phần carbon dioxide kết hợp với nước, và sản phẩm là một acid:
$$ \ce{CO2(aq) + H2O(l) <=> H2CO3(aq)}. $$
Bây giờ hãy hỏi năng lượng Gibbs của nó. Câu trả lời làm ta nản lòng. $\Delta G^\circ$ vào khoảng +16 kJ/mol. Bước này lên dốc, mà Chương 6 đã dạy chúng ta rằng không có gì tự leo dốc.

Thế mà lưỡi bạn vẫn đúng. Trong mỗi lít nước ấy, hơn $10^{19}$ phân tử đã leo lên. Không ai đẩy chúng. Không có ánh sáng nào chiếu vào, không có dòng điện nào chạy qua, và cái chai có nhiệt độ của căn phòng. Chỉ một ít phân tử lên được, khoảng 1 trong 589. Nhưng con số +16 đâu có nói "một ít".

Tập P2 đã gặp câu đố này ở một chất khí màu nâu, và trả lời bằng hình ảnh một thung lũng (@sec:far-valley). Chương này làm phần việc ở phía sau hình ảnh ấy. Chương 7 đã cho ta giá của mỗi chất trong một hỗn hợp, và ta chỉ cần có thế. Ta đi theo năng lượng Gibbs dọc một phản ứng, từng bước một. Ta tìm xem vì sao nó có một điểm thấp nhất, vì sao chỉ có một điểm như vậy, và điểm ấy nằm ở đâu. Sau đó, một dòng đại số nối một bảng số với hỗn hợp trong cốc.

::: figure fig:ext-three-views-balance {fig=p3-12-three-views-balance width=1}
Một hỗn hợp khí đang cân bằng, ba góc nhìn. Bạn không thấy gì xảy ra. Các phân tử phản ứng suốt, theo chiều này bao nhiêu thì theo chiều kia bấy nhiêu. Viết bằng kí hiệu: giá của hai bên bằng nhau.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- vẽ năng lượng Gibbs của một hỗn hợp dọc theo một phản ứng, và nói ở mỗi điểm phản ứng đi theo chiều nào;
- giải thích vì sao một phản ứng trong chất khí hay trong dung dịch không bao giờ đi đến phân tử cuối cùng;
- suy ra $\Delta G^\circ = -RT\ln K$, tính $K$ từ một bảng, và nói bạn tin con số ấy đến mức nào;
- viết $K$ khi có chất rắn, chất lỏng hoặc chất tan tham gia, và chỉ ra những gì được tính là 1;
- tìm cân bằng của hai phản ứng dùng chung các chất.

## Bạn đã sẵn sàng chưa?

1. Trong một hỗn hợp khí lí tưởng, carbon monoxide có áp suất 0,2 bar. Ở 25 °C, thế hoá học của nó cao hơn hay thấp hơn thế hoá học của khí tinh khiết ở 1 bar, và cách bao nhiêu? Chương 7 có logarit cho câu này.
2. Trong phản ứng $\ce{N2 + 3H2 <=> 2NH3}$, số tỉ lượng $\nu_\mathrm{B}$ của ba chất là bao nhiêu? Tập P2, Chương 1, đếm bằng những số này.
3. Hãy viết thương số $Q_\mathrm{r}$ của phản ứng này theo các áp suất riêng phần.
4. $x\ln x$ bằng bao nhiêu khi $x = 0{,}5$, và nó tiến đến đâu khi $x$ dần về không?

Các câu trả lời là: thấp hơn, cách $2{,}479 \times \ln 0{,}2 = \qty{-3.99}{kJ/mol}$; −1, −3 và +2; $p(\ce{NH3})^2/\bigl(p(\ce{N2})\,p(\ce{H2})^3\bigr)$, mỗi áp suất tính bằng bar; −0,347, và về không.

## Dự đoán

Một chất A có thể biến thành B rồi biến trở lại. Cả hai là chất khí, và bảng nói rằng $\Delta G^\circ$ đúng bằng không. Bạn bắt đầu với A tinh khiết trong một xi lanh ở 1 bar và đợi đến khi không còn gì thay đổi nữa. Còn lại bao nhiêu A? Hãy chọn trước khi đọc tiếp, và viết ra vì sao.

- **A.** Còn tất cả. Số không nghĩa là không có gì đẩy.
- **B.** Còn một nửa.
- **C.** Không còn gì. Phản ứng nào đi được thì sẽ đi.

@sec:ext-valley có câu trả lời.
