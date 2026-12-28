---
title: Công mỗi lần một khác
source: content/P6-statistical-thermodynamics/12-ups-and-downs/04-work-that-differs.md
source_hash: 72b1c363
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chuỗi đứng yên thì chao. Điều gì xảy ra khi ta *làm* một việc gì đó với một vật đang chao, và làm thật nhanh? Khi ấy mỗi lần thử bắt đầu ở một khoảnh khắc khác của sự thăng giáng, và mỗi lần thử tốn một lượng công khác. Hãy lấy vật nhỏ nhất cho thấy được điều này.

## Nâng cái ghế ở trên {#sec:ups-lift}

Một phân tử có hai trạng thái, 0 và 1 $kT$. Nó đứng trong một cái kho cho đến khi đã yên. Rồi bạn nâng mức trên từ 1 lên 2 $kT$, nhanh đến nỗi phân tử không kịp nhảy.

Việc ấy tốn bao nhiêu? Nếu phân tử ngồi ở dưới thì không tốn gì. Bạn đã nâng một cái ghế trống. Nếu nó ngồi ở trên, bạn nâng cả nó, và bạn trả 1 $kT$. Vậy chỉ có hai giá trị của công, 0 và 1 $kT$.

::: figure fig:ups-lift {fig=p6-12-lift-two-states width=1}
Mức trên được nâng từ 1 lên 2 $kT$ trong một cú. Trong 1000 phân tử, 731 phân tử ngồi ở dưới và không tốn gì. 269 phân tử kia được nâng lên cùng cái ghế, và mỗi phân tử tốn 1 $kT$.
:::

Bây giờ hãy hỏi về năng lượng tự do. $A = -kT\ln q$, trước và sau:
$$ \Delta A = -kT\ln\frac{1 + \mathrm{e}^{-2}}{1 + \mathrm{e}^{-1}} = -kT\ln\frac{\qty{1.1353}{}}{\qty{1.3679}{}} = \qty{0.186}{}\,kT. $$
Ở đây $\Delta A$ là sự thay đổi giữa hai mẫu *đã yên*. Định luật thứ hai đòi ít nhất ngần ấy công.

::: example ex:ups-lift-two-states (Ba con số của một lần nâng)
Công trung bình là
$$ \langle w\rangle = \qty{0.7311}{}\times0 + \qty{0.2689}{}\times1 = \qty{0.269}{}\,kT. $$
Nó lớn hơn $\Delta A = 0{,}186\,kT$. Phần còn lại, 0,083 $kT$, là hao phí. Nó đi vào kho thành nhiệt khi các phân tử yên trở lại.

Bây giờ hãy lấy trung bình của một thứ lạ lùng. Cho mỗi lần thử thừa số $\mathrm{e}^{-w/(kT)}$, rồi lấy trung bình của các thừa số.

| Phân tử ngồi | Tỉ lệ | Công | Thừa số $\mathrm{e}^{-w/(kT)}$ | Tỉ lệ nhân thừa số |
| ------------- | ----: | ----: | ----: | ----: |
| ở dưới | 0,7311 | 0 | 1 | 0,7311 |
| ở trên | 0,2689 | 1 $kT$ | 0,3679 | 0,0989 |
| gộp lại | 1 | | | 0,8300 |

Và $-\ln0{,}8300 = 0{,}186$. Đó là $\Delta A$, đúng đến từng chữ số.

*Nhìn lại.* Chúng ta đã nâng theo cách tệ nhất, trong một cú. Không lần thử nào tốn đúng $\Delta A$. Thế mà năng lượng tự do của cách làm chậm vẫn nằm trong các kết quả. Chỉ cần lấy đúng loại trung bình.
:::

::: example ex:ups-lucky-pulls (Phần lớn các lần thử đều quá rẻ)
Trong lần nâng này, 731 trong 1000 phân tử không tốn gì. Không tốn gì thì ít hơn $\Delta A = 0{,}186\,kT$. Vậy 73 % số lần thử nằm *dưới* mức công ít nhất của định luật thứ hai. 27 % còn lại trả thay cho tất cả.
:::

::: figure fig:ups-bars {fig=p6-12-work-as-bars width=1}
Trái: hai giá trị của công khi nâng trong một cú và tỉ lệ của chúng, cùng với công trung bình và $\Delta A$. Phải: cũng các tỉ lệ ấy nhân với thừa số của công. Phần rỗng của cột là phần mà thừa số lấy đi.
:::

## Vì sao trung bình của các thừa số lại đúng {#sec:ups-why-right}

Có phải chỉ là may với các con số 1 và 2 không? Không. Hãy lấy những mức bất kì và nâng chúng theo cách bất kì, trong một cú.

