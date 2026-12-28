---
title: Tấm phẳng khép lại
source: content/P8-surface-and-colloid-chemistry/09-shape-from-packing/04-sheets-close.md
source_hash: 67f1c7ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tờ giấy nằm phẳng và yên phận với cái mép của nó. Một tấm lipid thì không. Dọc theo mép, các đuôi nhìn ra nước. Tấm ấy có thể làm gì? Nó không còn phân tử nào nữa để đặt vào đó. Nhưng nó có thể bỏ hẳn cái mép đi.

## Mép hay chỗ cong {#sec:pck-edge-or-bend}

Hãy nghĩ đến một cái đĩa tròn bằng lớp kép ở trong nước (@fig:pck-disc-becomes-bag). Nó cong thành cái đĩa trũng, đĩa trũng thành cái chén, cái chén thành cái túi có miệng nhỏ, rồi cái miệng khép lại. Cuối cùng không còn mép nào, và một ít nước bị giữ ở bên trong. Một cái túi khép kín như thế là một **túi lipid**.

::: figure fig:pck-disc-becomes-bag {fig=p8-09-disc-becomes-bag width=1}
Bốn thời điểm: đĩa phẳng, đĩa trũng, chén và túi, cắt ở chính giữa. Cả tấm giữ nguyên số phân tử, dù hình cắt này cho thấy nhiều phân tử hơn hình cắt kia. Cái mép, màu cam, ngắn dần, còn chỗ cong thì mạnh dần.
:::

Cái túi đã phải trả giá cho việc ấy. Tấm của nó chỗ nào cũng cong, mà một tấm thì không thích bị uốn cong: ở ngoài, các đầu cách nhau quá xa, còn ở trong thì chúng quá gần.

