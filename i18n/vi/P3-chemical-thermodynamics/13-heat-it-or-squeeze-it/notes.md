---
title: Ghi chú
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/notes.md
source_hash: 0ad53b6d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lần tranh cãi đầu tiên về con số này

::: note {for=history}
Từ rất lâu trước năm 1923, một bảng số và một cái ống đã nói khác nhau về ammonia. Fritz Haber kể câu chuyện này ở Stockholm năm 1920 [@haber1920]. Ông bắt đầu với phản ứng ấy vào năm 1904. Walther Nernst có một định lí mới về nhiệt, và bây giờ có thể *tính* cân bằng từ nhiệt của phản ứng cùng một hằng số cho mỗi chất khí. Với ammonia, con số của ông không khớp với các phép đo của Haber. Cả hai đo lại, Nernst ở áp suất cao, còn Haber cùng Robert le Rossignol ở áp suất của không khí và cẩn thận hơn trước. Cuối cùng, Haber nói, khoảng chênh là do giá trị của hydrogen mà người ta dùng thời ấy. Vậy lần đó lỗi cũng nằm trong bảng số. Trong chương này, có lẽ đó là một lượng nhiệt, còn vào những năm ấy, đó là một con số thuộc về entropy.
:::

Haber đã bỏ bài toán này, và năm 1908 ông trở lại với nó cùng le Rossignol. Máy nén của họ lên được 200 atmôtphe, nên áp suất được chọn là thế. Với manganese và sắt, khí chỉ phản ứng đủ nhanh ở trên 700 °C. Họ tìm những kim loại làm việc được ở giữa 500 và 600 °C, và tìm thấy uranium và osmium. Khi ấy khí rời chất xúc tác với khoảng 5 phần trăm ammonia, và nó chạy theo vòng [@haber1920]. Hãy nhìn @fig:sqz-map-of-ammonia: ở 200 atmôtphe và 550 °C, cân bằng có 12. @fig:sqz-haber-and-1909 vẽ con đường từ đó đến nhà máy.

::: figure fig:sqz-haber-and-1909 {fig=p3-13-haber-and-1909 width=1}
Từ một câu hỏi đến thức ăn cho hàng triệu người, với các năm lấy từ bài giảng của Haber và của Bosch. Khoảng cách trên đường này không theo tỉ lệ. Số cuối cùng là một ước lượng của người khác.
:::

Carl Bosch biến nó thành một nhà máy. Bài giảng Nobel của ông đọc như một danh sách những thứ bị hỏng [@bosch1932]. Khó trị nhất là thép. Hydrogen lấy carbon ra khỏi nó, và những cái ống dày nổ tung sau 80 giờ. Một ước lượng nói rằng năm 2008, cứ 100 người thì 48 người ăn thức ăn được trồng bằng nitơ từ quá trình này [@ritchie2017]. Tập T1 mở đầu bằng một nhà máy như thế.

## Những chỗ còn dở dang

- *Các entropy.* Ở 25 °C chúng đủ tốt: CODATA cho 0,05 J/(K mol) với ammonia và ít hơn với hai đơn chất [@cox1989]. Nhiệt dung của ammonia nóng thì phải tính cẩn thận, vì phân tử này tự lộn ngược như một cái ô trước gió trong khi nó dao động. Trang của JANAF coi kết quả là tốt đến 0,025 J/(K mol) ở 1000 K [@janaf1998]. Tập P6 sẽ trở lại chuyện này.
- *Ống đối với nhiệt lượng kế.* Khoảng chênh 0,4 kJ/mol ở @fig:sqz-three-values-of-one-heat đã có từ lâu. Các bảng JANAF nói rằng nó chưa có lời giải [@janaf1998], và trang ấy có từ năm 1977. Có thể công trình mới hơn đã giải quyết xong. Chúng tôi không tìm thấy trang nào nói về việc này mà mở ra đọc được.
- *Phương trình cho khí.* Chúng tôi dùng phương trình Peng-Robinson mà không có con số riêng cho từng cặp khí. Ở 10 đến 100 atmôtphe và trên 325 °C, điều này gây hại ít. Ở 1000 atmôtphe thì không ai nên tin nó khi chưa thử.
- *Áp kế.* Chúng tôi không tìm thấy con số nào cho độ không đảm bảo của áp suất năm 1923, và một phần trăm ở @fig:sqz-budget-of-errors là đoán.
- *Điểm ở 325 °C.* Nó có độ lệch lớn nhất trong tất cả, và nó chỉ là một điểm. Nếu ở đó ammonia chưa đạt đến cân bằng thì kết quả trông cũng y như vậy. Các tác giả đã đi từ cả hai phía tới để loại trừ điều này.
- *Người học nghĩ gì.* Với những ý nghĩ sai về áp suất và về quy tắc thì có nghiên cứu. Với ý nghĩ rằng một mô hình tốt hơn luôn đến gần hơn, chúng tôi không tìm thấy nghiên cứu nào. Nếu bạn biết một nghiên cứu như thế, hãy viết cho chúng tôi.

## Các bài thực hành

Cả hai bài thực hành đều làm bằng bút chì. Chúng tôi đã làm chúng bằng một chương trình, và chưa có bạn đọc nào làm. Chưa có ai chơi thử với các tấm thẻ của mười nhà máy. Các con số năm 1923 được gõ lại hai lần từ ảnh chụp trang báo, cả hai lần đều do một chương trình. Vẫn cần một người đặt tờ báo cạnh tệp số liệu.

## Các sách khác

Giáo trình hoá lí nào cũng có phương trình van 't Hoff, và phần lớn có hỗn hợp ammonia ở một hay hai nhiệt độ. Hãy so xem họ xử lí khí trơ thế nào, và họ có nói rõ giữ gì không đổi hay không. Bài báo của Larson và Dodge có bản quét để đọc [@larson1923]. Các bài giảng của Haber và Bosch có miễn phí trên mạng, cùng hình vẽ các cái ống [@haber1920; @bosch1932].

## Cùng trao đổi

1. Chúng tôi đã giữ lí thuyết tốt hơn dù nó lệch nhiều hơn. Khi nào làm thế là đúng, và khi nào là cố chấp?
2. Những người lập bảng có bốn cái ống ở một phía và các nhiệt lượng kế ở phía kia, và họ đã in số của nhiệt lượng kế. Bạn thì sẽ in số nào, và sẽ viết gì bên cạnh?
3. Giả sử đáp số lí tưởng trúng ở cả bốn áp suất. Bạn có tìm ra lỗi trong nhiệt không? Điều này nói gì về những kết quả khớp ngay từ lần thử đầu tiên?
