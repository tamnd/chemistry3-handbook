---
title: Độ phân tán
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/index.md
source_hash: 51dbd19d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sca-opening {fig=f3-03-opening width=1}
Một thanh kim loại, năm khúc của nó, 100 kết quả. Mỗi chấm là một lần phân tích, và độ cao của chấm là lượng magnesium mà lần ấy tìm thấy. Chấm lẻ loi phía trên khúc 50 nằm ở 0,082 phần trăm. Thanh kim loại là hình vẽ, không theo tỉ lệ. Kết quả lấy từ [@youden1984, Table 6].
:::

Người ta kéo một thỏi hợp kim có chứa một ít magnesium thành một thanh dài khoảng 100 m, dày 4,5 cm. Các phòng thí nghiệm giữ những mẩu kim loại như thế để thử máy đo. Vì vậy phải có người biết trong đó có gì, và cái nhãn cần một con số: bao nhiêu magnesium?

Thanh kim loại được cắt thành 100 khúc, rồi năm khúc được chọn bằng cách bốc thăm. Trên một miếng phẳng lấy từ mỗi khúc, người ta đánh dấu mười điểm. Một nhà hoá học phân tích từng điểm, đủ cả 50 điểm, rồi làm lại cả 50 một lần nữa. William Youden in 100 kết quả ấy trong một cuốn sách nhỏ cho trường học [@youden1984, pages 42 and 43]. Ông nói đó là hợp kim magnesium mà không cho biết kim loại chính, nhưng với chưa đến 1 g magnesium trong một kilôgam thì phần lớn thanh ấy là chất khác. Đây là mười kết quả đầu, từ mười điểm của khúc 1, tính bằng phần trăm:

| Điểm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tìm thấy | 0,076 | 0,071 | 0,070 | 0,067 | 0,071 | 0,065 | 0,067 | 0,071 | 0,066 | 0,068 |

Chín mươi kết quả còn lại cũng không yên hơn, như bạn thấy ở @fig:sca-opening. Kết quả thấp nhất là 0,062 phần trăm, cao nhất là 0,082. Bạn phải viết một cái nhãn. Bạn lấy con số nào?

1. Con số xuất hiện nhiều nhất. Giá trị thật thì phải lặp đi lặp lại.
2. Con số ở giữa.
3. Không lấy con số nào cả. Kết quả khác nhau tức là nhà hoá học làm dở, và một người giỏi hơn nên làm một lần cho thật tốt.

Hãy đếm trước khi chọn câu thứ nhất. Có đến ba kết quả cùng xuất hiện nhiều nhất, 0,067; 0,068 và 0,069, và mỗi kết quả có 15 lần.

Có thể lỗi ở kim loại, và chỗ này nhiều magnesium hơn chỗ kia. Vòng đo thứ hai cho ta thử ý này. Ở điểm đầu tiên của khúc 1, nhà hoá học tìm thấy 0,076 phần trăm trong vòng thứ nhất và 0,067 trong vòng thứ hai. Đây không phải là ngoại lệ. Hãy lấy một kết quả ở mỗi vòng. Nếu cả hai ở cùng một điểm, chúng khác nhau trung bình 0,0035 phần trăm. Nếu chúng ở hai điểm khác nhau thì cũng 0,0035 phần trăm. Đo ở điểm nào hầu như không quan trọng. Cái phân tán chính là phép đo.

Vậy trong 100 kết quả không có kết quả nào là kết quả đúng. Trong chương này bạn học cách làm khác. Cả 100 kết quả cùng nhau nói lên một điều mà không kết quả nào nói riêng ra, và chúng còn cho biết nên tin điều ấy đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ một biểu đồ tần số, chọn ngăn cho nó, và nói các ngăn giấu đi điều gì;
- tính trung bình và độ lệch chuẩn của năm số đọc bằng tay, của một trăm số đọc bằng bảng tính;
- nói sẽ có bao nhiêu số đọc nằm trong một và trong hai độ lệch chuẩn;
- suy ra vì sao một trung bình phân tán ít hơn một số đọc đơn lẻ, và tính trước cần đo bao nhiêu lần;
- nói mình biết một độ lệch chuẩn chính xác đến đâu khi chỉ có vài số đọc;
- chỉ ra, bằng những đồng xu thật, khi nào đo thêm cũng không ích gì.

## Bạn đã sẵn sàng chưa?

1. Trung bình của 4, 7, 7 và 10 là bao nhiêu? Tập math3:S13, Chương 3, nói về trung bình của một danh sách.
2. $\sqrt{18}$ nằm giữa hai số nguyên nào? Bình phương và căn bậc hai có ở math3:S12, Chương 7.
3. Bạn tung một đồng xu hai lần. Hãy viết ra mọi điều có thể xảy ra. Khả năng cả hai lần đều ngửa là bao nhiêu? Sơ đồ cây và bảng cho hai lần tung có ở math3:S13, Chương 9.
4. Một kim loại có 0,068 phần trăm magnesium theo khối lượng. Trong \qty{1}{kg} có bao nhiêu gam magnesium?

Đáp án: 7; giữa 4 và 5; bốn trường hợp, NN, NS, SN và SS (N là ngửa, S là sấp), nên là 1 trên 4; \qty{0.68}{g}.

## Dự đoán

Bốn người dùng cùng một đồng xu và cùng một cái cân. Mỗi người cân đồng xu 25 lần rồi lấy trung bình của 25 số đọc. Vậy có 100 số đọc đơn lẻ và bốn trung bình. Các số đọc đơn lẻ thì phân tán. Bốn trung bình khác nhau nhiều đến đâu: bằng các số đọc đơn lẻ, bằng một nửa, bằng một phần năm, hay không khác chút nào? Hãy viết câu trả lời của bạn ra, kèm một lí do. @sec:the-mean-of-many sẽ tính điều đó.
