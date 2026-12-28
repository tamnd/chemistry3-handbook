---
title: Dùng chất khí làm nhiệt kế
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/07-a-gas-as-a-thermometer.md
source_hash: 1af68681
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương này không có bài thực hành nào cho nhà bếp của bạn. Trên bàn bếp, không thể đun nóng và cân một chất khí cho ra kết quả có ý nghĩa: cái bình nhận nhiều nhiệt hơn chất khí bên trong. Nhưng ánh sáng đếm được các phân tử trên từng mức, và từ các số đếm ấy, bạn đọc ra một nhiệt độ. Không ai phải cắm nhiệt kế vào chất khí.

Khi chuyển sang mức quay nhanh hơn kế tiếp, một phân tử CO nhận ánh sáng. Các bước sóng ở đây nằm giữa 2,6 và 0,2 mm. Với mỗi mức $J$ có một vạch, ở đó phân tử đi từ $J$ lên $J+1$. Vạch mạnh khi có nhiều phân tử ngồi ở mức dưới của nó. Với những đám mây tối giữa các ngôi sao, người ta đọc xem chúng lạnh đến đâu chính bằng cách này.

::: lab lab:stp-carbon-monoxide-thermometer (Đọc nhiệt độ từ mười hai vạch) {kind=data data=P6/co-line-strengths}

Tất cả công việc là làm với các con số. Bảng lấy từ một danh mục các vạch phổ [@jplco2026]. Không ai đo các cường độ này. Chúng được *tính* cho 300 K. Vậy bạn biết đáp số trước khi bắt đầu, và bạn không thử cái nhiệt kế. Bạn học cách đọc nó. Hãy nhớ con số 300 K, vì ở cuối bài có một điều bất ngờ.

| $J$ | $\log_{10}$ của cường độ | $J$ | $\log_{10}$ của cường độ |
| ---: | ------: | ---: | ------: |
| 0 | −5,0105 | 6 | −2,6716 |
| 1 | −4,1197 | 7 | −2,5590 |
| 2 | −3,6118 | 8 | −2,4751 |
| 3 | −3,2657 | 9 | −2,4156 |
| 4 | −3,0118 | 10 | −2,3773 |
| 5 | −2,8193 | 11 | −2,3581 |

Cường độ của một vạch không chỉ chứa số phân tử. Tài liệu của danh mục giải thích từng phần [@pickett2003]:

- *Ánh sáng.* Vạch từ $J$ lên $J+1$ có gói $2(J+1)\,k\theta_\mathrm{r}$. Gói lớn hơn thì lấy nhiều năng lượng hơn từ chùm sáng. Phần này cho một thừa số $J+1$.
- *Độ bám.* Ánh sáng có thể nâng phân tử lên từ mỗi trạng thái trong $2J+1$ trạng thái của mức, nhưng không phải từ trạng thái nào cũng dễ như nhau. Cộng tất cả lại, một phân tử cứng cho thừa số $J+1$ thứ hai.
- *Cả hai chiều.* Ánh sáng cũng đẩy phân tử từ $J+1$ xuống $J$, và nhận lại năng lượng. Điều đáng kể là hiệu của hai phần ấy. Chừng nào gói còn nhỏ so với $kT$, phần này cho thừa số $J+1$ thứ ba.

