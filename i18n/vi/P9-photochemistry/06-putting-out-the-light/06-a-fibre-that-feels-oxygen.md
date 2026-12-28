---
title: Một sợi cảm nhận oxygen
source: content/P9-photochemistry/06-putting-out-the-light/06-a-fibre-that-feels-oxygen.md
source_hash: c6868dd9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kẻ trộm thật phiền khi bạn muốn có ánh sáng. Nhưng bây giờ hãy lật ngược câu hỏi. Nếu bạn biết rõ kẻ trộm, thì ánh sáng bị mất cho bạn biết *có bao nhiêu kẻ trộm ở đó*.

Oxygen là một kẻ trộm như thế, và nó đến với gần như mọi sự phát sáng sống lâu. Vậy ta hãy dựng một máy đo oxygen, ít nhất là trong đầu.

## Sự phát sáng có đồng hồ {#sec:qch-glow-with-a-clock}

::: figure fig:qch-fibre {fig=p9-06-fibre-with-a-clock width=1}
Một ánh chớp chạy qua một sợi thuỷ tinh đến đầu sợi, nơi có một lớp phủ mỏng chứa một chất màu. Chất màu phát sáng sau ánh chớp, và ánh sáng của nó chạy ngược về. Oxygen vào lớp phủ càng nhiều thì cái đuôi của sự phát sáng càng ngắn. Hình vẽ minh hoạ, không đúng tỉ lệ.
:::

Chất màu phải sống lâu, vì khi đó một ít oxygen thôi cũng lấy trộm được nhiều (@sec:qch-the-walk). Trong các sợi của mục này, khi không có oxygen, nó sống 94 µs. Như thế là lâu gấp năm nghìn lần quinine.

Chúng tôi có các con số từ một kho dữ liệu mở [@witthauer2023]. Ba sợi đứng trong một chất khí có oxygen nhiều dần, và thời gian sống của chúng được ghi lại ở vài nhiệt độ. Kho dữ liệu không nêu tên chất màu, và chúng tôi chưa đọc bài báo đi kèm. Kho ấy còn có những phép đo trên động vật. Chúng tôi không mở các tệp đó, và không gì trong cuốn sách này lấy từ chúng. Một sợi ở trong cơ thể là việc của y học. Ở đây ta xem xét vật lí của một đầu sợi trong một chất khí.

Áp suất oxygen được cho bằng *milimét thuỷ ngân*, mmHg. Một đơn vị này là 133 Pa. Không khí ở mực nước biển có khoảng 160 mmHg oxygen.

::: figure fig:qch-lifetime-oxygen {fig=p9-06-lifetime-against-oxygen width=1}
Thời gian sống của sự phát sáng của sợi 1 theo áp suất oxygen ở hai nhiệt độ. Các chấm là đo được, mỗi chấm là trung bình của mười số chỉ. Các đường cong là phép khớp của kho dữ liệu [@witthauer2023]. Chính chúng tôi đã đặt các số chỉ và các áp suất cạnh nhau.
:::

Sự phát sáng này có tuân theo định luật Stern-Volmer không? Gần như có. Tác giả dùng công thức này:

