---
title: Nhiều phân tử, và một áp suất
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/05-many-molecules-and-a-pressure.md
source_hash: c47bd828
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử có $q$. Một mẫu có $Q$. Làm sao đi từ cái này đến cái kia? Và trong tất cả những thứ ấy, áp suất nằm ở đâu?

## Hai phân tử có tên {#sec:prt-two-molecules}

Hãy bắt đầu với hai phân tử ở hai chỗ cố định, A và B. Mỗi phân tử có hai trạng thái với các thừa số 1 và $a$. @fig:prt-squares xếp mọi trạng thái của cặp này vào một bảng.

::: figure fig:prt-squares {fig=p6-03-squares-with-names width=1}
Hai phân tử ở hai chỗ cố định, mỗi phân tử có hai trạng thái. Các trạng thái của A nằm dọc theo một cạnh, của B dọc theo cạnh kia. Mỗi ô là một trạng thái của cặp, và có tích của hai thừa số.
:::

Các năng lượng cộng lại, nên các thừa số nhân với nhau. Bốn ô có 1, $a$, $a$ và $a^2$. Tổng là $1 + 2a + a^2$, tức là $(1+a)^2$. *Tổng của cặp là tích của hai tổng.* Thêm phân tử thứ ba thì bảng thành một khối lập phương, và cứ thế.

