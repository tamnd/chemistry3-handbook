---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/summary.md
source_hash: 75207bca
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:vir-summary có con đường của chương này trong một hình vẽ. Nó đi từ hai nguyên tử đến một cái bình trên cân, rồi đi ngược trở lại. Hãy kể cho ai đó nghe chuyện gì xảy ra ở mỗi mũi tên.

::: figure fig:vir-summary {fig=p6-10-summary-hole-and-hill width=1}
Từ một cặp đến chất khí qua bốn bước: năng lượng, thừa số trừ một, các diện tích, $B(T)$. Đường về là một phép khớp.
:::

- *Những chỗ đã có người ngồi.* Một quả cầu cứng đóng phần chỗ của tám quả cầu đối với tâm của quả kế tiếp. Chia cho hai quả thì được bốn lần thể tích của chính nó, ở mọi nhiệt độ (@law:vir-hard-balls).
- *Những chỗ ở gần.* Một chỗ trong thung lũng được tính nhiều hơn một. Chất khí càng lạnh thì nó càng được tính nhiều (@sec:vir-ring).
- *Một cái tổng.* Mọi điều mới của một khí thực đều nằm trong $Z/V^N$ (@def:vir-configurational-integral). Trong khí loãng, chỉ các cặp làm nó thay đổi (@der:vir-pairs).
- *Cái hố và ngọn đồi.* $B(T)$ là cái hố trừ đi ngọn đồi (@law:vir-b-of-t). Khi lạnh, ngọn đồi thắng, còn khi nóng, cái hố thắng.
- *Bằng bút chì.* Một thung lũng vách thẳng cần ba con số (@law:vir-square-well). Với argon, chúng cho lại chín giá trị, lệch không quá khoảng 1 cm³/mol (@ex:vir-argon-well).
- *Một lời nhắc.* Những thung lũng khác nhau cho gần như cùng một $B(T)$. Bạn được tin kích thước, còn độ sâu thì chỉ khi đi cùng với bề rộng (@sec:vir-fit-hides).
- *Van der Waals.* $b$ của ông là cái hố, còn $a$ của ông là ngọn đồi của một chất khí nóng (@law:vir-van-der-waals).
- *Giới hạn.* Khi có nhiều hơn một láng giềng ngồi trong thung lũng thì chỉ có các cặp là chưa đủ (@sec:vir-not-enough).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $B = \tfrac23\pi N_\mathrm{A}d^3$ | @eq:vir-hard-balls | quả cầu cứng, không có lực hút |
| $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ | @eq:vir-f | luôn luôn, vì là định nghĩa |
| $Q = Z/(N!\,\Lambda^{3N})$ | @eq:vir-q-from-z | $\Lambda$ ngắn hơn nguyên tử nhiều |
| $\ln(Z/V^N) = N^2v_\mathrm{x}/(2V)$ | @eq:vir-ln-z | khí loãng |
| $B(T) = -2\pi N_\mathrm{A}\int f(r)\,r^2\,\mathrm{d}r$ | @eq:vir-b-of-t | phân tử tròn, $\Lambda$ ngắn |
| $B(T) = b\,[1 - (\lambda^3-1)(\mathrm{e}^{\varepsilon/(kT)}-1)]$ | @eq:vir-square-well | thung lũng vách thẳng |
| $B(T) = b - a/(RT)$ | @eq:vir-van-der-waals | $\varepsilon/(kT)$ nhỏ |

Những con số đáng thuộc lòng. Với argon, $b$ khoảng 36 cm³/mol, thung lũng kéo dài từ khoảng 0,31 đến 0,52 nm và sâu 93 K, và dấu đổi ở 409 K.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $r$ | khoảng cách giữa hai tâm, nm | @def:vir-pair-potential |
| $u(r)$ | năng lượng của một cặp, J | @def:vir-pair-potential |
| $f(r)$ | thừa số của một chỗ trừ một, không có đơn vị | @eq:vir-f |
| $Z$ | cái tổng theo mọi chỗ, m³ luỹ thừa $N$ | @def:vir-configurational-integral |
| $v_\mathrm{x}$ | phần chỗ thêm của một cặp, nm³ | @der:vir-pairs |
| $d$ | đường kính của quả cầu cứng, nm | @law:vir-hard-balls |
| $\lambda$ | tầm với của thung lũng chia cho $d$, không có đơn vị | @law:vir-square-well |
| $\varepsilon$ | độ sâu của thung lũng, J | @law:vir-square-well |
| $\sigma_\mathrm{p}$, $\varepsilon_\mathrm{p}$ | chỗ bằng không và độ sâu của đường cong trơn | @eq:vir-smooth |
| $a$, $b$ | hai con số của van der Waals | @law:vir-van-der-waals |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao phần chỗ mà một quả cầu đóng lại bằng tám lần thể tích của nó, và vì sao chất khí chỉ cảm thấy bốn? (@sec:vir-keep-out)
2. Một chỗ được tính là 1,86. Cái gì ngồi ở gần nó, và con số 1,86 thay đổi thế nào khi chất khí nóng lên? (@sec:vir-ring)
3. Vì sao một lực hút yếu ở xa có thể thắng một bức tường cứng ở gần? (@sec:vir-shells)
4. Ở nhiệt độ Boyle có gì đặc biệt, và có gì thì không? (@ex:vir-boyle)
5. Trong ba con số của argon, con số nào bạn ít tin nhất khi nó đứng một mình? (@sec:vir-fit-hides)
6. $a$ và $b$ là gì? (@sec:vir-old-equation)
