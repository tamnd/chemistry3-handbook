---
title: Từ chữ cái đến hình dạng
source: content/B1-biochemistry/05-folding/05-shapes-from-letters.md
source_hash: 81570fcf
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu các chữ cái quyết định hình dạng thì từ các chữ cái phải *tính* ra được hình dạng. Suốt năm mươi năm, đây là một trong những bài toán lớn còn bỏ ngỏ của khoa học. Trong chương này, đây cũng là chuyện đã thay đổi nhiều nhất chỉ trong vài năm gần đây.

## Học từ những gì đã đo {#sec:fld-predict}

Một cách là tính mọi lực giữa mọi nguyên tử rồi để chuỗi cuộn gấp trong máy tính. Với các protein nhỏ, người ta đã làm được. Với protein lớn thì mất quá nhiều thời gian, và vì cán cân là hiệu của hai tổng lớn nên sai số nhỏ cũng đáng kể.

Cách thành công là một cách khác. Khoảng 100 000 protein khác nhau đã có cấu trúc đo được, và người ta biết trình tự của hàng tỉ protein [@jumper2021]. Một chương trình có thể học từ cả hai. Có một dấu hiệu trong các trình tự rất dễ hiểu. Hãy so sánh cùng một protein ở hàng nghìn loài. Đôi khi hai chỗ cách xa nhau trên chuỗi thay đổi *cùng nhau*: chỗ này to ra thì chỗ kia nhỏ lại. Khi đó, có lẽ hai chỗ ấy chạm nhau trong protein cuộn gấp.

Năm 2020 có một cuộc thi, trong đó các chương trình phải đoán trước những cấu trúc đã đo xong nhưng chưa cho ai xem. Trong một nửa số trường hợp, mạch chính do chương trình *AlphaFold* đưa ra lệch 0,96 Å hoặc ít hơn so với mạch đo được, tính trung bình trên các gốc của nó. Với chương trình đứng thứ hai, con số này là 2,8 Å [@jumper2021]. Một nguyên tử carbon rộng khoảng 3 Å, nên 1 Å là một kết quả tốt. Năm 2024, David Baker, Demis Hassabis và John Jumper nhận giải Nobel Hoá học, vì việc thiết kế protein và việc đoán trước cấu trúc của chúng [@wikipediaalphafold2026].

## Đọc chỗ nghi ngờ trước {#sec:fld-doubt}

Một cấu trúc từ chương trình như thế trông rõ nét chẳng kém gì cấu trúc đo được. Trong hình bao giờ cũng có đủ mọi nguyên tử. Vì vậy, thứ hữu ích nhất mà chương trình cho bạn là một con số thứ hai: với mỗi gốc, chương trình nói mình *chắc chắn đến đâu*, từ 0 đến 100. Hãy đọc con số này trước khi nhìn hình. Đây là một cách đọc thường dùng [@guo2022]:

| Điểm của gốc | Đọc thế nào |
| -------------------- | -------------- |
| trên 80 | vị trí có lẽ tốt |
| 70 đến 80 | lối đi của chuỗi có lẽ đúng |
| 50 đến 70 | hãy cẩn thận |
| dưới 50 | đừng đọc hình dạng ở đây; rất có thể chuỗi không có hình nào |

Table: Chương trình chắc chắn đến đâu? Một chỉ dẫn thô cho từng gốc.

Hàng cuối cùng có một điều bất ngờ. Điểm thấp có thể có nghĩa là chương trình đã thất bại. Nhưng nhiều khi điểm thấp có nghĩa là phần chuỗi ấy *không có* hình cố định. Trong tế bào của chúng ta, khoảng một phần ba số gốc nằm ở những phần lỏng như vậy [@wikipediaidp2026]. Chúng không phải là lỗi. Nhiều phần trong số đó hôm nay gắn với bạn này, lúc khác gắn với bạn kia.

Bạn cũng thấy điều ấy trong một cấu trúc đo được. Hãy xem @fig:fld-confidence. Trong tinh thể ubiquitin, mỗi nguyên tử có một con số cho biết nó nhoè ra bao nhiêu. Phần lớn chuỗi thì chắc. Năm gốc cuối cùng có con số lớn gấp bốn: chúng thò ra ngoài nước.

::: figure fig:fld-confidence {fig=b1-05-confidence-colours width=0.97}
Chuỗi ubiquitin, tô màu theo mức mỗi gốc nhoè ra trong tinh thể (tệp 1UBQ). Bên cạnh là bảng màu cho điểm của một chương trình. Hãy để ý rằng hai thang này ngược chiều nhau.
:::

## Điều nó không cho bạn biết {#sec:fld-not-told}

Hình dạng là một câu trả lời, mà chương này có nhiều câu hỏi hơn thế. Hãy đặt chúng cạnh những gì chương trình đưa ra.

- *Nó chắc đến đâu?* Chương trình cho một hình, không cho $\Delta G$. Đổi một chữ cái có thể làm protein mở ra ở nhiệt độ cơ thể mà hình vẽ vẫn như cũ.
- *Nó đến đó bằng cách nào?* Lối xuống phễu không hiện ra.
- *Nó cử động ra sao?* Nhiều protein có hai hình và làm việc bằng cách chuyển từ hình này sang hình kia. Ở Chương 6 bạn sẽ gặp một protein như thế. Chương trình thường chỉ cho thấy một trong hai hình.
- *Nó có đúng không?* Điểm cho biết chương trình chắc chắn đến đâu. Còn đúng hay sai thì chỉ thí nghiệm mới nói được.

Vậy việc đo vẫn tiếp tục. Giờ đây việc ấy có điểm xuất phát tốt hơn, vì một hình đoán trước cho bạn biết phải nhìn vào đâu.

::: check chk:shapes-from-letters
1. Hiểu biết trong một chương trình như thế đến từ đâu?
2. Một cấu trúc đoán trước có điểm 92 ở phần giữa và 35 ở một vòng ba mươi gốc. Bạn nói gì về cái vòng ấy?
3. Hãy nêu hai điều về một protein mà một hình đúng không cho bạn biết.
:::
