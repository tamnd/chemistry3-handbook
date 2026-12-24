---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/notes.md
source_hash: 2a578ba0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trước khi có những dạng tệp chung, một phòng thí nghiệm đổi thiết bị có thể mất các phổ cũ, dù những chiếc đĩa vẫn còn đó. Năm 1988, Robert McDonald và Paul Wilks mô tả JCAMP-DX cho phổ hồng ngoại [@mcdonald1988]. Ý tưởng đơn giản: chỉ dùng những kí tự mà máy tính nào cũng biết, đặt tên trước các giá trị, và có một phép kiểm tra ở cuối dòng nén. Về sau nó được mở rộng cho các loại phổ khác. Chúng tôi đã đọc một phần bài báo của họ, và lấy từ đó ví dụ với 53 số đo cùng bảng các dấu.

MassBank bắt đầu ở Nhật Bản như một bộ sưu tập mở các phổ khối, và nhiều phòng thí nghiệm gửi bản ghi của họ đến đó [@horai2010]. Chúng tôi chỉ đọc phần tóm tắt của bài báo. Các bản ghi trong chương này lấy từ thư mục tệp công khai của bộ sưu tập, và mỗi bản ghi có giấy phép trong phần đầu.
:::

## Dành cho thầy cô

::: note {for=teachers}
Không cần máy tính. Hãy in mười dòng của @fig:fil-check-odd bằng chữ to và để từng đôi học sinh đi tìm lỗi trước khi có ai nói đến chữ "tệp". Rồi làm dòng nén trên bảng, mỗi học sinh nhận một mẩu.

Có bốn ý nghĩ cản đường, và chương này gặp từng ý: tệp là một cái bảng (@sec:fil-light-to-text), nhìn thì không làm thay đổi gì (@mis:fil-spreadsheet-shows), trường trống là số không (@sec:fil-empty), và các con số tự nói lên mọi điều (@mis:fil-file-is-the-data). Chỉ với ý thứ hai chúng tôi có một con số đếm được từ tài liệu [@ziemann2016]. Với các ý còn lại, chúng tôi không biết nghiên cứu nào.

@lab:fil-ten-glasses chưa có người nào làm thử, và mọi con số trong đó đều được tính ra. Thầy cô hãy tự làm trước, với những điện thoại mà lớp có. Một số điện thoại giữ nguyên độ phơi sáng từ tấm này sang tấm sau, và khi ấy điều bất ngờ không đến. Phần hay nhất là bước cuối, tấm thẻ. Hãy đổi các tấm thẻ giữa các nhóm, và để mỗi nhóm viết ra những câu hỏi của mình.

Cho một tiết học ngắn, hãy dùng @sec:fil-six-questions, @sec:fil-two-points và @sec:fil-raw-stays. Chúng đứng được mà không cần phổ nén.
:::

## Các con số lấy từ đâu

- *Các lần đo enzyme.* Ba tệp từ dữ liệu của Frère, Verlaine và Matagne [@frere2023], doi 10.5281/zenodo.10059024, theo giấy phép CC BY 4.0. Chúng nằm trong `data/F5/frere-raw` đúng như khi đến, từng byte một. Việc một chương trình bảng tính đã tạo ra dấu chấm thứ hai là lời đoán của chúng tôi. Các tác giả không nói điều đó.
- *Phổ nén.* Ví dụ thử trong bài báo của McDonald và Wilks [@mcdonald1988]. Tiêu đề, chủ sở hữu và đơn vị của x trong tệp nhỏ là của chúng tôi, và dòng bị mất dấu cũng vậy.
- *Caffeine.* Ba bản ghi của MassBank từ Eawag [@eawagcaffeine], theo giấy phép CC BY. Khối lượng các nguyên tử trong @exr:fil-mass-spectrum là của những đồng vị nhẹ nhất, đã làm tròn.
- *Tên các gen.* Các con số đếm lấy từ Ziemann, Eren và El-Osta [@ziemann2016]. Chúng tôi đã đọc bài báo này.
- *Kết quả in ra.* Mọi kết quả in ra đến từ những lần chạy các chương trình trong `examples/F5` với Go 1.26.5 trên Linux.
- *Mười chiếc cốc.* Tính ra, với độ hấp thụ 0,06 cho mỗi giọt và quy tắc cho điểm ảnh ở @pit:sol-pixel-is-not-light. Với máy ảnh hay giúp, chúng tôi để trung bình của tấm ảnh không đổi, còn cốc chiếm ba phần tư tấm ảnh.
- *Bịa ra.* Chiếc cốc trong phần tự kiểm tra của mục đầu, năm dung dịch có một chỗ trống, dòng bị mất, số đo 0,0972 đã bị đổi, phần đầu có chữ "blue 3", các giá trị của bức ảnh, và mọi tệp trong bài tập trừ tệp của caffeine.

## Từ đây đi tiếp

Chương 4 vẽ những gì chương này đã đọc. Chương 5 khớp một đường qua đó, và enzyme sẽ trở lại. Chương 12 hỏi một máy chủ công cộng để lấy các bản ghi, và câu hỏi đầu tiên của nó sẽ là câu hỏi của chương này: tệp nói gì về chính nó?

## Cùng trao đổi

1. Một chương trình bảng tính biến tên thành ngày tháng, và nó làm vậy để giúp. Ai nên thay đổi: chương trình, những người dùng nó, hay các tên?
2. Thầy cô yêu cầu bạn nộp một bảng sạch, không có ghi chú. Bạn đã sửa ba giá trị. Bạn nộp gì?
3. Mọi bài báo có nên công bố kèm các tệp thô của mình không? Hãy nghĩ ra một lí do ủng hộ và một lí do phản đối.
