---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/summary.md
source_hash: 6b7fb1c8
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn đồng nghiệp đưa ra bốn phương trình cho một cái bình, và cả bốn đều cân bằng. Đó không phải là nhầm lẫn. Các nguyên tử cho phép nhiều đáp án đến mức không đếm nổi, và một phép chuẩn độ chọn lấy một. @fig:bal-chapter-map vẽ con đường từ cái bảng đầu tiên đến câu trả lời này.

::: figure fig:bal-chapter-map {fig=f1-03-chapter-map width=1}
Cả chương trên một trang. Ở giữa là ý tưởng duy nhất, một cột mà cái bảng biến thành toàn số không. Xung quanh là những việc bạn làm được với nó.
:::

- *Bảng nguyên tử.* Mỗi nguyên tố một hàng, mỗi chất một cột. Có ion thì cần thêm một hàng cho điện tích.
- *Cột số.* Dấu trừ cho những gì đi vào, dấu cộng cho những gì đi ra. Phương trình cân bằng khi hàng nào cũng cho không.
- *Các bước.* Đổi chỗ hai hàng, nhân một hàng, cộng vào một hàng một bội của hàng khác. Cái bảng thay đổi còn các đáp án thì ở lại.
- *Hạng.* Đó là số hàng nói được điều mới. Nó có thể nhỏ hơn số nguyên tố.
- *Số tự do.* Số chất trừ hạng. Không có số tự do thì thiếu một chất. Có một thì có một phương trình. Có hai hay nhiều hơn thì cái bảng để lại một sự lựa chọn.
- *Ai lựa chọn.* Phòng thí nghiệm. Với bình tím, phép chuẩn độ cho năm peroxide đi với hai permanganate, và phép đếm electron cho biết vì sao.
- *Phản ứng là các cột.* Bạn nhân được chúng, cộng được chúng, và nhiệt của chúng cũng cộng theo.
- *Tổng bảo toàn.* Cộng các hàng của bảng phản ứng cho đến khi được toàn số không. Một tổng như thế giữ nguyên, dù các bước nhanh hay chậm.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $A\nu = 0$ | @eq:bal-kernel | không mất nguyên tử nào và không mất điện tích nào; không dùng cho phản ứng hạt nhân |
| số tự do $= n - r$ | @eq:bal-free | luôn đúng; $r$ đếm sau khi làm các bước |
| $\nu = s\,(\ldots) + h\,(\ldots)$ | @eq:bal-permanganate | chỉ có bảy chất của bình tím, không có chất nào khác |
| $\ce{2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O}$ | @eq:bal-violet | trong acid, và toàn bộ khí oxygen đến từ peroxide |
| $[\mathrm{E}] + [\mathrm{ES}] =$ không đổi | @eq:bal-enzyme-total | bình kín có thể tích cố định, và không có enzyme nào bị hỏng |
| $[\mathrm{S}] + [\mathrm{ES}] + [\mathrm{P}] =$ không đổi | @eq:bal-substrate-total | như trên, và S hay P không có phản ứng nào khác |
| số chất = số phản ứng + số tổng bảo toàn | @eq:bal-count | luôn đúng, nếu chỉ đếm những cái độc lập |

Dòng đầu là một định luật của tự nhiên, còn phép đếm ở dòng thứ hai là toán học. Các dòng về cái bình và về enzyme dựa trên một danh sách các chất hay các phản ứng mà ai đó đã viết ra. Nếu danh sách sai thì chúng sai, và đại số sẽ không báo cho bạn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $A$ | bảng nguyên tử, mỗi nguyên tố một hàng và một hàng cho điện tích | @sec:the-atom-table |
| $\nu$ | cột số của một phản ứng, dấu trừ cho bên trái mũi tên | @sec:the-atom-table |
| $t$, $s$, $h$ | các số tự do | @sec:row-by-row, @sec:the-experiment-chooses |
| $n$ | số chất | @sec:how-many-answers |
| $r$ | hạng, số hàng nói được điều mới | @sec:how-many-answers |
| $N$ | bảng phản ứng, mỗi phản ứng một cột | @sec:what-never-changes |
| $w$ | các hệ số của một tổng bảo toàn | @sec:what-never-changes |

## Sáu câu hỏi cho ngày mai

Hãy gập sách lại và trả lời vào ngày mai. Câu nào không nhớ ra thì mở lại mục ghi trong ngoặc.

1. Một hàng của bảng nguyên tử nói gì, và một cột nói gì? (@sec:the-atom-table)
2. Khi nào bạn cần một hàng cho điện tích? (@sec:the-atom-table)
3. Bạn được làm ba việc nào với các hàng, và vì sao chúng không làm thay đổi các đáp án? (@sec:row-by-row)
4. Có sáu chất, và hạng là 4. Có bao nhiêu số tự do? Điều đó có nghĩa gì với phương trình? (@sec:how-many-answers)
5. Hai phương trình cân bằng có cùng các chất và không phải là bội của nhau. Hiệu của chúng là gì? (@sec:the-experiment-chooses)
6. Vì sao tổng của enzyme tự do và enzyme đã gắn cơ chất giữ nguyên trong khi phản ứng đang chạy? (@sec:what-never-changes)
