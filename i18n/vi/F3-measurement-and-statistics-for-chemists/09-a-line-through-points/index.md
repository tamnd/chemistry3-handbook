---
title: Một đường thẳng qua các điểm
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/index.md
source_hash: 1ebf98c6
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fit-opening {fig=f3-09-opening width=1}
Sáu bình khí chứa sulfur dioxide trong nitơ. Các con số ở trên là phần mol ghi trên nhãn, tính bằng micrômol sulfur dioxide trong một mol khí. Các con số ở dưới là những gì máy cho ra. Với C05, ta chỉ biết con số ở dưới. Dữ liệu: [@possolo2015, example E18]. Các bình khí là hình vẽ minh hoạ.
:::

NIST, viện đo lường của Hoa Kỳ, phải viết một con số lên một cái nhãn. Mười bình khí đựng nitơ có lẫn một chút sulfur dioxide, khoảng 50 phân tử trong một triệu. Các phòng thí nghiệm khác sẽ dùng khí này để thử máy của mình. Vì vậy nhãn phải cho biết trong bình có bao nhiêu sulfur dioxide, và con số ấy tin được đến đâu [@possolo2015, example E18].

Máy chiếu những chớp ánh sáng tử ngoại qua khí và đo xem sulfur dioxide phát sáng mạnh đến mức nào. Nó không đếm phân tử. Tất cả những gì nó cho ra là một con số về độ sáng. Nhà hoá học đem con số này so với con số của một bình khác đặt bên cạnh, lần nào cũng đúng bình ấy, để độ trôi chậm của máy tự mất đi. Kết quả là một tỉ số. Với bình C05, tỉ số là 0,9918, trung bình của 21 số đọc.

0,9918 là bao nhiêu micrômol? Nhìn riêng con số ấy thì không ai nói được. Nhưng trong phòng thí nghiệm còn năm bình khí nữa, và phần mol của chúng đã biết, vì có người đã pha các hỗn hợp này bằng cân, rất cẩn thận. Cùng cái máy ấy cũng đã đo chúng, mỗi bình mười lần. @fig:fit-opening cho thấy cả sáu bình.

Bây giờ ba người có ba ý.

1. Người thứ nhất lấy bình đã biết gần nhất, S113, và dùng quy tắc tam suất: $50{,}184 \times 0{,}9918/1{,}0047 = 49{,}54$.
2. Người thứ hai lấy hai bình hai bên, S097 và S113, nối chúng bằng thước kẻ, rồi đọc ra 49,54.
3. Người thứ ba nói rằng năm bình biết nhiều hơn hai bình, và kẻ một đường thẳng cho cả năm.

Hai người đầu cho cùng con số, và họ làm nhanh. Nhưng hãy hỏi họ tin chữ số cuối đến đâu, thì họ không trả lời được. Một tỉ số đơn lẻ phân tán 0,0015, và riêng chừng ấy đã đáng 0,07 micrômol. Ý thứ ba trả lời được câu hỏi này. Năm điểm không nằm đúng trên một đường thẳng nào, và chúng lệch bao nhiêu thì cho bạn biết đường ấy tốt đến đâu.

Rồi công việc mới bắt đầu, vì người thứ ba phải nói là đường nào. Trong chương này, bạn học cách tìm đường thẳng tốt nhất qua các điểm, trước hết bằng bút chì và giấy. Bạn học cách nói độ dốc của nó chắc đến đâu, nhận ra khi nào không nên dùng đường thẳng, và đọc ngược từ đường ấy ra một giá trị chưa biết. Nhãn của C05 được viết ở mục thứ năm.

## Mục tiêu

Sau chương này, bạn có thể:

- nói "đường thẳng tốt nhất" nghĩa là gì, và tìm nó bằng tay cho năm điểm;
- cho độ không đảm bảo của một độ dốc và của một hằng số, và nói xem một độ dốc có khác 1 hay khác 0 không;
- nhận ra một đường cong, một hình quạt hay một điểm lạc trong những gì đường thẳng để lại;
- đọc ngược một giá trị chưa biết từ đường chuẩn, kèm độ không đảm bảo của nó;
- nói $r^2$ cho bạn biết điều gì, và vẽ được một đường thẳng tồi có $r^2 = 0{,}99$;
- chọn chỗ đặt các điểm trước khi bắt đầu thí nghiệm.

## Bạn đã sẵn sàng chưa?

1. Đường thẳng qua (2; 5) và (6; 13) có độ dốc và hằng số bằng bao nhiêu? Đường thẳng qua hai điểm có ở math3:S14, Chương 4.
2. Hãy viết $B^2 - 6B + 11$ thành một bình phương cộng một số. Với $B$ nào thì nó nhỏ nhất? Cách thêm bớt để thành bình phương có ở math3:S15, Chương 7.
3. Hai số đọc phân tán 3 g và 4 g, và số này không biết gì về số kia. Tổng của chúng phân tán bao nhiêu? Xem @sec:sca-squares-add.
4. Vì sao trong độ lệch chuẩn, dưới vạch phân số là $N - 1$ mà không phải $N$? Xem @sec:sca-one-less.

Đáp án: độ dốc là 2 và hằng số là 1. $(B - 3)^2 + 2$, nhỏ nhất tại $B = 3$. Tổng phân tán 5 g. Trong $N$ khoảng cách có một khoảng không mang lại điều gì mới, vì chúng cộng lại bằng 0, nên một số đọc đã tiêu vào trung bình.

## Dự đoán

Bạn muốn biết độ dốc của một đường thẳng, càng chắc càng tốt, và bạn được lấy mười số đọc. Bạn chắc chắn rằng đó là đường thẳng. Bạn rải mười số đọc ra khắp khoảng đo, hay đặt năm số ở đầu này và năm số ở đầu kia? Kế hoạch tốt hơn sẽ thắng bao nhiêu? Hãy viết câu trả lời ra. @sec:where-to-put-the-points có các con số.
