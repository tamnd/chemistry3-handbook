---
title: Mực nước đứng yên
source: content/T1-chemical-engineering-principles/10-balances-in-time/03-a-level-that-comes-to-rest.md
source_hash: f5a36670
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái xô có một lỗ thủng gần đáy. Bạn đặt nó dưới vòi. Nước dâng lên, và càng lúc càng nhiều nước chảy ra khỏi lỗ. Cuối cùng sẽ ra sao? Xô tràn, xô cạn, hay còn khả năng thứ ba?

## Cái lỗ biết mực nước {#sec:tim-hole}

Cho đến giờ chưa ai hỏi dòng ra từ đâu mà có. Một máy bơm lấy nó đi, lúc nào cũng như nhau. Bây giờ dòng ra phụ thuộc vào *chính lượng chứa*. Nước đứng càng cao trên cái lỗ thì ép càng mạnh, và chảy ra càng nhanh.

::: figure fig:tim-leak-grows-with-level {fig=t1-10-leak-grows-with-level width=1}
Vẫn cái xô ấy ở ba mực nước. Cao gấp bốn thì tia nước nhanh gấp đôi, không phải gấp bốn.
:::

Nhanh hơn bao nhiêu? Trong Tập P4 có một cái chai đang cạn dần (@sec:fad-bottle). Tốc độ của nước ở lỗ thay đổi theo *căn* của độ cao: $v = \sqrt{2gh}$. Một hòn đá rơi từ cùng độ cao ấy cũng có tốc độ như vậy. Cho một cái xô có bốn lỗ nhỏ, ta lấy các số tròn sau đây của chúng tôi:

| Mực nước trên các lỗ, cm | 0 | 1,25 | 5 | 11,25 | 20 |
| ------------------------- | ---: | ---: | ---: | ---: | ---: |
| Chảy ra khỏi các lỗ, mL/s | 0 | 1,25 | 2,50 | 3,75 | 5,00 |

Mực nước gấp bốn, dòng ra gấp đôi. Viết thành công thức: $\dot V_\mathrm{out} = k\sqrt{h}$, và ở đây $k = 2{,}50/\sqrt{5} = 1{,}118$, với dòng chảy tính bằng mL/s và mực nước tính bằng cm.

## Hãy tìm giao điểm {#sec:tim-crossing}

