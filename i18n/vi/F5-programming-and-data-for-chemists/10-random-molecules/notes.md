---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/10-random-molecules/notes.md
source_hash: 36e7db3f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Quy tắc ở @law:rnd-metropolis được in năm 1953 trong một bài báo của Nicholas Metropolis, Arianna và Marshall Rosenbluth, Augusta và Edward Teller. Phần tóm tắt của bài nói về một phương pháp chung cho các máy tính nhanh, và về những cái đĩa cứng trên một mặt phẳng làm ví dụ đầu tiên [@metropolis1953]. Chúng tôi chỉ đọc phần tóm tắt. Ở đó không nói ai trong năm người đã làm phần nào của công việc.

Quy tắc "nhân, cộng, giữ số dư" là họ của các số ngẫu nhiên cũ trong Unix, và những số ấy nổi tiếng vì các chỗ yếu của chúng. Bộ xúc xắc mà ta dùng có một bánh xe cùng loại, với $2^{128}$ chỗ, và thêm một bước khuấy các chữ số [@goblogchacha2024].
:::

## Dành cho thầy cô

::: note {for=teachers}
Chương này không cần máy tính. Bánh xe có 16 chỗ là đủ cho mọi việc làm bằng tay, và kết quả in ra nào cũng có sẵn trên trang. Một lớp ba mươi người có thể chơi @lab:rnd-thirty-cards ở mười bàn trong một tiết học, và cuối tiết có một trăm ván. Bài thực hành này chưa có người nào làm thử.

Khó khăn chính nằm ở một chữ: định luật không nói *khi nào*, nó nói *khả năng bao nhiêu*. Hãy để lớp đoán số tấm thẻ sau lần gieo thứ nhất, rồi viết mọi kết quả lên bảng trước khi có ai nhắc đến số trung bình. Sau đó hãy hỏi: ai đã làm sai? Câu trả lời là: không ai cả.

Khó khăn thứ hai là bước đi bị từ chối ở @sec:rnd-metropolis. Người học tự viết chương trình thì gần như luôn chỉ đếm những bước đi được giữ. Đừng sửa ngay. Tỉ lệ một nửa với mọi khoảng cách là một người thầy tốt hơn (@exr:rnd-refused-move).

Nếu tiết học ngắn, hãy lấy @sec:rnd-wheel, @sec:rnd-one-step và bài thực hành. @sec:rnd-balance dành cho những người học đã biết định luật Boltzmann hoặc sắp gặp nó.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả in ra đến từ các chương trình trong `examples/F5/cmd/10-rule` đến `10-levels`, với Go 1.26.5 trên Linux và hạt giống 10. Một chương trình thứ hai viết bằng Python có cùng bộ xúc xắc, viết lại từ đầu theo quy tắc của nó, và cho cùng những con số.
- *Các xác suất chính xác.* Các xác suất ở @ex:rnd-runs, @ex:rnd-fifteen, @ex:rnd-last-one và của các ô trống được đếm chính xác, không phải lấy từ các lần thử ngẫu nhiên.
- *Số bản trong tế bào thật.* Các con số cho 137 gen của *E. coli* lấy từ một bài báo năm 2010 [@taniguchi2010]. Các con số cho một gen của nấm men, 4,65 ± 1,2 bản hoàn chỉnh và chu kì bán huỷ 13,5 phút, lấy từ một chương sách về phương pháp năm 2018. Chương ấy còn nêu một giá trị cũ hơn là 26 phút, tìm được bằng cách khác [@trcek2018].
- *Go.* Những gì nói về bộ xúc xắc của thư viện lấy từ trang của thư viện và từ hai bài viết của những người làm ra nó [@gorand2026; @goblogrand2024; @goblogchacha2024].
- *Những gì bịa ra.* Tế bào có 30 bản và chu kì bán huỷ 10 phút, bốn mươi phân tử có đánh dấu, các tế bào dưới kính hiển vi, bộ phim, và tám lần gieo của @exr:rnd-three-levels.

## Từ đây đi tiếp

Tập P17 cho nhiều phản ứng ngẫu nhiên chạy trong một tế bào, với một lần gieo cho thời gian và một lần gieo cho loại phản ứng. Tập Q5 cho quy tắc Metropolis di chuyển các phân tử trong một cái hộp. Tập P6 có định luật đứng sau các tỉ lệ. Trong tập này, Chương 11 rời khỏi sự ngẫu nhiên và hỏi làm thế nào một chương trình giữ được một cấu tạo.

## Cùng trao đổi

1. Một đài khí tượng nói "khả năng có mưa là 30 phần trăm", và trời không mưa. Đài ấy có sai không? Bạn cần bao nhiêu ngày để biết được?
2. Hai nhóm công bố hai con số khác nhau từ các lần thử ngẫu nhiên, và không nhóm nào cho biết hạt giống. Bạn còn kiểm tra được gì?
3. Trong những trò chơi nào bạn chấp nhận xúc xắc là một quy tắc, và trong những trò nào thì không? Điều gì sẽ phải công khai?
