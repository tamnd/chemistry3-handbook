---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/06-layers-on-layers/summary.md
source_hash: 0e1209cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn bắt đầu với một thứ bột trắng và một câu hỏi về diện tích của nó. Cái thước là một phân tử, và phần khó là đếm một lớp không bao giờ đầy mà lại không có gì ở trên.

::: figure fig:bet-summary {fig=p8-06-summary-bet width=1}
Cả chương trong bốn bức tranh. Mỗi mũi tên là một quyết định mà ai đó phải đưa ra.
:::

- *Một chỗ gập không phải là một con số.* Gần áp suất hơi của nó, một chất khí ngồi trên chất rắn và ngồi trên chính nó. Đường cong uốn lại ở nơi lớp thứ nhất gần đầy, và ba người thấy ba nơi khác nhau (@sec:bet-knee).
- *Các tháp.* Một phân tử là chỗ ngồi cho phân tử kế tiếp. Tầng thứ nhất được chất rắn giữ, còn mọi tầng khác được giữ như trong chất lỏng. Vậy phần của mỗi tầng mang tầng kế tiếp chính là áp suất tương đối $x$ (@eq:bet-liquid-hold).
- *BET là Langmuir nhân với các tháp* (@der:bet-equation).
- *C* cho biết chất rắn giữ tốt gấp mấy lần một phân tử. Nó làm cho chỗ gập sắc, và nó không cho biết gì về diện tích (@sec:bet-what-c-tells).
- *Một đường thẳng cho hai con số.* Một chia cho tổng của độ dốc và tung độ gốc là lớp ấy (@der:bet-line).
- *Từ một lớp đến một diện tích.* Mỗi milimol nitơ phủ 97,6 m², nếu một phân tử có viên gạch 0,162 nm². Silica của chương này có 217 m² trong một gam (@ex:bet-silica).
- *Cửa sổ quyết định.* Một cửa sổ xấu cho một đường thẳng đẹp và một diện tích sai. Tích $n(1-x)$ phải tăng, và bên cạnh nó còn ba quy tắc nữa (@law:bet-window-rules).
- *Sáu mươi mốt phòng thí nghiệm* đã tính ra những kết quả từ 1757 đến 9341 m²/g từ một tệp (@sec:bet-one-case).
- *Trong một cái lỗ hẹp*, con số ấy là một chỗ chứa chứ không phải một cái nền (@def:bet-area).
- *Cái giá.* Một bức thành trần trả ít hơn khi nó khoác một lớp phủ. Với nitơ trên silica, tầng thứ nhất có lợi hơn chất lỏng khoảng 2 kJ/mol, và trong giá lạnh, chừng ấy cho một tỉ số hai mươi (@fig:bet-strong-floor).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $x = p/p_0$ | @def:bet-relative-pressure | luôn đúng. $p_0$ ứng với nhiệt độ của bể |
| $n/n_\mathrm{m} = \theta_1/(1-x)$ | @eq:bet-floors | các tầng sau giống chất lỏng, và phía trên còn chỗ |
| $n = n_\mathrm{m}Cx/[(1-x)(1-x+Cx)]$ | @eq:bet-equation | như trên, thêm nữa các chỗ đều như nhau và láng giềng không cảm thấy nhau |
| $x_\mathrm{m} = 1/(1+\sqrt{C})$ | @eq:bet-knee | như trên |
| $n_\mathrm{m} = 1/(\text{độ dốc}+\text{tung độ gốc})$ | @eq:bet-two-numbers | các điểm giữ bốn quy tắc |
| $A_\mathrm{s} = n_\mathrm{m}N_\mathrm{A}a$ | @eq:bet-area | các thành thoáng. Trong lỗ hẹp, đó là số đo của chỗ chứa |

## Điều gì hỏng, và cái gì giúp được

| Chỗ trượt | Cái gì giúp được |
| ------------------------------ | -------------------------------------------- |
| Lấy 0,05 đến 0,30 cho mọi chất rắn | Tính $n(1-x)$ trước, và dừng ở đỉnh của nó |
| In ra một diện tích kèm một $C$ âm | Nhìn dấu của tung độ gốc |
| Tin $C$ đến ba chữ số | Nó treo vào một tung độ gốc nhỏ. Hai chữ số là đủ |
| Quên $10^{-18}$ hoặc chữ "mili" | Dùng 97,6 m² cho mỗi milimol |
| So sánh diện tích của hai bài báo | So sánh chất khí, viên gạch và cửa sổ trước |
| Nói rằng đạt đến $n_\mathrm{m}$ khi mỗi chỗ có một phân tử | Ở lượng ấy, phần $x_\mathrm{m}$ của số chỗ còn trống |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $x$, $p_0$ | áp suất tương đối, áp suất hơi của chất lỏng | @sec:bet-cold-tube |
| $n$, $n_\mathrm{m}$ | lượng giữ được, và dung lượng đơn lớp, mmol/g | @def:bet-monolayer-capacity |
| $s_0$, $s_1$, $s_2$ | phần chỗ có 0, 1, 2 phân tử | @sec:bet-seat-too |
| $\theta_1$ | phần chỗ có ít nhất một phân tử | @sec:bet-sum-of-the-row |
| $C$ | chất rắn giữ tốt gấp mấy lần một phân tử, một số thuần | @sec:bet-two-holds |
| $q_1$, $q_\mathrm{L}$ | nhiệt của lớp thứ nhất, và của chất lỏng, kJ/mol | @sec:bet-what-c-tells |
| $y$ | $x/[n(1-x)]$, g/mmol | @sec:bet-make-it-straight |
| $a$ | viên gạch của một phân tử, nm² | @sec:bet-one-tile |
| $A_\mathrm{s}$ | diện tích của một gam, m²/g | @thm:bet-area |

## Sáu câu hỏi cho ngày mai

Hãy trả lời khi đã gập sách, sau đây một ngày. Câu nào không nhớ ra thì đến mục ghi trong ngoặc.

1. Vì sao đường cong của nitơ ở 77 K không kết thúc ở một lớp? (@sec:bet-up-and-on)
2. BET đã gạch bỏ câu nào của Langmuir, và họ giả thiết điều gì thay vào đó? (@sec:bet-two-holds)
3. Làm sao lấy $n_\mathrm{m}$ từ một đường thẳng, và con số nào trong hai con số bị lung lay? (@sec:bet-make-it-straight)
4. Vì sao $n(1-x)$ phải tăng? (@sec:bet-the-sentence)
5. Làm sao 61 phòng thí nghiệm lại được những diện tích khác nhau từ một tệp? (@sec:bet-one-case)
6. Diện tích BET của một chất rắn có những lỗ 0,5 nm cho bạn biết điều gì, và không cho biết điều gì? (@sec:bet-hole-for-two)
