---
title: Mười hai đường cong thật
source: content/B3-molecular-biology-for-chemists/12-pcr/08-twelve-real-curves.md
source_hash: eb177c46
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một cây thước và một máy tính bỏ túi có phím luỹ thừa và logarit.

## Câu hỏi {#sec:pcr-curves-question}

Có hai lối dẫn đến hiệu suất. Một lối so sánh *các ống*, lối kia đi theo *một đường cong*. Cả hai có cho cùng một con số không? Tôi đoán ______ từ cái thang và ______ từ đường cong.

::: lab lab:pcr-real-curves (Mười hai đường cong thật) {kind=data data=B3/real-curves}

Gregory Boggy và Peter Woolf đã cho mười hai ống chạy bốn mươi chu kì và công bố mọi số đọc [@boggy2010]. Văn bản trong các ống là một văn bản ngẫu nhiên do họ tự đặt ra. Nó không thuộc về ai và không thuộc về sinh vật nào. Các ống là sáu cặp sinh đôi.

**Bảng 1. Cái thang.** Chu kì mà ở đó ánh sáng trên mức nền vượt qua 0,1, như các tác giả đã tìm được.

| Số bản lúc đầu | Ống sinh đôi thứ nhất | Ống sinh đôi thứ hai |
| ---: | ---: | ---: |
| 5000 | 26,42 | 26,59 |
| 50 000 | 22,80 | 22,53 |
| 500 000 | 18,95 | 18,76 |
| 5 000 000 | 15,99 | 15,93 |
| 50 000 000 | 12,22 | 12,26 |
| 500 000 000 | 8,90 | 8,63 |

**Bảng 2. Một đường cong.** Ánh sáng của ống sinh đôi thứ nhất với 5 000 000 bản. Nền của nó là 0,1915.

| Chu kì | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ánh sáng | 0,2051 | 0,2192 | 0,2460 | 0,2933 | 0,3743 | 0,5008 | 0,6504 |

**Việc của bạn.**

1. **Trung bình.** Lấy trung bình của từng cặp sinh đôi. Hai ống sinh đôi cách nhau nhiều nhất là bao nhiêu?
2. **Cái thang.** Lấy trung bình đầu tiên và trung bình cuối cùng. Thừa số mười dời điểm vượt vạch đi bao nhiêu chu kì? Đó là hiệu suất nào?
3. **Từng nấc một.** Bây giờ hãy viết ra năm nấc giữa các ống cạnh nhau. Với hiệu suất tốt nhất, $y = 1$, một nấc mười lần là 3,32 chu kì. Có nấc nào của bạn là không thể không?
4. **Đường cong.** Lấy từng số đọc trong Bảng 2 trừ đi nền. Chia mỗi kết quả cho kết quả trước nó.
5. **So sánh.** Đường cong nói gì về hiệu suất, và ở chỗ nào trên đường cong?
6. **Một nghi ngờ.** Giả sử các nấc của cái thang là chín lần chứ không phải mười lần. Khi đó độ dốc của bước 2 cho hiệu suất nào?
:::

## Hãy so sánh {#sec:pcr-curves-compare}

::: figure fig:pcr-real-curves {fig=b3-12-data-real-curves width=1}
Cả mười hai đường cong trên mức nền của chúng, theo thang logarit, với cái vạch ở 0,1. Các ống sinh đôi có cùng màu [@boggy2010].
:::

*Bước 1.* Các trung bình là 26,51; 22,67; 18,86; 15,96; 12,24 và 8,77. Hai ống sinh đôi khác nhau nhiều nhất 0,27 chu kì.

*Bước 2.* $(26{,}51 - 8{,}77)/5 = 3{,}55$ chu kì cho thừa số mười. Vậy $1 + y = 10^{1/3{,}55} = 1{,}91$, và hiệu suất là 0,91. Đường thẳng khớp nhất qua cả mười hai điểm cho 3,51 và 0,93.

*Bước 3.* Các nấc là 3,84; 3,81; 2,90; 3,72 và 3,47 chu kì. Nấc thứ ba *quá ngắn*. Trong 2,90 chu kì, không gì có thể tăng quá $2^{2{,}90} = 7{,}5$ lần. Vậy giữa 500 000 và 5 000 000 bản không có thừa số mười, ở cả hai ống sinh đôi. Rất có thể các ống "500 000" đã có nhiều hơn thế, vì chúng vượt vạch sớm hơn 0,4 chu kì so với đường thẳng đòi hỏi, và nấc trước chúng thì dài. Không ai thấy điều này trong các đường cong. Bạn tìm ra nó bằng một phép trừ.

*Bước 4.* Trên mức nền có 0,0136; 0,0277; 0,0545; 0,1018; 0,1828; 0,3093 và 0,4589. Các thừa số là 2,04; 1,97; 1,87; 1,80; 1,69 và 1,48.

*Bước 5.* Trong đường cong này không có một hiệu suất duy nhất. Thừa số giảm từ chu kì này sang chu kì khác, và ở cái vạch 0,1 nó vào khoảng 1,8. Thừa số đầu tiên lớn hơn hai, và điều này cũng không thể có. Nó đến từ nền: một sai số 0,001 ở nền làm con số nhỏ nhất thay đổi bảy phần trăm, còn con số lớn nhất một phần tư phần trăm.

*Bước 6.* $9^{1/3{,}55} = 1{,}86$. Một cái thang với các nấc chín lần biến một hiệu suất 0,86 thành một con số 0,91 sai.

Vậy vì sao hai lối khác nhau? Chúng đặt những câu hỏi khác nhau. Cái thang hỏi một ống đi trước ống kia bao xa *trong tất cả các chu kì trước* cái vạch. Đường cong hỏi nó tăng nhanh thế nào *ở* cái vạch, và ở đó sự tăng đã chậm lại rồi. Và mỗi lối có chỗ yếu riêng. Với cái thang, đó là người hay robot đã làm ra các nấc. Với đường cong, đó là nền. Khi hai lối có những sai sót khác nhau cho 0,93 và 0,8 đến 0,9, kết quả trung thực là "khoảng 0,9".

## Các con số này không làm được gì {#sec:pcr-curves-limits}

Chúng đến từ một máy, một hỗn hợp và một văn bản. Văn bản tiếp theo có hiệu suất khác. Và số bản lúc đầu là con số mà các tác giả *định* cho vào. Bước 3 cho thấy đó không phải lúc nào cũng là cái đã có trong ống.
