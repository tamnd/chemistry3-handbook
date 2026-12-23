---
title: Nhiều phòng thí nghiệm
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/index.md
source_hash: c292e180
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:man-opening {fig=f3-11-opening width=1}
Một loại bột ở mười một phòng thí nghiệm. Mỗi con số là trung bình của các kết quả mà một phòng đã báo cáo cho iodine, tính bằng mg trong 1 kg. Thứ tự quanh cái chai không có ý nghĩa gì. Dữ liệu: [@phillips2016, Table 2].
:::

Tháng 1 năm 2016, 33 phòng thí nghiệm nhận được mỗi nơi một gói hàng. Người gửi là NIST, viện đo lường quốc gia của Hoa Kỳ. Trong mỗi gói có một chai đựng 30 viên vitamin và khoáng chất. Một lá thư nhờ phòng thí nghiệm nghiền cả ba mươi viên, trộn bột thật đều, cân ra ba phần, và tìm lượng iodine (iot) trong mỗi phần bằng phương pháp của chính mình. Thư không nói nên chờ đợi bao nhiêu [@phillips2016, pages 2 and 6].

Mười một phòng gửi kết quả về. Đây là ba phòng trong số đó, tính bằng mg iodine trong 1 kg bột:

| Phòng thí nghiệm | Phần thứ nhất | Phần thứ hai | Phần thứ ba | Trung bình | $s$ |
| ----- | --- | --- | --- | --- | --- |
| L118 | 142 | 141 | 140 | 141 | 1,0 |
| L115 | 126 | 123 | 123 | 124 | 1,7 |
| L137 | 202 | 204 | 207 | 204 | 2,5 |

Đây là những người làm việc cẩn thận. Ở cả ba phòng, độ phân tán không chạm tới 2 phần trăm của trung bình. Nếu trong tay chỉ có một trong ba báo cáo này, bạn sẽ tin nó. Nhưng chúng không thể cùng đúng. @fig:man-opening cho thấy trung bình của cả mười một phòng, và chúng đi từ 103 đến 204.

Cơ thể cần iodine, mỗi ngày một ít, và quá nhiều iodine cũng gây hại. Vậy sẽ có người đọc một con số như thế rồi quyết định cho gì vào viên thuốc. Bạn tin ai?

1. Phòng L118. Ba kết quả của phòng này hợp nhau nhất, nên phòng này đo tốt nhất.
2. Không tin ai. Hãy lấy trung bình của cả mười một phòng, và các sai số bù trừ cho nhau.
3. Các phòng ở giữa. Những phòng ở hai đầu đã làm nhầm.

NIST biết câu trả lời trước khi gói hàng lên đường. Viện đã đo iodine trong các viên này bằng hai phương pháp rất ít giống nhau, và chứng nhận 130,9 mg/kg. Khoảng cho 95 phần trăm rộng 6,5 về mỗi phía [@phillips2016, page 6]. Bây giờ hãy nhìn lại L118. Các kết quả của phòng này nằm cao hơn giá trị chứng nhận từ 9 đến 11, tức là ở ngoài khoảng ấy. Phòng L123 tìm được 122, 129 và 143. Trông thì cẩu thả, mà trung bình lại là 131,3.

Vậy các lần đo lặp lại trong một phòng không cho bạn biết phòng ấy tốt đến đâu. Thế thì chúng cho biết điều gì? Và bạn làm gì khi trong tay chỉ có một báo cáo, mà không có NIST nào biết câu trả lời?

## Mục tiêu

Sau chương này bạn có thể:

- tách độ phân tán của một thí nghiệm liên phòng thành phần trong từng phòng và phần giữa các phòng;
- nói hai báo cáo về cùng một thứ có trái nhau hay không;
- ước lượng các phòng tốt sẽ lệch nhau bao nhiêu, khi bạn chỉ biết có bao nhiêu chất;
- tìm một giá trị chung từ nhiều giá trị, với những lá phiếu bằng nhau và không bằng nhau, và thấy được khi nào độ không đảm bảo đã nêu là quá nhỏ;
- cho một phòng thí nghiệm điểm số của nó;
- nói mẫu chuẩn là gì, và thử việc của chính mình bằng một mẫu đã biết.

## Bạn đã sẵn sàng chưa?

1. Ba kết quả là 126, 123 và 123. Hãy tìm trung bình và độ lệch chuẩn. Cách làm có trong @sec:a-typical-distance.
2. Một kết quả phân tán 6 mg. Trung bình của bốn kết quả như vậy phân tán bao nhiêu? Câu trả lời có trong @sec:the-mean-of-many.
3. Độ lặp lại của một phương pháp khác với độ chụm của nó ở nhiều phòng thí nghiệm như thế nào? Xem @sec:tru-three-sizes.
4. Hãy viết 1 mg trong 1 kg thành phần khối lượng, dưới dạng luỹ thừa của mười. Xem @sec:usi-parts-in-a-million.

Đáp án: trung bình là 124 và $s$ là 1,7. Trung bình của bốn kết quả phân tán 3 mg. Với độ lặp lại, không có gì thay đổi giữa các kết quả, còn giữa các phòng thí nghiệm thì mọi thứ đều thay đổi: nơi làm, người làm và dụng cụ. Phần khối lượng là $10^{-6}$.

## Dự đoán

NIST làm một thí nghiệm liên phòng khác với cadmium (cađimi) trong sô cô la làm bánh, và 21 phòng tham gia. Trong 1 kg sô cô la có 0,07 mg cadmium. Trong 1 kg viên vitamin có 130 mg iodine, nhiều hơn gần hai nghìn lần. Trong thí nghiệm nào các phòng lệch nhau nhiều hơn, tính theo phần trăm của giá trị? Hãy viết ra phỏng đoán của bạn và một lí do. Phần thứ tư có câu trả lời.
