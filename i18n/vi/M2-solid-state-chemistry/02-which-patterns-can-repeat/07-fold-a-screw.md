---
title: "Thực hành trên giấy: cuộn một trục xoắn"
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/07-fold-a-screw.md
source_hash: 1b167879
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên trang giấy phẳng thì khó nhìn ra một trục xoắn. Vậy hãy làm một cái cầm được trong tay. Bạn cần giấy kẻ ô vuông, bút chì và băng dính.

::: lab lab:rpt-fold-a-screw (Cầu thang từ một dải giấy) {kind=activity materials=none}
**Câu hỏi.** Các dấu nào trên dải giấy phẳng thành cầu thang nào, và hai dải nào là hai tay của cùng một cầu thang?

**An toàn.** Chỉ có giấy và băng dính. Với trẻ dưới sáu tuổi thì người lớn cắt giấy. Chưa có người nào làm thử bài này cho cuốn sách, vậy hãy cho chúng tôi biết chỗ nào không ổn.

**Trước khi bắt đầu.** Hãy đoán: nếu đưa dải của $3_1$ ra trước gương, bạn thấy dải nào?

**Cách làm.**

1. Kẻ một vùng ô vuông, rộng 12 ô và cao 24 ô. Ô 1 cm là vừa. Chừa thêm một cột ở bên phải để dán băng dính. Mười hai ô theo chiều ngang là trọn một vòng, và mười hai ô theo chiều cao là một cạnh $c$ của ô mạng.
2. Đánh số các cột từ 0 đến 11, và các hàng từ 0 đến 24, từ dưới lên.
3. Đặt các dấu đậm lên dải thứ nhất theo dòng A của bảng. Các dấu nằm ở chỗ các vạch cắt nhau. Bảng chỉ cho cạnh thứ nhất. Hãy lặp lại các dấu ấy cao hơn 12 hàng cho cạnh thứ hai.
4. Cuộn dải giấy thành ống, dấu ở mặt ngoài, sao cho cột 12 nằm lên cột 0. Dán lại.
5. Cầm ống đứng thẳng và xoay từ từ. Đi từ dấu này đến dấu kia theo lối ngắn nhất, lúc nào cũng đi lên. Bạn đi vòng sang phải hay sang trái?
6. Làm các ống khác theo cùng cách ấy. Ba người có thể chia nhau làm.
7. Soi từng ống trong gương, rồi đặt bên cạnh nó cái ống trông giống ảnh trong gương.

| Dải | Các dấu, dạng (cột, hàng) |
| ----- | ------------------------------------------------------ |
| A | (0, 0), (6, 6), (0, 12) |
| B | (0, 0), (4, 4), (8, 8), (0, 12) |
| C | (0, 0), (4, 8), (8, 4), (0, 12) |
| D | (0, 0), (2, 2), (4, 4), (6, 6), (8, 8), (10, 10), (0, 12) |
| E | (0, 0), (10, 2), (8, 4), (6, 6), (4, 8), (2, 10), (0, 12) |

**Bạn ghi lại gì.** Với mỗi dải, ghi kí hiệu $n_m$, chữ "phải", "trái" hoặc "không", và chữ cái của dải là ảnh trong gương của nó.
:::

::: figure fig:rpt-lab-fold-a-screw {fig=m2-02-lab-fold-a-screw width=1}
Dải B và dải C, để phẳng và cuộn lại. Mép trái của tờ giấy gặp vạch của cột 12. Các dấu giống như trong bảng. Các dấu nhạt trên cột 12 là các dấu của cột 0. Trên ống, những dấu và vạch nhạt nằm ở phía sau.
:::

## Chúng tôi chờ đợi gì {#sec:rpt-fold-expect}

Hãy che phần này lại cho đến khi các ống của bạn đứng trên bàn.

*Các kí hiệu.* A là $2_1$, B là $3_1$, C là $3_2$, D là $6_1$ và E là $6_5$. Không có ống thì bạn cũng tìm ra kí hiệu. Hãy lấy dấu đầu tiên cách một lần quay về bên phải, tức là 6, 4 hay 2 cột. Đọc hàng của nó rồi chia cho 12. Với dải C, đó là cột 4 và hàng 8, vậy $8/12 = 2/3$, và đó là $3_2$.

*Các tay.* B và D đi lên về bên phải, ngược chiều kim đồng hồ khi nhìn từ trên xuống. C và E đi lên về bên trái. A có hai lối ngắn nhất, mỗi phía một lối, nên nó không có tay.

*Các ảnh trong gương.* B và C là một cặp, D và E cũng vậy. A là ảnh của chính nó. Trên dải giấy phẳng, phép gương đổi cột $k$ thành $12-k$. Hãy thử với các con số của B: bạn được các con số của C.

Có một điều bạn có thể tình cờ tìm ra: trên ống D, cứ cách một dấu lấy một dấu thì được ống B. Trong trục $6_1$ có sẵn một trục $3_1$. Trong đó còn có cả một trục $2_1$. Hãy tìm nó.
