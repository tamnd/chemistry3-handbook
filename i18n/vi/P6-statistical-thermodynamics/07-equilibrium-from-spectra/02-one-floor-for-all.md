---
title: Một cái sàn cho tất cả
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/02-one-floor-for-all.md
source_hash: 124aa21f
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ Chương 2 đến Chương 6, năng lượng của mỗi phân tử được tính từ mức thấp nhất của chính nó. Như thế là đúng, chừng nào trong bình chỉ có một loại phân tử. Bây giờ hai loại phải biến đổi thành nhau. Mức thấp nhất của loại nào là số không?

## Hai dạng trong một cái bình {#sec:keq-one-vessel}

Hãy lấy trường hợp nhỏ nhất. Một phân tử có thể có hai dạng, X và Y, và đi được từ dạng này sang dạng kia. Mỗi dạng có cái thang riêng của mình. Nhưng đó vẫn là *một* phân tử. Ở mỗi lúc, nó ngồi trên một mức của X hoặc trên một mức của Y. Vậy chỉ có một danh sách dài các trạng thái, và Boltzmann chia chúng như mọi khi (@law:prt-share).

Muốn thế, mọi năng lượng phải được tính từ cùng một chỗ. Ta lấy các nguyên tử rời, ở xa nhau và đứng yên. Tính từ đó, mỗi phân tử nằm dưới số không, và khoảng cách là năng lượng cần để tháo rời nó.

::: figure fig:keq-two-ladders {fig=p6-07-two-ladders-one-floor width=1}
Hai dạng của một phân tử trên cùng một trục năng lượng. Số không là các nguyên tử rời, đứng yên. Mức thấp nhất của Y cao hơn mức thấp nhất của X một khoảng $\Delta E_0$, và các mức của Y nằm sát nhau hơn.
:::

::: definition def:keq-delta-e0 (Độ chênh giữa các sàn) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Sàn* của một phân tử là mức thấp nhất của nó. $\Delta E_0$ là tổng các sàn của sản phẩm trừ tổng các sàn của chất đầu, cho một mol phản ứng theo phương trình đã viết. Đó là nhiệt của phản ứng ở 0 K.
:::

Bây giờ hãy tách mỗi cái tổng thành hai phần. Cái tổng $q$ giữ nguyên như trước, tính từ sàn của chính phân tử ấy. Độ cao của sàn đi vào một thừa số đứng trước. Khi đó phần của Y so với phần của X là
$$ \frac{N_\mathrm{Y}}{N_\mathrm{X}} = \frac{q_\mathrm{Y}}{q_\mathrm{X}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-two-shapes}

Đây là một hằng số cân bằng, và trong đó không có gì ngoài một phép đếm. *Có bao nhiêu trạng thái của Y đang mở, bao nhiêu trạng thái của X, và bước từ sàn này lên sàn kia tốn bao nhiêu?*

::: figure fig:keq-open-states {fig=p6-07-ratio-of-open-states width=1}
Hai cái thang của @fig:keq-two-ladders ở hai nhiệt độ. Chiều dài của mỗi thanh là thừa số Boltzmann, tính từ sàn của X. Lấy tổng các thanh của Y chia cho tổng tất cả các thanh thì được phần của Y.
:::

::: example ex:keq-ten-doors (Nhiều cửa gấp mười)
Y nằm cao hơn X 5,0 kJ/mol, nhưng có số trạng thái mở gấp mười. (Các con số do chúng tôi đặt ra.) Ở 200 K
$$ \frac{N_\mathrm{Y}}{N_\mathrm{X}} = 10\times\mathrm{e}^{-5000/(\qty{8.314}{}\times200)} = 10\times\qty{0.0494}{} = \qty{0.494}{}. $$
Vậy một phần ba số phân tử là Y. Ở 500 K, thừa số của sàn là 0,300, tỉ số là 3,0, và ba phần tư là Y. Nửa nọ nửa kia là khi sàn lấy đi đúng bằng những gì các cửa cho:
$$ \mathrm{e}^{-\Delta E_0/(RT)} = \frac{1}{10}, \qquad T = \frac{\Delta E_0}{R\ln10} = \frac{\qty{5000}{J/mol}}{\qty{8.314}{J/(mol.K)}\times\qty{2.303}{}} = \qty{261}{K}. $$

*Nhìn lại.* Dù nóng đến đâu, Y cũng không bao giờ chiếm quá mười phần trong mười một phần. Ở giới hạn nóng, cái giá chẳng là gì, và chỉ số cửa là đáng kể.
:::

