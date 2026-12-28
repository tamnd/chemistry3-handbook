---
title: Chín hằng số của năm 1899
source: content/P6-statistical-thermodynamics/14-rates-from-counting/06-nine-constants-of-1899.md
source_hash: 6dc0eeb0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy tự làm lại công việc của @sec:hydrogen-iodide-again, với các con số của bài báo. Bạn cần một cây bút chì, một máy tính bỏ túi và một giờ. Tất cả công việc là làm với các con số. Các chất khí ở lại trong bài báo năm 1899.

::: lab lab:top-bodenstein-counted (Một cái đỉnh từ chín con số) {kind=data data=P4/hydrogen-iodide-1899}

Bảng cho hằng số $k$ của $\ce{2HI -> H2 + I2}$, như Bodenstein *đã đo* [@bodenstein1899]. Đơn vị nồng độ của ông là 1/22,414 mol/L và đơn vị thời gian là phút. Hằng số của ông đếm các phân tử HI bị mất đi.

| $t$, °C | $T$, K | $k$, đơn vị của ông | $1000/T$ |
| ---: | ---: | ---: | ---: |
| 508 | 781 | 0,1059 | 1,280 |
| 443 | 716 | 0,00670 | 1,397 |
| 427 | 700 | 0,00310 | 1,429 |
| 410 | 683 | 0,00137 | 1,464 |
| 393 | 666 | 0,000588 | 1,502 |
| 374 | 647 | 0,000230 | 1,546 |
| 356 | 629 | 0,0000809 | 1,590 |
| 302 | 575 | 0,00000326 | 1,739 |
| 283 | 556 | 0,000000942 | 1,799 |

1. *Đoán trước đã.* Một đỉnh cứng gồm bốn nguyên tử, hay một đỉnh lỏng? Hãy viết ra bạn nghĩ thừa số $A$ sẽ thế nào so với các quả cầu: bằng, bằng một phần mười, hay bằng một phần nghìn.
2. *Đơn vị.* Chỉ ra rằng con số của ông nhân với $22{,}414/60$ thì có đơn vị L/(mol s), và một nửa của nó đếm số lượt của phương trình. Hãy làm việc này cho 700 K.
3. *Hai điểm.* Lấy hai hàng 443 °C và 356 °C. Tìm độ dốc $E_\mathrm{a}$ và thừa số $A$ từ hai điểm này.
4. *Tất cả các điểm.* Vẽ $\ln k_\mathrm{r}$ theo $1000/T$ lên tờ giấy của @fig:top-factor-sheet. Đặt một cái thước đi qua chín điểm. Đọc độ dốc rồi kéo tiếp đến $1000/T = 0$.
5. *Các quả cầu.* Tính @eq:top-hard-balls cho $d$ = 0,30; 0,35 và 0,40 nm ở 700 K, với $\mu = 63{,}96$ u. Đừng quên ½ và $\mathrm{e}^{1/2}$.
6. *Tỉ số.* Hãy chia. Rồi viết một câu mà các con số của bạn cho phép, và một câu mà chúng không cho phép.

:::

::: figure fig:top-factor-sheet {fig=p6-14-lab-factor-sheet width=1}
Tờ giấy cho bài thực hành. Hướng sang phải là $1000/T$, bắt đầu từ số không. Chín điểm nằm rất xa cái trục mà ở đó ta đọc $A$.
:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

## Một chương trình tìm thấy gì {#sec:top-lab-found}

Chưa có người nào làm thử bài này. Một chương trình đã làm các bước.

**Đơn vị.** $0{,}00310\times22{,}414/60 = 1{,}158\times10^{-3}$ L/(mol s), và một nửa của số này là $5{,}79\times10^{-4}$.

**Hai điểm.** Tỉ số của hai hằng số là $0{,}00670/0{,}0000809 = 82{,}8$, và logarit của nó là 4,417. Hai giá trị của $1000/T$ chênh nhau 0,1932. Vậy $E_\mathrm{a} = 8{,}3145\times4{,}417/(0{,}1932\times10^{-3}) = 190$ kJ/mol. Từ đó $A = 9{,}3\times10^{10}$ L/(mol s), gấp đôi giá trị của đường thẳng đầy đủ. Một cặp hàng khác, 427 °C và 302 °C, cho 184 kJ/mol.

**Tất cả các điểm.** $E_\mathrm{a} = 185{,}7\pm1{,}8$ kJ/mol và $A = 4{,}4\times10^{10}$ L/(mol s), với một thừa số 1,4 về mỗi phía. Các điểm lệch khỏi đường thẳng 10 %. Điểm nóng nhất nằm cao hơn đường thẳng 19 %, và điểm lạnh nhất nằm cao hơn 12 %. Các điểm ở giữa nằm thấp hơn một chút. Vậy có thể đường thật hơi cong, hoặc cái lò không nóng đều ở mọi chỗ như nhiệt kế chỉ. Từ chín con số, chúng tôi không nói được là điều nào.

**Các quả cầu và tỉ số.**

| $d$, nm | $A_\text{quả cầu}$, L/(mol s) | $A/A_\text{quả cầu}$ |
| ---: | ---: | ---: |
| 0,30 | $6{,}8\times10^{10}$ | 0,65 |
| 0,35 | $9{,}2\times10^{10}$ | 0,48 |
| 0,40 | $1{,}20\times10^{11}$ | 0,37 |

**Các con số cho phép điều gì.** "Cái đỉnh không cứng: một đỉnh cứng sẽ làm $A$ nhỏ đi một trăm lần." Câu này đứng vững với mỗi $d$ trong bảng và với mỗi cặp hàng.

**Chúng không cho phép điều gì.** "48 % số lần chạm có hướng đúng." Chữ số thứ hai không ai biết, và ngay cả chữ số thứ nhất cũng phụ thuộc vào một $d$ do chúng tôi chọn. Bạn cũng không được nói nguyên tử nào rời đi trước. Một thừa số đếm các trạng thái. Nó không vẽ ra chúng.

## Thêm một bước nữa {#sec:top-lab-more}

Bước đi từ các điểm đến cái trục thì dài: từ 1,28 đến số không, trong khi chính các điểm chỉ trải ra trên 0,52. Đó là cánh tay đòn dài của P4 (@sec:war-long-lever). Hãy đặt thước một lần dốc hơn một chút và một lần thoải hơn một chút, sao cho nó vẫn chạm phần lớn các điểm. $A$ dời đi bao nhiêu? Hãy so câu trả lời của bạn với thừa số 1,4.
