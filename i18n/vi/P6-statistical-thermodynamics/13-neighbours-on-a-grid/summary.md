---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/summary.md
source_hash: 8ec5d3eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đọc @fig:nei-summary từ trái sang phải. Ở mỗi hình, hãy nói một đoạn bị lật tốn bao nhiêu, và nó có thể đến theo bao nhiêu cách.

::: figure fig:nei-summary {fig=p6-13-summary-neighbours width=1}
Một hàng đứt ở mọi nhiệt độ. Một tấm giữ được khi ở dưới một nhiệt độ. Láng giềng trung bình đặt nhiệt độ ấy cao quá. Một sợi mà lúc bắt đầu thì đắt sẽ thay đổi nhanh, nhưng không có góc nhọn.
:::

- *Một cái giá.* Hai láng giềng bằng nhau có $-\varepsilon_\mathrm{n}$, khác nhau có $+\varepsilon_\mathrm{n}$ (@def:nei-grid-energy). Mọi thứ khác là đếm.
- *Một hàng luôn đứt.* Một chỗ đứt tốn như nhau dù nằm ở đâu, và một hàng dài có vô số chỗ cho nó (@sec:nei-long-row).
- *Một lưới nhỏ.* Mười sáu ô có 65 536 cách. Một chương trình đếm chúng, và một con xúc xắc chơi chúng ở $kT = 2{,}232\,\varepsilon_\mathrm{n}$ (@ex:nei-one-die).
- *Một tấm có bước chuyển.* Càng nhiều ô, sự đồng màu càng mất đi dứt khoát. Với tấm vô tận, việc ấy xảy ra ở $2{,}269\,\varepsilon_\mathrm{n}/k$ (@law:nei-critical), vì hòn đảo càng lớn thì bờ càng dài (@sec:nei-island).
- *Không ai ra lệnh.* Từng ô theo cùng một quy tắc ở cả hai phía của bước chuyển. Thứ thay đổi là đám đông (@sec:nei-nobody).
- *Hai lời chú giải.* Sẫm và nhạt có thể là đầy và trống. Khi ấy sự đồng màu của tấm là hiệu giữa chất lỏng và hơi, và nó hết ở điểm tới hạn (@sec:nei-liquid-vapour).
- *Láng giềng trung bình* thì dễ tính và thường tốt. Với một hàng, nó sai ở điều chính, và ở gần bước chuyển, nó có số mũ sai: 1/2, trong khi carbon dioxide có khoảng 0,35 (@ex:nei-carbon-dioxide).
- *Một sợi.* Lúc bắt đầu thì đắt, bước sau thì rẻ: vì thế một xoắn ốc tan trong một khoảng hẹp, và sợi càng dài thì càng dứt khoát (@ex:nei-helix).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $Q = (2\cosh K)^N + (2\sinh K)^N$ | @eq:nei-ring | một vòng $N$ ô; chính xác |
| $\tanh K$ | @eq:nei-tanh | hai láng giềng trong một hàng dài; chính xác |
| $kT_\mathrm{c} = 2\varepsilon_\mathrm{n}/\ln(1+\sqrt2)$ | @eq:nei-critical | một tấm phẳng vô tận gồm các ô vuông; chính xác, trích từ tài liệu |
| $m = \tanh(4\varepsilon_\mathrm{n}m/(kT))$ | @eq:nei-mean-field | một ước đoán; bước chuyển nằm cao quá |
| $q = 1 + a\sum(n-j+1)\,s^{\,j}$ | @eq:nei-zipper | nhiều nhất một đoạn xoắn, tức là sợi ngắn hoặc $a$ nhỏ |

Những con số đáng thuộc lòng. Tấm có bước chuyển ở 2,27, láng giềng trung bình ở 4. Đường sôi của carbon dioxide kết thúc ở 31 °C.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\varepsilon_\mathrm{n}$ | cái giá của một cặp láng giềng, J | @def:nei-grid-energy |
| $K$ | cũng cái giá ấy tính bằng $kT$, không có đơn vị | @def:nei-grid-energy |
| $m$ | điểm trung bình, không có đơn vị | @ex:nei-sixteen |
| $T_\mathrm{c}$ | nhiệt độ của bước chuyển, K | @law:nei-critical |
| $\theta$ | tỉ lệ các chỗ đầy, không có đơn vị | @ex:nei-surface-of-four |
| $x$, $b$ | thừa số của một chỗ đầy, phần thưởng của một láng giềng đầy, không có đơn vị | @ex:nei-surface-of-four |
| $a$, $s$ | thừa số cho lúc bắt đầu một đoạn xoắn và cho mỗi mắt xích thêm, không có đơn vị | @law:nei-zipper |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao một hàng dài đứt ở mọi nhiệt độ trên không? (@sec:nei-long-row)
2. Một con xúc xắc thường có nhiệt độ bao nhiêu, và vì sao? (@sec:nei-die)
3. Một hòn đảo lớn hơn tốn bao nhiêu trong một hàng, và bao nhiêu trong một tấm? (@sec:nei-island)
4. Ở 31 °C, cái gì thay đổi trong một phân tử carbon dioxide? (@sec:nei-nobody)
5. Chúng ta đã bỏ đi điều gì khi lấy trung bình của mọi láng giềng? (@sec:nei-average-wrong)
6. Vì sao một sợi dài tan dứt khoát hơn một sợi ngắn? (@sec:nei-zipper)
