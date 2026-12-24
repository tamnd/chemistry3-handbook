---
title: Giá trị bất thường
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/index.md
source_hash: e2799220
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:odd-opening {fig=f3-10-opening width=1}
Hai mươi bốn kết quả đo đồng trong cùng một loại bột mì, mỗi kết quả là một chấm. Trên: tất cả các kết quả. Dưới: đầu bên trái của cùng đường ấy, vẽ rộng hơn, với trung bình của cả 24. Dữ liệu: [@possolo2015, example E22].
:::

Trong bột mì nguyên cám có bao nhiêu đồng? Một uỷ ban các nhà hoá học phân tích ở Anh đã in ra 24 kết quả cho một loại bột. Chúng được đo trong cùng điều kiện [@possolo2015, example E22]. Đây là các kết quả, tính bằng micrôgam đồng trong một gam bột:

2,9; 3,1; 3,4; 3,4; 3,7; 3,7; 2,8; 2,5; 2,4; 2,4; 2,7; 2,2; 5,28; 3,37; 3,03; 3,03; 28,95; 3,77; 3,4; 2,2; 3,5; 3,6; 3,7; 3,7.

Hai mươi hai kết quả nằm giữa 2,2 và 3,8, thành một đám. Một kết quả là 5,28, hơi chệch ra ngoài. Và một kết quả là 28,95, lớn gấp khoảng chín lần các kết quả kia.

Phải có người viết một con số vào cuối bảng này. Trung bình của 24 kết quả là 4,28 µg/g. Hãy nhìn xem nó rơi vào đâu trong @fig:odd-opening. Nó cao hơn 22 trong 24 kết quả, nên nó không tả được thứ bột nào các nhà hoá học có trong đĩa. Một giá trị duy nhất đã gây ra chuyện đó. Bạn sẽ làm gì với giá trị ấy?

1. Gạch bỏ. Ai cũng thấy là nó sai.
2. Giữ lại. Kết quả là kết quả, và ai gạch bỏ thứ mình không ưa là gian lận.
3. Sửa lại. Dời dấu phẩy của 28,95 sang trái một chữ số. Ta được 2,895, nằm giữa đám, vậy đây chính là số nhà hoá học định viết.

Mỗi cách đều có một lí do tốt phía sau, và mỗi cách đều có thể dẫn đến chỗ sai. Người thứ nhất không nói được phải dừng ở đâu. 5,28 cũng sai chăng, rồi đến 3,77? Người thứ hai báo cáo một con số không hợp với thứ bột nào. Người thứ ba đã viết ra một kết quả mà chưa ai từng đo.

Chuyện gì đã xảy ra với giá trị này? Cuốn sách in bảng số ấy không nói, và chúng tôi cũng không biết. Vì vậy chương này không thể kết thúc bằng sự thật về 28,95. Nó kết thúc bằng một điều có ích hơn: một cách xử lí giá trị như thế mà bạn bảo vệ được trước bất kì ai.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm nguyên nhân của một giá trị nằm xa trước khi tính toán bất cứ điều gì;
- viết quy tắc cho những lần đo hỏng trước khi bắt đầu đo;
- tìm điểm giữa và bề rộng của một đám số đọc bằng hai con số mà một giá trị nằm xa không kéo đi được;
- kiểm tra xem xa bao nhiêu là quá xa, và nói được phép kiểm tra không thấy điều gì;
- nói được cái giá phải trả khi vứt đi một số đọc tốt;
- viết một bản báo cáo cho thấy giá trị nằm xa, quyết định của bạn và lí do.

## Bạn đã sẵn sàng chưa?

1. Tìm trung bình và độ lệch chuẩn của 2, 3, 3, 4 và 8. Xem @sec:a-typical-distance.
2. Độ phân tán của một phương pháp đi theo hình chuông. Bao lâu thì có một số đọc nằm xa trung bình hơn hai độ lệch chuẩn? Xem @sec:where-the-bell-comes-from.
3. Một số đọc phân tán 0,6 mg. Trung bình của bốn số đọc như vậy phân tán bao nhiêu? Xem @sec:the-mean-of-many.
4. Mọi con số trong một danh sách đều lớn gấp 10 lần. Trung bình thay đổi thế nào, và độ lệch chuẩn thay đổi thế nào?

Đáp án: trung bình là 4, tổng bình phương các khoảng cách là 22, và $s = \sqrt{22/4} = 2{,}3$. Khoảng 20 số đọc thì có một. 0,3 mg. Cả hai đều lớn gấp 10 lần.

## Dự đoán

Bạn đọc ba lần cùng một thứ. Hai số đọc nằm sát nhau, còn số thứ ba đứng riêng ra. Bạn có thể báo cáo trung bình của cả ba, hoặc trung bình của hai số hợp nhau. Nếu cứ làm như thế nhiều lần, cách nào gần sự thật hơn? Hãy viết ra câu trả lời và lí do của bạn. Ta sẽ đếm thử ở @sec:odd-count-it.
