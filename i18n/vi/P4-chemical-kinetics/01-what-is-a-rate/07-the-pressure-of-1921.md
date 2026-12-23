---
title: Áp suất của năm 1921
source: content/P4-chemical-kinetics/01-what-is-a-rate/07-the-pressure-of-1921.md
source_hash: b549a0fa
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã gõ các con số từ ảnh chụp những trang in. Lần gõ thứ hai, cũng do chương trình làm, cho kết quả giống hệt. Chưa có người nào so các con số với bài báo.

## Câu hỏi

Một áp kế cho Farrington Daniels và Elmer Johnston biết áp suất *toàn phần* trong bình của họ [@daniels1921]. Làm sao đi từ một con số này đến lượng $\ce{N2O5}$? Quên một loại phân tử thì phải trả giá bao nhiêu? Và con số nào trong các con số của bạn chưa từng được ai đọc trên áp kế?

::: lab lab:rat-pressure-with-a-pair (Một áp kế đếm mỗi cặp là một) {kind=data data=daniels-johnston-1921}

Không được điều chế chất này. Nó là chất oxi hoá mạnh, và khí màu nâu thoát ra từ nó làm tổn thương phổi. Mọi việc ở đây chỉ làm với các con số.

**Lần chạy 26, ở 55 °C.** Sau một thời gian dài, áp kế đứng ở $P_\infty = 673{,}7$ mmHg. Các tác giả đánh dấu các số đọc lên đồ thị, vẽ một đường cong qua chúng, rồi lấy các áp suất của bảng này từ đường cong ấy (trang 56). Ở đây thiếu lúc bắt đầu, và đó không phải là sơ suất. Một phần khí đã phản ứng trước khi có người kịp đọc áp suất. Các tác giả nói rằng lúc bắt đầu "không quan sát được bằng thí nghiệm" (trang 59), và họ tính nó từ lúc cuối.

| Thời gian, phút | $P$, mmHg | Thời gian, phút | $P$, mmHg |
| --- | --- | --- | --- |
| 3 | 424,5 | 12 | 572,2 |
| 4 | 449,0 | 14 | 589,4 |
| 5 | 471,5 | 16 | 604,0 |
| 6 | 491,8 | 18 | 616,3 |
| 7 | 509,0 | 22 | 634,0 |
| 8 | 524,8 | 26 | 646,0 |
| 9 | 539,8 | 30 | 654,5 |
| 10 | 551,3 | 38 | 664,2 |

**Việc của bạn.**

1. **Lúc bắt đầu, không có cặp.** Giả sử mọi $\ce{NO2}$ đều đứng một mình. Lúc đầu phải có bao nhiêu $\ce{N2O5}$ thì áp kế mới dừng ở 673,7 mmHg?
2. **Cách nhanh.** Để tín hiệu nguyên như thế. Vẽ $\ln(P_\infty - P)$ theo thời gian cho mười hai điểm từ phút 3 đến phút 18, và đọc $k$ từ độ dốc. Làm lại với 8 điểm đầu và với cả 16 điểm.
3. **Lúc bắt đầu, có các cặp.** Các tác giả lấy cân bằng của các cặp từ công trình cũ hơn của người khác. Theo cách viết của chúng ta, nó là $K = p(\ce{NO2})^2/p(\ce{N2O4}) = 813$ mmHg ở 55 °C. Tìm áp suất đầu $p_0$ từ $K$ và $P_\infty$, bằng công thức thứ nhất dưới đây.
4. **Trừ các cặp ra.** Với mỗi số đọc, tính xem bao nhiêu $\ce{N2O5}$ đã phản ứng, bằng công thức thứ hai. Vẽ $\ln$ của phần còn lại rồi đọc $k$ một lần nữa, cho cùng những cách chọn điểm ấy.
5. **Bảng kia.** Các tác giả in ra lượng đã phản ứng ở mỗi thời điểm. Ở phút 3, 6, 9, 12, 22 và 38, họ có 72,9; 135,2; 182,8; 217,8; 285,7 và 320,0 mmHg. Bạn cách họ bao xa?
6. **Một $K$ khác.** $K$ này có tin được không? Một bảng có $\Delta_\mathrm{f}G^\circ$ = 51,31 và 97,89 kJ/mol cho $\ce{NO2}$ và $\ce{N2O4}$ ở 25 °C, và $\Delta_\mathrm{f}H^\circ$ = 33,18 và 9,16 kJ/mol [@wagman1968]. Hãy tính $K$ ở 25 °C, chuyển nó lên 55 °C rồi so sánh. Sau đó làm lại bước 3 và bước 4 với $K$ mới của bạn. Điều gì xảy ra với $k$?

:::

## Các công thức bạn cần {#sec:rat-pair-formula}

Gọi $x$ là áp suất của phần $\ce{N2O5}$ đã mất, và $\Delta = P - p_0$ là phần áp kế đã tăng thêm. Các phân tử đứng một mình có áp suất $m$, các cặp có áp suất $d$.

