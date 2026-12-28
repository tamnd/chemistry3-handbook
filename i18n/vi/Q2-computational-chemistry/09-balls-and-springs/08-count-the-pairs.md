---
title: Đếm các cặp
source: content/Q2-computational-chemistry/09-balls-and-springs/08-count-the-pairs.md
source_hash: "36a78558"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các số đếm đến từ lần chạy của chính chúng tôi. Chưa ai làm hết bài này cho cuốn sách.

## Câu hỏi

Trong hộp có một chất lỏng không? Bạn không có hình, không có nhiệt kế, chỉ có các khoảng cách. Ai đó đưa cho bạn 54 con số. Từ chúng, bạn có thấy được rằng các quả cầu không ở bất kì đâu không?

::: lab lab:spr-is-it-argon (Đó có phải argon không?) {kind=data data=Q2/argon-108}

Phần 1 và 2 mất nửa giờ, và bạn có thể dừng ở đó. Phần 3 mất nửa giờ nữa.

**Phần 1. Một quả cầu ở một khoảnh khắc.** Đây là các khoảng cách, tính bằng pm, từ một quả cầu đến mọi quả khác trong vòng 850 pm, mười picô giây sau khi lần chạy yên bắt đầu:

| | | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 703 | 785 | 630 | 380 | 389 | 806 | 760 | 679 | 408 |
| 809 | 635 | 583 | 783 | 629 | 736 | 844 | 469 | 833 |
| 839 | 726 | 722 | 796 | 670 | 636 | 821 | 552 | 557 |
| 717 | 569 | 563 | 767 | 835 | 760 | 380 | 570 | 537 |
| 823 | 620 | 698 | 741 | 386 | 374 | 741 | 719 | 587 |
| 612 | 441 | 363 | 758 | 727 | 475 | 813 | 810 | 791 |

1. Lập các lớp dày 50 pm: 300 đến 350, 350 đến 400, và cứ thế đến 850. Ghi một gạch cho mỗi khoảng cách.
2. Một lớp từ $a$ đến $b$ có thể tích $\tfrac43\pi(b^3-a^3)$, và trong 1 nm³ có 21,25 quả cầu. Sự ngẫu nhiên sẽ đặt bao nhiêu quả vào lớp từ 350 đến 400 pm? Và vào lớp từ 500 đến 550?
3. Bao nhiêu quả cầu ở gần hơn 520 pm?

**Phần 2. Mọi quả cầu, nhiều khoảnh khắc.** Bây giờ là số cặp trung bình trong cả cái hộp, lấy trên 201 khoảnh khắc của lần chạy yên:

| lớp, pm | số cặp, hạt giống 1 | số cặp, hạt giống 2 | ngẫu nhiên |
| --- | ---: | ---: | ---: |
| 300 đến 350 | 23,5 | 26,0 | 76,3 |
| 350 đến 400 | 283,1 | 285,4 | |
| 400 đến 450 | 211,1 | 198,8 | 130,4 |
| 450 đến 500 | 117,3 | 118,8 | 162,8 |
| 500 đến 550 | 104,2 | 109,7 | |
| 550 đến 600 | 147,4 | 153,0 | 238,5 |
| 600 đến 650 | 266,0 | 267,6 | 281,8 |
| 650 đến 700 | 404,8 | 402,0 | 328,7 |
| 700 đến 750 | 496,0 | 489,4 | 379,1 |
| 750 đến 800 | 486,5 | 476,5 | 433,2 |
| 800 đến 850 | 423,6 | 426,0 | 490,9 |

4. Điền vào hai chỗ trống. Mỗi quả trong 108 quả cầu có vùng xung quanh riêng, và mỗi cặp được nhìn từ cả hai đầu. Vậy hãy nhân các con số ở ý 2 với $108/2$.
5. Chia số cặp cho số ngẫu nhiên, với một trong hai hạt giống. Vẽ tỉ số thành các bậc trên giấy kẻ ô.
6. Vẽ chất lỏng đo được vào cùng đồ thị ấy. Đây là trung bình của cùng các lớp: 0,57; 2,67; 1,40; 0,71; 0,58; 0,72; 1,00; 1,24; 1,23; 1,04; 0,86 [@sullivan2025].

