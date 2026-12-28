---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/summary.md
source_hash: 9d37c24c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bàn tay đặt trên chín con số ở cuối một cuốn sách. Bạn đã viết ra chúng mà không nhìn: từ sáu phép, từ các tổng của hai mũi tên, và từ quy tắc các hàng vuông góc với nhau. @fig:chr-summary có cả con đường trên một trang.

::: figure fig:chr-summary {fig=f7-06-summary-build-a-table width=1}
Cách lập một cái bảng và cách thử lại nó. Bốn dụng cụ ở bên trái, hai phép thử ở bên phải.
:::

1. *Mọi thứ chỉ xử sự theo vài cách.* Một mũi tên nằm trên trục, một bánh xe quay quanh trục và một cặp mũi tên nằm ngang cho ba hàng của ammonia (@sec:chr-three-things). Một hàng là một cách xử sự, một cột là một phép, và con số cho biết xảy ra chuyện gì (@def:chr-table).
2. *Mỗi phép đều để yên trung bình trên mọi phép* (@der:chr-mean-is-fixed). Cái gì không đứng yên thì bị xoá sạch (@prop:chr-mean-is-zero). Điều này đã được chứng minh cho mọi nhóm.
3. *Vì thế mọi hàng, trừ hàng toàn số 1, cộng lại bằng không*, nếu bạn đếm các phép chứ không đếm các lớp (@pit:chr-classes-count).
4. *Các hàng vuông góc với nhau, và mỗi hàng dài $\sqrt h$* (@prop:chr-right-angles). Với ammonia, bạn đã kiểm tra bằng tay. Với mọi nhóm, phần chứng minh ở trang không bắt buộc, chỉ còn một chỗ hổng đã được gọi tên ở đó.
5. *Có bao nhiêu lớp thì có bấy nhiêu hàng, và bình phương của cột thứ nhất cộng lại bằng $h$* (@prop:chr-squares-add-to-h). Điều này ta nêu ra, và đã kiểm tra cho mười lăm bảng.
6. *Tên của các hàng phụ thuộc vào các trục.* Phân tử thì không (@prop:chr-axes-first).

Bây giờ cái bảng đã là một dụng cụ làm xong. Dùng nó để làm gì? Hãy lấy một bộ lớn bất kì, chẳng hạn cả 36 mũi tên của benzene. Chương 7 cho thấy vài cái tổng nói cho bạn biết trong đó có những hàng nào, và mỗi hàng mấy lần.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $\frac{1}{h}\sum_R \mathsf{D}(R)\,\mathbf{v}$ | phần của $\mathbf{v}$ không bị phép nào làm thay đổi | với nhóm có số phép hữu hạn thì lúc nào cũng dùng được |
| $\sum_R \chi(R) = 0$ | phép thử đầu tiên cho một hàng | với hàng toàn số 1: ở đó tổng là $h$ |
| $\sum_R \chi'(R)\,\chi(R) = 0$ | tìm một lỗi in hoặc một số còn thiếu | nếu mỗi lớp chỉ được đếm một lần thay vì theo cỡ của nó |
| $\sum_R \chi(R)^2 = h$ | thử xem một bộ có đúng là không cắt được không | với những cặp như trong $\mathrm{C_3}$, chừng nào chỉ dùng số thực |
| $n_1^2 + n_2^2 + \dots = h$ | cột thứ nhất, trước khi bạn bắt đầu | cũng với những cặp ấy |
| g: lặp lại, u: nhân −1 | bảng của một nhóm có tâm, lấy từ một nửa của nó | nếu không có tâm |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $h$ | số phép của một nhóm | @sec:chr-mean |
| $\sum_R$ | tổng trên mọi phép, và $E$ là một trong số đó | @sec:chr-mean |
| $R_z$ | chuyển động quay quanh $z$, xem như một thứ mà các phép tác động lên | @sec:chr-three-things |
| $\mathrm A$, $\mathrm B$, $\mathrm E$, $\mathrm T$ | các hàng có một, một, hai và ba hướng | @sec:chr-names |
| g, u | dấu đối với tâm, + hoặc − | @sec:chr-one-more-sign |
| một dấu phẩy, hai dấu phẩy | dấu đối với gương $\sigma_\mathrm{h}$, + hoặc − | @sec:chr-names |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời các câu này. Trong ngoặc là mục để bạn xem lại.

1. Ba thứ nào trong ammonia cho ba hàng của nó? (@sec:chr-three-things)
2. Vì sao một mũi tên trong mặt phẳng biến mất, nếu bạn cộng nó với các ảnh của nó sau hai lần quay 120°? (@sec:chr-mean)
3. Quy tắc nào về bảng các phép đỡ cả phần chứng minh về trung bình? (@sec:chr-why-mean)
4. Bốn dụng cụ để lập một cái bảng là gì? (@sec:chr-four-tools)
5. Thêm một dấu thì làm sao một cái bảng to gấp đôi? (@sec:chr-one-more-sign)
6. Hai cuốn sách đặt cho cùng một chuyển động của nước hai cái tên. Bạn so cái gì trước? (@sec:chr-axes-first)