$$ \tau = \frac{A}{1 + kp} + f . $$ {#eq:qch-fibre}

Nếu không có số hạng cuối, đó là @eq:qch-lifetimes, với áp suất $p$ ở chỗ của nồng độ. Số hạng $f$ là một phần dư nhỏ, 7,5 µs ở 24,9 °C, mà không lượng oxygen nào lấy đi được. Vì sao có nó? Có lẽ vài phân tử của chất màu ngồi ở nơi oxygen khó đến. Có lẽ đó là chuyện của mạch điện tử. Dữ liệu không nói, nên chúng tôi không biết. *Một công thức khớp chưa phải là một lời giải thích.*

::: example ex:qch-oxygen-fibre (Từ một thời gian sống đến một áp suất)
*Câu hỏi.* Ở 24,9 °C, sợi 1 có $A$ = 86,79 µs, $k$ = 0,05753 cho mỗi mmHg và $f$ = 7,50 µs. Đồng hồ chỉ 47,9 µs. Áp suất oxygen là bao nhiêu? Và nó là bao nhiêu với 94,3 µs và với 16,5 µs?

*Tính.* Lật ngược @eq:qch-fibre:

$$ p = \frac{1}{k}\left(\frac{A}{\tau - f} - 1\right) = \frac{1}{\qty{0.05753}{}}\left(\frac{\qty{86.79}{}}{\qty{47.9}{} - \qty{7.5}{}} - 1\right) = 20\ \mathrm{mmHg} . $$

Theo cách ấy, 94,3 µs cho 0, và 16,5 µs cho 150 mmHg.

*Chắc đến đâu?* Cho đồng hồ sai 0,5 µs. Ở 20 mmHg, câu trả lời khi đó dời đi 0,5 mmHg. Ở 150 mmHg, nó dời đi 9 mmHg.

*Nhìn lại.* Cùng một cái đồng hồ là một cái thước tinh cho ít oxygen và một cái thước kém cho nhiều oxygen. Bạn thấy điều đó trong @fig:qch-lifetime-oxygen: ở chỗ đường cong thoải, một thay đổi nhỏ của thời gian là một thay đổi lớn của áp suất. Dữ liệu đồng ý như vậy. Ở bước cuối, dụng cụ đặt cạnh sợi chỉ 152 mmHg, còn công thức cho lại 174.
:::

## Ấm không phải là lạnh {#sec:qch-needs-a-thermometer}

Bây giờ chính sợi ấy ấm lên, 34,6 °C. Các hằng số thay đổi: $A$ = 87,85 µs, $k$ = 0,06972 cho mỗi mmHg, $f$ = 5,62 µs. Đồng hồ lại chỉ 47,9 µs. Cùng một phép tính cho 15 mmHg.

::: figure fig:qch-two-pressures {fig=p9-06-same-time-two-pressures width=1}
Một số chỉ và hai câu trả lời. Thời gian sống 47,9 µs nghĩa là 20 mmHg ở 24,9 °C và 15 mmHg ở 34,6 °C. Các đường cong là phép khớp của kho dữ liệu [@witthauer2023].
:::

Hằng số $k$ đã tăng một phần năm trong mười độ. Chiều thay đổi này khớp với một kẻ trộm tình cờ đi ngang qua: khi ấm, nó đi nhanh hơn (@sec:qch-second-witness). Nó sẽ không khớp với những cặp rời ra khi ấm. Và bằng chứng mạnh hơn thì đã có rồi: *thời gian sống* ngắn đi, vậy vụ trộm xảy ra trong lúc phát sáng (@sec:qch-clock-decides).

Với người dùng sợi, đây là một chuyện phiền. Ai quên nhiệt độ thì đọc thiếu hoặc thừa một phần tư. *Một máy đo sống nhờ các va chạm cần một nhiệt kế bên cạnh.*

Bạn có thể hỏi vì sao người ta lại chịu khó dùng đồng hồ, mà không đo xem đầu sợi sáng đến đâu. Hãy nghĩ về điều đó, rồi xem @exr:qch-lifetime-not-brightness.

::: check chk:qch-read-the-fibre
Dùng @fig:qch-lifetime-oxygen, và kiểm tra câu trả lời của bạn bằng các hằng số.

1. Ở 24,9 °C, đồng hồ chỉ 30 µs. Có bao nhiêu oxygen ở đó?
2. Đầu sợi không ở 24,9 mà ở 34,6 °C. Câu trả lời đúng là gì?
3. Một người dùng muốn phân biệt 130 mmHg với 150 mmHg ở 24,9 °C. Các thời gian sống trung bình là 17,7 và 16,5 µs, và một số chỉ riêng lẻ có sai số khoảng 2,4 µs. Một số chỉ có đủ không?
:::
