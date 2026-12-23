---
title: Một chất khí giữa đám đông
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/05-a-gas-in-a-crowd.md
source_hash: 1d14f38a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử ammonia ở 100 bar không ở một mình. Trong ammonia tinh khiết, láng giềng nào cũng là ammonia, và hai bên giữ nhau khá chặt. Trong lò phản ứng, cứ sáu láng giềng thì năm là hydrogen hoặc nitơ, mà hai chất này gần như không hút gì. Vậy đám đông cũng quan trọng, chứ không riêng gì chất khí ấy.

## Ai gặp ai? {#sec:fug-pairs}

@fig:fug-three-pairs đếm các loại cặp trong một hỗn hợp hai chất khí. Có ba loại chứ không phải hai: 1 với 1, 2 với 2, và 1 với 2.

::: figure fig:fug-three-pairs {fig=p3-08-three-pairs width=1}
Một hỗn hợp hai chất khí và các cặp trong đó. Hãy bốc ngẫu nhiên hai phân tử. Xác suất của mỗi loại cặp suy ra từ các phần $x_1$ và $x_2$.
:::

$B$ là chuyện của các cặp, nên $B$ của một hỗn hợp là trung bình trên các cặp có thể gặp nhau. Phân tử thứ nhất thuộc loại $i$ với xác suất $x_i$, và phân tử thứ hai thuộc loại $j$ với xác suất $x_j$:
$$ B = \sum_i\sum_j x_i\,x_j\,B_{ij}. $$ {#eq:fug-b-mix}
(Ở tập P2, chỉ số của một chất trong một tổng là J, còn ở Chương 7 nó là B. Ở đây chữ B đã có việc khác, nên ta viết $i$ và $j$.) $B_{11}$ thuộc về chất khí 1 tinh khiết. $B_{12}$ là điều mới, và không phép đo nào trên các chất khí tinh khiết cho được nó.

Một chất khí giữa đám đông chịu tác dụng thế nào? Ta cần hoạt áp của riêng nó, $f_i = \phi_i\,x_i\,p$. Với $\phi_i = 1$, đây là áp suất riêng phần mà bạn đã biết.

::: derivation der:fug-phi-in-mixture (Một chất khí trong hỗn hợp, ở áp suất thấp) {lean="none: đạo hàm của một tổng kép và tích phân của mục trước; mô hình là vật lí"}
Lấy $n_1$ mol chất khí 1, $n_2$ mol chất khí 2, và cứ thế, tổng cộng là $n$. Ở áp suất thấp, thể tích là phần lí tưởng cộng thêm $nB$:
$$ V = \frac{nRT}{p} + nB = \frac{nRT}{p} + \frac{1}{n}\sum_i\sum_j n_i\,n_j\,B_{ij}. $$
*Chỗ cho thêm một mol.* Thể tích mol riêng phần của chất khí $i$ là độ dốc của $V$ khi chỉ có $n_i$ tăng. Trong tổng kép, $n_i$ đứng ở hai chỗ, một lần là phân tử thứ nhất và một lần là phân tử thứ hai. Với $B_{ij} = B_{ji}$, điều này cho $2\sum_j n_jB_{ij}$. Thừa số $1/n$ cho $-1/n^2$ nhân với tổng kép. Vậy
$$ V_i = \frac{RT}{p} + 2\sum_j x_j\,B_{ij} - B. $$
*Từ chỗ đến $\mu$.* Cũng như với một chất tinh khiết, $\mathrm{d}\mu_i = V_i\,\mathrm{d}p$ ở nhiệt độ không đổi và các phần không đổi. (Đó là quy tắc về đạo hàm bậc hai hỗn hợp của $G$, như với một hệ thức Maxwell.) Với khí lí tưởng trong hỗn hợp, $V_i = RT/p$. Lấy hiệu rồi cộng lại từ không, như trong @der:fug-phi-from-z:
$$ \ln\phi_i = \frac{p}{RT}\left(2\sum_j x_j\,B_{ij} - B\right). $$ {#eq:fug-phi-mix}

*Hai phép thử.* Nếu mọi phân tử thuộc cùng một loại, dấu ngoặc là $2B - B = B$, và ta trở lại @eq:fug-phi-b. Còn một phân tử lẻ loi của chất khí 1 giữa rất nhiều chất khí 2 thì có $x_2 = 1$: dấu ngoặc là $2B_{12} - B_{22}$. Nó chỉ gặp chất khí 2, nên $B_{11}$ không được tính đến.
:::

## Trộn các hằng số {#sec:fug-mix-constants}

Với áp suất cao hơn, bạn lại dùng một phương trình trạng thái. Hỗn hợp có $a$ và $b$ của riêng nó. Chỗ của các phân tử thì cộng lại. Lực hút thì tính theo cặp, và với hai phân tử khác loại, người ta thường phỏng đoán bằng trung bình nhân:
$$ b = \sum_i x_i\,b_i, \qquad a = \sum_i\sum_j x_i\,x_j\,a_{ij}, \qquad a_{ij} = \sqrt{a_i a_j}\,(1 - k_{ij}). $$ {#eq:fug-mix-ab}
Con số nhỏ $k_{ij}$ được chỉnh cho khớp với các phép đo của từng cặp [@huber2022]. Không có phép đo thì lấy số không, và ở đây ta làm như thế. @fig:fug-mix-table có phép tính cho chất khí trong lò.

::: figure fig:fug-mix-table {fig=p3-08-mix-a-and-b width=1}
Các hằng số Peng-Robinson ở 723 K, cho các chất khí tinh khiết và cho một hỗn hợp có 16,9 phần trăm ammonia, còn lại là một phần nitơ với ba phần hydrogen. Mọi $k_{ij}$ bằng không.
:::

Ammonia là một phần sáu số phân tử và hút mạnh gấp mười lần các chất kia. Với các hằng số đã trộn, @eq:fug-peng-robinson cho $pV_\mathrm{m}/(RT)$ của hỗn hợp. Với từng chất khí riêng, cách làm của @der:fug-phi-from-v vẫn dùng được, chỉ khác là lấy độ dốc theo $n_i$ thay cho cả tổng. Ta chỉ ghi kết quả, với $z = pV_\mathrm{m}/(RT)$ của hỗn hợp:
$$ \ln\phi_i = \frac{b_i}{b}(z-1) - \ln\frac{p(V_\mathrm{m}-b)}{RT} - \frac{a}{2\sqrt2\,bRT}\left(\frac{2\sum_j x_ja_{ij}}{a} - \frac{b_i}{b}\right)\ln\frac{V_\mathrm{m}+(1+\sqrt2)b}{V_\mathrm{m}+(1-\sqrt2)b}. $$ {#eq:fug-phi-pr-mix}
Với một chất khí tinh khiết, $b_i = b$ và tổng ấy là $a$, nên dấu ngoặc là 1, và bạn lại có @eq:fug-phi-pr.

::: example ex:fug-mixture (Ammonia giữa nitơ và hydrogen)
Ở 450 °C và 100 bar, chất khí có 16,9 % ammonia, 20,8 % nitơ và 62,3 % hydrogen. $\phi$ của ammonia lớn bao nhiêu?

*Trước hết tính tay,* bằng @eq:fug-phi-mix. $B_{ij} = \tfrac12(b_i + b_j) - \sqrt{a_ia_j}/(RT)$ với $RT = 60{,}13$ L bar/mol và các hằng số của @fig:fug-mix-table trước khi làm tròn, tính bằng cm³/mol:

| Cặp | $\ce{NH3}$, $\ce{NH3}$ | $\ce{NH3}$, $\ce{N2}$ | $\ce{NH3}$, $\ce{H2}$ | $\ce{N2}$, $\ce{N2}$ | $\ce{N2}$, $\ce{H2}$ | $\ce{H2}$, $\ce{H2}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $B_{ij}$ | −19,50 | 10,66 | 7,28 | 20,13 | 16,49 | 12,85 |

Hỗn hợp có $B = 11{,}86$. Với ammonia, $2\sum_j x_jB_{ij} = 2 \times (-3{,}30 + 2{,}22 + 4{,}54) = 6{,}92$. Dấu ngoặc là $6{,}92 - 11{,}86 = -4{,}94$ cm³/mol, nên
$$ \ln\phi = \frac{100 \times (\qty{-4.94}{})}{60\,130} = -\qty{0.0082}{}, \qquad \phi = \qty{0.992}{}. $$

*Rồi dùng cả phương trình,* bằng một chương trình: 0,994. Với nitơ, nó cho 1,036, và với hydrogen là 1,023.

*So sánh.* Ammonia tinh khiết ở cùng áp suất có 0,971. Giữa đám đông, nó gần như lí tưởng, vì nó ít gặp đồng loại. Hoạt áp của nó là $0{,}994 \times 0{,}169 \times 100 = 16{,}8$ bar.
:::

@fig:fug-phi-mixture đi tiếp lên áp suất cao hơn. Ammonia tinh khiết chìm xuống 0,91. Giữa đám đông, nó ở gần 1 rồi đi lên cùng các chất khí khác.

::: figure fig:fug-phi-mixture {fig=p3-08-phi-in-the-mixture width=1}
$\phi$ của ammonia ở 723 K, khi tinh khiết và trong hỗn hợp của @ex:fug-mixture. Tính bằng phương trình Peng-Robinson với mọi $k_{ij} = 0$.
:::

## Có đúng không? {#sec:fug-test}

Đừng tin không một lời phỏng đoán có $k_{ij} = 0$. Năm 1940, ba nhà hoá học ở Moskva nhốt một hỗn hợp khí như thế vào một bình thép và đọc áp suất ở bốn nhiệt độ [@kazarnovskiy1940]. Hỗn hợp của họ có 17,4 % ammonia, gần giống của ta. @fig:fug-test so sánh hai bên.

::: figure fig:fug-test {fig=p3-08-test-the-mixture width=1}
$pV_\mathrm{m}/(RT)$ của một hỗn hợp có 17,4 % ammonia, 20,7 % nitơ và 62,0 % hydrogen ở 300 °C. Các điểm là đo được [@kazarnovskiy1940], còn đường cong được tính với mọi $k_{ij} = 0$.
:::

Ở 100 bar, phương trình cho số thấp hơn 0,6 phần trăm, ở 280 bar là 1,5 phần trăm, và trên 1100 bar là 5,5 phần trăm. Các tác giả ghi sai số của chính họ là đến một phần trăm. Vậy đến 300 bar, lời phỏng đoán đơn giản đủ tốt cho một bản thiết kế đầu tiên, và trên mức đó thì không. Có một điều bạn nên biết: các tác giả không cân chất khí. Họ lấy lượng khí từ số đọc đầu tiên của mình và một phương trình trạng thái khác. Một sai số ở đó sẽ dời tất cả các điểm đi cùng nhau.

@fig:fug-steps có con đường bạn đi cho bất cứ chất khí nào trong bất cứ hỗn hợp nào.

::: figure fig:fug-steps {fig=p3-08-steps-of-a-calculation width=1}
Từ nhiệt độ, áp suất và các phần mol đến $\phi$. Ở áp suất thấp, đường bên trái là đủ, còn cao hơn thì đi đường bên phải.
:::

::: check chk:fug-crowd
1. @fig:fug-check-crowd có hai chiếc hộp chứa cùng số phân tử. Nếu chỉ có các cặp sẫm màu hút nhau, thì trong hộp nào $\phi$ của chất khí sẫm màu gần 1 hơn?
2. Trong một hỗn hợp bốn chất khí có bao nhiêu loại cặp khác nhau?
3. Có người dùng $\phi = 0{,}971$ của ammonia tinh khiết cho hỗn hợp ở 100 bar. Hoạt áp sai bao nhiêu phần trăm?
4. Một chút xíu chất khí 1 ở trong rất nhiều chất khí 2, và hai chất hoàn toàn không tác dụng lên nhau, đến cả kích thước cũng không: $B_{12} = 0$. Chất khí 2 có $B_{22}$ dương. $\phi_1$ có bằng 1 không? Hãy nhìn @eq:fug-phi-mix.
:::

::: figure fig:fug-check-crowd {fig=p3-08-check-in-a-crowd width=0.9}
Cho @chk:fug-crowd. Hai hỗn hợp ở cùng nhiệt độ và cùng mật độ.
:::

Thế là bạn có thứ mà các chương cuối của tập này cần đến: với mỗi chất khí trong một hỗn hợp thật, một áp suất mà bạn được phép đặt vào trong logarit. Chương 13 sẽ mang nó đến lò.
