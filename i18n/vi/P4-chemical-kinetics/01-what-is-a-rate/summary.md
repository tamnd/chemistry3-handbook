---
title: Tóm tắt
source: content/P4-chemical-kinetics/01-what-is-a-rate/summary.md
source_hash: a3897716
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên sủi, một con số giảm dần, và bốn bước từ con số ấy đến một tốc độ. @fig:rat-summary-rate có cả con đường trên một trang, với cái bẫy bên cạnh mỗi bước.

::: figure fig:rat-summary-rate {fig=p4-01-summary-rate width=1}
Tín hiệu, lượng chất, độ tiến triển, tốc độ. Giữa hai tầng là điều bạn phải biết, và bên cạnh là điều sẽ sai khi bạn không biết.
:::

- *Độ tiến triển và tốc độ.* Độ tiến triển đếm số lượt của một phương trình. Tốc độ phản ứng là tốc độ của bộ đếm này cho mỗi lít (@def:rat-extent-and-rate). Nó thuộc về một phương trình đã viết ra.
- *Thể tích.* Khi thể tích thay đổi, nồng độ thay đổi mà không cần phản ứng nào. Hãy đếm lượng chất, hoặc trừ số hạng thứ hai đi (@der:rat-volume-term).
- *Tín hiệu.* Một tín hiệu là một tổng thì chạy cùng nhịp với độ tiến triển, và bạn không cần biết các trọng số (@law:rat-linear-signal). Một cặp phân tử được tính là một phá vỡ điều này, và một điện áp cũng vậy.
- *Lúc cuối.* Một $S_\infty$ sai làm hỏng các điểm muộn nhiều nhất.
- *Độ dốc.* Điểm gần thì nhiễu, điểm xa thì sai. Khoảng cách tốt nhất đi theo căn bậc ba của độ phân tán. Độ trải quan trọng hơn số điểm.
- *Lúc bắt đầu.* Lúc bắt đầu, bạn biết mọi thứ trong bình. Một cát tuyến từ lúc bắt đầu thì quá thấp. Hãy trao nó cho chỗ chính giữa, hoặc dùng cả đường cong.
- *Dụng cụ.* Cảm biến nào cũng đến muộn. Với một phản ứng chậm thì không sao, còn với một phản ứng nhanh thì bạn chỉ thấy cảm biến. Bản ghi không cho bạn biết mình đang ở trường hợp nào. Một thí nghiệm khác thì cho biết.
- *Các bài thực hành.* Đoạn phim của bạn cho một độ dốc với một độ không đảm bảo đo trung thực (@lab:rat-cup-on-the-scale). Áp kế của năm 1921 chỉ cho hằng số đúng khi bạn trừ các cặp ra (@lab:rat-pressure-with-a-pair).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $r = \frac{1}{V}\frac{\mathrm{d}\xi}{\mathrm{d}t}$ | @eq:rat-rate | có một phương trình, và hỗn hợp ở đâu cũng như nhau |
| $\frac{\mathrm{d}c}{\mathrm{d}t} = \nu r - \frac{c}{V}\frac{\mathrm{d}V}{\mathrm{d}t}$ | @eq:rat-volume-term | chất ấy không chảy vào cùng với chất lỏng |
| $\frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}$ | @eq:rat-linear-signal | tín hiệu là một tổng, có một phương trình, biết lúc cuối |
| $u = \frac{u_S}{\sqrt{2}\,h}$ | @eq:rat-noise-of-slope | hai số đọc độc lập ở khoảng cách $h$ về mỗi phía |
| $(kh)_\text{tốt nhất} = \sqrt[3]{3a}$ | @eq:rat-best-distance | một sự giảm bậc một, hai điểm, $a$ nhỏ hơn 1 nhiều |
| $\frac{\text{cát tuyến}}{r_0} = \frac{X}{-\ln(1-X)}$ | @eq:rat-chord | bậc một, cát tuyến từ lúc bắt đầu |
| $\frac{\mathrm{d}S}{\mathrm{d}t} = \frac{c - S}{\tau}$ | @eq:rat-late-sensor | một cảm biến có một thời gian đáp ứng |

Dòng thứ nhất là một định nghĩa. Dòng thứ hai đến dòng thứ sáu là toán học: chúng đúng khi các điều kiện của chúng đúng. Dòng cuối là mô hình của một dụng cụ, và chỉ có thử chính cảm biến của bạn mới cho biết nó tốt đến đâu.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\xi$ | độ tiến triển của phản ứng, mol | @sec:one-reaction-one-rate |
| $r$, $r_0$ | tốc độ phản ứng, và giá trị của nó lúc bắt đầu, mol/(L s) | @sec:one-reaction-one-rate, @sec:the-first-minutes |
| $\nu_\mathrm{J}$ | số tỉ lượng của J, không có đơn vị | @sec:one-reaction-one-rate |
| $S$, $S_0$, $S_\infty$ | tín hiệu bây giờ, lúc đầu, lúc cuối; đơn vị của dụng cụ | @sec:from-a-signal-to-an-amount |
| $h$ | khoảng thời gian từ chỗ chính giữa đến một điểm, s | @sec:a-slope-from-noisy-points |
| $u$, $a$ | độ không đảm bảo đo của một số đọc, và cũng số ấy tính thành phần của số đọc | @sec:a-slope-from-noisy-points |
| $X$ | phần đã phản ứng, không có đơn vị | @sec:the-first-minutes |
| $\tau$ | thời gian đáp ứng của một cảm biến, s | @sec:what-the-instrument-hides |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao trong tốc độ phản ứng có thể tích, và vì sao nó cần một phương trình? (@sec:one-reaction-one-rate)
2. Ba điều nào phải đúng thì bạn mới được dùng $S_\infty - S$? (@sec:from-a-signal-to-an-amount)
3. Hai người lấy độ dốc ở cùng một giây của cùng một đoạn phim và được 10 mg/s và không. Họ đã làm gì? (@sec:a-slope-from-noisy-points)
4. Một cát tuyến trên 10 phần trăm thấp hơn khoảng bao nhiêu, và điều gì làm sai số này gần như biến mất? (@sec:the-first-minutes)
5. Làm sao bạn tìm ra một phần đuôi có thuộc về cảm biến hay không? (@sec:what-the-instrument-hides)
6. Áp kế của năm 1921 đã đếm gì, và vì sao nó không sai? (@sec:the-pressure-of-1921)
