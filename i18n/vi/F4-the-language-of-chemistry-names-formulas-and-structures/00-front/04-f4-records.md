---
title: Tra một chất như thế nào
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/00-front/04-f4-records.md
source_hash: 321f0a1c
translator: agent:vi-2026-12
reviewed_by: ""
---

Với cuốn sách này, bạn sẽ làm việc này cả trăm lần, và sau đó còn cả nghìn lần nữa: bạn có một từ, và muốn biết từ ấy gọi chất nào. Câu trả lời nằm trong một bản ghi mở. Nơi chúng tôi hay dùng nhất là PubChem, một bộ sưu tập miễn phí của Thư viện Y khoa Quốc gia Hoa Kì [@pubchem2026]. Nó có một ô tìm kiếm, và ô ấy nhận cả bốn cách nói của chúng ta: tên, công thức, dòng chữ, và cả khoá hay số CAS.

Nhìn vào một bản ghi, ta tưởng một người cẩn thận nào đó đã viết ra tất cả. Thật ra nó giống một bức tường dán đầy những mẩu giấy của hàng trăm bàn tay và vài chương trình. Có mẩu lúc nào cũng đúng, có mẩu thường đúng, có mẩu chỉ là lời đồn. Biết ai đã viết thì bạn phân biệt được, và @fig:f4-a-record cho thấy điều đó với một bản ghi.

::: figure fig:f4-a-record {fig=f4-00-a-record width=1.0}
Tám ô trong bản ghi của caffeine, như chúng tôi đọc ngày 23 tháng 12 năm 2026. Các dấu ngoặc cho biết mỗi ô từ đâu mà có. Nếu bạn chưa biết hết những từ này, chỉ cần nhìn màu. Sau Chương 12, hãy quay lại đây.
:::

| Ô | Nó nói gì | Tin được khi | Cẩn thận |
| :-------- | :---------------- | :---------------- | :-------------------- |
| hình vẽ | nguyên tử nào nối với nguyên tử nào | chất là phân tử | muối, kim loại hay hỗn hợp không có một hình vẽ duy nhất |
| tên theo quy tắc | hình vẽ, nói bằng lời | vẽ lại phân tử | một chương trình đã chọn nó, và sách khác có thể chọn một tên khác cũng đúng |
| công thức | mỗi loại có bao nhiêu nguyên tử | tính khối lượng mol | nước trong tinh thể cũng được tính, nên hãy xem có nước hay không |
| SMILES | hình vẽ, viết thành một dòng | đưa cho một chương trình | bộ sưu tập khác có thể viết một dòng khác cho cùng phân tử ấy |
| InChIKey | một mã ngắn làm ra từ hình vẽ | tìm cùng một chất trong bộ sưu tập khác | phức chất và muối, xem @sec:smi-chance |
| số CAS | một chỗ trong sổ đăng kí | chai lọ, nhãn, đơn đặt hàng | nó có thể đã cũ, hoặc thuộc về dạng ngậm nước |
| tên khác | người ta gọi chất ấy là gì | tìm ra bản ghi | một tên khác có thể sai |

Hãy nhìn hai dòng cuối trong hình. Người ta đã gửi vào 458 cái tên của caffeine mà PubChem giữ lại, và thêm 269 tên nữa mà một chương trình đã bỏ ra, vì nó thấy chúng "potentially erroneous", nghĩa là có thể sai. Vậy một cái tên trong danh sách cho bạn biết có người đã dùng nó như thế. Nó không cho biết dùng như thế có đúng hay không.

Các số CAS đã bỏ là một cái bẫy khác. Có thời sổ đăng kí đã cấp cho caffeine thêm hai số nữa, rồi sau đó rút lại. Cả hai đều qua được phép thử chữ số kiểm tra mà bạn sẽ gặp ở Chương 12. Chữ số kiểm tra phát hiện được một lần gõ nhầm. Nó không thể biết về sau sổ đăng kí đã làm gì.

## Bốn bước

1. **Vào bằng kí hiệu chính xác nhất mà bạn có.** Tốt nhất là InChIKey, rồi đến số CAS, rồi đến tên theo quy tắc. Tên trên hàng hoá đứng cuối cùng.
2. **Tìm nhân chứng thứ hai.** Hãy so một ô mà bạn chưa dùng để vào. Bạn đã gõ tên thì hãy nhìn công thức. Nó có những nguyên tố mà bạn nghĩ là phải có không? Nếu nhãn ghi sodium mà công thức không có natri, bạn đang ở nhầm trang.
3. **Tìm nước và tìm tay.** Trong công thức có dấu chấm và nước không? Nhãn và bản ghi có cùng có nước không? Nếu hình vẽ có nét nêm thì trên nhãn phải có một chữ như *R*, *S*, L hoặc D. Nếu chỉ một bên có, thì có thể hai bên đang nói về hai thứ khác nhau.
4. **Ghi lại những gì bạn đã dùng:** tên bộ sưu tập, số của bản ghi và ngày. Một bản ghi có thể thay đổi sau một đêm. Tờ giấy bạn ghi thì không.

Hãy làm thử bốn bước này ngay bây giờ với một từ trên một gói đồ trong bếp nhà bạn. Chương 1 có một bài thực hành làm việc ấy với hai mươi từ (@lab:nam-label-hunt).

## Bản ghi không phải là gì

Bản ghi còn có một phần về các mối nguy hiểm. Phần ấy nói về chất tinh khiết trong phòng thí nghiệm hoặc trong nhà máy, không nói về một nhúm nhỏ trong bát canh của bạn. Ngược lại, bản ghi không có cảnh báo thì cũng không hứa rằng chất ấy vô hại. Có thể chỉ là chưa ai xem xét. Vì vậy, bản ghi không cho bạn biết được ăn gì, uống gì hay trộn gì. Khi có câu hỏi như thế, hãy hỏi dược sĩ, bác sĩ hoặc trung tâm chống độc. Nếu đã có người nuốt phải thứ gì, đừng đi tìm bản ghi. Hãy gọi điện. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.
