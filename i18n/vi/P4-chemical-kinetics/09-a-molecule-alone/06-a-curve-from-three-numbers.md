---
title: Một đường cong từ ba con số
source: content/P4-chemical-kinetics/09-a-molecule-alone/06-a-curve-from-three-numbers.md
source_hash: da8ca64b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần hai bảng, một máy tính bỏ túi hoặc một bảng tính, và giấy có luỹ thừa của mười trên cả hai trục. Bảng thứ nhất ngắn. Nó có hai giới hạn và một thừa số.

## Câu hỏi

Một nhóm chuyên gia gói nhiều phép đo của một giai đoạn vào ba con số. Ba con số ấy nói gì về đường cong ở khoảng giữa? Và đường cong này có giải thích được một cái bình của năm 1930, trong đó không ai thấy được chính giai đoạn ấy không?

::: lab lab:alo-fall-off (Vùng suy giảm của N2O5, trên giấy) {kind=data data=fall-off-2004}

Đừng điều chế chất này. Nó là một chất oxi hoá mạnh, và khí màu nâu thoát ra từ nó làm hại phổi. Mọi việc ở đây chỉ làm với các con số.

**Bảng 1.** Sự mở ra $\ce{N2O5 + M -> NO2 + NO3 + M}$ với nitơ làm M, ở 25 °C. Tính từ các tham số của [@atkinson2004, trang 1591].

| $k_0$ | $k_\infty$ | $F_\mathrm{c}$ |
| --- | --- | --- |
| $\qty{75.9}{L/(mol s)}$ | $\qty{0.0703}{1/s}$ | 0,35 |

Đây là những con số *được khuyên dùng*, không phải số đo thô. Nhóm ấy xem các phép đo của người khác, lựa chọn, rồi vẽ qua chúng một đường cong có dạng của @eq:alo-broad. Nhóm cho $k_0$ độ không đảm bảo đo ± 0,2 và $k_\infty$ độ không đảm bảo đo ± 0,3, tính theo logarit cơ số mười.

**Bảng 2.** *Cả* quá trình phân huỷ của $\ce{N2O5}$ trong cái bình của năm 1930 ở 40 °C [@ramsperger1930]. Áp suất là áp suất lúc đầu. Phần là hằng số chia cho giá trị của nó trong khí đặc, như các tác giả in ra. Cột cuối là độ lệch trung bình của họ, cũng viết thành phần. Các lần chạy xếp theo thứ tự của áp suất.

| lần chạy | áp suất, Pa | phần | độ lệch |
| --- | --- | --- | --- |
| 1 | 6,27 | 0,947 | 0,17 |
| 2 | 5,75 | 0,973 | 0,05 |
| 3 | 1,89 | 0,871 | 0,09 |
| 4 | 1,29 | 0,875 | 0,09 |
| 5 | 1,13 | 0,682 | 0,07 |
| 6 | 0,97 | 0,606 | 0,04 |
| 7 | 0,75 | 0,708 | 0,09 |

**Việc của bạn.**

1. **Đoán trước.** Sự mở ra đi từ 10 đến 90 phần trăm giới hạn của nó trên khoảng áp suất nào? Hãy viết ra hai áp suất.
2. **Định luật đơn giản.** Hãy tính $[\mathrm{M}]$, $x = k_0[\mathrm{M}]/k_\infty$ và $x/(1+x)$ ở 10, 100, 300, $10^3$, $3 \times 10^3$, $10^4$, $3 \times 10^4$ và $10^5$ Pa.
3. **Thừa số.** Hãy tính $F$ ở cùng các áp suất ấy bằng @eq:alo-broad, rồi tính $k/k_\infty$. Hãy vẽ cả hai đường cong lên @fig:alo-data-lab-falloff.
4. **Đọc.** Hãy tìm áp suất ứng với một nửa trên mỗi đường cong. Hãy tìm các áp suất ứng với 10 và 90 phần trăm.
5. **Cái bình.** Ở 40 °C, hãy lấy $k_0 = \qty{386}{L/(mol s)}$ và $k_\infty = \qty{0.434}{1/s}$ cho sự mở ra trong nitơ, và 63 phút cho thời gian đợi của cả quá trình trong khí đặc. Hãy tính phần cho bảy lần chạy bằng @eq:alo-waits-again. Rồi hãy nhân $k_0$ với một thừa số $\beta$ cho hạt va chạm tốt hơn. $\beta$ nào tốt nhất?

