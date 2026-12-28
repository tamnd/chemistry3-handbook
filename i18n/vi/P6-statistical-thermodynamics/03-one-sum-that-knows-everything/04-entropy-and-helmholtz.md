---
title: Entropy và năng lượng Helmholtz
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/04-entropy-and-helmholtz.md
source_hash: a57ae792
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ ta hỏi về năng lượng. Nhưng ta xuất phát từ số cách, và $S = k\ln W$ nói về số cách (@eq:why-boltzmann). Cái tổng biết gì về chúng?

## Số cách của một đám đông {#sec:prt-crowd-ways}

Hãy lấy $N$ phân tử có đánh dấu trong một cái kho, ví dụ ở những chỗ cố định của một tinh thể. Các tỉ lệ là $p_i$. Chương 1 đã tìm số cách của một đám đông như thế mà chỉ cần các tỉ lệ (@eq:thr-shares). Với các trạng thái đơn, mỗi trạng thái có tỉ lệ $p_i$ riêng,
$$ S = k\ln W = -Nk\sum_i p_i\ln p_i. $$ {#eq:prt-p-ln-p}

Bây giờ hãy đưa vào những gì ta biết về các tỉ lệ.

::: derivation der:prt-entropy (Entropy từ cái tổng) {lean="none: đại số với logarit, dựa trên giới hạn của một đám đông lớn ở Chương 1"}
1. Với một trạng thái đơn, $p_i = \mathrm{e}^{-\varepsilon_i/(kT)}/q$. Logarit của nó là
$$ \ln p_i = -\frac{\varepsilon_i}{kT} - \ln q. $$
2. Nhân với $-p_i$ rồi cộng qua mọi trạng thái. Số hạng thứ nhất cho năng lượng trung bình chia cho $kT$. Ở số hạng thứ hai, $\ln q$ như nhau cho tất cả, và các tỉ lệ cộng lại bằng một:
$$ -\sum_i p_i\ln p_i = \frac{1}{kT}\sum_i p_i\,\varepsilon_i + \ln q. $$
3. Nhân với $Nk$:
$$ S = \frac{U}{T} + Nk\ln q. $$
:::

::: law law:prt-entropy (Entropy từ cái tổng) {lean="none: suy luận ngay trước"}
Với $N$ phân tử có đánh dấu và không cảm thấy nhau
$$ S = \frac{U}{T} + Nk\ln q. $$ {#eq:prt-entropy}
:::

Entropy có hai phần. Kho đưa ra năng lượng $U$ ở nhiệt độ $T$, và $U/T$ là phần entropy mà kho mất vì thế. Phần thứ hai là logarit của số cửa mở. Vậy mẫu có *nhiều* entropy hơn phần kho đã mất. (Entropy mà nhiệt đem vào lại là một con số khác. Trên đường đi, mẫu lạnh hơn, và ở đó cùng một lượng nhiệt đem vào nhiều hơn. Bạn sẽ thấy điều này ở mục sau.)

::: example ex:prt-entropy-300 (Entropy của hai trạng thái)
Lại một mol, $1$ kJ/mol, 300 K. Năng lượng là $U = \qty{401.1}{J/mol}$ và $q = 1{,}6697$.
$$ \frac{\qty{401.1}{J/mol}}{\qty{300}{K}} = \qty{1.337}{J/(mol.K)}, \qquad \qty{8.3145}{J/(mol.K)}\times\ln\qty{1.6697}{} = \qty{4.262}{J/(mol.K)}. $$
Cộng lại được 5,60 J/(K mol). Cũng phép tính ấy cho các nhiệt độ khác:

| Nhiệt độ tính bằng K | 50 | 100 | 200 | 300 | 1000 |
| ----------------------- | -----: | -----: | -----: | -----: | -----: |
| Entropy tính bằng J/(K mol) | 2,37 | 4,49 | 5,40 | 5,60 | 5,75 |
| Entropy tính bằng $R$ | 0,285 | 0,540 | 0,650 | 0,673 | 0,691 |

*Nhìn lại.* Các con số tăng dần đến $R\ln2 = 5{,}76$. Khi nóng, mỗi phân tử có hai trạng thái ngang nhau, và một đám đông $N$ phân tử có $2^N$ cách. Ở đầu kia chỉ có một cách, và $S = 0$. Đó là định luật thứ ba (@law:low-third-law).
:::

::: figure fig:prt-zero-to-ln2 {fig=p6-03-entropy-from-zero-to-ln2 width=1}
Entropy của hai trạng thái theo nhiệt độ, từ không đến $R\ln2$. Khoảng cách là 1 kJ/mol.
:::

## Cùng con số ấy từ một diện tích {#sec:prt-area}

Ở P3, bạn tìm entropy bằng một cách khác. Bạn đo nhiệt dung, chia cho $T$ rồi lấy diện tích dưới đường cong (@eq:low-area). Trong đó không có phép đếm nào. Cái bướu cho ta cả hai, vậy hãy so sánh. @fig:prt-area có đường cong $C/T$ và diện tích của nó chia thành bốn lát.

::: figure fig:prt-area {fig=p6-03-area-gives-the-same width=1}
Nhiệt dung của hai trạng thái chia cho $T$. Diện tích từ không đến 300 K là entropy, 5,60 J/(K mol). Lát thứ nhất, đến 50 K, chiếm hơn hai phần năm.
:::

Bốn lát là 2,37; 2,12; 0,91 và 0,20 J/(K mol). Tổng là 5,60, đúng con số lúc trước. Đây không phải là phép thử với thiên nhiên. Đường cong được tính từ cũng cái $q$ ấy, và không có dây đốt nào ở đó. Điều nó nói là hai con đường đến entropy chỉ là một. Với cái bướu, điều này có ích. *Toàn bộ diện tích dưới $C/T$ là $R\ln2$ cho hai trạng thái,* dù khoảng cách lớn hay nhỏ. Một nhà hoá học đo cái bướu của một tinh thể, chia cho $T$ và tìm được diện tích 5,76 J/(K mol). Vậy là chị biết mỗi phân tử đã có hai trạng thái để chọn.

## Năng lượng Helmholtz {#sec:prt-helmholtz}

Hãy lấy @eq:prt-entropy, nhân với $T$ rồi chuyển $U$ sang vế kia. Khi ấy ta có $U - TS$, đại lượng giảm đi trong một bình thép (@def:gib-helmholtz-energy).

::: law law:prt-helmholtz (Năng lượng Helmholtz từ cái tổng) {lean="none: định luật ngay trước, nhân với T"}
Với $N$ phân tử có đánh dấu và không cảm thấy nhau
$$ A = -NkT\ln q. $$ {#eq:prt-helmholtz}
:::

Không còn tổng, không còn tỉ lệ, không còn độ dốc. Trong mọi đại lượng của P3, đại lượng này đứng gần phép đếm nhất. Mọi đại lượng khác suy ra từ nó. Độ dốc của nó theo $T$ cho $-S$ (@eq:gib-slopes).

::: example ex:prt-a-300 (Một mol ở 300 K)
$$ A = -\qty{8.3145}{J/(mol.K)}\times\qty{300}{K}\times\ln\qty{1.6697}{} = \qty{-1279}{J/mol}. $$
Tính từ phía kia: $U - TS = 401{,}1 - 300\times5{,}599 = -1279$ J/mol.

*Nhìn lại.* Ở mọi nhiệt độ trên không, $A$ đều âm. Cánh cửa thứ hai chỉ có thể giúp thêm. Nó không bao giờ làm $q$ nhỏ hơn một.
:::

::: figure fig:prt-a-u-ts {fig=p6-03-a-u-ts width=1}
Năng lượng, $TS$ và năng lượng Helmholtz của một mol có hai trạng thái. Ở mỗi nhiệt độ, $A$ là đại lượng thứ nhất trừ đại lượng thứ hai.
:::

## Cả mẫu là một vật {#sec:prt-whole-sample}

Trong các định luật của ta có hai điều kiện nặng nề: *có đánh dấu*, và *không cảm thấy nhau*. Trong chất lỏng, các phân tử xô đẩy và níu kéo nhau, và một phân tử không có cái thang của riêng mình (@sec:bol-push). Nhưng Chương 2 cũng đã nói phải làm gì. Hãy lấy một vật lớn hơn. Kho không hỏi khách hàng của mình to đến đâu. Vậy hãy để khách hàng là *cả mẫu*.

Cả mẫu cũng có các trạng thái. Mỗi trạng thái nói mọi phân tử của mẫu đang làm gì ở một thời điểm. (Chương 1 gọi đó là một cách. Các sách khác gọi là *trạng thái vi mô*.) Trạng thái $j$ có năng lượng $E_j$. Tỉ lệ của nó là xác suất tìm thấy cả mẫu ở trạng thái ấy.

::: definition def:prt-ensemble (Tập hợp chính tắc) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một mẫu có thể tích cố định và số phân tử cố định, tiếp xúc với một cái kho ở nhiệt độ $T$. Tất cả các trạng thái của mẫu, mỗi trạng thái cùng với tỉ lệ của nó, làm thành **tập hợp chính tắc**. Tổng theo các trạng thái ấy là
$$ Q = \sum_j \mathrm{e}^{-E_j/(kT)}. $$ {#eq:prt-big-q}
:::

Bạn có thể nghĩ đến một triệu bản sao của cùng một cốc nước trên một cái bàn lớn. Ở thời điểm này, mỗi bản sao ở một trạng thái riêng. Tỉ lệ của một trạng thái là phần các bản sao đang ở trạng thái đó.

$Q$ có nghĩa là gì? Hãy đếm số cách của mẫu và kho *gộp lại*. Khi mẫu ở trạng thái $j$, kho có năng lượng $E - E_j$. Theo phép đếm của @der:bol-factor, khi ấy kho có $W_\text{kho}(E)\,\mathrm{e}^{-E_j/(kT)}$ cách. Cộng qua mọi trạng thái của mẫu:
$$ W_\text{chung} = W_\text{kho}(E)\times Q. $$ {#eq:prt-together}

*$Q$ là số lần mà số cách của cả thế giới tăng lên, vì mẫu được phép trao đổi năng lượng với thế giới.* Nếu mẫu bị buộc vào trạng thái thấp nhất thì chỉ có $W_\text{kho}(E)$ cách. Mỗi cánh cửa nữa thêm vào một số cách, và mỗi cửa thêm ít hơn một phần trọn vẹn, vì kho phải trả giá.

::: figure fig:prt-together {fig=p6-03-sample-and-store-together width=1}
Mọi cách của mẫu và kho gộp lại. Mỗi trạng thái của mẫu có một khối, rộng bằng số cách mà kho còn giữ. Tất cả các khối gộp lại bằng $Q$ lần khối thứ nhất.
:::

::: example ex:prt-count-together (Phép đếm với một cái kho nhỏ)
**Đếm trước đã.** Kho có 100 chỗ và 100 gói. Số cách của kho là một con số $W$ có 59 chữ số. Mẫu là một phân tử có hai trạng thái, cách nhau một gói. Nếu phân tử lấy gói ấy, kho giữ lại 0,5025 số cách (@ex:bol-small-and-large-store). Gộp lại có
$$ 1 + \qty{0.5025}{} = \qty{1.5025}{} $$
lần $W$ cách. Công thức cho một kho lớn, với một nửa cho mỗi gói, cho $q = 1{,}5$.

*Nhìn lại.* Có thêm một cánh cửa, thế giới có thêm một nửa số cách. Con số trên dải giấy được làm từ đó.
:::

Hãy lấy logarit của @eq:prt-together rồi nhân với $k$. Bên trái là entropy của tất cả. Số cách của kho cho phần entropy mà kho có lúc trước. Vậy $k\ln Q$ là phần entropy *tăng thêm* của thế giới. P3 đã có tên cho phần tăng này trong một bình thép: đó là $-A/T$.

::: derivation der:prt-big-helmholtz (A cho cả một mẫu) {lean="none: entropy của mẫu và kho, với một bước của P3 ở giữa"}
1. Theo @eq:prt-together, mẫu và kho gộp lại có entropy $S_\text{kho}(E) + k\ln Q$.
2. Đếm lại entropy ấy theo hai phần. Mẫu có $S$ và trung bình giữ năng lượng $U$. Kho đã đưa ra năng lượng này, nên kho có $S_\text{kho}(E) - U/T$.
3. Hai cách đếm cho cùng một con số:
$$ S - \frac{U}{T} = k\ln Q. $$
4. Nhân với $-T$, bên trái là $U - TS$:
$$ A = -kT\ln Q. $$ {#eq:prt-big-helmholtz}
:::

Hãy so với @eq:prt-helmholtz. Với $N$ phân tử có đánh dấu và không cảm thấy nhau, hai công thức phải khớp. Muốn thế thì $Q = q^N$, và mục sau cho thấy vì sao đúng như vậy. Nhưng @eq:prt-big-helmholtz không cần điều này. Nó đúng cho một chất lỏng, một tinh thể, một protein trong nước. Ai tìm được $Q$ của một mẫu thì biết $A$ của mẫu ấy, và nhờ đó biết mọi thứ còn lại.

## Năng lượng thấp hay nhiều cách {#sec:prt-balance}

P3 đã cho bạn biết $A$ giảm trong một bình thép. Bây giờ bạn nói được vì sao mà không cần đến chữ năng lượng. *$A$ thấp nhất khi số cách của tất cả là nhiều nhất.* Hai phần của $U - TS$ là hai tờ hoá đơn. $U$ là cái kho đã trả, bằng số cách bị mất. $TS$ là cái mẫu nhận được, bằng số cách của chính nó.

::: figure fig:prt-balance {fig=p6-03-low-energy-or-many-ways width=1}
Một trạng thái ở dưới chọi với năm trạng thái ở trên, ở ba nhiệt độ. Đĩa cân bên trái là giá phải trả để đi lên, đĩa cân bên phải là số cách được thêm. Khi lạnh thì cái giá nặng hơn, khi nóng thì phần được thêm nặng hơn.
:::

Năm trạng thái ở @ex:prt-many-doors cho thấy điều đó. Hãy cho mỗi *mức* một năng lượng Helmholtz riêng, $\varepsilon - kT\ln g$. Mức dưới có 0. Mức trên có $\varepsilon - kT\ln5$. Khi lạnh, số này dương, và phần lớn phân tử ở dưới. Ở $kT = 0{,}62\,\varepsilon$, nó bằng không, và hai mức đông như nhau. Trên nhiệt độ ấy thì nó âm. Trong phân tử không có gì thay đổi. Chỉ có giá của một gói là thay đổi.

Nước đá tan vì lí do này, và protein duỗi ra khi bạn luộc trứng cũng vì thế. Trong cả hai trường hợp, một trạng thái có năng lượng thấp và ít cách đứng đối diện với một trạng thái có năng lượng cao và nhiều cách, và nhiệt độ quyết định.

::: check chk:prt-entropy-of-three
@fig:prt-check-three cho thấy một phân tử có ba trạng thái. Entropy của nó đi đến đâu khi rất nóng, và đến đâu khi rất lạnh? Ở hai đầu ấy có gì thay đổi nếu hai trạng thái trên hạ xuống ngang trạng thái thấp nhất?
:::

::: figure fig:prt-check-three {fig=p6-03-check-entropy-of-three width=1}
Một phân tử có một trạng thái ở dưới và hai trạng thái ở trên. Hãy điền entropy ở cả hai đầu.
:::
