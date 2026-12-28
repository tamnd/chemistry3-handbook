---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/summary.md
source_hash: dc52abac
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lớp khí đứng yên, một độ dốc và một mũi tên. Uốn lớp ấy quanh một giọt nước, hay đặt hai lớp chồng lên nhau, là bạn có cả chương.

::: figure fig:mfx-summary-fick {fig=t2-04-summary-fick width=1}
Cả chương trong bốn hình: cái màng, dòng trôi, quả cầu và bước nhảy.
:::

- *Ba tấm thẻ có cùng một dạng.* Động lượng, nhiệt và phân tử đi xuống dốc của riêng mình. Chỉ trong chất khí thì ba con số mới gần nhau (@sec:mfx-three-cards).
- *Phân tử có thể được mang đi và có thể tự đi,* và mật độ dòng là tổng của cả hai (@law:mfx-fick-full).
- *Màng đứng yên không giữ lại gì,* nên đường phân bố của nó thẳng (@def:mfx-still-film).
- *Màng mỏng một nửa, mật độ dòng gấp đôi.* Màng là một trở lực $\delta/D$, theo @eq:mfx-film.
- *Hơi nước leo qua không khí đứng yên thì làm cả khối khí chuyển động.* Ở nhiệt độ phòng, điều này thêm một phần trăm, gần điểm sôi thì nó quyết định (@thm:mfx-stefan).
- *Giọt nước mặc một cái màng dày bằng chính bán kính của mình*, theo @eq:mfx-ball-flux.
- *Bình phương của đường kính giảm đều* (@thm:mfx-square-law). Rộng gấp đôi thì sống lâu gấp bốn.
- *Giọt nước đang khô thì lạnh đi,* và nó sống lâu gấp khoảng ba lần giọt ấm (@sec:mfx-drop-cold).
- *Ở mặt phân cách, thế hoá học bằng nhau còn nồng độ thì nhảy* (@def:mfx-interface-equilibrium).
- *Hai màng xếp thành hàng là hai trở lực,* và tỉ số hoà tan định trọng lượng cho trở lực thứ hai (@thm:mfx-two-films).
- *Trước khi khuấy, hãy hỏi phía nào giữ lại* (@sec:mfx-who-holds-back).

Những giọt nước trong không khí đứng yên 20 °C với độ ẩm 50 phần trăm, lạnh đến mức chúng tự lạnh được:

| Bề ngang ban đầu | Thời gian sống |
| --- | ---: |
| 10 µm, sương mù | 0,2 s |
| 0,1 mm, mưa phùn | 18 s |
| 1 mm, giọt nước trên lá | 30 phút |
| 2 mm, mưa | 2 giờ |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ----------------------------------------- | -------------------------------- | ---------------- |
| $J = cu - D\,\mathrm{d}c/\mathrm{d}x$ | phần được mang đi và phần tự đi | @eq:mfx-fick-full |
| $u$ | tốc độ trung bình của mọi phân tử trong hỗn hợp | @law:mfx-fick-full |
| $\delta$ | bề dày của màng đứng yên | @def:mfx-still-film |
| $J = D(c_1-c_2)/\delta$ | mật độ dòng qua một màng | @eq:mfx-film |
| $c_\mathrm{t}$, $y$ | nồng độ của cả khối khí, phần của hơi nước | @sec:mfx-air-has-a-slope |
| $J = \frac{Dc_\mathrm{t}}{L}\ln\frac{1-y_2}{1-y_1}$ | mật độ dòng qua một chất khí có mật độ dòng toàn phần bằng không | @eq:mfx-stefan |
| $1 + \tfrac12(y_1+y_2)$ | hệ số trôi khi các phần nhỏ | @sec:mfx-when-it-counts |
| $J = D(c_\mathrm{s}-c_\infty)/r_\mathrm{d}$ | mật độ dòng ở bề mặt giọt nước | @eq:mfx-ball-flux |
| $d^2 = d_0^2 - bt$ | định luật bình phương, với $b$ tính bằng m²/s | @eq:mfx-square-law |
| $s = c_\mathrm{water}/c_\mathrm{air}$ | tỉ số hoà tan khi đã cân bằng | @sec:mfx-jump |
| $\frac{\delta_\mathrm{g}}{D_\mathrm{g}} + \frac{\delta_\mathrm{w}}{sD_\mathrm{w}}$ | trở lực của hai màng, nhìn từ phía không khí | @eq:mfx-two-films |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao đường phân bố trong màng đứng yên là một đường thẳng? (@sec:mfx-straight-line)
2. Không khí trong cốc có độ dốc mà mật độ dòng toàn phần bằng không. Cái gì mang nó trở lên? (@sec:mfx-air-has-a-slope)
3. Giọt này rộng gấp ba giọt kia. Nó sống lâu hơn bao nhiêu lần, và vì sao? (@sec:mfx-square-law)
4. Oxygen trong nước và trong không khí đã cân bằng với nhau. Cái gì bằng nhau, và cái gì không? (@sec:mfx-jump)
5. Bạn muốn có nhiều oxygen hơn trong bể. Vì sao thổi mạnh hơn trên mặt nước yên lại không giúp được, và cái gì thì giúp được? (@sec:mfx-who-holds-back)
