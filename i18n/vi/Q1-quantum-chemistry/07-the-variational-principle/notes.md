---
title: Ghi chú
source: content/Q1-quantum-chemistry/07-the-variational-principle/notes.md
source_hash: 8af10d85
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phương pháp hàm trộn có trước cơ học lượng tử. Năm 1787, Ernst Chladni rắc cát lên một tấm kim loại rồi kéo cây vĩ của đàn violin dọc theo mép tấm. Với mỗi âm, cát chạy thành một hình. Suốt hơn một thế kỉ, không ai tính được những hình ấy cho một tấm vuông có mép tự do. Walther Ritz làm được việc này vào năm 1909. Ông không giải phương trình của tấm kim loại. Ông viết chuyển động thành một hàm trộn của những hàm mà ông đã biết, là các âm của một thanh tự do, rồi tìm hàm trộn có năng lượng thấp nhất, tất cả bằng tay [@gander2012].
:::

::: note {for=history}
Cùng năm ấy, Ritz cho in phương pháp tổng quát [@ritz1909]. Ông đã bị bệnh lao từ lâu và mất ở tuổi 31. Sau đó, huân tước Rayleigh khi ấy đã già tuyên bố rằng tất cả những điều này đã có trong công trình của chính ông, và vì thế nhiều cuốn sách viết "Rayleigh-Ritz". Gander và Wanner dẫn một công trình so sánh cẩn thận các bài báo cũ, và kết luận ở đó là lời tuyên bố ấy không có cơ sở [@gander2012].
:::

::: note {for=history}
Các giá trị riêng cao hơn của ma trận cũng là những giới hạn: đó là đề tài một bài báo của MacDonald [@macdonald1933]. Chúng tôi đọc nhan đề chứ không đọc nội dung. Chứng minh ngắn trong @der:gue-second-level là cách viết của riêng chúng tôi.
:::

## Các con số của chúng tôi

Mọi năng lượng trong chương này do chúng tôi tự tính. Một chương trình đã chỉnh các tổng của những hình chuông, và một chương trình thứ hai, đi theo những bước khác, tìm được đúng các năng lượng ấy. Với cái hộp có bậc, chúng tôi còn giải chính phương trình, bằng hai mảnh phải khớp vào nhau ở chỗ cái bậc. Với mức thấp nhất, đó là một hàm sin ở bên trái và một đường tắt dần ở bên phải. Từ mức thứ hai trở lên, cả hai đều là hàm sin. Ma trận với 12 viên gạch khớp với kết quả này đến 0,0001 $E_1$. Hai hình chuông của @ex:gue-two-bells đã được tính theo cả hai cách của @sec:gue-overlap. Chương trình và các bảng nằm trong thư mục số liệu `trial-energies`.

## Một câu hỏi còn mở

Họ hàm nào là tốt cho một phân tử có năm mươi electron? Cho đến nay, người ta trộn những hàm mà người ta lấy được tích phân. Từ vài năm nay, một cái mạng biết học đã được dùng làm hàm thử. Một bài báo cho biết rằng với một số nguyên tử và phân tử nhỏ, cái mạng như thế chính xác hơn những hàm thử khác của cùng phương pháp [@pfau2020]. Làm sao lấy được các đại lượng khác từ một hàm như thế, với một sai số biết rõ, thì nguyên lí không giải quyết. Nó hứa một điều về năng lượng, và không hứa gì khác.

## Đi tiếp đến đâu

Chương 8 vặn một cái núm cho helium. Chương 9 hỏi một thay đổi nhỏ làm gì với một bài toán mà bạn đã giải xong, và gặp lại phần được lợi của @exr:gue-no-use. Chương 10 trộn hai hàm trên hai proton, và việc ấy tạo ra một liên kết. Chương 12 làm như thế với những vòng carbon (cacbon). Trong Chương 13, ma trận phụ thuộc vào chính đáp án của nó. Với những phân tử thật, người ta chọn những hàm nào: đó là câu hỏi của Q2.

## Những cuốn sách khác

Các bài giảng của Robert Field ở MIT được cho không, có ghi chép về ma trận, về helium và về việc trộn khi có xen phủ [@field2017]. Bài báo của Gander và Wanner kể lại lịch sử với nhiều hình vẽ cũ, và bạn đọc được phần lớn bài mà không cần các công thức [@gander2012]. Còn về chính ma trận 2×2, hãy trở lại F1, Chương 9.

## Để trò chuyện

1. Nguyên lí nói "không cao hơn thế này". Trong những lĩnh vực nào khác, bạn sẽ mừng nếu có một phát biểu một phía mà chắc chắn?
2. Một chương trình tìm ra một hàm mà không ai đọc nổi, với một năng lượng tuyệt vời. Đã có ai *hiểu* phân tử ấy chưa?
3. Có người nói: "Tự nhiên giải nguyên lí biến phân, nên electron thử mọi hàm và lấy hàm rẻ nhất." Phần nào của câu này đúng, và phần nào là chuyện kể?

Và một việc để làm cho người khác xem. Hãy đưa cho một người bạn một tờ giấy có vẽ cái hộp, và xin một đường cong bất kì từ tường này sang tường kia. Tính năng lượng của nó với mười một độ cao của @lab:gue-your-own-line. Rồi, trước khi nhìn đường cong của bất cứ ai khác, hãy nói với bạn ấy rằng trong phòng này sẽ không ai xuống được dưới số một.
