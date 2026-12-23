---
title: Ba ý nghĩ sai về sóng
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/06-three-wrong-ideas-about-waves.md
source_hash: 3030adb9
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi đã tìm một công trình nghiên cứu về cách người học hiểu biến đổi Fourier trong hoá học, và không tìm thấy. Vì vậy chúng tôi không thể nói cho bạn biết bao nhiêu người có những ý nghĩ này. Ba khung dưới đây là của chúng tôi, và mỗi khung bắt đầu bằng một câu hỏi. Hãy trả lời trước khi đọc tiếp.

::: misconception mis:wav-imaginary (Ảo không có nghĩa là không có)
Một người bạn xem tệp của một máy đo phổ. Nó có hai cột, "thực" và "ảo". Bạn ấy nói: "Cột thứ hai không thể đo được, nên mình xoá nó đi." Bạn ấy mất gì?

Bạn ấy mất dấu của mỗi tần số. Cả hai cột đều là những điện áp mà máy đã đọc. Chúng là hai cái bóng của cùng một mũi tên, và tên gọi chỉ là tên gọi (@sec:wav-which-way). Số $\mathrm{i}$ nói "một phần tư vòng", như trong @fig:wav-ghost. Không có cột thứ hai thì không phân biệt được một vạch ở $-422$ Hz với một vạch ở $+422$ Hz.

Với số âm, bạn cũng từng gặp khó khăn như thế. Bạn không thể cầm $-3$ quả táo, nhưng bạn có thể nợ ba quả. Với $\mathrm{i}$, bạn cần một mặt phẳng ở chỗ mà trước kia một đường thẳng là đủ.
:::

::: figure fig:wav-ghost {fig=f1-10-imaginary-is-nothing width=1}
(a) Hình sai: một con số không có ở đó. (b) Hình đúng: một con số đứng bên cạnh đường thẳng. Một phần tư vòng dẫn từ 1 đến $\mathrm{i}$.
:::

::: misconception mis:wav-longer-is-stronger (Thêm thời gian không chỉ làm tín hiệu mạnh lên)
Có hai bản ghi của cùng một tiếng ngân, một bản 0,1 s và một bản 1 s. "Bản dài cho cùng một hình, chỉ cao hơn thôi." Có đúng thế không?

Nó cao hơn, nhưng nó cũng là một hình khác. Trong @fig:wav-ethanol-short, bản ghi ngắn cho hai cái bướu, còn bản ghi dài cho bảy vạch. Một bản ghi có độ dài $t_\mathrm{r}$ không thể tách hai nốt gần nhau hơn khoảng $1/t_\mathrm{r}$. Kéo cái bướu cao lên trên màn hình chẳng giúp được gì. Nửa kia của sự thật là thời gian không giúp mãi: khi tiếng ngân đã tắt, thêm thời gian chỉ thêm nhiễu (@sec:wav-prediction).
:::

::: misconception mis:wav-always-louder (Hai nốt có thể tạo ra im lặng)
Hai cái loa phát cùng một nốt, to như nhau. Ở chỗ bạn đứng, bạn nghe một cái loa. Bây giờ bật cái thứ hai. Bạn có nghe to hơn không?

Điều đó tuỳ vào pha ở chỗ của bạn. Nếu cùng nhịp, biên độ tăng gấp đôi. Nếu ngược nhau, hai nốt cộng lại bằng không (@fig:wav-add-and-cancel), và giữa hai trường hợp ấy thì giá trị nào cũng có thể có. Cái được cộng là tín hiệu, cả dấu của nó, tại từng thời điểm (@sec:wav-two-tones). Nếu hai tần số khác nhau một chút, bạn lần lượt gặp cả hai trường hợp, và đó là một phách.
:::

Cả ba ý nghĩ đều tan đi trước cùng một hình vẽ. Hãy vẽ mũi tên của mỗi nốt tại một thời điểm, đặt các mũi tên gốc nối ngọn, rồi hỏi một lát sau hình ấy thay đổi thế nào.
