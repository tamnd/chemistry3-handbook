---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/summary.md
source_hash: e63b8ad8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thanh kim loại cho 100 kết quả, và không kết quả nào là kết quả đúng. @fig:sca-summary-map gom cả con đường vào một hình, từ các số đọc đến dòng chữ trên nhãn.

::: figure fig:sca-summary-map {fig=f3-03-summary-map width=1}
Cuối cùng cũng có nhãn cho thanh kim loại. (a) Các số đọc làm thành một đám đông rộng $s$. Bạn thấy 99 trong số 100, vì kết quả lẻ loi 0,082 nằm ngoài thang đo. (b) Trung bình của tất cả có đám đông riêng, hẹp hơn $\sqrt{N}$ lần. (c) Cái đẩy mà mọi số đọc có chung không nằm trong hai đám đông ấy, và đọc thêm cũng không làm nó lộ ra. Số liệu: [@youden1984, Table 6].
:::

- *Biểu đồ tần số.* Nhiều số đọc làm thành một hình dạng, và hình dạng ấy vững hơn mọi số đọc. Các ngăn do bạn chọn, nên hãy thử hai hoặc ba bề rộng (@def:sca-histogram).
- *Độ lệch chuẩn.* Đó là khoảng cách tiêu biểu đến trung bình. Bình phương làm mất dấu, và các bình phương cộng lại khi nhiều độ phân tán gặp nhau. Tổng được chia cho $N - 1$, vì trung bình lấy từ chính các số đọc ấy (@def:sca-standard-deviation).
- *Hình chuông.* Khi nhiều nguyên nhân nhỏ cộng lại, các số đọc theo cùng một đường cong. Hai phần ba nằm trong một $s$ quanh trung bình, và 19 trong 20 nằm trong hai $s$ (@mod:sca-bell). Nhiều đám đông có thật chỉ gần giống nó, và có đám thì không.
- *Trung bình của nhiều số đọc.* Nó phân tán $s/\sqrt{N}$. Bốn lần công việc thì độ phân tán giảm một nửa, và thêm một chữ số thì tốn gấp trăm lần công (@law:sca-mean-of-many).
- *Độ không đảm bảo của $s$.* Từ ba số đọc, $s$ có độ không đảm bảo bằng một nửa, và từ năm mươi thì bằng một phần mười. Các số đọc cũ của cùng phương pháp giúp được bạn.
- *Đo lặp lại không làm được gì.* Sai số mà mọi số đọc có chung ở lại trong trung bình, còn nguyên. Các gói đồng xu khác nhau gấp ba lần rưỡi điều định luật nói trước.

Còn cái nhãn? Trung bình là 0,0678 phần trăm magnesium, và $s/\sqrt{100}$ là 0,0003 phần trăm. Đó là tất cả những gì độ phân tán có thể cho ta biết. Đây chưa phải là lời cuối, vì nó không nói gì về cái đẩy chung. Chương 4 đi tìm một cái đẩy như thế.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\bar{x} = \frac{x_1 + \dots + x_N}{N}$ | @eq:sca-mean | lúc nào cũng đúng; đây là định nghĩa |
| $s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{N-1}}$ | @eq:sca-standard-deviation | lúc nào cũng đúng, với hai số đọc trở lên; đây là định nghĩa |
| $s_\mathrm{sum}^2 = s_1^2 + s_2^2$ | @eq:sca-squares-add | hai số đọc không phụ thuộc vào nhau |
| $u(\bar{x}) = \frac{s}{\sqrt{N}}$ | @eq:sca-mean-of-many | không số đọc nào phụ thuộc vào số khác; sai số chung không nằm trong đó |
| $\frac{u(s)}{s} \approx \frac{1}{\sqrt{2(N-1)}}$ | @eq:sca-s-of-s | các số đọc theo hình chuông, và $N$ không quá nhỏ |
| $s_\mathrm{means}^2 = s_g^2 + \frac{s^2}{N}$ | @eq:sca-shared-part | các nhóm $N$ số đọc, mỗi nhóm có một cái đẩy riêng |

Hai công thức đầu là định nghĩa, và không phép đo nào chỉ ra được là chúng sai. Các công thức khác dựa trên những giả định về các số đọc. Khi độ phân tán nói trước và độ phân tán tìm thấy không khớp nhau, có một giả định sai, và biết được điều đó thì đáng công.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | số lượng số đọc, không có đơn vị | @sec:a-typical-distance |
| $x_i$ | số đọc thứ $i$, có đơn vị của nó | @sec:a-typical-distance |
| $\bar{x}$ | trung bình của các số đọc, cùng đơn vị | @sec:a-typical-distance |
| $s$ | độ lệch chuẩn của các số đọc, cùng đơn vị | @sec:a-typical-distance |
| $\sigma$ | độ lệch chuẩn mà vô số số đọc sẽ cho, cùng đơn vị | @sec:how-well-do-you-know-s |
| $e_1$, $e_2$ | khoảng cách từ hai số đọc đến trung bình thật của chúng, cùng đơn vị | @sec:the-mean-of-many |
| $u(\bar{x})$ | độ không đảm bảo đo chuẩn của trung bình, ở đây là $s/\sqrt{N}$, cùng đơn vị | @sec:the-mean-of-many |
| $s_g$ | độ phân tán của những cái đẩy mà cả nhóm có chung, cùng đơn vị | @sec:what-repeating-cannot-do |
| $b$ | cái đẩy giống nhau cho mọi số đọc, cùng đơn vị | @sec:what-repeating-cannot-do |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Bạn vẽ cùng những số đọc với hai bề rộng ngăn, lần đầu thấy một ngọn đồi, lần sau thấy hai. Bạn tin điều gì? (@sec:one-hundred-analyses)
2. Vì sao tổng bình phương quanh trung bình của mẫu lại nhỏ quá? (@sec:a-typical-distance)
3. Hình chuông từ đâu ra, và làm sao để có một đám đông không theo hình chuông? (@sec:where-the-bell-comes-from)
4. Khi bạn đọc nhiều lần hơn, con số nào giảm, $s$ hay $s/\sqrt{N}$, và mỗi con số nói điều gì? (@sec:the-mean-of-many)
5. Ba số đọc trùng nhau đến chữ số cuối. Bạn biết gì về độ phân tán? (@sec:how-well-do-you-know-s)
6. Bạn thay đổi điều gì, nếu muốn tìm một sai số mà mọi số đọc của bạn có chung? (@sec:what-repeating-cannot-do)
