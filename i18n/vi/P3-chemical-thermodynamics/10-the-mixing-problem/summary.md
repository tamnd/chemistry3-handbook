---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/summary.md
source_hash: 958276ff
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao nước trong cái chai đã mở lại sủi bọt? Chất lỏng vẫn là một, nhưng phía bên kia của cân bằng đã mất. Thế hoá học của carbon dioxide ở trên mặt nước đã giảm, còn ở trong nước thì chưa. @fig:mix-summary-mixing có cả chương trên một trang.

::: figure fig:mix-summary-mixing {fig=p3-10-summary-mixing width=1}
Cả chương trên một trang. Hãy đi theo các mũi tên: từ một áp suất đo được đến một sức đẩy, từ sức đẩy đến một hoạt độ, và từ các hoạt độ đến đường cong của $G$.
:::

Tám câu giữ cả chương lại với nhau.

1. Khi chất lỏng và hơi của nó cân bằng, mỗi chất có cùng một $\mu$ ở hai bên. Vậy một cái áp kế đo được sức đẩy ở bên trong chất lỏng (@eq:mix-mu-from-pressure).
2. Chất gần như tinh khiết nghe theo định luật Raoult, và đường của nó đi đến áp suất của chất lỏng tinh khiết.
3. Chất hiếm nghe theo định luật Henry, và đường của nó đi đến một hằng số phải đo mới biết.
4. Nếu một trong hai chất nghe lời thì chất kia phải theo, do định luật Gibbs-Duhem.
5. Hoạt độ được định nghĩa sao cho $\mu = \mu^\circ + RT\ln a$ luôn đúng. Nó không có nghĩa gì cho đến khi bạn nói mình đếm từ trạng thái nào.
6. Hệ số hoạt độ là áp suất đo được chia cho áp suất ở trên đường thẳng bạn đã chọn.
7. Đếm từ đường của Raoult: nhỏ hơn 1 thì kẻ lạ giữ nhau chặt hơn người quen. Lớn hơn 1 thì giữ lỏng hơn.
8. Khi kẻ lạ giữ nhau lỏng hơn hẳn, đường cong của $G$ có một cái bướu, và một chất lỏng thành hai.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| --- | --- | --- |
| $p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*$ | @eq:mix-raoult | các phân tử giống nhau, hoặc B gần như tinh khiết |
| $p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}$ | @eq:mix-henry | B hiếm |
| $y_\mathrm{A} = p_\mathrm{A}/p$ | @eq:mix-vapour | hơi gần như lí tưởng |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln(p_\mathrm{B}/p_\mathrm{B}^*)$ | @eq:mix-mu-from-pressure | hơi gần như lí tưởng; chất lỏng thế nào cũng được |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ | @eq:mix-activity | luôn đúng, vì nó định nghĩa $a_\mathrm{B}$ |
| $a_\mathrm{B} = \gamma_\mathrm{B}x_\mathrm{B}$ | @eq:mix-gamma | luôn đúng, vì nó định nghĩa $\gamma_\mathrm{B}$ |
| $x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B} = 0$ | @eq:mix-duhem-gamma | nhiệt độ và áp suất không đổi |
| $\Delta_\mathrm{mix}G_\mathrm{m} = RT(x_\mathrm{A}\ln a_\mathrm{A} + x_\mathrm{B}\ln a_\mathrm{B})$ | @eq:mix-delta-g | cả hai hoạt độ đếm từ chất lỏng tinh khiết |
| $G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}$ | @eq:mix-regular | một mô hình: phân tử to bằng nhau, nằm lẫn ngẫu nhiên |
| $T_\mathrm{c} = \Omega/(2R)$ | @eq:mix-critical | cũng mô hình ấy, với $\Omega$ như nhau ở mọi nhiệt độ |

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $x_\mathrm{B}$, $y_\mathrm{B}$ | phần mol trong chất lỏng và trong hơi, không có đơn vị | @sec:mix-richer |
| $p_\mathrm{B}$, $p_\mathrm{B}^*$ | áp suất của B ở trên hỗn hợp và ở trên B tinh khiết, Pa hoặc mmHg | @sec:mix-fewer-leave |
| $K_\mathrm{H}$, $k$ | hằng số Henry viết như một áp suất, Pa, và như lượng chất trong 1 kg ở 1 bar, mol/(kg bar) | @sec:mix-rare-end, @sec:mix-gas-in-water |
| $a_\mathrm{B}$, $\gamma_\mathrm{B}$ | hoạt độ và hệ số hoạt độ, không có đơn vị | @sec:mix-keep-the-form, @sec:mix-two-choices |
| $b_\mathrm{B}$ | nồng độ molan, mol ứng với 1 kg dung môi | @sec:mix-reference-states |
| $\Delta_\mathrm{mix}G_\mathrm{m}$ | $G$ của một mol hỗn hợp trừ $G$ của các chất lỏng tinh khiết, kJ/mol | @sec:mix-g-of-mixing |
| $G_\mathrm{m}^\mathrm{E}$ | năng lượng Gibbs dư: phần có thêm so với hỗn hợp lí tưởng, kJ/mol | @sec:mix-g-of-mixing |
| $\Omega$ | năng lượng tương tác của một cặp chất lỏng trong dung dịch chính quy, kJ/mol | @sec:mix-regular |

## Gấp sách lại

Lấy một tờ giấy và trả lời mà không nhìn sách. Một tuần nữa hãy làm lại.

1. Vẽ áp suất của một chất ở trên hỗn hợp, từ $x = 0$ đến $x = 1$, với cả hai đường thẳng. Đường cong chạm đường nào ở đâu?
2. Vì sao một chất rắn có hoạt độ 1, và khi nào thì không?
3. Trong một chất lỏng, một chất hiếm có $\gamma = 3$, đếm từ chất lỏng tinh khiết. Đếm từ đường của Henry thì $\gamma$ của nó là bao nhiêu?
4. Làm sao một đường cong cho bạn biết rằng một chất lỏng phải tách làm hai?

Câu trả lời thứ ba là 1, vì một chất hiếm nằm trên đường của Henry. Các câu khác có ở @sec:mix-two-choices, @sec:mix-solids và @sec:mix-hump.
