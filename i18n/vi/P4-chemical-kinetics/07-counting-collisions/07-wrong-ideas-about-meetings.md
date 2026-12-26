---
title: Những ý nghĩ sai về các cuộc gặp
source: content/P4-chemical-kinetics/07-counting-collisions/07-wrong-ideas-about-meetings.md
source_hash: 95798416
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba ý nghĩ nghe có vẻ đúng trong chương này và dẫn đến những con số sai.

::: misconception mis:hit-most-miss (Phần lớn các cuộc gặp hỏng vì các phân tử đụng nhầm phía)
Một phản ứng có ngưỡng 50 kJ/mol và thừa số không gian 0,01. Trong một tỉ cuộc gặp, có bao nhiêu cuộc hỏng vì đụng nhầm phía?

Gần như không có cuộc nào. Năng lượng cho 1,7 cuộc trong một tỉ đi qua. Tất cả những cuộc khác, 999 999 998 trong một tỉ, có quá ít năng lượng dọc theo đường nối tâm (@sec:hit-threshold), dù chúng đến từ phía nào. Chỉ một hai cuộc cuối cùng mới có thể bị một phía sai làm hỏng. Hãy nói theo đúng thứ tự: gần như tất cả đều quá yếu, và trong số ít cuộc mạnh thì phần lớn đến nhầm phía.

(Chúng tôi không tìm được nghiên cứu nào đếm xem bao nhiêu người học nghĩ như vậy.)
:::

::: figure fig:hit-error-miss {fig=p4-07-error-most-miss width=1}
Hai cái cổng nối tiếp nhau. Trong $10^{12}$ cuộc gặp, 1700 cuộc qua được cổng năng lượng, và 17 trong số đó qua được cổng phía.
:::

::: misconception mis:hit-pressure (Áp suất cao hơn cho mỗi cuộc gặp nhiều năng lượng hơn)
Bạn nén một hỗn hợp khí vào một phần mười thể tích của nó rồi để nó nguội về 25 °C. Bây giờ phản ứng nhanh hơn. Các cuộc gặp có mạnh hơn không?

Không. Năng lượng của một cuộc gặp do tốc độ của các phân tử mà có, và tốc độ phụ thuộc vào nhiệt độ, không phụ thuộc vào áp suất. Phần $\mathrm{e}^{-E_0/RT}$ của @sec:the-few-that-count vẫn như cũ. Có nhiều cuộc gặp hơn, nhiều gấp một trăm lần trong mỗi lít, và mỗi cuộc vẫn yếu như trước. Từ "áp suất" ở đây dễ đánh lừa: nghe như thể mỗi phân tử bị ép.

Trong lúc bạn nén thì khí đúng là ấm lên, và khi ấy phần này tăng. Đó là nhiệt độ làm việc. (Chúng tôi không tìm được nghiên cứu nào về ý nghĩ này.)
:::

::: figure fig:hit-error-pressure {fig=p4-07-error-pressure-and-barrier width=1}
Cùng một chất khí ở một bar và ở mười bar, ở cùng một nhiệt độ. Có nhiều cuộc gặp hơn, còn đường trải năng lượng của chúng vẫn là đường cong ấy.
:::

::: misconception mis:hit-above-means-yes (Mọi cuộc gặp vượt ngưỡng đều phản ứng)
Giản đồ của một phản ứng cho thấy một ngọn đồi 60 kJ/mol. Một cuộc gặp mang đến 65. Nó có phản ứng không?

Có thể, và trong đa số trường hợp thì không. Thứ nhất, 65 ấy có thể nằm lệch sang bên đường nối hai tâm. Khi ấy chỉ một phần của nó ép được (@fig:hit-side). Thứ hai, hai phân tử có thể đứng sai hướng (@sec:the-steric-factor). Thứ ba, chúng có thể lên đến đỉnh rồi lăn trở lại. Một ngọn đồi trên hình vẽ nói điều gì là cần. Nó không nói điều gì là đủ.

Roshan Lamichhane và nhóm của ông đã hỏi 223 sinh viên về những hình vẽ như thế và xem các lí do mà họ đưa ra [@lamichhane2018]. Chúng tôi chỉ đọc phần tóm tắt của bài báo này, nên chúng tôi không nói có bao nhiêu người mang ý nghĩ ấy.
:::

Cả ba có chung một gốc. Chỉ một từ "va chạm" mà giấu trong nó ba câu hỏi: bao nhiêu, mạnh thế nào, và từ phía nào. Hãy hỏi từng câu một, và theo đúng thứ tự này.
