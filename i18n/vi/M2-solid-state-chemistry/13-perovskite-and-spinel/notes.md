---
title: Ghi chú
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/notes.md
source_hash: d8ff67e1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Các khoảng cách và góc do một chương trình của chúng tôi tính từ các tệp của Crystallography Open Database. Chúng nằm trong `data/M2/frames`. Chúng tôi không mở những bài báo đứng sau các tệp ấy. Một tệp về barium titanate không ghi phép đối xứng nào, và chúng tôi tự viết chúng ra [@cod2100858].

Bảng 576 chất rắn là bảng mở, với một giấy phép cho dùng nó [@bartel2019]. Chúng tôi đọc từng phần của bài báo, ở dạng mà các tác giả đưa lên mạng lúc đầu. Mọi tỉ lệ trong @sec:pvk-how-good và trong bài thực hành với dữ liệu do chính chúng tôi đếm từ bảng ấy, trong `data/M2/tolerance`. Với quy tắc mới của mình, các tác giả còn làm thêm một việc. Họ để riêng 116 chất rắn trong khi đi tìm quy tắc, và với các chất ấy, nó đúng 94 phần trăm.

Cạnh ô mạng và nhiệt độ của bốn dạng barium titanate, hằng số điện môi và độ phân cực đo được của nó đều lấy từ một trang Wikipedia [@wikipediabariumtitanate2026], còn các nhiệt độ Curie lấy từ một trang khác [@wikipediacurietemperature2026]. Chúng tôi không mở những bài báo đứng sau hai trang này. Lịch sử của những cái tên, của đá nam châm, của bridgmanite và của Helen Megaw cũng vậy.

Chúng tôi không đọc được bài báo của Goldschmidt. Những gì chúng tôi nói về nó đến từ người khác.

## Những gì chúng tôi không trình bày

*Vì sao dưới áp suất, bộ khung thứ hai lại thắng.* Chúng tôi nói rằng áp suất ưu tiên những tinh thể đặc hơn. Muốn tính ra độ sâu thì cần các năng lượng, và Tập M4 có công cụ cho việc đó.

*Vì sao titanium ở mọi ô mạng cùng dịch với nhau.* Chúng tôi nói rằng các moment hút nhau. Khi chúng nối đuôi nhau trong một hàng thì đúng thế. Khi đứng cạnh nhau, hai moment song song lại đẩy nhau, và phải cộng trên cả tinh thể mới biết bên nào thắng.

*Rằng các electron giúp cho sự dịch chỗ.* @fig:pvk-electrons-help-the-shift là hình vẽ của một ý tưởng. Ở đây chúng tôi không có con số nào cho nó.

*Vì sao các mũi tên của magnetite quay ngược chiều nhau.* Lời nhắn đi qua oxygen là chuyện của cơ học lượng tử. Chúng tôi đưa ra quy tắc cho những chỗ nối thẳng mà không đưa ra lí do bằng con số.

## Những gì chúng tôi bỏ qua

*Hỗn hợp có trật tự.* Hai loại ion B có thể thay phiên nhau trong bộ khung, và khi đó ô mạng dài gấp đôi. Những perovskite kép như thế là cả một mảng lớn.

*Các lớp.* Người ta có thể cắt những phiến mỏng từ bộ khung và chồng chúng lên nhau, với những lớp khác xen vào giữa.

*Cách làm ra những chất rắn này.* Ở đây không có công thức pha chế nào, và các bài tập cũng không cần đến.

*Magnetite khi lạnh.* Dưới khoảng 120 K, các electron và mạng của nó thay đổi theo một cách mà người ta đã tranh luận suốt tám mươi năm.

## Đôi lời về từ ngữ

::: note {for=teachers}
Có ba cặp từ hay bị lẫn. *Nghiêng* và *dịch chỗ*: khi nghiêng, hình bát diện xoay đi mà ion của nó vẫn ở chính giữa, còn khi dịch chỗ, ion rời khỏi chính giữa. *Chỗ nhỏ* và *ion nhỏ*: magnesium là ion lớn hơn trong hai ion kim loại của spinel, và nó ngồi ở chỗ nhỏ. *Thuận* và *hay gặp*: spinel thuận là một cái tên, không phải một lời khen.

Các sách khác gọi sự nghiêng là "sự quay" của bát diện, gọi chỗ nhỏ và chỗ lớn là "vị trí tứ diện" và "vị trí bát diện", gọi $x$ của chúng tôi là "độ đảo", và viết thừa số là "$t$". Ở đây $t$ là thời gian.

Hãy bắt đầu bằng các hình vuông giấy (@lab:pvk-squares-that-lean) và để công thức lại sau. Khoảnh khắc một hình vuông làm mọi hình khác xoay theo đáng giá hơn cả một trang chữ. Người lớn cắt các hình vuông, và không dán băng dính lên da. Xin đừng mang thêm nam châm vào buổi học về magnetite: những nam châm nhỏ mà mạnh rất nguy hiểm cho trẻ nuốt phải chúng.

@exr:pvk-ninety-two và phần cuối của bài thực hành với dữ liệu hợp với một lớp đang đọc về học máy. Bài học vẫn là một: đừng thử một quy tắc trên chính những ví dụ đã làm ra nó.
:::

## Chương này dẫn đến đâu

Chương 14 tìm ra dao động mềm đến trước một thay đổi như thế, đo được trong strontium titanate, nơi các hình bát diện xoay đi. Tập M14 có các halide trong pin mặt trời, cùng với chì mà chúng chứa, và Tập M20 có các chất siêu dẫn. Tập I2, Chương 7 có lá phiếu của các electron d cho một chỗ trong spinel.

## Các sách khác

Hãy tra từ *perovskite* trong sách của bạn. Sách vẽ một bộ khung nghiêng, hay chỉ vẽ khối lập phương? Sách có nói thừa số dung sai đúng được bao nhiêu lần không? Nếu A được vẽ ở các đỉnh, hãy tìm các hình bát diện. Nếu B được vẽ ở đó, hãy tìm mười hai hàng xóm của A.

## Hãy trò chuyện

1. Một khoáng vật làm nên 80 phần trăm của một lớp dày trong Trái Đất đã không có tên cho đến năm 2014. Một chất rắn có nên có tên trước khi có người nhìn thấy một hạt tự nhiên của nó không?
2. Thừa số dung sai ra đời hơn chín mươi năm trước lần thử đầu tiên của nó trên hàng trăm chất rắn. Suốt thời gian ấy, nó có phải một quy tắc dở không?
3. "Khối lập phương là sự thật, còn nghiêng chỉ là một sự xáo trộn." "Nghiêng là sự thật, còn khối lập phương là một giá trị trung bình." Với barium titanate trên 120 °C, bạn bênh vực câu nào?

Và một điều để cho người khác xem. Hãy xoay một hình vuông của tấm lưới giấy trước mặt ai đó, và hỏi *trước* khi xoay: các hình kia sẽ làm gì?
