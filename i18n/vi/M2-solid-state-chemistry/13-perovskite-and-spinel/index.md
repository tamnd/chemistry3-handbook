---
title: Perovskite và spinel
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/index.md
source_hash: 8166e148
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pvk-opening-family-tree {fig=m2-13-opening-family-tree width=1}
Một khoáng vật của năm 1839 và vài người họ hàng. Tất cả có cùng một bộ khung gồm những hình bát diện, và mỗi chất làm một việc khác.
:::

Năm 1839, Gustav Rose mô tả một khoáng vật sẫm màu từ dãy Ural. Nó mang tên nhà khoáng vật học Lev Perovski [@wikipediaperovskite2026]. Nó là một oxide của calcium (canxi) và titanium (titan), $\ce{CaTiO3}$, và suốt một thời gian dài chỉ người sưu tập mới để ý đến.

Ngày nay *perovskite* là tên của cả một họ (@fig:pvk-opening-family-tree). Một thành viên tích điện trong các đồ điện tử quanh bạn. Một thành viên biến được ánh sáng thành dòng điện. Và một thành viên được cho là khoáng vật có nhiều nhất trên Trái Đất, dù bạn chưa bao giờ thấy nó, vì nó nằm sâu hơn 600 km dưới chân bạn.

Chúng có gì chung? Không phải các nguyên tố. Đó là một *bộ khung*: những hình bát diện giữ nhau ở mọi đỉnh, và một ion lớn trong căn phòng giữa chúng.

::: figure fig:pvk-three-views-strontium-titanate {fig=m2-13-three-views-strontium-titanate width=1}
Strontium titanate nhìn từ ba phía. Bạn thấy gì: một viên đá trong, đã được mài. Các hạt: những hình bát diện oxygen quanh titanium, và một ion strontium trong căn phòng. Kí hiệu: công thức, cạnh của ô mạng và chỗ của từng ion [@cod9006864].
:::

Trong sách giáo khoa, bộ khung này là một khối lập phương hoàn hảo. Strontium titanate (stronti titanat) ở nhiệt độ phòng đúng là như thế. Nhưng hãy nhìn thành viên đầu tiên của họ, chất đã cho cả họ cái tên. Ô mạng của nó không phải khối lập phương. Barium titanate (bari titanat) ở nhiệt độ phòng cũng không, và khoáng vật dưới sâu trong Trái Đất cũng không. Trong một danh sách mọi perovskite đã biết, chưa đến một phần mười là khối lập phương [@bartel2019].

*Vậy vì sao gần như không chất nào là khối lập phương hoàn hảo?* Đó là câu hỏi của chương. Câu trả lời nằm ở vài picômét. Nếu ion lớn quá nhỏ so với căn phòng, các hình bát diện nghiêng đi. Nếu nó to, ion bên trong hình bát diện có chỗ để di chuyển. Trường hợp đầu cho những tinh thể có chỗ nối bị gập, trường hợp sau cho những tinh thể mang điện áp.

Rồi chúng ta sang họ thứ hai, họ *spinel*. Ở đó các ion kim loại ngồi ở hai loại chỗ, và điều này giải thích loại nam châm lâu đời nhất mà con người biết.

## Mục tiêu

Sau chương này bạn có thể:

- dựng tinh thể ABX₃ từ một bộ khung rỗng, và vẽ nó theo hai cách;
- tính thừa số dung sai, và nói nó đúng được bao nhiêu lần;
- nhận ra sự nghiêng và sự dịch chỗ trong một danh sách khoảng cách;
- nói vì sao tinh thể phải mất tâm đối xứng thì mới mang được điện áp;
- viết ra những chỗ nào của một spinel được lấp, và ion nào lấp;
- tính moment từ của magnetite, và nói vì sao nó nhỏ như vậy.

## Bạn đã sẵn sàng chưa?

1. Các hình bát diện có chung mọi đỉnh và không có gì khác chung. Mỗi hình được tính bao nhiêu đỉnh, và công thức là gì?
2. Một ion ngồi ở chính giữa một khối lập phương có cạnh $a$. Điểm giữa một cạnh cách nó bao xa, và tâm một mặt cách nó bao xa?
3. Bán kính của Ca²⁺ là 100 pm khi có sáu hàng xóm và 134 pm khi có mười hai. Với một ion có mười hai hàng xóm, bạn lấy số nào?
4. Fe³⁺ spin cao có bao nhiêu electron độc thân, và Fe²⁺ có bao nhiêu?

Đây là các câu trả lời. Câu 1: ba trong sáu, vậy là MX₃. Câu 2: điểm giữa cạnh cách $a/\sqrt2$ và tâm mặt cách $a/2$. Câu 3: số cho mười hai hàng xóm. Câu 4: năm và bốn. Nếu câu nào chưa ra, hãy đọc khung của nó.

> **Các khối đa diện nối nhau.** Người ta thay mỗi ion kim loại bằng khối mà các hàng xóm của nó tạo ra. Đỉnh thuộc về hai hình bát diện được tính một nửa cho mỗi hình. Vậy $6\cdot\frac12 = 3$ (@def:hol-linked-polyhedra, @sec:hol-count-shares).

> **Bán kính tuỳ vào số hàng xóm.** Ion càng có nhiều hàng xóm thì các khoảng cách càng dài (@sec:hol-company). Mọi bán kính ở đây là của Shannon [@shannon1976; @shannonpymatgen2023], tính bằng pm.

> **Spin cao.** Fe³⁺ có năm electron d. Trong oxide, chúng lần lượt vào năm orbital d, mỗi orbital một electron, tất cả cùng một spin. Fe²⁺ có sáu, và electron thứ sáu phải ghép cặp (@def:spn-high-low).

## Dự đoán

Trong bộ khung gồm những hình bát diện có một hốc dành cho ion lớn. Trong calcium titanate (canxi titanat), ion calcium *nhỏ hơn* cái hốc ấy. Tinh thể làm gì?

- Bộ khung giữ nguyên, và ion lắc lư trong hốc của nó.
- Bộ khung vẫn thẳng, và mọi liên kết ngắn lại cho đến khi hốc vừa với ion.
- Các hình bát diện giữ nguyên cỡ và nghiêng đi.

Hãy viết một trong ba ý ra, kèm một lí do. Ở @sec:pvk-lean, bạn so sánh nó với các vị trí đo được.
