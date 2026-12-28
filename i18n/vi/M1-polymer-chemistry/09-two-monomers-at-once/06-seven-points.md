---
title: Bảy điểm
source: content/M1-polymer-chemistry/09-two-monomers-at-once/06-seven-points.md
source_hash: 121776c3
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các phép tính dưới đây đến từ một chương trình. Chưa ai làm bài này giúp chúng tôi bằng giấy và bút chì.

## Câu hỏi {#sec:cop-data-lab}

Một bài báo in ra bảy điểm và hai tỉ số. Các tỉ số có khớp với các điểm không? Đó là một câu hỏi công bằng cho mọi bài báo, và bạn không cần xin phép ai để hỏi. Bạn cần một tờ giấy, một cây bút chì và một giờ.

Các điểm lấy từ Table 2 của bài báo năm 2020 [@peltekoff2020]. Monomer thứ nhất là pentafluorostyrene và monomer thứ hai là methyl methacrylate. Các lần chạy được dừng trước khi một phần mười phản ứng, nên hỗn hợp vẫn gần như lúc đầu. Thành phần của các mạch được đọc từ diện tích các đỉnh trong phổ cộng hưởng từ, của hydrogen (hiđro) và của fluorine. Bạn đã biết những diện tích kiểu này từ Tập A2.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hỗn hợp $f_1$ | 0,05 | 0,20 | 0,35 | 0,50 | 0,60 | 0,75 | 0,95 |
| mạch $F_1$ | 0,08 | 0,31 | 0,56 | 0,65 | 0,83 | 0,95 | 0,99 |

Các tác giả đã khớp một đường cong với chúng và đưa ra $r_1 = 3{,}50 \pm 0{,}70$ và $r_2 = 0{,}20 \pm 0{,}21$.

::: lab lab:cop-two-ratios-from-points (Hai tỉ số từ bảy điểm) {kind=data data=copolymer-points}

Ở đây không có chất nào cả, chỉ có các con số và giấy.

1. *Vẽ.* Đặt bảy điểm vào @fig:cop-empty-square. Chúng ở phía nào của đường chéo? Có điểm nào bạn tin ít hơn các điểm khác không?
2. *Đoán.* Dùng tay không vẽ một đường cong trơn qua các điểm, từ góc này đến góc kia. Chưa ai nói cho bạn biết thế nào là đúng.
3. *Tính cặp số đã in.* Đặt 3,50 và 0,20 vào @eq:cop-mayo-lewis cho từng hỗn hợp trong bảy hỗn hợp. Vẽ cả đường cong này, bằng một màu khác.
4. *So sánh.* Ở mỗi điểm, ghi lại khoảng cách giữa phần đo được và phần tính ra. Các khoảng cách nằm trên và nằm dưới một cách ngẫu nhiên, hay chúng nghiêng về một phía?
5. *Một con số cho độ lệch.* Bình phương bảy khoảng cách rồi cộng các bình phương lại (Tập F3, Chương 9).
6. *Làm tốt hơn.* Giữ $r_1$ ở 3,6 và thử 0,4; 0,8 và 1,2 cho $r_2$. Tổng nào nhỏ nhất?
7. *Bạn đi xa được đến đâu?* Thử các cặp 2,5 với 0,6, và 5 với 1,1. So sánh tổng của chúng với cặp tốt nhất của bạn.
8. *Phân xử.* Viết hai câu: các điểm này nói gì về $r_1$, và nói gì về $r_2$? Rồi hãy đọc tiếp.

:::

::: figure fig:cop-empty-square {fig=m1-09-datalab-empty-square width=1}
Hình vuông còn trống cho các điểm và đường cong của bạn.
:::

## Chúng tôi đã tìm thấy gì {#sec:cop-lab-found}

Hãy tự làm phần của bạn trước.

