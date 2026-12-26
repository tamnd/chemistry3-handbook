---
title: Các quy tắc trên một trang
source: content/Q1-quantum-chemistry/03-states-and-operators/06-the-rules-on-one-page.md
source_hash: 0887e69b
translator: agent:vi-2026-12
reviewed_by: ""
---

Trò chơi nào cũng có luật, và in luật ra sau ván thứ năm thì thật lạ. Chúng tôi cố ý làm thế. Đến đây, bạn đã dùng từng câu này cho một cái hộp trước khi thấy nó trong danh sách. Hãy đọc chậm, và ở mỗi quy tắc, hãy nhớ lại trường hợp mà bạn đã gặp nó.

## Sáu quy tắc {#sec:ope-page}

::: figure fig:ope-rules-page {fig=q1-03-rules-page width=1}
Các quy tắc của tập này, mỗi quy tắc một hình nhỏ. Ô thứ sáu bây giờ còn trống.
:::

1. **Trạng thái.** Một hàm nói tất cả những gì lí thuyết này biết về một electron. Bình phương độ dài của nó, $\lvert\psi\rvert^2$, là xác suất của mỗi vị trí (@sec:ope-one-dot).
2. **Toán tử.** Đại lượng nào đo được thì có một toán tử. Vị trí có $x\,\cdot$, động lượng có $-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$, và mọi toán tử khác trong chương này làm từ hai cái ấy (@law:ope-momentum). Chương 6 thêm một toán tử không làm từ chúng, đó là spin.
3. **Kết quả.** Một phép đo cho một trong các giá trị riêng của toán tử, và không bao giờ cho cái gì ở giữa chúng (@sec:ope-one-energy). Sau đó, electron ở trạng thái ứng với kết quả ấy (@sec:ope-after).
4. **Phần góp.** Xác suất của một kết quả là $\lvert c_j\rvert^2$, bình phương phần góp của hàm ứng với nó trong trạng thái (@law:ope-shares).
5. **Thời gian.** Giữa hai phép đo, trạng thái thay đổi theo $\mathrm{i}\hbar\,\partial\Psi/\partial t = \hat H\Psi$ (@law:ope-time).
6. **Đổi chỗ.** ______ Dòng này để trống cho đến Chương 6. Nó nói điều gì xảy ra với hàm của *hai* electron khi chúng đổi chỗ cho nhau. Không có nó thì không có bảng tuần hoàn.

Hệ thức bất định ở đâu? Nó không có trong danh sách, vì nó suy ra được từ các quy tắc 1, 2 và 4. Trung bình cũng không có: nó suy ra được từ quy tắc 4. Một danh sách quy tắc tốt thì ngắn, và mọi thứ còn lại là công việc.

## Ai nói gì? {#sec:ope-who-says-what}

Tên của một quy tắc là cái quai để cầm. Các chương khác sẽ dùng nó, chẳng hạn "theo quy tắc Phần góp". Hãy thử với những câu mà bây giờ bạn nói được về một cái hộp 1 nm:

| Câu | Quy tắc |
| ------------------------------------------------ | ------------ |
| "Ở mức 2, một phần ba ở giữa có một phần năm số chấm." | Trạng thái |
| "Năng lượng đọc được là 0,376 hoặc 1,504 eV, không bao giờ là 0,94." | Kết quả |
| "Trong 100 000 parabol, chừng 137 được tìm thấy ở mức 3." | Phần góp |
| "Sau 3,67 fs, đám mây trở về như cũ." | Thời gian |
| "Hàm sin không có động lượng xác định, vì độ dốc của nó là một hàm cosin." | Toán tử |

## Điều các quy tắc không nói {#sec:ope-not-said}

Theo những gì chúng tôi biết, cho đến nay các quy tắc này đúng trong mọi phép thử. Nói vậy là nói mạnh, và các phép thử đã đi rất xa. Những vân sọc ở đầu chương, người ta cũng đã thấy với các phân tử lớn. Năm 2019, một nhóm ở Vienna thấy các vân với những phân tử có đến 2000 nguyên tử [@fein2019].

Nhưng có một điều các quy tắc im lặng. Quy tắc 5 thì trơn tru. Quy tắc 3 là một cú nhảy. Khi nào thì cái này dừng và cái kia bắt đầu? Các quy tắc dùng từ "phép đo" mà không nói nó là gì. Dụng cụ làm bằng nguyên tử, và nguyên tử tuân theo quy tắc 5. Vậy cú nhảy được làm ra ở đâu? Có người nói rằng cú nhảy chỉ là một thay đổi trong điều ta biết. Người khác nói rằng mọi kết quả đều xảy ra, mỗi kết quả trong một nhánh riêng của thế giới. Lại có người thêm cho mỗi electron một vị trí, như ở @sec:ope-before-the-dot, và có người sửa quy tắc 5 đi một chút. Về nguyên tắc, ý cuối cùng này thử được, và người ta đang thử với những phân tử ngày càng lớn.

Với hoá học trong tập này, chuyện ấy không làm gì khác đi. Tất cả các nhóm này tính ra cùng một độ dài cho liên kết của H₂.

Còn một giới hạn nữa. Các quy tắc này không biết gì về thuyết tương đối, và ánh sáng chỉ đi vào từ bên ngoài. Ở Chương 5, bạn sẽ thấy với hydrogen thì sai số nhỏ đến đâu. Với các nguyên tử nặng như vàng (gold) thì nó lớn, và Q8 nói về điều đó.

::: check chk:ope-rules
1. Hãy gọi tên quy tắc đứng sau mỗi câu. (a) "Ở mức 3, vị trí 1/3 luôn trống." (b) "Trong 100 cái hộp, 64 hộp cho mức thứ hai." (c) "Trạng thái này ngày mai trông vẫn thế."
2. Một người bạn muốn thêm quy tắc "electron lúc nào cũng ở một chỗ nào đó". Đó có phải là một trong sáu quy tắc không, có suy ra được từ chúng không, hay trái với chúng?
3. Chương 2 đã dùng những quy tắc nào mà không nói ra?
:::
