---
title: Ghi chú
source: content/Q2-computational-chemistry/03-how-many-functions/notes.md
source_hash: "6cf4102b"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Các năng lượng, moment lưỡng cực, hình dạng và mật độ của những phân tử thật lấy từ các lần chạy của chính chúng tôi, trừ một ngoại lệ nêu ở dưới. Chúng tôi dùng PySCF 2.15.1 [@sun2026]. Các con số nằm trong các thư mục `water-ladder` và `set-trials` của Q2, mỗi thư mục có kèm chương trình đã làm ra chúng. Ngoại lệ là nước tính bằng MP2 trong @ex:bas-limit. Các năng lượng ấy lấy từ cơ sở dữ liệu CCCBDB [@cccbdbenergy2022] và nằm trong thư mục `many-levels`. Các lần chạy cho cặp phân tử nước chưa xong. @rem:bas-to-come nói điều gì sẽ đến từ chúng. Các số mũ và trọng số của các bộ hàm là những số đi kèm PySCF, và những số mà chúng tôi in ra thì nằm trong thư mục `set-trials`. Các bản sao của $\mathrm e^{-r}$ từ một, hai và ba hình chuông được tìm ra bằng một cuộc tìm kiếm nhỏ của chúng tôi.

Moment lưỡng cực đo được của nước, 1,855 D, độ phân cực hoá đo được của nó, 1,50 Å³, và góc đo được của ammonia lấy từ cơ sở dữ liệu của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kì (NIST) [@cccbdb2022; @cccbdbpolarizability2026; @cccbdbammonia2022]. Chúng tôi không mở các bộ sưu tập đứng sau chúng. Năng lượng xé nước thành các nguyên tử lấy từ bộ W4-11 [@karton2011].

Hình dạng của cặp phân tử nước lấy từ bộ S22, mà chúng tôi lấy qua bộ sưu tập GMTKN55 [@goerigk2017]. Giá trị quy chiếu 4,989 kcal/mol, tức 20,9 kJ/mol, nằm trong cùng tệp ấy. Nó thuộc về các giá trị đã sửa lại của Marshall, Burns và Sherrill [@marshall2011]. Đó là một giá trị tính ra, không phải giá trị đo được.

Trong các bài báo về bộ hàm, chúng tôi đã mở phần tóm tắt của Weigend và Ahlrichs [@weigend2005], của Marshall và các đồng tác giả, và của Helgaker và các đồng tác giả [@helgaker1997]. Với các bài của Hehre và các đồng tác giả, của Dunning, của Boys và Bernardi, và của Burns và các đồng tác giả, chúng tôi chỉ thấy tên bài. Nghĩa của các chữ cái trong một cái nhãn đã được so với [@wikipediabasis2026], còn số hàm thì so với các lần chạy của chính chúng tôi.

## Lịch sử

::: note {for=history}
Boys đề nghị dùng các đường cong hình chuông cho phân tử vào năm 1950 [@boys1950]. Bài báo về STO-3G và các bộ chị em ra năm 1969, và là bài đầu của một loạt dài về các phương pháp orbital [@hehre1969]. Bài năm 1972 là số mười hai của loạt này [@hehre1972]. Bài năm 1989 của Dunning nói về các nguyên tử từ boron đến neon và về hydrogen [@dunning1989]. Ba năm sau, ông cùng Kendall và Harrison viết về năng lượng mà một nguyên tử được lợi khi nhận thêm một electron, chính là câu hỏi mà các hàm rộng của aug được làm ra để trả lời [@kendall1992].
:::

## Cho giáo viên

::: note {for=teachers}
@lab:bas-circle-from-squares dùng được với cả lớp mà không cần máy tính. Hãy cho một nửa lớp đếm diện tích và nửa kia đếm đường viền, rồi cho cả hai nửa nói xem "bản sao" có tốt không. Họ sẽ không đồng ý với nhau. Đó chính là điều chương này muốn nói. Chưa lớp nào làm thử.

Trong một khoá học đầu tiên, có thể bỏ @sec:bas-half. Đừng bỏ @fig:bas-two-errors.
:::

## Một câu hỏi còn bỏ ngỏ

Có thể không cần đến cái thang không? Có những phương pháp đưa thẳng khoảng cách của hai electron vào hàm sóng, và với chúng thì các bộ nhỏ đáng tin hơn [@marshall2011]. Những phương pháp khác dùng một bộ lớn gồm các sóng hoặc các điểm trong không gian cho mọi nguyên tử. Mỗi con đường ấy trả giá ở một chỗ khác. Hai mươi năm nữa con đường nào sẽ là thông thường, chưa ai biết.

## Đọc tiếp ở đâu

- Chương 4 tìm đáy của một thung lũng, và Chương 6 tìm các sóng. Cả hai cần một bộ hàm đủ tốt.
- Chương 7 gặp món vay bên trong một mạch đang gập.
- Tập Q4 dùng các sóng trong một cái hộp thay cho các hàm trên nguyên tử.
- Tập Q7 nói về lực hút giữa các phân tử.