| hỗn hợp | mạch, đo được | với 3,5 và 0,2 | với 3,6 và 0,8 |
| ---: | ---: | ---: | ---: |
| 0,05 | 0,08 | 0,198 | 0,068 |
| 0,20 | 0,31 | 0,510 | 0,311 |
| 0,35 | 0,56 | 0,678 | 0,542 |
| 0,50 | 0,65 | 0,789 | 0,719 |
| 0,60 | 0,83 | 0,847 | 0,807 |
| 0,75 | 0,95 | 0,915 | 0,903 |
| 0,95 | 0,99 | 0,985 | 0,985 |
| tổng các bình phương | | 0,089 | 0,008 |

*Cặp số đã in không khớp với các điểm trong chính bài báo của nó.* Bốn phần đầu tiên tính ra đều quá cao, cao hơn từ 0,12 đến 0,20. Đó không phải là phân tán. Với 0,8 thay cho 0,20, tổng các bình phương giảm còn chưa đến một phần mười.

Bạn có ngạc nhiên không? Chúng tôi thì có. Vì vậy trước hết chúng tôi tìm lỗi của chính mình. Các điểm được gõ lại lần thứ hai và so với trang báo. Chúng tôi xem liệu hai monomer có bị đổi chỗ cho nhau không. Và chúng tôi nhìn đường cong mà các tác giả đã vẽ trong Figure 4 của họ. Nó đi qua gần 0,31 ở hỗn hợp 0,20, và gần 0,71 ở 0,50. Đó là đường cong của *chúng tôi*, với $r_2$ chừng 0,8, chứ không phải đường cong của 0,20.

Vậy hình vẽ trong bài báo và các điểm trong bài báo khớp với nhau. Con số in ra thì không khớp với chúng. Chúng tôi không biết vì sao. Có thể đó là một lần viết nhầm. Chúng tôi chưa hỏi các tác giả, và không ai nên gọi nó là gì hơn thế. Những chỗ nhầm như vậy có trong nhiều bài báo, và chắc chắn có trong cuốn sách này.

*Còn cặp số tốt hơn thì chắc chắn đến đâu?* Đây là bài học thứ hai, và nó quan trọng hơn.

| $r_1$ | $r_2$ | tổng các bình phương |
| ---: | ---: | ---: |
| 2,0 | 0,4 | 0,019 |
| 2,5 | 0,6 | 0,012 |
| 3,6 | 0,8 | 0,008 |
| 5,0 | 1,1 | 0,010 |
| 7,0 | 1,7 | 0,015 |

Hãy đi xuống theo bảng. $r_1$ tăng hơn ba lần, và độ lệch hầu như không đổi, miễn là $r_2$ tăng cùng với nó. Các điểm giữ *cả hai cùng nhau* như trên một sợi dây dắt, nhưng chúng không nói là ở chỗ nào trên sợi dây. Nếu ta hỏi vùng mà quy tắc thường dùng cho phép với 95 % (Tập F3), nó đi từ chừng 1,7 đến 15 với $r_1$ và từ 0,3 đến 3,8 với $r_2$. Trong vùng ấy, tổng các bình phương được phép lên đến 0,026.

Như thế tệ hơn nhiều so với những gì một dấu "$\pm$" nói được. Hai sai số với dấu "$\pm$" không cho bạn biết gì về sợi dây dắt. Muốn biết thì bạn cần cả vùng, hoặc các điểm. Vậy nếu có ngày bạn công bố một cặp tỉ số, hãy in cả các điểm ra. Không có chúng thì chẳng ai làm được bài thực hành này. Về điều ấy, các tác giả của năm 2020 đáng được cảm ơn.

Cái gì thì *chắc chắn*? Đường cong. Ở lượng bằng nhau, cả năm cặp trong bảng cho một phần từ 0,68 đến 0,75. Nếu bạn ở lại trong khoảng giữa các điểm, bạn dự báo được tốt bằng hai tỉ số mà bạn biết rất kém.
