---
title: Khớp đường cong
source: content/F5-programming-and-data-for-chemists/05-fitting/index.md
source_hash: 2cee8950
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cur-opening {fig=f5-05-opening-two-outputs width=1}
Một chương trình, cùng 21 điểm, và hai giá trị đầu. Cả hai lần chạy đều kết thúc mà không có thông báo nào.
:::

Một phẩm màu phai dần dưới ánh sáng, và người ta hỏi chương trình hằng số của nó. Chương trình nhận 21 số đo, từ lúc đầu đến phút thứ tư. Nó còn cần một con số đoán trước cho hằng số $k$, vì nó phải bắt đầu ở đâu đó. Với số đoán 0,3, nó làm việc một thoáng rồi in ra 1.000 mỗi phút. Một người bạn chạy đúng chương trình ấy với đúng những số đo ấy, nhưng số đoán là 6. Chương trình của bạn ấy cũng làm việc một thoáng, rồi in ra 67084.103 mỗi phút.

Không một lời cảnh báo. Không một dòng chữ đỏ. Cả hai con số đều có ba chữ số thập phân, và số thứ hai còn có nhiều chữ số hơn ở phía trước. Nếu chỉ thấy một trong hai số, bạn có tin nó không?

Hãy vẽ chúng ra, và chẳng còn gì phải hỏi. Đường cong thứ nhất đi qua tất cả các điểm. Đường cong thứ hai rơi xuống không trước cả số đo thứ hai, rồi nằm bẹp dưới sàn trong khi phẩm màu vẫn còn đó.

::: figure fig:cur-plot-shows-it {fig=f5-05-plot-shows-it width=1}
Hai câu trả lời vẽ thành đường cong. Các điểm được tính từ $\mathrm{e}^{-t}$, nên ở đây chúng ta biết chắc $k = 1$ mỗi phút là đúng.
:::

Một chương trình đi tìm đường cong tốt nhất, sao lại đưa ra một thứ như vậy? Nó đã làm đúng những gì quy tắc của nó bảo. Phép khớp không nhìn khắp cả vùng để tìm chỗ thấp nhất. Nó đứng ở nơi bạn đặt nó, dò độ dốc của mặt đất dưới chân, rồi bước một bước xuống dốc. Khi không còn thấy dốc nữa, nó dừng lại và cho bạn biết nó đang đứng ở đâu. Có thể nó đã ở dưới thung lũng. Cũng có thể nó đang ở trên một cao nguyên, cách xa mọi thứ.

::: figure fig:cur-three-views {fig=f5-05-three-views-fit width=1}
Một phẩm màu đang phai, nhìn theo ba cách. Cốc nước nhạt dần, từng phân tử biến đổi vào những lúc không ai đoán trước được, và đồ thị có các điểm cùng một đường cong. Chương trình chỉ thấy các điểm.
:::

Trong chương này, bạn làm hai bước của một phép khớp bằng bút chì. Sau đó một chương trình dài vài dòng làm đúng những bước ấy, và chúng ta cho nó xuất phát từ những chỗ tốt và những chỗ xấu. Tiếp theo là hai câu hỏi mà không chương trình nào trả lời thay bạn: tôi được dùng mô hình nào, và tôi tin được con số sau dấu ± đến đâu? Cuối chương có một cốc nước ấm, kéo dài một giờ, và một bảng số năm 1921 đang đợi hằng số đầu tiên của bạn.

## Mục tiêu

Sau chương này bạn có thể:

- nói chương trình làm gì khi nó khớp một đường cong, và làm bằng tay hai bước của việc ấy;
- đọc những giá trị đầu tốt từ đồ thị;
- nhận ra một cuộc đi đã lạc, và tìm ra câu trả lời giả bằng cách xuất phát từ mười chỗ;
- so sánh hai mô hình mà không cần $r^2$, và nói dữ liệu không cho bạn biết điều gì;
- đưa ra một độ không đảm bảo có tính cả độ phân tán từ lần đo này sang lần đo khác.

## Bạn đã sẵn sàng chưa?

1. Một đường thẳng đi ngang qua chỗ của một điểm ở độ cao 0,60, còn điểm ấy nằm ở 0,55. Phần dư bằng bao nhiêu, và phương pháp bình phương tối thiểu làm gì với nó?
2. Khi $k$ tăng một chút, $\mathrm{e}^{-kt}$ thay đổi nhanh đến đâu?
3. Phương pháp Newton tìm chỗ mà đường cong bằng không. Trong một bước, nó làm gì?
4. Một phân rã bậc một có chu kì bán huỷ 7,7 phút. $k$ bằng bao nhiêu?

Đây là đáp án. Câu 1: phần dư là $0{,}55 - 0{,}60 = -0{,}05$ (@def:fit-residual). Phương pháp bình phương tối thiểu bình phương nó lên rồi cộng với bình phương của tất cả các điểm khác (@def:fit-best-line). Câu 2: độ dốc là $-t\,\mathrm{e}^{-kt}$, theo các quy tắc ở @def:slo-derivative và @der:slo-exp. $k$ càng lớn thì đường cong càng thấp. Câu 3: nó đi theo tiếp tuyến xuống đến số không, rồi từ đó nhìn lại (@der:num-newton). Câu 4: $k = \ln 2/\qty{7.7}{min} = \qty{0.090}{1/min}$.

## Dự đoán

Có người đo một phẩm màu phai từ 1 xuống gần như không còn gì. Số đo nào cũng có sai số khoảng 0,02, lúc đầu cũng như lúc cuối. Cô ấy tìm $k$ theo hai cách. Cách thứ nhất, cô lấy logarit của từng số đo rồi vẽ đường thẳng tốt nhất. Cách thứ hai, cô khớp chính đường cong. Hai hằng số có bằng nhau không? Nếu không, bạn tin số nào hơn? Hãy viết ra dự đoán của bạn cùng một lí do. @sec:cur-equal-errors có 4000 lần đo kiểu này.