**Phần 3. Phán xét.**

7. Hiệu số giữa hai hạt giống lớn đến đâu, và giữa cái hộp với chất lỏng thì lớn đến đâu? Cái nào là lỗi của mô hình?
8. Viết hai câu. Một câu bắt đầu bằng "Lần chạy cho thấy rằng", và một câu bằng "Lần chạy không cho thấy rằng".

*Nếu bạn có Go,* hãy chạy `go run ./Q2/cmd/09-first-run 7 10 quiet` trong thư mục `examples`, với con số của riêng bạn ở chỗ số 7. Nó mất chưa đến một phút. So các lớp của bạn với các lớp ở Mục 6.

:::

## Chúng tôi đã tìm thấy gì

*Phần 1.* Số gạch là 0, 6, 2, 2, 1, 7, 6, 3, 9, 8 và 10. Sự ngẫu nhiên cho $21{,}25\times0{,}0885 = 1{,}9$ với lớp từ 350 đến 400 pm, mà ở đó có 6. Từ 500 đến 550 pm, sự ngẫu nhiên cho 3,7, mà chỉ có một. Vậy có một lớp thứ nhất và một khoảng vắng sau nó. Mười quả cầu ở gần hơn 520 pm. Cũng ở khoảnh khắc ấy, các quả cầu trong hộp có từ 9 đến 15 láng giềng như thế, trung bình 12,5.

Một quả cầu cho thấy các lớp, nhưng không cho một đồ thị. Số đếm 6 có thể là 4 hay 8 với quả cầu bên cạnh.

*Phần 2.* Hai chỗ trống là 101,5 và 198,9.

| lớp, pm | hạt giống 1 | hạt giống 2 | đo được |
| --- | ---: | ---: | ---: |
| 300 đến 350 | 0,31 | 0,34 | 0,57 |
| 350 đến 400 | 2,79 | 2,81 | 2,67 |
| 400 đến 450 | 1,62 | 1,53 | 1,40 |
| 450 đến 500 | 0,72 | 0,73 | 0,71 |
| 500 đến 550 | 0,52 | 0,55 | 0,58 |
| 550 đến 600 | 0,62 | 0,64 | 0,72 |
| 600 đến 650 | 0,94 | 0,95 | 1,00 |
| 650 đến 700 | 1,23 | 1,22 | 1,24 |
| 700 đến 750 | 1,31 | 1,29 | 1,23 |
| 750 đến 800 | 1,12 | 1,10 | 1,04 |
| 800 đến 850 | 0,86 | 0,87 | 0,86 |

Table: Số cặp chia cho số ngẫu nhiên.

*Phần 3.* Hai hạt giống khác nhau nhiều nhất là 0,09, và phần lớn là 0,03 hoặc ít hơn. Hộp và chất lỏng khác nhau đến 0,26, ở lớp thứ nhất. Ở đó chất lỏng có nhiều cặp hơn cả hai lần chạy. Một hiệu số lớn hơn nhiều so với hiệu số giữa hai hạt giống thì không thể là ngẫu nhiên. Các quả cầu của mô hình quá to.

**Kết quả loại bỏ điều gì.** "Trong chất lỏng, các nguyên tử ở bất kì đâu." Sáu so với 1,9, chỉ với một quả cầu.

**Kết quả không nói điều gì.** Nó không nói rằng đồ thị của cặp là đúng. Lớp thứ nhất cho bạn biết rằng nó hơi sai. Và nó không nói gì về một cái hộp ở nhiệt độ khác, vì ta chỉ mới nhìn một nhiệt độ.
