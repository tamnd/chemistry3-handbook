---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/summary.md
source_hash: aec7c406
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:rdf-summary có con đường của chương này trong một hình vẽ. Hãy kể cho ai đó nghe chuyện gì xảy ra ở mỗi mũi tên.

::: figure fig:rdf-summary {fig=p6-11-summary-count-divide width=1}
Đếm trong một lớp, chia cho ngẫu nhiên, đọc đường cong, rồi cộng trở lại. Các sóng trên màn là con đường thứ hai đến cùng đường cong ấy.
:::

- *Đếm, rồi chia.* Lớp ở xa hơn thì rộng chỗ hơn. Chỉ có tỉ số so với ngẫu nhiên mới nói với bạn điều gì (@def:rdf-g).
- *Chỉ cần một đám đông.* Ba que trên mười chỗ chạm nhau trong 15 trên 35 cách, và không có gì kéo chúng (@ex:rdf-rods).
- *Trật tự phai dần.* Một chất lỏng có một cái đỉnh, một thung lũng và những ngọn đồi yếu dần. Sau vài phân tử thì tất cả là ngẫu nhiên (@sec:rdf-read).
- *Láng giềng.* Cho đến thung lũng thứ nhất, argon có khoảng mười hai, còn nước có từ bốn đến năm (@sec:rdf-neighbours, @sec:rdf-water). Hãy nói rõ bạn đã dừng ở đâu.
- *Vì sao ta biết.* Hai nguyên tử cho một vòng mờ, và mọi vòng gộp lại cho đường cong (@sec:rdf-way-back).
- *Từ khoảng cách đến năng lượng.* Nếu chỉ có các cặp thì năng lượng là một cái tổng trên các lớp (@law:rdf-energy). Với argon, nó cho 690 K cho mỗi nguyên tử, còn bảng số có 700 K.
- *Hai đường cong.* $u(r)$ thuộc về cặp. $-kT\ln g(r)$ thuộc về cặp và đám đông (@def:rdf-mean-force). Chỉ trong chất khí loãng chúng mới là một (@law:rdf-thin-gas).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $g(r) = \mathrm{d}n/(4\pi r^2\rho\,\mathrm{d}r)$ | @eq:rdf-g | luôn luôn, vì là định nghĩa |
| $n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r$ | @eq:rdf-count | luôn luôn; bạn chọn $R$ |
| $Q = 4\pi\sin\theta/\lambda$ | @eq:rdf-q | sóng giữ nguyên bước sóng |
| $S(Q)$ từ $g(r)$, và ngược lại | @eq:rdf-s-of-q, @eq:rdf-back | một loại nguyên tử, không hướng nào đặc biệt |
| $U_\mathrm{pot} = \tfrac N2\int 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r$ | @eq:rdf-energy | năng lượng là tổng của các cặp |
| $g(r) = \mathrm{e}^{-u(r)/(kT)}$ | @eq:rdf-thin-gas | khí loãng |
| $w(r) = -kT\ln g(r)$ | @def:rdf-mean-force | luôn luôn, vì là định nghĩa |

Những con số đáng thuộc lòng. Trong argon lỏng, đỉnh thứ nhất cao khoảng 3 và đứng ở 0,36 nm, với mười hai láng giềng. Trong nước nó đứng ở 0,28 nm, với bốn đến năm. Một cái đỉnh cao 3 là 1,1 $kT$.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $g(r)$ | hàm phân bố cặp, không có đơn vị | @def:rdf-g |
| $\rho$ | số phân tử trong một đơn vị thể tích, 1/nm³ | @def:rdf-g |
| $n(R)$ | số láng giềng cho đến $R$ | @eq:rdf-count |
| $Q$ | vòng đứng cách chùm tia bao xa, 1/nm | @eq:rdf-q |
| $S(Q)$ | thừa số cấu trúc, không có đơn vị | @eq:rdf-s-of-q |
| $U_\mathrm{pot}$ | năng lượng đến từ các lực, J | @eq:rdf-energy |
| $w(r)$ | thế của lực trung bình, J | @def:rdf-mean-force |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao bạn chia số đếm trong một lớp cho một con số, và con số ấy là gì? (@sec:rdf-divide)
2. Làm sao hai que bị dồn lại gần nhau khi không có gì kéo? (@sec:rdf-three-rods)
3. Cái đỉnh, thung lũng và đoạn cuối phẳng trên đường cong của argon là gì? (@sec:rdf-read)
4. Có người nói "một phân tử nước có 4,4 láng giềng". Bạn hỏi lại điều gì? (@sec:rdf-neighbours)
5. Vì sao chất lỏng cho những vòng mà không cho điểm nào? (@sec:rdf-two-atoms)
6. Khi nào $-kT\ln g(r)$ là năng lượng của một cặp? (@sec:rdf-thin)
