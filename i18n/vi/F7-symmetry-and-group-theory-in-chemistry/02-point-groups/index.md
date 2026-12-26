---
title: Nhóm điểm
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/index.md
source_hash: 47a43448
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:knd-drawer {fig=f7-02-opening-drawer-of-models width=1}
Một ngăn kéo có bốn mươi mô hình. Có người đã xếp chúng theo màu. Những con số nhỏ là để dành cho bạn: đến cuối chương, mô hình nào cũng có một ô.
:::

Một bảo tàng khoa học có một ngăn kéo đựng bốn mươi mô hình phân tử. Tuần trước một người giúp việc đã dọn lại và xếp mô hình theo màu: những cái nhiều màu đỏ vào một góc, những cái có quả cầu xanh lá vào góc khác. Trông gọn gàng, nhưng chẳng để làm gì. Người khách tiếp theo hỏi "tất cả những phân tử quay được một phần ba vòng", và thế là phải lấy cả bốn mươi cái ra lần nữa.

Hãy làm một ngăn kéo tốt hơn. Trong đó có nhiều ô, và mỗi mô hình nằm trong đúng một ô. Hai mô hình chỉ được chung ô khi chúng có cùng một danh sách phép, theo nghĩa của @def:kal-move. Bạn có thể viết trọn danh sách cho từng mô hình. Với methane, danh sách dài 24 dòng, và với quả cầu sáu mươi nguyên tử carbon là 120 dòng. Hẳn phải có cách ngắn hơn.

Có cách ấy thật. Bạn hỏi vài câu, luôn theo cùng một thứ tự, và dừng lại ngay khi đã rõ là ô nào. Phần lớn trong bốn mươi mô hình cần chưa đến sáu câu. Câu đầu tiên quan trọng nhất, vì một câu đầu tốt sẽ cho các trường hợp khó đi riêng ngay lập tức. Nếu là bạn, bạn sẽ hỏi câu nào trước?

Đây là vài kết quả để bạn nếm thử. Boron trifluoride phẳng và có bốn nguyên tử. Phosphorus pentafluoride là một hình lưỡng chóp và có sáu nguyên tử. Cả hai nằm chung một ô. Một viên gạch và một phân tử ethene nằm chung một ô. Nước và sulfur tetrafluoride cũng vậy. Còn hai dạng của ethane, cùng những nguyên tử ấy và cùng những liên kết ấy, lại nằm ở hai ô khác nhau.

::: figure fig:knd-three-views {fig=f7-02-three-views-benzene width=1}
Benzene trong ba góc nhìn. Một cái chai đậy kín trong phòng thí nghiệm, vòng của phân tử, và 24 phép của nó trong một dòng. Chai luôn đậy kín. Nhãn chai cảnh báo rằng chất lỏng này rất dễ bắt lửa và hơi của nó độc. Benzene làm tăng nguy cơ ung thư máu [@ncibenzene2024].
:::

Tên của một ô thì ngắn, chẳng hạn $\mathrm{D_{6h}}$ cho benzene, mà chứa cả danh sách đầy đủ. Các chương sau đọc được nhiều điều từ cái tên ấy: phân tử có thể có lưỡng cực không, phổ của nó có bao nhiêu dải, orbital nào trộn với nhau. Vì vậy cái tên đáng để ta cẩn thận một chút. Trong chương này, bạn học cách tìm ra tên với một mô hình trong tay, và học cách nói mỗi chữ trong tên có nghĩa gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm trục chính của một phân tử, kể cả khi có nhiều trục tranh nhau;
- cầm một mô hình đi qua sáu câu hỏi và dừng đúng chỗ;
- tìm các trục vuông góc với trục chính, những trục mà trên giấy phần lớn mọi người bỏ sót;
- nói mỗi chữ và mỗi số trong một cái tên như $\mathrm{D_{3h}}$ có nghĩa gì, và tên ấy ứng với bao nhiêu phép;
- nói xem một nguyên tử bị thay, hoặc một tinh thể, làm gì với danh sách phép.

## Bạn đã sẵn sàng chưa?

1. Năm loại phép là những loại nào?
2. Ammonia có bao nhiêu phép, và là những phép nào?
3. Hai gương làm thành góc 60°. Làm phép gương này rồi phép gương kia thì được phép quay nào?
4. $\ce{BF3}$, $\ce{PF5}$, $\ce{SF6}$ và $\ce{BrF5}$ có hình dạng gì?

Trả lời: Ở câu 1, đó là không làm gì, phép quay, phép gương, phép nghịch đảo và phép quay phản xạ (@sec:kal-five). Ở câu 2, có sáu phép: $E$, hai phép quay và ba phép gương (@ex:kal-ammonia-six). Ở câu 3, đó là phép quay 120° (@prop:kal-two-mirrors). Ở câu 4, đó là tam giác phẳng, lưỡng chóp tam giác, bát diện và hình chóp đáy vuông (@fig:sha-shape-gallery). Nếu câu cuối còn mới với bạn, hãy đọc @sec:forty-molecules trước, vì bốn mươi phân tử của chương này chính là bốn mươi phân tử ở đó.

## Dự đoán

Methane có bốn nguyên tử hydrogen. Hãy thay một, hai, ba hoặc cả bốn nguyên tử ấy bằng chlorine. Bạn được $\ce{CH3Cl}$, $\ce{CH2Cl2}$, $\ce{CHCl3}$ và $\ce{CCl4}$. Trong bốn chất ấy, chất nào có nhiều phép nhất và chất nào có ít phép nhất? Hãy viết ra thứ tự mà bạn đoán. Câu trả lời ở @sec:knd-replace.
