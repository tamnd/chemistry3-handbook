---
title: Tóm tắt
source: content/P7-electrochemistry/08-walls-that-choose/summary.md
source_hash: 116c6cfb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bức tường cho loại ion này qua và giữ loại ion kia lại thì có điện áp. Chỉ cần vài ion là đủ làm ra nó. Điện áp ấy bằng bao nhiêu thì tuỳ ai qua được. @fig:wal-summary-map có ba trường hợp.

::: figure fig:wal-summary-map {fig=p7-08-summary-map width=1}
Một câu hỏi, "ai qua được?", và ba câu trả lời. Mỗi trường hợp có điều kiện riêng và phương trình riêng. Bầu thuỷ tinh là trường hợp thứ tư: nhìn thì giống trường hợp thứ ba, mà cấu tạo thì giống trường hợp thứ nhất.
:::

1. Bức tường giữa hai loại nước mặn là một tụ điện. Trong một tế bào bán kính 10 µm, ba trong 100 000 ion potassium làm ra 90 mV.
2. Các điện tích thêm nằm sát tường. Nước ở hai bên trung hoà, trong chừng mực mà một phép phân tích thấy được.
3. Vài nanômét tường biến một điện áp nhỏ thành một điện trường mà không khí không chịu nổi.
4. Khi một ion không qua được còn các ion khác qua được, các ion khác ấy đến chỗ nghỉ. Khi đó tích của ion dương và ion âm bằng nhau ở hai bên (@def:wal-donnan-equilibrium).
5. Điện áp của một khối gel tuỳ vào tỉ số giữa điện tích cố định của nó và muối ở ngoài. Nhiều muối thì che mất các điện tích. Cũng vì thế mà một màng trao đổi ion thôi không chọn nữa khi muối đặc.
6. Khi nhiều loại ion qua được và không loại nào đến được chỗ nghỉ, điện áp là giá trị mà ở đó các dòng của chúng gộp lại không chở điện tích @eq:wal-zero-current.
7. Trong phương trình Goldman, mỗi ion được tính với độ thấm *nhân* nồng độ của nó. Một chỗ rò cỡ một phần trăm có thể dời điện áp đi một phần mười.
8. Nghỉ không phải là cân bằng. Các chỗ rò vẫn chảy, và một cái bơm trả giá cho chúng.
9. Tín hiệu của dây thần kinh là một bức tường đổi ý về việc chọn ai. Các nồng độ gần như không nhận ra.
10. Bầu thuỷ tinh có lớp da với những chỗ ngồi cho $\ce{H+}$. Trong base mạnh, ion sodium chiếm một số chỗ, và số chỉ thấp hơn sự thật.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\text{phần} = 3C\lvert\Delta\varphi\rvert/(Fcr)$ | @eq:wal-part | tế bào tròn, tường như một tụ điện |
| $c_{\ce{K}}^\mathrm{in}c_{\ce{Cl}}^\mathrm{in} = c^2$ | @eq:wal-products | cả hai ion đang nghỉ, mỗi ion một điện tích, dung dịch loãng |
| $\Delta\varphi = \frac{RT}{F}\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}$ | @eq:wal-donnan | như trên, và bên trong trung hoà |
| $J_{\ce{K}} + J_{\ce{Na}} - J_{\ce{Cl}} = 0$ | @eq:wal-zero-current | luôn luôn, khi điện áp đứng yên và không có bơm nào chuyển điện tích |
| $\Delta\varphi$ với $P_\mathrm{B}c_\mathrm{B}$ | @eq:wal-goldman | trường không đổi, ion có một điện tích và không quấy rầy nhau |
| $\Delta\varphi = \text{const} + \frac{RT}{F}\ln(a_{\ce{H}} + ka_{\ce{Na}})$ | @eq:wal-selectivity | các chỗ ngồi trong lớp da giống nhau; với thuỷ tinh thật thì chỉ thô |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta\varphi$ | thế màng, bên trong trừ bên ngoài, V | @sec:wal-capacitor |
| $C$ | điện dung của tường tính theo diện tích, F/m² | @sec:wal-capacitor |
| $u$ | điện áp tính bằng bước $RT/F$, không đơn vị | @sec:wal-equal-products |
| $c_\mathrm{X}$, $z_\mathrm{X}$ | nồng độ và số điện tích của các điện tích cố định | @sec:wal-two-rules |
| $\Pi$ | áp suất thẩm thấu, Pa | @sec:wal-water-follows |
| $J$ | thông lượng tổng cộng ra khỏi tế bào, mol/(m² s) | @sec:wal-two-ways |
| $P_\mathrm{B}$ | độ thấm của tường cho B, m/s | @sec:wal-how-easily |
| $g$, $E_{\ce{K}}$ | độ dẫn của tường cho một ion, S/m²; điện áp cân bằng của ion ấy, V | @sec:wal-constant-field |
| $k$ | độ chọn lọc của một loại thuỷ tinh cho ion sodium so với $\ce{H+}$, không đơn vị | @sec:wal-bulb |
| $\theta$ | phần chỗ ngồi mà $\ce{H+}$ giữ, không đơn vị | @sec:wal-bulb |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| điện dung của tường tế bào | khoảng 1 µF/cm² |
| bề dày của tường | khoảng 5 nm |
| $RT/F$ ở 25 °C và ở 37 °C | 25,7 mV và 26,7 mV |
| số ion cho 90 mV | 5,6 × 10¹¹ trên 1 cm² |
| một tế bào khi nghỉ | khoảng −70 mV |
| chỗ nghỉ của ion potassium và ion sodium của một tế bào | −86 mV và +67 mV |
| thuỷ tinh, cho một đơn vị pH ở 25 °C | 59,2 mV |
| điện trở của một bầu thuỷ tinh | khoảng 100 megaôm |

## Gập sách lại

1. Bao nhiêu ion làm ra 90 mV? Hãy nói nó là phần nào của ion potassium, và vì sao lại ít đến thế.
2. Tìm điện áp của một khối gel từ hai cân bằng và một phép cộng điện tích.
3. Ion potassium cân bằng ở −86 mV và ion sodium ở +67 mV. Hãy nói trong hai câu điều gì quyết định điện áp nằm giữa chúng.
4. Cái gì bằng không trong một khối gel, và cái gì bằng không trong một dây thần kinh?
5. Một máy đo chỉ pH 12,0 trong kiềm đặc có sodium. Bạn có tin nó không?
