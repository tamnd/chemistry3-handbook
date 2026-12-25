---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/summary.md
source_hash: 8cb77d95
translator: agent:vi-2026-12
reviewed_by: ""
---

Khối lượng và năng lượng có chung một đường bao và có hai cuốn sổ. @fig:enf-summary-two-books đặt cả hai lên một trang.

::: figure fig:enf-summary-two-books {fig=t1-08-summary-two-books width=1}
Cả chương trên một tấm thẻ: đường bao, các dòng có hai nhãn, cái vách, cái trục, và cái bảng cho bạn $h$.
:::

- *Bốn lối qua đường bao:* một dòng, một cái vách, một cái trục và một sợi dây điện. Chỉ có dòng mang theo kilôgam (@def:enf-energy-balance).
- *Cuốn sổ:* nhiệt và công đi vào chính là phần mà các dòng có thêm khi đi ra (@thm:enf-flow).
- *Việc đẩy đã được trả.* $h = u + pv$ đã tính nó rồi, vậy đừng cộng thêm lần nữa (@sec:enf-pushing).
- *Độ cao và tốc độ* nhỏ so với một kelvin, và bạn kiểm tra điều này một lần (@ex:enf-small-terms).
- *Mốc không do bạn chọn,* nhưng trong một phép tính chỉ có một mốc (@def:enf-specific-enthalpy).
- *Một hỗn hợp* nằm trên đoạn nối hai dòng và không bao giờ nằm cao hơn dòng nóng (@sec:enf-mixing).
- *Nhiệt hiện* làm nhiệt kế nhích lên (@def:enf-sensible-heat). *Nhiệt ẩn* thì không, và với nước nó lớn hơn hẳn (@def:enf-latent-heat).
- *Một dòng hơi nước* bằng nhiệt chia cho nhiệt ẩn (@sec:enf-why-steam).
- *Một cái vách* trao nhiệt từ dòng này sang dòng kia, và tốt nhất là khi chúng chảy ngược chiều (@sec:enf-exchanger).
- *Nhiệt đi vào hộp kín là nhiệt tích lại,* và lối ra bảo vệ con người thì luôn mở (@sec:enf-houston).
- *Cái van* giữ nguyên enthalpy (@sec:enf-valve).
- *Tăng áp suất thì phải trả theo thể tích* đi qua. Vì vậy chất khí tốn nhiều và nóng lên, còn chất lỏng thì không như thế (@def:enf-shaft-work, @sec:enf-two-pumps).
- *Một nồi* cần hơn 1 kg hơi nước một chút cho 1 kg nước, còn hai nồi cần chừng một nửa. Nồi thứ hai phải sôi ở nhiệt độ thấp hơn (@ex:enf-two-pans).
- *Cuốn sổ không nói mọi việc đi về phía nào* (@rem:enf-no-direction).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ------------------------------------- | ---------------------------------- | ---------------- |
| $h$ | enthalpy của một kilôgam, tính từ một mốc không đã chọn | @def:enf-specific-enthalpy |
| $\dot H = \dot m h$ | năng lượng mà một dòng mang theo, tính bằng kW | @eq:enf-flow |
| $\dot Q$, $\dot W_\mathrm{s}$ | nhiệt và công trên trục, mang dấu dương khi đi vào | @sec:enf-four-ways |
| $\dot Q + \dot W_\mathrm{s} = \sum_\mathrm{out}\dot m h - \sum_\mathrm{in}\dot m h$ | phép cân bằng của một cái hộp ở trạng thái dừng | @eq:enf-flow |
| $\dot Q = \dot m c_p (T_2 - T_1)$ | nhiệt hiện | @eq:enf-sensible |
| $\dot m_1 h_1 + \dot m_2 h_2 = (\dot m_1 + \dot m_2) h_3$ | hai dòng nhập làm một | @eq:enf-mix |
| $h_2 = h_1$ | cái van | @eq:enf-valve |
| $\Delta w = v\,\Delta p$ | công cho một bước áp suất nhỏ, không có ma sát | @eq:enf-small-step |

## Năm câu hỏi cho ngày mai

Ngày mai, hãy trả lời khi sách đang gấp. Nếu câu nào chưa ra, hãy trở lại mục ghi trong ngoặc.

1. Vì sao nội năng $u$ không đứng trong sổ của một dòng? (@sec:enf-pushing)
2. Hai cái bảng hơi nước có hai mốc không khác nhau. Khi nào điều này gây hại, và khi nào thì không? (@sec:enf-own-zero)
3. Nhiệt kế chỉ mãi một con số trong mười phút. Bạn nói được gì về nhiệt, và không nói được gì? (@sec:enf-two-times)
4. Vì sao công nén một chất khí lại tuỳ vào việc bạn có làm nguội nó dọc đường hay không? (@sec:enf-in-steps)
5. Vì sao hơi nước 100 °C không đun sôi được nước mía 100 °C, dù sổ vẫn khớp? (@sec:enf-second-pan)
