---
title: Đếm số cách
source: content/F1-mathematics-for-chemists/11-counting-and-chance/01-count-the-ways.md
source_hash: f63dbc75
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học có một chất mới. Nó chứa carbon, hydrogen và oxygen, và chưa ai biết công thức của nó. Máy đo phổ khối lượng cho một vạch cao ở khối lượng 302. Bên cạnh, ở 303, có một vạch nhỏ, cao bằng 22 phần trăm vạch cao. Nhà hoá học lấy 22 chia cho 1,07 rồi nói: "Khoảng hai mươi nguyên tử carbon trong mỗi phân tử."

Làm sao một cái cân cho phân tử lại *đếm được nguyên tử*?

Nó không đếm được, nhưng ta thì đếm được. Trong số các nguyên tử carbon, có một ít nặng hơn những nguyên tử khác một chút. Chúng có số khối 13 chứ không phải 12, và tỉ lệ của chúng là 1,06 phần trăm [@iaealivechart2026]. Phân tử có một nguyên tử như thế hiện ra ở 303. Phân tử có càng nhiều nguyên tử carbon thì càng có nhiều chỗ cho một nguyên tử nặng. Vì vậy vạch nhỏ cao lên theo số nguyên tử carbon. Muốn biến chữ "càng nhiều" thành một con số, ta phải đếm các chỗ.

Ta học điều đó từ một phân tử chỉ có bốn chỗ.

## Năm vạch {#sec:cha-five-lines}

Carbon tetrabromide, $\ce{CBr4}$, có bốn nguyên tử bromine quanh một nguyên tử carbon. Bromine là hỗn hợp của hai đồng vị, ⁷⁹Br với 50,65 phần trăm và ⁸¹Br với 49,35 phần trăm [@iaealivechart2026]. Gần như mỗi bên một nửa. Hãy tạm bỏ qua carbon nặng. Khi đó phân tử nhẹ nhất có số khối $12 + 4\times79 = 328$, và phân tử nặng nhất có 336. Ở giữa là 330, 332 và 334.

Vậy có năm loại phân tử. Năm vạch của chúng cao bao nhiêu? "Hai đồng vị nhiều như nhau," một người bạn nói, "nên không có lí do gì để khác nhau. Mỗi vạch được một phần năm." @fig:cha-five-lines cho thấy phỏng đoán ấy, và bên cạnh là hình mẫu mà ta sẽ tìm ra.

::: figure fig:cha-five-lines {fig=f1-11-five-lines width=1}
Các vạch của $\ce{CBr4}$ theo số khối, tính bằng phần trăm của tất cả các phân tử. (a) Một phỏng đoán. (b) Tính từ tỉ lệ của hai đồng vị. Máy đo thật còn cho thấy các mảnh của những phân tử đã vỡ bên trong máy.
:::

Vạch ở giữa cao gấp sáu lần các vạch ở hai đầu. Không nguyên tử bromine nào thích ở giữa. Một nguyên tử đang trở thành một phần của phân tử thì không biết ba nguyên tử kia là loại nào. Vậy hình mẫu ấy từ đâu ra?

## Lần lượt từng chỗ {#sec:cha-tree}

Đánh số bốn chỗ rồi lần lượt điền vào. Chỗ thứ nhất nhận một nguyên tử nhẹ hoặc một nguyên tử nặng. Thế là hai cách. Ở chỗ thứ hai, mỗi cách lại đi tiếp theo hai cách, nên có bốn. Chỗ thứ ba làm thành tám, và chỗ thứ tư làm thành mười sáu. @fig:cha-tree có đủ cả.

::: figure fig:cha-tree {fig=f1-11-tree width=1}
Mỗi bước sang phải điền một chỗ. Cây có $2\times2\times2\times2 = 16$ đầu cành. Con số bên cạnh một đầu cành là số nguyên tử nặng trên đường đi tới đó.
:::

