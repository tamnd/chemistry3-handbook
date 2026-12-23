---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/summary.md
source_hash: 9ebe97cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Cuối Chương 3, thanh kim loại có 0,0678 ± 0,0003 phần trăm magnesium. Bây giờ nó có 0,0678 ± 0,0011. Con số không dời đi, và ta không đọc thêm lần nào. Ta chỉ nhìn các số đọc cũ theo thứ tự chúng ra đời, và mất đi một sự yên tâm mà đáng lẽ ta không bao giờ được có.

- *Hai câu hỏi.* Các số đọc nằm gần nhau đến đâu? Đó là độ chụm, và $s$ trả lời (@def:tru-precision). Trung bình của chúng nằm gần giá trị thật đến đâu? Đó là độ đúng, và riêng các số đọc thì không trả lời được (@def:tru-trueness).
- *Cuộc tìm kiếm.* Nhóm số đọc thứ hai có thể làm lộ một độ chệch, nếu trong nhóm ấy độ chệch được tính khác đi: một giá trị đã biết, một mẫu trắng, một lượng đã biết thêm vào, hai vật và tổng của chúng, một phương pháp khác. Phép thử nào cũng mù trước một thứ gì đó. Ba cách lấy nitơ từ không khí khớp nhau, và cả ba đều cân luôn argon.
- *Thứ tự.* Hãy ghi thời gian. Những gì bạn muốn so sánh thì nên ở trong cùng một vòng. A, B, A khử được độ trôi đều, và những tấm thẻ đã xáo biến mọi độ trôi thành độ phân tán.
- *Các dấu.* Nếu không có gì thay đổi, kết quả thứ nhất và kết quả thứ hai thắng nhiều như nhau. 38 chọi 8 thì cứ 108 000 lần ngẫu nhiên mới có một.
- *$s$ lớn bao nhiêu.* Điều đó tuỳ vào cái gì đã được phép thay đổi: không gì cả, ngày, hay cả phòng thí nghiệm. Vì vậy báo cáo phải nói ra.

Còn khi bạn đã tìm ra một độ chệch? @fig:tru-summary-map có bốn cách, cách tốt nhất đứng trước.

::: figure fig:tru-summary-map {fig=f3-04-summary-map width=1}
Bốn cách xử lí một độ chệch, mỗi cách với trường hợp của nó trong chương này. Đường đứt nét là giá trị thật, chấm là một kết quả, và thanh là độ không đảm bảo của nó. Các độ lớn không vẽ theo tỉ lệ.
:::

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $b = \text{trung bình của rất nhiều số đọc} - \text{giá trị thật}$ | @eq:tru-bias | lúc nào cũng đúng; đây là định nghĩa |
| $\sqrt{b^2 + \sigma^2/N}$ | @eq:tru-typical-error | độ chệch giữ nguyên, và các số đọc không phụ thuộc vào nhau |
| $z = R_1 + R_2 - R_{12}$ | @eq:tru-hidden-offset | số không giữ nguyên trong ba lần cân; hệ số bị sai thì không lộ ra |
| $m_\mathrm{B} - m_\mathrm{A} = R_2 - \frac{R_1 + R_3}{2}$ | @eq:tru-drift | độ trôi đều, và các lần cân cách đều nhau |
| $m = D\,\frac{1 - \rho_\mathrm{air}/\rho_\mathrm{steel}}{1 - \rho_\mathrm{air}/\rho}$ | @eq:tru-air | cân được chỉnh bằng các quả cân thép, trong cùng thứ không khí ấy |
| $s = \sqrt{\frac{\sum d^2}{2N}}$ | @eq:tru-duplicates | không có độ dời giữa kết quả thứ nhất và thứ hai, và cả hai là lặp lại thật |

Công thức cho số không thì không cần khối lượng nào đã biết, và công thức cho độ trôi thì không cần nhiệt kế. Vì thế chúng rất tiện dùng trong bếp.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $b$ | độ chệch, có dấu, cùng đơn vị với các số đọc | @sec:four-targets |
| $x_\mathrm{true}$ | giá trị thật, cùng đơn vị | @sec:four-targets |
| $\sigma$, $s$ | độ lệch chuẩn của một số đọc đơn lẻ: của vô số số đọc, và của các số đọc bạn có | @sec:four-targets |
| $z$ | phần mà số không bị sai cộng vào mỗi số hiện, g | @sec:how-to-find-a-bias |
| $c$ | hệ số bị sai của một cái cân, không có đơn vị | @sec:tru-offset-or-factor |
| $R_1$, $R_2$, $R_{12}$ | số hiện của một vật, của một vật khác, và của cả hai cùng nhau, g | @sec:how-to-find-a-bias |
| $g$ | bước của độ trôi đều từ lần cân này sang lần cân sau, g | @sec:tru-drift |
| $D$, $m$ | số hiện của cân, và khối lượng đang có trên đĩa, g | @sec:tru-air |
| $\rho$ | khối lượng riêng, kg/m³ | @sec:tru-air |
| $d$, $N$ | hiệu giữa hai kết quả của một cặp, và số cặp | @sec:tru-duplicates |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Mười số đọc khớp nhau đến chữ số cuối. Bạn biết gì, và không biết gì? (@sec:four-targets)
2. Làm sao tìm ra số không bị sai khi không có khối lượng nào đã biết, và phép thử ấy bỏ sót lỗi nào? (@sec:how-to-find-a-bias)
3. Vì sao một mẫu trắng làm lộ những điều bạn chưa từng nghĩ đến? (@sec:tru-blank)
4. Tám mẫu thuộc hai loại đang đợi bạn, và máy thì trôi. Bạn làm theo thứ tự nào? (@sec:the-order-of-the-work)
5. Khi nào thì trừ một độ chệch, và khi nào thì nới rộng độ không đảm bảo? (@sec:correct-it-or-carry-it)
6. Nửa câu nào phải đứng sau mỗi $s$? (@sec:the-same-again-or-another)
