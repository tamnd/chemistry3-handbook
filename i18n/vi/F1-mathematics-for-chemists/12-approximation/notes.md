---
title: Ghi chú
source: content/F1-mathematics-for-chemists/12-approximation/notes.md
source_hash: 8bb3736a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

Những tổng mà mỗi số hạng lại đưa đến gần đường cong hơn thì cũ hơn giải tích ở châu Âu. Khoảng năm 1400, Madhava làm việc gần Cochin, ở miền nam Ấn Độ, và ông đã có chuỗi cho sin, cho cosin và cho góc có tang đã biết. Các bản viết toán học của chính ông đã thất lạc. Chúng ta biết về chúng nhờ những người viết sau này của cùng trường phái. Một trong số đó là Jyesthadeva, người viết một cuốn sách bằng tiếng Malayalam vào khoảng năm 1550 [@oconnormadhava]. Cuốn sách cho quy tắc tính góc, và quy tắc ấy đi kèm một lời cảnh báo: hãy dùng số nhỏ hơn trong hai số sin và cosin, nếu không các số hạng sẽ không nhỏ dần về không. Đó là một phạm vi sử dụng, được nêu ngay cùng với phép gần đúng.

Một trong các chuỗi ấy cho $\pi$:
$$ \pi = \sqrt{12}\,\Big(1 - \frac{1}{3\times3} + \frac{1}{5\times3^2} - \frac{1}{7\times3^3} + \dots\Big). $$
Giá trị của Madhava là 3,14159265359. Chúng tôi đã cộng lại các số hạng. Hai số hạng cho 3,08, năm số hạng cho 3,143, và 21 số hạng lệch khỏi $\pi$ 6 đơn vị ở chữ số thứ mười hai sau dấu phẩy. Dấu đổi luân phiên, nên giá trị đúng luôn nằm giữa hai tổng liền nhau, như trong @fig:apx-zigzag.

Ở châu Âu, James Gregory, Isaac Newton và những người khác đã tìm lại được các chuỗi như thế. Brook Taylor in quy tắc chung vào năm 1715, và khoảng bảy mươi năm sau quy tắc mới mang tên ông [@oconnortaylor].

Từ khi có máy tính, việc mất chữ số trở thành chuyện hằng ngày. Năm 1991, David Goldberg viết một bài về nó cho những người viết chương trình [@goldberg1991]. Bài ấy bàn về công thức nghiệm của phương trình bậc hai, với cùng cách chữa như ở @sec:digits-that-die.

## Một câu hỏi còn để ngỏ

"Được dùng công thức gần đúng khi dưới 5 phần trăm đã phân li." Nhiều sách hoá học có quy tắc này, và @ex:apx-rule cho thấy nó làm gì: khi ấy sai số dưới 2,6 phần trăm. Nhưng vì sao là 5, mà không phải 3 hay 10? Chúng tôi đã tìm qua xem ai là người đầu tiên viết ra nó, và không tìm thấy ai. Lí do mà chúng tôi gặp nhiều nhất là chính $K_\mathrm{a}$ cũng không được biết rõ hơn thế. Với ethanoic acid, nó được biết rõ hơn nhiều. Một lí do tốt phải đem sai số so với một cái gì. Nếu bạn biết $K_\mathrm{a}$ đến 1 phần trăm và đo pH đến 0,01, thì *bạn* sẽ chọn giới hạn nào?

## Đi tiếp về đâu

Chương 13 lấy những phương trình mà không mẹo nào làm ngắn được, và ở đó tiếp tuyến trở thành một cỗ máy tìm nghiệm. Trong P2, Chương 8 dùng công thức gần đúng cho acid yếu, và Chương 9 bỏ đi hai số hạng nhỏ cùng một lúc khi tính dung dịch đệm. Khi thấy từ "bỏ qua" ở đó, hãy hỏi: nhỏ so với cái gì?

## Những cuốn sách khác

Cuốn *Calculus* của Gilbert Strang đọc được miễn phí trên trang của MIT [@strang1991]. Các chứng minh thuộc về Math 3.0. Theo kế hoạch, Tập math3:N1 có chuỗi Taylor ở Chương 9, với một giới hạn cho phần còn lại sau mỗi số hạng. Bài của Goldberg cũng đọc được miễn phí. Phần đầu của bài không cần gì hơn chương này.

## Cùng nhau bàn luận

1. Bản đồ thị trấn của bạn thì phẳng, còn Trái Đất thì không. Với những chuyến đi nào thì bản đồ phẳng là đủ tốt? Ở đây cái gì đóng vai của bước $\Delta x$?
2. Hai nhóm tính pH của cùng một loại giấm. Một nhóm dùng công thức gần đúng và cho hai chữ số sau dấu phẩy. Nhóm kia giải phương trình bậc hai và cho tám chữ số. Bản báo cáo nào tốt hơn?
3. "Chính xác bao giờ cũng tốt hơn gần đúng." Hãy tìm trong chương này một ví dụ trái với câu ấy, và một ví dụ trong đời sống.

Và một thứ để cho xem, với hai máy tính bỏ túi. Hãy nhờ một người bạn tính $\sqrt{1{,}000007} - 1$ trên một máy, và $0{,}000007/(\sqrt{1{,}000007} + 1)$ trên máy kia. Trên giấy, hai biểu thức bằng nhau. Trên màn hình thì không. Hãy để người bạn nói cái nào đúng trước khi bạn giải thích.
