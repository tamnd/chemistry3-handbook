---
title: Lời nói đầu
source: content/F5-programming-and-data-for-chemists/00-front/01-f5-preface.md
source_hash: e057e0e6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngày thứ Hai tháng Ba, hai người đo cùng một phẩm màu trong cùng một thiết bị. Mỗi người nhận một tệp có khoảng một trăm con số, và mỗi người tìm ra 0,47 cho chiều cao của một dải. Họ ghi con số ấy vào báo cáo, và cả hai bản báo cáo đều tốt.

Một năm sau có người hỏi: "Anh chị làm thế nào ra con số này?" Người thứ nhất mở một thư mục. Trong đó là tệp của ngày thứ Hai ấy, chưa ai đụng đến, và bên cạnh là một chương trình ngắn cùng một tấm thẻ mười dòng. Chị gõ một dòng rồi chờ một lát. 0,47. Người thứ hai cũng mở một thư mục. Trong đó có `final`, `final2` và `final_new`. Tệp này cho 0,47, tệp kia cho 0,52, tệp nọ cho 0,44. Con số nào đã nằm trong báo cáo? Anh nhìn màn hình rất lâu.

::: figure fig:f5-two-desks {fig=f5-00-two-desks width=1}
Một phép đo, và hai cái bàn một năm sau. Hai người, các tệp và ba con số là tự đặt ra.
:::

Anh không phải là nhà hoá học kém hơn chị. Chỉ là chưa ai nói với anh rằng con đường từ thiết bị đến con số cũng là một phần của thí nghiệm. Có thể viết con đường ấy ra giấy, như viết các thể tích và các thời điểm. Và có một ngôn ngữ để viết mà không bỏ ngỏ điều gì, vì một cái máy phải làm theo được. Ngôn ngữ ấy là chương trình.

Cuốn sách này dạy bạn viết những chương trình như vậy, từ dòng đầu tiên. Bạn không cần từng nhìn thấy chương trình nào. Sách dùng ngôn ngữ Go, vì Go miễn phí, có ít từ, và kêu ca từ sớm.

## Đọc xong, bạn làm được gì

- Đọc to một chương trình nhỏ, và nói nó sẽ in ra gì trước khi chạy nó.
- Kiểm thử một chương trình, để có thể tin nó được đôi chút.
- Mở một tệp từ thiết bị đo mà không ai giải thích cho bạn, và thấy trong đó thiếu gì.
- Vẽ một đồ thị không nói dối, và tìm ra chỗ một đồ thị khác nói dối.
- Khớp một đường cong, và nói được khi nào máy tính đã khớp đẹp mà vẫn sai.
- Đo một pic, làm ra một phổ, và theo dõi hai mươi bốn phản ứng cùng một lúc.
- Hỏi một danh sách hằng số cân bằng xem trong chai nước có những gì.
- Gieo xúc xắc cho ba mươi phân tử trong một tế bào, và biết tin câu trả lời được đến đâu.
- Đưa một phân tử cho chương trình, và đếm số vòng của nó.
- Hỏi một cơ sở dữ liệu cho lịch sự, và nghi ngờ câu trả lời của nó cũng lịch sự như thế.

Chương nào cũng có một thói quen đáng giá hơn cả chương trình. Thói quen ấy bắt được con số trông thì đúng mà không đúng. @sec:f5-wrong-numbers gom cả mười ba thói quen trên một trang.

## Cột mốc

Ở cuối Chương 13, bạn lấy số liệu mở của một bài báo, 405 số đo của một enzyme. Bạn gõ một dòng. Một hình và hai hằng số hiện ra, trong năm tệp, và chương trình nói rằng từng kí tự trong đó đúng là kí tự mà chúng tôi đã nhận được (@sec:onc-one-dot). Rồi bạn đưa thư mục cho một người bạn và im lặng trong mười lăm phút (@sec:onc-friend). Đó là bài thực hành khó nhất của cuốn sách.

## Bạn cần gì

Từ Tập F1, bạn cần luỹ thừa và logarit, độ dốc, và diện tích dưới một đường cong. Từ Tập F3, bạn cần độ lệch chuẩn và đường thẳng đi qua các điểm. @sec:f5-are-you-ready có mười hai câu hỏi, và câu nào cũng chỉ ra trang sách giúp được bạn.

Bạn *không* cần máy tính để đọc cuốn sách này. Kết quả nào in ra cũng có sẵn trên trang giấy, và gần như ý nào cũng thử được bằng bút chì, bằng thẻ giấy hoặc bằng mấy cái đĩa nhỏ. Có máy tính thì vui hơn, và @sec:f5-first-hour đưa bạn đến chương trình đầu tiên của mình. Nếu từng có ai bảo rằng lập trình không dành cho bạn, hãy bắt đầu ở @sec:f5-if-you-are-afraid.

## Sách này được làm và kiểm tra thế nào

Một tác giả lên kế hoạch và dẫn dắt bộ sách này. Các tác tử AI viết phần lớn lời văn, hình vẽ và chương trình của tập này. Hai tác tử AI khác đọc từng chương, một tác tử đọc về hoá học và cách dạy, một tác tử đọc về an toàn. Máy có thể viết một chương trình sai rồi khen nó, nên chúng tôi đã kiểm tra:

- Mỗi chương trình trên những trang này là một tệp trong kho mã, và có 123 bài kiểm thử chạy trên các chương trình ấy. Những gì một chương trình in ra trên trang sách là những gì nó đã in ra cho chúng tôi, với Go 1.26.5 trên Linux.
- Nhiều con số được một chương trình khác tính lại lần thứ hai. Phần ghi chú nói đó là những con số nào.
- Giá trị đo được lấy từ những bài báo và bộ dữ liệu có ghi tên. Con số nào chúng tôi nghĩ ra thì có chữ "tự đặt ra", và đường cong nào do tính mà có thì cũng ghi rõ như vậy.

**Những việc còn chưa làm.** Chưa có người nào đọc trọn cuốn sách này, và chưa có người nào được đào tạo về an toàn đọc các trang của nó. Chưa có người nào làm bài nào trong các bài thực hành, và trang nào trong số ấy cũng nói rõ như vậy. Chưa có ai chưa từng viết chương trình mà thử đọc chương đầu tiên, và đó chính là phép thử sẽ dạy chúng tôi nhiều nhất. Chúng tôi chưa chạy thứ gì trên Windows hay trên máy Mac, còn bộ xử lí của phần lớn điện thoại thì mới chỉ thử trong một bộ giả lập (@sec:onc-other-machine).

Bản tiếng Việt cũng do các tác tử AI viết theo bản tiếng Anh. Chưa có thầy cô nào dạy bằng tiếng Việt đọc lại nó.

Sách sẽ có lỗi. Thấy lỗi nào, hãy báo ở github.com/tamnd/chemistry3-handbook.
