---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/11-graphs/notes.md
source_hash: 4254daec
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Con số $E - V + P$ có trước mọi máy tính, và có trước cả vòng benzene viết trong một dòng. Trong toán học, tiếng Anh gọi nó là "cyclomatic number" hoặc "circuit rank". Một bách khoa toàn thư nói rằng Gustav Kirchhoff đã đưa nó vào [@wikipediacyclomaticnumber2026]. Đó chính là Kirchhoff có các quy tắc mà bạn dùng cho mạch điện.

Năm 1988, David Weininger công bố cách viết phân tử mà ta đọc trong chương này [@weininger1988]. Những con số lan ra thì còn có trước nữa. H. L. Morgan mô tả một phương pháp ở Chemical Abstracts Service năm 1965 [@morgan1965], khi các danh sách cấu tạo còn nằm trên bìa đục lỗ và băng từ. Với cả hai bài báo, chúng tôi chỉ biết nhan đề. Các lượt của chúng tôi là một dạng ngắn để dạy học, và chúng tôi không nói rằng đó là các bước trong bài báo.
:::

## Dành cho thầy cô

::: note {for=teachers}
Thầy cô không cần máy tính. Kết quả nào cũng đã in sẵn, và @lab:gph-paper-and-string làm ra chương trình đọc của @alg:gph-read từ hai người, một đồng xu và ít giấy. Bài thực hành ấy chưa có người nào làm thử.

Xin để ý một điều: người học nhìn là thấy ngay cái vòng, nên không hiểu vì sao một chương trình lại cần chứng minh. Hãy đọc to một bảng láng giềng và hỏi có bao nhiêu vòng, trước khi cho ai vẽ. Sau đó, phép trừ mới là câu trả lời cho một câu hỏi.

Nếu tiết học ngắn, hãy lấy @sec:gph-telephone, @sec:gph-take-away và các bài 1, 2 và 5. Chứng minh của @thm:gph-ring-count không cần đại số nào ngoài một phép trừ, nên làm được bằng cục tẩy. Với những em đã biết viết chương trình, @exr:gph-charges và @exr:gph-ring-bonds mới là việc thật sự.

Chúng tôi đã tìm các nghiên cứu về hai ý nghĩ sai trong chương này, rằng chương trình nhìn thấy hình vẽ và rằng mỗi phân tử chỉ có một dòng. Chúng tôi không tìm thấy nghiên cứu nào, và không nói chúng hay gặp đến mức nào.
:::

## Các con số lấy từ đâu

- *Các dòng và các công thức.* Lấy từ các bản ghi về chất của bộ sách này. Với mỗi dòng trong bài, một chương trình thứ hai viết bằng ngôn ngữ khác đã đếm lại số nguyên tử, liên kết, vòng và hydrogen, và được đúng những con số ấy.
- *Kết quả in ra.* Tất cả đều lấy từ những lần chạy các tệp trong `examples/F5`.
- *Các quy tắc của dòng.* Lấy từ bản mô tả OpenSMILES [@opensmiles2016]. Chương trình đọc của ta chỉ biết một phần nhỏ.
- *Tính cho chương này.* Thời gian thử hết các danh sách ghép cặp, với một nghìn triệu danh sách mỗi giây. Tốc độ ấy là một số tròn do chúng tôi chọn.
- *Bịa ra.* Người đồng nghiệp, người bạn ở đầu dây điện thoại, danh sách sai trong @exr:gph-five-bonds, và hai lỗi trong tệp năm mươi dòng.

## Từ đây đi tiếp

Chương 12 hỏi các cơ sở dữ liệu thật để lấy những dòng như thế, và tìm thấy những bản ghi có người làm sai. Các bộ sưu tập lớn xử lí chuyện ấy ra sao? Với một bộ, có một bài báo mô tả các chương trình kiểm tra từng cấu tạo và đưa nó về một dạng chuẩn trước khi nhập vào [@bento2020]. (Chúng tôi đọc phần tóm tắt.) Tập F9 mở ra chương trình đọc đầy đủ: tay trái và tay phải, điện tích, bộ vòng nhỏ nhất, dòng chính tắc, và việc tìm một mẩu phân tử trong hàng triệu phân tử khác.

Đằng sau mục cuối cùng là một câu hỏi còn bỏ ngỏ của toán học. Chưa ai biết có hay không một phương pháp lúc nào cũng nhanh cho *mọi* đồ thị [@wikipediagraphcanonization2026]. Với các phân tử, chuyện đó không gây phiền gì trong công việc hằng ngày, vì một nguyên tử có ít láng giềng và ít láng giềng giống nhau.

## Cùng trao đổi

1. Một chương trình nói hai dòng là hai phân tử khác nhau. Một chương trình khác nói chúng là một. Không có chương trình thứ ba, bạn tìm ra bên nào đúng bằng cách nào?
2. Hai công ty có danh sách các chất của mình và muốn biết những chất nào cả hai cùng có. Họ không muốn cho nhau xem danh sách. Họ có thể trao đổi với nhau cái gì?
3. Một hình vẽ nói những điều mà hai danh sách của ta không nói. Hãy nêu ba điều, và nói với từng điều xem bạn có thấy thiếu nó không.
