---
title: Điện tích, orbital và những câu chuyện
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/index.md
source_hash: "3d42e73e"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn giải thích vì sao một phân tử nước kéo một hàng xóm, và bạn cần một con số: có bao nhiêu điện tích nằm trên nguyên tử oxygen của nó? Thế là bạn hỏi một chương trình. Nó tính đám mây electron một lần. Rồi nó in ra năm câu trả lời của @fig:chg-opening.

::: figure fig:chg-opening {fig=q2-11-opening-five-answers width=1}
Nước và năm câu trả lời cho một câu hỏi. Cả năm đến từ cùng một đám mây, B3LYP/6-31G* ở cực tiểu của cùng phương pháp và cùng bộ hàm ấy. Các tên gọi là tên của các quy tắc.
:::

Điện tích lớn nhất, −0,79, gấp hơn hai lần điện tích nhỏ nhất, −0,34. Máy không nhầm chỗ nào, bạn cũng không. Ngày mai bạn có thể chạy lại, trên một máy khác, và nhận được đúng năm con số ấy. Vậy thì sai ở đâu?

Chẳng có gì sai cả. Câu hỏi còn chưa xong. "Có bao nhiêu điện tích nằm trên nguyên tử" cần thêm một câu thứ hai: nguyên tử kết thúc ở đâu? Trong một phân tử không có hàng rào nào đứng giữa hai nguyên tử. Mỗi quy tắc trong năm quy tắc tự dựng một hàng rào của mình, và mỗi quy tắc đếm những gì nằm ở phía của nó. Chương này cho bạn thấy các hàng rào được dựng thế nào, và những con số nào hoàn toàn không cần hàng rào.

::: figure fig:chg-three-views {fig=q2-11-three-views-water width=1}
Ba cách nhìn về nước. Trái: một cốc nước, vẽ bằng tay. Giữa: phân tử ở dạng quả cầu và que. Phải: bản đồ của đám mây tính được trong mặt phẳng của các nguyên tử, bằng Hartree-Fock với bộ nhỏ nhất, STO-3G. Hai đường cạnh nhau khác nhau hai lần.
:::

@fig:chg-three-views có ba thứ mà bạn nên tách riêng ra. Cốc nước là thứ bạn cầm được trong tay. Các quả cầu là một hình vẽ, và ranh giới của chúng do người vẽ chọn. Tấm bản đồ là kết quả của phép tính. Hãy tìm một ranh giới trên đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được kết quả nào của một chương trình so được với một phép đo, và kết quả nào không;
- tính moment lưỡng cực từ các điện tích, và nói vì sao nó khác với moment của đám mây;
- chọn một quy tắc cho các điện tích hợp với câu hỏi của bạn;
- biến một bức tranh về các orbital thành một bức tranh khác của cùng phân tử ấy;
- viết một câu về điện tích vẫn đúng khi có người đổi chương trình.

## Bạn đã sẵn sàng chưa?

1. Một đám mây có mật độ $\rho$. Cộng nó lại trên toàn không gian thì bạn được gì?
2. Hai điện tích $+q$ và $-q$ cách nhau 100 pm, và $q$ là một điện tích nguyên tố. Moment lưỡng cực lớn bao nhiêu?
3. Các kí hiệu $\delta^+$ và $\delta^-$ trên một hình vẽ cho bạn biết gì, và không cho bạn biết gì?
4. Trong một phép tính, bạn đi từ 6-31G* sang def2-TZVP. Điều gì xảy ra với số hàm, và điều gì xảy ra với năng lượng?
5. Ma trận mật độ $\mathsf P$ có liên quan gì đến đám mây?

Các câu trả lời: số electron (@def:orb-density cho một electron trong số đó). 4,803 D (@def:sha-dipole). Chúng cho biết chiều của sự lệch, chứ không cho biết độ lớn. Số hàm tăng lên, còn năng lượng Hartree-Fock theo lệ thường thì đi xuống, vì nhiều hàm hơn thì nhiều tự do hơn. Và $\mathsf P$ nói rằng mỗi tích của hai hàm có mặt bao nhiêu trong đám mây (@def:scf-density-matrix).

## Dự đoán

Bạn lấy một bộ hàm lớn hơn. Nó mô tả đám mây tốt hơn. Năm câu trả lời của @fig:chg-opening có lại gần nhau hơn không? Hãy viết ra có hay không, kèm một lí do. Ở Mục 3 bạn có thể xem một bước đầu tiên.
