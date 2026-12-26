---
title: Tóm tắt
source: content/P4-chemical-kinetics/08-over-the-pass/summary.md
source_hash: 7546307f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tấm bản đồ, một phép đếm, một độ cao, một độ rộng, và những nơi phép đếm hỏng. @fig:pas-summary-pass có cả năm.

::: figure fig:pas-summary-pass {fig=p4-08-summary-pass width=1}
Cả chương trên một trang. Tấm bản đồ cho con đèo. Phép đếm ở con đèo cho hằng số. Độ cao và độ rộng là hai phần của nó, và ba chuyện có thể làm hỏng nó.
:::

- *Bản đồ.* Năng lượng của một nhóm nguyên tử, ứng với mỗi cách sắp xếp các hạt nhân, là một mặt. Các chất là những thung lũng (@def:pas-surface). Trạng thái chuyển tiếp là con đèo: một đỉnh theo một hướng và một đáy theo mọi hướng khác (@def:pas-pass).
- *Con đường.* Ngọn đồi năng lượng trong sách giáo khoa là một lát cắt qua tấm bản đồ, dọc theo con đường tốt nhất. Nó giấu đi độ rộng của con đèo.
- *Phép đếm.* Những phân tử ở trên đỉnh, nhân với tốc độ chúng rời đi. Chiều dài của đoạn đường và khối lượng triệt tiêu, còn $k_\mathrm{B}T/h$ ở lại (@der:pas-count-at-the-top).
- *Độ cao.* $\Delta G^\ddagger$ là hằng số tốc độ trong bộ quần áo khác. Ở 25 °C, một thừa số mười là 5,7 kJ/mol. Với hai hạt, nó cần một chuẩn (@sec:pas-standard-state).
- *Độ rộng.* $\Delta S^\ddagger$ lớn hơn 0 với một con đèo lỏng và nhỏ hơn 0 với một con đèo chặt. Một liên kết đứt thì lỏng, và một vòng khép lại thì chặt (@sec:pas-sign).
- *Chắc đến đâu.* Entropy nằm ở đầu một cánh tay đòn dài, và sai số của nó bị buộc vào sai số của enthalpy. $\Delta G^\ddagger$ ở nhiệt độ trung bình là con số tốt (@lab:pas-eyring-1921).
- *Một phép đếm đầy đủ.* Với $\ce{H + H2}$, chỉ riêng mặt thế năng cho hằng số ở 1000 K đúng đến khoảng một phần mười, còn ở 300 K thì nhỏ quá năm lần (@ex:pas-hydrogen).
- *Các giới hạn.* Có phân tử quay lại, có phân tử đi xuyên qua ngọn đồi, có phân tử không được thay. Và chính tấm bản đồ có thể sai (@sec:where-it-breaks).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $k = \frac{k_\mathrm{B}T}{h}\frac{q^\ddagger}{q_\mathrm{A}}\mathrm{e}^{-E_0/RT}$ | @eq:pas-count | đỉnh cân bằng với thung lũng, không ai quay lại, không có đường hầm |
| $k = \kappa\frac{k_\mathrm{B}T}{h}(c^\circ)^{1-m}\mathrm{e}^{\Delta S^\ddagger/R}\mathrm{e}^{-\Delta H^\ddagger/RT}$ | @eq:pas-eyring | như trên, với $\kappa$ cho những gì còn lại |
| $\Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}$ | @eq:pas-height | một giai đoạn, một phân tử, $\kappa = 1$ |
| $\ln\frac{k}{T} = \ln\frac{k_\mathrm{B}}{h} + \frac{\Delta S^\ddagger}{R} - \frac{\Delta H^\ddagger}{RT}$ | @eq:pas-line | cả hai phần không đổi theo $T$ |
| $E_\mathrm{a} = \Delta H^\ddagger + RT$ | @eq:pas-link | một phân tử, hoặc một giai đoạn bất kì trong dung dịch |
| $A = \mathrm{e}\frac{k_\mathrm{B}T}{h}(c^\circ)^{1-m}\mathrm{e}^{\Delta S^\ddagger/R}$ | @eq:pas-link | như trên |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $a$, $b$ | khoảng cách từ nguyên tử giữa đến hai nguyên tử bên cạnh, pm | @sec:pas-two-distances |
| $\ddagger$ | "ở trên đèo" | @def:pas-pass |
| $q$, $q^\ddagger$ | số trạng thái mà hơi ấm với tới được, trong thung lũng và ở trên đèo | @sec:pas-how-many |
| $\delta$ | chiều dài của đoạn đường ngắn trên đỉnh, m | @der:pas-count-at-the-top |
| $E_0$ | độ cao của trạng thái thấp nhất ở trên đèo so với trạng thái thấp nhất trong thung lũng, J/mol | @sec:pas-threshold |
| $\kappa$ | phần của những phân tử đi qua mà không quay lại | @sec:pas-come-back |
| $\Delta G^\ddagger$, $\Delta H^\ddagger$, $\Delta S^\ddagger$ | năng lượng Gibbs, enthalpy và entropy hoạt hoá | @sec:the-height-that-belongs-to-a-constant, @sec:tight-and-loose |
| $c^\circ$ | nồng độ chuẩn, mol/L | @sec:pas-standard-state |
| $h$ | hằng số Planck, J s (chứ không phải nửa bề rộng như trong Chương 1) | @eq:pas-the-number |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Theo hướng nào thì một con đèo là đỉnh, và theo những hướng nào nó là đáy? (@sec:pas-lowest-place)
2. Vì sao chiều dài của đoạn đường trên đỉnh triệt tiêu, và vì sao khối lượng cũng thế? (@sec:pas-how-fast)
3. Độ cao nào ứng với thời gian đợi trung bình một giây ở 25 °C, và độ cao nào ứng với một nghìn giây? (@sec:pas-constant-to-height)
4. Hai giai đoạn có năng lượng hoạt hoá bằng nhau và tốc độ khác nhau. Điều gì khác nhau? (@sec:pas-same-height)
5. Vì sao $\Delta G^\ddagger$ được biết rõ hơn $\Delta H^\ddagger$ và $\Delta S^\ddagger$ nhiều đến thế? (@sec:pas-tie)
6. Trong ba chỗ hỏng, chỗ nào làm hằng số thật lớn hơn phép đếm, và bạn thấy nó trong một cái bảng bằng cách nào? (@sec:pas-tunnel)
