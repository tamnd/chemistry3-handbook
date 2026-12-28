---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/summary.md
source_hash: 2d36c7d2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đường thẳng, một đường cong, và một cái tháp đầy vòng ướt. Hãy đếm các cơ hội, rồi hỏi một cơ hội cao bao nhiêu.

::: figure fig:abx-summary-wash {fig=t2-10-summary-wash width=1}
Cả chương trong năm hình: đường thẳng ở phía trên đường cong, lượng dung môi ít nhất, số cơ hội nhân với mét, bên giữ lại, và lúc tháp bị sặc.
:::

- *Sự hấp thụ xảy ra ở chỗ chất lỏng có ít hơn lượng nó sẽ có khi cân bằng* (@def:abx-absorption). Nhả khí cũng là việc ấy, với mũi tên quay ngược lại.
- *Phía trên đường cong thì vào chất lỏng; phía dưới đường cong thì ra khỏi nó* (@sec:abx-balance).
- *Phép rửa dời chất đi chỗ khác, không làm nó mất.*
- *Có một lượng dung môi ít nhất.* Ở đó đường thẳng chạm đường cong, và tháp phải cao vô tận (@thm:abx-least-solvent).
- *Hệ số rửa là cái mà dung môi giữ được, chia cho cái đi đến.* Dưới 1 thì bao nhiêu bậc cũng không giúp được (@thm:abx-kremser).
- *Chiều cao là một tích:* số đơn vị truyền nhân với chiều cao của một đơn vị (@thm:abx-height).
- *Cứ giảm bằng ấy lần thì tốn bằng ấy chiều cao,* nếu chất lỏng giữ khí thật chặt. Nếu chất lỏng đẩy lại thì tốn nhiều hơn (@sec:abx-each-nine).
- *Tỉ số hoà tan cho biết màng nào giữ lại.* Khí giữ lại thì dùng giọt, chất lỏng giữ lại thì dùng bọt (@sec:abx-spray-or-bubble).
- *Hai chất lỏng theo cùng những quy tắc ấy,* và ngược chiều thắng cách dùng từng phần mới (@ex:abx-acid).
- *Một dung môi tốt nhận nhiều, chỉ nhận thứ này, chịu trả lại, và không hại ai* (@sec:abx-solvent-card).
- *Lượng khí định ra bề ngang, còn độ tinh khiết định ra chiều cao.* Quá nhiều khí thì tháp bị sặc (@def:abx-flooding).

Phép rửa từ 2 xuống 0,1 phần trăm, với $K$ = 1,2 và 0,6 m một đơn vị:

| Nước, tính theo lượng ít nhất | Số bậc | Số đơn vị truyền | Chiều cao, m |
| --- | ---: | ---: | ---: |
| 1,1 | 13,6 | 13,9 | 8,3 |
| 1,2 | 9,2 | 9,8 | 5,9 |
| 1,5 | 5,4 | 6,4 | 3,8 |
| 2 | 3,6 | 4,9 | 2,9 |
| 3 | 2,5 | 4,0 | 2,4 |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ----------------------------------------- | -------------------------------- | ---------------- |
| $y$, $x$ | phần mol của chất trong khí và trong chất lỏng | @sec:abx-agreement |
| $y^* = Kx$ | phần mol của khí khi cân bằng với chất lỏng này | @eq:abx-equilibrium |
| $Y = y/(1-y)$ | tỉ số mol, cho các chất khí không loãng | @eq:abx-ratios |
| $y = y_\mathrm{out} + \frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}(x - x_\mathrm{in})$ | đường làm việc | @eq:abx-line |
| $\frac{y_\mathrm{in}-y_\mathrm{out}}{y_\mathrm{in}/K-x_\mathrm{in}}$ | lượng chất lỏng ít nhất cho mỗi mol khí | @eq:abx-least-solvent |
| $\Phi = \dot n_\mathrm{L}/(K\dot n_\mathrm{G})$ | hệ số rửa | @eq:abx-wash-factor |
| $1/(1+\Phi+\dots+\Phi^N)$ | phần còn lại sau $N$ bậc | @eq:abx-kremser |
| $N_\mathrm{tu} = \int\mathrm{d}y/(y-y^*)$ | số đơn vị truyền | @eq:abx-number |
| $H_\mathrm{tu} = u/(k_\mathrm{o}a_\mathrm{p})$ | chiều cao của một đơn vị; $u$ tính cho tháp rỗng | @eq:abx-unit-height |
| $a_\mathrm{p}$ | bề mặt ướt trong một mét khối tháp | @sec:abx-packings |
| $\frac{1}{k_\mathrm{o}} = \frac{1}{k_\mathrm{g}} + \frac{1}{s\,k_\mathrm{w}}$ | hai lớp màng, nhìn từ phía khí | @eq:abx-overall |
| $\kappa$ | nồng độ trong dung môi chia cho nồng độ trong nước | @sec:abx-liquid |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao khi hấp thụ, đường làm việc nằm phía trên đường cong? (@sec:abx-balance)
2. Một phép rửa có $\Phi$ = 0,7. Thêm năm mươi mâm thì được gì? (@sec:abx-stages)
3. Câu hỏi nào có câu trả lời không đơn vị, và câu hỏi nào có câu trả lời tính bằng mét? (@sec:abx-split)
4. Bạn muốn đưa oxygen vào nước. Giọt hay bọt, và vì sao? (@sec:abx-spray-or-bubble)
5. Vì sao có một cái tháp thứ hai? (@sec:abx-give-back)
