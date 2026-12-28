---
title: Ghi chú
source: content/P6-statistical-thermodynamics/09-leftover-entropy/notes.md
source_hash: 33a16bce
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Carbon monoxide có mặt đầu tiên. J. O. Clayton và William Giauque công bố các lượng nhiệt của nó năm 1932. Năm 1933, Giauque và Muriel Ashley viết về nước đá, và các bài báo về sau coi công trình ấy là nơi phát hiện ra rằng nước đá giữ lại entropy [@li2024ice]. Nhan đề mở đầu bằng "Molecular Rotation in Ice at 10 K", tức là "Sự quay của phân tử trong nước đá ở 10 K", vậy lúc đầu họ nghĩ đến những phân tử vẫn còn quay khi lạnh. Năm 1935, Linus Pauling công bố phép đếm cho nước đá, và trong nhan đề ông nhắc đến "những tinh thể khác có đôi chút ngẫu nhiên" [@pauling1935]. Vậy khoảng hụt đã biết trước, và phép đếm giải thích nó mà không cần chuyển động nào. Phép đo kĩ đến sau đó một năm, của Giauque và John Stout [@giauque1936]. Đó là phép thử cho phép đếm, và phép đếm đã qua được. (Các bài báo này không đọc miễn phí được. Chúng tôi biết nhan đề và năm của chúng, và biết kết quả của chúng qua các bài báo về sau [@kozliak2008; @feistel2006; @li2024ice].)
:::

::: note {for=history}
Suốt hơn ba mươi năm, không ai biết con số chính xác, kể cả với nước đá phẳng. Năm 1967, Elliott Lieb tìm ra nó cho tấm phẳng vô tận [@lieb1967]. Với nước đá thật, có những vòng sáu phân tử, đến nay chưa ai biết con số chính xác nào [@li2024ice]. Chỉ có các ước lượng, và chúng rất tốt.
:::

::: note {for=history}
Cái đỉnh ở 72 K có câu chuyện riêng. Năm 1972, S. Kawada công bố về nước đá có potassium hydroxide, và ngay nhan đề đã nói đến sự chuyển từ một chất rắn sang một chất rắn khác. Năm 1984, Tajima, Matsuo và Suga công bố các lượng nhiệt của nước đá nặng với cùng sự giúp đỡ ấy. Năm và nhan đề lấy từ danh sách các bài báo trong [@kozliak2008].
:::

## Các con số của chúng tôi

Các nhiệt dung của nước đá đến từ một công thức được chỉnh cho khớp với các phép đo của cả một thế kỉ [@feistel2006; @iapws2009]. Với hơi nước, chúng tôi lấy 44,01 kJ/mol từ dây đốt của [@wagman1968]. Ở 25 °C, khoảng hụt là 3,27 với các con số này; 3,39 với mô hình tốt hơn về phân tử trong các bảng; và 3,05 với lượng nhiệt từ áp kế. Vậy chữ số đầu thì chắc chắn, chữ số thứ hai thì không.

Các phép đếm trên những tấm nước đá là của chương trình của chúng tôi, `data/P6/ice-counts`. Với tấm nhỏ nhất, nó đi qua từng cách trong 256 cách đặt. Với chín phân tử, một chương trình thứ hai làm như thế với tất cả 262 144 cách. Các tấm lớn hơn thì nó đếm theo từng hàng. Hai cách đếm khớp nhau ở những chỗ làm được cả hai.

Các mũi tên, các lần gieo và các cách lấp đầy trong hình vẽ đến từ số ngẫu nhiên với số khởi đầu cố định. Chưa có người nào làm thử hai bài thực hành, và mười lăm phút cho cuộc đi săn là do chúng tôi đoán.

## Một câu hỏi còn bỏ ngỏ

Trong bài thực hành, khoảng hụt giảm từ 3,21 xuống 2,69 khi nước ấm hơn. Chúng tôi đổ cho hơi nước, vì nó không phải là khí lí tưởng. Đó là một lời khẳng định, và bạn thử được nó. Hãy lấy thể tích đo được của hơi nước và đặt nó vào chỗ của $RT/p$ trong công thức nằm sau @eq:ice-cc. Khoảng hụt có đứng yên không? Chúng tôi chưa làm việc này.

## Chương này dẫn đến đâu

Chương 10 có lực kéo giữa các phân tử của một chất khí, thứ mà bài thực hành cần đến ở cuối. Chương 13 trở lại với các dấu trên mạng lưới. Ở đó các láng giềng có một cái giá, và mạng lưới phải chọn giữa trật tự và nhiều cách. E9 có thứ nước đá già và lạnh của sao chổi và các vệ tinh, thứ đã có nhiều thời gian hơn mọi phòng thí nghiệm.

## Các sách khác

Bài báo của Evguenii Kozliak và Frank Lambert ngắn và đọc miễn phí được [@kozliak2008]. Nó có bảng các tinh thể biết nhớ, và nó tranh luận về các lí do. Bài báo của Rainer Feistel và Wolfgang Wagner cũng đọc miễn phí được [@feistel2006]. Mục 3 của nó có phần entropy mà nước đá giữ lại.

## Hãy trò chuyện

1. Một bộ bài mới có thứ tự đã biết. Một bộ khác được xáo rồi dán lại. Bộ nào có nhiều entropy hơn, và ai phải biết điều gì thì câu trả lời của bạn mới đúng? Bộ bài đã dán có giống nước đá không?
2. Pauling nói "nếu các nguyên tử không biết gì về nhau", mà các nguyên tử thì có biết. Khi nào một giả thiết sai là đủ tốt? Làm sao biết được điều đó khi không có câu trả lời chính xác?
3. Giả sử khoảng hụt đã ra 5,8 chứ không phải 3,3. Khi ấy bạn sẽ kể câu chuyện nào về nước đá? Có phải con số nào cũng giải thích được sau khi đã biết nó không?

Và một việc để làm. Hãy nhìn các bọt khí và vết nứt trong một viên nước đá, rồi nhìn một bông băng trên cửa sổ hoặc trong ngăn đá. Trong những thứ bạn thấy, thứ nào tính vào entropy dư, và thứ nào không? Hai bông băng có cùng hình dạng thì có các nguyên tử hydrogen nằm theo cùng một cách không?
