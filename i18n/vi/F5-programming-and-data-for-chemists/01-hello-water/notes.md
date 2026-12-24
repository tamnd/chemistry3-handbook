---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/01-hello-water/notes.md
source_hash: 7e5001f7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thói quen cho chương trình đầu tiên in ra một lời chào là từ Brian Kernighan. Lời chào ấy có trong một bài hướng dẫn ông viết vào những năm 1970, và trong cuốn sách nổi tiếng về ngôn ngữ C năm 1978 [@wikipediahelloworld2026]. Chúng tôi in ra nước, vì người làm hoá học kiểm tra được con số.

Ngăn xếp có nhiều người cha. Năm 1946, Alan Turing viết về "bury" và "unbury". Klaus Samelson và Friedrich Bauer nghĩ ra cái hầm chứa của họ năm 1955 và xin cấp bằng sáng chế năm 1957. Charles Hamblin tự mình có ý tưởng ấy năm 1954 [@wikipediastackdatatype2026]. Go do Robert Griesemer, Rob Pike và Ken Thompson làm ra, và ai cũng dùng được từ tháng 11 năm 2009 [@wikipediagolanguage2026]. Trước đó, vào tháng 9 năm 1992, Pike và Thompson đã tìm ra cách viết kí tự thành byte mà chương này sử dụng [@wikipediautf82026]. Tất cả những điều này chúng tôi lấy từ các bài bách khoa toàn thư, và chúng tôi chưa mở các bài báo gốc.
:::

## Dành cho thầy cô

::: note {for=teachers}
Thầy cô không cần máy tính cho chương này. Mọi kết quả in ra trong chương đều do chương trình trong thư mục `examples/F5` in ra, còn chồng danh sách thì chơi được bằng đĩa nhỏ. Lớp nào có máy tính cũng nên chơi trước. Ai đã một lần làm chương trình thì hiểu vì sao nó hỏi về vị trí chứ không hỏi về hydroxide.

Roy Pea tìm thấy một ý nghĩ nằm sau nhiều lỗi của người mới học: trong máy có một trí óc giấu mặt biết họ muốn nói gì [@pea1986]. Chúng tôi chỉ đọc phần tóm tắt bài báo của ông. @lab:hlo-be-the-parser được làm ra để chống lại ý nghĩ này. Hãy để ý người tuân lệnh. Ngay khi em ấy gấp đôi oxygen "vì đó là vôi", hãy dừng lại và hỏi số của quy tắc. Chưa có người nào làm thử bài thực hành này.

Nếu tiết học ngắn, hãy lấy @sec:hlo-pile và bài thực hành, và bỏ qua các đoạn mã. Với những em đã biết viết chương trình, năm mục này đi nhanh. Phần việc thật sự của các em nằm ở @exr:hlo-grammar, @exr:hlo-charges và @exr:hlo-not-whole.
:::

## Các con số lấy từ đâu

- *Khối lượng.* Giá trị ngắn của các nguyên tử khối chuẩn [@ciaaw2026], lấy từ bảng nguyên tố của bộ sách này. Chương trình giữ một bản riêng trong `examples/F5/formula/masses.go`, và một bài kiểm thử so hai bản với nhau. Với những nguyên tố không có nguyên tử khối chuẩn, chương trình báo lỗi và không đưa ra con số nào.
- *Kết quả in ra.* Mọi kết quả của chương trình, các thông báo của nó và các số đếm kí tự, số đếm byte đều lấy từ những lần chạy các tệp trong `examples/F5`. Các thông báo của trình biên dịch trong @sec:hlo-break-it là của Go 1.26.5 trên Linux. Phiên bản khác có thể dùng từ khác.
- *Go.* Những gì chương này nói về ngôn ngữ đã được đối chiếu với bản đặc tả của nó [@gospec2026], bài hướng dẫn đầu tiên của nó [@gostart2026] và một bài viết về xâu kí tự và byte [@pike2013].
- *Số công thức đúng* trong @exr:hlo-four-characters là từ một chương trình nhỏ đã thử mọi dòng chữ có từ một đến bốn kí tự.
- *Tự đặt ra.* Mười cái nhãn, bảng của người đồng nghiệp trong @exr:hlo-off-by-seventeen, người bạn, con mèo, và bốn chương trình trong @fig:hlo-check-message.

## Từ đây đi tiếp

Chương 2 hỏi làm sao bạn biết một chương trình là đúng, và nó lấy lỗi lệch một cùng bộ phân tích cú pháp của chương này làm những bệnh nhân đầu tiên. Chương 3 đọc tệp của các máy đo, với cùng những quy tắc cho thông báo lỗi. Ngăn xếp trở lại ở Chương 11, nơi một nhánh trong một cấu trúc viết bằng chữ mở ra một dấu ngoặc của riêng nó.

## Cùng trao đổi

1. Một chương trình âm thầm sửa các lỗi nhỏ, và nó đúng 99 trong 100 lần. Bạn có muốn dùng nó cho một danh sách thuốc không? Còn cho một danh sách đi chợ?
2. "Máy tính nhầm rồi." Khi nào thì câu này đúng, và trong những trường hợp khác thì ai đã nhầm?
3. Trong bài thực hành, một trong hai người phải quên rằng hydroxide là hydroxide. Trong đời sống hằng ngày, ở đâu thì có người chỉ làm theo quy tắc là tốt, và ở đâu thì không tốt?