::: derivation der:ups-sudden (Nâng trong một cú) {lean="none: một dòng đại số; tổng của các thừa số cũ bị triệt tiêu"}
1. Phân tử ngồi ở trạng thái $i$ với tỉ lệ $\mathrm{e}^{-\varepsilon_i/(kT)}/q$. Trạng thái ấy đi từ $\varepsilon_i$ đến $\varepsilon_i'$. Công là $w = \varepsilon_i' - \varepsilon_i$.
2. Nhân tỉ lệ với thừa số của công. Năng lượng cũ biến mất:
$$ \frac{\mathrm{e}^{-\varepsilon_i/(kT)}}{q}\;\mathrm{e}^{-(\varepsilon_i' - \varepsilon_i)/(kT)} = \frac{\mathrm{e}^{-\varepsilon_i'/(kT)}}{q}. $$
3. Cộng lại trên mọi trạng thái. Bây giờ phía trên vạch phân số là cái tổng *mới*:
$$ \bigl\langle\mathrm{e}^{-w/(kT)}\bigr\rangle = \frac{q'}{q} = \mathrm{e}^{-\Delta A/(kT)}. $$
:::

Thừa số của công biến các tỉ lệ cũ thành các tỉ lệ mới. Tất cả bí quyết chỉ có thế. Năm 1997, Christopher Jarzynski chỉ ra rằng điều này đúng với *mọi* tốc độ: trong một cú, từng bước có nghỉ ở giữa, hoặc kéo lê một mạch dài qua nước [@jarzynski1997]. Chúng ta đã chứng minh trường hợp thứ nhất. @exr:ups-two-strokes làm trường hợp thứ hai.

::: law law:ups-jarzynski (Đẳng thức Jarzynski) {lean="none: ở đây chứng minh cho việc nâng trong một cú và cho các bước có nghỉ; trường hợp chung thì trích dẫn"}
Một mẫu đã yên trong một cái kho có nhiệt độ $T$. Rồi có người biến đổi nó từ A sang B, lần nào cũng theo cùng một kế hoạch, và đo công $w$. Với trung bình trên thật nhiều lần thử,
$$ \bigl\langle\mathrm{e}^{-w/(kT)}\bigr\rangle = \mathrm{e}^{-\Delta A/(kT)}. $$ {#eq:ups-jarzynski}
$\Delta A$ thuộc về A và B khi đã yên. Lúc kết thúc, mẫu không cần phải yên.
:::

Đó là **đẳng thức Jarzynski**. Điều kiện duy nhất của nó nằm ở câu đầu. Mỗi lần thử phải bắt đầu với một mẫu *đã yên*, có các tỉ lệ của Boltzmann. Cứ cho các phân tử bắt đầu với số lượng bằng nhau ở hai mức mà xem. Khi ấy trung bình của các thừa số là 0,684, và nó cho 0,38 $kT$, một con số sai.

## Định luật thứ hai còn lại gì {#sec:ups-second-law}

Thế thì định luật cũ sai chăng? Nó nằm trong định luật mới. Một đường cong giúp ta thấy điều đó. Với mọi số $u$, thừa số $\mathrm{e}^{-u}$ nằm phía trên đường thẳng $1 - u$, hoặc nằm đúng trên nó.

::: law law:ups-second-law-mean (Định luật thứ hai cho trung bình) {lean="none: hàm mũ nằm phía trên tiếp tuyến của nó"}
Cũng trong trường hợp ấy,
$$ \langle w\rangle \ge \Delta A. $$ {#eq:ups-second-law-mean}
:::

::: derivation der:ups-second-law (Từ thừa số đến trung bình) {lean="none: hàm mũ nằm phía trên tiếp tuyến của nó"}
1. Viết $u = (w - \Delta A)/(kT)$. Khi ấy @eq:ups-jarzynski nói $\langle\mathrm{e}^{-u}\rangle = 1$.
2. Mỗi thừa số ít nhất là $1 - u$. Vậy trung bình của chúng cũng thế: $1 \ge 1 - \langle u\rangle$.
3. Tức là $\langle u\rangle \ge 0$, và do đó $\langle w\rangle \ge \Delta A$.
:::

Vậy định luật thứ hai nói về *trung bình*, còn một lần thử riêng lẻ có thể rẻ hơn. Rẻ hơn đến đâu? Đẳng thức đặt ra cái giá cho sự may mắn. Giả sử một tỉ lệ $s$ các lần thử tốn ít hơn $\Delta A$ từ $z\,kT$ trở lên. Sau khi chia, mỗi lần thử ấy có ở vế trái một thừa số ít nhất là $\mathrm{e}^{z}$. Gộp lại, chúng đóng góp ít nhất $s\,\mathrm{e}^{z}$, mà cả trung bình chỉ là 1. Vậy
$$ s \le \mathrm{e}^{-z}. $$ {#eq:ups-price-of-luck}
May mắn ba $kT$ thì nhiều nhất là một lần trong 20 lần thử, may mắn mười $kT$ thì nhiều nhất là một lần trong 22 000 lần. Cả một jun là $2\times10^{20}\,kT$. Với một vật mà mắt bạn thấy được, con số ấy có nhiều số không đến nỗi không có tên gọi. Ở đó định luật thứ hai đúng cho từng lần thử một.

::: figure fig:ups-slow-fast {fig=p6-12-slow-and-fast-lift width=1}
Công trung bình của cùng một lần nâng, chia thành 1, 2, 4, 10 hoặc 100 cú bằng nhau, sau mỗi cú có nghỉ. Vạch ngang là $\Delta A$.
:::

Làm sao để hao phí ít hơn? Hãy nâng chậm. Trong @fig:ups-slow-fast, việc nâng chia thành nhiều cú, và sau mỗi cú các phân tử yên trở lại. Một cú hao phí 0,083 $kT$, hai cú hao phí 0,039, mười cú hao phí 0,008. Nâng mà không hao phí gì thì mất vô tận thời gian.

## Quả chuông của công {#sec:ups-bell}

Những vật lớn hơn có nhiều hơn hai giá trị của công. Các cột của công thường làm thành một quả chuông. Khi ấy trung bình của các thừa số tính được một lần cho mãi mãi.

::: law law:ups-bell (Hao phí của một quả chuông) {lean="none: một tích phân với đường cong hình chuông"}
Nếu công có dạng một quả chuông với trung bình $\langle w\rangle$ và độ phân tán $\sigma$ thì
$$ \Delta A = \langle w\rangle - \frac{\sigma^2}{2kT}. $$ {#eq:ups-bell}
:::

::: derivation der:ups-bell (Quả chuông dịch chỗ) {lean="none: đưa về một bình phương đủ"}
1. Đo mọi năng lượng bằng $kT$. Quả chuông là $\mathrm{e}^{-(w - \langle w\rangle)^2/(2\sigma^2)}$, và ta nhân nó với $\mathrm{e}^{-w}$.
2. Gộp hai số mũ lại và đưa về một bình phương đủ:
$$ -\frac{(w - \langle w\rangle)^2}{2\sigma^2} - w = -\frac{(w - \langle w\rangle + \sigma^2)^2}{2\sigma^2} - \langle w\rangle + \frac{\sigma^2}{2}. $$
3. Phần thứ nhất *vẫn là quả chuông ấy*, dịch xuống $\sigma^2$, và diện tích của nó vẫn thế. Phần còn lại là trung bình của các thừa số, $\mathrm{e}^{-\langle w\rangle + \sigma^2/2}$.
:::

::: example ex:ups-waste (Độ phân tán và hao phí)
Một quả chuông của công có độ phân tán 1, 2 hoặc 3 $kT$. Hao phí $\sigma^2/(2kT)$ là
$$ \tfrac12\times1 = \qty{0.5}{}, \qquad \tfrac12\times4 = \qty{2}{}, \qquad \tfrac12\times9 = \qty{4.5}{} $$
tính bằng $kT$.

*Nhìn lại.* Một cái máy có công chao 3 $kT$ thì trung bình *phải* hao phí 4,5 $kT$. Thăng giáng và hao phí đi với nhau, như thăng giáng và nhiệt dung.
:::

Trong bước 2 có một lời cảnh báo. Quả chuông nhân với thừa số nằm thấp hơn trung bình $\sigma^2$. Hao phí chỉ bằng một nửa số đó. Vậy những lần thử quyết định trung bình của các thừa số nằm *dưới* $\Delta A$ xa đúng bằng trung bình nằm trên nó. Với độ phân tán 3 $kT$, chúng nằm dưới trung bình 9 $kT$, tức là ba lần độ phân tán. Chừng 700 lần thử mới gặp một lần như thế.

::: figure fig:ups-rare {fig=p6-12-rare-pulls-count-most width=1}
Quả chuông của công với độ phân tán 3 $kT$, và cũng quả chuông ấy nhân với thừa số. Đường cong thứ hai được vẽ cao bằng đường thứ nhất. Đỉnh của nó nằm bên trái $\Delta A$ xa đúng bằng trung bình nằm bên phải.
:::

::: figure fig:ups-sliders {fig=p6-12-fast-or-slow-sliders width=1 interactive=fast-or-slow-sliders}
Quả chuông của công với độ phân tán 1, 2 và 3 $kT$, còn $\Delta A$ ở nguyên một chỗ. Trong hình động, bạn chọn độ phân tán và số lần thử, rồi xem trung bình của các thừa số cho kết quả gì.
:::

::: figure fig:ups-check-pull {fig=p6-12-check-one-pull width=1}
Một trang sổ ghi. Công của tám lần thử, tính bằng $kT$, và một vạch ở $\Delta A$ = 20 $kT$. Các con số do chúng tôi đặt ra.
:::

::: check chk:ups-one-pull
Một người bạn cho bạn xem trang giấy trong @fig:ups-check-pull và nói: "Lần thử 5 tốn 18,6. Như thế là ít hơn 20, vậy hoặc lần thử 5 sai, hoặc định luật thứ hai sai." *(a)* Bạn trả lời thế nào? *(b)* Một lần thử nằm dưới $\Delta A$ từ 1,4 $kT$ trở lên thì nhiều nhất là một lần trong bao nhiêu lần thử? *(c)* Trung bình của tám lần là 21,6. Nếu nó là 18,6 thì bạn sẽ nói gì?
:::
