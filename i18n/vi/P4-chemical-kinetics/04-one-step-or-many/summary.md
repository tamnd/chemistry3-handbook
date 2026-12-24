---
title: Tóm tắt
source: content/P4-chemical-kinetics/04-one-step-or-many/summary.md
source_hash: 39129b8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với hình vẽ một cú đâm và một dòng trống bên dưới. Bây giờ bạn điền được dòng ấy: những lần giảm đi một nửa kéo dài bằng nhau, nên hai phân tử không cần phải gặp nhau.

::: figure fig:ste-summary {fig=p4-04-summary-steps width=1}
Con đường của chương này. Các giai đoạn trong khung cho một tổng, một cái bảng và một hệ phương trình. Cân bằng của mỗi giai đoạn buộc hai hằng số của nó vào nhau. Mũi tên cuối đi ngược từ định luật về các giai đoạn, và nó bị gãy.
:::

- *Giai đoạn và tổng.* Một giai đoạn là một sự kiện có một, hai hoặc hầu như không bao giờ có ba hạt tham gia. Con số ấy là phân tử số của nó (@def:ste-molecularity). Một tổng thì không có phân tử số.
- *Định luật của một giai đoạn.* Trong một giai đoạn, các hệ số là các bậc (@law:ste-rate-of-a-step). Trong một tổng thì không nhất thiết như thế.
- *Các chất nấp bên trong.* Một chất trung gian được tạo ra trước và bị dùng sau. Một chất xúc tác bị dùng trước và được tạo ra lại. Cả hai đều bị gạch đi trong tổng.
- *Cái bảng.* Mỗi giai đoạn một cột, mỗi chất một hàng. Một hàng nhân với các tốc độ của các giai đoạn là phương trình tốc độ (@law:ste-equations-from-steps). Những tổng của các hàng mà bằng 0 ở mọi cột thì không bao giờ thay đổi.
- *Chiều thuận và chiều nghịch.* Ở trạng thái cân bằng, mỗi giai đoạn được chính chiều nghịch của nó bù lại (@def:ste-detailed-balance). Vì vậy $k_1/k_{-1} = K$, và trong một cái vòng thì hằng số cuối cùng do các hằng số kia quyết định (@law:ste-ring).
- *Các giới hạn.* Một định luật loại bỏ các danh sách. Nó không bao giờ chọn ra một danh sách. Hydrogen và iodine có một định luật và ít nhất ba danh sách, và ánh sáng đã hỏi một câu mà không bình nào trong bóng tối hỏi được.
- *Các bài thực hành.* Trong trò chơi, sản phẩm đi theo quy tắc không tạo ra nó (@lab:ste-counters). Các con số của năm 1899 khớp với cân bằng chi tiết trong phạm vi một phần ba, trong khi hằng số thay đổi 30 000 lần (@lab:ste-the-iodide-of-1899).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $r = k\,[\mathrm{A}][\mathrm{B}]$ | @eq:ste-rate-of-a-step | một giai đoạn sơ cấp, và các hạt phân bố ngẫu nhiên |
| $\mathrm{d}c_i/\mathrm{d}t = \sum_j \nu_{ij} r_j$ | @eq:ste-equations-from-steps | thể tích không đổi, và danh sách đầy đủ |
| $k_1/k_{-1} = K$ | @eq:ste-k-from-two-rates | một giai đoạn, một nhiệt độ, $K$ viết theo nồng độ |
| $k_\mathrm{AB}k_\mathrm{BC}k_\mathrm{CA} = k_\mathrm{BA}k_\mathrm{CB}k_\mathrm{AC}$ | @eq:ste-ring | một vòng kín, và không có gì bên ngoài trả tiền |
| $r = k_3K_\mathrm{d}\,[\ce{H2}][\ce{I2}]$ | @eq:ste-atoms-same-law | giai đoạn đầu nhanh theo cả hai chiều |

Dòng thứ hai là một phép đếm, và nó không thể sai nếu danh sách đúng. Dòng thứ nhất là một lời khẳng định về thiên nhiên. Dòng thứ ba và dòng thứ tư dựa trên việc các định luật chuyển động đúng theo cả hai chiều của thời gian.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $r_j$ | tốc độ của giai đoạn $j$, mol/(L s) | @sec:from-steps-to-equations |
| $\nu_{ij}$ | số hạt của chất $i$ mà một sự kiện của giai đoạn $j$ tạo ra, không có đơn vị | @sec:from-steps-to-equations |
| $k_j$, $k_{-j}$ | hằng số của giai đoạn $j$ và của chiều nghịch của nó; 1/s hoặc L/(mol s) | @sec:what-happens-in-one-step |
| $w_j$ | số lần giai đoạn $j$ chạy cho một lượt của phương trình, không có đơn vị | @sec:steps-that-add-up |
| $K$ | hằng số cân bằng của một giai đoạn, viết theo nồng độ | @sec:forward-and-back |
| $K_\mathrm{d}$ | hằng số cân bằng của $\ce{I2 <=> 2I}$, mol/L | @sec:what-a-law-cannot-say |
| $\alpha$ | phần HI đã tách ra, không có đơn vị | @sec:the-iodide-of-1899 |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao bạn được phép đọc các bậc từ một giai đoạn mà không được đọc từ một tổng? (@sec:what-happens-in-one-step)
2. Trong một danh sách các giai đoạn, làm sao bạn phân biệt chất xúc tác với chất trung gian? (@sec:steps-that-add-up)
3. Một hàng trong bảng các giai đoạn cho bạn điều gì, và một cột cho bạn điều gì? (@sec:from-steps-to-equations)
4. Vì sao một vòng phản ứng không quay được ở trạng thái cân bằng, và khi nào nó được phép quay? (@sec:forward-and-back)
5. Ngọn đèn đã thay đổi điều gì mà thêm bao nhiêu bình cũng không thay đổi được? (@sec:what-a-law-cannot-say)
6. Năm 1899, hai con đường đến một hằng số khớp nhau đến mức nào, và chúng khác nhau nhiều nhất ở đâu? (@sec:the-iodide-of-1899)
