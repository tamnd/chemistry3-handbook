---
title: Lời giải
source: content/M1-polymer-chemistry/05-the-flory-distribution/solutions.md
source_hash: 4e69ebfd
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flr-cut-at-each-nine
1. Các độ dài là 13, 10, 9 và 5. Trung bình là $37/4 = 9{,}25$ đơn vị. Còn thừa ba chữ số.
2. Hai trong mười chữ số, chẳng hạn 8 và 9. Khi ấy khả năng có một liên kết nối là 0,8.
3. Không. Các chữ số không nhớ những chữ số đứng trước chúng.
4. Không ai cả. Một mạch có thể có bất kì độ dài nào, và chỉ trung bình của nhiều mạch mới kiểm tra được.
:::

::: answer chk:flr-the-chance-of-x
1. A, với $p = 0{,}9$: mỗi phần bằng 0,9 lần phần đứng trước. Ở B, bước đầu tiên là hệ số 0,5 và bước tiếp theo là 0,67. Ở C các phần không giảm.
2. Khi $p = 0{,}5$, vì khi ấy $1 - p = 0{,}5$.
3. $0{,}99^{100} = 0{,}366$.
4. Giữa hai độ dài có 23 bước, vậy $p^{23} = 0{,}1$ và $p = 0{,}905$.
:::

::: answer chk:flr-the-same-in-grams
1. Các đỉnh ở gần 20, 40 và 100 đơn vị. Vậy các độ chuyển hoá là 95; 97,5 và 99 phần trăm.
2. Tỉ số của hai phần là $(1-p)x$, và nó bằng 1 ở $x = X_\mathrm{n}$.
3. $1 - 0{,}98^{10} = 0{,}183$, vậy là 18 phần trăm số mạch.
4. Khi ấy một nửa số *phân tử* là đơn vị đơn lẻ. Nhưng chúng chỉ giữ một phần tư khối lượng, vậy còn lại một phần tư monomer.
:::

::: answer chk:flr-two-averages-one-number
1. D. Đ của nó là 1,96, và trung bình 25 ứng với $p = 0{,}96$. E quá hẹp, với 1,04, và F quá rộng, với 3,2.
2. 200 và 399 đơn vị, và Đ là 1,995.
3. Bảy, vì có bảy cách để số mũ của hai cạnh cộng lại thành 6.
4. Trung bình số. Mỗi mạch được tính một lần.
:::

::: answer chk:flr-when-chance-is-not-alone
1. L là đám đông Flory. K hẹp hơn, và M là một hỗn hợp. K có thể đến từ những mạch đều bắt đầu cùng một lúc.
2. Nói chung là không. Đ là một tỉ số, và nhiều đường cong có chung nó.
3. Trung bình số ở nguyên, vì không phân tử nào đến hay đi. Trung bình khối tăng cho đến khi Đ gần bằng 2.
4. Khoảng 20 000 g/mol, một nửa của đỉnh.
:::

::: answer chk:flr-one-probability
1. Hẹp hơn. Các mạch dài sẽ phải chờ, và các mạch ngắn sẽ đuổi kịp.
2. Đầu của một mạch mềm dẻo có thể chuyển động mà không cần phần còn lại của mạch. Vậy khoảng không nhỏ của nó như nhau với mọi độ dài.
:::

## Những bước đầu tiên

::: solution exr:flr-shares-at-90
| Đơn vị | Phần của các mạch | Phần của khối lượng |
| --- | --- | --- |
| 1 | 0,100 | 0,010 |
| 5 | 0,066 | 0,033 |
| 10 | 0,039 | 0,039 |
| 20 | 0,014 | 0,027 |
| 40 | 0,0016 | 0,0066 |

Chúng bằng nhau ở 10 đơn vị, tức trung bình số, vì ở đó thừa số $(1-p)x$ là 1. Dài hơn 40 đơn vị là $0{,}9^{40} = 0{,}015$ của các mạch.
:::