::: figure fig:keq-floor-doors {fig=p6-07-floor-against-doors width=1}
Phần của Y theo nhiệt độ, cho hai dạng trong @ex:keq-ten-doors. Khi lạnh thì sàn quyết định, khi nóng thì số trạng thái quyết định.
:::

Ở @sec:prt-balance đã có cuộc tranh đua này, giữa năng lượng thấp và nhiều cách. Ở đây, nó quyết định bạn tìm thấy *chất* nào trong bình.

::: figure fig:keq-move-floor {fig=p6-07-move-the-floor width=1 interactive=move-the-floor}
Hãy thay đổi sàn của Y, khoảng cách giữa các bậc của nó và nhiệt độ, rồi theo dõi phần của Y. Hình trên giấy vẽ ba trường hợp.
:::

## Phản ứng của một chất khí {#sec:keq-one-reaction}

Trong $\ce{H2 + D2 <=> 2 HD}$, không phân tử nào biến thành phân tử khác. Hai phân tử mất đi, và hai phân tử khác xuất hiện. Vậy danh sách trạng thái là của cả cái bình, và ta cần đến $Q$. Ta cho phản ứng đi đúng một bước, rồi hỏi bước ấy làm gì với phép đếm.

::: derivation der:keq-ratio (Một bước của phản ứng) {lean="none: tỉ số của hai tích trong giới hạn rất nhiều phân tử, dựa trên phép đếm của Chương 4"}
1. Trong bình có ba chất khí không ảnh hưởng đến nhau. Mỗi khí có cái tổng của @law:mon-no-names, và ba cái tổng nhân với nhau. Phần của $\ce{H2}$ là $q_\mathrm{H_2}^{N}/N!$ với $N = N_\mathrm{H_2}$, và các phần kia trông cũng thế. Các sàn cho thêm một thừa số cho mỗi phân tử.
2. Lấy đi một $\ce{H2}$. Khi đó $q_\mathrm{H_2}^N/N!$ thành $q_\mathrm{H_2}^{N-1}/(N-1)!$. Nó đã thay đổi theo thừa số $N_\mathrm{H_2}/q_\mathrm{H_2}$. Với $\ce{D2}$ cũng thế.
3. Thêm vào hai $\ce{HD}$. Với những số lớn, việc này cho thừa số $q_\mathrm{HD}^2/N_\mathrm{HD}^2$.
4. Các sàn đã thay đổi $\Delta E_0/N_\mathrm{A}$. Vậy một bước của phản ứng nhân $Q$ với
$$ \frac{q_\mathrm{HD}^2}{q_\mathrm{H_2}\,q_\mathrm{D_2}}\;\mathrm{e}^{-\Delta E_0/(RT)}\times\frac{N_\mathrm{H_2}\,N_\mathrm{D_2}}{N_\mathrm{HD}^2}. $$
5. Khi cân bằng, $A$ nhỏ hết mức có thể, và $A = -kT\ln Q$ (@eq:prt-big-helmholtz). Vậy $Q$ lớn hết mức có thể. Ở đỉnh một ngọn đồi, một bước nhỏ không làm thay đổi gì. Khi ấy thừa số ở dòng 4 bằng 1.
:::

Vậy
$$ \frac{N_\mathrm{HD}^2}{N_\mathrm{H_2}\,N_\mathrm{D_2}} = \frac{q_\mathrm{HD}^2}{q_\mathrm{H_2}\,q_\mathrm{D_2}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-hd}

Hãy đọc nó bằng lời. Khi cân bằng, hai vế của phản ứng lấp đầy các trạng thái mở của mình ở mức như nhau. Không lực nào kéo chất khí đến hỗn hợp này. Hỗn hợp này có nhiều cách nhất, và mọi hỗn hợp khác có ít cách hơn.

Với phản ứng có số phân tử ở hai vế khác nhau, thể tích không triệt tiêu. Mỗi $q$ tăng theo chỗ rộng, vì hộp lớn hơn thì có nhiều trạng thái bay hơn (@law:mon-q). Các bảng số lấy một bar làm chuẩn. Vậy ta cho mỗi phân tử chỗ rộng mà chất khí của nó có ở 1 bar, rồi chia cái tổng cho số mol. Ta gọi kết quả là $q^\circ$. Nó có đơn vị 1/mol.

