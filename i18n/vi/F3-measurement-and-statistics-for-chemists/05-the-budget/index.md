---
title: Bảng thành phần
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/index.md
source_hash: 26df6bc7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái cốc rỗng đứng trên cân nhà bếp, và cân hiện 0,0 g. Bạn bơm vào cốc năm ống tiêm nước, mỗi ống 10 mL. Cân hiện 50,7 g. Đây là phần hai của bài thực hành ở Chương 4. Nếu bạn chưa làm bài đó, hãy dùng lần chạy mô phỏng của chúng tôi. Các con số ở đây lấy từ lần chạy ấy.

Bây giờ hãy chia. Năm mươi mililít nặng 50,7 g, vậy một mililít nặng 1,014 g. Không khí đã nâng nước lên một chút. Hiệu chính theo @eq:tru-air thì được 1,015 g/mL. Rồi bạn mở bảng ra tra. Ở 20 °C nước tinh khiết có 0,998 g/mL [@nistfluid2026]. Nước của bạn nặng hơn 1,7 phần trăm.

::: figure fig:bud-opening {fig=f3-05-opening width=0.95}
Năm lần bơm, mỗi lần 10 mL, trên một cái cân nhà bếp, và con số mà bảng cho cùng thể tích nước tinh khiết. Số hiện trên cân là số mô phỏng.
:::

Bạn giải thích chỗ chênh trong @fig:bud-opening thế nào?

1. Trong nước có lẫn thứ gì đó.
2. Cân hiện số quá lớn.
3. Ống tiêm cho ra nhiều hơn 10 mL.
4. Sai số do con người.
5. Chẳng có gì sai cả.

Câu trả lời thứ nhất bị loại rất nhanh. Nước sông Mississippi ở Chương 2 có khoảng 0,26 g chất tan trong mỗi lít, và chừng ấy chỉ làm nước nặng thêm nhiều nhất 0,03 phần trăm. Bạn cần hơn năm mươi lần như thế, và khi ấy nếm là biết ngay.

Câu thứ hai và thứ ba đều có thể đúng. Câu thứ tư là câu mà nhiều người viết vào báo cáo, và nó chẳng nói lên điều gì. Còn câu thứ năm? Giả sử một ống tiêm và một cái cân loại này có thể lệch 3 phần trăm, dù người làm rất khéo. Khi đó chênh 1,7 phần trăm không có gì lạ, và bạn có thể ra về. Nhưng nếu chúng đúng đến 0,1 phần trăm thì có gì đó không ổn, và phải bắt đầu tìm.

Vậy trước khi hỏi lỗi ở đâu, bạn cần một con số: kết quả này *được phép* lệch bao xa? Không số đọc nào cho bạn biết điều đó. Bạn phải gom nó lại, từng mảnh một, từ mọi chỗ mà sự không chắc chắn có thể lọt vào. Trong chương này bạn lập danh sách ấy, cho mỗi dòng một độ lớn, rồi cộng các dòng lại. Cuối cùng bạn biết khoảng của kết quả rộng bao nhiêu, và cả dòng nào làm nó rộng đến thế. Điều thứ hai đáng giá hơn, vì nó cho bạn biết phải làm gì tiếp theo.

## Mục tiêu

Sau chương này bạn có thể:

- viết công thức đi từ các số đọc đến kết quả, và vẽ mọi đại lượng đầu vào của nó thành một cái cây;
- cho mỗi đại lượng đầu vào một độ không đảm bảo đo chuẩn, từ các lần đo lặp lại hoặc từ một điều khác mà bạn biết;
- biến câu "ở đâu đó giữa hai giới hạn này" thành một con số;
- cộng các dòng của bảng thành phần, và nhìn ra trong mười giây những dòng nào đáng kể;
- nói trước một dụng cụ tốt hơn sẽ thay đổi được gì, trước khi mua nó;
- kiểm tra xem bảng thành phần có bỏ sót điều gì không.

## Bạn đã sẵn sàng chưa?

1. 50 mL một loại dầu nặng 46 g. Khối lượng riêng của nó là bao nhiêu?
2. 0,2 g là bao nhiêu phần trăm của 50 g?
3. Một cái cân có bước số 0,1 g. Bước số ấy để lại độ không đảm bảo đo chuẩn bao nhiêu? @sec:val-one-number-for-the-step chỉ cách làm.
4. Hai sai số không liên quan gì đến nhau thường vào khoảng 3 g và 4 g. Tổng của chúng thường vào khoảng bao nhiêu? @sec:sca-squares-add chỉ cách làm.

Đáp án: 0,92 g/mL; 0,4 phần trăm; $0{,}1/\sqrt{12} = 0{,}03$ g; $\sqrt{3^2 + 4^2} = 5$ g chứ không phải 7 g.

## Dự đoán

Bảng thành phần của phép đo này sẽ có năm dòng. Dòng lớn nhất thuộc về các vạch của ống tiêm, với 2,3 phần trăm. Dòng thứ hai thuộc về cái cân, với 1,2 phần trăm. Bây giờ có người cho bạn mượn một cái cân phòng thí nghiệm tốt gấp mười lần cân nhà bếp. Độ không đảm bảo của khối lượng riêng sẽ nhỏ đi mười lần, còn một nửa, hay hầu như không nhỏ đi? Hãy viết câu trả lời ra giấy. Bạn có thể tự kiểm tra bằng @fig:bud-drag-a-line.
