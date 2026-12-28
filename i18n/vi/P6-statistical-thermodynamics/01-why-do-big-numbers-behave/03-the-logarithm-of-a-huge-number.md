---
title: Logarit của một con số khổng lồ
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/03-the-logarithm-of-a-huge-number.md
source_hash: 9af227bb
translator: agent:vi-2026-12
reviewed_by: ""
---

Với một nghìn mảnh giấy, $W$ có 300 chữ số. Với một xentimét khối khí, các chữ số của $W$ viết ra thì nhiều sách hơn tất cả sách hiện có. Ta không viết nổi $W$, mà cũng chẳng ai cần. Ta viết logarit của nó.

Logarit làm cho một số lớn thành ngắn. Ở đây nó còn làm được hơn thế. Lấy hai mẫu không biết gì về nhau, một mẫu có 6 cách và một mẫu có 10 cách. Mỗi cách của mẫu thứ nhất đi được với mỗi cách của mẫu thứ hai, nên cả hai có $6\times10 = 60$ cách. Số cách thì nhân với nhau. Nhưng logarit của số cách thì cộng: $1{,}79 + 2{,}30 = 4{,}09$, và đó là $\ln 60$.

::: figure fig:thr-multiply-and-add {fig=p6-01-multiply-and-add width=1}
Hai mẫu không biết gì về nhau. Mỗi cách trong 6 cách của mẫu thứ nhất đi với mỗi cách trong 10 cách của mẫu thứ hai. Số cách nhân với nhau, logarit cộng với nhau.
:::

Bạn đã biết những đại lượng cộng được. Hai chai gộp lại có thể tích gấp đôi, khối lượng gấp đôi và entropy gấp đôi một chai. Vậy $W$ không thể là entropy, còn $\ln W$ thì có thể. Phương trình $S = k\ln W$ của P2 (@eq:why-boltzmann) đứng trên @fig:thr-multiply-and-add. Chữ $k$ chỉ đổi một số thuần tuý ra J/K.

## Giai thừa không cần máy {#sec:thr-factorials}

@eq:thr-ways đầy những giai thừa. Với số lớn, F1 đã tìm ra một dạng ngắn cho logarit của chúng, từ diện tích dưới đường cong $\ln x$ (@der:cha-stirling). Ở đây ta chỉ ghi lại.