::: law law:keq-ratio (Hằng số tính từ các tổng) {lean="none: suy dẫn ngay phía trước, cùng với định luật khí cho mỗi áp suất"}
Với một phản ứng của các khí lí tưởng có các hệ số $\nu_i$, dương cho sản phẩm và âm cho chất đầu,
$$ K = \prod_i\left(\frac{q_i^\circ}{N_\mathrm{A}}\right)^{\nu_i}\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-ratio}
Ở đây $q_i^\circ$ là tổng theo các trạng thái của một phân tử, tính từ sàn của chính nó, trong chỗ rộng của một mol ở 1 bar. Nó được cho theo một mol.
:::

$q^\circ/N_\mathrm{A}$ là gì? Đó là số trạng thái mở *cho mỗi phân tử* của một chất khí ở 1 bar. Chương 4 gọi chúng là những cái ghế (@ex:mon-chairs). Bạn có được nó từ ba thứ mà bạn tính được:
$$ \frac{q^\circ}{N_\mathrm{A}} = \frac{kT}{p^\circ\,\Lambda^3}\;q_\mathrm{rot}\;q_\mathrm{vib}\;q_\mathrm{el}. $$ {#eq:keq-chairs}
Thừa số thứ nhất là chỗ rộng của một phân tử ở 1 bar, $kT/p^\circ$, đo bằng những khối lập phương có cạnh là bước sóng nhiệt $\Lambda$.

::: figure fig:keq-standard-pressure {fig=p6-07-standard-pressure-in-q width=1}
Số trạng thái mở cho mỗi phân tử ở 25 °C và 1 bar, với sáu chất khí của chương này. Chuyển động bay cho phần lớn trong số đó. Chuyển động quay cho $\ce{H2}$ một thừa số nhỏ và cho $\ce{I2}$ một thừa số lớn.
:::

::: figure fig:keq-from-a {fig=p6-07-from-a-to-k width=1}
Con đường từ các mức đến hằng số. Mỗi mũi tên nói bạn làm gì, và mỗi ô nói bạn đã gặp nó ở đâu.
:::

P3 có cùng con đường ấy, nói bằng lời riêng của mình, với $\Delta G^\circ = -RT\ln K$ (@der:ext-k-from-g). Đặt @eq:keq-ratio vào đó thì bạn đọc được từng phần. Các sàn là nhiệt ở 0 K. Tỉ số của các trạng thái chứa entropy, và cả phần nhiệt mà sản phẩm cần thêm trên đường đi lên từ 0 K.

## Hằng số di chuyển thế nào {#sec:keq-slope}

Khi ấm lên thì $K$ làm gì? Hãy lấy độ dốc của $\ln K$ theo $T$. Sàn cho $\Delta E_0/(RT^2)$. Mỗi $\ln q$ cho năng lượng trung bình của phân tử mình, chia cho $RT^2$ (@law:prt-energy). Chỗ rộng cho một phân tử, $kT/p^\circ$, tăng theo $T$ và cho thêm một $RT$ với mỗi mol khí. Gộp lại, đó là nhiệt của phản ứng ở nhiệt độ này.

::: law law:keq-vant-hoff (Độ dốc là một lượng nhiệt) {lean="none: một đạo hàm của logarit, so với định luật của P3"}
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}T} = \frac{\Delta H^\circ}{RT^2}, \qquad \Delta H^\circ = \Delta E_0 + \sum_i\nu_i\left(U_i + RT\right). $$ {#eq:keq-vant-hoff}
$U_i$ là năng lượng trung bình của một mol, tính từ sàn của chính nó.
:::

P3 đã tìm ra nửa đầu nhờ entropy, chẳng thấy một phân tử nào (@eq:sqz-van-t-hoff-t). Bây giờ bạn thấy vì sao nó phải đúng. Nhiệt độ cao hơn mở thêm trạng thái ở *cả hai* vế. Vế nào có các phân tử mang nhiều năng lượng hơn thì được thêm nhiều hơn.

::: check chk:keq-which-side
@fig:keq-which có ba cặp thang. Với mỗi cặp, hãy nói bên nào có nhiều phân tử hơn khi lạnh và bên nào khi nóng. Ở cặp nào thì bên được ưa không bao giờ thay đổi?
:::

::: figure fig:keq-which {fig=p6-07-check-which-is-favoured width=1}
Ba cặp thang, mỗi cặp trên cùng một trục năng lượng. X đứng bên trái, Y đứng bên phải.
:::