:::

::: figure fig:alo-data-lab-falloff {fig=p4-09-data-lab-falloff width=1}
Một tờ giấy cho hai đường cong của bạn. Giá trị của định luật đơn giản ở 1000 Pa đã được vẽ. Hãy điền các giá trị khác.
:::

## So sánh

Hãy làm phần của bạn trước. Đây là các con số của chúng tôi. Con số $N$ của @eq:alo-broad là $0{,}75 + 1{,}27 \times 0{,}456 = 1{,}33$.

| áp suất, Pa | $x$ | định luật đơn giản | $F$ | $k/k_\infty$ |
| --- | --- | --- | --- | --- |
| $10^5$ | 43,6 | 0,978 | 0,66 | 0,645 |
| $3 \times 10^4$ | 13,1 | 0,929 | 0,54 | 0,502 |
| $10^4$ | 4,35 | 0,813 | 0,43 | 0,347 |
| $3 \times 10^3$ | 1,31 | 0,566 | 0,35 | 0,200 |
| $10^3$ | 0,435 | 0,303 | 0,38 | 0,114 |
| 300 | 0,131 | 0,116 | 0,48 | 0,056 |
| 100 | 0,0435 | 0,042 | 0,60 | 0,025 |
| 10 | 0,00435 | 0,0043 | 0,78 | 0,0034 |

- **Một nửa:** ở $2{,}3 \times 10^3$ Pa với định luật đơn giản, và ở $3{,}0 \times 10^4$ Pa với đường cong được khuyên dùng.
- **Từ 10 đến 90 phần trăm:** định luật đơn giản cần áp suất tăng 81 lần, từ 260 Pa đến $2{,}1 \times 10^4$ Pa. Đường cong được khuyên dùng đi từ 780 Pa đến khoảng $2 \times 10^7$ Pa. Đó là gần 30 000 lần. Bạn có đoán nhiều đến thế không?
- **Cái bình:** với $\beta = 1$, các phần là 0,74; 0,72; 0,48; 0,39; 0,36; 0,32 và 0,27, tất cả đều quá thấp. Với $\beta = 5$, chúng là 0,93; 0,92; 0,81; 0,75; 0,72; 0,69 và 0,64. Khi ấy khoảng cách điển hình đến các lần chạy là 0,08, lớn khoảng bằng độ phân tán của các lần chạy. Với 6 hoặc 7, nó là 0,07, và với 4 là 0,10. Vậy 5 đến 7 thì hợp, và 4 thì không xa.

::: pitfall pit:alo-limit-from-the-air (Một giới hạn chưa ai thấy)
Ở áp suất của không khí, giai đoạn này ở mức 65 phần trăm giới hạn của nó, và muốn được 90 phần trăm thì cần 200 lần áp suất của không khí. Vậy $k_\infty$ không được đọc ra trong một chất khí đặc. Nó đến từ một đường cong được vẽ kéo dài thêm, với một lí thuyết nói đường cong đi thế nào. Độ không đảm bảo đo nói ra điều này: ± 0,3 trong logarit là một thừa số bằng hai. Khi bạn thấy một giới hạn trong bảng, hãy hỏi đã có ai đến gần nó được bao nhiêu.
:::

**Số liệu loại bỏ điều gì.** Bảng 2 loại bỏ ý rằng cả quá trình phân huỷ giảm cùng với giai đoạn đầu tiên của nó. Nếu thế thì phần ấy phải dưới 0,01 trong cả bảy lần chạy. Nó cũng loại bỏ ý rằng $\ce{N2O5}$ là một hạt va chạm không tốt hơn nitơ, *nếu* cơ chế ba giai đoạn là đúng và thành bình không làm gì.

**Số liệu không nói được điều gì.** Bảng 1 không thể thử định luật Lindemann, vì nó đã là một đường cong chứ không phải một phép đo. Bảng 2 không phân biệt được một hạt va chạm tốt với một thành bình giúp sức. Các tác giả đã thử một cái bình có nhiều thuỷ tinh hơn ở trong, và ở đó chất khí vỡ ra nhanh hơn. Vậy một phần của $\beta$ của chúng ta có thể là thuỷ tinh.
