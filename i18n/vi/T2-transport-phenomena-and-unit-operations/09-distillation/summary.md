---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/summary.md
source_hash: 620ae211
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai đường thẳng, một nguyên liệu, và một cây bút chì đi xuống ở giữa chúng.

::: figure fig:dst-summary-distillation {fig=t2-09-summary-distillation width=1}
Cả chương trong bốn hình: cái tháp với hai phần của nó, các bước, hai giới hạn, và bức tường.
:::

- *Phép cân bằng nói bao nhiêu, và các mâm nói tinh khiết đến đâu* (@sec:dst-how-much).
- *Ở phía trên nguyên liệu, tháp rửa B ra; ở phía dưới, tháp đun A ra* (@def:dst-column-parts).
- *Trên đỉnh thì lạnh, dưới đáy thì nóng,* dù không ai làm mát các mâm (@sec:dst-cold-top).
- *Mỗi sản phẩm cho một đường thẳng, và trạng thái của nguyên liệu nói hai đường gặp nhau ở đâu* (@thm:dst-feed-line).
- *Góc trên đường cong là một bậc. Góc trên đường thẳng là một khoảng giữa hai tầng* (@sec:dst-corner).
- *Tất cả quay về: số bậc ít nhất. Các đường chạm đường cong: hồi lưu nhỏ nhất* (@sec:dst-all-back, @sec:dst-least-reflux).
- *Mỗi con số chín tốn cùng một số bậc, và 100 phần trăm thì tốn hết mọi bậc trên đời* (@sec:dst-nines).
- *Độ tinh khiết làm tháp cao, dòng chảy làm tháp rộng* (@sec:dst-width).
- *Bạn trả tiền cho cú rơi của nhiệt, không phải cho việc mất nhiệt* (@sec:dst-the-bill).
- *Một mâm thì ít hơn một bậc, còn nồi đun là một bậc* (@ex:dst-trays).
- *Ở chỗ $\alpha = 1$ có một bức tường* (@def:dst-azeotrope). Ở đó đừng kéo mạnh hơn. Hãy tìm một khác biệt khác.

Tháp của chúng ta bằng con số: nửa này nửa kia đi vào, 95 và 5 phần trăm đi ra, $\alpha = 2{,}5$.

| Cái gì | Con số |
| --- | ---: |
| số bậc ít nhất | 6,4 |
| hồi lưu nhỏ nhất | 1,10 |
| ở $R = 1{,}65$ | 11,7 bậc |
| nguyên liệu | ở bậc 6 |
| nhiệt cho một mol nguyên liệu | 42 kJ |
| số mâm, khi mỗi mâm làm được 60 phần trăm của một bậc | 18 |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ------------------------------------ | -------------------------------- | ---------------- |
| $x_\mathrm{F}$, $x_\mathrm{D}$, $x_\mathrm{B}$ | phần mol của A trong nguyên liệu, trong sản phẩm đỉnh và trong sản phẩm đáy | @def:dst-column-parts |
| $\frac{\dot n_\mathrm{D}}{\dot n_\mathrm{F}} = \frac{x_\mathrm{F} - x_\mathrm{B}}{x_\mathrm{D} - x_\mathrm{B}}$ | bao nhiêu đi ra ở đỉnh | @eq:dst-share |
| $q$ | số mol chất lỏng mà phần dưới nhận được cho mỗi mol nguyên liệu | @sec:dst-feed-state |
| $y = \frac{q}{q - 1}x - \frac{x_\mathrm{F}}{q - 1}$ | đường nguyên liệu | @eq:dst-feed-line |
| $N_\mathrm{min} = \ln(\dots)/\ln\alpha$ | số bậc ít nhất | @eq:dst-fenske |
| $R_\mathrm{min} = \frac{x_\mathrm{D} - y_\mathrm{p}}{y_\mathrm{p} - x_\mathrm{p}}$ | hồi lưu nhỏ nhất | @eq:dst-rmin |
| $u_\mathrm{max} = k\sqrt{(\rho_\mathrm{L} - \rho_\mathrm{V})/\rho_\mathrm{V}}$ | tốc độ cao nhất của hơi, một công thức thực nghiệm | @eq:dst-souders |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao một cái tháp có nguyên liệu cần hai đường thẳng? (@sec:dst-lower-line)
2. Một góc trên đường cong nghĩa là gì, và một góc trên đường thẳng nghĩa là gì? (@sec:dst-corner)
3. Hai bức tường nào mà tiền bạc không dời được, và ở giữa chúng là gì? (@sec:dst-between)
4. Nhiệt mà bạn đưa vào nồi đun đi đâu? (@sec:dst-the-bill)
5. Vì sao một cái tháp, cao bao nhiêu cũng vậy, dừng lại ở 90 phần trăm ethanol? (@sec:dst-wall)
