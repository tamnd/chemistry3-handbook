---
title: Ghi chú
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/notes.md
source_hash: b586935c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1805, Legendre khuyên người đọc bỏ một điểm khi phần dư của nó ra quá lớn. Lớn thế nào là quá lớn thì ông không nói [@farebrother2023]. Một trăm năm mươi năm sau, người ở cục tiêu chuẩn quốc gia Hoa Kỳ tại Washington nghiên cứu chuyện này từ nhiều phía. Năm 1952, Lieblein tính xem hai số tốt nhất trong ba số đáng giá bao nhiêu, sau khi Youden hỏi ông [@lieblein1952]. Năm 1963, cục in một cuốn sổ tay cho các phòng thí nghiệm, có cả một chương về các giá trị nằm xa. Trong đó có một lời cảnh báo: cách chắc chắn duy nhất để không bao giờ công bố một kết quả "xấu" là vứt đi mọi kết quả [@natrella1963, page 17-2].
:::

Phép thử của chương này đến từ một bài báo năm 1950 của Frank Grubbs. Chúng tôi chưa đọc bài ấy. Chúng tôi lấy công thức, và những con số dùng để so sánh, từ hai trang của NIST [@nistgrubbs]. Với lá phiếu có hạn của @lab:odd-flour, chúng tôi theo lời mô tả của NIST và tự viết chương trình. Chúng tôi chưa đọc bài báo của uỷ ban, cũng chưa đọc sách của Huber. Về cuộc khảo sát sinh viên hoá học, chúng tôi chỉ đọc bản tóm tắt [@johansen2020].

## Một câu hỏi còn mở

Chuyện gì đã xảy ra với 28,95? Danh sách 24 kết quả do một uỷ ban in ra năm 1989, và chúng tôi biết nó qua cuốn sách của NIST đã lấy lại nó. Nếu uỷ ban biết nhiều hơn thì bài báo của chính họ có thể nói ra. Chúng tôi chưa có dịp đọc bài ấy. Nếu bạn đọc được, hãy cho chúng tôi biết.

Một câu hỏi lớn hơn thì không có câu trả lời duy nhất. Một cái máy đo mỗi giây một lần cho hàng chục nghìn giá trị trong một ngày, và không ai nhìn từng giá trị được. Phải có một chương trình phân loại chúng. Khi nào nó được phép vứt một giá trị đi, và khi nào nó phải gọi một người? Vệ tinh của @fig:odd-ozone có một quy tắc tốt cho việc này: đánh dấu, và giữ lại.

## Đi tiếp đến đâu

Chương 9 có một điểm lạc trong một đường thẳng, và mọi điều bạn học ở đây cũng đúng cho các phần dư của nó. Trong Chương 11, các số đọc là cả những phòng thí nghiệm, và một phòng đứng cách xa các phòng khác. Ở đó câu hỏi trở lại: phòng ấy sai, hay nó là phòng duy nhất đúng? Tập F8 bàn về những phương pháp trong đó mỗi giá trị có một lá phiếu, và lá phiếu ấy nhỏ đi khi giá trị nằm xa. NIST đã dùng một phương pháp như thế cho bột mì, và bạn làm được nó bằng tay trong @lab:odd-flour.

## Những cuốn sách khác

Cuốn sổ tay về các phương pháp thống kê của NIST đọc miễn phí được trên mạng. Nó có một trang nói các giá trị nằm xa là gì [@nistoutliers] và một trang về phép thử Grubbs, với một ví dụ mà bạn tính lại được [@nistgrubbs]. Youden viết cuốn sách nhỏ của ông cho các trường học, và chuyện về thanh hợp kim magnesium chỉ là một trong nhiều chuyện hay ở đó [@youden1984]. Ví dụ E22 trong cuốn hướng dẫn của NIST bàn về bột mì trong hai trang. Nó khó hơn chương này [@possolo2015].

## Cùng trao đổi

1. Một giám khảo trượt băng cho 9,9 điểm cho một vận động viên nước mình. Giả sử luật bỏ điểm cao nhất và điểm thấp nhất của mỗi vận động viên trước khi lấy trung bình. Như thế có công bằng không? Nó khác với việc bỏ một số đọc mà bạn không thích ở chỗ nào?
2. Một người bạn nói: "Tôi lặp lại thí nghiệm cho đến khi nó thành công." Bạn hỏi câu nào, và trong sổ phải ghi gì?
3. Ai nên quyết định về một giá trị nằm xa, người đã làm việc ấy hay một người không biết người ta mong kết quả nào?

Và một thứ để cho người khác xem, với một con xúc xắc và một tờ giấy. Hãy lấy các số đọc của một vật có giá trị thật bằng 0: mặt một hoặc hai tính là $-1$, ba hoặc bốn là 0, năm hoặc sáu là $+1$. Hãy nhờ một người bạn lấy hai số tốt nhất trong ba lần gieo, còn bạn dùng cả ba. Sau hai mươi vòng, hãy cộng các bình phương của hai loại đáp số. @ex:odd-best-two cho bạn biết phải chờ đợi gì, và bạn của bạn sẽ không tin.
