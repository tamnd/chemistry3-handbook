---
title: Ghi chú
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/notes.md
source_hash: acf2e182
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

Câu chuyện về Abel và phương trình bậc năm lấy từ kho tư liệu MacTutor ở St Andrews [@mactutorabel]. Chúng tôi chưa đọc bài báo năm 1824 của ông. Các tên Newton, Euler, Heun, Runge và Kutta có mặt trong chương này vì sách nào cũng gọi các phương pháp ấy như thế. Chúng tôi chưa mở những bài báo cũ, nên không kể gì về việc ai nghĩ ra điều nào trước.

Có một bài báo mà chúng tôi đã mở, ít nhất là hai trang đầu. Năm 1952, Curtiss và Hirschfelder viết về những phương trình "cứng", và họ gặp chúng trong hoá học: một gốc tự do sinh ra và mất đi nhanh đến mức hai tốc độ gần như triệt tiêu nhau [@curtiss1952]. Ngày nay từ này được dùng ở nhiều nơi xa hoá học. Nó bắt đầu từ vài nguyên tử không sống lâu.

## Một câu hỏi còn để ngỏ

pH của nước chanh sau mỗi thìa baking soda là bao nhiêu, nếu đo bằng một dụng cụ tốt? Chúng tôi tìm được giá trị đo cho nước chanh không có baking soda, 2,0 đến 2,6 [@fda2007], nhưng không tìm được giá trị nào cho cả hàng cốc có baking soda. Vì thế đường cong của chúng tôi dựa vào các hằng số, mà các bộ hằng số thì không khớp nhau. Sau proton thứ hai, chúng cho những giá trị từ 4,7 đến 5,8 (@sec:num-how-many-digits). Sáu cái cốc của bạn không phân xử được, vì giấy chỉ đọc được số nguyên. Một trường học có máy đo pH thì làm được. Trường ấy phải ghi lại quả chanh, khối lượng baking soda, thể tích và nhiệt độ, và cả thời gian để cho khí thoát ra.

## Đi tiếp về đâu

Mọi chỗ trong P2 kết thúc bằng câu "phương trình này giải được bằng máy tính" giờ đã mở ra cho bạn: một dung dịch đệm có ba acid, một muối vừa tan vừa có ion nhận proton, một chuỗi năm phản ứng. Ba thể tích mà một phương trình cho carbon dioxide ở 70 bar sẽ trở lại ở P3, khi một chất khí hoá lỏng. Và mỗi khi một bài báo kể về một mô phỏng, hãy hỏi những câu hỏi của @sec:can-you-trust-it: bước nào, phép thử nào, trường hợp đã biết nào?

Để làm việc đó bạn không cần chương trình. Một cái bảng trên giấy là đủ, hoặc một bảng tính trên máy với mỗi bước một hàng. Nếu bạn viết chương trình, hãy viết phép thử trước.

## Những cuốn sách khác

Tập math3:N4 của Math 3.0 nói về phương trình vi phân, và đó là chỗ của những chứng minh rằng một phương trình như thế có một nghiệm. Cuốn *Calculus* của Gilbert Strang đọc được miễn phí trên trang của MIT [@strang1991]. Trang về `brentq` trong SciPy thì ngắn, và nói rõ chương trình cần gì ở bạn và hứa điều gì [@scipybrentq2026]. Sau @sec:follow-the-tangent, bạn tự đọc được trang ấy.

## Cùng nhau bàn luận

1. Hai cơ quan dự báo thời tiết tính cho tuần tới và ra hai đáp số khác nhau. Có phải một trong hai chương trình sai không? Bạn sẽ hỏi gì về các bước của họ?
2. Một người bạn giải bài nào cũng bằng công thức, còn bạn giải bằng một bảng các bước. Cả hai ra cùng một con số. Người bạn ấy biết điều gì mà bạn không biết, và bạn biết điều gì mà người bạn ấy không biết?
3. Trong câu chuyện về năm bài báo, một lời cảnh báo nằm trong các con số đã bị giải thích cho qua. Một nhóm người có thể sắp xếp công việc ra sao, để ai nêu lời cảnh báo thì được cảm ơn?

Và một thứ để cho xem, trên giấy. Hãy nhờ một người bạn nghĩ đến một số nguyên từ 1 đến 1000, rồi tìm ra nó bằng mười câu hỏi chỉ trả lời có hoặc không. Sau đó để người bạn tự tìm ra vì sao mười câu là đủ, và với một triệu thì cần bao nhiêu câu.
