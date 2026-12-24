---
title: Cặp còn lại của năm 1900
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/07-the-other-pair-of-1900.md
source_hash: c4fde26e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng số ở dưới và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã gõ các con số từ ảnh của trang in, và lần gõ thứ hai, cũng do một chương trình, cho kết quả trùng khớp. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Chloroform và acetone nghe theo hai định luật ở hai đầu của bảng. Một cặp thì mới là một trường hợp. Với hai chất lỏng giữ nhau *lỏng hơn* giữ chính mình thì có như thế không? Zawidzki đã đo carbon disulfide và acetone ở 35,17 °C, trong cùng dụng cụ ấy. Lần này bạn chỉ nhận được những gì ông đã đọc: áp suất chung và hai thành phần. Tất cả phần còn lại là việc của bạn.

::: lab lab:mix-zawidzki (Hai định luật ở hai đầu) {kind=data data=zawidzki-1900}

Đừng tự trộn các chất lỏng này. Carbon disulfide là chất độc, và hơi của cả hai chất đều dễ bắt lửa, nên chỗ của chúng là phòng thí nghiệm. Mọi việc ở đây đều làm với những con số.

A là carbon disulfide và B là acetone. Hai chất lỏng tinh khiết có $p_\mathrm{A}^* = 512{,}3$ mmHg và $p_\mathrm{B}^* = 343{,}8$ mmHg [@zawidzki1900, Table 28].

| $x_\mathrm{A}$, chất lỏng | $y_\mathrm{A}$, hơi | $p$, mmHg |
| --- | --- | --- |
| 0,0624 | 0,2506 | 441,7 |
| 0,1330 | 0,4012 | 514,8 |
| 0,1991 | 0,4834 | 562,5 |
| 0,2869 | 0,5452 | 602,9 |
| 0,4058 | 0,5986 | 634,1 |
| 0,4933 | 0,6242 | 646,0 |
| 0,6124 | 0,6529 | 653,9 |
| 0,7197 | 0,6836 | 654,6 |
| 0,8280 | 0,7207 | 645,1 |
| 0,9191 | 0,7989 | 614,1 |
| 0,9620 | 0,8723 | 574,2 |

Đây là mười một trong 35 hỗn hợp của ông.

**Việc của bạn.**

1. **Các phần.** Tính $p_\mathrm{A} = y_\mathrm{A}\,p$ và $p_\mathrm{B} = p - p_\mathrm{A}$ cho mỗi hàng. Vẽ cả hai phần và áp suất chung lên tờ giấy của @fig:mix-lab-zawidzki-page, nơi các vạch của Raoult đã có sẵn.
2. **Raoult ở đầu đông.** Tính $p_\mathrm{B}/(x_\mathrm{B}\,p_\mathrm{B}^*)$ cho ba hàng đầu và $p_\mathrm{A}/(x_\mathrm{A}\,p_\mathrm{A}^*)$ cho ba hàng cuối. Nếu định luật đúng thì các số này tiến đến 1.
3. **Henry ở đầu hiếm.** Tính $p_\mathrm{A}/x_\mathrm{A}$ cho ba hàng đầu và $p_\mathrm{B}/x_\mathrm{B}$ cho ba hàng cuối. Kẻ một vạch thẳng qua hai điểm hiếm nhất rồi đi tiếp đến số không. Mỗi hằng số chắc chắn đến đâu?
4. **Tất cả các hệ số.** Tính $\gamma_\mathrm{A}$ và $\gamma_\mathrm{B}$ cho mỗi hàng, đếm từ chất lỏng tinh khiết, và $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$.
5. **Phép thử.** Vẽ $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ theo $x_\mathrm{A}$. Đo hai diện tích, bằng cách đếm ô vuông hoặc bằng các hình thang. Chúng có bằng nhau không?
6. **Một con số cho cả cặp.** Tính $G_\mathrm{m}^\mathrm{E}/(x_\mathrm{A}x_\mathrm{B})$ cho mỗi hàng, theo @eq:mix-excess. Nếu dung dịch chính quy là đúng thì mọi hàng sẽ cho cùng một $\Omega$.

Hãy viết ra năm kết quả của bạn trước khi đọc tiếp.
:::

::: figure fig:mix-lab-zawidzki-page {fig=p3-10-lab-zawidzki-page width=1}
Giấy cho bước 1. Các đường của Raoult chỉ cần áp suất của hai chất lỏng tinh khiết. Các chấm của bạn sẽ không nằm trên chúng.
:::

## So sánh

Hãy làm phần của bạn trước.

