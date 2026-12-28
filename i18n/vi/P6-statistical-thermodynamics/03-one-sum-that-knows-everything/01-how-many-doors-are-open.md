---
title: Bao nhiêu cánh cửa đang mở
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/01-how-many-doors-are-open.md
source_hash: 6fa315e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một ngôi nhà có hai cánh cửa. Cửa thứ nhất lúc nào cũng mở. Cửa thứ hai ở cao hơn, và nó mở rộng đến đâu là tuỳ nhiệt độ. Mục này biến bức tranh ấy thành một con số.

## Hai trạng thái {#sec:prt-two-doors}

Hãy lấy khoảng cách 1 kJ/mol ở @ex:bol-one-kilojoule. Ở 300 K, thừa số là 0,670. Cứ một trăm phân tử ở trạng thái dưới thì có 67 phân tử ở trạng thái trên. Vậy *tỉ lệ* phân tử ở trên là bao nhiêu trong tất cả?

Không phải 67 %. Có $100 + 67 = 167$ phân tử, và 67 trong số đó ở trên. Đó là 40 %. Muốn được một tỉ lệ thì phải chia cho tổng. Tổng ứng với *một* phân tử ở trạng thái dưới là $1 + 0{,}67 = 1{,}67$, và đây chính là con số trên dải giấy.

::: figure fig:prt-doors {fig=p6-03-how-many-doors-are-open width=1}
Một ngôi nhà có hai cánh cửa ở 50, 100 và 300 K. Cửa dưới lúc nào cũng mở. Cửa trên mở 9, 30 và 67 %. Bên dưới là số cửa đang mở.
:::

@fig:prt-doors vẽ con số ấy thành hình. Khi rất lạnh, một cửa mở và tổng là 1. Khi rất nóng, hai cửa mở và tổng là 2. Ở 300 K, tổng là 1,67, tức là "một cửa và hai phần ba cửa nữa". Cái tổng *đếm các trạng thái đang mở ở nhiệt độ này*. Một trạng thái không tốn gì thì được đếm trọn. Trạng thái nào tốn năng lượng thì chỉ được đếm bằng thừa số Boltzmann của nó.

