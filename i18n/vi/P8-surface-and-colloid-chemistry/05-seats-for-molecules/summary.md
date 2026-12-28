---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/summary.md
source_hash: 43e36ff8
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với một chất khí biến mất trong bóng đèn mà không hề ra khỏi đó. Bây giờ bạn biết nó ở đâu. Nó ngồi trên những chỗ ngồi, và sự biến mất dừng lại khi gần như mọi chỗ đều có khách.

::: figure fig:sts-summary {fig=p8-05-summary-seats width=1}
Cả chương trong năm bức hình: đáp xuống và rời đi, đầy một nửa, nhiệt, tranh chỗ, và xem lại phần còn dư.
:::

- *Trên, chứ không phải trong.* Hấp phụ là ở trên bề mặt, hấp thụ là ở trong thể tích (@def:sts-adsorption).
- *Một nơi đông đúc.* Trong không khí, một chỗ ngồi bị đập vài trăm triệu lần mỗi giây (@ex:sts-hits). Một phân tử ngồi lại bao lâu là tuỳ ở sự giữ, từ vài picô giây đến nhiều năm (@def:sts-stay-time).
- *Định luật.* Số chỗ có khách trên mỗi chỗ trống: tỉ số ấy là $Kp$ (@law:sts-langmuir). Ở $p = 1/K$, bề mặt đầy một nửa. Ở áp suất gấp đôi, hai phần ba số chỗ có khách (@thm:sts-half-full).
- *Chỉ cần đếm.* Định luật cũng hiện ra khi không dùng tốc độ nào. Điều nó cần là những chỗ ngồi như nhau, mỗi chỗ một khách, và các khách không ảnh hưởng đến nhau (@sec:sts-count).
- *Một đường thẳng có thể nói dối.* Butane trên than cho những đường thẳng với $R^2 = 0{,}97$, và một số chỗ ngồi tụt từ 17 xuống 10 khi ấm hơn. Hãy nhìn phần còn dư (@sec:sts-three-witnesses).
- *Nhiệt mà không cần phép khớp.* Cùng một lượng giữ được ở vài nhiệt độ cho ta $q_\mathrm{st}$. Với butane trên than này, nó là 31,7 kJ/mol và giảm đến 28 khi than đầy lên. Chất lỏng cho 22,4 (@der:sts-isosteric).
- *Luôn ấm lên.* Một chất khí ngồi xuống thì mất tự do, nên nó phải toả nhiệt (@sec:sts-always-warm).
- *Hai khách tranh một chỗ.* $Kp$ quyết định, không phải $K$ (@der:sts-two-gases).
- *Những chỗ ngồi khác nhau* cho một đoạn đầu dốc rồi một đoạn leo dài. Một luỹ thừa mô tả điều này khá tốt, nhưng đó là một phép khớp, không phải định luật (@def:sts-freundlich).
- *Cái giá.* Mặt ngoài để trống của một chất rắn tốn năng lượng. Một mol butane trả lại nhiều hơn 9 kJ so với khi nó ngồi lên chính chất lỏng của nó (@ex:sts-heat).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\tau = \tau_0\,\mathrm{e}^{q/(RT)}$ | @def:sts-stay-time | rào cản duy nhất là chính sự giữ. Nó cho cỡ của một thời gian |
| $\theta = Kp/(1+Kp)$ | @law:sts-langmuir | các chỗ như nhau, mỗi chỗ một khách, láng giềng không ảnh hưởng đến nhau, và có cân bằng |
| $p/n = 1/(n_\mathrm{m}K) + p/n_\mathrm{m}$ | @der:sts-line | như trên |
| $\mathrm{d}\ln p/\mathrm{d}(1/T) = -q_\mathrm{st}/R$ khi giữ nguyên $n$ | @der:sts-isosteric | khí và lớp ở cân bằng, và khí gần như lí tưởng |
| $\theta_\mathrm{A} = K_\mathrm{A}p_\mathrm{A}/(1 + K_\mathrm{A}p_\mathrm{A} + K_\mathrm{B}p_\mathrm{B})$ | @der:sts-two-gases | các giả thiết của Langmuir, và hai khí cùng muốn những chỗ ấy |
| $n = k_\mathrm{F}\,p^{b}$ | @def:sts-freundlich | chỉ trong khoảng của các điểm đo |

## Điều gì hỏng, và cái gì giúp được

| Chỗ trượt | Cái gì giúp được |
| ------------------------------ | -------------------------------------------- |
| Tăng gấp đôi áp suất rồi nhân đôi $\theta$ | Nhân đôi $\theta/(1-\theta)$ |
| In $n_\mathrm{m}$ từ bất kì đường thẳng nào | In khoảng áp suất, và nhìn phần dư |
| Dùng một phép khớp ngoài khoảng của nó | Viết khoảng ấy ngay sau công thức |
| Lấy độ dốc của $\ln p$ theo $1/T$ khi giữ nguyên *áp suất* | Phải giữ nguyên *lượng giữ được* |
| So $K$ theo 1/bar với $K$ theo 1/Pa | So $1/K$, vì đó là một áp suất |
| Nói rằng khí có $K$ lớn hơn thì thắng | So $Kp$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta$, $\theta_0$ | phần chỗ có khách, phần chỗ trống | @sec:sts-cover, @sec:sts-one-line-more |
| $s$ | phần bám lại: số cú đập ở lại trên tổng số cú đập | @sec:sts-knock |
| $q$ | sự giữ, kJ/mol | @sec:sts-hold |
| $\tau$, $\tau_0$ | thời gian ngồi lại, thời gian của một lần rung, s | @sec:sts-stay |
| $k_\mathrm{on}$, $k_\mathrm{off}$ | hằng số tốc độ của sự đáp xuống, 1/(bar s), và của sự rời đi, 1/s | @sec:sts-two-rates |
| $K$ | hằng số Langmuir, 1/bar | @sec:sts-two-rates |
| $n$, $n_\mathrm{m}$ | lượng giữ được, và lượng giữ được khi mọi chỗ có khách, mmol/g | @sec:sts-butane |
| $q_\mathrm{st}$ | nhiệt hấp phụ đẳng lượng, in thành số dương, kJ/mol | @sec:sts-same-amount |
| $k_\mathrm{F}$, $b$ | các hằng số Freundlich, mmol/g và một số không có đơn vị | @sec:sts-power |

## Sáu câu hỏi cho ngày mai

Hãy gập sách lại và trả lời sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao chất khí trong bóng đèn thôi biến mất? (@sec:sts-cover)
2. Một bề mặt đầy một nửa ở 1 bar. Ở 2 bar nó đầy đến mức nào, và vì sao không hơn? (@sec:sts-half)
3. Bốn câu nào nằm trong định luật Langmuir? (@sec:sts-four)
4. Vì sao một đường thẳng với $R^2 = 0{,}97$ có thể sai, và làm sao bạn nhận ra? (@sec:sts-three-witnesses)
5. Để có nhiệt của một chỗ ngồi ở một lượng giữ được, bạn cần ít nhất bốn con số nào? (@sec:sts-same-amount)
6. Một chất khí bị giữ yếu có áp suất cao, một chất khí bị giữ mạnh có áp suất thấp. Ai thắng? (@sec:sts-one-line-more)
