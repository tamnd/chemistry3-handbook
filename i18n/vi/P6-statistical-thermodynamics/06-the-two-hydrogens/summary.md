---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/summary.md
source_hash: cbf07c8a
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:oph-summary gom cả chương vào một hình vẽ. Hãy đi theo hình từ trái sang phải, và ở mỗi mũi tên, nói vì sao phải như thế.

::: figure fig:oph-summary {fig=p6-06-summary-two-kinds width=1}
Từ dấu của các spin đến nhiệt dung: cách quay nào đi với spin nào, mỗi loại có bao nhiêu phân tử, và hai loại làm gì khi lạnh.
:::

- *Một cái dấu.* Khi hai proton đổi chỗ cho nhau, hàm của phân tử đổi dấu. Nửa vòng quay tráo chúng (@sec:oph-exchange).
- *Hai loại.* Ba trạng thái spin giữ nguyên dấu và đi với $J$ lẻ: ortho. Một trạng thái đổi dấu và đi với $J$ chẵn: para (@def:oph-ortho-para).
- *Không có cầu.* Va chạm đưa một phân tử lên xuống trên cái thang của mình, và không bao giờ sang thang bên kia (@sec:oph-two-ladders).
- *Tỉ lệ 1 : 3.* Hydrogen ấm có một phần tư là para. Sau khi nghỉ lâu ở 20 K, nó có 99,8 % para (@law:oph-equilibrium-share).
- *Hãy trộn các nhiệt dung.* Với một chất khí giữ nguyên thành phần, hãy tính riêng từng loại rồi lấy trung bình các nhiệt dung (@law:oph-frozen-mixture). Một cái tổng chung cho cả hai sẽ cho một cái bướu mà không ai đo thấy (@sec:oph-follow).
- *Nhiệt chậm.* Bậc từ ortho xuống para là 1,42 kJ/mol. Hydrogen lỏng mới làm toả ra 1,06 kJ cho mỗi mol, nhiều hơn lượng nó cần để sôi cạn (@sec:oph-one-step).
- *Các hạt nhân khác.* Hai hạt nhân giống nhau có spin $I$ thì có hai trọng số $(I+1)$ và $I$ (@law:oph-any-spin). Từ $3\,\theta_\mathrm{r}$ trở lên, các tổng chỉ cần số đối xứng (@law:oph-hot). Từ chừng $5\,\theta_\mathrm{r}$ trở lên, không nhiệt kế nào thấy được hai loại.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $q = q_\mathrm{even} + 3\,q_\mathrm{odd}$ | @eq:oph-full-sum | hai proton, và phân tử nào cũng đến được trạng thái nào |
| $p_\mathrm{para} = q_\mathrm{even}/(q_\mathrm{even} + 3\,q_\mathrm{odd})$ | @eq:oph-share | $\ce{H2}$ đã có thời gian để theo kịp |
| $C_\mathrm{rot} = \tfrac14C_\mathrm{para} + \tfrac34C_\mathrm{ortho}$ | @eq:oph-frozen | $\ce{H2}$ lấy từ chỗ ấm, làm lạnh nhanh hơn sự chuyển của nó |
| $(I+1) : I$ | @eq:oph-weights | hai hạt nhân giống nhau, được tráo khi quay nửa vòng |

Những con số đáng thuộc lòng. Khi ấm, một phần tư là para. Bậc là 171 K. Nửa nọ nửa kia là ở 78 K.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $q_\mathrm{even}$, $q_\mathrm{odd}$ | tổng theo các mức có $J$ chẵn và theo các mức có $J$ lẻ, không kể spin, không có đơn vị | @law:oph-weights |
| $p_\mathrm{para}$ | phần phân tử para, không có đơn vị | @law:oph-equilibrium-share |
| $C_\mathrm{para}$, $C_\mathrm{ortho}$ | nhiệt dung của chuyển động quay của mỗi loại, J/(K mol) | @law:oph-frozen-mixture |
| $I$ | spin của một hạt nhân, không có đơn vị | @law:oph-any-spin |
| $x$ | phần ortho trong chất lỏng, không có đơn vị | @sec:oph-bottle |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Các điểm đo của hydrogen lạnh *không* có nét gì, và điều đó cho bạn biết gì? (@sec:oph-cold-gas)
2. Vì sao phân tử có hai spin triệt tiêu nhau thì chỉ có $J$ chẵn? (@sec:oph-four-spins)
3. Vì sao hydrogen ấm có một phần tư là para, chứ không phải một nửa? (@sec:oph-share)
4. Khi nào thì bạn được phép đặt cả hai loại vào một cái tổng? (@sec:oph-follow)
5. Vì sao hydrogen lỏng sôi trong một cái bình hoàn hảo? (@sec:oph-bottle)
6. Nitơ cũng có hai loại phân tử. Ai thấy được chúng, và ai không? (@sec:oph-nobody-notices)
