---
title: Tóm tắt
source: content/P4-chemical-kinetics/11-helpers/summary.md
source_hash: 5a866ebe
translator: agent:vi-2026-12
reviewed_by: ""
---

Một acid, một ion, một cái túi và một sợi dây nóng. Trong mỗi thứ có một cái gì đó đi vòng quanh, và bạn hỏi trong vòng của mình nó chờ ở đâu. @fig:hel-summary có cả chương trên một trang.

::: figure fig:hel-summary {fig=p4-11-summary-helpers width=1}
Ba bức hình để giữ lại. Các lối thì cộng tốc độ của chúng. Những lần chờ trong một vòng tròn thì cộng thời gian của chúng. Các chỗ đầy lên, và khi đó nhiều hơn không đem lại gì nữa.
:::

- *Một lối khác.* Chất giúp việc mở ra lối thứ hai, và lối cũ vẫn còn. Các tốc độ cộng lại (@law:hel-ways-add), và đường thẳng của $k'$ theo chất giúp việc bắt đầu ở lối cũ.
- *Cùng một điểm cuối.* Chiều thuận và chiều nghịch nhanh lên cùng một số lần. Không chất giúp việc nào dời được cân bằng (@law:hel-same-equilibrium).
- *pH.* Nước có ba lối: tự nó, nhờ $\ce{H+}$ và nhờ $\ce{OH-}$. Đường cong là một thung lũng có cái sàn, và mỗi cánh thuộc về một chất giúp việc (@law:hel-ph-law).
- *Một vòng tròn.* Thời gian của một vòng là tổng những lần chờ của nó (@eq:hel-turn). Bậc theo một chất phản ứng là phần thời gian mà chất giúp việc chờ chất ấy. Vòng tròn phải khép kín, cả về electron lẫn về kim loại.
- *Một enzyme.* Bản cân đối của cặp cho định luật của Briggs và Haldane. Định luật ấy hợp lí khi có ít enzyme, sau khoảnh khắc đầu, và ở lúc đầu (@law:hel-briggs-haldane).
- *Hai con số.* Hãy khớp đường cong, và dành $1/r$ theo $1/[\mathrm{S}]$ cho những hình vẽ. Đường cong không cho biết câu chuyện nào về các giai đoạn là đúng.
- *Một bề mặt.* Vẫn định luật ấy, với chỗ thay cho túi. Bậc giảm từ một xuống 0 khi các chỗ đầy lên (@law:hel-filled-surface).
- *Hai người khách.* Khi chúng cần hai chỗ, quá nhiều chất này thì chắn mất chất kia, và đường cong có một đỉnh (@law:hel-two-on-one). Một sản phẩm ở lại là một cái phanh.
- *Các bài thực hành.* Một cái cốc trên cân cho thấy chỗ cong mà không giải thích nó (@lab:hel-yeast-and-peroxide). Các lần chạy năm 2023 cho thấy lúc đầu dài quá thì làm hỏng $K_\mathrm{M}$ và gần như không đụng đến $r_\mathrm{max}$ (@lab:hel-long-enough).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $k' = k_0 + k_\mathrm{c}[\mathrm{C}]$ | @eq:hel-ways-add | các lối không làm phiền nhau |
| $k' = k_0 + k_\mathrm{H}[\mathrm{H^+}] + k_\mathrm{OH}[\mathrm{OH^-}]$ | @eq:hel-ph-law | trong nước, và không có acid hay base nào khác giúp |
| $[\mathrm{H^+}]_\mathrm{slowest} = \sqrt{k_\mathrm{OH}K_\mathrm{w}/k_\mathrm{H}}$ | @eq:hel-bottom | có cả hai cánh |
| $t_\mathrm{turn} = \frac{1}{k_\mathrm{a}[\mathrm{X}]} + \frac{1}{k_\mathrm{b}[\mathrm{Y}]}$ | @eq:hel-turn | hai lần chờ, lần này sau lần kia, và không có lối quay lại |
| $r_0 = \frac{r_\mathrm{max}[\mathrm{S}]_0}{K_\mathrm{M} + [\mathrm{S}]_0}$ | @eq:hel-briggs-haldane | ít enzyme, khoảnh khắc đầu đã qua, vẫn còn là lúc đầu |
| $\theta = \frac{Kp}{1 + Kp}$ | @eq:hel-theta | các chỗ như nhau, mỗi chỗ một khách, các khách không cảm thấy nhau |
| $r = \frac{k\,ab}{(1 + a + b)^2}$ | @eq:hel-two-on-one | A và B ngồi trên cùng một loại chỗ và phản ứng khi là láng giềng |
| $r = \frac{k(a - x)}{1 + b\,x}$ | @eq:hel-product-brake | sản phẩm bám mạnh, chất kia bám yếu |

Tất cả đều là mô hình. Hai công thức đầu là những cái tổng mà bạn thử được bằng một điểm đo nữa. Các công thức còn lại suy ra từ một bức hình về các chỗ, và chúng tốt đến đâu là tuỳ bức hình ấy.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $k_0$, $k_\mathrm{c}$ | hằng số của lối cũ, 1/s, và của lối có chất giúp việc, L/(mol s) | @sec:another-way |
| $k'$ | hằng số đo được của bậc một khi lượng chất giúp việc cố định, 1/s hoặc 1/min | @sec:another-way |
| $w$ | phần của phản ứng đi theo lối mới | @sec:another-way |
| $k_\mathrm{H}$, $k_\mathrm{OH}$ | hằng số của các lối nhờ $\ce{H+}$ và nhờ $\ce{OH-}$, L/(mol s) hoặc L/(mol min) | @sec:acid-and-base |
| $k_\mathrm{a}$, $k_\mathrm{b}$, $[\mathrm{M}]_0$ | hằng số của hai giai đoạn trong một vòng tròn, và toàn bộ kim loại | @sec:a-metal-ion-in-a-circle |
| $t_\mathrm{turn}$ | thời gian trung bình của một vòng của chất giúp việc, s | @sec:a-metal-ion-in-a-circle |
| $r_\mathrm{max}$, $K_\mathrm{M}$ | tốc độ cao nhất, và lượng S mà ở đó một nửa enzyme đã đầy, mol/L | @sec:an-enzyme-that-is-full |
| $k_\mathrm{cat}$ | số vòng của một enzyme đầy trong một giây, 1/s | @sec:an-enzyme-that-is-full |
| $\theta$, $K$ | phần của những chỗ đầy, và độ bám mạnh yếu, 1/kPa | @sec:a-surface-that-is-full |
| $a$, $b$ | $Kp$ của hai người khách, không có đơn vị. Trong @eq:hel-product-brake thì $a$ là áp suất lúc đầu tính bằng mm và $b$ là cái phanh cho mỗi mm | @sec:two-on-one-surface |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Bạn có $k'$ ở bốn lượng chất giúp việc. Làm sao có được tốc độ khi không có nó? (@sec:another-way)
2. Một lượng acid rất nhỏ làm một phản ứng trong nước *chậm* đi. Sao có thể như thế? (@sec:acid-and-base)
3. 90 phần trăm kim loại trong một bình là $\ce{M^{2+}}$. Nó đang chờ gì? (@sec:a-metal-ion-in-a-circle)
4. Khi nào định luật của một enzyme không hợp lí? Hãy nêu ba trường hợp. (@sec:an-enzyme-that-is-full)
5. Bậc 0,6 trên một kim loại cho bạn biết gì, và không cho biết gì? (@sec:a-surface-that-is-full)
6. Làm sao nhiều hơn một chất phản ứng lại có thể làm phản ứng chậm đi? (@sec:two-on-one-surface)
