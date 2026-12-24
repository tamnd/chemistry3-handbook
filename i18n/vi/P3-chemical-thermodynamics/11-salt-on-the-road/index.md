---
title: Muối trên mặt đường
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/index.md
source_hash: 1d5dc693
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:osm-opening {fig=p3-11-opening-salted-road width=1}
Một con đường ở −5 °C, một lúc sau khi chiếc xe đi qua. Ở chỗ các hạt muối rơi xuống, băng bị ướt. Đây là hình vẽ, dùng cho đến khi chúng tôi có một bức ảnh tự do.
:::

Một chiếc xe tải chạy trên con đường trắng xoá và rắc những hạt muối ra phía sau. Mặt đường ở −5 °C. Một lúc sau, lớp băng dưới các hạt muối bị ướt (@fig:osm-opening). Muối không mang theo chút hơi ấm nào. Nó nằm cả đêm trong một đống lạnh, và cũng ở −5 °C như mặt đường. Vậy vì sao băng tan?

Đây không phải chuyện nhỏ. Năm 2024, khoảng 41 phần trăm tổng số muối dùng ở Hoa Kỳ được rắc lên đường để chống băng [@usgssalt2025]. Thế mà có những đêm chiếc xe nằm nhà. Ở −25 °C, các hạt muối nằm trên băng và chẳng có gì xảy ra. Lúc ấy có gì khác?

Còn một chuyện lạ hơn. Hai cốc nước đá đập nhỏ đứng trên bàn trong một căn phòng ấm, mỗi cốc có một nhiệt kế. Cho muối vào một cốc rồi khuấy. Cốc này tan nhanh hơn. Đến đây, hầu hết mọi người sẽ đoán rằng nó là cốc ấm hơn. Hai nhiệt kế nói ngược lại. Cốc không có muối đứng ở 0 °C trong khi đá của nó tan. Cốc có muối xuống thấp hơn 0 °C rất nhiều *trong khi đang tan*. (Hai cái cốc này chúng tôi chỉ kể cho bạn nghe. Nước đá có muối có thể xuống đến −21 °C, và làm da bị thương như bị bỏng. Không bài thực hành nào của chương này cho muối lên nước đá.)

Một ý giải thích được tất cả. Nước đá và nước lỏng ở cạnh nhau tại nơi thế hoá học của chúng bằng nhau, như bạn đã thấy ở Chương 9. Muối đi vào nước chứ không đi vào nước đá. Nó làm $\mu$ của nước giảm, còn nước đá thì vẫn như cũ. Vậy chỗ mà hai thế bằng nhau phải dời đi, và nó dời về phía lạnh (@fig:osm-three-views).

::: figure fig:osm-three-views {fig=p3-11-three-views-brine width=1}
Ba góc nhìn vào nước đá trong nước muối. Bạn thấy một cục đá trong một lớp nước mỏng. Trong nước đá chỉ có nước, còn các ion của muối đều ở trong chất lỏng. Viết bằng kí hiệu: hai thế hoá học của nước bằng nhau, và chúng bằng nhau ở dưới 0 °C.
:::

Cũng cái $\mu$ thấp hơn ấy còn làm nhiều việc khác. Nó kéo nước vào củ cà rốt và kéo nước ra khỏi củ cà rốt. Nó làm vỡ tế bào máu trong nước tinh khiết. Và nó ấn định công nhỏ nhất mà mọi cỗ máy đều phải tốn để lấy nước uống từ biển.

## Mục tiêu

Sau chương này, bạn có thể:

- suy ra một chất tan làm điểm đông đặc hạ xuống bao nhiêu, và tính được 1,86 K cho 1 mol trong 1 kg nước;
- đếm số hạt mà một muối cho ra, và nói vì sao với muối ăn, số đếm được nhỏ hơn hai một chút;
- đọc bản đồ của muối và nước với điểm nóng chảy thấp nhất của nó, và nói ở −10 °C còn bao nhiêu nước đá;
- suy ra áp suất thẩm thấu, và thử công thức với những áp suất đo được năm 1914;
- tính công nhỏ nhất cho một mét khối nước uống lấy từ biển.

## Bạn đã sẵn sàng chưa?

1. Nước đá và nước lỏng cùng ở −5 °C. Bên nào có $\mu$ thấp hơn, và thấp hơn khoảng bao nhiêu? Ở Chương 9 có hai đường cho câu này.
2. Nước trong một hỗn hợp có hoạt độ 0,95 ở 268 K. $\mu$ của nó thấp hơn $\mu$ của nước tinh khiết bao nhiêu?
3. Một mol muối ăn, NaCl, tan trong nước. Có bao nhiêu mol ion?
4. Với $x$ nhỏ, bạn được viết $\ln(1 - x) \approx -x$. Với $x = 0{,}02$ thì cách viết ấy tốt đến đâu?

Các câu trả lời là: nước đá, thấp hơn 22 J/mol cho mỗi độ, tức là 0,11 kJ/mol; thấp hơn 114 J/mol, vì $RT\ln 0{,}95 = -114$ J/mol; hai; −0,0202 so với −0,02, lệch một phần trăm.

Nếu câu thứ hai làm bạn vướng thì đây là điều bạn cần từ Chương 10. *Hoạt độ* của nước, $a_\mathrm{w}$, cho biết một hỗn hợp đã kéo $\mu$ của nước xuống bao nhiêu:

$$ \mu_\mathrm{w} = \mu_\mathrm{w}^* + RT\ln a_\mathrm{w}. $$ {#eq:osm-activity-of-water}

Nước tinh khiết có $a_\mathrm{w} = 1$, và logarit bằng không. Trong hỗn hợp, $a_\mathrm{w}$ nhỏ hơn 1, và logarit âm. Bạn đo được nó, vì nó là áp suất hơi ở trên hỗn hợp chia cho áp suất hơi ở trên nước tinh khiết. Trong một dung dịch loãng, nó là phần mol của nước.

## Dự đoán

Bạn khuấy 30 g muối ăn vào 500 g nước. Trong một cái lọ khác, bạn khuấy 30 g đường vào 500 g nước. Cái nào làm điểm đông đặc hạ xuống nhiều hơn, và gấp bao nhiêu lần? Hãy viết ra một con số. Câu trả lời ở @sec:osm-pieces.
