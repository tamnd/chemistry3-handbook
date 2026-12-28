---
title: Tóm tắt
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/summary.md
source_hash: 16bb0abd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một máy đếm hiện 12 rồi hiện 7, mà không có gì xảy ra cả. Các phân rã đến ngẫu nhiên, và một số đếm là một lần gieo của rất nhiều con xúc xắc. Nhưng sự ngẫu nhiên có một độ lớn. Với một số đếm, độ lớn ấy là căn bậc hai của số đếm, và chỉ với con số này bạn nói được mình biết gì và không biết gì.

Hãy lấy lời dự đoán của bạn ra. Muốn chắc hơn mười lần, bạn cần số tiếng gấp một trăm lần, tức là 100 phút.

::: figure fig:sur-summary {fig=p10-04-summary-count-with-its-doubt width=1}
Con đường của một con số: từ những tiếng lách tách đến một kết quả mà ai đó dùng được.
:::

- *Thống kê đếm* (@def:sur-counting-statistics). Độ không chắc là $u(n) = \sqrt{n}$ @eq:sur-root. Tính bằng phần trăm, nó giảm theo căn bậc hai: 100 tiếng cho 10 phần trăm, 10 000 tiếng cho 1 phần trăm.
- *Xác suất của từng số đếm* chỉ suy ra từ trung bình @eq:sur-poisson. Với trung bình 4, không có tiếng nào trong 1,8 phần trăm số trường hợp. Nếu đáng lẽ có 3, thì không có tiếng nào trong 5 phần trăm.
- *Một hình chuông* có độ phân tán $\sqrt{m}$ là đủ khi trung bình từ khoảng 25 trở lên.
- *Số đếm nền* (@def:sur-background). Tường, không khí, bầu trời và chính máy đếm cũng kêu lách tách. Tốc độ đếm thực là một hiệu, và bình phương của các độ không chắc cộng lại @eq:sur-net.
- *Chia thời gian* đi theo căn bậc hai của các tốc độ đếm @eq:sur-share. Thung lũng ấy phẳng, và chỉ những cách chia lệch hẳn mới tệ.
- *Một vòng lính gác* đã đưa số đếm nền của Libby từ 500 xuống vài tiếng mỗi phút, và nhờ vậy gỗ cổ đọc được.
- *Hai vạch.* $L_\mathrm{C} = 1{,}645\sqrt{2B}$ quyết định sau khi đo @eq:sur-critical. $L_\mathrm{D} = 2{,}71 + 2L_\mathrm{C}$ cho biết trước khi đo những gì hầu như sẽ không bị bỏ sót @eq:sur-detect.
- *Hiệu suất đếm* (@def:sur-efficiency) dẫn từ tiếng lách tách đến becquerel. Người ta đo nó bằng một mẫu chuẩn.
- *Thời gian chết* (@def:sur-dead-time). Sau mỗi tiếng lách tách, máy đếm mù trong khoảnh khắc. Những mất mát nhỏ thì hiệu chỉnh được @eq:sur-dead, những mất mát lớn thì không.
- *Phổ gamma* (@def:sur-gamma-spectrum). Một đỉnh có một cái tên, và một vạch thứ hai là bằng chứng của nó.

## Chỗ hay sai, và cách tránh

| Chỗ sai | Cách tránh |
| --- | --- |
| Bạn đi tìm một nguyên nhân đằng sau 12 và 7 | Trước hết hãy so hiệu với độ không chắc của nó |
| Bạn lấy căn của một tốc độ đếm | Khai căn trước, rồi mới chia cho thời gian |
| Bạn trừ các độ không chắc vì bạn trừ các số đếm | Các bình phương cộng lại, cho tổng cũng như cho hiệu |
| Bạn viết $0 \pm 0$ sau một giờ im lặng | Dưới ba tiếng, với rủi ro một trên hai mươi |
| Bạn đọc "không phát hiện" thành "không có" | Hãy hỏi phương pháp ấy sẽ thấy được đến đâu |
| Bạn bỏ những số đếm thực dưới không | Hãy giữ chúng, nếu không thì trung bình của các mẫu sạch trông như bẩn |
| Bạn so số tiếng của hai máy đếm | Trước hết hãy đổi ra becquerel |
| Bạn gọi tên một nuclit từ một đỉnh | Hãy tìm vạch thứ hai của nó, hoặc nói ra điều kiện |
| Bạn ngạc nhiên vì một kết quả lạ trong một trăm kết quả | Hãy nhân xác suất nhỏ ấy với một trăm |

## Năm câu hỏi cho ngày mai

1. Vì sao một lần đếm lâu hơn có độ không chắc lớn hơn, và vì sao nó vẫn tốt hơn?
2. Vạch mà bạn dùng trước khi đo khác vạch mà bạn dùng sau khi đo ở chỗ nào?
3. Một người bạn cho bạn xem một kết quả có năm chữ số từ một số đếm duy nhất là 900. Bạn tin được mấy chữ số?
4. Vì sao một vòng những máy đếm khác làm cho máy đếm ở giữa yên tĩnh hơn?
5. Bạn phải biết gì trước khi gọi một đỉnh ở 662 keV là caesium-137 (xesi)?
