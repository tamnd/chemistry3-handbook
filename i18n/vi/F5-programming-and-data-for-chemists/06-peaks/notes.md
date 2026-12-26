---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/06-peaks/notes.md
source_hash: f2ffdcef
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trước khi có chương trình, người ta tìm diện tích của một pic bằng thước, hoặc cắt nó ra khỏi giấy rồi đem cân [@forssen2026]. Cái cân làm đúng việc của chín dòng lệnh của chúng ta. Nó cộng, và nó không hề dự vào câu hỏi phải cắt ở đâu. Vạch thẳng đứng hạ từ thung lũng có từ thời ấy, và đến nay phần lớn chương trình vẫn chọn nó trước tiên.

Cái chuông có đuôi đã được dùng cho sắc kí đồ ít nhất từ một bài báo của Eli Grushka năm 1972. Chúng tôi biết điều này từ một bài bách khoa toàn thư [@wikipediaexgaussian2026] và chưa mở bài báo ấy.
:::

## Dành cho thầy cô

::: note {for=teachers}
Mọi thứ trong chương này đều làm được trên giấy kẻ ô. Hãy đưa cho lớp bản ghi của @fig:pks-floor-on-tail mà không có nền, để mỗi em tự vẽ một cái nền rồi cộng các dải. Hãy viết mọi diện tích lên bảng trước khi có ai giải thích. Độ tản mát trên bảng chính là bài học. Chúng tôi đoán nó sẽ lớn hơn lớp tưởng, nhưng chưa ai thử giúp chúng tôi.

Chúng tôi đã tìm những nghiên cứu về việc người học nghĩ gì về diện tích và nền, và không thấy nghiên cứu nào. Ba ý nghĩ sai trong chương này là điều chúng tôi phỏng đoán, không phải điều ai đó đã đo. Chúng tôi cũng tìm một nghiên cứu xem hai người vẽ nền bằng tay thì khác nhau bao nhiêu. Một bài báo năm 2026 về các pic đứng trên đuôi nói thẳng rằng một người phân tích đã làm hết mọi việc, và độ tản mát giữa những người phân tích thì chưa được nghiên cứu [@enmark2026]. Một lớp ba mươi người có thể làm việc đó.

Chưa có người nào làm thử @lab:pks-drop-on-film. Nếu tiết học ngắn, hãy lấy @sec:pks-seven, @sec:pks-foot và @sec:pks-on-a-tail. Có thể bỏ qua các đoạn mã, vì bên cạnh đoạn nào cũng có một phép tính bằng tay.
:::

## Các con số lấy từ đâu

- *Tính ra.* Các con số cho chuông và cho chuông có đuôi đến từ những chương trình trong `examples/F5/cmd` có tên bắt đầu bằng `06-`. Một chương trình thứ hai, viết bằng ngôn ngữ khác và dùng công thức cho diện tích dưới cái chuông, cho cùng các giá trị.
- *Số của người khác.* 40 000 cặp pic là lấy từ một bài báo mà chúng tôi đã đọc phần phương pháp và phần kết quả [@forssen2026]. Các sai số trên đuôi lấy từ bài báo của Enmark và cộng sự [@enmark2026]. Tom O'Haver, trong trang viết về diện tích của ông, cũng nói rằng nhát cắt ở thung lũng chỉ đúng với những pic có độ cao và hình dạng gần như nhau, đứng trên nền bằng [@ohaver2026].
- *Đo được.* Furan và mẫu trắng lấy từ số liệu của Fischer và các cộng sự [@fischer2023], theo giấy phép CC BY 4.0. Thư mục `data/F5/liquid-chromatogram` ghi rõ chúng tôi đã lấy những tệp nào và đã đổi những gì: dấu phẩy thập phân và dấu tab, không đổi con số nào.
- *Của chúng tôi.* Quy tắc năm số đo trong độ rộng ở nửa độ cao, và thứ tự các loại nền ở @sec:pks-ask, là lời khuyên. Chúng suy ra từ các con số ở đây, và sách khác có quy tắc khác.
- *Bịa ra.* Hai người ở đầu chương, khu chợ, phòng thí nghiệm có sản phẩm phụ, Ann và Bo, các con số trong bảng ở @sec:pks-lab-stays và mọi con số trong các bài tập, trừ @exr:pks-amount, bài có độ dốc lấy từ các dung dịch chuẩn đã đo.

## Từ đây đi tiếp

Chương 7 nhìn cũng những số đo ấy theo cách khác, như một tổng của các sóng, và ở đó bạn sẽ biết một bộ lọc làm gì với một pic. Vì sao các dải rộng ra trong cột, và làm thế nào để có $R_\mathrm{s}$ tốt hơn, thì A3 và A4 sẽ kể. Một diện tích trở thành một lượng chất ra sao thì có ở A1, Chương 11. Chuyện một giọt màu loang ra có ở S7 và P8.

## Cùng trao đổi

1. Một phòng thí nghiệm để chương trình chọn mọi cái nền, vì "như thế thì không ai gian lận được". Như vậy có công bằng không? Có đúng không?
2. Hai người không đồng ý với nhau về một cái nền, và kết quả sẽ quyết định một nhà máy có phải dừng hay không. Ai nên quyết định, và nên viết ra trước những gì?
3. Còn ở đâu ta cũng trừ đi một thứ mà ta chưa từng nhìn thấy: trong một bản thu chi, trong một cuộc bầu cử, trong thời tiết?
