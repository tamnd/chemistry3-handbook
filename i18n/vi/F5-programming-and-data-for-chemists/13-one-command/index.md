---
title: Một lệnh duy nhất
source: content/F5-programming-and-data-for-chemists/13-one-command/index.md
source_hash: 0d56119d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:onc-opening {fig=f5-13-opening-hundred-strangers width=1}
Một trăm lần thử chạy một chương trình mà người khác đã cho đi. Các ô tô đặc là những lần chạy được đến cuối. Những chương trình hết giờ không được tính. Dữ liệu: Trisovic và cộng sự 2022 [@trisovic2022].
:::

Có một bài báo đã năm năm tuổi. Các tác giả đã làm điều mà người tử tế vẫn làm: họ cho đi dữ liệu, và cho đi cả các chương trình. Một người lạ tải thư mục về, mở ra và gõ lệnh. Trong một trăm trường hợp, bao nhiêu trường hợp chương trình chạy được đến cuối?

Đã có người thử. Một nhóm lấy hơn 9000 chương trình từ kho lưu trữ công khai của một trường đại học. Chương trình nào cũng đi kèm một nghiên cứu, và tất cả viết bằng cùng một ngôn ngữ là R. Một máy tính khởi động từng chương trình rồi đợi. Một số cần nhiều thời gian hơn mức cho phép, và chúng ta để chúng ra ngoài. Trong số còn lại, cứ một trăm chương trình thì khoảng 25 chạy được đến cuối. Sau đó nhóm nhờ một chương trình khác dọn dẹp các tệp một chút rồi thử lại, và lần này là 40 [@trisovic2022]. Những chương trình kia dừng lại với một lỗi. Chúng tìm một thư mục nằm trên máy của người khác. Chúng gọi một chương trình phụ không có ở đó, hoặc đã đổi khác từ lâu. Các tác giả không nói dối. Trên máy tính của chính họ, mọi thứ đều chạy.

Bạn sẽ nói gì nếu một trong những thư mục ấy là của bạn?

Đa số người nghĩ rằng một kết quả đã an toàn khi cái hình đã an toàn. Hình nằm trong bài báo, con số nằm trong phần tóm tắt, còn cần gì nữa? Nhưng hình chỉ là ga cuối của một con đường dài. Có người đã đo, có người đã gõ, đã bỏ đi một số đo, đã chọn chỗ bắt đầu cho phép khớp, rồi đã vẽ. Nếu con đường mất rồi thì không ai hỏi lại được nữa, kể cả bạn ba năm sau. @fig:onc-three-views cho thấy ba thứ thuộc về nhau.

::: figure fig:onc-three-views {fig=f5-13-three-views-result width=1}
Một kết quả nhìn theo ba cách: một cuvet trong ánh sáng, một enzyme mở vòng một phẩm màu, và thư mục giữ con đường từ ánh sáng đến con số.
:::

Đây là chương cuối của tập sách, và nó là một việc phải làm chứ không phải một phương pháp mới. Mọi công cụ bạn đã có. Bạn biết đọc tệp, kiểm thử, vẽ đồ thị, khớp đường cong và rút từ trong túi. Bây giờ bạn xếp chúng thành hàng sau một lệnh duy nhất. Lệnh ấy xoá mọi kết quả, làm lại chúng từ các số đo của một bài báo có thật, rồi cho bạn biết có chữ nào khác đi không. Sau đó bạn đưa thư mục cho một người bạn, ngồi xuống bên cạnh, và không nói gì.

## Mục tiêu

Sau chương này bạn có thể:

- cho một thư mục một hình dạng tự giải thích, và nói được những tệp nào xoá đi cũng không sao;
- giữ lịch sử công việc của mình, và tìm ra bước nào đã làm một con số thay đổi;
- dùng tổng kiểm tra để nói hai tệp có giống nhau không;
- viết một lệnh làm lại mọi kết quả rồi so sánh chúng;
- cho đi công trình của mình sao cho một người lạ dùng được, và được phép dùng.

## Bạn đã sẵn sàng chưa?

1. Một chương trình cho câu trả lời đúng trên máy tính của bạn. Bạn đã chứng tỏ được điều gì, và chưa chứng tỏ được điều gì?
2. Một tệp đến từ thiết bị đo, và một thời điểm trong đó bị hỏng. Bạn có được sửa nó ngay trong tệp không?
3. Một chương trình rút các lần đo từ trong túi, 300 lượt. Vì sao lần nào khởi động nó cũng cho cùng một số ±?
4. Một phép khớp cho $V = \qty{0.551}{\micro mol/(L.s)}$. Tính cho một phút thì là bao nhiêu?

Trả lời. Câu 1: bạn đã chứng tỏ rằng nó chạy với đầu vào này, trên máy này, và chỉ có thế (@law:tst-green-is-weak). Câu 2: không. Tệp thô giữ nguyên, và một chương trình viết ra một bản sao đã sửa (@law:fil-raw-stays). Câu 3: con xúc xắc ở @sec:cur-a-die bắt đầu với một hạt giống cố định, nên nó cho đúng dãy số ấy. Câu 4: $0{,}551 \times 60 = 33{,}1$ µmol/L trong một phút.

## Dự đoán

Một tệp có khoảng 6500 kí tự. Bạn đổi một kí tự trong đó, chỉ một chữ số của một số đo. Tổng kiểm tra là một dãy 64 kí tự mà chương trình tính ra từ cả tệp. Sau thay đổi của bạn, bao nhiêu trong 64 kí tự ấy sẽ khác đi: một, khoảng mười, khoảng ba mươi, hay gần như tất cả? Hãy viết ra dự đoán của bạn kèm một lí do. Câu trả lời nằm ở @sec:onc-one-character.
