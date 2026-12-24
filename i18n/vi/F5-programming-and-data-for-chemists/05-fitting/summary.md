---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/05-fitting/summary.md
source_hash: 3fec208e
translator: agent:vi-2026-12
reviewed_by: ""
---

Phép khớp đi xuống dốc từ nơi bạn đặt nó. Mọi điều khác trong chương đều từ câu này mà ra. @fig:cur-summary ghi nó trên một tấm thẻ.

::: figure fig:cur-summary {fig=f5-05-summary-fitting width=1}
Sáu câu hỏi dành cho một phép khớp, cùng mục đã nói về từng câu.
:::

1. *Một con số cho cả một đồ thị.* Tổng bình phương $S$ nói một đường cong lệch khỏi các điểm bao xa. Những con số tốt nhất của một mô hình nằm ở chỗ thấp nhất của $S$ (@def:cur-sum-of-squares).
2. *Một bước là một tỉ số.* Mỗi điểm bỏ phiếu bằng độ lệch của mình, nhân với sức của đường cong ở đó để sửa độ lệch ấy. Một bước là $\sum J r/\sum J^2$, rồi bạn nhìn lại (@der:cur-one-step). Bước nào dẫn lên dốc thì được thu ngắn lại (@alg:cur-fit).
3. *Giá trị đầu quyết định cuộc đi kết thúc ở đâu.* Hãy đọc nó từ đồ thị. Có những cao nguyên không có độ dốc và những thung lũng chưa phải là thấp nhất, và chỉ các giá trị đầu khác mới cho bạn thấy điều đó (@sec:cur-ten-starts).
4. *Đường cong đẹp không chứng minh được mô hình.* Mô hình có nhiều số tự do hơn bao giờ cũng đến gần các điểm hơn. Hãy nhìn phần còn lại, giữ riêng một ít điểm, và nói rõ dữ liệu không cho biết điều gì (@sec:cur-which-two).
5. *Dấu ± của một chương trình chỉ biết một bộ điểm.* Nó không biết lần đo này khác lần đo sau bao nhiêu. Hãy rút lại cả lần đo, và bạn sẽ thấy (@alg:cur-bootstrap).

Những quy tắc này không quan tâm các điểm đến từ một phẩm màu, một cái cốc hay một ngôi sao. Ở đâu có người đặt một đường cong qua các điểm, ở đó bạn hỏi được sáu câu này.

## Công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ------------------------ | ------------------------ | ------------------------ |
| $S = \sum_i r_i^2$ | một đường cong lệch khỏi các điểm bao xa | khi một điểm kém chính xác hơn hẳn các điểm khác: lúc ấy hãy dùng trọng số |
| $\Delta = \sum_i J_i r_i/\sum_i J_i^2$ | một bước cho một số chưa biết | khi ở xa chỗ thấp nhất, và khi mọi $J_i$ đều gần số không |
| $k = \ln 2/t_{1/2}$ | giá trị đầu cho một phân rã, tính từ chu kì bán huỷ | khi bạn lấy nửa độ cao tính từ số không mà mức cuối không phải là số không |
| $1/\sqrt{1-\rho^2}$ | một ràng buộc làm độ không đảm bảo lớn lên bao nhiêu lần | với ràng buộc giữa ba số trở lên |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $r_i$ | độ lệch của điểm $i$: số đo trừ đường cong, theo đơn vị của tín hiệu | @sec:cur-one-number |
| $S$ | tổng bình phương, theo bình phương của đơn vị ấy | @sec:cur-one-number |
| $J_i$ | ở điểm $i$, đường cong đi lên nhanh đến đâu khi một số của mô hình tăng | @sec:cur-one-step |
| $\Delta$ | một bước, theo đơn vị của số ấy | @sec:cur-one-step |
| $\rho$ | hai số ràng buộc với nhau chặt đến đâu, từ −1 đến 1, không có đơn vị | @sec:cur-tied |
| $K_\mathrm{M}$, $V$ | hai hằng số của một enzyme, µmol/L và µmol/(L s) | @sec:cur-eighteen-runs |

## Sáu câu hỏi cho ngày mai

Gấp sách lại, và trả lời chúng sau một ngày. Mục cần đọc lại nằm trong ngoặc.

1. Khi nào đường thẳng qua các logarit là công bằng? (@sec:cur-equal-errors)
2. Muốn tính một bước, bạn cần gì từ mỗi điểm? (@sec:cur-one-step)
3. Một chương trình không đi bước nào và trả lại cho bạn chính số đoán của bạn. Nó đang đứng ở đâu? (@sec:cur-high-plain)
4. Làm sao bạn tìm ra rằng một thung lũng chưa phải là thấp nhất? (@sec:cur-ten-starts)
5. Vì sao $r^2$ leo lên với mỗi số tự do thêm vào, kể cả một số vô ích? (@sec:cur-ladder)
6. Cái gì được cho vào túi: các số đo hay các lần đo? (@sec:cur-names-in-a-bag)
