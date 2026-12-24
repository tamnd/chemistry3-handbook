---
title: Giai đoạn nào kiểm soát?
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/04-which-step-controls.md
source_hash: 48918784
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cái van nằm nối tiếp nhau trên cùng một ống nước. Van nào kiểm soát dòng nước? Nếu một van gần như đóng còn van kia mở hết thì câu trả lời thật dễ. Nếu cả hai mở một nửa thì vặn van nào cũng giúp được một chút. Và nếu giữa chúng có một ống nhánh, với một cái bơm đưa nước trở về bể như trong @fig:nev-which-step-controls, thì bạn phải thử mới biết.

::: figure fig:nev-which-step-controls {fig=p4-06-which-step-controls width=1}
Hai van nối tiếp nhau. Ở giữa có một cái bơm nhỏ đưa một phần nước trở lại bể. Nước đã qua van thứ nhất vẫn có thể quay về. Hình vẽ.
:::

Thử mới biết, đó là toàn bộ mẹo của mục này. Đừng hỏi giai đoạn nào chậm. Hãy làm một giai đoạn nhanh hơn một chút, rồi xem cả phản ứng làm gì.

## Nhanh hơn một phần trăm {#sec:nev-one-percent}

Hãy làm một giai đoạn nhanh hơn một phần trăm *theo cả hai chiều*. Vì sao cả hai? Một giai đoạn có một con đèo, và làm cho nó dễ đi hơn nghĩa là hạ con đèo xuống. Điều đó giúp cả người đi lẫn người về. Hai đầu vẫn ở nguyên chỗ của chúng, và hằng số cân bằng cũng thế. Đó là điều mà một chất xúc tác cho riêng giai đoạn này sẽ làm.

Nếu khi ấy cả phản ứng nhanh hơn 0,6 phần trăm thì giai đoạn này nắm 60 phần trăm quyền kiểm soát.

