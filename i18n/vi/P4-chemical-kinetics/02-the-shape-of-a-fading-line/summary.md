---
title: Tóm tắt
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/summary.md
source_hash: 069794b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn đường cong có cùng chỗ bắt đầu và cùng chu kì bán huỷ, và một định luật chứa tất cả. @fig:fad-summary-orders đặt các bậc cạnh nhau.

::: figure fig:fad-summary-orders {fig=p4-02-summary-orders width=1}
Năm bậc, mỗi bậc với đường cong của nó, cách nhìn làm nó thẳng, các chu kì bán huỷ và chỗ kết thúc.
:::

- *Bậc không* là một chiếc phà đầy khách. Nó phải gãy khi các chỗ trống dần, và bậc ở mỗi lúc là tỉ lệ các chỗ trống (@der:fad-empty-places).
- *Một định luật.* Luỹ thừa $1 - n$ của nồng độ chạy trên một đường thẳng (@law:fad-any-order). Bậc một là nơi luỹ thừa biến thành logarit.
- *Chỗ kết thúc.* Một bậc dưới một thì đi đến chỗ hết sạch, còn một bậc bằng một hay lớn hơn thì không bao giờ.
- *Hai nửa.* Chu kì bán huỷ thứ hai chia cho chu kì thứ nhất cho biết bậc. Mỗi phần trăm sai số của thời gian làm bậc sai 0,02 (@law:fad-half-lives).
- *Lượng dư.* Nó làm cho một chất đứng yên. Hằng số mà bạn đọc được quá nhỏ $1/(2m)$, và một lần chạy không nói gì về chất dư (@def:fad-isolation).
- *Hai chất tham gia.* Hiệu của chúng giữ nguyên, và logarit của tỉ số chạy trên một đường thẳng (@der:fad-two-partners). Quy tắc hai nửa không công bằng ở đây.
- *Đi xa đến đâu.* Với các điểm nhảy 1 phần trăm, một lần chạy đến 30 phần trăm không phân biệt được bậc một với bậc hai. Hai chu kì bán huỷ là một thói quen tốt.
- *Các bài thực hành.* Một cái chai có bậc gần một phần hai, và lớp da của tia nước làm nó dời đi (@lab:fad-emptying-bottle). Ba điểm không chọn được giữa một luỹ thừa và một đường thẳng, và một dung dịch loãng sẽ là câu hỏi tiếp theo tốt hơn (@lab:fad-three-points).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $(c_0 - c) + K_\mathrm{M}\ln\frac{c_0}{c} = r_\mathrm{max}t$ | @eq:fad-busy-time | các chỗ đều giống nhau, một loại khách |
| $c^{1-n} = c_0^{1-n} + (n-1)kt$ | @eq:fad-any-order | một chất mất dần, $n \ne 1$, một A trong phương trình |
| $t_\mathrm{end} = \frac{c_0^{1-n}}{(1-n)k}$ | @eq:fad-end | $n < 1$, và định luật đúng đến tận lúc cuối |
| $n = 1 + \log_2\frac{t_\mathrm{second}}{t_\mathrm{first}}$ | @eq:fad-order-from-halves | một chất mất dần, tín hiệu kết thúc ở 0 |
| $k' = k[\ce{B}]_0^{\,m}$ | @eq:fad-k-prime | B dư nhiều |
| $\frac{k'_\mathrm{read}}{k[\ce{B}]_0} \approx 1 - \frac{1}{2m}$ | @eq:fad-excess-error | bậc một theo mỗi chất, một đổi một, theo dõi phần lớn A |
| $\ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + kDt$ | @eq:fad-two-partners | bậc một theo mỗi chất, một đổi một, $D \ne 0$ |

Tất cả đều là toán học. Chúng đúng khi phương trình tốc độ đứng trước chúng đúng. Nó có đúng hay không thì chỉ cái bình mới nói được.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $n$, $m$ | bậc theo chất mất dần, và theo chất kia | @sec:one-law-for-every-order, @sec:one-partner-in-excess |
| $k$ | hằng số tốc độ, $(\mathrm{mol/L})^{1-n}/\mathrm{s}$ | @sec:fad-unit-of-k |
| $k'$ | hằng số của một lần chạy có chất dư, 1/s | @sec:one-partner-in-excess |
| $r_\mathrm{max}$, $K_\mathrm{M}$ | tốc độ lớn nhất, và nồng độ ứng với một nửa của nó | @sec:when-less-does-not-matter |
| $t_\mathrm{end}$ | thời điểm không còn gì, s | @sec:fad-some-curves-end |
| $D$ | hiệu của hai chất tham gia, mol/L | @sec:two-partners-that-both-matter |
| $h$, $a$, $A$, $f$ | độ cao của nước, diện tích lỗ, diện tích chai, phần của lỗ được tính | @sec:fad-bottle |

Chữ $m$ có một việc thứ hai trong @eq:fad-excess-error. Ở đó nó là số B cho mỗi A lúc đầu.

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao một đường thẳng bậc không phải uốn trước khi về 0? (@sec:when-less-does-not-matter)
2. Với bậc $n$, luỹ thừa nào của $c$ chạy trên một đường thẳng, và điều gì xảy ra ở $n = 1$? (@sec:one-law-for-every-order)
3. Hai chu kì bán huỷ là 10 và 14 phút. Bậc là bao nhiêu, và bạn chắc đến đâu? (@sec:fad-half-lives)
4. Khi có chất dư nhiều, một đường thẳng của logarit nói gì, và không nói gì? (@sec:one-partner-in-excess)
5. Hai chất tham gia, không chất nào dư nhiều: điều gì giữ nguyên trong suốt lần chạy? (@sec:two-partners-that-both-matter)
6. Ba điểm khớp với hai định luật. Bạn chọn điểm thứ tư như thế nào? (@sec:three-points)
