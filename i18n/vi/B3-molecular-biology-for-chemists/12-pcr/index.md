---
title: PCR
source: content/B3-molecular-biology-for-chemists/12-pcr/index.md
source_hash: cfe57b28
translator: agent:vi-2026-12
reviewed_by: ""
---

Đâu đó trong một cái ống có *một* phân tử mang văn bản mà bạn tìm. Quanh nó là một tỉ phân tử mà bạn không cần, và chúng làm bằng cùng bốn chữ ấy. Bạn không nhìn thấy nó, và cũng không nhặt nó ra được. *Làm sao để nó hét lên?*

::: figure fig:pcr-opening {fig=b3-12-opening-one-in-a-haystack width=1}
Một sợi mang văn bản đúng, giữa những sợi trông giống hệt.
:::

Bạn có thể thử bỏ những sợi khác đi. Đó là cách của nhà hoá học làm sạch một mẫu, và với một phân tử thì vô vọng. Phương pháp của chương này đi lối ngược lại. Nó không lấy gì ra cả. Nó chép văn bản ấy, rồi chép các bản chép, và sau ba mươi lượt thì có 1 073 741 824 bản. Với một văn bản dài 300 cặp, đó là một phần ba nanôgam. Như thế là ít, nhưng đủ để một chất màu phát sáng.

Phương pháp này mang ba chữ, PCR, và ngày nay nhiều người đã nghe nói đến chúng. Ít người nói được điều gì xảy ra trong ống. Câu trả lời thường gặp là "nó chép DNA". Câu ấy đúng một nửa, và nửa sai mới là nửa thú vị: *ai bảo cho enzyme biết phải dừng ở đâu?*

::: figure fig:pcr-three-views {fig=b3-12-three-views-pcr width=1}
PCR trong ba cách nhìn. Mắt thấy một cái ống nhỏ bắt đầu phát sáng. Ở mức phân tử, hai mạch ngắn bám vào hai mạch dài, và một enzyme viết tiếp từ đầu của chúng. Trên giấy có một đường cong nằm phẳng, leo lên rồi lại phẳng.
:::

Chương này nói về ý tưởng, không nói về công việc trên bàn thí nghiệm. Bạn sẽ không thấy ở đây lượng chất, thời gian hay chương trình cho máy nào. Văn bản duy nhất mà chúng ta chép là gen của insulin.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói nhiệt, hai đoạn mồi và polymerase làm gì, và cái gì bị dùng hết;
- theo dõi từng mạch qua bốn lượt và nói khi nào bản chép đầu tiên có hai đầu gọn gàng xuất hiện;
- nói vì sao một đoạn mồi hai mươi chữ tìm ra đúng một chỗ trong một bộ gen;
- tính với một hiệu suất nhỏ hơn một, và đổi một hiệu số chu kì thành một tỉ số kèm sai số của nó;
- kể tên bốn điều mà phép thử không nói.

## Bạn đã sẵn sàng chưa?

1. Một mạch viết 5′-AGCCTT-3′. Một polymerase chỉ thêm được chữ ở đầu 3′. Mạch mới dài ra về phía nào, phải hay trái?
2. Muối quanh một mạch kép được làm loãng đi mười lần. Mạch ấy nóng chảy sớm hơn hay muộn hơn?
3. Bạn viết được bao nhiêu từ sáu chữ khác nhau bằng A, C, G và T?
4. Một chất màu chỉ phát sáng khi nằm trong một mạch kép. Ánh sáng của nó đếm cái gì?

Câu trả lời như sau. Ở câu 1, mạch dài ra về bên phải, vì đầu 3′ ở bên phải (@sec:dna-opposite). Ở câu 2, nó nóng chảy ở nhiệt độ thấp hơn, vì khi đó quanh hai mạch có ít ion của muối hơn, và các điện tích của chúng đẩy nhau mạnh hơn (@sec:dna-salt). Ở câu 3 có $4^6 = 4096$ từ. Ở câu 4, nó đếm các cặp trong những mạch kép, dù văn bản của chúng nói gì đi nữa. (Phát sáng nghĩa là gì thì xem ở @def:lau-fluorescence.)

Bạn cũng cần nhiệt độ nóng chảy của một đoạn ngắn (@sec:dna-melt).

## Dự đoán

Hai ống chạy cạnh nhau với cùng một hỗn hợp. Cả hai bắt đầu phát sáng, và một ống đạt đến cùng độ sáng *sớm hơn ba chu kì* so với ống kia. Lúc đầu nó có văn bản ấy nhiều gấp bao nhiêu lần: 3, 6, 8 hay 1000 lần?

Hãy viết ra điều bạn đoán và một lí do. Câu trả lời nằm ở @sec:pcr-cycles-into-a-ratio, và nó có một bất ngờ nhỏ.