| $x_\mathrm{A}$ | $p_\mathrm{A}$, mmHg | $p_\mathrm{B}$, mmHg | $\gamma_\mathrm{A}$ | $\gamma_\mathrm{B}$ | $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ | $G_\mathrm{m}^\mathrm{E}/(x_\mathrm{A}x_\mathrm{B})$, kJ/mol |
| --- | --- | --- | --- | --- | --- | --- |
| 0,0624 | 110,7 | 331,0 | 3,46 | 1,03 | 1,22 | 4,5 |
| 0,1330 | 206,5 | 308,3 | 3,03 | 1,03 | 1,08 | 3,9 |
| 0,1991 | 271,9 | 290,6 | 2,67 | 1,06 | 0,93 | 3,8 |
| 0,2869 | 328,7 | 274,2 | 2,24 | 1,12 | 0,69 | 3,9 |
| 0,4058 | 379,6 | 254,5 | 1,83 | 1,25 | 0,38 | 4,0 |
| 0,4933 | 403,2 | 242,8 | 1,60 | 1,39 | 0,14 | 4,1 |
| 0,6124 | 426,9 | 227,0 | 1,36 | 1,70 | −0,22 | 4,3 |
| 0,7197 | 447,5 | 207,1 | 1,21 | 2,15 | −0,57 | 4,5 |
| 0,8280 | 464,9 | 180,2 | 1,10 | 3,05 | −1,02 | 4,8 |
| 0,9191 | 490,6 | 123,5 | 1,04 | 4,44 | −1,45 | 5,5 |
| 0,9620 | 500,9 | 73,3 | 1,02 | 5,61 | −1,71 | 5,7 |

**Raoult.** Các con số ở bước 2 là hệ số của chất chiếm số đông. Với acetone, chúng là 1,06; 1,03 và 1,03, còn với carbon disulfide là 1,10; 1,04 và 1,02. Chúng tiến đến 1 ở cả hai đầu. Nhưng số đông phải chiếm từ 95 % trở lên thì định luật mới đúng đến 2 %. Hai chất không ưa nhau đến mức ấy thì ảnh hưởng lan ra rất xa.

**Henry.** Đường thẳng qua hai hàng hiếm nhất cho 1970 mmHg với carbon disulfide trong acetone, và 2290 mmHg với acetone trong carbon disulfide. Lấy hàng thứ hai và thứ ba thay cho hàng thứ nhất và thứ hai, bạn được 1930 và 1950. Vậy hằng số thứ nhất đúng đến vài phần trăm. Hằng số thứ hai thì không: ở đó đường cong vẫn còn uốn, và ta chỉ có thể nói "khoảng 2300, có lẽ lệch 10 hay 15 %". Cả hai đều lớn hơn áp suất của chất lỏng tinh khiết rất nhiều. Một phân tử hiếm muốn ra đi gấp khoảng bốn lần, và gần bảy lần, so với khi ở nhà, nơi đồng loại giữ nó lại.

**Các diện tích.** Với các hình thang và hai đầu thẳng, chúng tôi được 0,387 ở trên trục và 0,387 ở dưới trục. Đường cong cắt trục ở gần $x_\mathrm{A} = 0{,}54$. Các con số của bài báo qua được phép thử, và một đường cong trơn đi qua cả 35 hỗn hợp, kéo dài đến hai mép, cho 0,390 và 0,391. Hai mép thêm khoảng 0,01 không chắc chắn.

**Một $\Omega$ thôi ư?** Chỉ gần đúng. Các hàng giữa cho khoảng 4,0 kJ/mol, còn hai đầu lên đến 5,7. Cái vòm của dung dịch chính quy là một nét phác khá ổn ở giữa, và quá thấp ở hai đầu. Các con số ở hai đầu cũng là những con số ít chắc chắn nhất, vì ở đó một sai số nhỏ của $x$ làm $\gamma$ của chất hiếm thay đổi nhiều nhất.

**Số liệu của bạn loại bỏ điều gì.** Đó là ý nghĩ cho rằng định luật Raoult là một định luật thô cho mọi hỗn hợp. Khi gần như mỗi thứ một nửa, áp suất chung là 646 mmHg, trong khi định luật cho 427. Lệch 219 mmHg, gấp một nghìn lần sai số của áp kế.

**Chúng không cho thấy được gì.** Vì sao carbon disulfide và acetone giữ nhau kém đến thế. Bạn có các áp suất chứ không có bức tranh nào của một phân tử.

## Thay đổi một điều

- Chỉ dùng sáu hàng đầu và tính $\gamma_\mathrm{B}$ từ $\gamma_\mathrm{A}$, từng bước một, như @exr:mix-two-paths làm với cặp kia.
- Giả sử khúc xạ kế đọc mọi $y_\mathrm{A}$ quá lớn 0,005. Hãy làm lại phép thử ở bước 5. Bây giờ hai diện tích chênh nhau bao nhiêu? Kết quả cho bạn biết phép thử tìm ra được sai số cỡ nào.
- Làm các bước 1 đến 4 với bảng của chloroform và acetone ở @sec:mix-eleven-rows, rồi so với @fig:mix-gamma-of-both.
