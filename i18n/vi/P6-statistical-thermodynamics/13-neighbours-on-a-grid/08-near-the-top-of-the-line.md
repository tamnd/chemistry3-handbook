---
title: Gần đỉnh của đường sôi
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/08-near-the-top-of-the-line.md
source_hash: 15d9f171
translator: agent:vi-2026-12
reviewed_by: ""
---

Láng giềng trung bình nói 1/2, cái lưới trong không gian nói 0,33. Hãy hỏi các con số của carbon dioxide xem bên nào đúng, và câu trả lời chắc đến đâu.

::: lab lab:nei-carbon-dioxide-near-the-top (Một số mũ từ hai khối lượng riêng) {kind=data data=P3/real-gases}

Tất cả công việc là làm với các con số. Bạn cần một máy tính bỏ túi và giấy kẻ ô, hoặc một bảng tính trên máy tính. Dưới đây là khối lượng riêng của chất lỏng và của hơi khi chúng cân bằng với nhau, theo [@nistgas2026]. Đỉnh của đường sôi ở 304,13 K.

| $T$, tính bằng K | chất lỏng, tính bằng g/cm³ | hơi, tính bằng g/cm³ |
| ---: | ---: | ---: |
| 250,03 | 1,0458 | 0,0467 |
| 280,04 | 0,8833 | 0,1219 |
| 293,16 | 0,7732 | 0,1943 |
| 300,01 | 0,6791 | 0,2687 |
| 303,17 | 0,5923 | 0,3460 |
| 303,99 | 0,5313 | 0,4054 |

1. *Dự đoán.* Từ dòng đầu đến dòng cuối, khoảng cách đến đỉnh nhỏ đi gần 400 lần. Hiệu của hai khối lượng riêng nhỏ đi bao nhiêu lần?
2. *Tính.* Với mỗi dòng, tìm khoảng cách $T_\mathrm{c} - T$ và hiệu giữa chất lỏng và hơi. Lấy logarit cơ số mười của cả hai.
3. *Vẽ.* Đặt sáu điểm lên giấy kẻ ô, logarit của khoảng cách sang phải, logarit kia lên trên. Đặt một cái thước dọc theo chúng.
4. *Ba độ dốc.* Tìm độ dốc giữa hai dòng đầu, giữa hai dòng tiếp theo, và giữa hai dòng cuối.
5. *Dời cái đỉnh.* Giả sử đỉnh ở 304,03 hoặc ở 304,23 K, lệch đi một phần mười độ. Tìm lại ba độ dốc.
6. *Đánh giá.* Bạn nói được gì về 1/2? Còn về chữ số thứ ba của số mũ?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

| Độ dốc giữa hai dòng ở | đỉnh ở 304,03 K | đỉnh ở 304,13 K | đỉnh ở 304,23 K |
| ----------------------- | ---: | ---: | ---: |
| 250 và 280 K | 0,335 | 0,336 | 0,337 |
| 293 và 300 K | 0,346 | 0,351 | 0,357 |
| 303,17 và 303,99 K | 0,219 | 0,349 | 0,452 |

Table: Các độ dốc của bài thực hành với ba vị trí của đỉnh. Một chương trình đã tính chúng, và chưa có người nào làm thử bài này.

**Một phần hai bị loại.** Với đỉnh đúng, cả ba độ dốc nằm từ 0,33 đến 0,36. Hiệu chỉ nhỏ đi 8 lần, trong khi một căn bậc hai sẽ làm nó nhỏ đi 20 lần. Không láng giềng trung bình nào giải thích được điều này.

**Ở gần đỉnh, mọi thứ phụ thuộc vào đỉnh.** Dời nó đi một phần mười độ, và độ dốc cuối cùng chạy từ 0,22 đến 0,45. Ở xa đỉnh, cùng sai lầm ấy không gây ra gì. Những dòng nói được nhiều nhất về số mũ lại là những dòng cần nhiệt kế tốt nhất. Bạn có thể lật ngược điều này: chỉ khi đỉnh ở gần 304,13 K thì các điểm cuối mới nằm trên đường thẳng của những điểm khác. Đó là một cách để *tìm* cái đỉnh.

**Điều dữ liệu không nói được.** Là 0,350 hay 0,3265? Các dòng này không đến thẳng từ một dụng cụ đo. Chúng đến từ một phương trình có nhiều số hạng, được khớp với các phép đo. Một phương trình như thế có hình dạng riêng ở gần đỉnh, và ở đó nó vẽ ra số mũ của riêng nó. Vì vậy chữ số thứ ba thuộc về phương trình cũng nhiều như thuộc về chất khí. Muốn quyết định, bạn cần những khối lượng riêng đo được trong khoảng vài phần trăm độ quanh đỉnh, và chúng tôi không tìm thấy bảng nào như thế để mở cho mọi người.
