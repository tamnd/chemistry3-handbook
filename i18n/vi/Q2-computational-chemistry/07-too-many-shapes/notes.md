---
title: Ghi chú
source: content/Q2-computational-chemistry/07-too-many-shapes/notes.md
source_hash: "ee1f43d1"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Cuộc tìm kiếm các hình dạng của alanine, các đường cong của butane và mười lăm khoảng chênh của các alkane là những lần chạy của chính chúng tôi. Chúng nằm trong các thư mục `alanine-shapes` và `butane-turn` của Q2, mỗi thư mục có chương trình đã làm ra chúng. Các chỗ xuất phát ngẫu nhiên và trường lực MMFF94 [@halgren1996] là từ RDKit 2026.09.3. Nó làm ra hình dạng đầu tiên từ các khoảng cách rồi sửa lại theo những gì đã biết về góc xoay của các liên kết [@riniker2015]. GFN2-xTB [@bannwarth2019] là từ chương trình xtb 6.7.1. Những lần chạy còn chưa đến (@rem:cnf-to-come) dùng B3LYP và MP2 từ PySCF 2.15.1 [@sun2026] và lực hút tầm xa D4 của Caldeweyher và các đồng tác giả [@caldeweyher2019]. Trong chương không có con số nào của những lần chạy ấy.

Chúng tôi gõ các phân tử vào bằng tay, từng nguyên tử một, và các góc của 36 chỗ xuất phát cũng vậy. Cuộc tìm kiếm ngẫu nhiên dùng một dãy số ngẫu nhiên cố định. Một dãy khác cho những số đếm khác cho các thung lũng.

Năng lượng của dạng gauche của butane, $2{,}76 \pm 0{,}09$ kJ/mol, là từ phần tóm tắt bài báo của Balabin [@balabin2009]. Đường cong được khớp với các phép đo là từ cơ sở dữ liệu của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kì [@cccbdbrotation2022]. Các giá trị quy chiếu của mười lăm khoảng chênh là tính ra, không phải đo được. Gruzman, Karton và Martin đã công bố chúng [@gruzman2009], và chúng tôi lấy chúng cùng chỗ của các nguyên tử từ bộ sưu tập GMTKN55 [@goerigk2017].

Với alanine, chúng tôi đọc phần tóm tắt bài báo của Blanco và các đồng tác giả [@blanco2004]. Các hằng số và độ dài đo được, năng lượng của mười hai hình dạng, và lời giải thích vì sao chỉ còn lại hai hình dạng là từ bài báo mở của Barone và các đồng tác giả [@barone2023]. Chúng tôi đọc phần về alanine của bài này cùng Bảng 3 và Bảng 4. Tên IIa của bài báo thứ nhất và tên II− của bài báo thứ hai chỉ cùng một hình dạng. Việc các hình dạng 5 và 7 của chúng tôi thuộc họ III′ là cách đọc của chính chúng tôi từ các góc của chúng.

## Lịch sử

::: note {for=history}
Hai hình dạng của alanine trong pha khí được tìm ra nhờ một tia laser làm nóng một điểm nhỏ của chất rắn trong một thời gian ngắn [@blanco2004]. Làm nóng chậm hơn thì phân tử sẽ vỡ. Một cách tìm đẩy phân tử ra khỏi mọi thung lũng mà nó đã biết được Pracht, Bohle và Grimme mô tả năm 2020 [@pracht2020]. Nó tìm ra những hình dạng của các phân tử dài mà cả lưới điểm lẫn cuộc bốc thăm đơn giản đều không tới được.
:::

## Cho giáo viên

::: note {for=teachers}
@lab:cnf-nine-chains không cần máy tính. Hãy cho mỗi nhóm hai hoặc ba trong chín mạch, và cuối cùng đặt tất cả lên một bàn. Việc chia thành bốn nhóm là điểm chính của bài học, và nó cần một cuộc thảo luận: ảnh gương có phải là như nhau không? Chưa lớp nào làm thử.

Hãy cho lớp đoán con số 60 phần trăm của butane trước mọi công thức. Nhiều con số khác nhau trên bảng là một khởi đầu tốt cho @sec:cnf-one-kilojoule.
:::

## Một câu hỏi còn bỏ ngỏ

Làm sao biết một danh sách hình dạng đã đủ, nếu mạch dài? Không có chứng minh nào cho điều ấy, chỉ có những cách tìm tốt hơn. Với một phân tử có hai hoặc ba liên kết linh động, một lưới mịn đến gần sự chắc chắn. Với một phân tử có hai mươi liên kết thì chưa ai có được nó, và hai chương trình có thể cho lại hai danh sách khác nhau.

## Đọc tiếp ở đâu

- Chương 4 có chuyến đi xuống một thung lũng.
- Chương 6 có năng lượng Gibbs của một hình dạng.
- Chương 8 đặt phân tử vào nước.
- O1 có tên và hình vẽ của các hình dạng (@sec:trn-butane).
- O3 hỏi hình dạng nào phản ứng.
- Q5 cho một phân tử đi qua các hình dạng của nó theo thời gian.
