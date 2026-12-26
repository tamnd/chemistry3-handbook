---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/summary.md
source_hash: 1d13f64f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã hỏi xin một phép cho thấy đủ bốn tư thế của một tấm nệm. Câu trả lời nằm trong một cái bảng mười sáu ô. @fig:mtb-summary có bảng của ammonia cùng mọi điều mà chương này tìm thấy trong đó.

::: figure fig:mtb-summary {fig=f7-04-summary-six-moves-one-table width=1}
Một bảng, ba lớp, sáu nhóm con. Ở giữa là ba mươi sáu ô, bên trái là các lớp, bên phải là các nhóm con.
:::

1. *Hai phép cho một phép.* $QR$ nghĩa là trước $R$, sau $Q$ (@def:mtb-product). Hãy đọc kết quả trên tấm bìa. Các chỗ ở yên trên bàn, còn các chữ thì đi.
2. *Đủ mọi phép của một vật là một nhóm* (@def:mtb-group). Tập hợp ấy khép kín, có một phép không làm gì, phép nào cũng có đường về, và dấu ngoặc không quan trọng. Vì thế mỗi phép đứng đúng một lần trong mỗi hàng và mỗi cột của bảng (@prop:mtb-each-once).
3. *Thứ tự có quan trọng không là câu hỏi cho từng cặp.* Ở ammonia, nó không quan trọng trong 18 trên 36 ô (@sec:mtb-order-counts).
4. *Nhóm con là một nhóm nằm trong một nhóm,* và bậc của nó là ước của bậc cả nhóm (@der:mtb-lagrange). Bậc của một phép cũng vậy. Tấm nệm không có phép nào bậc 4.
5. *Một lớp chứa những phép trông như nhau khi nhìn từ những phía khác nhau* (@def:mtb-class). Ammonia có ba lớp: $E$, hai phép quay, ba phép gương. Số phép của một lớp cũng là ước của bậc của nhóm (@der:mtb-class-size). Lớp không phải là nhóm con.

Bạn vừa tháo rời sáu phép mà không dùng con số nào, ngoài những số để đếm. Ở Chương 5, mỗi phép trở thành một ô vuông chứa số. Các bảng sẽ ra vẫn như thế, và các lớp sẽ lộ diện trong chỉ một con số.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $QR$: trước $R$, sau $Q$ | đọc và viết mọi cái bảng | trong những sách theo cách viết kia |
| $(QR)^{-1} = R^{-1}Q^{-1}$ | đường về của hai phép | không bao giờ |
| $h = m\,g$ | chứng tỏ một nhóm con bậc $g$ không thể có | nó không bao giờ chứng tỏ rằng một nhóm con là có |
| $QRQ^{-1}$ | phép $R$ nhìn từ phía khác | để thử xem có cùng lớp không, khi $Q$ không phải là phép của phân tử |
| số phép của lớp $= h/n$ | độ lớn của lớp, tính từ số phép đổi chỗ được với một phép của lớp | không bao giờ |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $QR$ | tích: phép cho cùng kết quả như $R$ rồi $Q$ | @sec:mtb-places |
| $R^{-1}$ | đường về của $R$ | @sec:mtb-four-rules |
| $\sigma_1$, $\sigma_2$, $\sigma_3$ | các phép gương qua chỗ 1, 2, 3 | @sec:mtb-places |
| $h$, $g$ | số phép của một nhóm và của nhóm con của nó | @sec:mtb-lagrange |
| $n$ | số phép đổi chỗ được với $R$ | @sec:mtb-class-size |
| $2C_3$, $3\sigma_\mathrm{v}$ | một lớp có hai phép quay, một lớp có ba phép gương thẳng đứng | @sec:mtb-classes |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời các câu này. Trong ngoặc là mục để bạn xem lại.

1. Trong $\sigma_1C_3$, phép nào làm trước, và số 1 là của cái gì? (@sec:mtb-places)
2. Một danh sách phép có hai gương ở 60° và $E$. Vì sao danh sách này sai? (@sec:mtb-four-rules)
3. Trong một hàng của bảng, có một phép đứng hai lần. Bạn tìm ô sai bằng cách nào? (@sec:mtb-each-once)
4. Vì sao tấm nệm không có phép nào tốt nhất, còn tấm bìa vuông thì có? (@sec:mtb-mattress)
5. Vì sao một nhóm 12 phép không thể có nhóm con 5 phép? (@sec:mtb-lagrange)
6. Vì sao các gương của ammonia nằm trong một lớp, còn các gương của nước nằm trong hai lớp? (@sec:mtb-walk-round)