::: definition def:nev-rate-control (Mức kiểm soát tốc độ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Mức kiểm soát tốc độ** của giai đoạn $i$ là độ thay đổi tương đối của tốc độ cả phản ứng, chia cho độ thay đổi tương đối nhỏ ở các hằng số của giai đoạn ấy đã gây ra nó. Mọi hằng số cân bằng và mọi giai đoạn khác giữ nguyên:
$$ X_i = \left(\frac{\partial \ln r}{\partial \ln k_i}\right)_{K}. $$ {#eq:nev-control}
:::

Đại lượng này do Charles Campbell đề xuất, và chúng tôi lấy nó từ hai bài báo sau đó [@meskine2009; @mao2019]. Với cơ chế có đường về, bạn tính được nó bằng tay.

::: derivation der:nev-control (Mức kiểm soát của hai giai đoạn) {lean="none: đạo hàm của một logarit, lấy hai lần"}
*Giai đoạn 2.* Trong $k = k_1k_2/(k_{-1} + k_2)$, hãy nhân $k_2$ với $1 + \varepsilon$, với một $\varepsilon$ nhỏ. Tử số tăng một phần $\varepsilon$. Ở mẫu số chỉ có $k_2$ tăng, nên tổng tăng một phần $\varepsilon\,k_2/(k_{-1} + k_2)$. Còn lại là
$$ X_2 = 1 - \frac{k_2}{k_{-1} + k_2} = \frac{k_{-1}}{k_{-1} + k_2}. $$
*Giai đoạn 1.* Bây giờ $k_1$ và $k_{-1}$ cùng tăng. Tử số tăng một phần $\varepsilon$, và tổng ở mẫu số tăng một phần $\varepsilon\,k_{-1}/(k_{-1} + k_2)$. Vậy
$$ X_1 = \frac{k_2}{k_{-1} + k_2}. $$ {#eq:nev-two-controls}
Hai mức cộng lại bằng 1.
:::

Hãy đọc @eq:nev-two-controls với hình ảnh những cánh cửa. $X_1$ là phần các B đi tiếp, và $X_2$ là phần các B quay về. *Quyền kiểm soát nằm ở giai đoạn đứng sau giai đoạn đã đến cân bằng.* Nếu phần lớn B quay về thì giai đoạn 1 đang cân bằng, và làm cho nó nhanh hơn chẳng giúp được ai.

::: example ex:nev-control (Mức kiểm soát trong ba cơ chế)
Hãy lấy ba cơ chế của @ex:nev-when-fair, với $k_1 = 1$ và $k_2 = 10$ mỗi giây.

| $k_{-1}$, 1/s | $X_1$ | $X_2$ | Giai đoạn nào? |
| --- | --- | --- | --- |
| 1000 | 0,010 | 0,990 | giai đoạn 2 |
| 0,01 | 0,999 | 0,001 | giai đoạn 1 |
| 10 | 0,50 | 0,50 | cả hai |

*Thử lại mà không cần công thức.* Với dòng đầu, hằng số toàn phần là $0{,}0099010$ mỗi giây. Với $k_2 = 10{,}1$, nó là $10{,}1/1010{,}1 = 0{,}0099990$, tức là hơn 0,99 phần trăm. Với $k_1 = 1{,}01$ và $k_{-1} = 1010$, nó là $10{,}1/1020 = 0{,}0099020$, chỉ hơn 0,01 phần trăm.
:::

::: figure fig:nev-control-in-numbers {fig=p4-06-control-in-numbers width=0.9}
Mức kiểm soát của hai giai đoạn trong ba cơ chế của @ex:nev-control. Mỗi cặp cột cộng lại bằng 1. Tính ra.
:::

::: figure fig:nev-one-percent-faster {fig=p4-06-one-percent-faster width=1 interactive=one-percent-faster}
Hãy chọn một cơ chế, làm một giai đoạn nhanh hơn một chút và đọc xem cả phản ứng được thêm bao nhiêu.
:::

Bây giờ hãy nhìn lại các hằng số của dòng đầu: 1, 1000 và 10. Hằng số *nhỏ nhất* là của giai đoạn đầu, và giai đoạn đầu chỉ có một phần trăm quyền kiểm soát. Một danh sách hằng số không cho bạn thấy quyền kiểm soát. Bạn có thể nghĩ rằng đây là một mẹo với các đơn vị, nhưng ở đây cả ba có cùng một đơn vị. Khi giai đoạn thứ hai cần một hạt khác cùng tham gia, hằng số của nó theo L/(mol s), và khi ấy bạn còn chẳng so được nó với hằng số thứ nhất.

## Con đèo cao nhất {#sec:nev-highest-pass}

Có cách nào thấy được quyền kiểm soát mà không cần đại số không? Trên một giản đồ thì có, với một chuỗi giai đoạn như thế này. Con đèo nào có giá trị: con đèo có đoạn leo dài nhất ở phía trước, hay con đèo cao nhất?

::: figure fig:nev-highest-point {fig=p4-06-highest-point-not-largest-climb width=1}
Con đèo thứ nhất có đoạn leo 80, con đèo thứ hai chỉ có đoạn leo 30. Nhưng con đèo thứ hai cao hơn điểm xuất phát 90, còn con đèo thứ nhất 80. Theo kJ/mol, tự đặt ra.
:::

Trong @fig:nev-highest-point, đoạn leo thứ nhất lớn hơn hẳn. Bây giờ hãy theo một phân tử ở trong thung lũng. Về A thì phải leo 20, và đi tiếp đến C thì phải leo 30. Nếu hai giai đoạn chỉ khác nhau ở những độ cao này thì ở 25 °C, đường về nhanh gấp $\mathrm{e}^{10/2{,}479} = 56$ lần đường đi tiếp. Vậy $X_2 = 56/57 = 0{,}98$. *Con đèo cao nhất nắm quyền kiểm soát*, và độ sâu của thung lũng không có vai trò gì. Điều này đúng chừng nào thung lũng không thấp hơn điểm xuất phát, vì khi ấy B sẽ không còn hiếm.

Quy tắc này là một sự giúp đỡ, không phải một định luật. Các thừa số tần số cũng khác nhau (Chương 5), và một giai đoạn cần thêm một hạt khác thì đổi tốc độ theo nồng độ của hạt ấy. Nhưng nó đúng thường xuyên hơn "đoạn leo lớn nhất", và thường xuyên hơn "hằng số nhỏ nhất".

## Độ dốc của cả phản ứng có nghĩa là gì? {#sec:nev-weighted}

Một hằng số tốc độ đo được cho một đường thẳng trên đồ thị Arrhenius, và từ đó ra một độ cao. Đó là độ cao của ai? Ở mục trước, nó là của con đèo thứ hai, khi có một cân bằng nhanh đứng trước. Với công thức đầy đủ thì có một câu trả lời đẹp: nó là một trung bình của hai con đèo, và các trọng số là các mức kiểm soát.
$$ E_\mathrm{a} = X_1 E_1 + X_2\,(E_1 - E_{-1} + E_2). $$ {#eq:nev-weighted}
Bạn tìm ra nó khi lấy logarit của $k = k_1k_2/(k_{-1} + k_2)$ rồi theo dõi từng số hạng khi nhiệt độ thay đổi. Mao và Campbell đã chỉ ra rằng với nhiều phản ứng có nhiều giai đoạn hơn, một trung bình cùng loại cũng đúng [@mao2019].

Trong giản đồ của chúng ta, hai con đèo cao hơn A 80 và 90. Vậy $E_\mathrm{a} = 0{,}017 \times 80 + 0{,}983 \times 90 = 89{,}8$ kJ/mol.

Các trọng số thay đổi theo nhiệt độ. Nếu hai con đèo có thừa số tần số khác nhau thì giai đoạn này có thể kiểm soát khi lạnh và giai đoạn kia khi ấm, và lúc đó đồ thị Arrhenius cong đi. Vậy một chỗ cong là dấu hiệu rằng có nhiều hơn một giai đoạn, và đôi khi nó là dấu hiệu đầu tiên.

Còn chất khí của năm 1921? Với $\ce{N2O5}$, việc mở ra có mức kiểm soát 1/1300, và giai đoạn thứ ba không có chút nào. Gần như toàn bộ quyền kiểm soát nằm ở giai đoạn hiếm hoi đứng giữa, $\ce{NO2 + NO3}$, mà không ai nhìn thấy. Ai muốn làm chậm sự phân huỷ này thì phải biết một giai đoạn chỉ xảy ra một lần trong 2600 lần mở ra.

::: check chk:which-step-controls
1. $k_1 = 2$, $k_{-1} = 6$ và $k_2 = 2$ mỗi giây. Hai mức kiểm soát lớn bao nhiêu? Hằng số nào nhỏ nhất?
2. Vì sao $k_1$ và $k_{-1}$ phải cùng thay đổi khi bạn hỏi về mức kiểm soát của giai đoạn 1?
3. Trong sự phân huỷ $\ce{N2O5}$, giai đoạn $\ce{NO + NO3 -> 2NO2}$ có mức kiểm soát bằng 0. Phản ứng có thể thiếu nó không?
4. Con đèo nào nắm quyền kiểm soát trong mỗi giản đồ ở @fig:nev-check-control?
:::

::: figure fig:nev-check-control {fig=p4-06-check-control width=1}
Cho câu 4 của phần tự kiểm tra. Ba giản đồ từ A qua một B nấp bên trong đến C, theo kJ/mol, tự đặt ra. Hãy coi như các thừa số tần số bằng nhau.
:::

Tất cả những điều này dựa trên một chất mà bạn chưa nhìn thấy. Định luật khớp, đại số gọn gàng, vậy mà chất B nấp bên trong vẫn có thể là chuyện bịa ra. Bạn sẽ đi tìm nó thế nào?
