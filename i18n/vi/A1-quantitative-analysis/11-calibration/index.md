---
title: Hiệu chuẩn
source: content/A1-quantitative-analysis/11-calibration/index.md
source_hash: 4e584175
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cal-opening {fig=a1-11-opening-two-lines width=1}
Hai lần hiệu chuẩn, mỗi lần mười cái cốc. Cả hai đều có $r^2 = 0{,}99$. Các số chỉ do chúng tôi đặt ra.
:::

Hai người, mỗi người làm mười cốc có một lượng chất màu đã biết, đo chúng bằng một cái máy và kẻ một đường thẳng qua các điểm. Cả hai cho bạn xem cùng một con số ở cuối trang: $r^2 = 0{,}99$. Trông như một điểm cao cho cả hai.

Một trong hai đường không có gì sai. Các điểm của nó nhảy lung tung, và đó là sự không may, đo thêm nhiều lần thì nó nhỏ đi. Đường kia sai 5 phần trăm ở giữa, và dù bạn có đo lại suốt một năm thì nó vẫn sai 5 phần trăm.

Làm thế nào để biết đường nào là đường nào? Nhìn @fig:cal-opening, có lẽ bạn đã nghi ngờ một điều gì. Hãy giữ lấy nó, vì cái máy sẽ không nói cho bạn biết, và con số ở cuối trang cũng không.

Một cái máy không biết miligam là gì. Nó cho một độ cao, một điện áp hoặc một màu. Phải có người làm ra một cái thước biến độ cao ấy thành một lượng chất, và một cái thước sai thì cho lượng sai suốt cả ngày, lượng nào cũng có bốn chữ số. Trong chương này bạn tự làm cái thước, bạn tìm ra nó cong ở đâu, và bạn học phải làm gì khi một món súp làm nó lệch đi. Cuối cùng là câu hỏi nhỏ nhất: ít đến đâu thì vẫn còn là một cái gì đó?

::: figure fig:cal-look-here {fig=a1-11-look-here-first width=1}
Nhìn vào đâu. Đường thẳng giấu lỗi của nó đi. Phía dưới là phần còn lại khi đã bỏ đường thẳng ra.
:::

## Mục tiêu

Sau chương này bạn có thể:

- lập kế hoạch cho các cốc của một lần hiệu chuẩn và cho thứ tự đo chúng;
- đánh giá một đường thẳng theo phần còn lại, và chọn giữa đường thẳng, đường cong và một khoảng ngắn hơn;
- đọc ngược một mẫu và cho biết độ không đảm bảo đo của nó;
- tìm ra bằng một lần thêm đã biết xem mẫu có làm thay đổi cái thước không, và khi có thì dùng phương pháp thêm chuẩn hoặc một chất nội chuẩn;
- cho biết một giới hạn phát hiện, và báo cáo một kết quả nằm dưới giới hạn ấy.

## Bạn đã sẵn sàng chưa?

Bạn cần *đường thẳng tốt nhất* của Tập F3. Đó là đường làm cho tổng các bình phương của các khoảng cách thẳng đứng nhỏ hết mức. Phần còn lại của mỗi điểm là [[residual>|phần dư]] của nó, tức là độ cao đo được trừ đi độ cao của đường thẳng (F3, @sec:fit-votes). Hai công thức ở đó trở lại ở đây: độ phân tán $s$ của các điểm quanh đường thẳng (@eq:fit-scatter) và độ không đảm bảo đo của một giá trị đọc ngược (@eq:fit-read-back).

Từ Tập P2 bạn cần [[absorbance>|độ hấp thụ]] $A$ của một dung dịch có màu. Nó tỉ lệ với nồng độ và với quãng đường đi qua chất lỏng: $A = \varepsilon c l$ (@def:sol-absorbance, @eq:sol-beer-lambert). Chương 10 của tập này nói nhiều hơn về nó, nhưng ở đây thế là đủ.

1. Một đường thẳng có độ dốc 0,050 L/mg và đi qua 0,001 tại số 0. Ở 4 mg/L nó cao bao nhiêu?
2. Số chỉ ở 4 mg/L là 0,199. Phần dư là bao nhiêu?
3. Bốn lần đo một cốc có độ phân tán 0,0012. Độ không đảm bảo đo của trung bình của chúng là bao nhiêu?

Đáp số là: 0,201; $-0{,}002$; 0,0006, vì căn bậc hai của bốn là hai.

## Dự đoán

Một món súp có 2,0 mg/L một chất màu vàng. Trong súp có một thứ gì đó làm tín hiệu của chất màu yếu đi một phần năm. Bạn so nó với các cốc có cùng chất màu ấy trong nước. Bạn tìm được 2,0 mg/L, ít hơn, hay nhiều hơn? Lệch bao nhiêu? Hãy viết ra, kèm một lí do. Câu trả lời ở @sec:cal-tilt.
