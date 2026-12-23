---
title: Một bảng, ba câu trả lời
source: content/P4-chemical-kinetics/03-honest-fits/06-one-table-three-answers.md
source_hash: d49bf25f
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một phòng thí nghiệm trên giấy.** Bạn cần cái bảng dưới đây và một bảng tính. Một chương trình đã gõ các con số từ ảnh của các trang in. Một lần gõ thứ hai, cũng do một chương trình, cho cùng các số. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Trong chỗ khác nhau giữa các mẩu giấy, bao nhiêu là thống kê và bao nhiêu là hoá học? Và *bạn* sẽ viết gì dưới bảng này?

::: lab lab:hon-one-table-three-answers (Một bảng, ba câu trả lời) {kind=data data=daniels-johnston-1921}

Đừng điều chế chất này. Nó là một chất oxi hoá mạnh, và khí nâu thoát ra từ nó làm hại phổi. Mọi việc ở đây chỉ là làm với các con số.

**Lần chạy 26, ở 55 °C.** $P$ là áp suất trong bình, và $x$ là lượng $\ce{N2O5}$ đã phản ứng, cả hai tính bằng mmHg, như bài báo in ra (trang 63). Lúc cuối, áp kế chỉ 673,7, và các tác giả tính ra rằng $x$ kết thúc ở 331,3.

| Thời gian, min | $P$ | $x$ | Thời gian, min | $P$ | $x$ |
| --- | --- | --- | --- | --- | --- |
| 3 | 424,5 | 72,9 | 12 | 572,2 | 217,8 |
| 4 | 449,0 | 95,0 | 14 | 589,4 | 236,4 |
| 5 | 471,5 | 115,9 | 16 | 604,0 | 252,2 |
| 6 | 491,8 | 135,2 | 18 | 616,3 | 265,9 |
| 7 | 509,0 | 151,9 | 22 | 634,0 | 285,7 |
| 8 | 524,8 | 168,0 | 26 | 646,0 | 299,3 |
| 9 | 539,8 | 182,8 | 30 | 654,5 | 309,0 |
| 10 | 551,3 | 195,7 | 38 | 664,2 | 320,0 |

**Việc của bạn.**

1. **Đường thẳng đơn giản.** Tính $c = 331{,}3 - x$ và $\ln c$. Để bảng tính kẻ đường bình phương tối thiểu qua cả 16 điểm. Ghi lại $k$, và vẽ các phần dư.
2. **Phiếu theo mức xứng đáng.** Cho mỗi điểm trọng số $w = c^2$. Bảng tính của bạn có thể không có nút nào cho việc này, nên hãy dùng hai tổng ghi dưới phần thí nghiệm. Lại ghi $k$.
3. **Giá trị cuối là một câu hỏi.** Làm lại bước 2 với giá trị cuối 329, 330, 331, 332 và 333. Với mỗi giá trị cuối, hãy đi ngược từ đường thẳng về đường cong, rồi cộng các bình phương của các khoảng hở, $Q$. Vẽ $Q$ theo giá trị cuối. Chỗ thấp nhất ở đâu?
4. **Một khoảng.** Đặt một parabol qua ba điểm thấp nhất của bước 3. Giá trị cuối có thể đi xa đến đâu trước khi $Q$ tăng một phần trong 13? Những giá trị nào của $k$ đi với các giá trị cuối ấy?
5. **Lỗi về hoá học.** Làm bước 1 với áp suất thô: đường thẳng của $\ln(673{,}7 - P)$ cho 12 điểm từ 3 đến 18 phút. Sau đó làm cho cùng 12 điểm ấy với $\ln c$. Ghi lại hai hằng số và $r^2$ của chúng.
6. **Báo cáo của bạn.** Viết sáu dòng của @alg:hon-report cho riêng lần chạy này. Hãy quyết định một $k$ và một ±, và nói trong đó có gì.

:::

## Các tổng cho một đường thẳng có trọng số {#sec:hon-weighted-line}