Cái còn lại là thừa số Boltzmann, cho một năng lượng nằm giữa hai mức. Năng lượng ấy là $(J+1)^2\,k\theta_\mathrm{r}$. Vậy cường độ là một con số cố định nhân với
$$ (J+1)^3\;\mathrm{e}^{-(J+1)^2\,\theta_\mathrm{r}/T}. $$ {#eq:stp-line-strength}

1. *Bỏ phần ánh sáng ra.* Với mỗi vạch, tính $y = \log_{10}(\text{cường độ}) - 3\log_{10}(J+1)$.
2. *Vẽ.* Vẽ $y$ theo $(J+1)^2$ trên giấy kẻ ô. Đường ấy có hình dạng gì?
3. *Đọc độ dốc* từ điểm đầu và điểm cuối.
4. *Tìm nhiệt độ.* Độ dốc là $-0{,}4343\,\theta_\mathrm{r}/T$, với $\theta_\mathrm{r} = 2{,}766$ K. (Con số 0,4343 là $\log_{10}\mathrm{e}$.)
5. *So sánh* với 300 K, nhiệt độ mà bảng đã được tính.
6. *Tìm chỗ sai.* Hãy nhìn lại ba phần của ánh sáng. Phần nào có một điều kiện mà phân tử thật có thể không giữ?

:::

Hãy làm xong phần của bạn rồi mới đọc tiếp. @fig:stp-lines có các điểm.

::: figure fig:stp-lines {fig=p6-05-line-strengths-of-co width=1}
Cường độ của mười hai vạch sau khi đã bỏ phần ánh sáng, vẽ theo $(J+1)^2$. Đường thẳng đi qua điểm đầu và điểm cuối. Các con số lấy từ danh mục [@jplco2026] và được tính cho 300 K.
:::

| $J$ | $(J+1)^2$ | $y$ | $J$ | $(J+1)^2$ | $y$ |
| ---: | ---: | ------: | ---: | ---: | ------: |
| 0 | 1 | −5,0105 | 6 | 49 | −5,2069 |
| 1 | 4 | −5,0228 | 7 | 64 | −5,2683 |
| 2 | 9 | −5,0432 | 8 | 81 | −5,3378 |
| 3 | 16 | −5,0719 | 9 | 100 | −5,4156 |
| 4 | 25 | −5,1087 | 10 | 121 | −5,5015 |
| 5 | 36 | −5,1538 | 11 | 144 | −5,5956 |

Table: Các cường độ khi không còn phần ánh sáng.

**Đường thẳng.** Các điểm nằm trên một đường thẳng khít đến nỗi bạn không thấy chỗ cong nào. Độ dốc là $(-5{,}5956 + 5{,}0105)/143 = -0{,}004092$, và
$$ T = \frac{\qty{0.4343}{}\times\qty{2.766}{K}}{\qty{0.004092}{}} = \qty{293.6}{K}. $$

**Điều bất ngờ.** Đáng lẽ phải là 300 K, mà lại thiếu sáu độ. Đường thì thẳng, phép tính thì đúng, còn đáp số sai 2 %. *Một đường thẳng không chứng minh được rằng bạn đã bỏ ra đúng các thừa số.*

**Chỗ sai.** Nó nằm ở độ bám, trong mấy chữ "một phân tử cứng". Trang của danh mục nói rằng các cường độ của họ có phần hiệu chỉnh cho phân tử bị kéo dãn khi quay nhanh. Chúng tôi đi ngược từ 300 K và tìm xem phần hiệu chỉnh ấy làm gì. Ánh sáng bám vào phân tử CO có $J = 11$ kém 2,9 % so với phân tử có $J = 0$. Trên hình vẽ, điều đó trông giống hệt một chất khí lạnh hơn một chút.

**Nhà thiên văn làm gì.** Cô ấy lấy độ bám từ danh mục chứ không lấy từ quy tắc ngắn của ta. Khi ấy cường độ các vạch của một đám mây cho biết nhiệt độ của nó. Chỉ dùng vài vạch đầu thì cũng không giúp được gì. Chỗ sai lớn theo $(J+1)^2$, y như số mũ, nên nó nấp trong từng đoạn của độ dốc. Hãy thử xem: hai vạch $J$ = 0 và $J$ = 2 cho 293,9 K.

## Cái tổng ở bảy nhiệt độ {#sec:stp-lab-sums}

Cũng trang ấy in cái tổng theo các trạng thái quay của CO, tính từng số hạng một. Hãy so nó với một công thức ngắn có thêm một phần ba trạng thái.

| $T$, K | 300 | 225 | 150 | 75 | 37,5 | 18,75 | 9,375 |
| ---------------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| danh mục | 108,865 | 81,718 | 54,581 | 27,455 | 13,897 | 7,122 | 3,744 |
| $T/\theta_\mathrm{r}$ | 108,460 | 81,345 | 54,230 | 27,115 | 13,557 | 6,779 | 3,389 |
| $T/\theta_\mathrm{r} + \tfrac13$ | 108,793 | 81,678 | 54,563 | 27,448 | 13,891 | 7,112 | 3,723 |

Table: Cái tổng theo các mức quay của CO. Dòng đầu lấy từ [@jplco2026].

Ta thấy hai điều. Khi lạnh, một phần ba trạng thái là người bạn tốt: ở 9,4 K, nó biến sai số 9 % thành 0,6 %. Ở đầu ấm, danh mục cao hơn cái tổng của ta 0,07 %. Ở đó phân tử lại bị kéo dãn. Các mức cao của nó nằm thấp hơn một chút so với điều $J(J+1)$ nói, nên có thêm vài mức mở cửa. Cũng một chỗ sai nhỏ của phân tử cứng hiện ra cả trong các vạch lẫn trong cái tổng.