Hãy đi theo các phân tử qua cái cây. Ở chỗ rẽ đầu tiên, một nửa đi lên và một nửa đi xuống. Ở chỗ rẽ tiếp theo, mỗi dòng lại chia đôi. Cuối cùng, mỗi cành trong 16 cành có 1/16 của tất cả các phân tử. Vậy người bạn của ta nói đúng: *không có* lí do gì để khác nhau. Nhưng phần bằng nhau là phần của các *đầu cành*, chứ không phải của các vạch trong phổ.

Máy đo không nhìn thấy các đầu cành. Nó cân. Mọi cách có cùng số nguyên tử nặng thì có cùng khối lượng, và chúng rơi vào cùng một vạch. @fig:cha-ways xếp chúng lại theo loại.

::: figure fig:cha-ways {fig=f1-11-ways width=1}
16 cách dựng nên $\ce{CBr4}$, xếp theo khối lượng. Vạch ở 332 cao vì có sáu cách dẫn đến nó, còn chỉ một cách dẫn đến 328.
:::

Các độ cao 1, 4, 6, 4 và 1 trên 16 là 6,25; 25; 37,5; 25 và 6,25 phần trăm. Có thể bạn đã biết hình này. Trong @fig:why-four-particles, bốn hạt rải ra hai nửa của một chiếc hộp, và cũng ra đúng năm cột ấy. Các phân tử trong hộp và các đồng vị trong phân tử chẳng liên quan gì đến nhau, nhưng *phép đếm* thì là một. Vì thế nó đáng học.

::: pitfall pit:cha-same-molecule (Bốn cách, một phân tử)
Phân tử quay suốt, và các chỗ của nó không mang số. Bốn hình phía trên 330 cho thấy *cùng một* phân tử nhìn từ bốn phía. Vậy chẳng phải chỉ nên tính là một sao? Phỏng đoán năm vạch bằng nhau sinh ra như thế đấy.

Hãy nghĩ xem các phân tử được làm ra thế nào. Bốn nguyên tử bromine đến lần lượt, và mỗi nguyên tử là nặng hoặc nhẹ. Nguyên tử nặng duy nhất có thể đến thứ nhất, thứ hai, thứ ba hoặc cuối cùng. Đó là bốn câu chuyện khác nhau có chung một kết thúc, và câu chuyện nào cũng xảy ra thường xuyên như nhau. Bạn được quên các con số *sau khi* đã đếm. Quên chúng trước thì đếm sai.
:::

## Các xác suất nhân với nhau {#sec:cha-chance}

Hai đồng vị không đúng mỗi bên một nửa. Khi ấy, ở mỗi chỗ rẽ, phân tử gặp hai dòng không đều nhau, và ta cần một từ cho phần của một dòng.

::: definition def:cha-chance (Xác suất, độc lập) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Xác suất]{.idx} $P$ của một kết quả là tỉ lệ của nó trong tất cả các trường hợp, khi số trường hợp lớn. Đó là một số từ 0 đến 1.

Hai kết quả là [độc lập]{.idx} khi kết quả thứ nhất không làm thay đổi xác suất của kết quả thứ hai. Khi đó xác suất để cả hai xảy ra là tích của hai xác suất.
:::

Nếu hai kết quả không thể cùng xảy ra, các xác suất cộng với nhau. Bạn chỉ cần hai quy tắc ấy. *Nhân* dọc theo một đường đi qua cây, vì bước này nối tiếp bước kia. *Cộng* các đường kết thúc ở cùng một vạch.

::: example ex:cha-cbr4 (Các vạch của $\ce{CBr4}$)
Lấy cách "nhẹ, nhẹ, nhẹ, nặng". Xác suất của nó là $0{,}5065 \times 0{,}5065 \times 0{,}5065 \times 0{,}4935 = 0{,}0641$. Cách "nặng, nhẹ, nhẹ, nhẹ" có đúng bốn thừa số ấy theo thứ tự khác, nên có cùng xác suất. Bốn cách như vậy dẫn đến 330:
$$ 4 \times \qty{0.5065}{}^3 \times \qty{0.4935}{} = \qty{0.256}{}. $$
Các vạch khác cũng tính như thế.