Bây giờ vòi cho 3,75 mL/s, lúc nào cũng vậy. Mực nước dừng ở đâu? Bạn có thể viết @eq:tim-content với một dấu căn bên trong rồi giải. Nhưng câu hỏi chỉ là *ở đâu*, không phải *khi nào*. Để trả lời, bạn không cần giải tích chút nào. Khi đã đứng yên thì không có gì tích lại, nên ra bằng vào:
$$ k\sqrt{h_\infty} = \dot V_\mathrm{in} . $$ {#eq:tim-rest-level}

Hãy vẽ cả hai dòng theo mực nước, không theo thời gian. Dòng vào không quan tâm đến mực nước, nên nó là đường nằm ngang. Dòng ra là một đường cong đi lên. Chúng cắt nhau ở đâu thì mực nước đứng yên ở đó (@fig:tim-crossing-of-in-and-out).

::: figure fig:tim-crossing-of-in-and-out {fig=t1-10-crossing-of-in-and-out width=1}
Dòng vào và dòng ra theo mực nước. Bên trái giao điểm, vào nhiều hơn ra, nên mực nước đi sang phải. Bên phải giao điểm, ra nhiều hơn vào, nên nó đi sang trái. Mọi đường đều dẫn đến 11,25 cm.
:::

Hình vẽ nói nhiều hơn công thức. Hãy nhìn các mũi tên. Nếu mực nước quá thấp, ra ít hơn vào, và nước dâng lên. Nếu quá cao, ra nhiều hơn vào, và nước hạ xuống. Từ phía nào nó cũng bị đẩy về giao điểm. Không ai phải chỉnh gì cả. Một trạng thái dừng tự quay về như thế gọi là *bền*.

::: figure fig:tim-from-both-sides {fig=t1-10-from-both-sides width=1}
Hai cái xô hẹp dưới hai vòi như nhau. Một xô bắt đầu lúc trống, xô kia đã đầy đến 20 cm. Sau một giờ bạn gần như không phân biệt được xô nào là xô nào.
:::

Và bây giờ câu hỏi ở đầu mục có lời đáp. Có khả năng thứ ba, và nó là khả năng thường gặp: mực nước đứng yên, *trong khi nước vẫn chảy*. Nếu chỉ nhìn mực nước, bạn tưởng không có gì xảy ra. Thật ra mỗi giây có 3,75 mL đến và 3,75 mL đi. "Dừng không phải là nằm yên" nghĩa là như thế, và trong @lab:tim-leaking-bottle bạn có thể cầm điều ấy trên tay.

::: example ex:tim-leak (Mở vòi gấp đôi)
*Vòi cho 2,5 mL/s, rồi cho gấp đôi. Mỗi lần mực nước đứng ở đâu?*

Theo bảng: với 2,5 mL/s, nó đứng yên ở 5 cm. Với 5,0 mL/s, căn phải lớn gấp đôi, nên mực nước cao gấp *bốn*: 20 cm.

*Còn vòi cho 6 mL/s?* Khi đó $h_\infty = (6/1{,}118)^2 = 28{,}8$ cm. Một cái xô chỉ cao 25 cm thì không có giao điểm nào cả. Nó tràn.

*Kiểm tra bằng đơn vị:* $k$ có đơn vị mL/s cho một căn xentimét. Vậy $\dot V_\mathrm{in}/k$ là một căn xentimét, và bình phương của nó tính bằng xentimét.
:::

Trường hợp cuối rất quan trọng. *Không ai bảo đảm là có giao điểm.* Trong nhà máy, câu hỏi nguy hiểm thường không phải là "nó lên nhanh đến đâu?" mà là "có giao điểm nào không, và giao điểm ấy có nằm trong thành bể không?" Cái tháp ở @sec:tim-texas-city không có giao điểm. Dòng ra của nó bằng 0 ở mọi mức.

::: remark rem:tim-unstable (Khi các mũi tên chỉ ngược lại)
Hãy lật ngược hình vẽ trong đầu. Tưởng tượng một dòng ra *nhỏ đi* khi lượng chứa tăng, chẳng hạn một cánh cửa càng đông người chen thì càng tắc. Vẫn có một giao điểm. Nhưng bây giờ, lượng chứa hơi lớn quá thì lớn thêm, và hơi nhỏ quá thì nhỏ thêm. Không ai thấy một cái hộp như thế ở lại lâu tại giao điểm của nó. Trong Tập T8, lượng chứa là nhiệt, và khi ấy hiện tượng này có tên riêng.
:::

## Một phần cố định ra đi {#sec:tim-fixed-share}

Có một kiểu dòng ra mà bạn sẽ gặp đi gặp lại: dòng ra là một *phần* cố định của lượng chứa. Cái bể khuấy đều là như vậy. Mỗi phút một phần hai mươi số muối ra đi. Nhiều thứ khác cũng thế, ít nhất là gần đúng: carbon dioxide trong căn phòng mở cửa sổ, thuốc trong máu, nhiệt trong một ngôi nhà.

Giả sử một cái hộp như thế lúc đầu trống, và một dòng không đổi đi vào. Nó đầy lên như thế nào?

::: theorem thm:tim-to-rest (Một lượng chứa đi đến chỗ đứng yên)
Một cái hộp lúc đầu trống. Dòng không đổi $\dot m_\mathrm{in}$ đi vào, và trong mỗi đơn vị thời gian, phần $1/\tau$ của lượng chứa ra đi. Khi đó
$$ m = \dot m_\mathrm{in}\,\tau\,\left(1 - \mathrm{e}^{-t/\tau}\right) . $$ {#eq:tim-to-rest}
Lượng chứa tiến đến $m_\infty = \dot m_\mathrm{in}\,\tau$. Sau ba lần thời gian lưu trung bình, nó chỉ còn cách giá trị ấy 5 phần trăm.
:::

::: lean thm:tim-to-rest
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng sổ cân bằng và đường cong ở @eq:tim-to-rest nói cùng một điều. Lượng chứa đến gần $\dot m_\mathrm{in}\,\tau$ bao nhiêu tuỳ ý, và từ ba lần thời gian lưu trung bình trở đi thì đã có hơn 95 phần trăm của nó. Việc dòng vào không đổi, và việc phần $1/\tau$ không thay đổi, thì đưa vào làm giả thiết.
:::

*Vì sao?* Phép cân bằng là $\mathrm{d}m/\mathrm{d}t = \dot m_\mathrm{in} - m/\tau$. Khi đứng yên nó bằng 0, vậy $m_\infty = \dot m_\mathrm{in}\,\tau$. Bây giờ đừng hỏi về lượng chứa, hãy hỏi về *khoảng cách* đến đích, $m_\infty - m$. Khoảng cách này vơi dần như muối trong bể của ta, với cùng $\tau$. Tập F1 có các bước ấy (@der:req-distance). Lúc đầu khoảng cách là toàn bộ $m_\infty$, và sau ba lần thời gian lưu trung bình thì còn 5 phần trăm.

Vậy bạn cần hai câu hỏi và không cần giải tích. *Nó dừng ở đâu?* Dòng vào nhân thời gian lưu trung bình. *Khi nào nó đến nơi?* Sau khoảng ba lần thời gian lưu trung bình. Phần còn lại lần nào cũng là cùng một đường cong (@fig:tim-start-of-a-leaking-tank).

::: figure fig:tim-start-of-a-leaking-tank {fig=t1-10-start-of-a-leaking-tank width=1}
Một cái hộp đầy lên trong khi một phần cố định của nó ra đi. Đây là đường cong của cái bể được rửa sạch dần, lật ngược lại.
:::

::: example ex:tim-room (Ba người trong căn phòng nhỏ)
Ba người ngồi trong căn phòng có 50 m³ không khí. Mỗi người mỗi giờ thở ra 0,018 m³ carbon dioxide. Đây là giá trị thường gặp của người lớn ngồi và nói chuyện một chút [@persily2017]. Qua các khe hở và một lỗ thông gió nhỏ, mỗi giờ có 30 m³ không khí ngoài trời đi vào, và chừng ấy đi ra. *Carbon dioxide dừng ở đâu, và khi nào?*

*Thời gian lưu trung bình:* $\tau = 50/30 = 1{,}67$ h.

*Chỗ dừng:* đi vào là $3 \times 0{,}018 = 0{,}054$ m³/h. Khi đứng yên, chừng ấy phải ra đi cùng với 30 m³/h không khí. Vậy so với ngoài trời, không khí trong phòng có thêm carbon dioxide với tỉ lệ
$$ \frac{\qty{0.054}{m^3/h}}{\qty{30}{m^3/h}} = \qty{0.0018}{} $$
tức là thêm 1800 ppm. Ngoài trời có khoảng 420 ppm, nên căn phòng đi đến 2220 ppm.

*Khi nào?* Sau ba lần thời gian lưu trung bình, tức là sau 5 giờ, nó còn cách giá trị ấy 90 ppm. Sau giờ đầu tiên nó ở $420 + 1800 \times (1 - \mathrm{e}^{-0{,}6}) = 1230$ ppm.

*Nếu phòng rộng gấp đôi thì sao?* Khi đó chỗ dừng *vẫn thế*: nhiều hơn ngoài trời 1800 ppm. Chỉ có đường đi đến đó lâu gấp đôi. Thể tích cho biết khi nào. Dòng không khí ngoài trời cho biết ở đâu.
:::

Hãy đọc lại mấy dòng cuối. "Phòng rộng nên không cần cửa sổ." Với một cuộc họp một giờ, câu ấy gần đúng. Với cả một đêm thì sai.

## Cũng câu hỏi ấy cho một cái hồ và cho khí quyển {#sec:tim-lakes}

*Lượng chứa chia cho dòng chảy* là câu hỏi bạn hỏi được với bất cứ thứ gì có đường bao. Câu trả lời đi từ vài phút đến hàng thế kỉ (@fig:tim-lakes-and-rooms).

::: figure fig:tim-lakes-and-rooms {fig=t1-10-lakes-and-rooms width=1}
Lượng chứa, dòng chảy và thời gian lưu trung bình của năm cái hộp. Trên thang ở dưới cùng, mỗi vạch gấp mười lần vạch trước.
:::

- *Cơ thể bạn.* Người lớn từ 18 đến 40 tuổi mỗi ngày thay khoảng một phần mười lượng nước trong người. Đây là trung bình của các phép đo bằng nước nặng trên nhiều người [@yamada2022]. Vậy một phân tử nước ở lại với bạn khoảng mười ngày.
- *Khí quyển của Trái Đất* mỗi năm mất 505 000 km³ nước qua mưa và tuyết, và một giọt nước trung bình ở trong đó 9 ngày [@wikipediawatercycle2026]. Lật ngược câu hỏi, bạn được lượng chứa: $505{\,}000 \times 9/365 = 12{\,}500$ km³. Nước bay hơi hôm nay tuần sau rơi xuống thành mưa.
- *Hồ Erie* có thể tích 484 km³ và thời gian lưu trung bình 2,6 năm. *Hồ Superior* có 12 100 km³ và cần 191 năm [@epagreatlakes2026].

Điều này có ý nghĩa gì với một cái hồ đã bị ô nhiễm, khi chất bẩn đã thôi đổ vào? Nếu hồ được khuấy đều, và nếu chất bẩn chỉ ra đi theo dòng sông, thì sau 2,3 lần thời gian lưu trung bình còn lại một phần mười. Với hồ Erie, đó là 6 năm. Với hồ Superior, đó là 440 năm. Câu thứ hai là lí do để cẩn thận *trước khi* có gì chảy vào hồ. Nhưng đây cũng là một mô hình với hai chữ "nếu" rất lớn. Chất bẩn thật lắng xuống đáy, bị ăn mất hoặc bay hơi.

::: figure fig:tim-check-where-it-stops {fig=t1-10-check-where-it-stops width=1}
Câu hỏi tự kiểm tra. Dòng vào và dòng ra của một cái bể theo mực nước, trong ba hình vẽ. Mực nước dừng ở đâu nếu nó bắt đầu từ 40 cm?
:::

::: check chk:tim-rest
1. Trả lời câu hỏi của @fig:tim-check-where-it-stops cho từng hình trong ba hình.
2. Cái xô thủng đứng yên ở 5 cm. Bây giờ người ta bịt hai trong bốn lỗ, còn vòi giữ nguyên. Nó đứng yên ở đâu?
3. Một căn phòng đứng yên ở 1400 ppm, và ngoài trời là 420 ppm. Dòng không khí ngoài trời được tăng gấp đôi. Căn phòng đi về đâu?
4. Một người mỗi ngày uống nhiều nước hơn trước. Lượng nước trong cơ thể thay đổi thế nào, và thời gian lưu trung bình thay đổi thế nào?
:::
