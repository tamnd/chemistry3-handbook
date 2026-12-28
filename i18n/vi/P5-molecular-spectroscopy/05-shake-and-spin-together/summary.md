---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/05-shake-and-spin-together/summary.md
source_hash: 1da8c8e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:hcl-summary-map và che những chữ trên các mũi tên. Câu trả lời nào cần vị trí của các vạch? Câu nào cần diện tích của chúng, và câu nào chỉ cần liếc vào chính giữa?

::: figure fig:hcl-summary-map {fig=p5-05-summary-map width=1}
Một dải và những câu hỏi mà nó trả lời. Trên mỗi mũi tên là thứ bạn đọc ra.
:::

- *Hai thứ trong một bước nhảy.* Photon mang đến một bậc dao động và một gói quay. Số $J$ tăng một hoặc giảm một, nên dải có hai nhánh (@def:hcl-branch).
- *Cái hố.* Ở đây, bước nhảy không thay đổi chuyển động quay thì không được phép, và nó sẽ đứng ở chính giữa. Cái hố rộng gấp đôi một khoảng cách thường (@sec:hcl-hole).
- *Hai vị trí, một thanh ngang.* Hiệu của hai vạch có chung một thanh ngang chỉ do cái thang kia mà ra. Vậy bạn tìm được $\tilde B_0$ và $\tilde B_1$ tách khỏi nhau, và không cần đến điểm giữa (@law:hcl-same-upper và @law:hcl-same-lower).
- *Xuống đáy.* Một phân tử đang dao động thì dài hơn một chút. Từ hai hằng số, bạn đi lùi về đáy thung lũng, 127,46 pm với hydrogen chloride (@def:hcl-coupling-constant).
- *Các cặp sinh đôi.* Chlorine nặng hơn dao động chậm hơn một chút. Các vạch của nó đứng lệch 2 cm⁻¹ về bên trái, cao bằng một phần ba (@ex:hcl-twins).
- *Một nhiệt kế.* Hai ngọn đồi cho thấy đám đông trải trên các trạng thái quay. Khí ấm có hai ngọn đồi thấp đứng xa nhau. Muốn có con số, hãy lấy diện tích rồi chia cho số hướng (@eq:hcl-boltzmann-plot).
- *Một cái kim.* Khi lưỡng cực đung đưa ngang qua trục, chuyển động quay có thể giữ nguyên, và mọi vạch ấy rơi vào cùng một chỗ ở giữa (@law:hcl-needle).
- *Những chiếc răng thiếu.* Ở $\ce{CO2}$, cứ hai trạng thái lại vắng mặt một. Các răng đứng xa nhau gấp đôi mức ta nghĩ (@sec:hcl-second-tooth).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------------- | ------------ | -------------------------- |
| $\tilde\nu_\mathrm{R} = \tilde\nu_0 + (\tilde B_1+\tilde B_0)(J+1) + (\tilde B_1-\tilde B_0)(J+1)^2$ | @eq:hcl-r | phân tử thẳng, cứng trong mỗi trạng thái |
| $\tilde\nu_\mathrm{P} = \tilde\nu_0 - (\tilde B_1+\tilde B_0)J + (\tilde B_1-\tilde B_0)J^2$ | @eq:hcl-p | như trên |
| $\tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1) = 4\tilde B_0(J+\tfrac12)$ | @eq:hcl-lower-ladder | như trên; hình dạng của thung lũng không quan trọng |
| $\tilde\nu_\mathrm{R}(J) - \tilde\nu_\mathrm{P}(J) = 4\tilde B_1(J+\tfrac12)$ | @eq:hcl-upper-ladder | như trên |
| $\tilde B_v = \tilde B_\mathrm{e} - \tilde\alpha_\mathrm{e}(v+\tfrac12)$ | @eq:hcl-coupling | vài trạng thái thấp nhất |
| $\Delta\tilde\nu_\text{đỉnh} = \sqrt{8\tilde BkT/hc}$ | @eq:hcl-tops | nhiều mức có phân tử |

Ba con số đáng thuộc lòng. Dải của hydrogen chloride có điểm giữa ở 2886 cm⁻¹. Các răng của nó cách nhau khoảng 20 cm⁻¹. Và liên kết của nó dài 127,5 pm.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Ở giữa có một vạch yếu." | Ở đó không có vạch nào: bước nhảy ấy không được phép (@sec:hcl-weak-hole). |
| "Mỗi vạch là một mức." | Mỗi vạch là khoảng cách giữa hai mức (@sec:hcl-line-per-level). |
| "Hai ngọn đồi, vậy là hai liên kết." | Một liên kết, và một bậc quay thêm hoặc bớt (@sec:hcl-two-bonds). |
| "Vạch cao nhất có mức đông nhất." | Trước hết hãy chia cho số hướng (@sec:hcl-tallest). |
| "Khớp trơn tru, vậy tên gọi đúng." | Bắt đầu sai chỗ cũng khớp trơn tru như thế (@lab:hcl-one-hundred-twenty-seven). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $J$ | số lượng tử quay; trong tên của một vạch luôn là của trạng thái dưới | @def:hcl-branch |
| $v$ | số lượng tử dao động | @sec:hcl-one-jump |
| P, Q, R | $J$ giảm một, giữ nguyên, tăng một | @def:hcl-branch |
| $\tilde\nu_0$ | điểm giữa của dải, cm⁻¹ | @eq:hcl-r |
| $\tilde B_0$, $\tilde B_1$ | hằng số quay trong $v$ = 0 và $v$ = 1, cm⁻¹ | @eq:hcl-r |
| $\tilde B_\mathrm{e}$ | hằng số quay ở đáy thung lũng, cm⁻¹ | @eq:hcl-coupling |
| $\tilde\alpha_\mathrm{e}$ | phần $\tilde B$ giảm đi cho mỗi bậc dao động, cm⁻¹ | @eq:hcl-coupling |
| $\tilde D$ | hằng số của độ dãn, cm⁻¹ | @eq:hcl-bent |
| $A_\mathrm{R}(J)$ | diện tích của vạch R($J$) | @eq:hcl-boltzmann-plot |
| $R_\mathrm{e}$, $R_0$ | độ dài ở đáy, và độ dài trung bình của trạng thái thấp nhất, pm | @sec:hcl-coupling |

## Sáu câu hỏi cho ngày mai

1. Vì sao dải có hai ngọn đồi, khi phân tử chỉ có một liên kết?
2. Một phân tử không quay có thể cho vạch nào?
3. Bạn chỉ được dùng hai vạch để tìm $\tilde B_0$. Bạn chọn hai vạch nào, và vì sao không chọn hai vạch cạnh nhau?
4. Vì sao các răng bên phải đứng sát nhau hơn các răng bên trái?
5. Một chất khí được làm ấm lên. Vị trí của các vạch ra sao, và độ cao của chúng ra sao?
6. Bạn thấy một cái kim ở giữa một dải. Bạn biết gì về điệu múa?
