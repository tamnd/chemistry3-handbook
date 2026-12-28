---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/04-the-shaking-spring/summary.md
source_hash: 9eaf8e43
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:shk-summary-map và che bên phải lại. Một vạch cho gì, hai vạch cho gì, và bốn vạch cho gì?

::: figure fig:shk-summary-map {fig=p5-04-summary-map width=1}
Các vạch của một liên kết nói gì, và không nói gì.
:::

- *Không bao giờ nghỉ.* Ở trạng thái thấp nhất, liên kết có nửa bậc năng lượng và một đám mây độ dài. Ánh sáng nâng nó từ đó lên thanh ngang kế tiếp (@sec:shk-never-at-rest).
- *Một vạch mạnh.* Các bậc bằng nhau, mỗi lần một bậc, và gần như mọi phân tử ở thanh ngang thấp nhất. Chỗ của vạch cho độ cứng, nếu bạn biết các khối lượng (@law:shk-fundamental).
- *Mạnh đến đâu.* Moment lưỡng cực chuyển mức là độ dốc của lưỡng cực nhân với độ đung đưa. Lưỡng cực lúc nghỉ không có phần (@eq:shk-slope).
- *Hai vạch.* Các bậc ngắn dần, và mỗi lần ngắn đi gần như cùng một lượng. Hai vạch cho cả hai hằng số, và các vạch tiếp theo suy ra từ đó (@der:shk-two-lines-give-the-valley).
- *Thung lũng.* Đường cong Morse có hình dạng đúng và hai hằng số. Độ sâu của nó là một ước lượng có sai số mười hoặc hai mươi phần trăm (@sec:shk-how-deep).
- *Hai bậc và nhiều hơn.* Một thung lũng méo và một lưỡng cực uốn cong mở hé cánh cửa. Bốn đến sáu bậc O-H cùng lúc lấy màu đỏ ra khỏi nước sâu (@sec:shk-blue-of-water).
- *Các nhóm.* Một nguyên tử nhẹ hoặc một lò xo cứng có nhịp riêng, nên dải của nó có một chỗ. Các láng giềng giống nhau trên một nguyên tử nhẹ phá vỡ quy tắc này (@sec:shk-not-alone).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------- | ------------ | ------------------------------ |
| $\tilde\nu = \tfrac1{2\pi c}\sqrt{k_\mathrm f/m_\mathrm r}$ | @eq:shk-fundamental | một lò xo hoàn hảo giữa hai nguyên tử |
| $\mu_{10} = \mu'\,\Delta R$ | @eq:shk-slope | lưỡng cực là đường thẳng và lò xo hoàn hảo |
| $\tilde\nu_n = n\,\tilde\omega_\mathrm e - n(n+1)\,\tilde\omega_\mathrm ex_\mathrm e$ | @eq:shk-line-n | từ thanh ngang thấp nhất, cho vài bậc đầu |
| $\tilde\omega_\mathrm ex_\mathrm e = \tilde\nu_1 - \tfrac12\tilde\nu_2$ | @eq:shk-two-lines | như trên |
| $V = D_\mathrm e(1 - \mathrm e^{-a(R-R_\mathrm e)})^2$ | @eq:shk-morse | ở gần đáy, và gần đúng ở phía trên |
| $D_\mathrm e = \tilde\omega_\mathrm e^2/4\,\tilde\omega_\mathrm ex_\mathrm e$ | @eq:shk-depth | chỉ cho đường cong Morse |

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Liên kết đợi ánh sáng." | Nó chuyển động từ trước khi ánh sáng đến (@sec:shk-at-rest). |
| "Vạch nằm cao là liên kết bền." | Đó có thể là một nguyên tử nhẹ (@sec:shk-stiffness). |
| "Ánh sáng hồng ngoại cắt đứt liên kết." | Một photon là một thanh ngang trong nhiều thanh (@sec:shk-infrared-breaks). |
| "Hai lần vạch thứ nhất." | Ít hơn hai lần một chút (@sec:shk-shorter-steps). |
| "Mỗi dải thuộc về một liên kết." | Chỉ vài dải như thế, và dưới 1500 cm⁻¹ thì không chắc dải nào (@sec:shk-not-alone). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $k_\mathrm f$, $m_\mathrm r$ | độ cứng, N/m, và khối lượng rút gọn, u | @eq:shk-fundamental |
| $\Delta R$ | độ trải của các độ dài ở $v = 0$, pm | @ex:shk-swing-in-picometres |
| $\mu'$ | độ dốc của lưỡng cực, D/pm | @def:shk-dipole-slope |
| $\tilde\nu_n$ | vạch ứng với $n$ bậc từ thanh ngang thấp nhất, cm⁻¹ | @eq:shk-line-n |
| $\tilde\omega_\mathrm e$, $\tilde\omega_\mathrm ex_\mathrm e$ | hai hằng số, cm⁻¹ | @law:shk-two-constants |
| $D_\mathrm e$, $a$, $R_\mathrm e$ | độ sâu, độ hẹp và điểm thấp nhất của thung lũng | @def:shk-morse |
| $v$ | số thứ tự của thanh ngang | @law:shk-two-constants |

## Năm câu hỏi cho ngày mai

1. Một liên kết đang làm gì trước khi có ánh sáng nào đến?
2. Vì sao lưỡng cực nhỏ không phải là lí do cho một dải yếu?
3. Bạn có hai vạch của một liên kết. Hãy vẽ con đường đi đến độ sâu, và nói nó có thể sai ở chỗ nào.
4. Vì sao một cốc nước không có màu còn một bể bơi sâu thì xanh lam?
5. Khi nào bạn được nói "dải này là C=O"?
