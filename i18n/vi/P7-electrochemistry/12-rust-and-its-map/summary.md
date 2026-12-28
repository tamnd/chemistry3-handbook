---
title: Tóm tắt
source: content/P7-electrochemistry/12-rust-and-its-map/summary.md
source_hash: 7bc7c646
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kim loại đang gỉ có một điện áp và ít nhất hai dòng điện. Tấm bản đồ các năng lượng nói điều gì có thể xảy ra với nó, và giao điểm của hai đường nói việc ấy nhanh đến đâu. @fig:pou-summary-map có lối đi qua cả chương.

::: figure fig:pou-summary-map {fig=p7-12-summary-map width=1}
Hai câu hỏi về một miếng kim loại. Bản đồ trả lời câu bên trái, và các đường trả lời câu bên phải.
:::

1. Trên một kim loại trong nước, vài phản ứng dùng chung một điện thế. Nó dừng ở chỗ các dòng điện của chúng cộng lại bằng không (@def:pou-mixed-potential).
2. Ở điểm ấy sắt vẫn ra đi. Dòng điện của phần mất này không đi qua sợi dây nào, nhưng một cú đẩy nhỏ từ bên ngoài cho thấy được độ lớn của nó.
3. Giản đồ Pourbaix cho thấy ở mỗi pH và mỗi điện thế, dạng nào của kim loại bền (@def:pou-map).
4. Mỗi đường biên là một định luật Nernst. Cứ mỗi đơn vị pH nó giảm 59 mV nhân với số ion hydrogen chia cho số electron. Không có electron thì nó đứng thẳng.
5. Bản đồ chỉ đúng cho một lượng kim loại tan, và nó chỉ cho thấy những chất rắn mà người vẽ đã đưa vào.
6. Nước bền giữa hai đường cách nhau 1,23 V. Oxygen có thể tấn công một kim loại nằm dưới đường phía trên, và chính nước có thể tấn công kim loại nằm dưới đường phía dưới.
7. Sắt không có chỗ nào mà ở đó kim loại an toàn và nước bền. Đồng có một chỗ rộng.
8. Trong bản đồ không có thời gian. Một điểm ở vùng "tan" có thể hầu như không mất gì, và một điểm ở vùng của một chất rắn có thể mất nhiều.
9. Một micrôampe trên một xentimét vuông lấy đi chừng 12 µm sắt trong một năm. Dưới nước đứng yên, oxygen định nhịp, và loại thép không quan trọng.
10. Một lớp màng dày vài nanômét có thể hạ dòng điện xuống một trăm lần hoặc hơn. Chloride có thể mở nó ra ở từng chỗ một.
11. Nhiều oxygen hơn ăn mòn nhanh hơn một kim loại không có màng, và có thể nâng một kim loại khác vào lớp màng của nó.
12. Kẽm hoặc một dòng điện từ bên ngoài kéo điện thế xuống. Oxygen vẫn lấy dòng điện như trước, và kẻ khác trả tiền. Dần dần nước ở sát kim loại trở nên kiềm, và điều này cũng có ích.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $\lg\frac{j_\mathrm{corr}}{j^\ast} = \frac{A_2 - A_1}{b_1 + b_2}$ | @eq:pou-crossing | hai đường thẳng, diện tích của hai phản ứng bằng nhau |
| $j_\mathrm{corr} = j_\mathrm{lim}$ | @eq:pou-on-the-ceiling | bên nhận đã chạm trần, không có lớp màng |
| $j \approx j_\mathrm{corr}\frac{F}{RT}(E - E_\mathrm{corr})$ | @eq:pou-small-push | vài milivôn, cả hai độ dốc 118 mV |
| $E = E^\circ - \frac{RT\ln 10}{zF}\bigl(\lg Q + m\,\mathrm{pH}\bigr)$ | @eq:pou-border | đường biên lúc nghỉ, hoạt độ coi bằng nồng độ |
| $d = \frac{j_\mathrm{corr}Mt}{zF\rho}$ | @eq:pou-loss | kim loại mòn đều |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E_\mathrm{corr}$ | thế hỗn hợp của một kim loại đang bị ăn mòn, V | @sec:pou-no-meter |
| $j_\mathrm{corr}$ | mật độ dòng điện mà kim loại ra đi, A/m² hoặc µA/cm² | @sec:pou-where-lines-cross |
| $j_\mathrm{lim}$ | cái trần do nước đặt ra, A/m² hoặc µA/cm² | @sec:pou-where-lines-cross |
| $j^\ast$ | đơn vị 1 µA/cm² | @sec:pou-where-lines-cross |
| $A_1$, $b_1$ | điện thế ở $j^\ast$ và số vôn cho một lần nhân mười, V | @sec:pou-where-lines-cross |
| $m$, $z$ | số ion hydrogen và số electron của một đường biên | @sec:pou-leaning-line |
| $d$ | bề dày đã mất, m hoặc µm | @sec:pou-current-to-thickness |
| $M$, $\rho$ | khối lượng mol, khối lượng riêng của kim loại | @sec:pou-current-to-thickness |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| 1 µA/cm² trong một năm | 11,6 µm sắt, 15,0 µm kẽm |
| 1 mA trong một ngày | 25 mg sắt |
| đường biên giữa sắt và $\ce{Fe^2+}$ ở $10^{-6}$ mol/L | −0,586 V |
| hai đường của nước ở pH 7 | 0,815 V và −0,414 V |
| nước đứng yên dày 1 mm, hở ra không khí | 21,6 µA/cm², 0,25 mm sắt trong một năm |
| lớp màng chặn được sắt | vài nanômét |
| quy tắc cho thép dưới đất | −0,85 V so với đồng sulfat, −0,54 V so với SHE |

## Gập sách lại

1. Vì sao một kim loại có thể có điện áp đứng yên mà vẫn biến mất?
2. Hãy vẽ bản đồ của sắt theo trí nhớ. Những đường biên nào nằm ngang, đường nào đứng thẳng, những đường nào nghiêng nhiều nhất?
3. Một chiếc ống nằm trong vùng "tan" và mất 2 µm trong một năm. Sao lại thế được?
4. Có người chào bạn một thứ thép tốt hơn cho một chiếc ống trong nước mặn đứng yên. Bạn hỏi gì?
5. Hãy nói kẽm làm gì với sắt, với oxygen và với nước ở chiếc ống.
