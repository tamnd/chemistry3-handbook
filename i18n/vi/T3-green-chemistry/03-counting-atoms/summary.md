---
title: Tóm tắt
source: content/T3-green-chemistry/03-counting-atoms/summary.md
source_hash: b7119535
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che nửa bên phải của @fig:cta-summary-tree. Con số nào trả lời câu hỏi nào?

::: figure fig:cta-summary-tree {fig=t3-03-summary-tree-of-metrics width=1}
Năm câu hỏi, năm con số. Dòng cuối không có con số nào, và đó là lí do có phần còn lại của tập này.
:::

- *Một bảng cân đối.* Phần đi vào là sản phẩm hoặc chất thải, với mỗi mẻ và mỗi nhà máy (@eq:cta-in-out).
- *Phần mất theo kế hoạch.* Mức tiết kiệm nguyên tử là phần của các chất phản ứng có chỗ trong sản phẩm. Nó được tính ra và không bao giờ được đo (@def:cta-atom-economy).
- *Một công thức ở vế phải nghĩa là 100 phần trăm.* Phản ứng cộng và sự chuyển vị tiết kiệm từ lúc sinh ra (@sec:cta-four-kinds).
- *Ba lần cắt.* Phần dư, mức tiết kiệm nguyên tử và hiệu suất nhân với nhau thành hiệu suất khối lượng phản ứng (@prop:cta-three-factors).
- *Cái đống.* E là chất thải cho một kilôgam. Nhân với số tấn của một năm, nó cho cái đống (@def:cta-e-factor).
- *Thêm một.* PMI là $E + 1$, khi cả hai tính cùng những thứ như nhau (@thm:cta-pmi-is-e-plus-one).
- *Hãy nói bạn đã tính những gì.* Một mẻ có E bằng 1,2; 2,6; 27,6 và 40,2 (@ex:cta-one-batch).
- *Các thùng rác cộng lại.* Trước hết hãy tính mỗi bước cho một kilôgam sản phẩm cuối (@thm:cta-steps-add).
- *Khối lượng thì mù.* Nó không biết chất độc, cũng không biết nhiệt (@sec:cta-mass-is-blind).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $\mathrm{AE} = n_\mathrm{P} M_\mathrm{P}/\sum_i n_i M_i$ | @eq:cta-atom-economy | phương trình đã cân bằng; với một con đường thì cộng các phương trình trước |
| $\mathrm{RME} = \frac{m_\mathrm{eq}}{m_\text{vào}} \times \mathrm{AE} \times Y$ | @eq:cta-three-factors | không tính dung môi và nước |
| $E = m_\text{thải}/m_\mathrm{P}$ | @eq:cta-e-factor | luôn luôn; đây là định nghĩa, cùng với những chữ của nó |
| $E = 1/\mathrm{RME} - 1$ | @eq:cta-e-and-rme | một bước, chỉ tính chất phản ứng |
| $\mathrm{PMI} = E + 1$ | @eq:cta-pmi-e | cả hai tính cùng những thứ như nhau |
| $E = E_1 m_1 + \ldots + E_k m_k$ | @eq:cta-steps-add | mỗi $m_i$ thuộc về một kilôgam sản phẩm cuối |

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Hiệu suất 95 phần trăm, vậy gần như không có chất thải." | Còn tuỳ phương trình (@sec:cta-good-yield). |
| "Chúng tôi đã đo mức tiết kiệm nguyên tử." | Nó được tính ra (@sec:cta-share). |
| "E là 5 và 5, vậy là 10." | Hãy cân mỗi bước cho sản phẩm cuối (@ex:cta-two-steps). |
| "E của chúng tôi là 3." | Có tính dung môi và nước hay không? (@sec:cta-one-day) |
| "E nhỏ, vậy là quy trình sạch." | Ít khối lượng. Đó là chất gì? (@sec:cta-mass-is-blind) |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| AE | mức tiết kiệm nguyên tử, một phần | @eq:cta-atom-economy |
| $Y$ | hiệu suất, một phần | @def:yld-yield |
| RME | hiệu suất khối lượng phản ứng, một phần | @eq:cta-rme |
| $E$ | hệ số E, số kg chất thải cho 1 kg sản phẩm; không phải năng lượng | @eq:cta-e-factor |
| PMI | cường độ khối lượng quy trình, số kg đi vào cho 1 kg sản phẩm | @eq:cta-pmi |
| $m_i$ | số kg sản phẩm $i$ được làm ra cho 1 kg sản phẩm cuối | @thm:cta-steps-add |
| $Q$ | độ không thân thiện, một đề nghị chứ không phải số đo; không phải nhiệt | @sec:cta-mass-is-blind |

## Sáu câu hỏi cho ngày mai

1. Con số nào bạn tính được trước khi có ai mua một chiếc bình?
2. Vì sao hiệu suất hoàn hảo không làm rỗng thùng rác?
3. Hai hãng in 40,2 và 41,2 cho cùng một nhà máy. Ai đúng?
4. Vì sao người ta cộng các thùng rác chứ không cộng phần đi vào?
5. Làm sao một hãng có thể làm E nhỏ đi mà chất thải không bớt một gam nào?
6. Hãy nêu một quy trình có E nhỏ mà bạn không muốn ở cạnh nhà mình.
