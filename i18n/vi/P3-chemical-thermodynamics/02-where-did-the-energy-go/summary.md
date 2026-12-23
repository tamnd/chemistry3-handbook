---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/summary.md
source_hash: 54d40de0
translator: agent:vi-2026-12
reviewed_by: ""
---

Tay bạn đã cảm thấy một chiếc bơm ấm. Không có nhiệt nào đi vào, chỉ có công. Khối chì trên sợi dây đã cho thấy công và nhiệt cùng làm đầy một kho, luôn theo cùng một tỉ giá, và sau đó không ai nói được là do cái nào trong hai. @fig:acc-summary đặt cuốn sổ lên một trang.

::: figure fig:acc-summary {fig=p3-02-summary-account-book width=1}
Các ý của chương, và ý này dẫn đến ý kia như thế nào.
:::

Những điều bạn nên mang theo:

- **Công và nhiệt được trả bằng cùng một đơn vị.** 4,18 J làm 1 g nước ấm thêm 1 K, và ai trả cũng được, cánh khuấy hay ngọn lửa.
- **Nội năng thuộc về trạng thái.** Trong một hệ kín, nó thay đổi một lượng $q + w$, và chỉ thay đổi vì thế. Cái gì đi vào thì dương.
- **Nhiệt và công là hai cửa.** Chúng chỉ mang tên ấy trong lúc đi qua ranh giới. Bên trong chỉ có $U$.
- **Ranh giới quyết định.** Một chiếc quạt, một căn phòng, hai ranh giới, hai cuốn sổ. Cả hai đều đúng.
- **Công của một chất khí là diện tích nằm dưới áp suất bên ngoài.** Khí nở chậm cho nhiều nhất, khí ùa vào chỗ trống không cho gì.
- **Làm nóng một chất khí trong bình hở thì tốn hơn.** Nó phải đẩy không khí ra, và với một mol khí lí tưởng, phần này là 8,31 J cho mỗi kelvin. Với chất lỏng và chất rắn thì gần như không có gì.
- **Bình hở thì có $H = U + pV$.** Ở áp suất không đổi, biến thiên của nó chính là nhiệt.
- **Khi không có nhiệt, công hiện ra thành nhiệt độ.** Bị nén thì khí nóng lên. Khí đẩy thì khí lạnh đi.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------- | ------------ | ------------------------------ |
| $\Delta U = q + w$ | @eq:acc-first-law | hệ kín; luôn luôn |
| $w = -p_\mathrm{ext}\,\Delta V$ | @eq:acc-work | áp suất bên ngoài không đổi, chỉ có công thể tích |
| $w = -nRT\ln(V_2/V_1)$ | @eq:acc-w-isothermal | khí lí tưởng, đường chậm nhất, $T$ không đổi |
| $C_{p,\mathrm{m}} - C_{V,\mathrm{m}} = R$ | @eq:acc-cp-cv | khí lí tưởng |
| $\Delta H = \Delta U + \Delta n_\mathrm{gas}RT$ | @eq:acc-dn-gas | $T$ không đổi, các khí lí tưởng, bỏ qua thể tích của chất lỏng và chất rắn |
| $T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}$ | @eq:acc-adiabat-tv | khí lí tưởng, không có nhiệt, đường chậm nhất, $C_V$ không đổi |
| $\mathrm{d}T/\mathrm{d}h = -Mg/C_{p,\mathrm{m}}$ | @eq:acc-lapse | không khí khô bị nâng lên mà không có nhiệt |

Định luật thứ nhất là một định luật của tự nhiên. Enthalpy là một định nghĩa. Mọi công thức có chữ $R$ đều thuộc về mô hình khí lí tưởng.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $U$, $H$ | nội năng, enthalpy, J | @sec:acc-first-law, @sec:acc-enthalpy |
| $q$, $w$ | nhiệt đi vào hệ, công lên hệ, J | @sec:acc-first-law |
| $p_\mathrm{ext}$ | áp suất từ bên ngoài, bar | @sec:acc-pushing-back |
| $C_{V,\mathrm{m}}$, $C_{p,\mathrm{m}}$ | nhiệt dung của một mol ở thể tích không đổi và ở áp suất không đổi, J/(mol K) | @sec:acc-locked-or-free |
| $\gamma$ | $C_p/C_V$, không có đơn vị | @sec:acc-how-hot |
| $\Delta n_\mathrm{gas}$ | số mol khí sinh ra trừ số mol khí bị dùng | @sec:acc-enthalpy |

## Sáu câu hỏi cho ngày mai

1. Hai chiếc cốc có cùng lượng nước ở 21 °C. Một cốc đã được khuấy. Cốc nào? (@sec:two-ways-to-warm-water)
2. Một viên pin chạy một chiếc xe đồ chơi. Hãy cho biết dấu của $q$, $w$ và $\Delta U$ với viên pin. (@sec:one-account)
3. Một chất khí đẩy với 5 bar chống lại không khí ở 1 bar. Áp suất nào trong hai áp suất đứng trong công thức tính công? (@sec:work-is-an-area)
4. Khi nào một chất khí nở ra mà không sinh công? (@sec:work-is-an-area)
5. Làm một mol nitơ nóng thêm 10 K trong bình kín hay dưới pit-tông thả tự do thì tốn hơn, và tốn hơn bao nhiêu? (@sec:two-heat-capacities)
6. Vì sao trên núi cao lại lạnh, tuy không khí nóng bay lên? (@sec:no-heat-gets-in)