::: definition def:prt-q (Tổng theo các trạng thái) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một phân tử có các mức với năng lượng $\varepsilon_i$ tính từ mức thấp nhất của nó. Ở mức $i$ có $g_i$ trạng thái. Khi ấy
$$ q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)} $$ {#eq:prt-q}
là **tổng thống kê** của phân tử. Nó không có đơn vị. Nó đếm các trạng thái đang mở ở nhiệt độ $T$.
:::

Cái tên nghe khô khan. Tên tiếng Anh, partition function, nói rằng các phân tử được phân chia vào các mức. Ta thường chỉ nói "cái tổng".

Hãy cẩn thận với chữ cái này. Ở P2 và P3, $q$ là một lượng nhiệt. *Trong tập này, $q$ không bao giờ là nhiệt.* Nó là tổng theo các trạng thái, còn nhiệt thì ta viết là $T\,\Delta S$ hoặc nói bằng lời. Chữ hoa $Q$ sẽ đến ở @sec:prt-whole-sample, cho cả một mẫu.

::: law law:prt-share (Tỉ lệ của một mức) {lean="none: thừa số Boltzmann chia cho tổng, để mọi tỉ lệ cộng lại bằng một"}
Trong một mẫu đã yên ở nhiệt độ $T$, tỉ lệ phân tử ở mức $i$ là
$$ p_i = \frac{g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}}{q}. $$ {#eq:prt-share}
:::

Thừa số của Chương 2 cho bạn so sánh hai trạng thái. Nó không nói được có bao nhiêu phân tử ở một trạng thái. Có $q$ thì nói được. Trạng thái thấp nhất có năng lượng bằng không và thừa số 1, nên tỉ lệ của nó đúng bằng $1/q$. Khi có 1,67 trạng thái mở, trạng thái thấp nhất giữ một phần trong 1,67 phần.

::: example ex:prt-two-states (Hai trạng thái cách nhau 1 kJ/mol)
Ở $T = \qty{100}{K}$, thừa số của khoảng cách $\Delta E = \qty{1.0}{kJ/mol}$ là
$$ \mathrm{e}^{-\Delta E/(RT)} = \qty{0.300}{}, \qquad\text{nên}\qquad q = 1 + \qty{0.300}{} = \qty{1.300}{}. $$
Tỉ lệ của trạng thái trên là $0{,}300/1{,}300 = \qty{0.231}{}$. Cũng phép tính ấy cho năm nhiệt độ:

| Nhiệt độ tính bằng K | 50 | 100 | 200 | 300 | 1000 |
| --------------------------- | -----: | -----: | -----: | -----: | -----: |
| Thừa số của trạng thái trên | 0,0902 | 0,3004 | 0,5481 | 0,6697 | 0,8867 |
| Tổng $q$ | 1,0902 | 1,3004 | 1,5481 | 1,6697 | 1,8867 |
| Tỉ lệ của trạng thái trên | 0,083 | 0,231 | 0,354 | 0,401 | 0,470 |

*Nhìn lại.* Tổng tăng từ 1 về phía 2 mà không bao giờ đến nơi. Tỉ lệ thì tăng về phía một nửa.
:::

Đây là câu trả lời cho câu hỏi ở trang đầu. Khi nóng, tỉ lệ của trạng thái trên tiến đến *một nửa*. Nhiệt mở cánh cửa thứ hai. Nhiệt không đóng cánh cửa thứ nhất.

::: figure fig:prt-q-of-two-states {fig=p6-03-q-of-two-states width=1}
Tổng $q$ của hai trạng thái theo nhiệt độ. Khoảng cách là 1 kJ/mol. Năm điểm là các con số của ví dụ.
:::

Trong @fig:prt-q-of-two-states, đường cong nằm ngang ở vùng lạnh. Rồi nó cong lên, và về sau lại nằm ngang. Hãy nhớ đoạn nó đi lên. Mọi điều thú vị trong chương này đều xảy ra ở đó.

::: figure fig:prt-add-the-bars {fig=p6-03-add-the-bars width=1}
Các mức 0, 1 và 3 với ba thừa số 1; 0,794 và 0,5. Hãy xếp các cột chồng lên nhau. Chiều cao của cả chồng là $q$, và các phần của chồng là các tỉ lệ.
:::

Bạn cũng có thể cộng bằng những dải giấy. @fig:prt-add-the-bars dùng cái thang 0, 1, 3 ở @sec:bol-six, nơi mỗi đơn vị năng lượng giữ lại 0,794. Các thừa số là 1; 0,794 và $0{,}794^3 = 0{,}5$. Cả chồng cao 2,294. Nếu coi cả chồng cao một đơn vị thì ba phần của nó là 43,6; 34,6 và 21,8 %, như ở @ex:bol-more-molecules. Vậy $q$ là một chồng cột, còn các tỉ lệ là chính chồng ấy đo bằng thước khác.

## Vài trạng thái cùng một năng lượng {#sec:prt-many-doors}

Một mức có thể có nhiều trạng thái. Mức tiếp theo của phân tử CN đang quay có ba (@ex:bol-cyanogen). Điều này làm gì với cái tổng? Mỗi trạng thái là một cánh cửa riêng, nên mỗi trạng thái góp vào thừa số của mình. Đó là chữ $g$ trong @eq:prt-q.

Hãy lấy một trạng thái ở dưới và *năm* trạng thái ở trên, như trong @fig:prt-several-states. Năm trạng thái ấy có cùng năng lượng. Ở nhiệt độ nào mỗi trạng thái ấy cũng ít phân tử hơn trạng thái dưới. Nhưng có đến năm trạng thái.

::: figure fig:prt-several-states {fig=p6-03-several-states-one-energy width=1}
Một trạng thái ở dưới và năm trạng thái ở trên. Trái: cái thang. Phải: cột của sáu thừa số khi $kT$ đúng bằng khoảng cách. Năm cột trên thì ngắn, nhưng gộp lại chúng dài hơn cột dưới.
:::

::: example ex:prt-many-doors (Năm chọi một)
Cho $kT$ bằng khoảng cách. Mỗi trạng thái trên có thừa số $\mathrm{e}^{-1} = \qty{0.368}{}$. Tổng là
$$ q = 1 + 5\times\qty{0.368}{} = \qty{2.84}{}, $$
và tỉ lệ của *mức* trên là $5\times0{,}368/2{,}84 = \qty{0.648}{}$. Cứ ba phân tử thì hai ở trên, dù đi lên phải tốn năng lượng.

Khi nào hai mức đông như nhau? Khi $5\,\mathrm{e}^{-\varepsilon/(kT)} = 1$, tức là $kT = \varepsilon/\ln5 = 0{,}62\,\varepsilon$. Trên nhiệt độ này, mức trên có nhiều phân tử hơn. Khi rất nóng, nó có năm phần sáu.

*Nhìn lại.* Không một trạng thái trên nào từng có nhiều phân tử hơn trạng thái dưới. *Mức* trên thắng nhờ số cửa.
:::

::: figure fig:prt-upper-wins {fig=p6-03-upper-step-wins width=1}
Một trạng thái ở dưới và năm ở trên. Tỉ lệ của hai mức theo nhiệt độ. Hai đường cắt nhau ở chỗ $kT$ bằng 0,62 khoảng cách.
:::

@fig:prt-upper-wins có hai đường cong cắt nhau. Khi lạnh thì năng lượng quyết định, khi nóng thì số trạng thái quyết định. Một phân tử mạch dài duỗi ra khi lạnh và cuộn lại khi nóng cũng làm như thế, vì có nhiều cách để cuộn. Tinh thể nóng chảy cũng vậy. Ta sẽ trở lại cuộc giằng co này ở @sec:prt-balance.

## Một cái thang vô tận {#sec:prt-ladder}

Một liên kết có nhiều mức cách nhau gần như đều (@law:vib-ladder). Thang có bao nhiêu bậc thì tổng có bấy nhiêu số hạng. Bạn có phải cộng hết không?

Gọi thừa số của một bậc là $a$. Khi ấy các thừa số là 1, $a$, $a^2$, $a^3$ và cứ thế. @fig:prt-ladder-by-halving làm điều đó cho $a = \tfrac12$ bằng một dải giấy: dải dài 2 được lấp bằng một miếng 1, rồi một nửa, một phần tư, một phần tám. Miếng nào cũng lấy một nửa chỗ còn lại. Dải giấy không bao giờ đầy, mà cũng không bao giờ thiếu chỗ.

::: figure fig:prt-ladder-by-halving {fig=p6-03-ladder-by-halving width=1}
Tổng $1 + \tfrac12 + \tfrac14 + \tfrac18 + \ldots$ trên một dải giấy dài 2. Mỗi miếng lấp một nửa chỗ trống còn lại.
:::

::: derivation der:prt-geometric-sum (Tổng của một cái thang vô tận) {lean="none: tổng của một cấp số nhân, lấy từ F1 và ở đây kiểm tra bằng một con số"}
1. Viết tổng ra, và viết bên dưới chính tổng ấy nhân với $a$:
$$ q = 1 + a + a^2 + a^3 + \cdots, \qquad a\,q = a + a^2 + a^3 + \cdots $$
2. Hàng thứ hai là hàng thứ nhất bỏ đi số 1. Vậy $q - a\,q = 1$, và
$$ q = \frac{1}{1-a}. $$
3. Với $a = \mathrm{e}^{-\varepsilon/(kT)}$ của một cái thang có bậc $\varepsilon$, ta được
$$ q = \frac{1}{1 - \mathrm{e}^{-\varepsilon/(kT)}}. $$ {#eq:prt-ladder}
*Hãy thử.* Với $a = \tfrac12$, công thức cho 2, đúng bằng chiều dài dải giấy. Bước 2 cần $a$ nhỏ hơn một, để các số hạng cuối tiến về không. Thừa số Boltzmann của một bậc có thật thì luôn nhỏ hơn một.
:::

::: example ex:prt-ladder-sum (Lại là iodine)
Bậc của $\ce{I2}$ là $\varepsilon/k = \qty{306.9}{K}$ (@ex:bol-iodine). Ở $T = \qty{298.15}{K}$, thừa số là $a = \qty{0.357}{}$, và
$$ q = \frac{1}{1-\qty{0.357}{}} = \qty{1.556}{}. $$
Có một trạng thái rưỡi của dao động đang mở. Trạng thái thấp nhất giữ $1/1{,}556 = 64$ %. Đó là con số 643 trong một nghìn của Chương 2, mà không cần danh sách.

*Nhìn lại.* Với nitơ, bậc là 3352 K, cũng công thức ấy cho $1 + 1{,}3\times10^{-5}$. Ở nhiệt độ phòng, liên kết của nitơ chỉ có một cửa mở.
:::

Một dãy thang nằm trong @fig:prt-doors-of-a-ladder. Khi bậc lớn so với $kT$, tổng gần bằng 1. Khi bậc nhỏ, nhiều cửa mở, và số cửa gần bằng $kT/\varepsilon$ cộng một nửa. Với bậc $0{,}2\,kT$, công thức cho 5,52.

::: figure fig:prt-doors-of-a-ladder {fig=p6-03-doors-of-a-ladder width=1}
Thừa số của ba cái thang có bậc 3; 1 và 0,2 $kT$. Tổng của các cột là 1,05; 1,58 và 5,52.
:::

::: pitfall pit:prt-not-molecules (Điều mà q không đếm)
$q$ không nói bạn có bao nhiêu phân tử. Nó thuộc về *một* phân tử. Một cốc nước và một hồ nước, cùng thứ nước ấy, có cùng một $q$ cho dao động của một phân tử. Con số ấy cũng không nói có tất cả bao nhiêu trạng thái. Thang thì vô tận, nhưng ở nhiệt độ phòng, iodine có 1,56 trạng thái mở.
:::

::: remark rem:prt-other-books (Các sách khác viết thế nào)
Nhiều sách viết $z$ cho $q$ của ta và $Z$ cho $Q$ của ta. Họ còn viết $\beta$ cho $1/(kT)$, và khi ấy mỗi công thức trong chương này bớt đi một dấu ngoặc. Ta viết đủ $kT$, vì bạn cảm thấy được một nhiệt độ chứ không cảm thấy được một $\beta$.
:::

::: check chk:prt-count-the-doors
@fig:prt-check-doors có bốn cái thang ở cùng một nhiệt độ. Trong các tổng 1,05; 1,58; 2,10 và 5,5, tổng nào thuộc về thang nào? Bạn không cần máy tính.
:::

::: figure fig:prt-check-doors {fig=p6-03-check-count-the-doors width=1}
Bốn cái thang có cùng $kT$, vẽ thành một vạch dài ở bên cạnh. Một trong số đó có ba trạng thái ở bậc thứ nhất.
:::
