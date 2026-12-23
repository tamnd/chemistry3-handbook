---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/06-many-variables/summary.md
source_hash: 99dab2bc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chai thép đầy nước đến tận nắp và nóng thêm 10 kelvin. Câu trả lời là 70 bar, và nó đến từ hai bảng chẳng biết gì về một cái chai kín. Một bảng cho biết nước nở ra thế nào trong cốc hở. Bảng kia cho biết nước co lại thế nào khi bị nén. Để nối chúng lại, lần nào bạn cũng phải nói cái gì được giữ. @fig:var-chapter-map có bốn ý mà bạn cần cho việc ấy.

::: figure fig:var-chapter-map {fig=f1-06-chapter-map width=1}
Bốn ý của chương, và câu cần hỏi ở mỗi ý.
:::

- *Độ dốc với một chữ cái nhỏ.* Một đại lượng có hai đầu vào là một mặt. Hãy giữ một đầu vào, và bạn đi dọc theo một nhát cắt có độ dốc bình thường (@def:var-partial). Chữ cái nhỏ cho biết bạn giữ cái gì, và chữ khác thì có nghĩa là độ dốc khác.
- *Các bước nhỏ cộng lại.* Biến thiên toàn phần là độ dốc nhân với bước của từng đầu vào, rồi cộng lại. Bước nhỏ đi mười lần thì sai số tính theo phần trăm cũng nhỏ đi mười lần.
- *Độ dốc thứ ba.* Trong ba độ dốc của một phương trình khí, hai độ dốc cho ra độ dốc thứ ba, với một dấu trừ rất dễ đánh mất.
- *Trạng thái và đường đi.* Một hàm trạng thái có một giá trị ở mỗi trạng thái. Nhiệt và công thì không. Chúng thuộc về đường đi.
- *Phép thử.* Một bước nhỏ $a\,\mathrm{d}x + b\,\mathrm{d}y$ chỉ thuộc về một hàm khi độ dốc của $a$ theo $y$ bằng độ dốc của $b$ theo $x$.
- *Hai nhiệt dung.* Khi áp suất được giữ, một phần nhiệt được dùng để nâng pit-tông. Với khí lí tưởng, phần này là $nR$ cho mỗi kelvin.
- *Các điểm phẳng.* Tại điểm thấp nhất bên trong miền, mọi độ dốc bằng không. Nhưng chỉ riêng các số không thì cũng có thể là một đỉnh hay một con đèo, và các độ cong quyết định.
- *Đường thẳng tốt nhất.* Đường có tổng các bình phương nhỏ nhất chính là một điểm thấp nhất như thế, với số hạng không đổi và độ dốc của đường thẳng làm hai đầu vào.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{d}p = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V$ | @eq:var-total | trong giới hạn của các bước nhỏ, trên một mặt không có góc gãy |
| ba độ dốc nối thành vòng cho $-1$ | @eq:var-cyclic | hai trong ba đại lượng quyết định đại lượng thứ ba |
| $\left(\frac{\partial p}{\partial T}\right)_V = \alpha_V/\kappa_T$ | @eq:var-bottle | với mọi chất tinh khiết; các con số thay đổi theo trạng thái |
| thứ tự của hai độ dốc không quan trọng | @eq:var-schwarz | các độ dốc thứ hai không có bước nhảy |
| phép thử của một bước nhỏ | @eq:var-exact-test | ở mọi nơi trên một bản đồ không có lỗ |
| $C_p - C_V = nR$ | @eq:var-cp-cv | khí lí tưởng |
| từ chữ cái nhỏ này sang chữ cái nhỏ khác | @eq:var-bridge | luôn luôn, nếu các độ dốc tồn tại |
| cả hai độ dốc bằng không | @eq:var-flat-point | điểm nằm bên trong miền, không ở mép |
| $ac > b^2$: cái bát | @thm:var-bowl-or-pass | $a > 0$, tại một điểm phẳng |

Phần lớn các hàng này đúng cho cả thép và nước biển, vì trong chúng không có phương trình khí nào. Hàng duy nhất cần khí lí tưởng thì nói rõ điều đó.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\left(\frac{\partial f}{\partial x}\right)_y$ | độ dốc của $f$ theo $x$ khi giữ $y$, đơn vị của $f$ chia cho đơn vị của $x$ | @sec:a-surface-and-its-cuts |
| $\mathrm{d}f$ | biến thiên toàn phần của $f$ trong một bước nhỏ, đơn vị của $f$ | @sec:a-small-total-change |
| $\alpha_V$ | phần mà thể tích nở thêm cho mỗi kelvin, $\mathrm{K^{-1}}$ | @sec:var-alpha-kappa |
| $\kappa_T$ | phần mà thể tích co lại cho mỗi bar, $\mathrm{bar^{-1}}$ | @sec:var-alpha-kappa |
| $C_V$, $C_p$ | nhiệt dung khi giữ thể tích hoặc giữ áp suất, J/K | @sec:what-is-held |
| $Q(A, B)$ | tổng các bình phương của một đường thẳng, đơn vị của $y$ bình phương | @sec:var-best-line |
| $a$, $b$, $c$ | ba độ cong tại một điểm phẳng | @sec:var-pass |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. "Áp suất tăng 4 mbar cho mỗi kelvin." Câu này thiếu chữ nào, và nó có thể đúng với chất khí nào, trong bình nào? (@sec:a-surface-and-its-cuts)
2. Vì sao bạn được phép cộng hai bước, dù chất khí thực hiện chúng cùng một lúc? (@sec:a-small-total-change)
3. Dưới nắng, một chai đầy nước nguy hiểm hơn nhiều so với một chai có bọt khí. Hãy kể lại điều ấy bằng hai bước, không dùng công thức. (@sec:a-small-total-change)
4. Nhìn một bước nhỏ, làm sao bạn thấy được rằng không có hàm nào đứng sau nó? (@sec:state-or-path)
5. Vì sao chất khí dưới một pit-tông tự do cần nhiều nhiệt hơn cho một kelvin? Với những chất nào bạn có thể quên đi sự khác nhau ấy? (@sec:what-is-held)
6. Bàn chân bạn không cảm thấy độ dốc theo hướng nào cả. Hãy kể ba chỗ mà bạn có thể đang đứng. (@sec:the-lowest-point)
