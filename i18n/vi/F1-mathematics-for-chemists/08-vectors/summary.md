---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/08-vectors/summary.md
source_hash: 8c17cdb2
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ một nguyên tử oxygen của nước đá đến nguyên tử kế tiếp là bao xa? Tệp cho ba con số với mỗi nguyên tử, và định lí Pythagoras đã làm ra từ chúng hai khoảng cách sai. Các con số thì đúng. Điều còn thiếu là góc giữa các trục. @fig:vec-chapter-map có bốn câu hỏi mà bây giờ bạn hỏi được một danh sách toạ độ.

::: figure fig:vec-chapter-map {fig=f1-08-chapter-map width=1}
Bốn câu hỏi cho một danh sách toạ độ, và cái tích hoặc cái dấu trả lời mỗi câu.
:::

- *Mũi tên.* Một liên kết là vị trí của điểm cuối trừ đi vị trí của điểm đầu. Các mũi tên cộng theo từng thành phần, còn các độ dài thì không cộng được. Nếu tổng của các lưỡng cực liên kết bằng không thì phân tử không có lưỡng cực.
- *Độ dài và góc.* Nhân các thành phần theo từng cặp rồi cộng lại. Một mũi tên với chính nó cho bình phương độ dài của nó. Hai mũi tên cho côsin của góc giữa chúng, nếu cả hai bắt đầu ở cùng một nguyên tử.
- *Bốn cái que.* Bình phương của một tổng không bao giờ âm. Vậy không có bốn hướng nào có mọi góc rộng hơn 109,47°.
- *Mặt phẳng.* Tích có hướng vuông góc với cả hai mũi tên, và độ dài của nó là một diện tích. Bóng của một liên kết trên nó cho biết một nguyên tử lệch khỏi mặt phẳng bao nhiêu.
- *Độ xoắn.* Bốn nguyên tử trong một chuỗi có một góc nhị diện kèm theo dấu. Các độ dài và các góc không chứa nó.
- *Tinh thể.* Các con số trong một tệp tinh thể là phần của ba cạnh. Khi các cạnh nghiêng, bình phương của khoảng cách có thêm một số hạng cho mỗi cặp cạnh nghiêng.
- *Quay và soi gương.* Cả hai giữ nguyên mọi độ dài và mọi góc. Phép quay giữ nguyên dấu của tích hỗn tạp, còn tấm gương đổi dấu của nó.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------- | ------------ | ------------------------------ |
| $x = r\cos\alpha$, $y = r\sin\alpha$ | @eq:vec-components | hai trục vuông góc với nhau, và $\alpha$ tính từ trục thứ nhất |
| $a^2 = a_1^2 + a_2^2 + a_3^2$ | @eq:vec-length | các trục vuông góc với nhau và có cùng đơn vị |
| $a_1b_1 + a_2b_2 + a_3b_3 = ab\cos\theta$ | @eq:vec-dot | cùng các trục ấy, và cả hai mũi tên bắt đầu ở một điểm |
| $\cos\theta = -\frac13$ | @eq:vec-methane | bốn liên kết bằng nhau đến các đỉnh của một tứ diện |
| $\lvert\mathbf{a}\times\mathbf{b}\rvert = ab\sin\theta$ | @eq:vec-cross-length | luôn luôn; hướng phụ thuộc vào thứ tự của hai mũi tên |
| $\cos\varphi = \mathbf{m}\cdot\mathbf{n}/(mn)$ | @eq:vec-dihedral | không có ba nguyên tử liền nhau nào của chuỗi nằm trên một đường thẳng; dấu là dấu của $\mathbf{a}\cdot\mathbf{n}$ |
| $d^2 = a^2(x^2 + y^2 - xy) + c^2z^2$ | @eq:vec-ice | $a = b$, góc 120° giữa chúng, $c$ vuông góc với cả hai |
| $V = (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}$ | @eq:vec-volume | luôn luôn; dấu trừ nghĩa là bàn tay kia |

Với mọi cái hộp khác, hãy lấy cả dòng có đủ ba góc, @eq:vec-metric.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\mathbf{a}$, $a$ | một mũi tên, và độ dài của nó, Å hoặc D | @sec:arrows-and-components |
| $a_1, a_2, a_3$ | các thành phần của một mũi tên trên các trục vuông góc, cùng đơn vị | @sec:arrows-and-components |
| $\mathbf{a}\cdot\mathbf{b}$ | tích vô hướng, một con số, $\text{Å}^2$ | @sec:length-and-angle |
| $\mathbf{a}\times\mathbf{b}$ | tích có hướng, một mũi tên, $\text{Å}^2$ | @sec:planes-and-twists |
| $\varphi$ | góc nhị diện, từ −180° đến +180°; cũng là góc của một phép quay | @sec:planes-and-twists |
| $x, y, z$ | trong tinh thể: phần của các cạnh, không có đơn vị | @sec:axes-that-lean |
| $a, b, c, \alpha, \beta, \gamma$ | các cạnh (Å) và các góc của cái hộp của một tinh thể | @sec:axes-that-lean |
| $T$ | tích hỗn tạp, $\text{Å}^3$ | @sec:turn-and-mirror |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Carbon dioxide có hai liên kết phân cực mà không có lưỡng cực. Tổng nào cho thấy điều đó? (@sec:arrows-and-components)
2. Từ dấu của một tích vô hướng, làm sao bạn thấy một góc có rộng hơn 90° hay không? (@sec:length-and-angle)
3. Vì sao không có bốn hướng nào tốt hơn 109,47°? Hãy nói bằng bình phương của một tổng. (@sec:length-and-angle)
4. Bạn biết ba độ dài liên kết và hai góc của một chuỗi bốn nguyên tử. Còn thiếu gì? Hai mũi tên nào cho biết điều ấy? (@sec:planes-and-twists)
5. Một tệp tinh thể ghi 1/3; 2/3; 0. Trước khi tính khoảng cách, bạn phải đọc thêm những con số nào? (@sec:axes-that-lean)
6. Hai tệp cho cùng những khoảng cách giữa mọi nguyên tử. Làm sao tìm ra chúng có phải là cùng một phân tử hay không? (@sec:turn-and-mirror)
