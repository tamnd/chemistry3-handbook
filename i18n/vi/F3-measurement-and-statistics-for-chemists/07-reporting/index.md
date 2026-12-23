---
title: Báo cáo kết quả
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/index.md
source_hash: bc381e19
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rep-opening {fig=f3-07-opening width=1}
Bốn lần cân và ba bản báo cáo. Mỗi chấm là khối lượng nitơ trong một lần nạp vào cùng một quả cầu. Ba thanh có chung điểm giữa, là trung bình của bốn số. Dữ liệu: [@rayleigh1894].
:::

Từ ngày 29 tháng 11 đến ngày 6 tháng 12 năm 1893, Lord Rayleigh nạp nitơ vào một quả cầu thuỷ tinh bốn lần và đem cân. Khí này ông điều chế từ nitrogen monoxide. Bốn khối lượng là 2,30143; 2,29890; 2,29816 và 2,30182 g [@rayleigh1894, page 106 of the Scientific Papers]. Chương 8 kể chuyện gì xảy ra sau đó, vì chúng quá nhẹ, và không tạp chất nào đã biết giải thích được. Ở đây ta hỏi một điều nhỏ hơn. Kết quả này nên viết ra thế nào?

Giả sử ba nhà hoá học nhận bốn con số ấy và phải nộp báo cáo. (Ba người này do chúng tôi nghĩ ra, còn các con số thì không.) Họ nộp ba dòng sau:

1. 2,3001 ± 0,0018 g
2. 2,3001 ± 0,0009 g
3. 2,3001 ± 0,0029 g

Cả ba có cùng trung bình. Nhưng người thứ ba cho một khoảng rộng gấp ba khoảng của người thứ hai. Dòng nào đúng? Có phải người thứ nhất cẩn thận, người thứ hai tự hào về công việc của mình, còn người thứ ba sợ sai?

Bạn hãy tự tính, với những gì có từ Chương 3. Độ lệch chuẩn của bốn khối lượng là 0,0018 g, nên dòng thứ nhất đúng. Trung bình của bốn số phân tán bằng một nửa, tức 0,0009 g, nên dòng thứ hai cũng đúng. Dòng thứ ba là một loại khoảng mà bạn sẽ gặp trong chương này. Người ta dựng nó sao cho trong 100 trường hợp như vậy có 95 trường hợp nó chứa trung bình của vô số lần cân, và nó cũng đúng.

Vậy không ai tính sai. Lỗi nằm ở cả ba dòng, và là cùng một lỗi. Ở đây dấu ± có ba nghĩa, mà không dòng nào nói là nghĩa nào. Ai chỉ đọc dòng thứ nhất và tưởng đó là độ không đảm bảo của trung bình thì sẽ nghĩ Rayleigh làm kém đi một nửa so với thực tế.

Chương này nói về bước cuối của một phép đo, khi con số của bạn đến tay một người không có mặt lúc đo. Người ấy thấy các chữ số, thấy dấu ± và có khi thấy một đồ thị. Lúc đó bạn không ở trong phòng để giải thích.

## Mục tiêu

Học xong chương này, bạn có thể:

- để độ không đảm bảo quyết định kết quả có bao nhiêu chữ số;
- nói rõ mỗi dấu "±" bạn viết có nghĩa gì, và hỏi đúng câu cần hỏi về dấu của người khác;
- cho một khoảng của trung bình từ ít số đọc mà vẫn giữ đúng lời hứa 95 trên 100;
- làm tròn một lần, ở cuối, và nói được làm tròn sớm hơn thì mất gì;
- làm một bảng và một đồ thị mà không ai phải hỏi lại bạn;
- báo cáo một kết quả gần bằng không mà không giấu nó.

## Bạn đã sẵn sàng chưa?

1. Làm tròn 0,0467 đến hai chữ số thập phân, và 2,3496 đến ba. Cách làm tròn số thập phân có ở math3:S6, Chương 3.
2. Tìm trung bình và độ lệch chuẩn của 5,1; 5,3; 5,2 và 5,6 g. @sec:a-typical-distance có cách làm.
3. Độ không đảm bảo đo chuẩn của trung bình bốn số đọc này là bao nhiêu? Xem @sec:the-mean-of-many.
4. Một cái cân làm tròn đến từng bước 1 g. Bước số ấy để lại độ không đảm bảo đo chuẩn bao nhiêu? Xem @sec:reading-a-scale.

Đáp số: 0,05 và 2,350. Trung bình là 5,30 g và $s$ là 0,22 g. Trung bình có $u(\bar{x}) = 0{,}11$ g. Bước số để lại 0,29 g.

## Dự đoán

Một trăm nhà hoá học đo cùng một thứ, mỗi người lấy hai số đọc. Mỗi người tìm trung bình, tính $s/\sqrt{2}$ từ hai số đọc của mình, rồi viết ra khoảng "trung bình ± hai lần số này". Bạn biết rằng một hình chuông có 95 phần trăm nằm trong phạm vi hai độ lệch chuẩn. Trong một trăm khoảng ấy, bao nhiêu khoảng chứa giá trị thật? Hãy viết ra một con số. @fig:rep-hundred-intervals sẽ đếm chúng.
