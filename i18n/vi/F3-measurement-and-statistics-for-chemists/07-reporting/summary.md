---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/summary.md
source_hash: 9579bee4
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba nhà hoá học có cùng bốn lần cân và đã nộp 2,3001 ± 0,0018 g, ± 0,0009 g và ± 0,0029 g. Giờ bạn nói được số nào là số nào, và biết mỗi người đã quên điều gì. Họ bỏ sót ba bốn chữ.

- *Các chữ số.* Cho độ không đảm bảo đo chuẩn một chữ số, hoặc hai nếu nó bắt đầu bằng 1 hay 2. Giá trị dừng ở cùng hàng thập phân (@sec:rep-where-the-value-ends). Giá trị làm tròn ở đó hầu như không mất gì.
- *Dấu.* Dấu ± có thể là độ phân tán của từng số đọc, độ không đảm bảo của trung bình, khoảng cho 95 trên 100, hoặc giới hạn của nhà sản xuất. Trước khi tính với nó, hãy đưa nó về một độ không đảm bảo đo chuẩn (@sec:rep-back-to-u).
- *Ít số đọc.* Hai độ không đảm bảo đo chuẩn chỉ chứa trung bình trong 95 trên 100 trường hợp khi $u$ được biết rõ. Với hai số đọc thì là 70. Hệ số $t_{95}$ sửa được chỗ này, và với ba số đọc nó đã là 4,30 (@law:rep-few-readings). Nó không sửa được gì nếu phương pháp sai.
- *Số 95 thuộc về cái gì.* Nó là tỉ lệ trúng của cách làm khoảng. Nó không cho biết khoảng của riêng bạn có trúng hay không, và không nói số đọc tới sẽ nằm ở đâu.
- *Làm tròn.* Làm tròn một lần, ở cuối, và cho đến lúc đó giữ thừa hai chữ số.
- *Bảng và đồ thị.* Đơn vị đứng ở đầu cột, ô trống nói rõ vì sao nó trống, và mỗi thanh có nghĩa ghi trong chú thích. Một khác biệt phải có thanh của riêng nó trước khi bạn gọi nó là rõ ràng.
- *Gần bằng không.* −0,2 ± 0,3 mg/L là một kết quả. Ai viết "không" hoặc "không tìm thấy" thay cho nó thì để lại cho mọi người lấy trung bình sau này một độ chệch mà đo thêm bao nhiêu cũng không xoá được.

@fig:rep-summary-map đi theo bốn con số của Rayleigh từ cái cân đến bản báo cáo.

::: figure fig:rep-summary-map {fig=f3-07-summary-map width=1}
Từ bốn số đọc đến một báo cáo, trong năm bước. Chỉ bước thứ tư vứt bỏ chữ số.
:::

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $u_\mathrm{total} = u\,\sqrt{1 + \frac{1}{12}\left(\frac{d}{u}\right)^2}$ | @eq:rep-rounding | bước $d$ không lớn hơn $u$ nhiều, để mọi chỗ trong một bước có khả năng như nhau |
| $U = k\,u$ | @eq:rep-coverage | lúc nào cũng đúng; nhưng $k = 2$ chỉ có nghĩa là 95 trên 100 với một hình chuông có $u$ biết rõ |
| $1 - 2^{1-N}$ | @eq:rep-bracket | các số đọc không phụ thuộc nhau, khả năng cao quá bằng khả năng thấp quá; không cần hình chuông |
| $\bar{x} \pm t_{95}\,\frac{s}{\sqrt{N}}$ | @eq:rep-few-readings | các số đọc theo hình chuông và không phụ thuộc nhau |
| $\bar{x} \pm t_{95}\,s\,\sqrt{1 + \frac{1}{N}}$ | @eq:rep-one-more | như trên, và số đọc tới đến từ cùng một đám đông |
| $D > 2{,}83\,u$ | @eq:rep-clear | hai trung bình có cùng $u$ biết rõ |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $u$, $u(\bar{x})$ | độ không đảm bảo đo chuẩn, và của một trung bình, cùng đơn vị với giá trị | @sec:rep-digits-of-the-doubt |
| $d$ | bước mà một số được làm tròn đến, cùng đơn vị | @sec:rep-where-the-value-ends |
| $U$ | nửa bề rộng của một khoảng rộng, cùng đơn vị | @sec:rep-one-sign |
| $k$ | hệ số giữa $U$ và $u$, không có đơn vị | @sec:rep-one-sign |
| $a$ | giới hạn của nhà sản xuất, cùng đơn vị với giá trị | @sec:rep-back-to-u |
| $s$, $N$ | độ lệch chuẩn của từng số đọc, và số lượng số đọc | @sec:rep-one-sign |
| $t_{95}$ | hệ số cho 95 trên 100 khi có ít số đọc, không có đơn vị | @sec:rep-wider-factor |
| $D$ | khoảng cách giữa hai trung bình, cùng đơn vị | @sec:rep-overlap |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Trung bình là 14,2368 g, và $u$ là 0,0312 g. Bạn viết gì, và vì sao giá trị dừng ở đó? (@sec:rep-where-the-value-ends)
2. Một cái bình ghi ± 0,10 mL. Vì sao bạn không chia cho hai? (@sec:rep-back-to-u)
3. Vì sao khoảng từ hai số đọc thường hẹp quá? (@sec:rep-two-readings)
4. Số 95 hứa điều gì, và hứa với ai? (@sec:rep-what-95-promises)
5. Hai thanh chồng lên nhau. Bạn tính gì trước khi nói bất cứ điều gì? (@sec:rep-overlap)
6. Phân tích nước tinh khiết cho −0,1 mg/L. Ghi gì vào bảng, và viết số không thì hại ai? (@sec:rep-mean-of-hidden)