Các điểm là $(t_i, y_i)$ với trọng số $w_i$. Trước hết lấy các trung bình có trọng số $\bar{t} = \sum w_i t_i/\sum w_i$ và $\bar{y} = \sum w_i y_i/\sum w_i$. Khi đó độ dốc là
$$ B = \frac{\sum w_i\,(t_i-\bar{t})(y_i-\bar{y})}{\sum w_i\,(t_i-\bar{t})^2}, $$ {#eq:hon-weighted-slope}
và đường thẳng đi qua $(\bar{t}, \bar{y})$. Với trọng số bằng nhau, đây là đường thẳng mà bạn đã biết (@eq:fit-slope). Ở bước 2, trung bình có trọng số của các thời điểm là 6,6 phút. Với phiếu bằng nhau, nó là 14,25. Phép khớp đã dời tâm của nó đến chỗ có thông tin.

::: figure fig:hon-lab-table-1921 {fig=p4-03-lab-table-1921 width=1}
Những gì có trong bảng. Áp suất là thứ áp kế cho, phần đã phản ứng được đọc từ một đường cong vẽ tay thứ hai, và giá trị cuối thì được tính ra. Ba cột với ba câu chuyện.
:::

## So sánh

Hãy làm phần của bạn trước. Đây là các con số của chúng tôi.

- **Đường thẳng đơn giản:** $k$ = 0,0900 ± 0,0003 mỗi phút. Các phần dư bắt đầu với sáu dấu cộng, tiếp theo là chín dấu trừ, và kết thúc với một số cộng lớn.
- **Phiếu theo mức xứng đáng:** 0,0914 ± 0,0002.
- **Giá trị cuối là một câu hỏi:** với các giá trị cuối 329, 330, 331, 332 và 333, các tổng $Q$ là 2,9; 1,5; 2,2; 4,9 và 9,4 mmHg², và $k$ là 0,0933; 0,0925; 0,0916; 0,0908 và 0,0899.
- **Một khoảng:** parabol có chỗ thấp nhất ở 330,2 mmHg với $Q$ = 1,50. Nó tăng một phần trong 13 khi giá trị cuối dời đi 0,34 mmHg. Hằng số ở đó là 0,0923 và dời đi 0,0003.
- **Lỗi về hoá học:** áp suất thô cho 0,0973, còn cùng 12 điểm ấy sau khi đã trừ các cặp thì cho 0,0914. Hai giá trị $r^2$ là 0,9994 và 0,99995.

Vậy độ trải của bốn mẩu giấy có hai phần. Từ 0,0900 đến 0,0923 là thống kê: các lá phiếu và một giá trị cuối. Đó là 2,5 phần trăm. Từ 0,0914 đến 0,0973 là hoá học: 6,5 phần trăm, và không phép khớp nào trên đời tìm ra điều này cho bạn. Các phần dư của mẩu 4 có gợi ý, với một hình cánh cung gồm ba dấu cộng, sáu dấu trừ và ba dấu cộng. Nhưng bạn phải biết về các cặp thì mới hiểu được nó.

::: pitfall pit:hon-nine-minutes (Điểm ở phút thứ chín)
Trong mọi phép khớp biết tôn trọng các điểm đầu, phần dư lớn nhất nằm ở phút 9, −0,8 mmHg. Độ tăng áp suất mà bài báo in cho thời điểm này khớp với 539,0 chứ không khớp với 539,8. Đó là một lỗi in, hoặc một sơ suất của các tác giả (@sec:the-pressure-of-1921). Bỏ điểm này đi thì $k$ dời từ 0,0914 xuống 0,0913. Một phép khớp tốt không treo vào một điểm duy nhất, và một người đọc giỏi thì dù sao cũng tìm ra điểm ấy.
:::

**Số liệu loại trừ được gì.** Bậc không và bậc hai, với một thừa số bốn mươi trong các phần dư. Một hằng số dưới 0,090 hoặc trên 0,094 mỗi phút cho cái bình này, chừng nào các cặp còn đúng.

**Số liệu không nói được gì.** Giá trị cuối, tốt hơn mức khoảng nửa milimét. Và liệu một cái bình khác có cho cùng hằng số không. Muốn biết điều đó, bạn cần một cái bình khác.
