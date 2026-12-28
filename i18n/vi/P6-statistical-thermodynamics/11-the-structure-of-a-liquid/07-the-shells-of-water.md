---
title: Các lớp của nước
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/07-the-shells-of-water.md
source_hash: 15cab466
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Mục 3, một chương trình đã đếm được bốn láng giềng trong nước. Bây giờ đến lượt bạn đếm, từ các con số đo được. Và bạn sẽ tìm ra cái lạnh làm gì với nước chưa đông.

::: lab lab:rdf-shells-of-water (Đếm láng giềng của một phân tử nước) {kind=data data=P6/water-oo-2019}

Tất cả công việc là làm với các con số. Chúng đến từ tia X ở Advanced Photon Source [@benmorewater2019], cho nước ở 293 K, và cho nước ở 244 K, khi ấy vẫn còn lỏng. Mỗi lớp dày 0,01 nm. Các con số của $g(r)$ là trung bình trong lớp. "Theo ngẫu nhiên" là $4\pi r^2\rho\,\mathrm{d}r$ với 33,4 phân tử trong 1 nm³. (Ở 244 K khối lượng riêng thấp hơn 1 %. Hãy bỏ qua điều này.)

| lớp, từ, nm | theo ngẫu nhiên | $g(r)$ ở 293 K | $g(r)$ ở 244 K |
| ---: | ----: | ----: | ----: |
| 0,24 | 0,25 | 0,10 | 0,05 |
| 0,25 | 0,27 | 0,54 | 0,54 |
| 0,26 | 0,29 | 1,55 | 1,87 |
| 0,27 | 0,32 | 2,40 | 3,02 |
| 0,28 | 0,34 | 2,47 | 2,90 |
| 0,29 | 0,37 | 1,94 | 1,89 |
| 0,30 | 0,39 | 1,39 | 1,07 |
| 0,31 | 0,42 | 1,09 | 0,75 |
| 0,32 | 0,44 | 0,95 | 0,66 |
| 0,33 | 0,47 | 0,88 | 0,63 |
| 0,34 | 0,50 | 0,85 | 0,64 |
| 0,35 | 0,53 | 0,86 | 0,68 |

Table: Mười hai lớp quanh một nguyên tử oxygen của nước.

1. Chỉ nhìn hai cột $g(r)$. Ở nước nào đỉnh thứ nhất cao hơn? Bạn có nghĩ là các phân tử của nó có nhiều láng giềng hơn không?
2. Nhân các cột với nhau, từng lớp một, và cộng dồn từ trên xuống. Ghi tổng sau mỗi lớp.
3. Sau đỉnh, lớp nào của nước ấm thấp nhất, và lớp nào của nước lạnh thấp nhất? Cho đến hết lớp ấy có bao nhiêu láng giềng?
4. Bây giờ hãy dừng cả hai ở cùng một khoảng cách, sau lớp bắt đầu ở 0,32 nm. Bạn được bao nhiêu?
5. Chỉ cộng sáu lớp cuối, từ 0,30 đến 0,36 nm. Các phân tử này đứng giữa lớp láng giềng thứ nhất và lớp thứ hai. Số của chúng thay đổi ra sao?
6. Hãy nhớ lại cái hộp nước đá trong Tập S2. Trong khoảng hở này nó có bao nhiêu phân tử?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

| | 293 K | 244 K |
| ------------------------------------- | ----: | ----: |
| chiều cao của đỉnh thứ nhất | 2,5 | 3,0 |
| số láng giềng cho đến hết lớp thấp nhất | 5,2 | 4,7 |
| số láng giềng cho đến 0,33 nm | 4,4 | 4,4 |
| số phân tử từ 0,30 đến 0,36 nm | 2,7 | 2,0 |

Table: Kết quả khi tính bằng tay.

**Cái bẫy của bước 3.** Thung lũng của nước ấm phẳng đến mức khó nói nó nằm ở đâu. Lớp thấp nhất của nó hết ở 0,35 nm, và cho đến đó bạn có 5,2 láng giềng. Lớp thấp nhất của nước lạnh hết ở 0,34 nm, và ở đó bạn có 4,7. Nước ấm có nhiều láng giềng hơn chăng? Bạn chỉ dừng ở hai chỗ khác nhau mà thôi. *Lấy cùng một khoảng cách cho cả hai thì các con số gần như bằng nhau.* Các tác giả cũng nói thế: lớp thứ nhất giữ nguyên khi nước lạnh đi.

**Vậy cái gì đã thay đổi?** Khoảng hở. Khi lạnh, có ít phân tử hơn đứng giữa các lớp, và đỉnh thứ nhất nhọn hơn. Đỉnh thứ hai thì cao lên, như bạn thấy ở các vòng trong @fig:rdf-check-soft-ring. Ở cả hai nhiệt độ, một phân tử đều có bốn láng giềng, nhưng khi lạnh thì hướng của chúng được giữ đúng hơn. Nước đá không có ai trong khoảng hở.

## Bỏ qua một điều {#sec:rdf-water-density}

Chúng tôi đã bảo bạn bỏ qua sự thay đổi của khối lượng riêng. Làm thế có được không? Nó là 1,3 %. Trên 4,4 láng giềng, đó là 0,06. Câu trả lời không đổi vì nó. Hãy nói một điều như thế *trước khi* bạn bỏ qua. Nói sau thì đó là một lời bào chữa.
