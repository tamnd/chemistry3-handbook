---
title: Cả đường cong
source: content/P7-electrochemistry/13-boxes-of-charge/08-the-whole-curve.md
source_hash: 5ca40c2a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng dưới đây và một bảng tính, hoặc một máy tính bỏ túi, giấy kẻ ô và một giờ.

## Câu hỏi {#sec:pwr-lab-question}

Bạn có thể tháo rời một đường cong theo hơn một thứ tự. Bước qua trước rồi đến phần còn lại, hoặc điện trở trước rồi đến phần còn lại, hoặc tất cả cùng lúc. Lần nào bạn cũng được ba phần mất như nhau chứ? Và trong các con số ấy, bạn được phép nói với người khác những con số nào?

Một chồng mười pin nhiên liệu đi qua mười lăm mức tải, từ mức lớn nhất xuống mức nhỏ nhất rồi lại đi lên [@fensterle2026]. Mỗi mức tải kéo dài hai đến năm phút. Điện áp là trung bình của mười pin và của cả hai lượt. Trong Chương 7, bạn dùng mười hàng đầu để tìm một logarit (@lab:btv-logarithm-in-a-fuel-cell). Bây giờ bạn cần cả mười lăm hàng.

::: lab lab:pwr-where-the-volts-go (Những vôn ấy đi đâu) {kind=data data=P7/fuel-cell-curve materials=none}

| Hàng | $j$, A/cm² | $U$, V | Hàng | $j$, A/cm² | $U$, V |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,033 | 0,8720 | 9 | 0,780 | 0,7195 |
| 2 | 0,088 | 0,8387 | 10 | 0,899 | 0,7076 |
| 3 | 0,177 | 0,8090 | 11 | 1,081 | 0,6904 |
| 4 | 0,268 | 0,7857 | 12 | 1,262 | 0,6728 |
| 5 | 0,359 | 0,7686 | 13 | 1,442 | 0,6553 |
| 6 | 0,449 | 0,7562 | 14 | 1,623 | 0,6368 |
| 7 | 0,539 | 0,7452 | 15 | 1,801 | 0,6174 |
| 8 | 0,720 | 0,7256 | | | |

**Thứ tự thứ nhất: bước qua trước.**

1. Tính $\lg j$ cho mọi hàng, với $j$ tính bằng A/cm².
2. Ở dòng điện nhỏ, hai phần mất kia nhỏ. Vậy hãy kẻ một đường thẳng qua bốn hàng đầu, $U$ theo $\lg j$. Ghi lại độ dốc $b$ của nó, tính bằng milivôn cho một hệ số mười, và giá trị $U_1$ của nó ở $\lg j = 0$.
3. Đi tiếp dọc theo đường này đến hàng 15. Với mỗi hàng, tính phần còn thiếu: đường thẳng trừ $U$.
4. Chia phần còn thiếu cho $j$. Nếu đó chỉ là một điện trở thì mọi hàng phải cho cùng một con số. Ghi lại các hàng 6, 10 và 15.

**Thứ tự thứ hai: điện trở trước.**

5. Ở dòng điện lớn, logarit hầu như không đổi. Vậy hãy kẻ một đường thẳng qua bốn hàng cuối, $U$ theo $j$. Độ dốc của nó là một điện trở $R$.
6. Cộng $Rj$ vào mỗi điện áp. Kẻ một đường thẳng qua cả mười lăm giá trị mới theo $\lg j$. Ghi lại $b$ mới.
7. Tính đường cong $U_1 - b\lg j - Rj$ cho mọi hàng, và các chỗ lệch của nó. Chỗ lệch lớn nhất là bao nhiêu?

**Tất cả cùng lúc.**

8. Để bảng tính tìm $U_1$, $b$ và $R$ cùng nhau. Nó có một hàm cho đường thẳng theo hai biến, ở đây là $\lg j$ và $j$. Ghi lại ba con số và chỗ lệch lớn nhất.
9. Bây giờ thêm quãng đường của @eq:pwr-way, với một cái trần do bạn chọn. Lấy $j_\mathrm{lim} = 2{,}0$, rồi 2,4; 3,0 và 6,0. Biến mới là $\lg j + \lg\frac{1}{1 - j/j_\mathrm{lim}}$, thay cho $\lg j$. Lần nào cũng ghi lại các con số và chỗ lệch lớn nhất.
10. Gom kết quả vào một bảng: cách làm, $b$, $R$, cái trần, chỗ lệch lớn nhất.
:::

Một phép thử cho bước 2: với bốn hàng đầu, bạn phải tìm được $b = \qty{94}{mV}$ và $U_1 = \qty{0.736}{V}$.

## Phân tích

11. Trong bảng của bạn, $b$ nằm giữa những con số nào, và $R$ nằm giữa những con số nào?
12. Lượt đi xuống và lượt đi lên khác nhau 0,7 mV ở hàng 15, 7 mV ở giữa và 14 mV ở hàng 2. Những cách làm nào của bạn lệch ít hơn thế?
13. Bạn loại được những cái trần nào? Có một cái trần cao nhất không?
14. Có người viết: "Phép khớp của chúng tôi cho thấy điện trở của bức tường là 0,0343 ôm cm²." Hai câu nào nên đi theo sau?

::: figure fig:pwr-lab-order-of-the-fit {fig=p7-13-lab-order-of-the-fit width=1}
Vẫn mười lăm chấm ấy, tháo rời theo bốn cách. Mỗi thanh là phần mất ở 1,80 A/cm², đếm xuống từ 1,18 V. Các tổng khớp nhau trong vòng 12 mV, còn các phần thì không. Tính từ [@fensterle2026].
:::

## Chúng tôi tìm được gì {#sec:pwr-lab-found}

Hãy tự làm trước. Đây là kết quả của chúng tôi.

| Cách làm | $b$, mV | $R$, ôm cm² | Cái trần, A/cm² | Chỗ lệch lớn nhất, mV |
| --- | --- | --- | --- | --- |
| bước qua trước, bốn hàng | 94 | 0,029 đến 0,052 | không có | $R$ không phải hằng số |
| điện trở trước, bốn hàng | 40 | 0,103 | không có | 16 |
| tất cả cùng lúc | 76 | 0,067 | không có | 4,6 |
| tất cả cùng lúc, có quãng đường | 91 | 0,012 | 2,0 | 12 |
| như trên | 84 | 0,034 | 2,4 | 3,2 |
| như trên | 80 | 0,047 | 3,0 | 3,0 |
| như trên | 76 | 0,060 | 6,0 | 4,4 |

*Điều đứng vững.* Trong mọi phép khớp tốt, bước qua có 76 đến 84 mV cho một hệ số mười. Phép khớp nào cũng cho thấy nó là phần mất lớn nhất.

*Điều không đứng vững.* Điện trở chạy từ 0,034 đến 0,067 ôm cm², và cái trần có thể là bất cứ số nào trên khoảng 2,1. Hai thứ ấy giành nhau cùng những vôn đó: quãng đường không lấy thì bức tường phải lấy.

*Làm sao biết thêm?* Không phải bằng một phép khớp tốt hơn. Bạn cần một thí nghiệm khác: một làn sóng nhanh cho thấy riêng điện trở (@sec:imp-read-the-circle), và một luồng khí có ít oxygen hơn làm cái trần dời đi nhiều hơn mọi thứ khác. Khi ấy đường cong bớt đi một ẩn số.

Vậy phép khớp là câu trả lời cho một câu hỏi mà bạn đã đặt. Nếu hai câu trả lời cùng khớp, bước tiếp theo là một phép đo.