::: solution exr:flr-find-p
Phần ấy giảm từ 0,04 ở một đơn vị xuống 0,004 ở khoảng 57 đơn vị, vậy một hệ số mười chiếm 56 đơn vị. Khi ấy $\log_{10}p = -1/56$ và $p = 0{,}96$ (@fig:flr-answer-find-p). Thử lại: $1 - p = 0{,}04$ là phần ở $x = 1$. Các trung bình là 25 và 49 đơn vị.

::: figure fig:flr-answer-find-p {fig=m1-05-answer-find-p width=1}
Đường thẳng của đề bài với bước của một hệ số mười. Kết quả tính.
:::
:::

::: solution exr:flr-monomer-left
$1 - p = 1/150$, vậy khoảng 7 trong 1000 phân tử là đơn vị đơn lẻ. Tính theo khối lượng thì là $(1/150)^2 = 4{,}4\times10^{-5}$, và đó là 44 mg trong 1 kg. Con số thứ hai cho biết có thể rửa được bao nhiêu ra khỏi một vật đã làm xong. Con số thứ nhất nghe thì lớn mà không nói gì về số gam.
:::

::: solution exr:flr-which-is-which
Hai đường cong bắt đầu ở đỉnh của chúng thì đếm các mạch. Trong hai đường ấy, đường bắt đầu cao hơn và giảm nhanh hơn là $p = 0{,}95$. Đó là a, và c là đường kia, của 0,98. Hai ngọn đồi thì cân các mạch. Ngọn đồi có đỉnh gần 20 đơn vị là b, của $p = 0{,}95$. Ngọn đồi thấp có đỉnh gần 50 đơn vị là d, của 0,98.

Trong hình bạn vẽ, phần lớn các thanh phải ngắn hơn trung bình, và một hai thanh dài hơn nhiều. Thanh dài nhất giữ nhiều khối lượng nhất.
:::

## Mỗi bài hai ý

::: solution exr:flr-two-shares
$1 - p = 1/40$, và bình phương của nó là $1/1600$. Vậy cả hai con số đều nói $p = 0{,}975$. Các trung bình là 40 và 79 đơn vị, và Đ là 1,975.

Một phần 400 khối lượng thì nhiều gấp bốn lần mức của định luật. Khi ấy phải có một nguồn đơn vị đơn lẻ khác, chẳng hạn monomer chưa hề tham gia, hoặc một mạch mất dần các đơn vị ở đầu của nó.
:::

::: solution exr:flr-washed-crowd
Các mạch có hơn 4 đơn vị ở lại: $0{,}9^4 = 0{,}656$ của tất cả các mạch. Chúng giữ $0{,}9^4(1 + 4\times0{,}1) = 0{,}919$ của khối lượng.

*Trung bình.* Lấy một mạch đã đi qua đơn vị thứ tư của nó. Từ đó trở đi các chữ số bắt đầu lại từ đầu, và phần còn lại có trung bình 10 đơn vị. Vậy trung bình là $4 + 10 = 14$.

$\text{Đ} = 20{,}4/14 = 1{,}46$. Phần còn lại giảm theo hệ số 0,9 từ đơn vị này sang đơn vị sau, đúng như định luật muốn. Nhưng nó bắt đầu ở năm đơn vị chứ không phải ở một. Vậy đó không phải là một đám đông Flory, và không $p$ nào cho cả 14 lẫn 1,46.
:::

::: solution exr:flr-mix-of-two
Mỗi mẫu một gam thì có $1/50$ và $1/200$ mạch, tính bằng cùng một đơn vị đếm. Vậy $X_\mathrm{n} = 2/(1/50 + 1/200) = 80$. Trung bình khối là trung bình của 99 và 399, tức 249. Khi ấy $\text{Đ} = 3{,}11$.

