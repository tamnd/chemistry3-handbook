---
title: Chất lượng
source: content/A1-quantitative-analysis/14-quality/index.md
source_hash: a52698a3
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:qua-opening {fig=a1-14-opening-monday-and-today width=1}
Cùng một trang hướng dẫn vào một ngày thứ hai và hôm nay. Công thức không thay đổi. Những thứ nào quanh nó đã thay đổi?
:::

Hôm thứ hai, phương pháp của bạn đúng. Bạn cân một chất rắn tinh khiết, hoà tan nó, chuẩn độ nó, và lấy lại được đúng lượng bạn đã cho vào. Con số tốt đến một phần nghìn, và bạn viết nó vào sổ với một nét gạch đầy tự hào ở dưới.

Hôm nay là một ngày khác. Công thức vẫn là trang giấy ấy. Nhưng chai base đã già thêm bốn tuần, căn phòng ấm hơn, và một đồng nghiệp đã dời cái cân sang bàn khác. Phương pháp cho ra một con số, như nó vẫn luôn làm, với nhiều chữ số y như hôm thứ hai. Làm sao bạn biết nó vẫn còn đúng?

Đây là điều đã xảy ra với những người hiểu về việc cân gần như hơn bất cứ ai khác. Ở viện tiêu chuẩn quốc gia của Hoa Kỳ, người ta so sánh hai quả kilôgam chuẩn với nhau hết lần này đến lần khác trên cùng một cái cân, 217 lần từ tháng 11 năm 1975 đến tháng 6 năm 1988. Hiệu giữa hai miếng kim loại phải giữ nguyên như nó vốn thế. Trong chín năm đầu, các giá trị của nó phân tán quanh một chỗ giữa, khi thì cao hơn, khi thì thấp hơn. Từ năm 1985 trở đi, chúng nằm cao hơn trung bình 0,026 mg [@nistcontrol2012].

Như thế là chưa bằng nửa hạt muối ăn trên cả một kilôgam. Nó còn *nhỏ hơn độ phân tán của một kết quả đơn lẻ*. Vì vậy không giá trị nào, nếu xem riêng, trông có vẻ sai. Ai nhìn từng con số vào ngày của nó, thấy nó tốt, rồi về nhà, thì không thể thấy được.

Làm sao thấy được một điều mà không con số đơn lẻ nào cho thấy? Bạn xếp các con số theo thứ tự chúng đã đến, và nhìn vào thứ tự ấy (@fig:qua-look-here).

::: figure fig:qua-look-here {fig=a1-14-look-here-first width=1}
Hãy nhìn vào đây trước: đừng nhìn một điểm, hãy nhìn các điểm nối tiếp nhau thế nào. Các con số do chúng tôi đặt ra.
:::

Mười ba chương đầu của tập này làm ra một kết quả tốt. Chương này giữ cho một phương pháp tốt suốt một năm. Động từ của nó là động từ cuối cùng, *trả lời* (@fig:qua-field), vì bạn chỉ có thể nói với người khác một con số mà hôm nay bạn dám chịu trách nhiệm, chứ không phải chỉ vào cái ngày bạn kiểm tra phương pháp.

::: figure fig:qua-field {fig=a1-14-field-tell width=1}
Bảy động từ của một phép phân tích. Chương này nói về động từ cuối cùng, và nó nhìn lại sáu động từ kia.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói một phương pháp phải chứng tỏ được gì trước khi đem dùng, và cho ai;
- lập một biểu đồ kiểm soát, đặt các giới hạn của nó và đọc được bốn tín hiệu từ nó;
- tìm ra một sự trôi chậm mà không điểm đơn lẻ nào cho thấy;
- đọc một cuộc so sánh các phòng thí nghiệm, và nói phòng nào bị dịch, phòng nào bị nghiêng, phòng nào bị phân tán;
- lập kế hoạch cho cả một phép phân tích trên một trang giấy, và trả lời kết quả cho người đã hỏi.

## Bạn đã sẵn sàng chưa?

Từ Tập F3 bạn cần trung bình và độ lệch chuẩn $s$ (@def:sca-standard-deviation), và hình chuông của phân bố chuẩn. Bạn cần hai từ cho sự phân tán: *độ lặp lại* cho cùng đôi tay trong cùng một ngày, và *độ tái lập* cho những đôi tay khác ở những phòng thí nghiệm khác (@def:man-reproducibility). Một *mẫu chuẩn* có một giá trị mà người khác đã chứng nhận (@def:man-reference-material). Và từ tập này bạn cần hai ý. *Độ thu hồi* là phần của một lượng đã biết quay trở lại (Chương 2). *Giới hạn phát hiện* là lượng nhỏ nhất mà phương pháp phân biệt được với không có gì (Chương 11).

1. Năm kết quả kiểm soát là 9,9; 10,1; 10,0; 10,3 và 9,7 mg/L. Trung bình và độ lệch chuẩn của chúng là bao nhiêu?
2. Bao nhiêu phần của một hình chuông nằm cách chỗ giữa hơn hai độ lệch chuẩn?
3. Một phương pháp tìm được 45 mg trong 50 mg đã thêm vào. Độ thu hồi là bao nhiêu?
4. Theo quy tắc Horwitz (@eq:man-horwitz), các phòng thí nghiệm phân tán bao nhiêu với một phần khối lượng $10^{-6}$?

Các câu trả lời là: 10,0 và 0,22 mg/L; khoảng 5 phần trăm; 90 phần trăm; 16 phần trăm.

## Dự đoán

Một phương pháp chạy không có lỗi nào. Chuông báo động reo khi một kết quả nằm cách chỗ giữa hơn ba độ lệch chuẩn. Trong 20 ngày làm việc, nó reo bao nhiêu lần dù chẳng có gì sai? Hãy chọn: không bao giờ; khoảng một lần trong 20 tháng như thế; hay khoảng mỗi tuần một lần.

Hãy viết lựa chọn của bạn ra, kèm lí do. @sec:qua-one-in-370 có câu trả lời.