::: law law:prt-product (Các phần độc lập thì nhân với nhau) {lean="none: tích của hai tổng là tổng của mọi tích"}
Một vật có hai phần. Năng lượng của phần này không phụ thuộc vào việc phần kia đang làm gì, và mỗi trạng thái của phần này đi được với mỗi trạng thái của phần kia. Khi ấy
$$ q = q_1\,q_2. $$ {#eq:prt-product}
Với $N$ phân tử như nhau ở những chỗ cố định và không cảm thấy nhau, $Q = q^N$.
:::

::: example ex:prt-two-molecules (Hai phân tử và một mol)
Ở 300 K và 1 kJ/mol, $a = 0{,}6697$. Bốn ô cộng lại được
$$ 1 + 2\times\qty{0.6697}{} + \qty{0.6697}{}^2 = \qty{2.788}{}, $$
và $q^2 = 1{,}6697^2 = \qty{2.788}{}$. Với một mol, $\ln Q$ là
$$ \qty{6.022e23}{} \times \ln\qty{1.6697}{} = \qty{3.087e23}{}. $$
Bản thân $Q$ là một con số có hơn $10^{23}$ chữ số. Không ai viết nó ra bao giờ. Ta chỉ cần logarit của nó, mà logarit ấy bằng $N$ lần logarit của một phân tử. Vậy $A$, $U$ và $S$ cũng bằng $N$ lần của một phân tử.
:::

Hai phần ấy không nhất thiết là hai phân tử. Chúng có thể là hai *chuyển động* của một phân tử. Nếu phân tử dao động như nhau dù quay nhanh hay chậm, thì mỗi trạng thái quay đi được với mỗi trạng thái dao động. Các trạng thái lấp đầy một hình chữ nhật, như trong @fig:prt-rectangle, và $q = q_\text{quay}\,q_\text{dao động}$. Trong một phân tử có thật, điều này gần đúng. Chương 4 và Chương 5 dùng nó để tách một chất khí thành bay, quay và dao động.

::: figure fig:prt-rectangle {fig=p6-03-product-of-two-motions width=1}
Hai chuyển động của một phân tử. Mỗi cột là một mức của chuyển động thứ nhất, mỗi hàng là một mức của chuyển động thứ hai. Diện tích của mỗi ô là thừa số của nó. Tất cả các ô gộp lại lấp đầy một hình chữ nhật.
:::

::: pitfall pit:prt-alike (Chỉ cho những chỗ cố định)
Trong một tinh thể, bạn nói được "phân tử ở chỗ này". Trong chất khí thì không. Ở đó, "A ở trên và B ở dưới" với "B ở trên và A ở dưới" không phải là hai trạng thái mà là *một*, vì không ai phân biệt được A với B. Vậy với chất khí, $q^N$ đếm thừa. Với $U$ và $C_V$ thì không sao, nhưng entropy và $A$ sẽ sai. Chương 4 tìm ra thừa số còn thiếu.
:::

## Dời những chỗ ngồi {#sec:prt-move-the-levels}

Đến giờ mọi mức đều đứng yên. Cái gì làm một mức di chuyển? Cái hộp. Các mức của một hạt giữa hai vách tỉ lệ với $1/L^2$ (@eq:box-levels). Đẩy vách vào thì mức nào cũng đi lên, như trong @fig:prt-levels-move.

::: figure fig:prt-levels-move {fig=p6-03-levels-move-up width=1}
Bốn mức đầu tiên của một hạt giữa hai vách, trước và sau khi hộp ngắn đi một phần mười. Mỗi mức đi lên 23 %.
:::

Vậy có hai cách đưa năng lượng cho một đám đông. Hãy đặt chúng cạnh nhau.

- *Nhiệt.* Các mức đứng yên, các tỉ lệ thay đổi. Nhiều phân tử hơn ngồi ở cao.
- *Công.* Vách di chuyển chậm. Các tỉ lệ giữ nguyên, các mức thay đổi. Vẫn những phân tử ấy ngồi trên những chỗ ấy, và các chỗ ngồi được nâng lên.

Với một thay đổi nhỏ của $U = N\sum p_i\varepsilon_i$, đây là quy tắc cho một tích:
$$ \mathrm{d}U = N\sum_i \varepsilon_i\,\mathrm{d}p_i + N\sum_i p_i\,\mathrm{d}\varepsilon_i. $$ {#eq:prt-heat-and-work}

::: figure fig:prt-heat-or-work {fig=p6-03-heat-or-work width=1}
Hai cách đưa cùng một năng lượng cho mười phân tử. Trái: nhiệt, thêm phân tử chuyển lên các mức cao. Phải: công, các mức đi lên và mỗi phân tử ở lại mức của mình.
:::

P3 viết $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ cho cùng thay đổi này (@eq:gib-fundamental). Số hạng thứ nhất làm entropy thay đổi, và @eq:prt-p-ln-p nói rằng entropy chỉ phụ thuộc vào các tỉ lệ. Vậy các số hạng đi với nhau thành từng đôi. Các tỉ lệ mang $T\,\mathrm{d}S$, và các mức mang $-p\,\mathrm{d}V$. Ở P3, nhiệt và công là hai từ. Ở đây, chúng là hai điều khác nhau xảy ra với một cái thang.

## Áp suất {#sec:prt-pressure}

Đôi thứ hai cho ngay áp suất.

::: law law:prt-pressure (Áp suất từ các mức) {lean="none: số hạng thứ hai của thay đổi năng lượng, so với P3"}
Với $N$ phân tử không cảm thấy nhau
$$ p = -N\sum_i p_i\,\frac{\partial \varepsilon_i}{\partial V} = NkT\left(\frac{\partial\ln q}{\partial V}\right)_T. $$ {#eq:prt-pressure}
Với một mẫu bất kì, $p = kT\,(\partial \ln Q/\partial V)_T$.
:::

::: derivation der:prt-pressure (Dạng thứ hai) {lean="none: phép tính vi phân, đạo hàm của một tổng các hàm mũ"}
1. Thay đổi thể tích một chút ở nhiệt độ không đổi. Mỗi số hạng của $q$ thay đổi theo mức của nó:
$$ \frac{\partial}{\partial V}\,\mathrm{e}^{-\varepsilon_i/(kT)} = -\frac{1}{kT}\,\frac{\partial\varepsilon_i}{\partial V}\;\mathrm{e}^{-\varepsilon_i/(kT)}. $$
2. Cộng qua mọi trạng thái rồi chia cho $q$:
$$ kT\,\frac{\partial \ln q}{\partial V} = -\sum_i p_i\,\frac{\partial\varepsilon_i}{\partial V}. $$
3. Nhân với $N$. Cũng kết quả ấy suy ra từ $\mathrm{d}A = -S\,\mathrm{d}T - p\,\mathrm{d}V$, vì khi ấy $p$ là $-(\partial A/\partial V)_T$ và $A = -kT\ln Q$.
:::

Nói bằng lời: một phân tử ở mức mà khi bạn đẩy thì phải đi *lên* sẽ chống lại cú đẩy. Áp suất là trung bình của sự chống lại ấy. Trong đó không có cú đập nào vào vách. Đây có còn là cái áp suất mà bạn biết không?

::: example ex:prt-cube (Một chất khí từ các mức của nó)
Một hạt bay trong khối lập phương cạnh $L$. Các mức tỉ lệ với $1/L^2$, còn $V = L^3$, nên các mức tỉ lệ với $V^{-2/3}$. Độ dốc của một luỹ thừa như thế là
$$ \frac{\partial\varepsilon_i}{\partial V} = -\frac{2}{3}\,\frac{\varepsilon_i}{V}. $$
Quy tắc này như nhau cho *mọi* mức. Vậy @eq:prt-pressure cho
$$ p = \frac23\,\frac{N}{V}\sum_i p_i\,\varepsilon_i = \frac{2U}{3V}. $$
Một mol nguyên tử riêng lẻ có năng lượng bay $\tfrac32RT$ (@eq:gas-kinetic). Ở $T = \qty{298.15}{K}$, đó là $U = \qty{3718}{J}$. Trong thể tích $V = \qty{0.02479}{m^3}$
$$ p = \frac{2\times\qty{3718}{J}}{3\times\qty{0.02479}{m^3}} = \qty{1.00e5}{Pa}. $$
Đó là 1 bar, như trong mọi bảng về chất khí.

*Nhìn lại.* Ta không đếm một cú đập nào. P1 đã đếm các cú đập và tìm ra cùng một $pV = \tfrac23U$ (@eq:gas-hits). Một hạt bay nhanh và một mức đi lên là một điều nói bằng hai ngôn ngữ.
:::

Bây giờ hãy đẩy chậm, với những vách không cho nhiệt đi qua. Các tỉ lệ giữ nguyên, nên entropy giữ nguyên. Trong một hộp có một chiều dài $L$, mọi mức đi lên cùng một số lần. Một đám đông với các tỉ lệ cũ trên một cái thang bị kéo dãn vẫn là một đám đông Boltzmann, nhưng ở nhiệt độ cao hơn: $\varepsilon/(kT)$ của mỗi mức phải giữ nguyên. Vậy $T$ tăng đúng số lần mà các mức tăng. Trong @fig:prt-squeeze, bạn tự làm được điều này.

::: figure fig:prt-squeeze {fig=p6-03-squeeze-a-box width=1 interactive=squeeze-a-box}
Một cái hộp có vách di chuyển chậm. Các chiều dài là 1,0; 0,9 và 0,8. Các mức đi lên, mỗi phân tử ở lại mức của mình, và nhiệt độ tăng theo các mức.
:::

::: example ex:prt-squeeze (Ngắn đi mười phần trăm)
Hãy làm cả ba cạnh của khối lập phương ngắn đi một phần mười. Mỗi mức tăng lên $1/0{,}9^2 = \qty{1.235}{}$ lần. Một chất khí gồm các nguyên tử riêng lẻ ở 300 K sẽ đến
$$ \qty{1.235}{}\times\qty{300}{K} = \qty{370}{K}. $$
P3 có một quy tắc cho việc này, @eq:acc-adiabat-tv. Với các nguyên tử riêng lẻ, $\gamma - 1 = \tfrac23$. Thể tích bằng $0{,}9^3 = 0{,}729$ thể tích cũ, và $0{,}729^{-2/3} = 1{,}235$. Đúng là con số ấy.

*Nhìn lại.* Cái bơm xe đạp nóng lên khi bơm. Bây giờ bạn biết điều gì xảy ra ở bên trong: không ai cố ý đập ai mạnh hơn. Các chỗ ngồi đi lên, và mọi người vẫn ngồi yên trên đó.
:::

## Tấm bản đồ {#sec:prt-map}

@fig:prt-map gom cả chương vào một trang. Ở giữa là $\ln Q$. Độ dốc theo $T$ dẫn đến năng lượng, và độ dốc của năng lượng dẫn đến nhiệt dung. Độ dốc theo $V$ dẫn đến áp suất. Bản thân giá trị của nó là $-A/(kT)$, còn entropy là khoảng nằm giữa $U$ và $A$.

::: figure fig:prt-map {fig=p6-03-from-q-to-everything width=1}
Từ các mức đến cái tổng, và từ cái tổng đến mọi đại lượng của P3. Mỗi mũi tên nói bạn phải làm gì.
:::

Vậy tờ hoá đơn là một hình ảnh tồi, hoặc là một hình ảnh tốt kèm một lời cảnh báo. Một cái tổng thì quên các phần của mình. Một cái tổng mà bạn biết ở *mỗi nhiệt độ và mỗi thể tích* thì không quên điều gì mà một dây đốt, một nhiệt kế hay một áp kế có thể hỏi.

::: check chk:prt-heat-or-work
Một cái hộp có mười phân tử *dài ra* một phần mười, một cách chậm rãi, và nhiệt không đi qua vách được. *(a)* Các mức, các tỉ lệ và nhiệt độ thay đổi thế nào? *(b)* Bây giờ cái hộp vẫn dài như thế, và nó đứng trong một cái kho có nhiệt độ cũ cho đến khi yên. Lần này cái gì thay đổi?
:::
