---
title: Lấp các hốc
source: content/M2-solid-state-chemistry/04-filling-the-holes/index.md
source_hash: 398e6723
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hol-opening-drawer-of-models {fig=m2-04-opening-drawer-of-models width=1}
Một ngăn kéo có ba mươi mô hình tinh thể, do chúng tôi vẽ. Hàng đầu là những quả bóng nhỏ, hàng thứ hai là những quả bóng to, hàng thứ ba là những khối có mặt phẳng. Chỉ một cái hộp còn nhãn.
:::

Ở một ngôi trường cũ nào đó có một ngăn kéo như thế này (@fig:hol-opening-drawer-of-models). Trong đó có muối mỏ, sphalerite, fluorite, rutile, corundum. Ba mươi mô hình, và phần lớn các nhãn đã mất.

Bạn có thể học thuộc ba mươi cấu trúc. Nhiều người đã làm thế, và phần lớn đã quên. Có *một* ý nào dựng nên được tất cả không?

Hãy lấy muối. Trong đầu, bạn nhấc hết các ion sodium ra khỏi tinh thể. Còn lại gì? Các ion chloride ở các đỉnh của một khối lập phương và ở giữa các mặt của nó. Bạn biết hình mẫu này. Đó là đống cam của Chương 3, chồng A B C (@sec:ccp-cube-in-stack).

Bây giờ đặt các ion sodium trở lại. Chúng đi vào đâu? Chúng nằm ở những chỗ hở giữa các quả bóng. Vậy muối là một chồng bóng lớn, với những người khách nhỏ ở trong các hốc.

Hãy làm như thế với các mô hình khác. Phần lớn đều tách ra theo cùng một cách, thành một chồng và một danh sách các hốc đã lấp. Với mỗi mô hình chỉ còn hai câu hỏi. Chồng nào? Hốc nào?

::: figure fig:hol-three-views-fluorite {fig=m2-04-three-views-fluorite width=1}
Fluorite qua ba cách nhìn. Bạn thấy gì: một viên đá màu tím có tám mặt phẳng. Các hạt làm gì: ion calcium (canxi) ở các đỉnh và các mặt của một khối lập phương, và tám ion fluoride (florua) ở bên trong. Kí hiệu nói gì: công thức, cạnh của ô mạng [@cod2300449], và một câu đủ để dựng nên tinh thể.
:::

Chương này dạy hai câu hỏi ấy qua mười cấu trúc. Rồi nó hỏi một điều khó hơn. *Vì sao* một ion ở trong hốc này mà không ở trong hốc kia? Có một quy tắc nổi tiếng cho chuyện đó, gần một trăm năm tuổi. Bạn sẽ tự suy ra các con số của nó từ hai hình tam giác, rồi bạn sẽ thấy nó đúng được bao nhiêu lần.

## Mục tiêu

Sau chương này bạn có thể:

- tìm hai loại hốc trong một chồng, và đếm chúng mà không đếm hai lần;
- gọi tên mười cấu trúc theo chồng và theo các hốc đã lấp;
- tính người khách lớn nhất còn vừa, và nói khi nào thì dùng được quy tắc cũ về kích thước;
- mô tả một tinh thể bằng những khối đa diện có chung đỉnh, cạnh hay mặt, và suy ra công thức từ những phần chung ấy;
- nhìn hình vẽ mà nói một tinh thể tách ra ở đâu;
- lấy khoảng cách từ các tệp, và dùng chúng để thử bán kính của các ion.

## Bạn đã sẵn sàng chưa?

1. Một lớp mang chữ A, lớp tiếp theo mang chữ B. Lớp thứ ba có thể mang hai chữ nào, và hai chồng ấy tên là gì?
2. Đồng có cạnh 361,5 pm và bán kính 127,8 pm. Các nguyên tử của nó chạm nhau dọc theo đường nào?
3. Một ô mạng có cạnh $a$. Một nguyên tử nằm ở $(0,0,0)$ và một ở $(\frac14,\frac14,\frac14)$. Chúng cách nhau bao xa?
4. Một nguyên tử nằm ở giữa một cạnh của ô mạng. Phần nào của nó thuộc về ô mạng?

Đây là các câu trả lời. Câu 1: chữ A cho chồng lục phương, chữ C cho chồng lập phương. Câu 2: dọc theo đường chéo của một mặt. Câu 3: $\frac{\sqrt3}{4}a$. Câu 4: một phần tư. Nếu câu nào chưa ra, bạn hãy đọc ô của câu ấy.

> **Chồng và chữ cái.** Một lớp khít có hai bộ chỗ trũng, và lớp tiếp theo chỉ dùng được một bộ. A B A B là sự xếp chặt lục phương, A B C A B C là sự xếp chặt lập phương (@def:ccp-stacking). Trong chồng lập phương có một khối lập phương với bóng ở các đỉnh và ở giữa các mặt.

> **Khoảng cách trong khối lập phương.** Trừ các toạ độ cho nhau, nhân với cạnh, rồi dùng định lí Pythagoras: $a\sqrt{x^2+y^2+z^2}$ (xem @eq:cub-length).

> **Đếm theo phần.** Một nguyên tử ở trong ô mạng tính là 1, ở trên mặt là $\frac12$, trên cạnh là $\frac14$, ở đỉnh là $\frac18$.

> **Bán kính của một ion.** Cái đo được là khoảng cách giữa hai ion. Người ta cắt nó thành hai bán kính theo một quy ước: oxide có sáu hàng xóm được nhận 140 pm, và mọi số khác suy ra từ đó (@der:pul-ionic-radii cho thấy một cách cắt cũ hơn).

## Dự đoán

Sáu quả bóng bằng nhau, bán kính 1, chạm vào nhau: ba quả làm thành tam giác ở dưới, ba quả làm thành tam giác quay ngược ở trên. Ở giữa có một cái hốc. Quả bóng lớn nhất đặt vừa vào đó mà không đẩy sáu quả kia ra thì to bao nhiêu?

- bán kính 0,1
- bán kính 0,4
- bán kính 0,7

Hãy viết ra một trong ba số và một lí do. Ở @sec:hol-two-triangles bạn so nó với một phép tính, và ở @sec:hol-lab-expect với những viên đất nặn.
