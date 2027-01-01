---
title: Hai trăm ô vuông
source: content/E3-food-chemistry/11-preserving/08-two-hundred-squares.md
source_hash: d4a87f72
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn không thể ngồi xem một tế bào riêng lẻ chết đi. Nhưng bạn có thể chơi quy tắc ấy trên giấy, và khi đó bạn thấy điều mà không đồ thị nào cho thấy: những tế bào cuối cùng cư xử ra sao.

**Chưa có người nào làm thử.** Các con số dự đoán đến từ một chương trình. Chưa có ai làm bài thực hành này.

::: lab lab:hur-crossed-squares (Những ô bị gạch) {kind=activity}

**Câu hỏi.** Có hai trăm tế bào, và ở mỗi vòng, xác suất chết của mỗi tế bào là một phần hai. Tế bào cuối cùng chết ở vòng nào? Tôi đoán là vòng ______.

Bạn cần một tờ giấy kẻ ô, một cây bút chì và các chữ số in ở đây. Bài này mất khoảng 30 phút.

1. Vẽ một khung 10 nhân 20 ô vuông. Đó là 200 tế bào của bạn.
2. Chọn một chỗ trong các chữ số đã in, chỗ nào cũng được. Từ đó bạn đọc sang phải, và khi đến cuối thì đọc tiếp từ đầu.
3. *Một vòng.* Đi qua tất cả các ô chưa bị gạch, từng hàng một. Mỗi ô đọc một chữ số. Nếu là 0, 1, 2, 3 hoặc 4 thì gạch bỏ ô ấy. Nếu là từ 5 đến 9 thì ô ấy ở lại.
4. Đếm số ô còn lại, và ghi con số ấy kèm số thứ tự của vòng.
5. Làm tiếp cho đến khi không còn ô nào.
6. Vẽ hai đồ thị theo số vòng. Trong đồ thị thứ nhất, số ô nằm trên thang thường. Trong đồ thị kia, nó nằm trên thang luỹ thừa của mười, hoặc bạn vẽ logarit của nó.

**Các chữ số.**

18261 96146 49956 34045 78065 50850 98530 57434 87709 43943

33202 04102 08934 86762 78618 31149 67024 35020 83951 81881

76332 83563 93361 16801 86198 00652 03076 29888 66343 23984

29929 29816 84578 76823 01738 75393 08343 50009 96268 95206

38339 69600 60767 52270 94443 80551 57148 61172 67101 69740

59109 42693 36435 32382 02154 06284 97377 62990 85365 08985

52777 67612 60167 46400 31203 96567 51857 06351 71437 76781

81551 71378 04062 72909 00448 26844 07865 20362 38546 00006

83888 51921 77266 15940 56946 73227 00635 16512 81144 74563

24100 93147 46750 35841 66077 81822 95557 44757 05017 29896

:::

::: figure fig:hur-lab-squares {fig=e3-11-lab-crossed-squares width=1}
Khung ô sau ba vòng, khi đọc các chữ số từ chữ đầu tiên. Trong 200 ô còn lại 29. Các con số dưới khung là số ô sau mỗi vòng.
:::

## So sánh {#sec:hur-squares-compare}

*Đọc từ chữ số đầu tiên.* Nếu bạn bắt đầu ở đầu danh sách, số ô còn lại lần lượt là 200, 100, 51, 29, 12, 6, 2, 1, 1 và 0. Vậy ô cuối cùng mất ở vòng 9.

*Đường thẳng.* Trên thang luỹ thừa của mười, những vòng đầu nằm gần một đường thẳng cứ mỗi vòng giảm một nửa. Khi còn ít ô, các điểm nhảy lên nhảy xuống. Sự may rủi không còn bù trừ cho nhau nữa. Các số đếm của một phòng thí nghiệm ở đầu thấp cũng như vậy, và đó là một lí do khiến chúng tản ra ở đó.

*Vòng cuối cùng.* Chúng tôi cho một chương trình chơi 20 000 lần. Trung bình là 9 vòng. Trong 78 trên 100 ván, ô cuối cùng mất ở vòng 7, 8, 9 hoặc 10. Trong khoảng 5 trên 100 ván, phải mất từ 13 vòng trở lên. Vậy ta nói trước được khá đúng về những vòng đầu, còn vòng cuối thì không. Một nhà máy cũng gặp đúng cái khó ấy. Nó có thể hứa về một phần. Nó không thể hứa về lúc tế bào cuối cùng mất đi.

*Chỗ nào không giống tế bào.* Các ô vuông đều như nhau. Tế bào thật thì không, và có tế bào nằm trong một giọt chất béo hoặc trong một góc mát hơn. Còn quy tắc "mỗi vòng một nửa" là của chúng tôi. Với nhiệt thì nó tuỳ vào nhiệt độ.

::: check chk:two-hundred-squares
1. Một $D$ bằng bao nhiêu vòng của trò chơi này?
2. Có người bắt đầu với 400 ô. Trung bình phải mất thêm bao nhiêu vòng?
3. Sau vòng 6, bạn của bạn còn 3 ô và nói "vậy là vòng sau hết". Khả năng ấy là bao nhiêu?
:::
