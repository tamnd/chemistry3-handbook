---
title: Bảng nhân
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/index.md
source_hash: 38f0bcd7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mtb-opening {fig=f7-04-opening-mattress width=1}
Một tấm nệm nằm trong khung giường theo bốn cách. Cái chấm được khâu vào một góc ở một mặt, để bạn phân biệt được bốn cách ấy. Vòng rỗng nghĩa là cái chấm nằm ở mặt dưới.
:::

Tấm nệm dần dần trũng xuống ở chỗ bạn nằm. Để nó mòn đều, bạn muốn nó nằm ở mỗi tư thế trong bốn tư thế một thời gian như nhau. Mỗi năm hai lần, bạn đến bên giường, làm gì đó với tấm nệm, rồi trải giường lại. Nửa năm sau, bạn đã quên mình làm gì.

Vì thế bạn mong có một quy tắc đủ ngắn để dán lên giường: *lần nào cũng làm đúng một phép ấy*. Khi đó bạn không bao giờ phải nhớ lần trước đã làm gì. Bạn thử "để nằm nguyên rồi xoay, đầu thành chân". Sau lần thứ hai nó nằm như lúc đầu, và mặt dưới chưa bao giờ thấy ánh sáng. Bạn thử "lật nó như lật bánh xèo". Sau lần thứ hai nó cũng lại nằm như lúc đầu. Có phép nào tốt hơn không, một phép mà bạn cứ lặp lại mãi và nó đi qua đủ bốn tư thế?

Bạn có thể thử suốt đêm. Trong chương này, bạn sẽ biết câu trả lời sau khi điền một cái bảng mười sáu ô. Không có phép nào như thế, và sẽ không bao giờ có ai tìm ra. Với một tấm bìa vuông có bốn tư thế thì lại có. Số phép như nhau, thế mà vẫn có gì đó khác. Cái bảng cho thấy khác ở đâu.

Buổi sáng của bạn còn có một chuyện thuộc về cùng câu hỏi ấy. Đi tất trước rồi đi giày, hay đi giày trước rồi đi tất? Hai việc thì vẫn là hai việc ấy. Kết quả thì không.

::: figure fig:mtb-socks {fig=f7-04-socks-and-shoes width=0.85}
Hai việc theo hai thứ tự. Đường về cũng có thứ tự: chiếc giày xỏ vào sau cùng thì cởi ra trước tiên.
:::

Đến giờ, bạn đã lập những danh sách phép. Ammonia có sáu, nước có bốn. Danh sách cho biết có bao nhiêu phép và là những loại nào. Nó không cho biết chúng ghép với nhau thế nào. Trong chương này, bạn làm hai phép liền nhau, và viết ra phép duy nhất cho cùng kết quả. Chỉ có thế. Từ một việc ấy mà ra những quy tắc quyết định tập hợp phép nào có thể tồn tại, vì sao gương nào của ammonia cũng như gương nào, và vì sao hai gương của nước thì không.

Chúng ta sẽ nói rằng mình "nhân" hai phép. Chẳng có gì được nhân cả. Đây là chữ đi mượn, vì người ta viết hai kí hiệu cạnh nhau như viết các con số. Ở đây bạn không cần phép tính nào ngoài việc đếm. Bạn sẽ cần một hình tam giác bằng bìa, và cắt nó ngay bây giờ thì rất đáng công (@lab:mtb-triangle-table).

## Mục tiêu

Học xong chương này, bạn có thể:

- làm hai phép liền nhau với một tam giác có đánh dấu, và gọi tên phép cho cùng kết quả;
- điền bảng của sáu phép của ammonia, và tìm ra một lỗi trong bảng mà không phải làm lại các phép;
- thử xem một tập hợp phép có phải là nhóm không;
- tìm bậc của một phép, và tìm mọi nhóm nhỏ nằm trong một nhóm;
- nói vì sao số phép của nhóm nhỏ luôn là ước của số phép của nhóm lớn;
- xếp các phép của một phân tử thành lớp, bằng cách đi vòng quanh mô hình.

## Bạn đã sẵn sàng chưa?

1. Phân tử ammonia có sáu phép nào?
2. Một vật quay 240° rồi quay 120°. Đó là phép nào?
3. Hai gương làm với nhau góc 60°. Làm liền nhau, chúng cho phép nào?
4. Trục chỉ về phía mắt bạn. Phép quay 120° đi theo chiều nào?

Trả lời: Ở câu 1, đó là $E$, hai phép quay và ba phép gương (@ex:kal-ammonia-six). Ở câu 2, đó là phép quay 360°, tức là $E$. Chỉ kết quả cuối là đáng kể (@def:kal-move). Ở câu 3, chúng cho phép quay 120° (@prop:kal-two-mirrors). Ở câu 4, nó đi ngược chiều kim đồng hồ (@sec:kal-axis).

## Dự đoán

Hãy nhìn một tam giác có ba cạnh bằng nhau nằm trên bàn. Bạn làm với nó hai việc: quay nó một phần ba vòng ngược chiều kim đồng hồ, và soi gương nó qua đường thẳng đi qua đỉnh đang nằm bên phải lúc ấy. Sau đó bạn bắt đầu lại và làm cũng hai việc ấy theo thứ tự kia: gương trước, quay sau. Các đỉnh có đến cùng những chỗ như nhau không? Hãy viết "có" hoặc "không" trước khi đọc tiếp. Câu trả lời ở @ex:mtb-turn-then-mirror.
