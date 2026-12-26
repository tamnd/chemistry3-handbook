---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/06-peaks/summary.md
source_hash: f2dcf330
translator: agent:vi-2026-12
reviewed_by: ""
---

Diện tích dưới một pic đến từ các số đo và từ những điều ta chọn. @fig:pks-summary có tờ ghi chú cần đi kèm mỗi diện tích.

::: figure fig:pks-summary {fig=f5-06-summary-peaks width=1}
Một diện tích và cái nhãn của nó: hai giới hạn, cái nền, nhát cắt, số lượng số đo, và một cái nền hợp lí thứ hai cho bao nhiêu.
:::

1. *Máy cộng, bạn chọn.* Các dải nóc nghiêng cho diện tích của một cái chuông gần như không sai, miễn là cứ mỗi $\sigma$ hoặc mỗi $2\sigma$ có một số đo (@alg:pks-trapezoid, @ex:pks-step). Hai giới hạn và cái nền là phần của bạn (@mis:pks-area-measured).
2. *Nền là lời đoán về một chuyện đã không xảy ra.* Đó là tín hiệu mà thiết bị sẽ cho ra nếu không có chất (@def:pks-baseline). Vạch thẳng nối hai chân lấy mất một phần của pic, và trên một cái đuôi nó có thể lấy hơn một nửa (@law:pks-floor-foot-to-foot, @ex:pks-floor-on-a-tail). Mẫu trắng là một cái nền có lí do.
3. *Cắt ở thung lũng thì pic nhỏ chịu thiệt.* Với hai cái chuông, pic nhỏ nhận quá ít, còn trên một cái đuôi thì nó nhận quá nhiều (@def:pks-perpendicular-drop, @ex:pks-drop). Không có thung lũng thì bạn cần biết các hình dạng, và khi ấy tìm được hai độ cao (@sec:pks-two-bells).
4. *Diện tích tha thứ cho hình dạng thay đổi.* Cái đuôi làm đỉnh dời chỗ và hạ độ cao, mà các dải vẫn cho đúng diện tích ấy, nếu hai giới hạn chừa đủ chỗ (@def:pks-asymmetry, @ex:pks-tail). Độ cao thì tha thứ cho một pic đứng gần.

Bốn ý ấy đúng cho mọi cái gò bạn sẽ gặp: trong một phổ, trong một giản đồ nhiễu xạ, trong một đường cong nhiệt. Lúc nào cũng hãy hỏi: nếu không có nó thì ở đó có gì?

## Công thức

| Công thức | Dùng để làm gì | Khi nào thì hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $A = \sum_i \Delta_i\,\tfrac12(h_{i-1} + h_i)$ | diện tích từ các số đo, với $h$ tính từ nền lên | ít hơn khoảng một số đo trong mỗi $2\sigma$ |
| $A = \sqrt{2\pi}\,h\sigma = 1{,}0645\,h\,w_{1/2}$ | diện tích của một cái chuông từ độ cao và độ rộng | có đuôi: hụt 9 phần trăm khi $\tau = 2\sigma$ |
| $R_\mathrm{s} = d/(4\sigma)$ | hai pic cùng độ rộng gần nhau đến đâu | pic có đuôi, hoặc hai độ rộng khác nhau |
| $A_\mathrm{s} = b/a$ ở $0{,}1\,h$ | một pic khác cái chuông bao nhiêu | có pic khác trong đuôi, nền sai |
| $u_\text{strips} = W u/\sqrt{N}$ | nhiễu của một diện tích khi đã biết nền | nền làm từ ít số đo |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $h$ | độ cao tính từ nền lên, mV hoặc số đếm | @sec:pks-seven |
| $\sigma$, $w_{1/2}$ | độ rộng của một cái chuông; độ rộng ở nửa độ cao, s hoặc min | @sec:pks-limits |
| $\tau$ | thời gian để cái đuôi còn lại $1/\mathrm{e}$, s hoặc min | @sec:pks-tail-numbers |
| $R_\mathrm{s}$ | khoảng cách hai đỉnh, đơn vị là $4\sigma$, không có đơn vị đo | @sec:pks-cut |
| $A_\mathrm{s}$ | độ bất đối xứng, không có đơn vị | @sec:pks-halves |
| $\Delta$, $N$, $W$ | bước đo, số lượng số đo, thời gian giữa hai giới hạn | @sec:pks-strip-noise |
| $u$ | độ không đảm bảo chuẩn của một số đo | @sec:pks-strip-noise |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời. Trong ngoặc là phần để xem lại.

1. Khi tính một diện tích, chương trình không biết hai điều gì? (@sec:pks-seven)
2. Cái nền nối hai chân làm gì với một cái chuông, và làm sao cho tác hại nhỏ đi? (@sec:pks-foot)
3. Khi nào thì diện tích ra số âm? (@sec:pks-on-a-tail)
4. Cắt ở thung lũng thì ai chịu thiệt, và khi nào thì ngược lại? (@sec:pks-cut)
5. Khi một pic mọc đuôi, những con số nào của nó thay đổi, và con số nào giữ nguyên? (@sec:pks-tail-numbers)
6. Vì sao mười số đo yên tĩnh ở mỗi chân giúp nhiều hơn một trăm số đo trên pic? (@sec:pks-strip-noise)