Người bạn thấy một ngọn đồi, vì mỗi ngọn đồi tự nó đã rộng, và hệ số 4 không đủ để tách chúng ra. Chỉ còn lại một cái vai ở phía bên phải. Nhưng Đ lớn hơn 2 nhiều. Vậy đó không phải là một đám đông Flory. Con số ấy không nói rằng có hai đám đông.
:::

::: solution exr:flr-protein-beside-nylon
Protein có cả hai trung bình bằng 124, Đ = 1, và mọi mạch của nó có 124 đơn vị. Nylon có $p = 1 - 1/124 = 0{,}992$, trung bình khối 247 và Đ = 1,99. Phần có đúng 124 đơn vị là $0{,}992^{123}\times0{,}0081 = 0{,}003$, ba mạch trong một nghìn. Protein hợp với những tinh thể như thế hơn. Tế bào đọc độ dài và thứ tự của các đơn vị từ một bản thiết kế, từng liên kết nối một. Trong cái bình thì không ai đếm.
:::

::: solution exr:flr-sheet-of-a-friend
Độ phân tán là $\sqrt{90} = 9{,}5$, và 71 kém 100 là 29. Đó là ba lần độ phân tán, và ngẫu nhiên làm được như thế ở khoảng một trang trong một nghìn trang. Có lẽ là sơ ý thì đúng hơn. Có thể cô đã bỏ sót các số 9, chẳng hạn ở cuối hàng, hoặc nhìn vài số 9 thành số 4. Hãy đếm lại các số 9 của trang ấy trước khi nghi ngờ định luật.
:::

::: solution exr:flr-two-halves
Trung bình số là $2m$. Đơn vị được đánh dấu nằm trong một nửa mà độ dài trung bình là trung bình khối của một nửa, $2m - 1$. Nửa kia được nối vào mà không nhìn, nên nó có trung bình $m$. Cộng lại là $3m - 1$, và $\text{Đ} = (3m - 1)/2m$, bằng 1,5 khi $m$ lớn.
:::

## Những con đường dài hơn

::: hint exr:flr-staircase
Có bao nhiêu cách viết $x - 1$ thành tổng của ba số, mỗi số từ 0 trở lên? Trước hết hãy thử $x = 1$, 2 và 3, và tìm 1, 3 và 6.
:::

::: solution exr:flr-staircase
Một hộp có thể tích $p^{i+j+k}$, với $i$, $j$ và $k$ từ 0 trở lên. Tổng $i + j + k = x - 1$ có thể được tạo ra bằng $x(x+1)/2$ cách: với $k = 0$ có $x$ cách, với $k = 1$ có $x - 1$ cách, và cứ thế xuống đến 1. Khối lập phương có thể tích $1/(1-p)^3$.

Vì $x(x+1) - x = x^2$ nên
$$ \sum_x x^2p^{x-1} = \frac{2}{(1-p)^3} - \frac{1}{(1-p)^2} = \frac{1+p}{(1-p)^3}. $$
Với $p = 0{,}9$ đó là $1{,}9/0{,}001 = 1900$. Trung bình khối là tổng của $x\,w_x$, vậy hãy nhân với $(1-p)^2$: đó là @eq:flr-mass-average.
:::

::: hint exr:flr-top-by-slope
Viết $p^{x-1}$ thành $\mathrm{e}^{(x-1)\ln p}$ và cho độ dốc bằng không. Với mạch dài hãy dùng $-\ln p \approx (1-p) + (1-p)^2/2$.
:::

::: solution exr:flr-top-by-slope
Logarit của $x\,p^{x-1}$ là $\ln x + (x-1)\ln p$. Độ dốc của nó là $1/x + \ln p$, và nó bằng không ở $x = -1/\ln p$. Các giá trị là 9,49; 49,50 và 199,50, nằm giữa hai láng giềng bằng nhau của ví dụ.

Với $u = 1 - p$ nhỏ ta có $-\ln p \approx u + u^2/2$. Vậy $-1/\ln p \approx (1/u)(1 - u/2) = X_\mathrm{n} - \frac12$.

