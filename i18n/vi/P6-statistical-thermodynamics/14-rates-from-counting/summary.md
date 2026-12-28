---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/14-rates-from-counting/summary.md
source_hash: fe7c7c12
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:top-summary gom cả chương trong bốn bức tranh. Hãy kể câu chuyện từ trái sang phải, với một con số cho mỗi bức.

::: figure fig:top-summary {fig=p6-14-summary-traffic width=1}
Từ một vạch trên mặt đất đến một hằng số tốc độ: dòng, các trạng thái, cái giá, và các giới hạn.
:::

- *Dòng.* Có bao nhiêu người qua một vạch thì phụ thuộc vào hai con số: đông đến đâu, và đi nhanh đến đâu (@law:top-flux).
- *Một trạng thái.* Một trạng thái mở riêng lẻ đi qua một vạch $kT/h$ lần trong một giây, dù khối lượng của nó là bao nhiêu (@eq:top-kt-over-h). Ở nhiệt độ phòng, đó là $6{,}2\times10^{12}$.
- *Tốc độ.* Một hằng số tốc độ là dòng, tỉ phần và cái giá (@law:top-rate). Tỉ phần đếm xem đỉnh có bao nhiêu trạng thái ứng với mỗi trạng thái của thung lũng.
- *Các quả cầu.* Với hai quả cầu cứng, phép đếm cho lại công thức cũ của các va chạm, đến tận chữ số cuối cùng (@law:top-hard-balls). Cả hai là cùng một bề mặt, đếm theo hai cách.
- *Phân tử thật.* Mỗi chuyển động quay trở thành dao động ở trên đỉnh lấy đi một thừa số khoảng 3 đến 18. Hydrogen iodide chỉ mất một thừa số hai, nên cái đỉnh của nó lỏng (@ex:top-hydrogen-iodide).
- *Các giới hạn.* Với các quả cầu chuyển động, phép đếm không bao giờ quá nhỏ (@law:top-upper-bound). Những con đường quay về và những cái đỉnh không ai lấp đầy lại làm nó quá lớn. Một đường hầm làm nó quá nhỏ.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ---------------------------------- | ------------ | ------------------------------ |
| $\Phi = \rho\sqrt{kT/(2\pi m)}$ | @eq:top-flux | các tốc độ ở trạng thái cân bằng; không ai lái chúng |
| $kT/h$ cho mỗi trạng thái mở | @eq:top-kt-over-h | trạng thái được lấp đầy như khi cân bằng; đường thẳng không có ngọn đồi của riêng nó |
| $k_\mathrm{r} = (kT/h)\,(q^\ddagger/(q_\mathrm{A}q_\mathrm{B}))\,\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}$ | @eq:top-rate | cân bằng ở trên đỉnh; không ai quay lại; không có đường hầm |
| $k_\mathrm{r} = \pi d^2\sqrt{8kT/(\pi\mu)}$ | @eq:top-hard-balls | hai quả cầu phản ứng ở mỗi lần chạm, không có ngọn đồi: phía nào cũng tốt như phía nào |
| đi chia cho về $= K$ | @eq:top-both-ways | cả hai chiều dùng cùng một vạch |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Phi$ | dòng qua một đơn vị diện tích trong một giây, 1/(m² s) | @law:top-flux |
| $\rho$ | số phân tử trong một đơn vị thể tích, 1/m³ | @law:top-flux |
| $k_\mathrm{r}$ | hằng số tốc độ, 1/s cho một phân tử, m³/s hoặc L/(mol s) cho hai phân tử | @law:top-rate |
| $q^\ddagger$ | số trạng thái mở ở trên đỉnh cho một đơn vị thể tích, không kể chuyển động qua vạch | @law:top-rate |
| $\Delta E_0^\ddagger$ | trạng thái thấp nhất ở trên đỉnh trừ các trạng thái thấp nhất của hai phân tử tham gia, J/mol | @law:top-rate |
| $\mu$ | khối lượng rút gọn của một cặp, kg | @law:top-hard-balls |
| $d$ | khoảng cách hai tâm lúc chạm nhau, m | @law:top-hard-balls |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Hai con số nào làm nên dòng qua một vạch? (@sec:top-near-enough)
2. Khối lượng đi đâu mất trong $kT/h$? (@sec:top-kt-over-h)
3. Vì sao không ai đổ được trạng thái ở trên đỉnh vào một cái chai? (@sec:top-no-bottle)
4. Mỗi phần trong ba phần của một hằng số tốc độ đếm cái gì? (@sec:top-three-parts)
5. Mất một chuyển động quay thì tốn bao nhiêu, và vì sao cái giá ấy có một giới hạn trên? (@sec:top-lost-turn)
6. Những chỗ sai nào làm phép đếm quá lớn, và chỗ nào làm nó quá nhỏ? (@sec:top-who-repairs)

## Phần cuối của tập sách

Bạn đã bắt đầu với bốn đồng xu và viết ra các cách của chúng (@sec:a-way-and-a-distribution). Từ cùng một phép đếm ấy đã ra thừa số Boltzmann, cái tổng trên các mức, entropy của argon, cân bằng của hydrogen và iodine, và bây giờ là một tốc độ. Lần nào công việc cũng như nhau. Hãy nói một trạng thái là gì. Hãy đếm những trạng thái mở. Hãy so với một con số đo được, và nhìn thật kĩ chỗ khác nhau. Các tập sau tập này đếm những thứ lớn hơn: chất lỏng, các chuỗi dài, kim loại và tế bào sống.
