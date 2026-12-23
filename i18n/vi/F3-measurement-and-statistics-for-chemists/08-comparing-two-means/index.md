---
title: So sánh hai trung bình
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/index.md
source_hash: 34cb8ec3
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:two-opening {fig=f3-08-opening width=1}
Một quả cầu, được nạp nitơ từ hai nguồn rồi đem cân. Các khối lượng là trung bình của tám và của bảy lần nạp do Lord Rayleigh thực hiện [@rayleigh1894]. Quả cầu và các bình là hình vẽ, không theo tỉ lệ.
:::

Mùa đông năm 1893, Lord Rayleigh nạp nitơ vào một quả cầu thuỷ tinh, cân nó, hút hết khí ra, rồi nạp lại. Trong tám lần nạp, ông điều chế nitơ từ các hợp chất, chẳng hạn các oxide của nitơ. Trong bảy lần khác, ông lấy không khí rồi loại oxygen đi bằng sắt hoặc bằng một hợp chất của sắt. Quả cầu, áp suất và nhiệt độ lúc nào cũng như nhau. Bảng dưới đây ghi khối lượng của khí, tính bằng gam, theo thứ tự các ngày [@rayleigh1894]. Hàng thứ nhất là nitơ điều chế từ hợp chất:

| Lần nạp | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hợp chất | 2,30143 | 2,29890 | 2,29816 | 2,30182 | 2,29869 | 2,29940 | 2,29849 | 2,29889 |
| Không khí | 2,31017 | 2,30986 | 2,31010 | 2,31001 | 2,31024 | 2,31010 | 2,31028 | |

Bài báo của Rayleigh còn chín lần nạp nữa. Năm lần thuộc một loạt cũ hơn, năm 1892, và bốn lần là khí đã cho tia lửa điện đi qua. Chúng tôi bỏ chúng ra trước khi tính bất cứ thứ gì, vì đó không phải cùng một công việc. Bài thực hành với dữ liệu ở cuối chương sẽ đưa chúng trở lại.

Trung bình của hàng thứ nhất là 2,29947 g và của hàng thứ hai là 2,31011 g. Khí từ không khí nặng hơn 0,0106 g, bằng khoảng một phần năm khối lượng một giọt nước, hay nửa phần trăm khối lượng khí.

Nếu đã đọc Chương 4, bạn biết câu chuyện kết thúc ra sao. Rayleigh thì không biết. Hãy ngồi vào bàn làm việc của ông vào tháng 2 năm 1894, với mười lăm con số này. Bạn nói gì về chênh lệch ấy?

1. Nửa phần trăm chẳng là gì. Ở phần lớn các phòng thí nghiệm, người ta sẽ mừng nếu khớp nhau được đến thế.
2. Các lần nạp từ hợp chất cũng có khớp nhau đâu. Lần thấp nhất và lần cao nhất cách nhau 0,0037 g. Vậy chênh lệch kia cũng chỉ là chuyện ấy thôi.
3. Lần nạp nào từ không khí cũng nặng hơn mọi lần nạp từ hợp chất. May rủi không xếp các con số gọn gàng như vậy.

Ba câu trả lời nhìn vào ba thứ. Câu thứ nhất so chênh lệch với khối lượng, câu thứ hai so nó với độ phân tán, còn câu thứ ba thì đếm. @fig:two-all-fillings đặt cả mười lăm lần lên cùng một trục để bạn tự đánh giá.

::: figure fig:two-all-fillings {fig=f3-08-all-fillings width=1}
Mười lăm lần nạp khí vào cùng một quả cầu. Mỗi chấm là một lần cân, các vạch ngắn là hai trung bình. Dữ liệu: [@rayleigh1894].
:::

Bây giờ hãy lấy thanh hợp kim magnesium ở Chương 4. Hai vòng phân tích của nó khác nhau 0,0022 phần trăm magnesium trong 0,068, tức 3 phần trăm giá trị. Tính theo phần trăm thì chênh lệch này lớn gấp bảy lần chênh lệch của Rayleigh. Vậy mà phải có năm mươi cặp phân tích mới chắc được về nó. Do đó độ lớn tính theo phần trăm không phải là thứ làm cho một chênh lệch đáng tin, và câu trả lời thứ nhất đi sai hướng.

Câu thứ hai và câu thứ ba đều có thể biến thành một con số. Trong chương này bạn học cách làm việc đó, cho hai nhóm như ở đây và cho các số đọc đi thành cặp. Bạn cũng học con số ấy không nói lên điều gì. Phần này không cần công thức nào, và nó là phần người ta hay hiểu sai nhất.

## Mục tiêu

Sau chương này, bạn có thể:

- đánh giá chênh lệch giữa hai trung bình theo độ không đảm bảo của nó;
- tìm khả năng xảy ra của một chênh lệch bằng cách đếm mọi cách chia các số đọc thành hai nhóm;
- làm phép thử $t$ cho hai nhóm và cho các cặp, và chọn giữa hai cách ấy trước khi đo;
- cho một chênh lệch kèm theo khoảng chứa chênh lệch thật trong 95 trên 100 trường hợp;
- nói bằng một câu rằng một giá trị $P$ nhỏ không có nghĩa là gì;
- lập kế hoạch xem cần bao nhiêu số đọc để thấy được một chênh lệch có độ lớn cho trước.

## Bạn đã sẵn sàng chưa?

1. Chín số đọc có độ lệch chuẩn 6 mg. Độ không đảm bảo đo chuẩn của trung bình là bao nhiêu? Xem @sec:the-mean-of-many.
2. Một lần cân phân tán 3 mg và một lần khác phân tán 4 mg. Hiệu của chúng phân tán bao nhiêu? Xem @sec:sca-squares-add.
3. Bốn người ngồi quanh bàn, và hai người trong số đó sẽ rửa bát. Có bao nhiêu cách chọn hai người ấy? Hãy viết hết ra.
4. Giá trị $s$ của mười lần cân trên cùng một cái cân không cho bạn biết điều gì về cái cân? Câu trả lời ở @sec:sca-shared-push.

Đáp án: 2 mg. 5 mg, vì hiệu phân tán y như tổng. Sáu cách: AB, AC, AD, BC, BD và CD. Một sai số mà cả mười lần đều có chung, như điểm không bị lệch, không hiện ra trong $s$.

## Dự đoán

Trong một nghiên cứu xưa, mười bệnh nhân được dùng một thứ thuốc ngủ trong vài đêm và một dạng khác của nó trong những đêm khác. Với dạng thứ hai, họ ngủ lâu hơn, trung bình 1,6 giờ. Nhưng người này khác người kia. Trong mỗi danh sách, số giờ ngủ thêm phân tán khoảng 2 giờ từ bệnh nhân này sang bệnh nhân khác. Con số 1,6 giờ có thể là may rủi không? Hãy viết ra có hay không, và trước khi quyết định bạn còn muốn xem gì nữa. Mục thứ năm sẽ mở danh sách ấy ra và cho biết đó là nghiên cứu nào.