::: law law:thr-stirling (Công thức Stirling) {lean="none: nhắc lại từ F1, các giới hạn chính xác có ở đó"}
Với $N$ lớn
$$ \ln N! \approx N\ln N - N. $$ {#eq:thr-stirling}
Thêm một số hạng nữa, $\tfrac12\ln(2\pi N)$, thì công thức tốt cả với những số nhỏ.
:::

::: example ex:thr-ln-factorial (Logarit của 100!)
Với $N = \qty{100}{}$,
$$ N\ln N - N = \qty{360.52}{}. $$
Giá trị đúng là 363,74, nên công thức ngắn cho kết quả thấp hơn 0,9 %. Số hạng thứ ba là
$$ \tfrac12\ln(2\pi N) = \qty{3.22}{}, $$
và thêm nó vào thì tổng là 363,74.

*Nhìn lại.* Phần thiếu 3,22 nằm trong logarit, nên bản thân $100!$ sai đi 25 lần. Điều đó không làm ta bận tâm. Ta không bao giờ cần $100!$. Ta cần $\ln W$ cho $10^{22}$ vật. Ở đó số hạng thứ ba vào khoảng 26, còn số hạng thứ nhất vào khoảng $5\times10^{23}$.
:::

## Chỉ các tỉ lệ là đáng kể {#sec:thr-only-shares}

Bây giờ đặt công thức Stirling vào số cách. Gọi tỉ lệ các vật ở trạng thái $i$ là $p_i = n_i/N$. Các tỉ lệ cộng lại bằng 1.

::: derivation der:thr-shares (Từ tỉ lệ ra số cách) {lean="none: giới hạn khi N lớn, ở đây kiểm tra bằng các con số"}
1. Lấy logarit của @eq:thr-ways:
$$ \ln W = \ln N! - \ln n_1! - \ln n_2! - \cdots $$
2. Đặt @eq:thr-stirling vào từng số hạng. Phần $-N$ và phần $+n_1 + n_2 + \cdots$ triệt tiêu nhau, vì tất cả các vật cộng lại là $N$:
$$ \ln W \approx N\ln N - n_1\ln n_1 - n_2\ln n_2 - \cdots $$
3. Viết $N\ln N$ thành $n_1\ln N + n_2\ln N + \cdots$ rồi ghép vào các số hạng kia:
$$ \ln W \approx -n_1\ln\frac{n_1}{N} - n_2\ln\frac{n_2}{N} - \cdots $$
4. Với $n_i = Np_i$, đó là
$$ \ln W \approx -N\sum_i p_i\ln p_i. $$ {#eq:thr-shares}
:::

Trước tổng có dấu trừ, nhưng kết quả không bao giờ âm. Một tỉ lệ lớn nhất là 1, nên logarit của nó bằng không hoặc âm. Khi mọi vật ở cùng một trạng thái, tỉ lệ của trạng thái ấy là 1, các tỉ lệ khác là 0, và $\ln W = 0$. Thế là đúng: chỉ có một cách.

::: figure fig:thr-shares-to-ways {fig=p6-01-shares-to-ways width=1}
Các vật chia theo tỉ lệ 40, 30, 20 và 10 %. Công thức tính từ tỉ lệ, đặt cạnh phép đếm đầy đủ, với bốn cỡ đám đông.
:::

::: example ex:thr-four-shares (Bốn mươi, ba mươi, hai mươi, mười)
Với các tỉ lệ 0,4; 0,3; 0,2 và 0,1, tổng theo các tỉ lệ là
$$ -(\qty{0.4}{}\ln\qty{0.4}{} + \qty{0.3}{}\ln\qty{0.3}{} + \qty{0.2}{}\ln\qty{0.2}{} + \qty{0.1}{}\ln\qty{0.1}{}) = \qty{1.280}{}. $$
Vậy $\ln W$ vào khoảng 1,280 cho mỗi vật. Với mười vật thì được 12,80. Giá trị thật là $\ln 12\,600 = 9{,}44$, sai khá nhiều. Với một trăm vật thì là 128,0 so với 121,3. Với một triệu vật thì là 1 279 854 so với 1 279 834, và không dụng cụ nào phân biệt được hai số ấy.
:::

@fig:thr-shares-to-ways có cả bốn cỡ. Có hai điều đáng để ý. Đám đông càng lớn thì công thức càng tốt. Và cuối cùng, từ $W$ chỉ còn lại *một con số cho mỗi vật*, con số ấy chỉ phụ thuộc vào các tỉ lệ. Hai lít khí có $\ln W$ gấp đôi một lít, vì các tỉ lệ như nhau. Ở P3, bạn gọi một đại lượng như thế là đại lượng quảng tính, và bạn phải tin điều đó. Bây giờ bạn đếm được nó.

::: figure fig:thr-peak-in-logarithm {fig=p6-01-peak-in-logarithm width=1}
Logarit của số cách với $N$ mảnh giấy, chia cho $N$, theo tỉ lệ chấm. Các đường cong cho 10, 100 và 1000 mảnh đi lên đến cùng một giới hạn, là đường nét đứt.
:::

Trong @fig:thr-peak-in-logarithm, cây kim của @fig:thr-two-bets đã thành một ngọn đồi tròn. Cả ba đám đông có ngọn đồi gần như nhau. Nhưng đây là logarit cho *một* mảnh giấy. Muốn có cả đám đông, bạn nhân chiều cao với $N$ rồi lấy hàm mũ. Một chênh lệch nhỏ về chiều cao trên hình này trở thành một thừa số $10^{20}$ trên mặt bàn.

## Chuyển một vật {#sec:thr-move-one}

$W$ thay đổi thế nào khi một vật đi từ trạng thái này sang trạng thái khác? Bạn sẽ cần câu trả lời ngay trang đầu của Chương 2, nên ta tìm nó luôn bây giờ. Việc này không cần đến Stirling.

Cho một trạng thái có $n_1$ vật và một trạng thái khác có $n_2$ vật. Một vật rời trạng thái thứ nhất và sang trạng thái thứ hai. Trước khi chuyển, mẫu số của @eq:thr-ways có $n_1!\,n_2!$. Sau khi chuyển, nó có $(n_1-1)!\,(n_2+1)!$. Chia hai bên cho nhau, và gần như mọi thứ rút gọn hết:
$$ \frac{W_\text{sau}}{W_\text{trước}} = \frac{n_1}{n_2 + 1}. $$ {#eq:thr-one-move}

::: figure fig:thr-one-move {fig=p6-01-one-move width=1}
Một vật chuyển từ trạng thái có 40 vật sang trạng thái có 10 vật. Số cách tăng theo thừa số 40/11. Khi mỗi trạng thái có 25 vật, chuyển thêm thì số cách giảm.
:::

::: example ex:thr-one-move (Từ bốn mươi sang mười)
Một trăm vật chia thành 40, 30, 20 và 10. Một vật chuyển từ trạng thái đầu sang trạng thái cuối. Thừa số là $40/11 = \qty{3.64}{}$. Mới chuyển có một vật mà số cách đã hơn gấp ba. Lần chuyển tiếp theo cho $39/12 = \qty{3.25}{}$. Khi cả hai trạng thái có 25 vật, lần chuyển tiếp theo cho $25/26 = \qty{0.96}{}$, và không còn leo lên được nữa.
:::

Vậy chừng nào trạng thái này còn đầy hơn trạng thái kia, chuyển một vật sang chỗ vơi hơn thì có nhiều cách hơn (@fig:thr-one-move). Không ai cần biết điều đó. Các vật di chuyển ngẫu nhiên, và từ một trạng thái đầy có nhiều lối ra hơn từ một trạng thái vơi.

## Số hạng lớn nhất là đủ {#sec:thr-largest-term}

Số cách của mọi phân bố cộng lại là $2^N$ với $N$ mảnh giấy. Cách chia đều chỉ có một phần trong đó, và phần ấy nhỏ dần: 25 % với 10 mảnh, 8 % với 100 mảnh, 2,5 % với 1000 mảnh. Vậy chỉ làm việc với cách chia đều thì có vẻ sai.

Trong logarit thì lại đúng. Hãy so hai con số, cả hai đều chính xác. Cách chia đều có nhiều nhất là tất cả các cách, $2^N$. Và nó có ít nhất một phần trong $N+1$ phần của chúng, vì có $N+1$ cách chia và không cách chia nào nhiều hơn nó. Lấy logarit cả hai:
$$ N\ln2 - \ln(N+1) \;\le\; \ln W_\text{max} \;\le\; N\ln2. $$ {#eq:thr-largest}

::: example ex:thr-one-term-is-enough (Mất bao nhiêu?)
Với 10 mảnh giấy, $\ln W_\text{max} = \ln252 = \qty{5.53}{}$, và $10\ln2 = \qty{6.93}{}$. Số hạng lớn nhất giữ 80 % của logarit. Với 100 mảnh thì là 96,3 %, với 1000 mảnh 99,5 %, và với 10 000 mảnh 99,93 %.

Với $10^{22}$ phân tử, phần mất nhiều nhất là $\ln(10^{22}) = \qty{50.7}{}$, còn $\ln W$ là $7\times10^{21}$. Hai mươi chữ số đầu không thay đổi.
:::

::: figure fig:thr-largest-term {fig=p6-01-largest-term-takes-all width=1}
Riêng số hạng lớn nhất đã giữ bao nhiêu phần của $N\ln2$. Các chấm: phép đếm. Vùng tô: chỗ mà @eq:thr-largest cho phép.
:::

Đó là lí do của lối đi tắt hay dùng nhất trong tập này. Ta tìm phân bố có nhiều cách nhất, rồi lấy $\ln W$ của nó thay cho cả mẫu. @fig:thr-largest-term cho thấy lối đi tắt ấy tốt lên nhanh thế nào.

::: pitfall pit:thr-share-or-log (Gần như tất cả của cái gì?)
Có hai câu trông giống nhau, mà chỉ một câu đúng. "Phân bố lớn nhất có gần như tất cả *số cách*": sai, nó có 2,5 % với 1000 mảnh giấy, và phần ấy đi về không. "Phân bố lớn nhất có gần như tất cả *logarit*": đúng. Các cách nằm trong một dải hẹp quanh chỗ giữa. Phân bố nào trong dải cũng có các tỉ lệ gần như nhau, và gộp tất cả chúng lại cũng không làm logarit thay đổi.
:::

::: check chk:thr-add-or-multiply
Hai chiếc hộp đóng kín đứng cạnh nhau trong @fig:thr-check-add. Hộp thứ nhất có $\mathrm{e}^{20}$ cách, hộp thứ hai có $\mathrm{e}^{30}$ cách. Cả cặp có bao nhiêu cách, và entropy của cặp là bao nhiêu, tính theo $k$? Hai con số ấy thay đổi thế nào khi bạn đặt cạnh chúng một hộp thứ ba chỉ có một cách?
:::

::: figure fig:thr-check-add {fig=p6-01-check-add-or-multiply width=1}
Hai chiếc hộp đóng kín, và một hộp thứ ba chỉ có một cách. Ở đây cái gì nhân, cái gì cộng?
:::