| Số khối | 328 | 330 | 332 | 334 | 336 |
| --- | --- | --- | --- | --- | --- |
| Số nguyên tử nặng | 0 | 1 | 2 | 3 | 4 |
| Số cách | 1 | 4 | 6 | 4 | 1 |
| Xác suất của một cách, phần trăm | 6,58 | 6,41 | 6,25 | 6,09 | 5,93 |
| Độ cao của vạch, phần trăm | 6,6 | 25,6 | 37,5 | 24,4 | 5,9 |

Hãy nhìn hàng áp chót. Từ đầu này sang đầu kia, xác suất của một cách thay đổi một phần mười. Còn các độ cao thay đổi sáu lần, và gần như tất cả là do số cách.
:::

## Đếm mà không cần cây {#sec:cha-triangle}

Cây cho mười chỗ có 1024 đầu cành. Không ai vẽ nó. Ta cần số cách mà không cần hình.

Một ý là để phân tử lớn dần lên. Giả sử bạn muốn năm chỗ có hai nguyên tử nặng. Hãy chỉ nhìn chỗ cuối cùng. Nếu nguyên tử ở đó nặng, bốn chỗ đầu phải có *một* nguyên tử nặng, và ta biết có 4 cách. Nếu nó nhẹ, bốn chỗ đầu phải có *hai*, và có 6 cách. Cộng lại là 10. Vậy mỗi số là tổng của hai số ở hàng trước. @fig:cha-triangle cứ thế đi xuống đến mười chỗ. Nó được gọi là [tam giác Pascal]{.idx}.

::: figure fig:cha-triangle {fig=f1-11-triangle width=1}
Số cách để có 0, 1, 2, 3 nguyên tử nặng, và cứ thế. Mỗi số là tổng của hai số nằm ngay phía trên nó, như $4 + 6 = 10$. Với bốn nguyên tử nặng trên mười chỗ thì có 210 cách.
:::

Với sáu mươi chỗ thì bạn viết cả tiếng đồng hồ. Có một con đường thẳng, và nó chỉ cần một phép nhân và một phép chia.

