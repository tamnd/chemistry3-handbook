---
title: Tóm tắt
source: content/P7-electrochemistry/02-where-the-voltage-sits/summary.md
source_hash: 145a4032
translator: agent:vi-2026-12
reviewed_by: ""
---

Con ếch có điện áp của nó, và hai kim loại có điện áp của chúng. Trong cái cột, vôn nằm ở các chỗ giáp ranh, chỗ nào cũng có một phần, và không đồng hồ nào đọc được riêng một phần. @fig:sit-summary-map đặt các chỗ ấy lên một trang.

::: figure fig:sit-summary-map {fig=p7-02-summary-map width=1}
Vôn có thể nằm ở đâu, và bạn biết được gì về mỗi chỗ. Khung dày là những gì đồng hồ cho biết.
:::

1. Trong một kim loại hay một chất lỏng đang nghỉ, điện thế ở đâu cũng như nhau. Nó chỉ đổi ở các chỗ giáp ranh, nên đường đi qua một pin là một cầu thang.
2. Một bậc nửa vôn cần khoảng 10 µC trên mỗi xentimét vuông. Đó là một electron cho khoảng ba mươi nguyên tử của bề mặt, hay vài nanôgam kẽm.
3. Một hạt mang điện có phần hoá học và phần điện. Tổng của chúng là thế điện hoá (@def:sit-electrochemical-potential).
4. Nếu một hạt đi qua được một chỗ giáp ranh thì khi nghỉ tổng ấy ở hai bên bằng nhau (@law:sit-equal-at-rest). Chỉ cần một ít điện tích là đạt được điều đó, vì điện tích rất đắt.
5. Không đo riêng được từng phần. *Độ thay đổi* của một bậc thì đo được, và nó theo định luật Nernst.
6. Vôn kế so sánh electron trong hai sợi dây. Nếu hai dây cùng một kim loại thì số chỉ là hiệu điện thế của chúng (@der:sit-what-a-voltmeter-reads).
7. Một điện cực là nửa câu hỏi. Nửa kia, theo thoả thuận, là điện cực hydrogen (@def:sit-hydrogen-scale). Đổi mốc 0 thì mọi con số dời đi, còn mọi hiệu thì không.
8. Một điện cực so sánh giữ được thế điện cực của nó vì nó có những cái kho lớn và một phản ứng nhanh. Trong bộ ba điện cực, một cặp chở dòng điện và một cặp khác đi hỏi.
9. Nơi hai chỗ nước khác nhau gặp nhau, ion nhanh hơn chạy trước và làm ra một điện áp. Nó lên đến vài chục milivôn, và nó không giảm khi lớp ấy rộng ra.
10. Một cây cầu có nhiều potassium chloride làm điện áp này nhỏ đi. Nó không làm điện áp này bằng 0.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi$ | @eq:sit-sum | luôn đúng, vì chỉ là chia một tổng thành hai tên |
| $\tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}$ | @eq:sit-equal | khi nghỉ, cho một hạt đi qua được |
| độ thay đổi của một bậc $= \frac{RT}{zF}\ln\frac{c_\text{mới}}{c_\text{cũ}}$ | @eq:sit-change | một kim loại trong dung dịch loãng của ion của nó |
| $E = -(\tilde\mu_\mathrm{e}^\text{phải} - \tilde\mu_\mathrm{e}^\text{trái})/F$ | @eq:sit-meter | hai dây cùng một kim loại, cùng nhiệt độ |
| $E_\text{hydrogen} = E_\text{so sánh} + E_\text{của điện cực so sánh}$ | @eq:sit-ruler | cùng nhiệt độ, không kể các thế tiếp xúc lỏng |
| $E = E^\circ - \frac{RT}{F}\ln\frac{c(\ce{Cl-})}{c^\circ}$ | @eq:sit-chloride | silver chloride trong dung dịch chloride loãng |
| $\varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}$ | @eq:sit-junction | một muối có các ion một điện tích, không có dòng điện |
| $I = N E_1/(N r + R)$ | @eq:sit-pile | lời đoán thô cho một cái cột, với $r$ lấy từ một số đọc |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\varphi$ | điện thế trong, V | @sec:sit-flat-step |
| $\Delta\varphi$ | bậc điện thế ở một chỗ giáp ranh, V | @sec:sit-flat-step |
| $\mu_\mathrm{B}$ | phần hoá học, J/mol | @sec:sit-two-parts |
| $\tilde\mu_\mathrm{B}$ | thế điện hoá, J/mol | @sec:sit-two-parts |
| $E$ | sức điện động của pin, phải trừ trái, V | @sec:sit-voltmeter |
| $E^\circ$ | thế điện cực chuẩn so với hydrogen, V | @sec:sit-agreement |
| $t_+$, $t_-$ | số tải của hai ion trong một muối | @sec:sit-two-waters |
| $J_+$, $J_-$ | lượng chất đi qua một diện tích trong một thời gian, mol/(m² s) | @sec:sit-two-waters |
| $r$ | phần vôn một cặp lấy đi cho mỗi ampe, ôm | @lab:sit-stack-by-stack |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| $RT/F$ ở 25 °C | 25,7 mV |
| nồng độ gấp mười, một điện tích | 59,2 mV |
| nồng độ gấp mười, hai điện tích | 29,6 mV |
| điện tích cho một vôn trên một xentimét vuông | khoảng 20 µC |
| năng lượng của một mol hạt có một điện tích ở một vôn | 96,5 kJ |
| silver chloride so với hydrogen, chuẩn | 0,222 V |
| silver chloride trong potassium chloride bão hoà | 0,197 V |
| calomel trong potassium chloride bão hoà | 0,244 V |
| thế tiếp xúc lỏng của hydrochloric acid, 0,1 với 0,01 mol/L | 38 mV |
| cũng acid ấy với potassium chloride bão hoà | khoảng 4 đến 5 mV |

## Gập sách lại

1. Hãy vẽ cầu thang của một pin kẽm và đồng. Đánh dấu độ cao duy nhất mà đồng hồ cho biết.
2. Vì sao kẽm thôi không đi vào nước nữa sau vài nanôgam?
3. Hãy kể cho một người bạn trong ba câu xem "−0,76 V" bên cạnh chữ kẽm nghĩa là gì.
4. Điện cực so sánh trong phòng thí nghiệm bị hỏng, và có người đưa ra một dây đồng trong nước máy để làm mốc 0. Trong ba điều một mốc 0 tốt cần có, nó thiếu điều nào?
5. Hai chỗ nước chạm nhau, một chỗ có acid. Bạn nghĩ dấu cộng sẽ ở bên nào, và vì sao?
