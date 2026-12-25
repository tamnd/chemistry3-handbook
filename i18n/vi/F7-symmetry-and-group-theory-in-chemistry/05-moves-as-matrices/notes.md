---
title: Ghi chú
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/notes.md
source_hash: a864bac0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Dành cho thầy cô

::: note {for=teachers}
Hãy bắt đầu bằng bốn con số của @fig:mtx-opening và một cây bút chì. Cho mỗi học sinh đưa hai điểm đi qua bộ số thứ ba, trước khi có ai nói chữ "ma trận". Khi đó câu hỏi "mũi tên mới dài bao nhiêu?" sẽ đến từ chính lớp học.

Khó khăn thứ nhất là hàng và cột. Đừng đưa ra một quy tắc để học thuộc. Lần nào cũng hãy hỏi to "$x$ đi đâu?", và viết câu trả lời lên bảng *từ trên xuống*. Bài thực hành @lab:mtx-graph-paper-turns cho thấy lỗi này ngay, vì tam giác quay sang phía sai. Khung an toàn của nó cũng dùng cho lớp học. Chưa có người nào làm thử bài ấy.

Khó khăn thứ hai là một phép có nhiều ma trận. Trong cả tiết học, hãy viết những thứ mà ma trận tác động lên đầu các cột ($x$, $y$, hoặc H1, H2, H3) của mọi ô vuông bạn vẽ. Nếu lớp chưa biết cosin, có thể dạy trước phần các nguyên tử với những số không và số một. Khi đó @ex:mtx-three-atoms, @sec:mtx-trace và @sec:mtx-stay-or-go là một tiết học.

Nếu bạn chỉ cần những gì Chương 6 cần, hãy lấy mệnh đề @prop:mtx-stay-or-go và chữ *khối*. Phần chứng minh về vết có thể để sau. Đi tìm một đường thẳng trong @fig:mtx-cut là một cách kết thúc hay, vì ai cũng làm được bằng thước kẻ trên một hình vẽ.
:::

## Các con số từ đâu ra

- *Các ma trận.* Một chương trình của chúng tôi có các phép của mỗi phân tử dưới dạng ma trận trong không gian. Mọi ma trận của chương này đều đọc từ đó, và mỗi hình tự tính ma trận của mình. Bảng của ammonia được làm bằng ba cách: bằng các ma trận cho $x$, $y$ và $z$, bằng các ô vuông có số không và số một cho ba nguyên tử, và bằng cách theo dõi các chữ trên một tấm bìa. Cả ba khớp nhau.
- *Các tổng.* Các tổng cho những mũi tên trên mọi nguyên tử được tìm hai lần: một lần từ các ma trận đầy đủ, lớn nhất là 36 hàng cho benzene, và một lần bằng "số nguyên tử ở lại, nhân tổng cho ba mũi tên".
- *Các bộ có một hàng.* Chương trình đã thử mọi cách chọn +1 và −1 cho ammonia và cho nước.
- *Bức ảnh.* Cỡ 4000 nhân 3000 điểm và độ nghiêng 8° là một ví dụ.
- *Không có nguồn nào khác.* Chương này không cần nguồn nào. Tích của các ma trận, phép quay, phép gương và thể tích lấy từ Tập F1.
- *Chưa tìm được.* Chúng tôi không biết nghiên cứu nào về hai lỗi "mỗi phép có một ma trận" và "ma trận dời các trục".

## Chương này dẫn đến đâu

Chương 6 hỏi về mọi bộ không cắt được nữa, và xếp các tổng của chúng vào một cái bảng. Chương 7 cắt được mọi bộ lớn, và chỉ cần những tổng này. Chương 8 lấy chín mũi tên của nước và tìm ra nó rung thế nào. Giá trị riêng và việc xoay trục nằm ở Tập F1, còn các ma trận lớn cho dao động thì ở Tập P5 và Tập Q2. Chứng minh rằng những ý này đúng cho mọi nhóm nằm ở tập math3:A3.

## Hãy trò chuyện

1. Một chương trình sửa ảnh có thanh trượt cho độ nghiêng mà không có thanh trượt "kéo dài sang phải". Với thanh thứ hai, bốn con số sẽ là gì? Chương trình có nên báo cho bạn biết không?
2. Ma trận của một phép thay đổi theo các trục, còn bản thân phép ấy thì không. Bạn có biết những thứ khác thay đổi theo cách ta viết chúng ra, dù chẳng có gì xảy ra không?
3. Tổng đường chéo vứt đi phần lớn các con số. Vì sao biết ít hơn lại có thể tốt?
