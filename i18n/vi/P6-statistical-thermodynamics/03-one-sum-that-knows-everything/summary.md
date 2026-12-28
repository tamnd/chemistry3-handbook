---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/summary.md
source_hash: 72ecf85c
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:prt-summary gói cả chương vào một hình. Ở giữa là cái tổng. Quanh nó là năm câu hỏi, và mỗi câu có một lối riêng đi ra từ cái tổng. Hãy kể cho ai đó bạn làm gì với $\ln q$ để trả lời từng câu.

::: figure fig:prt-summary {fig=p6-03-summary-one-sum width=1}
Một cái tổng và năm câu hỏi: bao nhiêu ở trên, bao nhiêu năng lượng, bao nhiêu nhiệt cho một kelvin, bao nhiêu cách, đẩy mạnh đến đâu.
:::

- *Cửa mở.* $q$ đếm các trạng thái đang mở ở một nhiệt độ. Trạng thái nào tốn năng lượng thì được đếm bằng thừa số của nó (@def:prt-q).
- *Tỉ lệ.* Thừa số của một mức chia cho $q$ (@law:prt-share). Một mức có nhiều trạng thái có thể thắng một mức thấp hơn (@sec:prt-many-doors).
- *Năng lượng.* Tốc độ mở của các cửa cho biết giá của chúng (@der:prt-energy).
- *Cái bướu.* Hai trạng thái chỉ nhận nhiệt ở khoảng giữa quá lạnh và quá nóng. Đỉnh ở 0,417 khoảng cách (@ex:prt-top-of-the-hump).
- *Một phép thử.* Nhiệt dung của oxygen vượt lên trên $\tfrac72R$ đúng như bậc lấy từ phổ của nó đã nói (@fig:prt-oxygen).
- *Số cách.* Entropy là phần kho mất vì đưa ra năng lượng, $U/T$, cộng với logarit của số cửa mở (@law:prt-entropy).
- *Cả mẫu.* $Q$ là số lần mà số cách của thế giới tăng lên, và $-kT\ln Q$ là $A$ (@der:prt-big-helmholtz).
- *Nhiệt và công.* Nhiệt làm thay đổi các tỉ lệ, công làm dời các mức (@sec:prt-move-the-levels).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:prt-q | năng lượng thuộc về một phân tử |
| $p_i = g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}/q$ | @eq:prt-share | như trên, và mẫu đã yên |
| $q = 1/(1-\mathrm{e}^{-\varepsilon/(kT)})$ | @eq:prt-ladder | các bậc bằng nhau, thang vô tận |
| $U = NkT^2\,(\partial\ln q/\partial T)_V$ | @eq:prt-energy | năng lượng tính từ mức thấp nhất |
| $S = U/T + Nk\ln q$ | @eq:prt-entropy | phân tử ở những chỗ cố định |
| $A = -NkT\ln q$ | @eq:prt-helmholtz | phân tử ở những chỗ cố định |
| $A = -kT\ln Q$ | @eq:prt-big-helmholtz | mọi mẫu đã yên trong một cái kho |
| $Q = q^N$ | @law:prt-product | chỗ cố định, các phân tử không xô đẩy nhau |
| $p = NkT\,(\partial\ln q/\partial V)_T$ | @eq:prt-pressure | các phân tử không xô đẩy nhau |

Những con số đáng thuộc lòng. Hai trạng thái đi đến 2 cửa mở, đến một nửa khoảng cách và đến $R\ln2 = 5{,}76$ J/(K mol). Cái bướu của chúng cao 0,44 $R$.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $q$ | tổng theo các trạng thái của một phân tử, không có đơn vị; không bao giờ là nhiệt | @def:prt-q |
| $Q$ | tổng theo các trạng thái của cả một mẫu, không có đơn vị | @def:prt-ensemble |
| $g_i$ | số trạng thái ở mức $i$ | @def:prt-q |
| $x$ | khoảng cách chia cho $kT$ | @ex:prt-energies |
| $E_j$ | năng lượng của trạng thái $j$ của cả một mẫu, J | @def:prt-ensemble |
| $U$, $S$, $A$ | nội năng, J; entropy, J/K; năng lượng Helmholtz, J | @law:prt-energy |
| $C_V$ | nhiệt dung ở thể tích cố định, J/K | @eq:prt-hump |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Nói bằng lời, $q = 1{,}67$ nghĩa là gì? (@sec:prt-two-doors)
2. Vì sao đôi khi một mức trên có nhiều phân tử hơn mức thấp nhất? (@sec:prt-many-doors)
3. Cánh cửa nào nói với bạn nhiều hơn về năng lượng: cửa mở thêm nhanh so với cỡ của mình, hay cửa đã mở sẵn? (@sec:prt-from-slope)
4. Vì sao nhiệt dung của hai trạng thái lại giảm xuống? (@sec:prt-why-a-hump)
5. Diện tích dưới toàn bộ cái bướu của $C/T$ là bao nhiêu? (@sec:prt-area)
6. Trong một cái thang, cái gì thay đổi khi nhiệt đi vào, và cái gì khi có công? (@sec:prt-move-the-levels)
