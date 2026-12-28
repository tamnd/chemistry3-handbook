---
title: Tóm tắt
source: content/Q1-quantum-chemistry/14-what-is-missing/summary.md
source_hash: 15780ccb
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:mis-summary-missing có cả chương trong một hình: định thức tốt nhất, phần còn thiếu, hai kiểu của nó, và ba tập sách đi tiếp từ đây. Hãy kể lại cho một người khác.

::: figure fig:mis-summary-missing {fig=q1-14-summary-missing width=1}
Từ một định thức đến năng lượng chính xác: còn thiếu gì, nó có hai kiểu nào, và ai chữa được nó.
:::

- *Một phiên toà công bằng.* Một định thức cho độ dài ngắn hơn thật vài phần trăm và liên kết yếu hơn thật 1 đến 5 eV. Nó không giữ được $\ce{F2}$ lại (@ex:mis-four-bonds).
- *Phần còn thiếu có tên.* Năng lượng tương quan là năng lượng chính xác không có thuyết tương đối, trừ giới hạn của một định thức (@def:mis-correlation-energy). Nó chừng 1 đến 2 eV cho mỗi cặp electron (@sec:mis-count-pairs).
- *Nhỏ mà lớn.* Ở $\ce{N2}$, nó là nửa phần trăm của năng lượng toàn phần, và lớn hơn cả liên kết (@sec:mis-one-percent).
- *Nó triệt tiêu, hoặc không.* Khi mọi cặp còn nguyên, phần lớn của nó rơi ra khỏi một hiệu số. Khi một cặp bị tách, nó ở lại (@sec:mis-does-not-cancel).
- *Hai kiểu.* Các electron né nhau cần nhiều thay đổi nhỏ. Các electron phải quyết định cần một cấu hình lớn thứ hai (@def:mis-static-and-dynamic).
- *Hai nhân hai.* Tích phân trao đổi ghép hai cấu hình của $\ce{H2}$. Nhờ nó, phân tử tách ra thành hai nguyên tử, đúng như phải thế (@prop:mis-two-by-two, @ex:mis-h2-far-apart).
- *Tất cả thì quá nhiều.* Trong một bộ nhỏ, thêm một phân tử nước thì số định thức được nhân với $10^{10}$, và phần lớn trong số đó thì tí hon (@prop:mis-growth, @sec:mis-most-are-tiny).
- *Orbital là một viên gạch.* Ta có thể xoay các orbital đã đầy vào nhau mà không có gì đo được thay đổi (@der:mis-turn).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $E_\mathrm{corr} = E_\mathrm{exact} - E_\mathrm{HF}$ | @eq:mis-correlation-energy | cả hai năng lượng không có thuyết tương đối, và bộ hàm lớn đến mức không còn ảnh hưởng gì |
| 1 đến 2 eV cho mỗi cặp | @sec:mis-count-pairs | nguyên tử nhẹ và phân tử nhỏ ở gần độ dài của chúng; chỉ là một ước lượng |
| $E = \frac{E_1 + E_2}{2} - \sqrt{\bigl(\frac{E_2 - E_1}{2}\bigr)^2 + K_{12}^2}$ | @eq:mis-two-by-two | một cặp, hai orbital mà sự đối xứng giữ riêng ra |
| $D = \binom{M}{N/2}^2$ | @eq:mis-growth | $N$ electron, một nửa lên và một nửa xuống, trong $M$ orbital; chưa dùng sự đối xứng |

Có ba con số đáng thuộc lòng: helium thiếu 1,1 eV, liên kết của $\ce{N2}$ là một phần ba phần trăm năng lượng của nó, và hai phân tử nước trong một bộ nhỏ có $4 \times 10^{19}$ định thức.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E_\mathrm{HF}$ | năng lượng thấp nhất của một định thức với bất kì bộ hàm nào, $E_\mathrm{h}$ | @def:mis-correlation-energy |
| $E_\mathrm{exact}$ | năng lượng chính xác không có thuyết tương đối, $E_\mathrm{h}$ | @def:mis-correlation-energy |
| $E_\mathrm{corr}$ | năng lượng tương quan, không bao giờ dương, $E_\mathrm{h}$ hoặc eV | @eq:mis-correlation-energy |
| $E_1$, $E_2$ | năng lượng của một cặp trong $\psi_1$, của một cặp trong $\psi_2$, $E_\mathrm{h}$ | @prop:mis-two-by-two |
| $K_{12}$ | tích phân trao đổi của hai orbital, $E_\mathrm{h}$ | @eq:mis-k12 |
| $N$, $M$ | số electron, số orbital | @eq:mis-growth |
| $D$ | số định thức | @eq:mis-growth |

## Con đường đi qua tập sách này

Bạn đã bắt đầu với một electron trên một đường thẳng. @fig:mis-map-of-the-volume có cả con đường.

::: figure fig:mis-map-of-the-volume {fig=q1-14-map-of-the-volume width=1}
Mười bốn chương của tập sách này, từ một electron trong cái hộp đến câu hỏi của chương này.
:::

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau hôm nay một ngày. Nếu có câu nào bạn không nhớ ra, hãy trở lại mục ghi trong ngoặc.

1. Vì sao một định thức có thể đúng về độ dài của một liên kết mà sai về độ mạnh của nó? (@sec:mis-how-long)
2. Trong năng lượng tương quan, cái gì trừ cái gì, và vì sao nó không thể dương? (@sec:mis-definition)
3. Trong hình về một phần trăm, hai điều nào của $\ce{N2}$ đứng cạnh nhau? (@sec:mis-one-percent)
4. Nhìn vào một đường cong, làm sao bạn thấy các electron né nhau hay phải quyết định? (@sec:mis-which-kind)
5. Tích phân nào ghép hai cấu hình của $\ce{H2}$, và vì sao động năng không làm được việc ấy? (@sec:mis-two-by-two)
6. Vì sao bạn được phép xoay σ và π của ethene thành hai orbital cong? (@sec:mis-same-density)
