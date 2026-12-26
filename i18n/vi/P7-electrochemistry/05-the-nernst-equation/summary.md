---
title: Tóm tắt
source: content/P7-electrochemistry/05-the-nernst-equation/summary.md
source_hash: 2c35ee5d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một điện cực đang nghỉ có cái thế mà ở đó dòng qua lại của một loại hạt bằng nhau theo cả hai chiều. Điều này cho một dòng công thức, và nhờ nó, một trang 88 điện áp thu lại còn một hàng. @fig:nst-summary-map vẽ con đường đi qua chương.

::: figure fig:nst-summary-map {fig=p7-05-summary-map width=1}
Một ranh giới, một dòng, và năm điều mà chương này rút ra từ đó. Các khung viền đậm là những số mà đồng hồ cho.
:::

1. Khi nghỉ, hạt đi qua ranh giới có cùng thế điện hoá ở hai phía. Từ đó có định luật Nernst cho một điện cực (@law:nst-one-electrode).
2. Một hệ số mười của hoạt độ tốn 5,7 kJ/mol ở 25 °C. Với một điện tích, đó là 59,2 mV, với hai điện tích là 29,6 mV.
3. Hệ số ấy là nhiệt, đếm bằng vôn. Nó tăng theo nhiệt độ tuyệt đối, từ 54 mV ở 0 °C đến 72 mV ở 90 °C.
4. Trong cái pin có một acid, hai điện cực cùng đẩy về một phía. Vì thế hệ số được tính hai lần, và chỉ tích của hai hoạt độ xuất hiện.
5. Không có đám mây thì điện áp sai vài milivôn, ngay ở 0,001 mol/kg. Với đám mây có cỡ ion 0,50 nm thì nó đúng đến một milivôn cho tới 0,1 mol/kg.
6. Một hàng điện áp, định luật và ba điều về nước cho ra 76 trong 77 điện áp còn lại, đúng đến 1 mV.
7. Thế điện cực chuẩn là phần còn lại ở nồng độ 0, khi bạn đã lấy ra những gì một thuyết biết (@def:nst-extrapolation-function).
8. Thế của silver chloride là 0,2223 V, và chữ số cuối còn không chắc 2 đơn vị.
9. Một muối trên kim loại, hay một bạn cặp trong nước, hạ thế của kim loại xuống 59 mV cho mỗi luỹ thừa của mười mà nó lấy đi của ion tự do.
10. Thứ tự của hai cặp có thể đổi theo hoạt độ khi các thế chuẩn của chúng gần nhau.
11. Thế điều kiện chứa các đám mây của một dung dịch. Thế chuẩn không chứa đám mây nào.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $E = E^\circ + \frac{RT}{zF}\ln a$ | @eq:nst-metal | kim loại trong ion của chính nó, đang nghỉ |
| $E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}$ | @eq:nst-one-electrode | một nửa phản ứng, nhanh cả hai chiều, đang nghỉ |
| $E = E^\circ - \frac{2RT}{F}\ln\bigl(\gamma_\pm\frac{m}{m^\circ}\bigr)$ | @eq:nst-common-cell | hydrogen và silver chloride trong cùng một acid |
| $\ln\gamma_\pm = \frac{F(E^\circ - E)}{2RT} - \ln\frac{m}{m^\circ}$ | @eq:nst-gamma-back | cũng cái pin ấy |
| $E^\circ(\ce{AgX}) = E^\circ(\ce{Ag+}) + \frac{RT}{F}\ln K_\mathrm{sp}$ | @eq:nst-coated-metal | lớp phủ và nước đã cân bằng, đang nghỉ |
| $E^{\circ\prime} = E^\circ + \frac{RT}{zF}\ln\frac{\gamma_\text{ox}}{\gamma_\text{red}}$ | @eq:nst-formal | không có gì gắn vào các ion |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E$ | thế của một điện cực, hoặc điện áp của một cái pin, phải trừ trái, V | @sec:nst-one-step |
| $E^\circ$ | cũng đại lượng ấy khi mọi hoạt độ bằng một, V | @sec:nst-one-step |
| $E'$ | phần còn lại của điện áp sau khi bỏ phần của lượng và của đám mây, V | @sec:nst-line-to-zero |
| $E^{\circ\prime}$ | thế điều kiện, V | @sec:nst-standard-or-formal |
| $z$ | số electron trong nửa phản ứng | @sec:nst-not-only-metals |
| $m$, $m^\circ$ | nồng độ molan, và đơn vị 1 mol/kg của nó | @sec:nst-two-borders |
| $\gamma_\pm$ | hệ số hoạt độ trung bình | @sec:nst-two-borders |
| $A$, $B$, $a$ | hai hằng số của đám mây và cỡ của ion, nm | @sec:nst-write-it-down |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| $RT/F$ ở 25 °C | 25,7 mV |
| hệ số mười cho một electron ở 0, 25, 37 và 90 °C | 54,2; 59,2; 61,5 và 72,1 mV |
| 1 mV với một electron | 4 phần trăm hoạt độ |
| silver chloride ở 25 °C | 0,2223 V |
| bạc trong ion của nó | 0,799 V |
| chỗ hết đúng đến 1 mV: không đám mây, định luật giới hạn, cỡ ion 0,50 nm | dưới 0,001; 0,01 và 0,1 mol/kg |

## Gập sách lại

1. Suy ra định luật Nernst cho một kim loại từ một ranh giới, không dùng cụm từ "năng lượng Gibbs của phản ứng".
2. Có người tìm được một đường thẳng với 30 mV cho mỗi hệ số mười. Bây giờ bạn biết điều gì, và chưa biết điều gì?
3. Hãy dự đoán điện áp của một cái pin có một acid. Bạn cần ba số đầu vào nào, và số nào gây sai nhiều nhất?
4. Làm sao tìm được điện áp ở hoạt độ bằng một, khi không chai nào có nó?
5. Hãy nói trong một câu vì sao silver iodide làm cho bạc trông như một kim loại thường.