Mỗi $\ce{N2O5}$ trao hai nguyên tử nitơ cho khí màu nâu, nên $m + 2d = 2x$. Áp kế mất $x$ và được thêm $\tfrac{1}{2}x$ của oxygen, $m$ và $d$. Gộp lại, $\Delta = m + d - \tfrac{1}{2}x$. Giải hai phương trình này theo $m$ và $d$:
$$ m = 2\Delta - x, \qquad d = \tfrac{3}{2}x - \Delta. $$
*Lúc bắt đầu.* Lúc cuối, mọi thứ đã mất hết, nên $x = p_0$ và $\Delta = P_\infty - p_0$. Khi đó $m = 2P_\infty - 3p_0$ và $d = \tfrac{5}{2}p_0 - P_\infty$. Cân bằng nói rằng $m^2 = Kd$, và đó là một phương trình bậc hai theo $p_0$. Trong hai nghiệm của nó, nghiệm nhỏ hơn là đúng, vì nghiệm lớn hơn làm $m$ âm:
$$ p_0 = \frac{b - \sqrt{b^2 - 36c}}{18}, \qquad b = 12P_\infty + \tfrac{5}{2}K, \quad c = 4P_\infty^2 + KP_\infty. $$ {#eq:rat-start-from-the-end}

*Mọi thời điểm khác.* Bây giờ đã biết $p_0$, và $m^2 = Kd$ là một phương trình bậc hai theo $x$. Một lần nữa, nghiệm nhỏ hơn là đúng:
$$ x = \frac{B - \sqrt{B^2 - 4C}}{2}, \qquad B = 4\Delta + \tfrac{3}{2}K, \quad C = 4\Delta^2 + K\Delta. $$ {#eq:rat-take-out-the-pairs}

Hãy thử. Với $K = 813$ và $P_\infty = 673{,}7$ mmHg, bạn có $b = 10\,116{,}9$ và $c = 2\,363\,205$, và $p_0 = 331{,}1$ mmHg. Ở phút 12, $\Delta = 572{,}2 - 331{,}1 = 241{,}1$, nên $B = 2183{,}9$ và $C = 428\,531$, và $x = 218{,}0$ mmHg.

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Lúc bắt đầu, không có cặp:** $673{,}7/2{,}5 = 269{,}5$ mmHg.
- **Cách nhanh:** nó cho 0,0973 mỗi phút với mười hai điểm, 0,102 với 8 điểm đầu, và 0,0935 với cả 16 điểm. Con số phụ thuộc vào những điểm bạn chọn. Một đường thẳng đúng sẽ không phụ thuộc mạnh đến thế. Đó là lời cảnh báo tốt nhất mà tín hiệu thô cho bạn.
- **Lúc bắt đầu, có các cặp:** 331,1 mmHg. Các tác giả đọc 331,3 từ một đường cong lớn vẽ tay. Khi đó lúc cuối có 354 mmHg phân tử đứng một mình và 154 mmHg các cặp.
- **Khi đã trừ các cặp ra:** mười hai điểm cho 0,0917, cả 16 điểm cho 0,0908 và 8 điểm đầu cho 0,0931 mỗi phút. Vậy cách chọn điểm khác chỉ làm con số dời nhiều nhất 3 phần trăm, còn lúc trước là 9. Các tác giả có 0,0909 cho lần chạy này. Đó là trung bình của các hằng số giữa một số đọc và số đọc kế tiếp. Các điểm cuối phụ thuộc vào lúc bắt đầu: với 331,3 thay cho 331,1 mmHg, cả 16 điểm cho 0,0899.
- **Bảng kia.** Ở đâu bạn cũng khớp trong vòng 0,6 mmHg, trừ phút 9. Ở đó bạn có 183,9 còn bài báo có 182,8. Áp suất in cho thời điểm này không khớp với chính các số bên cạnh nó, còn 539,0 thay cho 539,8 mmHg thì khớp. Đó là một lỗi in, và một phép tính đã tìm ra nó sau một trăm năm (P2, @lab:fas-n2o5).
- **Một $K$ khác.** Ở 25 °C, bước $\ce{N2O4 -> 2NO2}$ tốn 4,73 kJ/mol năng lượng Gibbs và 57,20 kJ/mol nhiệt [@wagman1968]. Từ đó $K = 0{,}148$ bar ở 25 °C. Chuyển lên 55 °C với nhiệt không đổi, nó là 1,22 bar hay 917 mmHg. Con số này lớn hơn 813 là 13 phần trăm. Với 917, áp suất đầu dời xuống 327,5 mmHg, và mười hai điểm cho $k$ = 0,0917 mỗi phút, đúng như trước.

Bạn có ngờ điều này không? Lúc bắt đầu và các số đọc cùng đi qua một $K$, và sai số của nó gần như triệt tiêu. Nhưng hãy thử chỉ sửa một nửa. Lấy 917 cho các số đọc và giữ nguyên áp suất đầu cũ 331,1 thì mười hai điểm cho 0,0863. Con số ấy thấp hơn 6 phần trăm, mà bạn đã dùng cái $K$ tốt hơn. 331,1 trông như một con số đo được, nhưng trong nó có cái $K$ cũ.

::: pitfall pit:rat-computed-start (Một lúc bắt đầu chưa ai từng đo)
Hãy tính $K$ từ $p_0 = 331{,}3$ và $P_\infty = 673{,}7$ mmHg. Bạn được 809, gần 813, và trông nó như một phép thử đẹp cho các cặp. Đó là một vòng tròn. Các tác giả đã đưa $K$ của họ vào để có lúc bắt đầu, và bạn chỉ lấy nó ra lại. Trước khi thử một con số bằng một bảng, hãy hỏi con số nào trong bảng được đọc và con số nào được tính.
:::

**Số liệu loại trừ điều gì.** Áp suất thô là một tổng đơn giản: không phải. Nếu mọi $\ce{NO2}$ đều đứng một mình thì cách chọn điểm nào cũng cho cùng một hằng số, mà ở đây chúng cho 0,102; 0,0973 và 0,0935.

**Số liệu không nói được điều gì.** Độ lớn của $K$. Với bất kì $K$ nào từ 700 đến 1100 mmHg, mười hai điểm cho cùng một $k$, sai khác không quá nửa phần trăm, và đường thẳng gần như thẳng như nhau. Muốn có $K$, bạn cần một thứ gì đó từ bên ngoài. Các tác giả có nó: với những lượng $\ce{N2O5}$ đã cân, áp suất lúc cuối đúng như họ đã tính (trang 57).
