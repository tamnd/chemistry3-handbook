---
title: Tóm tắt
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/summary.md
source_hash: "049b7226"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chương trình tính một phân tử đứng yên. Bốn bậc dẫn từ đó đến một mol khí, và bạn kiểm tra được từng bậc một.

::: figure fig:ens-summary {fig=q2-06-summary-staircase width=1}
Cầu thang từ $E$ đến $G$. Trên mỗi bậc là những gì nó thêm vào, và dưới mỗi bậc là những gì nó cần từ kết quả in ra.
:::

- *Bốn bậc:* năng lượng điểm không, nhiệt, $pV$, và $-TS$. Bậc cuối là bậc lớn nhất với mọi chất khí nhỏ (@law:ens-staircase).
- *Ba phần của entropy.* Phần bay hỏi khối lượng, phần quay hỏi hình dạng và con số $s$, còn phần dao động hỏi các sóng (@law:ens-parts).
- *207 cm⁻¹ là thước đo của một ngày ấm.* Một sóng cao hơn nó nhiều thì không cho entropy, còn một sóng thấp hơn nó nhiều thì cho rất nhiều (@sec:ens-three-sums).
- *Hai khoảng chênh* nằm giữa một sóng điều hoà tính ra và một dải: phương pháp, và đường cong không phải là parabol (@sec:ens-two-gaps).
- *Chỉ ở một chỗ không có độ dốc,* và cùng một phương pháp cho cấu trúc và cho các sóng (@law:ens-minimum-only).
- *Đường nghiêng là entropy, đường nằm ngang là năng lượng.* Nhờ thế, bạn chia được độ lệch của một hằng số bằng @eq:ens-misfit.
- *Entropy của một lò xo mềm không có trần.* Entropy của một dao động xoắn thật thì có (@law:ens-low-wave).
- *Cách sửa là một lựa chọn.* Hãy nêu tên quy tắc và giới hạn của nó (@def:ens-quasi-harmonic).
- *1 bar hay 1 mol/L* là 7,96 kJ/mol cho mỗi mol khí, và trong một phản ứng là $\Delta n$ lần chừng ấy (@law:ens-change-of-state).

Năm con số nên nhớ:

| Cái gì | Con số |
| --- | --- |
| $kT/hc$ ở 298,15 K | 207 cm⁻¹ |
| entropy của chuyển động bay của một chất khí có 28 u | 150 J/(mol K) |
| $TS$ của một sóng mềm 100, 50 và 20 cm⁻¹ | 4,3; 6,0 và 8,3 kJ/mol |
| từ 1 bar đến 1 mol/L ở 298,15 K | 7,96 kJ/mol |
| sai số của $K$ khi sai 5 kJ/mol ở 298 K | một thừa số 7,5 |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $E$, $E_0$ | năng lượng ở cực tiểu, không kèm và có kèm năng lượng điểm không | @law:ens-staircase |
| $E_\mathrm{zp} = \tfrac12hc\sum\tilde\nu_i$ | năng lượng điểm không | @sec:ens-four-steps |
| $G = E + E_\mathrm{zp} + [H(T)-H(0)] - TS$ | cầu thang | @eq:ens-staircase |
| $s$ | số cách quay đưa về cùng một hình ảnh | @eq:ens-turn |
| $x = hc\tilde\nu/(kT)$ | sóng, đo bằng độ ấm | @eq:ens-shake |
| $w = 1/(1+(\tilde\nu_0/\tilde\nu)^4)$ | trọng số của lò xo trong quy tắc trộn | @eq:ens-mix |
| $\delta(T)$ | $\Delta G$ tính ra trừ đi $\Delta G$ đo được | @eq:ens-misfit |
| $RT\ln24{,}79$ | từ 1 bar đến 1 mol/L | @eq:ens-litre |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Những bậc nào dẫn từ $E$ đến $G$, và mỗi bậc cần gì? (@sec:ens-four-steps)
2. Vì sao một sóng điều hoà hoàn hảo lại cao hơn dải? (@sec:ens-two-gaps)
3. Đầu vào nào cho entropy của nitơ phải tốt, và đầu vào nào được phép tồi? (@sec:ens-shape)
4. Chương trình giả định gì về một sóng 20 cm⁻¹, và vì sao điều đó sai? (@sec:ens-twist)
5. Hai phân tử thành một. Từ 1 bar đến 1 mol/L, $\Delta G$ dời theo hướng nào? (@sec:ens-count-molecules)
