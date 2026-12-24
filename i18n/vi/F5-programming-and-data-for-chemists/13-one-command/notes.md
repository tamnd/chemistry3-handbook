---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/13-one-command/notes.md
source_hash: 41d68dc0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Git ra đời trong lúc vội. Những người cùng nhau viết Linux trước đó dùng một chương trình khác để giữ lịch sử, và tháng 4 năm 2005 giấy phép miễn phí của nó chấm dứt. Linus Torvalds bắt đầu viết một chương trình mới vào ngày 3 tháng 4. Ông báo cho những người khác vào ngày 6 tháng 4, và một ngày sau nó đã giữ lịch sử của chính mình [@wikipediagit2026].

Quy tắc SHA-256 thuộc về một họ quy tắc do Cơ quan An ninh Quốc gia Hoa Kỳ làm ra và được công bố năm 2001 [@wikipediasha2026]. Bản tiêu chuẩn đầu tiên có nó ra một năm sau. Nó được làm ra cho chữ kí và cho bí mật. Việc nó còn giữ cho các bảng số của người làm hoá học được ngay ngắn là một công dụng nhỏ thêm vào của một công cụ tốt.

Nhiều nhóm đã viết ra cách để các nhà khoa học giữ cho các phép tính của mình ngăn nắp. Năm 2013, Geir Kjetil Sandve và cộng sự đưa ra mười quy tắc. Quy tắc đầu tiên là: với mọi kết quả, hãy ghi lại nó đã được làm ra như thế nào [@sandve2013]. Greg Wilson và cộng sự viết về những gì là đủ tốt cho mọi người, kể cả người chưa học khoá tin học nào [@wilson2017]. Morgan Taschuk và Greg Wilson viết về chỗ khác nhau giữa một chương trình chạy được cho tôi và một chương trình chạy được cho người khác [@taschuk2017].
:::

## Dành cho thầy cô

::: note {for=teachers}
Phần lớn chương này dạy được mà không cần máy tính. Trước hết hãy cho lớp sắp xếp một ngăn kéo thật: một cái hộp có hai mươi tờ giấy, vài tờ là bản sao, vài tờ có ghi "mới". Cho các nhóm mười phút, rồi hỏi từng nhóm xem đâu là bản cuối cùng. Sau đó dạy @sec:onc-made với chính cái hộp ấy.

Cách chia đôi ở @sec:onc-find-the-day dạy rất hợp với một hàng mười phong bì dán kín. Trong mỗi phong bì có một tấm thẻ, "tốt" hoặc "hỏng", và mọi tấm thẻ sau tấm hỏng đầu tiên đều là hỏng. Lớp được mở từng phong bì một, và đoán trước xem sẽ cần mấy lần xem.

@lab:onc-a-stranger-types-it chưa có người nào làm thử. Hãy nói câu này trước khi bắt đầu, và nói lại lúc kết thúc: chúng ta thử cái thư mục, không thử người bạn. Một học sinh đọc chậm là người thử tốt nhất mà một thư mục có thể có. Hãy xếp các cặp sao cho không ai bị cười.

Cho một khoá ngắn, hãy lấy @sec:onc-made, @sec:onc-find-the-day, @sec:onc-one-character, @sec:onc-one-dot và @sec:onc-hand-over, và bỏ hết các đoạn mã.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả in ra là từ các lần chạy chương trình trong `examples/F5/cmd`, với Go 1.26.5 trên một máy chủ dùng Linux và bộ xử lí loại amd64. Các hằng số của enzyme được tính lần thứ hai bằng một chương trình Python không dùng chung dòng mã nào với chúng. Chương trình ấy cũng viết ra bảng `rates.csv`, và tệp giống nhau từng chữ một.
- *Các chấm của đồ thị C.* Chúng tôi lấy năm vị trí từ bức hình trên trang web của bài báo, bằng một chương trình nhỏ tìm điểm giữa của mỗi chấm. Sai số của chúng khoảng 0,003 trên trục ngang. Chúng tôi chưa hỏi các tác giả về chuyện này.
- *Số 25 trên một trăm.* Chúng tôi lấy các số đếm trong phần lời văn của nghiên cứu: 952 chương trình chạy được và 2878 dừng lại với một lỗi, tức là 25 phần trăm, và sau khi dọn dẹp là 1472 và 2223, tức là 40 phần trăm. Trong cả hai, các chương trình hết giờ được để ra ngoài. Phần tóm tắt ở đầu bài báo ghi 74 và 56 phần trăm cho những chương trình thất bại; đó là những cách đếm khác của cùng công trình ấy [@trisovic2022].
- *Số 17 phần trăm.* Nghiên cứu ấy cho tỉ số giữa còn và mất, không cho xác suất. Chúng tôi đã đọc phần tóm tắt chứ không đọc cả bài báo [@vines2014].
- *Những chiếc đĩa.* Con số 1,57 phần trăm là của 298 954 chiếc đĩa thuộc một công ty trong năm 2024 [@backblaze2025]. Nó không nói gì về chiếc đĩa trong một máy tính xách tay.
- *Tổng kiểm tra của các văn bản.* Chúng được tính bằng Go, và lần thứ hai bằng Python.
- *Bịa ra.* Thư mục trong ngăn kéo, lịch sử có mười bước cùng những người trong đó, người bạn có máy tính mới, các thư mục và các cặp tệp trong phần tự kiểm tra, bài báo có bốn chỗ thiếu.
- *Một lỗi tính được.* Số vòng xúc tác 838 ở @sec:onc-find-the-day đến từ các số đo thật, với một lỗi mà chúng tôi cố ý cài vào.

## Những gì tập sách này đã bỏ qua

Go làm được nhiều việc cùng một lúc. Những từ để tìm là *goroutine* và *channel*. Nó còn nói được rằng một hàm nhận bất cứ thứ gì làm được việc này hay việc kia, gọi là *interface*, và một hàm có thể được viết cho nhiều kiểu, nhờ *type parameters*. Chúng ta không dùng đến chúng, vì không bài toán nào trong tập sách này cần đến. Khi một chương trình của bạn quá chậm, trước hết hãy xem nó có làm việc gì hai lần không. Nếu vẫn quá chậm thì trang giới thiệu Go từng bước trên web của Go là chỗ tốt để bắt đầu. Các dự án lớn còn giữ cả chiếc máy tính trong một tệp, có hệ điều hành và mọi phiên bản, để người lạ khởi động nó như một chương trình. Từ để tìm là *container*.

## Từ đây đi tiếp

Đây là chỗ kết thúc của tập sách, và là chỗ bắt đầu của những tập khác. Dữ liệu chuẩn cùng độ không đảm bảo của chúng ở F3. Những kế hoạch viết ra trước khi bắt tay vào việc, và các bản báo cáo, thuộc về F13. Ở X8, người ta nghiên cứu xem chuyện gì xảy ra khi nhiều kết quả được đo lại. Ở Q2 bạn tính các phân tử, và ở đó người khác phải lặp lại được một phép tính đã mất cả tuần. Hãy mang theo thư mục của bạn.

## Cùng trao đổi

1. Một bài báo có dữ liệu mở thì dễ bị phê bình hơn một bài không có. Như thế có công bằng với các tác giả không?
2. Một học sinh tìm ra một sơ suất ở nhãn của một hình nổi tiếng. Nên viết bức thư ấy như thế nào?
3. Ai nên trả tiền cho một kho lưu trữ giữ các tệp suốt năm mươi năm?
