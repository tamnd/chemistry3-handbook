---
title: Mỗi phép là một ma trận
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/index.md
source_hash: c4296c32
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mtx-opening {fig=f7-05-opening-four-numbers width=1}
Một bức ảnh, và những gì điện thoại làm với nó bằng bốn con số. Hai bộ số đầu thì nhìn hình là đọc ra được. Bộ thứ ba làm gì với khuôn mặt?
:::

Bạn chụp một bức ảnh, và cái đầu nằm ngang. Chạm một cái, bức ảnh đứng thẳng lên. Một bức ảnh 4000 nhân 3000 điểm ảnh có mười hai triệu điểm, và điểm nào cũng đi đến một chỗ mới. Làm sao điện thoại biết phải đi đâu?

Muốn làm việc này, nó không cần biết cái đầu là gì. Nó có bốn con số. Với một điểm nằm cách tâm $x$ về bên phải và $y$ lên phía trên, nó làm hai phép tính nhỏ: $x$ mới bằng số thứ nhất nhân $x$ cộng số thứ hai nhân $y$, còn $y$ mới bằng số thứ ba nhân $x$ cộng số thứ tư nhân $y$. Rồi nó lấy điểm tiếp theo và làm lại y như thế với cũng bốn số ấy, mười hai triệu lần.

Với phép quay một phần tư vòng, bốn số là 0; −1; 1; 0. Với phép gương đổi trên với dưới, bốn số là 1; 0; 0; −1. Bây giờ có người đưa cho bạn 0,8; −0,6; 0,6; 0,8. Khuôn mặt có quay không? Có bị soi gương không? Có dài ra hay hẹp lại không? Bạn có thể lấy bút chì và thử vài điểm. Đến cuối mục đầu tiên, bạn sẽ thấy câu trả lời chỉ bằng cách nhìn vào bốn số.

::: figure fig:mtx-three-views {fig=f7-05-three-views-water-matrices width=1}
Một cốc nước, một phân tử nước, và bốn phép của nó viết thành những ô vuông chứa số. Các phép ở Chương 4 là việc của bàn tay. Các phép ở đây là việc của bút chì hoặc máy tính.
:::

Một ô vuông chứa số gọi là ma trận, và bạn đã biết nó từ Tập F1. Ở đó, một ma trận làm dung dịch đường già đi và quay một phân tử. Trong chương này, mỗi phép của một phân tử có một ma trận. Khi đó "làm phép này, rồi làm phép kia" trở thành "nhân hai ma trận", và cái bảng của Chương 4 hiện ra nhờ tính toán.

Nhưng tại sao bạn lại cần điều đó? Bạn đã có tấm bìa, mà tấm bìa thì không bao giờ nhầm dấu. Có hai lí do. Người ta có thể hỏi một phân tử nhiều hơn một câu. Các nguyên tử của nó đi đâu? Những mũi tên cho biết mỗi nguyên tử rung thế nào thì đi đâu? Một orbital biến thành gì? Với mỗi câu hỏi, cũng sáu phép ấy có những ma trận khác nhau, có cái bốn số, có cái tám mươi mốt số, và tấm bìa không cho thấy chúng. Còn lí do thứ hai là một điều bất ngờ. Trong tất cả các số ấy, cuối cùng bạn chỉ cần vài số: mỗi lớp phép một tổng. Bạn tìm được nó mà không cần viết ma trận ra.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết ma trận của một phép quay, một phép gương và một phép quay phản xạ, bằng cách hỏi ba mũi tên đi đâu;
- kiểm tra bằng số một ô trong bảng các phép;
- viết ma trận của một phép cho những nguyên tử đổi chỗ cho nhau, và cho những mũi tên trên các nguyên tử;
- tìm tổng đường chéo của một ma trận lớn mà không cần viết nó ra;
- nói vì sao tổng này như nhau cho mọi phép của một lớp;
- nói một bộ ma trận tách ra thành các khối nghĩa là gì, và tìm các khối cho những nguyên tử của ammonia.

## Bạn đã sẵn sàng chưa?

1. Ma trận có các hàng (2; 0) và (0; 1) làm gì với các mũi tên (1; 0) và (0; 1)?
2. Các hàng (0; −1) và (1; 0) đứng cạnh mũi tên (3; 1). Kết quả là gì?
3. $\mathsf{N}\mathsf{M}$ là tích của hai ma trận. Ma trận nào làm việc trước?
4. $\sigma_1C_3$ là phép nào của ammonia? Còn $C_3\sigma_1$?
5. Những phép nào của ammonia nằm trong cùng một lớp?

Trả lời: Ở câu 1, mũi tên thứ nhất trở thành (2; 0), còn mũi tên thứ hai đứng yên. Các cột cho biết điều đó (@def:eig-matrix). Ở câu 2, kết quả là (−1; 3). Ở câu 3, đó là $\mathsf{M}$, ma trận đứng cạnh mũi tên (@def:eig-product). Ở câu 4, đó là $\sigma_2$ và $\sigma_3$ (@ex:mtb-turn-then-mirror). Ở câu 5, $E$ đứng một mình, hai phép quay là một lớp, và ba phép gương là một lớp (@ex:mtb-classes-of-ammonia).

## Dự đoán

Ba nguyên tử hydrogen nằm ở các chỗ 1, 2 và 3. Có một phép đổi chỗ nguyên tử ở 2 với nguyên tử ở 3, và để nguyên tử ở 1 nằm yên. Phép này viết được thành một ô vuông có ba hàng và ba cột, tất cả là chín số. Trong chín số ấy, có bao nhiêu số bằng không? Hãy viết ra điều bạn đoán trước khi đọc tiếp. Câu trả lời ở @ex:mtx-three-atoms.
