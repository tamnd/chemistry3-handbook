---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/summary.md
source_hash: 04fd35ce
translator: agent:vi-2026-12
reviewed_by: ""
---

Một giá trị trong 24 giá trị đã đẩy trung bình của một loại bột mì ra khỏi đám của chính nó. @fig:odd-summary-map có đường về trong một hình.

::: figure fig:odd-summary-map {fig=f3-10-summary-map width=1}
Đồng trong bột mì qua ba bước. (a) Các chấm cho thấy một đám, và trung bình không nằm trong đám ấy. Giá trị 28,95 ở ngoài thang. (b) Giá trị nằm xa vượt quá giới hạn của phép thử và ở sát trần. (c) Bản báo cáo cho kết quả khi không có nó và khi có nó. Dữ liệu: [@possolo2015, example E22].
:::

- *Cái tên.* Một giá trị bất thường nằm xa phần lớn bộ của nó (@def:odd-outlier). Cái tên nói giá trị ấy ở đâu chứ không nói nó là gì.
- *Nguyên nhân đến trước.* Lỗi viết nhầm, trục trặc, lấy nhầm mẫu và máy còn nguội đều để lại dấu vết. Hãy nhìn vào sổ, và đo thêm một lần phần mẫu còn lại. Một lí do là tốt nếu bạn cũng sẽ dùng nó cho một giá trị ở giữa.
- *Điểm giữa và bề rộng.* Trung vị và MAD đứng vững chừng nào số đọc hỏng còn ít hơn một nửa (@def:odd-median, @def:odd-mad). Chúng cũng có giá: với những số đọc tốt, trung vị phân tán nhiều hơn trung bình khoảng một phần năm.
- *Xa đến đâu.* Trong một bộ lớn, thế nào cũng có số đọc tốt nằm rất xa. Vì vậy giới hạn của phép thử Grubbs lớn dần theo số lượng số đọc. Ở mức 5 phần trăm, nó đánh dấu một số đọc tốt trong 5 trên 100 bộ tốt.
- *Điều phép thử không thấy.* Hai giá trị nằm xa có thể che cho nhau. Trong một bộ nhỏ, không giá trị nào nằm xa hơn cái trần (@der:odd-ceiling), và với ba số đọc thì phép thử gần như mù.
- *Hai số tốt nhất trong ba.* Chúng phân tán 0,80, trong khi cả ba cho 0,58, và chúng trông đẹp hơn thực tế (@ex:odd-best-two). Khi nghi ngờ một trong ba số, hãy đọc số thứ tư hoặc báo cáo số đứng giữa.
- *Bản báo cáo.* Giá trị nào cũng ở lại trong bảng. Người đọc được biết bạn đã để gì ra ngoài, theo quy tắc nào, và kết quả sẽ là bao nhiêu nếu có nó.
- *Giữa tất cả và không gì cả.* Một lá phiếu có hạn cho giá trị nằm xa kéo chỉ đến một giới hạn (@lab:odd-flour). Nó cho 3,21 µg/g với bột mì, và không kết quả nào bị gạch.
- *Hai đám.* Nhiều giá trị nằm xa có chung một nguyên nhân là một đám thứ hai, và không quy tắc nào cho một điểm giữa mô tả được cả hai (@lab:odd-coins).
- *Khi giá trị nằm xa chính là câu trả lời.* Trung vị mô tả những cái khác. Trước khi chọn, hãy hỏi con số dùng để làm gì.

Còn 28,95? Chúng ta không biết chuyện gì đã xảy ra với nó. Không có nó, bột mì có 3,21 µg/g đồng với độ không đảm bảo 0,14, và có nó thì 4,28 với 1,08. Số thứ nhất là kết quả của chúng ta. Số thứ hai đứng bên cạnh, cho người đọc nào không đồng ý.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{MAD} = \text{trung vị của } \lvert x_i - \text{trung vị}\rvert$ | @eq:odd-mad | luôn luôn; đây là một định nghĩa |
| $s \approx 1{,}4826\,\mathrm{MAD}$ | @eq:odd-robust-s | đám trông giống hình chuông, và ít hơn một nửa số đọc bị hỏng |
| $G = \frac{\lvert x_\text{xa} - \bar{x}\rvert}{s}$ | @eq:odd-grubbs | luôn luôn, nếu các số đọc không bằng nhau hết; $s$ được tính từ cũng những số đọc ấy |
| $G_\text{giới hạn} = \frac{N-1}{\sqrt{N}}\sqrt{\frac{t^2}{N-2+t^2}}$ | @eq:odd-grubbs-limit | các số đọc đến từ một hình chuông, và nhiều nhất một số là kẻ lạ |
| $G \le \frac{N-1}{\sqrt{N}}$ | @eq:odd-ceiling | luôn luôn |

Không công thức nào trong bảng nói được *vì sao* một giá trị nằm xa.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | số lượng số đọc | @sec:the-value-in-the-middle |
| $\bar{x}$, $s$ | trung bình và độ lệch chuẩn của mọi số đọc, đơn vị của $x$ | @sec:look-for-the-cause |
| MAD | trung vị của các khoảng cách đến trung vị, đơn vị của $x$ | @sec:odd-mad |
| $x_\text{xa}$ | số đọc nằm xa trung bình nhất | @sec:odd-farthest |
| $G$ | khoảng cách từ số ấy đến trung bình, tính bằng $s$, không có đơn vị | @sec:odd-farthest |
| $t$ | hệ số của Student cho $N-2$ bậc tự do và khả năng $0{,}05/N$ cho cả hai phía cộng lại | @sec:odd-grubbs-test |
| $d$ | khoảng cách từ số đọc nằm xa đến trung bình, đơn vị của $x$ | @sec:odd-ceiling |
| $g$, $L$ | khoảng cách giữa hai số của một cặp, và khoảng cách từ số đọc thứ ba đến điểm giữa của cặp | @sec:odd-three |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Hãy nêu bốn nguyên nhân của một giá trị nằm xa và dấu vết mà mỗi nguyên nhân để lại. (@sec:look-for-the-cause)
2. Làm sao bạn thử xem lí do để gạch bỏ một số đọc có tốt không? (@sec:look-for-the-cause)
3. Vì sao một số đọc nằm xa không kéo được trung vị đi, và cái gì thì kéo được? (@sec:the-value-in-the-middle)
4. Vì sao giới hạn cho $G$ lớn dần theo số lượng số đọc? (@sec:how-far-is-too-far)
5. Vì sao trong mười số đọc, không số nào nằm cách trung bình hơn ba độ lệch chuẩn được? (@sec:a-ceiling-for-every-test)
6. Hai trong ba số đọc hợp nhau. Vì sao trung bình của chúng là một đáp số tệ hơn trung bình của cả ba? (@sec:the-price-of-throwing-away)
