---
title: Tới rồi lui
source: content/P4-chemical-kinetics/14-back-and-forth/index.md
source_hash: 87af79f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai điện cực đứng trong một bình đo nhỏ có chất lỏng đang khuấy, và máy tính ghi lại điện áp giữa chúng. Ở giây 601, điện áp vọt lên. Nó tụt xuống, nghỉ một thoáng, rồi ở giây 606 lại vọt lên. Rồi đến giây 611, 617 và 622. Không ai cho thêm gì vào, cũng không ai chạm đến bình. Cứ như thế suốt mười lăm phút, qua 160 lượt.

::: figure fig:osc-opening {fig=p4-14-opening-strip-of-colour width=1}
Mười hai giây của một bản ghi có thật, lần chạy 1 trong một bộ dữ liệu mở năm 2026 [@agostini2026]. Những chiếc bình là hình vẽ, và sắc độ của mỗi bình là điện áp ở giây ấy: càng đậm thì càng cao. Không ai ghi lại màu. Đường cong có các số đọc ở giữa.
:::

Hãy đếm dọc theo dải hình. Đậm, nhạt, rồi lại đậm: mỗi lượt mất hơn năm giây một chút.

Bây giờ hãy nghĩ đến một cô giáo năm 1950 nghe kể chuyện này. Cô biết rằng một phản ứng chạy về trạng thái nghỉ của nó rồi dừng ở đó. Bạn đã học đúng như vậy trong P3, và điều ấy đúng. Một hỗn hợp nhạt, đậm, nhạt rồi lại đậm thì dường như chạy tới đó rồi quay lại, 160 lần. Như thể một hòn đá lăn xuống thung lũng, lăn lên, rồi lại lăn xuống, suốt mười lăm phút. Cô sẽ nói: không thể như thế. Có ai đó làm sai, hoặc trong bình có bụi bẩn.

Cô đang nghĩ đến định luật nào? Và định luật ấy có nói như vậy không? Các nhà hoá học mất khoảng năm mươi năm mới có câu trả lời, và nó ngắn hơn bạn tưởng.

::: figure fig:osc-three-views {fig=p4-14-three-views-swing width=1}
Ba góc nhìn về một dao động. Điều bạn thấy: nhạt, đậm, nhạt. Những gì thay phiên nhau trong chất lỏng: một chất tiếp sức tự làm ra thêm chính nó, và một cái phanh đến sau để lấy chất tiếp sức đi. Điều bạn viết: một điện áp có một đỉnh trong mỗi lượt.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói trong bình kín cái gì có thể dao động, cái gì không, và định luật nào quyết định điều đó;
- nhận ra một sản phẩm tự tiếp sức cho mình, và tìm thời điểm dốc nhất của nó;
- đi theo hai phương trình của Lotka bằng tay, và nói vì sao không hỗn hợp thật nào tuân theo chúng;
- nói chu trình giới hạn là gì, và kiểm tra nó bằng một cú đẩy;
- đọc chu kì và độ phân tán của chu kì từ một bản ghi có thật;
- kể lịch sử của các phản ứng này, cùng cái giá của nó, từ những nguồn mà bạn mở ra xem được.

Chương này không cho cách pha một hỗn hợp như thế, và đó là cố ý. Trong những hỗn hợp này có một chất oxi hoá và một acid mạnh. @sec:with-a-teacher kể cả lớp nhìn thấy gì khi một giáo viên đã được huấn luyện trình diễn.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng đang ở điểm thấp nhất của năng lượng Gibbs. Tiếp theo nó làm gì?
2. Trong một dây chuyền, một hạt mang làm ra hai. Số hạt mang thay đổi thế nào theo thời gian?
3. Bạn biết *lúc này* một con số thay đổi nhanh đến đâu. Làm sao đoán được giá trị của nó một lát sau?

Đây là các câu trả lời. Ở câu 1, nó không làm gì mà bạn thấy được: độ dốc ở đó bằng không, và lối nào cũng đi lên (@sec:ext-one-minimum trong P3, Chương 12). Ở câu 2, nó tăng cùng một số lần trong mỗi quãng thời gian, nên lúc đầu như không làm gì, rồi tăng vọt (@law:whl-growth ở Chương 10). Ở câu 3, bạn lấy giá trị cũ rồi cộng thêm tốc độ nhân với bước thời gian. Sau đó bạn lại bắt đầu từ giá trị mới. F1 làm như vậy trong Chương 13. Nếu câu 1 khó với bạn, hãy đọc @sec:ext-valley trước. Chương này dựa vào nó.

## Dự đoán

Có người theo dõi cả *nhiên liệu* của một hỗn hợp như thế, tức là chất bị dùng hết dần. Màu lên xuống 160 lần. Lượng nhiên liệu có lên xuống theo không? Hãy vẽ đường cong mà bạn chờ đợi, với ít nhất năm lượt của màu ở phía trên. Câu trả lời ở @sec:what-may-swing.
