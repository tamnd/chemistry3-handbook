---
title: "Bài thực hành trên giấy: những ô vuông đồng lòng"
source: content/M3-materials-chemistry/08-magnets/07-squares-that-agree.md
source_hash: 28249caa
translator: agent:vi-2026-12
reviewed_by: ""
---
**Chưa có người nào làm thử.** Một chương trình do AI viết đã tạo ra bàn chơi và danh sách, và đã chơi cả hai ván. Nếu bạn làm bài này, hãy cho chúng tôi biết các số bạn đếm được và bạn mất bao lâu. Chúng tôi nghĩ là bốn mươi phút.

Đây là một trò chơi có lối suy luận của nam châm mà không có nam châm nào. Mỗi ô vuông trong bàn chơi là một moment nhỏ, và nó có hai hướng: có dấu chéo là lên, để trống là xuống. Mỗi ô chỉ biết các hàng xóm gần của mình. Từ đó có sinh ra được trật tự không?

::: lab lab:dom-squares-that-agree (Những ô vuông đồng lòng) {kind=activity materials="paper 1 piece" kit=kitchen}
**Hãy đoán trước.** Lúc đầu, 28 trong 60 cặp hàng xóm giống nhau. Sau 60 lượt với luật lạnh sẽ có ______ cặp. Với luật nóng sẽ có ______ cặp.

Bạn cần giấy, bút chì và cục tẩy. Vẽ hai bàn chơi 6 nhân 6 ô vuông và chép các dấu chéo của @fig:dom-lab-squares-that-agree vào cả hai.

::: figure fig:dom-lab-squares-that-agree {fig=m3-08-lab-squares-that-agree width=1}
Bàn chơi lúc đầu, với số của các hàng và các cột. Bên phải là một ví dụ: ô này có ba hàng xóm, và hai trong số đó không giống nó.
:::

**Danh sách.** Mỗi số là một lượt. Chữ số thứ nhất là hàng, chữ số thứ hai là cột, chữ số thứ ba là chữ số may rủi. Đọc theo từng dòng.

| | | | | | | | | | | |
| --: | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 đến 10 | 631 | 149 | 410 | 321 | 468 | 252 | 518 | 143 | 257 | 657 |
| 11 đến 20 | 355 | 422 | 518 | 635 | 648 | 524 | 238 | 351 | 568 | 233 |
| 21 đến 30 | 135 | 230 | 436 | 366 | 266 | 120 | 224 | 116 | 329 | 422 |
| 31 đến 40 | 457 | 441 | 514 | 610 | 161 | 555 | 257 | 629 | 120 | 236 |
| 41 đến 50 | 651 | 635 | 330 | 643 | 150 | 522 | 347 | 113 | 527 | 426 |
| 51 đến 60 | 119 | 642 | 648 | 617 | 545 | 420 | 217 | 113 | 619 | 515 |

1. *Nhìn ô vuông.* Nó có hai, ba hoặc bốn hàng xóm: ở trên, ở dưới, bên trái và bên phải. Đếm những hàng xóm không giống nó.
2. *Hơn một nửa không giống nó.* Ô ấy lật: dấu chéo bị tẩy đi, hoặc ô trống được vẽ dấu chéo.
3. *Đúng một nửa không giống nó.* Nó lật nếu chữ số may rủi là 0; 1; 2; 3 hoặc 4.
4. *Ít hơn một nửa không giống nó.* Trong *ván lạnh*, nó giữ nguyên. Trong *ván nóng*, nó vẫn lật nếu chữ số ấy là từ 0 đến 6.
5. Chơi cả 60 lượt trên bàn thứ nhất với luật lạnh. Rồi chơi 60 lượt ấy trên bàn thứ hai với luật nóng.
6. Trên mỗi bàn, đếm các cặp hàng xóm giống nhau: có 30 cặp nằm cạnh nhau và 30 cặp nằm trên dưới nhau.

| | lúc đầu | sau 60 lượt, lạnh | sau 60 lượt, nóng |
| :-- | :-- | :-- | :-- |
| số cặp giống nhau, trong 60 | 28 | | |
| số ô có dấu chéo, trong 36 | 18 | | |
:::

*Kiểm tra mấy bước đầu.* Trong ván lạnh, lượt thứ nhất, 631, không thay đổi gì. Năm lượt tiếp theo đều lật ô của mình. Trong ván nóng, ngay lượt thứ nhất cũng lật ô của nó.

## So sánh {#sec:dom-squares-compare}

Chương trình tìm được 46 cặp trong ván lạnh và 30 cặp trong ván nóng. Nếu bạn có 44 hoặc 48 thì có một lượt đã đi khác, và bài học vẫn thế.

Hãy nhìn bàn lạnh của bạn. Các dấu chéo đứng tụ lại thành những dải rộng, các ô trống cũng vậy. Không ai nói với ô nào về cái dải. Nó chỉ hỏi hàng xóm của nó, không hỏi ai khác. Những dải này là các đômen của @sec:dom-price-of-a-field ở kích thước nhỏ nhất có thể, và mỗi ranh giới giữa chúng là một vách. Ô nằm trong một dải thì yên ổn. Chỉ những ô ở cạnh vách mới còn lật được, nên về cuối ván ít có chuyện xảy ra.

Bàn nóng trông giống như lúc đầu. Các hàng xóm vẫn thắng nhiều hơn thua, nhưng may rủi xoá ngay công của chúng. Đó là một nam châm ở trên nhiệt độ Curie. Các hàng xóm vẫn nói chuyện với nhau, nhưng những cú xô đẩy mạnh hơn.

Một ván có thể chỉ là may mắn. Vì thế chương trình đã chơi 20 000 ván, mỗi ván có một bàn bắt đầu khác và một danh sách khác. Từ khoảng 29 cặp lúc đầu, luật lạnh đưa đến trung bình 46 cặp, và chín trong mười ván kết thúc trong khoảng từ 41 đến 51. Luật nóng đưa đến 32, trong khoảng từ 26 đến 39. Trong 9975 của 10 000 lần chơi, với cùng một danh sách, bàn lạnh có nhiều cặp hơn bàn nóng.

*Điều mà trò chơi không cho thấy.* Trong một chất rắn thật, mỗi moment có nhiều hàng xóm hơn, và số moment không phải là 36 mà nhiều đến mức không ai đếm nổi. Khả năng quay ngược với hàng xóm tăng dần theo nhiệt độ, chứ không chỉ có hai luật. Và ở đây không có từ trường ở bên ngoài, thứ chia một tinh thể thật thành khối. Các dải trong trò chơi mới chỉ ở lúc ban đầu: nếu chơi thêm rất nhiều lượt, một bên sẽ chiếm cả bàn.

*Bước tiếp theo.* Hãy chơi danh sách từ cuối lên đầu. Chương trình được 50 và 31.