::: derivation der:cha-binomial (Chọn $k$ trong $N$ chỗ)
Lần lượt đặt bốn dấu lên mười chỗ. Dấu thứ nhất có 10 chỗ để đến. Dấu thứ hai có 9, vì một chỗ đã bị lấy. Dấu thứ ba có 8 và dấu thứ tư có 7. Vậy có
$$ 10 \times 9 \times 8 \times 7 = 5040 $$
cách làm. Nhưng ta đếm quá nhiều. Ta không quan tâm dấu nào đến trước. Khi bốn chỗ được chọn đã định, các dấu có thể đến đó theo $4 \times 3 \times 2 \times 1 = 24$ thứ tự, và cả 24 cho cùng một phân tử. @fig:cha-same-choice cho thấy điều đó với hai dấu. Vậy
$$ W = \frac{5040}{24} = 210. $$
Lập luận ấy cũng đúng với $k$ dấu trên $N$ chỗ. Tích $N \times (N-1) \times \dots \times 1$ viết là $N!$ và đọc là "$N$ giai thừa". Với kí hiệu này
$$ W = \binom{N}{k} = \frac{N!}{k!\,(N-k)!}. $$ {#eq:cha-ways}
Thừa số $(N-k)!$ giản ước phần đuôi của $N!$, nên chỉ còn lại $k$ thừa số đầu.

Bây giờ thêm các xác suất vào. Giả sử mỗi chỗ là nặng với xác suất $p$, và nhẹ với xác suất $1-p$. Một cách có $k$ nguyên tử nặng thì có $k$ thừa số $p$ và $N-k$ thừa số $1-p$, theo một thứ tự nào đó. Có $W$ cách như vậy, nên
$$ P(k) = \binom{N}{k}\,p^k\,(1-p)^{N-k}. $$ {#eq:cha-binomial}
:::

::: lean der:cha-binomial
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra với mọi $k$ và $N$ rằng số cách đặt lần lượt $k$ dấu lên $N$ chỗ bằng số cách chọn nhân với $k!$. Rồi nó lấy từng hình mẫu gồm các chỗ nặng và nhẹ cùng với xác suất của hình mẫu ấy, mỗi chỗ một thừa số. Xác suất của tất cả các hình mẫu có $k$ chỗ nặng cộng lại đúng thành @eq:cha-binomial. Điều các chỗ của một phân tử không biết gì về nhau thì được đưa vào nguyên như vậy. Đó là một phát biểu về thiên nhiên.
:::

::: figure fig:cha-same-choice {fig=f1-11-same-choice width=1}
Hai dấu trên bốn chỗ. Có $4\times3 = 12$ cách đặt chúng lần lượt. Mỗi cách chọn gặp hai lần, một lần là "1, 2" và một lần là "2, 1", nên có 6 cách chọn.
:::

::: definition def:cha-binomial (Phân bố nhị thức) {lean="none: một định nghĩa, không có gì để chứng minh"}
$N$ chỗ được điền độc lập với nhau, và mỗi chỗ có tính chất mà ta đếm với cùng một xác suất $p$. **Phân bố nhị thức** là danh sách các xác suất $P(k)$ của @eq:cha-binomial với $k = 0, 1, \dots, N$.
:::

Hãy đọc to @eq:cha-ways là "N chọn k". Có hai trường hợp thoạt nhìn thì lạ. Không chọn chỗ nào trong mười chỗ thì có một cách: để trống tất cả. Công thức cho $10!/(0!\,10!)$, và nó đúng nếu ta đặt $0! = 1$. Chọn cả mười chỗ thì cũng chỉ có một cách.

Từ "độc lập" gánh cả sức nặng của câu. Nó nói rằng các nguyên tử không trò chuyện với nhau. Với các đồng vị, điều này gần như đúng hoàn toàn. Với chỗ ngồi trên tàu hoả thì nó sai, vì người ta ngồi vào chỗ chưa có ai ngồi.

## Hai mươi nguyên tử carbon {#sec:cha-carbon}

Trở lại với nhà hoá học. Một phân tử có $N$ nguyên tử carbon, và mỗi nguyên tử là nặng với xác suất $p = 0{,}0106$. Vạch cao, gọi là M, là phân tử không có nguyên tử nặng nào. Vạch bên cạnh, M+1, có một.

$$ P(0) = (1-p)^N, \qquad P(1) = N\,p\,(1-p)^{N-1}. $$

Một nguyên tử nặng có $N$ chỗ để ở. Đó là số $N$ đứng đầu. Chia vế thứ hai cho vế thứ nhất, và gần như mọi thứ giản ước:

$$ \frac{P(1)}{P(0)} = N\,\frac{p}{1-p} = \qty{0.0107}{}\,N. $$ {#eq:cha-carbon}

Mỗi nguyên tử carbon thêm 1,07 phần trăm vào độ cao của M+1. @fig:cha-carbon-count có ba phân tử, và vạch M được vẽ cao bằng nhau ở cả ba.

::: figure fig:cha-carbon-count {fig=f1-11-carbon-count width=1}
Các vạch của những phân tử có 1, 10 và 60 nguyên tử carbon, chỉ tính carbon. M được đặt bằng 100. Với sáu mươi nguyên tử, vạch M+2 cũng dễ thấy, vì $\binom{60}{2} = 1770$ cặp chỗ có thể chứa hai nguyên tử nặng.
:::

::: example ex:cha-carbon (Chất mới)
Vạch ở 303 cao bằng 22 phần trăm vạch ở 302. Hydrogen cũng có một đồng vị nặng, ²H, với tỉ lệ chỉ 0,0145 phần trăm [@iaealivechart2026]. Một phân tử cỡ này có chừng 30 nguyên tử hydrogen, và chúng thêm vào $30 \times 0{,}0145\ \% = 0{,}4\ \%$. Vậy phần của carbon là 21,6 phần trăm, và
$$ N = \frac{\qty{21.6}{}}{\qty{1.07}{}} = \qty{20.2}{}. $$
Có hợp với khối lượng không? Công thức $\ce{C20H30O2}$ có $240 + 30 + 32 = 302$. Hợp.
:::

Nhưng chữ "khoảng" được dùng rất đúng. Tỉ lệ của ¹³C chỉ biết đến mức $1{,}06 \pm 0{,}06$ phần trăm, vì carbon ở những nơi khác nhau không hoàn toàn giống nhau. Chỉ riêng điều đó đã đẩy câu trả lời từ 19 đến 21, như @fig:cha-read-the-carbon cho thấy. Và $\ce{C19H26O3}$, $\ce{C21H34O}$, $\ce{C20H14O3}$ cùng vài công thức nữa cũng có số khối 302. Khối lượng chính xác của chúng khác nhau, từ 0,02 trở lên, nên một máy đo tinh hơn sẽ phân xử. Vạch nhỏ đã làm xong phần việc của mình: danh sách dài các công thức đã thành một danh sách ngắn.

::: figure fig:cha-read-the-carbon {fig=f1-11-read-the-carbon width=0.85}
Từ độ cao của M+1 đến số nguyên tử carbon. Hình nêm là do tỉ lệ của ¹³C không được biết chắc.
:::

Hãy đi tiếp đến những phân tử lớn hơn, và có điều gì đó đảo ngược. Với 60 nguyên tử carbon, 53 phần trăm số phân tử không có nguyên tử nặng nào. Với 100 thì còn 34 phần trăm, và M+1 cao hơn M. Với một protein có 1000 nguyên tử carbon, 42 000 phân tử mới có một phân tử không có nguyên tử nặng nào. Xác suất để có một nguyên tử nặng tại một chỗ thì nhỏ, nhưng có nhiều chỗ đến mức gần như phân tử lớn nào cũng có vài nguyên tử nặng.

::: check chk:count-the-ways
1. Ba nguyên tử nặng có thể ngồi vào năm chỗ theo bao nhiêu cách? Hãy tìm số ấy trong tam giác và bằng công thức.
2. Phosphorus chỉ có một đồng vị bền. Lấy xác suất của một nguyên tử ³⁷Cl bằng một phần tư. Bốn vạch của $\ce{PCl3}$ cao bao nhiêu, tính theo phần của 64?
3. Một chất gồm carbon và hydrogen có vạch M+1 cao bằng 6,5 phần trăm vạch M. Phân tử của nó có bao nhiêu nguyên tử carbon?
4. "Trong một dãy 100 nguyên tử carbon thì ¹³C hiếm, nên phần lớn các phân tử không có nguyên tử nào." Trong câu này điều gì đúng, và điều gì sai?
5. Vạch ở 332 là vạch cao nhất của $\ce{CBr4}$. Hãy nói vì sao trong một câu, không dùng chữ "thích" và chữ "muốn".
:::

Các độ cao trong mục này là những tỉ lệ, và ta đã nói về chúng như thể chúng chắc chắn. Trong một nhúm $\ce{CBr4}$ có hơn $10^{18}$ phân tử, và ở đó bạn được phép nói thế. Nhưng hãy lấy chỉ bốn phân tử thôi, và xem bao nhiêu trong số đó có khối lượng 332. Một hay hai? Có khi chẳng có phân tử nào. Tế bào với 29 ion của nó cũng gặp đúng rắc rối ấy.
