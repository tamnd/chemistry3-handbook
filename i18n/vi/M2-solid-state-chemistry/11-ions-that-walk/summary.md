---
title: Tóm tắt
source: content/M2-solid-state-chemistry/11-ions-that-walk/summary.md
source_hash: 91a35d24
translator: agent:vi-2026-12
reviewed_by: ""
---

Mẩu chì fluoride nóng của Faraday dẫn điện vì các ion fluoride đi xuyên qua nó. Ông không thể biết điều đó. Ông thấy một chất rắn cư xử như một chất lỏng, ghi lại cẩn thận, và để câu hỏi lại cho người khác.

Hãy lấy dự đoán của bạn ra. Sau một giờ ở 1000 K, chỗ trống cách điểm xuất phát khoảng một milimét. Nếu bạn viết là một mét, bạn đã nghĩ đến một người chạy có kế hoạch. Nếu bạn viết là nó ở lại trong ô mạng của mình, bạn đã nghĩ đến muối trong bếp. Trong giờ ấy nó nhảy hàng nghìn tỉ lần, và gần như tất cả đều mất vào việc đi trở lại.

::: figure fig:hop-summary {fig=m2-11-summary-walk width=1}
Cả chương trong một hàng.
:::

- *Cú nhảy.* Một ion vượt một ngọn đồi để đến một chỗ trống bên cạnh. Số cú nhảy trong một giây là số lần thử nhân với một thừa số Boltzmann @eq:hop-rate.
- *Chuyến đi.* Khi không có điện trường, không hướng nào đặc biệt. Bình phương khoảng cách tăng theo số cú nhảy, và trong không gian $D = \Gamma s^2/6$ (@der:hop-diffusion).
- *Dòng điện.* Điện trường làm nghiêng những ngọn đồi một chút, và trong mười triệu cú nhảy có vài cú thắng (@sec:hop-tilt). Ion nào cũng đi một bước, và không ion nào phải đi hết tinh thể.
- *Độ dẫn điện.* Đó là số hạt tải, nhân với bình phương điện tích của chúng, nhân với $D$, chia cho $k_\mathrm{B}T$ (@law:hop-nernst-einstein).
- *Hai độ dốc.* Trong muối, độ dốc ở phía lạnh là ngọn đồi. Độ dốc ở phía nóng còn chứa cái giá của các chỗ trống (@sec:hop-kappa-t).
- *Nhanh.* Một chất dẫn ion nhanh có số chỗ như nhau nhiều hơn số ion, có những ngọn đồi thấp và một bộ khung đứng vững (@def:hop-fast-ion).
- *Cảm biến.* Một bức tường chỉ cho ion oxide qua sẽ cho một điện áp từ hai áp suất oxygen @eq:hop-sensor.

## Sai ở đâu, và làm sao cho đúng

| Sai ở đâu | Làm sao cho đúng |
| --- | --- |
| Cộng các cú nhảy thành một đường thẳng | Trước hết lấy căn bậc hai của số cú nhảy |
| Lẫn sự khuếch tán của ion với của chỗ trống | Hỏi ai nhảy tiếp được ngay, và ai phải đợi |
| Lẫn $\ln\kappa$ với $\ln\kappa T$ | Nhìn trục trước khi đọc độ dốc |
| Coi độ dốc phía nóng của muối là ngọn đồi | Hỏi xem số hạt tải có thay đổi không |
| Viết $2F$ trong điện áp của cảm biến | Một $\ce{O2}$ cần bốn electron |
| Coi cửa sổ rộng là ngọn đồi thấp | So cửa sổ với chỗ |

## Năm câu hỏi cho ngày mai

1. Vì sao một chỗ trống đi được xa hơn một ion nhiều?
2. Làm sao một điện tích qua được một tinh thể mà không ion nào đi hết tinh thể?
3. Cần hai con số nào để đi từ một độ dẫn điện đến $D$?
4. Ba dấu hiệu của một chất dẫn ion nhanh là gì, và muối thiếu dấu hiệu nào?
5. Vì sao một cảm biến oxygen không làm việc với một bức tường lạnh, và cũng không với một bức tường cho electron qua?