::: definition def:pck-bending-energy (Năng lượng uốn) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một tấm mỏng bị uốn với hai độ cong $c_1$ và $c_2$, đo theo hai phương vuông góc với nhau. **Năng lượng uốn** của một mảnh có diện tích $A$ là
$$ E = \tfrac12\,\kappa_\mathrm{b}\,(c_1 + c_2)^2 A , $$ {#eq:pck-bending}
nếu tấm phẳng là tấm không bị căng chút nào. *Độ cứng uốn* $\kappa_\mathrm{b}$ là một năng lượng.
:::

Với một lipid thường gặp, độ cứng đo được nằm giữa 2,1 và $11\times10^{-20}$ J, và nó phụ thuộc vào cách đo [@zabalaferrera2023]. Đó là 5 đến 27 $k_\mathrm{B}T$. Chúng ta lấy 20 $k_\mathrm{B}T$ làm số tròn.

::: example ex:pck-bag (Một cái túi tốn bao nhiêu?)
*Câu hỏi.* Cần bao nhiêu năng lượng để uốn một tấm thành một quả cầu kín có bán kính $r$?

*Cách làm.* Trên một quả cầu, cả hai độ cong đều là $1/r$, nên $(c_1+c_2)^2 = 4/r^2$. Diện tích là $4\pi r^2$. Gộp lại
$$ E = \tfrac12\,\kappa_\mathrm{b} \cdot \frac{4}{r^2} \cdot 4\pi r^2 = 8\pi\kappa_\mathrm{b} . $$
Với 20 $k_\mathrm{B}T$ thì đó là khoảng 500 $k_\mathrm{B}T$.

*Nhìn lại.* Bán kính đã biến mất. *Túi nhỏ và túi to tốn như nhau.* Túi nhỏ thì cong nhiều hơn, túi to thì có nhiều diện tích phải uốn hơn (@rem:lip-size). Một hồng cầu không trả nhiều hơn một cái túi có bán kính chỉ bằng một phần trăm của nó.
:::

Còn cái mép? Cứ mỗi nanômét nó tốn một năng lượng, và chúng ta gọi năng lượng ấy là $\Lambda$. Với một lipid tinh khiết thường gặp, người ta đã đo nó trên những cái lỗ đang khép lại, được 40 pN với sai số 7 [@leomil2021]. Một lực 40 pN cũng chính là $40\times10^{-21}$ J cho mỗi nanômét, vậy là gần 10 $k_\mathrm{B}T$ cho mỗi nanômét.

::: theorem thm:pck-bag-or-disc (Túi hay đĩa) {lean="none: một mô hình có hai năng lượng, cho một tấm mỏng có một độ cứng"}
Một cái đĩa phẳng bán kính $R$ có năng lượng mép $\Lambda$ cho mỗi đơn vị chiều dài, và tấm của nó có độ cứng uốn $\kappa_\mathrm{b}$. Cho nó cong đều, như một mảnh của quả cầu, với diện tích lúc nào cũng như nhau. Khi ấy

- cái túi khép kín có ít năng lượng hơn cái đĩa nếu $R > R_1 = 4\kappa_\mathrm{b}/\Lambda$;
- giữa hai bên có một ngọn đồi năng lượng chừng nào $R < 2R_1$. Với một cái đĩa lớn hơn, đường đi xuống dốc ngay từ đầu.

Cái túi có bán kính $R/2$.
:::

::: derivation der:pck-bag-or-disc (Một con số cho cả đường đi) {lean="none: đại số với diện tích của một chỏm cầu"}
Lấy một cái đĩa được uốn thành một mảnh của quả cầu bán kính $\varrho$. Diện tích của nó giữ nguyên là $\pi R^2$. Ta theo dõi chỗ cong bằng con số $x = (R/2\varrho)^2$, bằng 0 khi đĩa phẳng và bằng 1 khi túi khép kín.

*Chỗ cong.* Với $c_1 = c_2 = 1/\varrho$, nó tốn $\tfrac12\kappa_\mathrm{b}\,(4/\varrho^2)\,\pi R^2 = 8\pi\kappa_\mathrm{b}\,x$.

*Cái mép.* Một mảnh của quả cầu có diện tích $2\pi\varrho h = \pi R^2$ thì có chiều cao $h = R^2/2\varrho$. Bình phương bán kính miệng của nó là $2\varrho h - h^2 = R^2(1-x)$. Vậy cái mép tốn $2\pi R\Lambda\sqrt{1-x}$.

*Tổng* là
$$ E(x) = 8\pi\kappa_\mathrm{b}\,x + 2\pi R\Lambda\sqrt{1-x} . $$ {#eq:pck-disc-to-bag}
Ở $x=1$ nó bằng $8\pi\kappa_\mathrm{b}$, còn ở $x=0$ nó bằng $2\pi R\Lambda$. Cái túi thấp hơn nếu $R\Lambda > 4\kappa_\mathrm{b}$. Lúc đầu, độ dốc của $E$ là $8\pi\kappa_\mathrm{b} - \pi R\Lambda$. Đường đi lên dốc chừng nào $R\Lambda < 8\kappa_\mathrm{b}$. Diện tích của cái túi cho $4\pi r^2 = \pi R^2$, nên $r = R/2$.
:::

Hãy đưa số vào: $R_1 = 4 \times 20/9{,}7 = \qty{8.2}{nm}$. Cái túi nhỏ nhất còn có lợi có bán kính khoảng 4 nm. *Nhưng chính tấm ấy đã dày 4 nm!* Một cái túi như vậy sẽ không có bên trong. Ở đây, bức tranh về một tấm mỏng đã hết dùng được, và câu trả lời thành thật là: túi có thể nhỏ gần đến mức nhỏ nhất mà bạn còn vẽ được, và giá của cái mép không phải là thứ ngăn cản nó. Khi phải làm ra những cái túi nhỏ nhất, thứ cản trở các lipid là cách xếp của chúng, không phải cái mép.

::: figure fig:pck-edge-or-bend {fig=p8-09-edge-or-bend interactive=pck-edge-or-bend width=1}
Năng lượng trên đường đi từ cái đĩa đến cái túi, với ba kích thước. Cái đĩa ở giữa thành túi thì có lợi, nhưng nó phải vượt một ngọn đồi. Trên trang web, bạn chọn kích thước và giá của cái mép.
:::

Ngọn đồi cũng quan trọng. Với một cái đĩa có bán kính $R$ giữa $R_1$ và $2R_1$, đồi cao $8\pi\kappa_\mathrm{b}(1-R/2R_1)^2$. Ở $R_1$, đó là một phần tư của 500, khoảng 126 $k_\mathrm{B}T$, và không cú huých nào của nhiệt vượt qua được. *Vậy một tấm nhỏ có thể cứ mở mãi dù túi thì tốt hơn, và nó lớn thêm ở mép cho đến khi ngọn đồi biến mất.* Một loại xà phòng một đuôi ngồi vào mép làm cho $\Lambda$ nhỏ đi. Khi ấy cả những tấm lớn cũng cứ mở.

## Túi nhỏ và túi to {#sec:pck-bags}

::: example ex:pck-lipids (Một cái túi có bao nhiêu phân tử?)
*Câu hỏi.* Một cái túi có bán kính ngoài 50 nm, và tấm của nó dày 4 nm. Mỗi lipid chiếm 0,65 nm² (số tròn do chúng tôi đặt ra). Có bao nhiêu lipid?

*Cách làm.* Ở ngoài có $4\pi\,(50)^2 = \qty{31400}{nm^2}$ và ở trong có $4\pi\,(46)^2 = \qty{26600}{nm^2}$. Chia cho 0,65 thì được 48 300 và 40 900, cộng lại khoảng 89 000.

*Nhìn lại.* Hai lớp không bằng nhau. Lớp ngoài có nhiều hơn 18 phần trăm phân tử. Ở một cái túi bán kính 12,5 nm, lớp ngoài cần số phân tử *gấp đôi* lớp trong. Ở đó các lipid bên trong bị ép lại còn các lipid bên ngoài bị kéo giãn, và một lipid có cái đầu nhỏ thì thích ngồi ở bên trong.
:::

::: figure fig:pck-size-of-bags {fig=p8-09-size-of-bags width=1}
Những cái túi trên một cái thang kích thước, từ 25 nm đến một hồng cầu, kèm số phân tử ở lớp ngoài ứng với mỗi phân tử ở lớp trong. Những túi to không nhận ra là mình đang cong.
:::

Một cái túi kín đến đâu? Tập B1 có các thời gian để đầy cho một quả cầu 1 µm (@law:lip-filling), và chúng tỉ lệ với bán kính. Với cái túi 50 nm của chúng ta, hãy chia chúng cho 20 (@fig:pck-leaky-or-tight). Nước vào trong sau nửa mili giây, còn urea sau 0,4 s. Glucose cần 16 giờ, và một ion natri cần khoảng bốn tháng.

::: figure fig:pck-leaky-or-tight {fig=p8-09-leaky-or-tight width=1}
Cái gì đi qua được thành của một cái túi bán kính 50 nm, và mất bao lâu thì bên trong và bên ngoài giống nhau. Các thời gian lấy từ số liệu của Tập B1.
:::

Vậy cái túi giữ cho muối và đường ở trong không lẫn với nước ở ngoài, mà vẫn cho nước đi qua. Vì thế sự sống đã có thể xây trên nó. Tế bào dùng nó thế nào là chuyện của Tập B1 và B10, còn những vật chở thuốc thuộc về Tập B12.

::: check chk:pck-sheets
1. Vì sao một cái que không khép lại thành cái vòng để bỏ hai đầu của nó đi? Việc ấy sẽ tốn gì? Có chiều dài nào mà ở đó làm vậy thì có lợi không?
2. $\Lambda$ giảm còn một phần tư vì xà phòng ngồi vào mép. $R_1$ thành bao nhiêu?
3. Hai cái túi bán kính 30 nm nhập lại thành một. Tiết kiệm được bao nhiêu năng lượng uốn?
4. Vì sao quả cầu trong @ex:pck-bag có cùng một giá ở mọi kích thước, còn cái mép của một cái đĩa thì không?
:::
