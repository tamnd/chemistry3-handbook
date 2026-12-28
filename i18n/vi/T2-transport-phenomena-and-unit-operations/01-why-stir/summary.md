---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/summary.md
source_hash: cba226d8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi tính bất cứ điều gì, hãy hỏi quãng đường ấy mất bao lâu.

::: figure fig:stw-summary-why-stir {fig=t2-01-summary-why-stir width=1}
Cả chương trong bốn hình: chuyến đi, đồng hồ, độ dốc và lần gấp.
:::

- *Phân tử không có đích.* Mỗi bước là một lần tung đồng xu (@def:stw-random-walk).
- *Đám đông rộng ra theo căn của số bước.* Sau $N$ bước, khoảng cách điển hình là $\sqrt N$ bước (@thm:stw-square-root).
- *Đồng hồ khuếch tán là $t_L = L^2/2D$.* Quãng đường gấp mười cần thời gian gấp một trăm (@eq:stw-clock).
- *Đồng hồ ấy cho một số trung bình.* Số ấy có thể lớn hay nhỏ hơn thời gian thật hai ba lần, và ta chỉ dùng nó ở mức chính xác ấy (@sec:stw-clock).
- *Chỗ nào nhiều thì nhiều phân tử rời đi.* Dòng còn lại sau khi trừ đến từ số lượng, không đến từ một sức đẩy (@sec:stw-who-crosses).
- *Định luật Fick:* mật độ dòng bằng $-D$ nhân với độ dốc. Đường cong cao bao nhiêu không quan trọng (@law:stw-fick).
- *Lát mỏng giữ lại phần vào mà không ra.* Đường thẳng thì giữ nguyên, đồi thì thấp dần, thung lũng thì đầy dần (@sec:stw-slice).
- *Trừ năm, trừ chín, và xa bên dưới:* số mũ của mười trong $D$, tính bằng m²/s, cho chất khí, chất lỏng và chất rắn (@sec:stw-scale-of-d).
- *Cái thìa không trộn, nó gấp.* Mỗi lần gấp làm thời gian ngắn đi bốn lần (@eq:stw-folds).
- *Dòng chảy cho quãng đường dài, khuếch tán cho đoạn ngắn cuối cùng.* Số Péclet cho biết bên nào nhanh hơn (@def:stw-peclet).
- *Bên trong một hạt thì không cái thìa nào giúp được.* Hãy làm cho hạt nhỏ đi (@sec:stw-useless).

Bốn quãng đường nên nhớ, cho đường trong nước đứng yên ở 25 °C:

| Quãng đường | Thời gian |
| --- | --- |
| 0,1 mm, một tờ giấy | 10 giây |
| 1 mm, một đồng xu | mười lăm phút |
| 1 cm, một ngón tay | một ngày |
| 10 cm, một bàn tay | một mùa |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $\ell$, $t_1$ | một bước và thời gian của nó | @sec:stw-from-steps |
| $D$ | hệ số khuếch tán, tính bằng m²/s | @def:stw-diffusion-coefficient |
| $\langle x^2\rangle = 2Dt$ | trung bình của các bình phương quãng đường theo một hướng | @eq:stw-two-d-t |
| $L$ | độ dài quyết định; luôn nói rõ là độ dài nào | @sec:stw-clock |
| $t_L = L^2/2D$ | đồng hồ khuếch tán | @eq:stw-clock |
| $J$ | mật độ dòng mol, tính bằng mol/(m² s) | @def:stw-molar-flux |
| $J = -D\,\mathrm dc/\mathrm dx$ | định luật Fick | @eq:stw-fick |
| $\Delta c/\Delta t = (J_\mathrm{in} - J_\mathrm{out})/\Delta x$ | phép cân bằng của một lát mỏng | @eq:stw-slice |
| $D \approx \tfrac13\lambda\bar v$ | chất khí | @eq:stw-gas-d |
| $\mathrm{Pe} = uL/D$ | dòng chảy so với khuếch tán | @eq:stw-peclet |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao một đám đông không có đích lại rộng dần ra, và vì sao chỉ theo căn bậc hai? (@sec:stw-squares)
2. Trong nước đứng yên, đường đi được bao xa trong một ngày, và bao xa trong bốn ngày? (@sec:stw-clock)
3. Bên trái một vạch có mười phân tử, bên phải có bốn. Mỗi chiều có bao nhiêu phân tử bước qua, và vì sao? (@sec:stw-who-crosses)
4. Khi nào nồng độ trong một lát mỏng giữ nguyên, dù vẫn có phân tử chảy qua? (@sec:stw-slice)
5. Cái thìa thay đổi điều gì, và khi nào thì khuấy cũng như không? (@sec:stw-useless)
