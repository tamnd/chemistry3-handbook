---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/summary.md
source_hash: 7dae0edf
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:bol-summary gói cả chương vào một hình. Hãy kể lại cho ai đó bằng ba câu: phân tử lấy gì, kho mất gì, và vì sao lần nào cũng là cùng một tỉ lệ.

::: figure fig:bol-summary {fig=p6-02-summary-one-step-one-share width=1}
Một bậc, một tỉ lệ, một nhiệt độ. Phân tử leo lên, và cứ mỗi đơn vị năng lượng thì kho giữ lại cùng một phần số cách của mình.
:::

- *Công bằng với các cách.* Một luật chơi mù làm cho mọi cách xuất hiện thường xuyên như nhau. Trong phần lớn các cách, năng lượng được chia không đều (@sec:bol-doors).
- *Kho quyết định.* Phân tử hay ở thấp vì khi ấy kho có nhiều cách hơn (@law:bol-store).
- *Mỗi đơn vị một tỉ lệ.* Một cái kho lớn giữ lại cùng một phần số cách cho mỗi đơn vị năng lượng, dù các bậc của phân tử ra sao (@sec:bol-one-unit).
- *Nhiệt độ.* Nhiệt độ cho biết phần ấy lớn bao nhiêu. Kho nóng mất ít, kho lạnh mất nhiều (@def:bol-temperature).
- *Hai con đường.* Phân bố có nhiều cách nhất cũng có đúng thừa số ấy (@der:bol-two-moves, @der:bol-one-lift).
- *Một nhiệt kế.* Hai con số và một khoảng cách cho một nhiệt độ, và con số thứ ba kiểm tra nó (@eq:bol-read-t).
- *Giới hạn.* Một cái kho lớn, một mẫu đã yên, một năng lượng thuộc về chính vật bạn đang hỏi, và ít phân tử so với số trạng thái (@fig:bol-when-may-i).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $p_i \propto W_\text{kho}(E-\varepsilon_i)$ | @law:bol-store | luôn đúng, cho một trạng thái của một vật trong một toàn bộ cô lập |
| $\frac{1}{kT} = \frac{\partial\ln W}{\partial U}$ | @eq:bol-temperature | thể tích cố định, vật lớn |
| $p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:bol-factor | kho lớn đã yên, từng trạng thái đơn |
| $\frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}$ | @eq:bol-ratio | như trên; đếm từng trạng thái của một mức |
| $n_1^2 = n_0n_2$ | @eq:bol-two-moves | cái đỉnh cho ba mức cách đều, nhiều phân tử |
| $T = \frac{\varepsilon_j-\varepsilon_i}{k\ln(n_i/n_j)}$ | @eq:bol-read-t | mẫu có nhiệt độ |

Những con số đáng thuộc lòng. Ở khoảng cách $kT$ còn lại 37 %, ở 0,7 $kT$ còn một nửa, và ở 4,6 $kT$ còn một phần trăm. Ở 25 °C, $RT$ là 2,48 kJ/mol.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\varepsilon$, $\varepsilon_i$ | năng lượng của một trạng thái của một phân tử, J | @law:bol-store |
| $p_i$ | tỉ lệ của trạng thái $i$, xác suất tìm thấy một phân tử ở đó | @law:bol-store |
| $n_i$ | số phân tử ở trạng thái $i$ | @eq:bol-ratio |
| $W$, $W_\text{kho}$ | số cách của một đám đông, của kho | @law:bol-store |
| $E$, $U$ | năng lượng của toàn bộ; nội năng, J | @eq:bol-temperature |
| $x$ | phần còn lại sau một đơn vị năng lượng | @sec:bol-one-unit |
| $k$, $R$ | hằng số Boltzmann, J/K; hằng số khí, J/(K mol) | @eq:bol-factor |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Trò chơi công bằng. Vì sao vài người chơi không có gì? (@sec:bol-three-players)
2. Một phân tử có các mức 0, 1 và 3. Hai bậc ấy có điều gì giống nhau? (@sec:bol-one-unit)
3. Khi một phân tử đi lên thì ai mất số cách, và mất bao nhiêu? (@sec:bol-store-of-five)
4. Hai vật có cùng nhiệt độ mà năng lượng khác nhau. Cái gì bằng nhau? (@sec:bol-temperature)
5. Làm sao bạn kiểm tra một phân bố có phải là phân bố có nhiều cách nhất không? (@sec:bol-two-moves)
6. Hai mức cho 344 K. Bạn cần gì trước khi tin con số ấy? (@sec:bol-not-at-rest)