Trên trục logarit, chiều cao là $x\,w_x$, với $2\ln x$ ở chỗ của $\ln x$. Độ dốc $2/x + \ln p$ bằng không ở $-2/\ln p$.
:::

::: hint exr:flr-above-a-thousand
Khối lượng một gam chia cho khối lượng mol trung bình của một mạch thì cho lượng mạch. Rồi @eq:flr-longer cho phần các mạch dài hơn.
:::

::: solution exr:flr-above-a-thousand
Trung bình là 100 đơn vị, tức 11 316 g/mol. Vậy một gam có $6{,}022\times10^{23}/11\,316 = 5{,}3\times10^{19}$ mạch. Dài hơn 1000 đơn vị là $0{,}99^{1000} = 4{,}3\times10^{-5}$ trong số đó, và đó là $2{,}3\times10^{15}$ mạch. Phần khối lượng của chúng là $4{,}3\times10^{-5}\times(1 + 10) = 4{,}7\times10^{-4}$, tức 0,5 mg. Một mạch dài gấp mười trung bình thì hiếm, thế mà trong một gam vẫn có nhiều mạch như thế hơn số người trên một trăm nghìn Trái Đất.

*Thử.* Với $x = 1$, công thức nói $p(2 - p) = 1 - (1-p)^2$. Đó là một trừ đi phần của các đơn vị đơn lẻ.
:::

::: hint exr:flr-two-bottles
Khối lượng bằng nhau nghĩa là số đơn vị bằng nhau. Vậy số mạch của một mẫu là số đơn vị của nó chia cho độ dài trung bình của nó.
:::

::: solution exr:flr-two-bottles
Lúc đầu $X_\mathrm{n} = 2/(1/80 + 1/120) = 96$. Trung bình khối là trung bình của 159 và 239, tức 199, và Đ là 2,07. Sự trao đổi không làm đổi số đơn vị, cũng không làm đổi số mạch. Vậy trung bình số ở nguyên 96. Trung bình khối đi về $2\times96 - 1 = 191$. Câu đúng hơn là: "Trung bình số không đổi, và trung bình khối giảm một chút, cho đến khi hỗn hợp là một đám đông Flory." Nếu các mạch ngắn đi nhiều thì có một thứ khác đã cắt chúng, chẳng hạn nước.
:::

::: hint exr:flr-half-above-hundred
Nhiều khối lượng nhất nằm gần trung bình số. Hãy thử trung bình 50 đơn vị, rồi một trung bình lớn hơn.
:::

::: solution exr:flr-half-above-hundred
Thử dần: $p = 0{,}98$ cho 0,40, và $p = 0{,}99$ cho 0,73. Với 0,985 ta có 0,55, với 0,983 là 0,49, và với 0,9834 là 0,50. Các trung bình là 60 và 120 đơn vị. Trung bình số là chuyện của tất cả các phân tử, và nhiều mạch ngắn kéo nó xuống. Chúng thì chẳng nặng bao nhiêu.
:::

::: hint exr:flr-how-many-digits
Trung bình của $n$ mạch phân tán khoảng bằng trung bình chia cho $\sqrt n$. Một mạch cần mười chữ số.
:::

::: solution exr:flr-how-many-digits
Độ phân tán của một trung bình lấy từ $n$ mạch là khoảng $1/\sqrt n$ của chính nó. Để được 0,05 cần $n = 400$ mạch, và nếu dùng độ phân tán chính xác của các độ dài thì là 360. Đó là khoảng 4000 chữ số, bốn trang như trang của bài thực hành. Làm bằng tay thì mất nửa giờ. Để được 0,5 phần trăm thì cần gấp một trăm lần, 40 000 mạch và 400 000 chữ số. Một miligam loại nylon này có $5\times10^{16}$ mạch. Trung bình của nó phân tán 4 phần tỉ.
:::
