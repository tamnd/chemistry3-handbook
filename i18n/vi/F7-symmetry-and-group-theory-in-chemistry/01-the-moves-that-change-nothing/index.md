---
title: Những phép không làm thay đổi gì
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/index.md
source_hash: af5fc2ca
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:kal-opening {fig=f7-01-opening-cup-plate-pencil width=1}
Ba đồ vật cho một trò chơi. Một người bạn quay một trong ba thứ khi bạn đang nhắm mắt. Với thứ nào thì bạn phát hiện được?
:::

Đây là trò chơi cho hai người. Trên bàn có cái cốc, cái đĩa và cây bút chì sáu cạnh. Bạn nhắm mắt lại. Người bạn kia quay một thứ ngay tại chỗ, hoặc để nguyên. Rồi bạn mở mắt và nói xem thứ ấy đã bị quay hay chưa.

Với cái cốc, lần nào bạn cũng thắng, vì cái quai để lộ hết. Với cái đĩa, bạn không bao giờ thắng. Đĩa trắng và tròn, quay đi rồi thì vẫn là cái đĩa. Cây bút chì đứng thẳng trên đầu bằng, và trên thân không có chữ. Nếu bạn kia quay bút một chút, bạn thấy các cạnh đã xê dịch. Nếu bạn kia quay đúng một mặt bút, bạn chẳng thấy gì cả.

Vậy ba đồ vật khác nhau ở một điều mà bạn không cân được, cũng không lấy thước mà đo được. Làm sao gán cho điều ấy một con số? Hãy đếm xem bạn kia có mấy cách đánh lừa bạn. "Để nguyên" cũng tính, vì đó chính là cách mà bạn phải phân biệt với những cách còn lại. Cái cốc có số 1. Cây bút chì có số 6. Với cái đĩa thì đếm mãi không hết.

Bây giờ hãy nhìn sang vật thứ hai trên cùng cái bàn. Hai tấm gương phẳng ghép với nhau như hai bìa của một cuốn sách. Giữa hai gương là một tờ giấy, trên đó có một nhánh của ngôi sao, vẽ bằng mực. Mở gương 60°, bạn thấy trọn một ngôi sao sáu nhánh, như một bông tuyết. Ở 90°, đó là một chữ thập. Ở 70° thì ngôi sao gãy: phía sau bản lề, hai nhánh đứng quá xa nhau (@fig:kal-hinge). Mực thì vẫn thế trong cả ba lần. Vậy số 70 có gì không ổn?

::: figure fig:kal-three-views {fig=f7-01-three-views-snowflake width=1}
Một bông tuyết theo ba cách nhìn. Con người thấy sáu nhánh. Trong nước đá, các phân tử nước đứng thành những vòng sáu. Các kí hiệu đếm những phép của một ngôi sao sáu nhánh vẽ thật chính xác: sáu phép quay, kể cả "không làm gì", và sáu phép gương.
:::

Các phân tử cũng chơi trò chơi ấy. Bạn không thể sơn đỏ một trong ba nguyên tử hydrogen của ammonia. Một phân tử đã quay một phần ba vòng thì trong mọi phép đo đều cho kết quả y như trước. Trong tập này, bạn tìm xem từ đó suy ra được những gì. Điều ấy quyết định một phân tử có thể có lưỡng cực hay không, ánh sáng hồng ngoại tìm thấy dao động nào, và orbital nào trộn được với orbital nào. Tất cả dựng lên từ một danh sách các phép. Trong chương này, bạn học cách lập danh sách ấy, với giấy, một cái hộp và hai tấm gương trong tay.

Trước khi bắt đầu, xin nhắc một điều. Trong lời nói hằng ngày, "đối xứng" là một từ tả vẻ ngoài: vật ấy cân đối, hay đẹp, hay bên trái giống bên phải. Hãy để nghĩa ấy lại ngoài cửa. Ở đây, đối xứng là một việc mà ta *làm*, và làm xong thì không ai biết là ta đã làm.

## Mục tiêu

Sau chương này, bạn có thể:

- làm năm loại phép với mô hình trong tay;
- nói một vật có mấy phép, và tính cả "không làm gì" vào đó;
- phân biệt một phép với đường thẳng, mặt phẳng hay điểm mà tại đó ta làm phép ấy;
- nhìn góc giữa hai gương mà nói được các ảnh có khép kín không, và khép kín với những vật nào;
- làm một phép quay phản xạ theo hai bước, và thấy rằng từng bước có thể hỏng mà cả phép vẫn đúng.

## Bạn đã sẵn sàng chưa?

1. Quay một tờ giấy 90° quanh điểm không, ngược chiều kim đồng hồ. Điểm (1; 0) đi đến đâu?
2. Một tấm gương dựng đứng trên trục thứ nhất của hình vẽ. Điểm (3; 2) đi đến đâu?
3. Các phân tử nước, ammonia và methane có hình dạng gì?
4. Một phân tử methane đặt vừa vào một hình lập phương. Các nguyên tử hydrogen ở đâu?

Trả lời: Ở câu 1, điểm ấy đến (0; 1) (@der:vec-rotation). Ở câu 2, nó đến (3; −2). Gương đổi dấu một toạ độ và giữ nguyên các toạ độ khác (@sec:vec-mirror). Ở câu 3, nước gấp khúc, ammonia là một hình chóp dẹt có ba mặt bên, còn methane là một tứ diện (@fig:sha-shape-gallery). Ở câu 4, chúng nằm ở bốn trong tám đỉnh, và không có hai nguyên tử nào ở chung một cạnh của hình lập phương (@fig:sha-tetrahedron-in-a-cube). Nếu câu trả lời cuối còn mới với bạn, hãy lấy một cái hộp và đánh dấu bốn đỉnh ấy bằng bút chì. Đến @sec:kal-s4, bạn sẽ cần cái hộp này.

## Dự đoán

Một tấm bìa vuông có một mặt xanh lam và một mặt trắng. Chỗ của nó là trong một cái khung vuông trên bàn, mặt xanh ngửa lên trên. Bạn đặt được tấm bìa vào khung theo mấy cách? Rồi hãy lấy một tấm bìa xanh cả hai mặt. Bây giờ có mấy cách? Hãy viết ra hai con số. @ex:kal-card có câu trả lời.
