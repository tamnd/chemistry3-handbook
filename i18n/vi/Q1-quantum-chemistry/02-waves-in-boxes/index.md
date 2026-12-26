---
title: Sóng trong hộp
source: content/Q1-quantum-chemistry/02-waves-in-boxes/index.md
source_hash: e06ab67e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một cái bàn trắng có bốn cái cốc đứng thành hàng. Cốc nào cũng đựng một ít thuốc nhuộm tan trong alcohol. Cốc thứ nhất màu vàng. Cốc thứ hai tím đỏ rực rỡ. Cốc thứ ba xanh lam lục. Cốc thứ tư gần như nhạt hết màu, nhưng một máy ảnh hồng ngoại thấy nó đen như mực.

Bạn sẽ đoán đó là bốn chất khác hẳn nhau. Thế mà bốn phân tử ấy gần như một. Hai đầu của chúng giống nhau, và giữa hai đầu là một mạch nguyên tử carbon (cacbon). Ở thuốc nhuộm thứ nhất, có ba nguyên tử carbon nằm giữa hai nguyên tử nitơ (nitrogen), rồi năm, rồi bảy, rồi chín. Ngoài ra không có gì thay đổi (@fig:box-opening-four-dyes).

::: figure fig:box-opening-four-dyes {fig=q1-02-opening-four-dyes width=1}
Bốn thuốc nhuộm cùng một họ phân tử. Dưới mỗi cốc là ánh sáng mà thuốc nhuộm hấp thụ mạnh nhất, đo được [@lakehead2013, Table 7.1]. Ánh sáng cuối cùng nằm ở rìa của vùng mắt nhìn thấy. Đây là hình vẽ, không phải ảnh chụp.
:::

Vậy mạch dài hơn thì hấp thụ ánh sáng đỏ hơn. Vì sao? Không nguyên tử nào trong mạch có màu cả. Thêm hai nguyên tử carbon, và màu vàng biến mất.

Năm 1949, Hans Kuhn trả lời bằng một phép tính chỉ cần một cây thước và bốn hằng số. Ông coi mạch là một cái hộp, và các electron là những sóng ở trong đó [@kuhn1949]. Bạn đã gặp cái hộp này trong P1, và đã thấy nó gần đúng. Chương này đi thêm một bậc nữa. Ta hỏi *phương trình* nào mà sóng của electron phải tuân theo. Có phương trình rồi, bạn tìm được cả hàm sóng, không chỉ năng lượng. Bạn bỏ được những bức tường cứng, và nói được bức tường làm gì với một sóng không đủ sức vượt qua nó.

Bạn còn giải một bài toán không có công thức gọn gàng nào, chỉ bằng bút chì và một bảng hai mươi hàng. Một chương trình lớn tính các phân tử rốt cuộc cũng làm đúng như thế, chỉ là với nhiều hàng hơn.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói bằng lời mỗi số hạng của phương trình sóng làm gì, và nhìn đồ thị mà biết hàm số phải cong ở đâu;
- giải bài toán cái hộp phẳng, cho các hàm sóng đúng độ cao, và tìm xác suất ở một chỗ;
- dự đoán màu của một thuốc nhuộm từ chiều dài của nó, và nói mô hình hỏng ở đâu;
- tìm một mức của cái giếng có tường mềm, từng bước một, bằng bút chì;
- nói được cái gì đi qua một bức tường có độ cao hữu hạn, và nó giảm nhanh đến đâu;
- đếm các trạng thái của một cái vòng và một hình vuông, và nói vì sao có những trạng thái cùng năng lượng.

## Bạn đã sẵn sàng chưa?

1. Một sợi dây 60 cm buộc hai đầu, dao động với ba nửa sóng. Bước sóng dài bao nhiêu?
2. Hàm số $\sin(3x)$ có đạo hàm cấp hai. Đó là hàm nào, và ở đỉnh một ngọn đồi thì nó mang dấu gì?
3. Diện tích dưới đường $\sin^2 x$ từ 0 đến $\pi$ bằng bao nhiêu?

Đây là câu trả lời. Ở câu 1, ba nửa sóng dài 60 cm, nên bước sóng là 40 cm (@eq:orb-half-waves trong P1). Ở câu 2, đó là $-9\sin(3x)$. Ở đỉnh đồi nó âm, vì ở đó đường cong quay xuống (@eq:slo-second trong F1). Ở câu 3, đáp số là $\pi/2$. Bình phương của sin lúc trên một nửa, lúc dưới một nửa, hai bên bằng nhau, nên độ cao trung bình của nó là một nửa. Nếu câu 2 làm bạn lúng túng, hãy đọc lại @sec:slo-bend trong F1. Cả chương này sống nhờ một ý tưởng ấy.

## Dự đoán

Một electron ở mức thấp nhất của một cái hộp. Bạn kéo hộp dài gấp đôi. Năng lượng thấp nhất của nó bây giờ còn một nửa, còn một phần tư, hay vẫn như trước? Và trong cái hộp dài hơn ấy, bạn hay gặp electron nhất ở đâu? Hãy viết cả hai câu trả lời ra giấy. @sec:box-length sẽ trở lại với chúng.
