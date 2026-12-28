---
title: Mức bằng nhau, điền không đều
source: content/F7-symmetry-and-group-theory-in-chemistry/12-symmetry-that-breaks/03-equal-levels-unequally-filled.md
source_hash: 0ff732a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, một bàn tay từ bên ngoài lấy các phép đi. Bây giờ phân tử tự bỏ chúng. Bạn cần hai thứ mà bạn đã biết, một cặp mức bằng nhau và một độ dốc.

## Một electron, hai chỗ {#sec:brk-one-electron}

Một cặp mức bằng nhau chứa được bốn electron. Hãy đặt vào một electron. Nó có thể ngồi ở mức thứ nhất, ở mức thứ hai, hoặc trong một hỗn hợp của hai mức. Mọi lựa chọn này có cùng năng lượng, vì các phép của hình dạng đưa cái này thành cái kia.

::: figure fig:brk-two-places {fig=f7-12-one-electron-two-places width=1}
Hai mức bằng nhau với một electron, với hai electron độc thân, với ba và với bốn electron. Trong trường hợp thứ nhất và thứ ba có một sự lựa chọn. Trong trường hợp thứ hai và thứ tư, cả hai mức được điền như nhau.
:::

Bây giờ hãy nhìn đám mây chứ đừng nhìn mức. Một electron trong $z^2$ có hai thuỳ dài trên trục $z$. Nhìn từ $x$, đám mây này trông khác đi. Vậy có một hình bát diện gồm các nguyên tử, và bên trong nó là một đám mây có ít phép hơn các nguyên tử. Hai phối tử trên $z$ có ngồi thoải mái như bốn phối tử kia không? Không có gì nói rằng chúng phải như vậy.

::: misconception mis:brk-symmetry-holds (Đối xứng giữ phân tử trong hình dạng của nó)
**Ý nghĩ ấy:** hình bát diện đều đặn đến thế nên nó bền. Đối xứng giữ các nguyên tử ở đúng chỗ.

**Sự thật:** đối xứng là một lời mô tả. Lực đến từ các hạt nhân và các electron, còn đối xứng chỉ nói rằng lực bằng nhau trong mọi hướng như nhau. Một hình dạng có nhiều phép có thể nằm trong thung lũng hoặc trên đỉnh đồi (@fig:brk-error-holds, @sec:brk-top). Chúng tôi không biết nghiên cứu nào về ý nghĩ này, nên hãy coi nó là một chỗ dễ nhầm.
:::

::: figure fig:brk-error-holds {fig=f7-12-error-symmetry-holds width=1}
Ý nghĩ sai, và điều mà đối xứng nói. Đối xứng cho đường cong cùng một dạng ở hai bên, và không nói gì về việc điểm giữa cao hay thấp.
:::

## Ở đâu có thể có độ dốc, và ở đâu thì không {#sec:brk-slope}

Hãy kéo dài hình bát diện, và đo sự thay đổi bằng một con số $q$. Ở $q = 0$ nó đều. Khi $q$ dương, hai phối tử trên $z$ đi ra hai bước nhỏ, còn mỗi phối tử trong bốn phối tử kia đi vào một bước. Như vậy kích thước gần như giữ nguyên và chỉ có dạng thay đổi. Khi $q$ âm thì mọi thứ ngược lại, và hình bát diện dẹt đi.

Năng lượng của một electron ở một trong các mức phụ thuộc vào $q$. Đường cong của nó có độ dốc ở $q = 0$ không? Với một mức đơn, câu trả lời đến từ đối xứng.

::: proposition prop:brk-flat-point (Mức đơn bắt đầu bằng phẳng) {lean="none: một tổng trên mọi phép, làm trong phần suy ra ngay sau đây"}
Cho một hình dạng có các phép, và lấy một hình mẫu gồm những bước dịch nhỏ không thuộc hàng thứ nhất. Khi ấy, ở hình dạng đối xứng, năng lượng của một mức đơn không có độ dốc dọc theo hình mẫu này. Điều đó cũng đúng cho trung bình của một cặp hoặc của một bộ ba.
:::

::: derivation der:brk-no-slope (Vì sao mức đơn bắt đầu bằng phẳng) {lean="none: ba độ dốc bằng nhau và cộng lại bằng 0"}
**Ba cách như nhau.** Hình bát diện có thể dài ra theo $z$, theo $x$ hoặc theo $y$. Hãy gọi các hình mẫu này là $Q_z$, $Q_x$ và $Q_y$. Viết thành số ở sáu chỗ, mỗi hình mẫu là 2 cho hai chỗ trên trục dài và −1 cho bốn chỗ kia.

**Cộng lại thì không còn gì.** Ở mỗi chỗ bạn cộng 2, −1 và −1. Vậy làm cả ba hình mẫu cùng lúc là không làm gì.

**Các độ dốc của một mức đơn bằng nhau.** Một phép đưa $Q_z$ thành $Q_x$. Phép ấy đưa một mức đơn vào chính nó, nên không thể thay đổi năng lượng của mức. Mức có cùng một độ dốc dọc theo $Q_z$, $Q_x$ và $Q_y$. Hãy gọi độ dốc ấy là $s$.

**Các bước nhỏ cộng lại được.** Với những bước dịch nhỏ, các thay đổi của năng lượng cộng lại. Làm cả ba thì được $3s$. Nhưng làm cả ba là không làm gì, nên được 0. Vậy $s = 0$.

**Với hình mẫu bất kì.** Hãy làm cả $h$ phép với hình mẫu rồi cộng các kết quả. Nếu hình mẫu không thuộc hàng thứ nhất và không có phần nào ở đó, thì tổng bằng 0 (@prop:chr-mean-is-zero). Các độ dốc lại bằng nhau, nên $h\,s = 0$.

**Với trung bình của một cặp.** Một phép có thể đổi chỗ các thành viên, nhưng không thể thay đổi trung bình của chúng. Vậy trung bình cũng có cùng một độ dốc dọc theo cả ba hình mẫu, và độ dốc này bằng 0.
:::

*Thế còn hàng thứ nhất?* Hình mẫu trong đó cả sáu phối tử cùng đi ra thuộc hàng thứ nhất, và ở đó độ dốc được phép. Điều này không có gì lạ. Độ dốc đẩy sáu phối tử vào hoặc ra cho đến khi kích thước vừa đúng. Hình dạng giữ mọi phép của nó.

*Bây giờ đến cặp.* Với một thành viên của cặp, lập luận dừng lại ở bước thứ ba. Một phép đưa $z^2$ thành thứ khác, và không ai nói được rằng các độ dốc bằng nhau. Chỉ có trung bình là phẳng. Vậy nếu một thành viên có một độ dốc, thì thành viên kia có độ dốc ngược lại. Hai đường cong cắt nhau ở hình dạng đều.

::: figure fig:brk-slope {fig=f7-12-slope-at-the-start width=1}
Trái: một mức đơn thì phẳng ở chỗ hình dạng đều. Phải: ở đó hai thành viên của một cặp có độ dốc ngược nhau, và trung bình của chúng thì phẳng. Hình vẽ cho một cú đẩy yếu đi cùng một thừa số sau mỗi bước, với $a = 0{,}2$. Với những bước nhỏ, điều này cho @eq:brk-two-slopes.
:::

*Chúng có độ dốc không?* Hãy đặt số vào. Một phối tử đi ra một bước nhỏ thì tính ít hơn $a$, và một phối tử đi vào một bước thì tính nhiều hơn $a$. Hai phối tử trên $z$ đi ra hai bước, nên mỗi phối tử tính là $1 - 2aq$. Mỗi phối tử trong bốn phối tử kia tính là $1 + aq$. Các độ mạnh là
$$ z^2:\ 2(1 - 2aq) + 4\cdot\tfrac14(1 + aq) = 3 - 3aq, \qquad x^2-y^2:\ 4\cdot\tfrac34(1 + aq) = 3 + 3aq . $$ {#eq:brk-two-slopes}
Hai độ dốc ngược nhau, đúng như phải thế, và chúng khác 0, vì phối tử ở xa hơn thì đẩy yếu hơn. Đối xứng cho phép có độ dốc, và cú đẩy tạo ra nó.

::: example ex:brk-square-of-e (Vẫn điều ấy, từ hàng nhân với hàng)
*Khi nào đối xứng cho phép có độ dốc?* Năng lượng của một electron trong orbital $f$ thay đổi một lượng bằng tổng trên toàn không gian của $f \cdot (\text{cú đẩy của hình mẫu}) \cdot f$. Một tổng như thế bằng 0, trừ khi tích có hàng thứ nhất bên trong. Vậy hình mẫu phải có một hàng nằm trong $f$ nhân $f$ (@prop:apt-only-with-itself).

*Tích của hai thành viên trong cặp.* Từ $f_1 = z^2$ và $f_2 = x^2-y^2$ bạn làm được ba tích: $f_1f_1$, $f_2f_2$ và $f_1f_2$. Hãy lấy một phép của mỗi loại phép quay.

- $E$ giữ cả ba: 3.
- $C_4$, $C_2'$: $f_1$ ở lại và $f_2$ đổi dấu. Vậy $f_1f_1$ và $f_2f_2$ ở lại, còn $f_1f_2$ đổi dấu: 1.
- $C_2$ quanh $z$ giữ cả hai, và giữ cả ba tích: 3.
- $C_3$ quay cặp đi 120°. Tổng $f_1f_1 + f_2f_2$ ở lại và cho 1. Hai tổ hợp kia, $f_1f_1 - f_2f_2$ và $2f_1f_2$, quay một góc gấp đôi và cho $2\cos 240° = -1$. Cộng lại: 0.

*Tách ra.* Dãy số là 3; 0; 1; 1; 3 cho $E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$. Với $\mathrm{A_1}$: $(3 + 0 + 6 + 6 + 9)/24 = 1$. Với $\mathrm{E}$: $(6 + 0 + 0 + 0 + 18)/24 = 1$. Vậy các tích là
$$ \mathrm{A_{1g}} + \mathrm{E_g} . $$

*Đọc kết quả.* Một hình mẫu của hàng $\mathrm{E_g}$ có thể cho một độ dốc. Hình bát diện có hình mẫu như thế không? Có: $\mathrm{E_g}$ là một trong sáu chỗ dao động của nó (@ex:wig-sf6), và hình mẫu dài theo $z$ thuộc hàng ấy.
:::

Tích $\mathrm{E}\times\mathrm{E}$ có một phần thứ ba, $\mathrm{A_2}$ (@ex:apt-e-times-e có điều tương tự cho ammonia). Phần ấy không có trong dãy số, vì nó cần hai hàm *khác nhau* trong hai thừa số. Một electron thì mang cùng một hàm đến hai lần.

## Định lí {#sec:brk-theorem}

Bây giờ hãy ghép hai điều lại. Một electron trong cặp có thể chọn mức đi xuống. Đó là mức nào trong hai mức thì không quan trọng, vì hình dạng có thể dài ra hoặc dẹt đi. Với một electron, ở hình dạng đều có một độ dốc, đi xuống về cả hai phía. Một hình dạng đứng trên dốc thì không ở lại.

::: law law:brk-jahn-teller (Định lí Jahn-Teller) {lean="none: phần chữ chứng minh nó cho cặp trong hình bát diện và kể lại phần còn lại"}
Hãy lấy một phân tử trong một hình dạng mà ở đó các electron có hai hoặc nhiều trạng thái cùng năng lượng, và các trạng thái ấy bằng nhau vì các phép của hình dạng đưa trạng thái này thành trạng thái kia. Nếu các nguyên tử không nằm hết trên một đường thẳng, thì hình dạng này không phải là hình dạng có năng lượng thấp nhất. Các nguyên tử rời nó để đến một hình dạng có ít phép hơn.
:::

Với một ngăn gồm các mức bằng nhau, bạn có những trạng thái như thế khi ngăn được *điền không đều*: với một hoặc ba electron trong một cặp, và với một, hai, bốn hoặc năm electron trong một bộ ba.

Đó là **định lí Jahn-Teller**. Bài báo đầu tiên về nó ra năm 1937 [@jahnteller1937], và một bài giảng ngày nay nhắc lại lời phát biểu cũ: mọi cấu hình không thẳng đều không bền đối với một trạng thái có các mức bằng nhau đến từ các orbital [@ceulemans2023].

*Trang này chỉ ra được điều gì, và điều gì thì không?* Với cặp $\mathrm{e_g}$ trong hình bát diện, lập luận đã đầy đủ. Bạn có hình mẫu, có hai độ dốc ngược nhau, và có lí do vì sao chúng khác 0. Với mọi hình dạng khác, bạn sẽ cần hai điều. Trong mỗi nhóm, mỗi hàng có hai hoặc ba thành viên cần một hình mẫu dịch chuyển nằm trong các tích của nó, và độ dốc không được tình cờ bằng 0. Jahn và Teller đã đi qua từng nhóm một. Một chứng minh chung đến về sau [@tscheuschner1997]. Cuốn sách này không nhắc lại chứng minh nào trong hai chứng minh ấy.

*Định luật có ba giới hạn.*

- *Bằng nhau vì hình dạng, không phải vì spin.* Một electron độc thân có thể có spin hướng lên hoặc hướng xuống, và trong hình dạng nào thì hai cách ấy cũng có cùng năng lượng. Không sự dịch chuyển nào của các nguyên tử tách được chúng. Kiểu "bằng nhau" này không tính.
- *Phân tử thẳng là một ngoại lệ.* Lí do ở ngay dưới đây.
- *Nó nói rằng hình dạng rời đi.* Nó không nói đi bao xa, và không nói đi lối nào.

::: figure fig:brk-straight {fig=f7-12-why-not-straight-ones width=1}
Một phân tử thẳng uốn sang trái và sang phải. Một phép nửa vòng quanh trục của nó đưa hình này thành hình kia, và đưa mỗi thành viên của cặp vào chính nó, chỉ có thể khác dấu.
:::

Vì sao phân tử thẳng lại khác? Hãy lấy một phân tử thẳng có một cặp mức bằng nhau, chẳng hạn hai đám mây ngang $\mathrm p_x$ và $\mathrm p_y$. Hãy uốn nó sang phải một đoạn $q$. Bây giờ làm một phép nửa vòng quanh trục cũ. Khi ấy nó uốn sang trái, vẫn đúng một đoạn $q$. Phép nửa vòng đã đổi dấu cả hai đám mây ngang, và một orbital bị đổi dấu vẫn là orbital ấy với cùng năng lượng. Vậy mỗi mức có cùng năng lượng ở $q$ và ở $-q$. Đường cong của nó giống nhau ở hai bên, và không có độ dốc ở giữa. Trong hình bát diện không phép nào làm được điều này. Không phép nào biến hình bát diện dài thành hình bát diện dẹt.

Một phân tử thẳng vẫn có thể uốn vì một lí do khác. Chỉ là lúc bắt đầu nó không có độ dốc.

## Đi bao xa, và được lợi bao nhiêu {#sec:brk-spring}

Độ dốc đẩy các nguyên tử, và các liên kết đẩy lại như những cái lò xo. Với những bước dịch nhỏ, một lò xo tốn $\tfrac12kq^2$.

::: derivation der:brk-slope-and-spring (Độ dốc và lò xo) {lean="none: viết thành một bình phương đủ; F1 có quy tắc này"}
**Đặt bài toán.** Một electron ở mức thấp hơn trong hai mức cắt nhau, với độ dốc có độ lớn $A$, và một lò xo có hằng số $k$:
$$ E(q) = -Aq + \tfrac12kq^2 \qquad (q \ge 0) . $$ {#eq:brk-slope-spring}

**Tìm chỗ phẳng.** Độ dốc là $-A + kq$. Nó bằng 0 ở
$$ q_0 = \frac{A}{k} . $$

**Thay vào.** $E(q_0) = -\dfrac{A^2}{k} + \dfrac{A^2}{2k} = -\dfrac{A^2}{2k}$.

**Đó có phải là thung lũng không?** Đường cong cong lên ở mọi nơi, vì $k$ dương. Vậy đây là chỗ thấp nhất (@sec:slo-bend).

**Đọc kết quả.** Hễ có độ dốc thì phần được lợi không bao giờ bằng 0, dù $A$ nhỏ đến đâu và lò xo cứng đến đâu. Đó là điều định lí nói. Nhưng một độ dốc nhỏ cho một bước dịch nhỏ và một phần được lợi còn nhỏ hơn nữa, vì $A$ có mặt trong một bình phương.
:::

::: figure fig:brk-spring {fig=f7-12-slope-and-spring width=1 interactive=slope-and-spring}
Năng lượng $-A|q| + \tfrac12kq^2$ theo hình dạng. Ở hình dạng đều, đường cong có một đỉnh nhọn hướng lên. Các chỗ thấp nhất nằm ở $q = A/k$ về cả hai phía.
:::

::: example ex:brk-slope-and-spring (Số cho một độ dốc và một lò xo)
Cho $A = 2$ và $k = 4$, theo một đơn vị năng lượng nào đó và với $q$ là một số thuần tuý. Khi ấy $q_0 = 2/4 = 0{,}5$, và phần được lợi là $2^2/(2\cdot4) = 0{,}5$.

*Kiểm tra bằng tay.* $E(0{,}5) = -2\cdot0{,}5 + \tfrac12\cdot4\cdot0{,}25 = -1 + 0{,}5 = -0{,}5$. Và ở bên cạnh: $E(0{,}4) = -0{,}8 + 0{,}32 = -0{,}48$ và $E(0{,}6) = -1{,}2 + 0{,}72 = -0{,}48$. Cả hai đều cao hơn.

*Lò xo ăn mất một nửa phần của độ dốc.* Electron được 1, lò xo lấy lại 0,5. Tỉ lệ nửa này nửa kia đúng cho mọi $A$ và mọi $k$.
:::

## Ba cách, hay cả một vòng {#sec:brk-three-ways}

Nhóm đi từ 48 phép xuống 16, nên có ba cách (@prop:brk-number-of-ways): dài theo $z$, theo $x$ và theo $y$. Không có gì thiên vị một cách nào.

::: figure fig:brk-three-ways {fig=f7-12-three-ways-to-get-long width=1 interactive=three-ways-to-get-long}
Một hình bát diện, ba cách để dài ra. Hai phối tử ở xa nằm trên $x$, trên $y$ hoặc trên $z$. Phép quay 120° đưa mỗi hình thành hình kế tiếp.
:::

Nhưng hàng $\mathrm{E_g}$ là một cặp, nên có cả một mặt phẳng gồm các hình dạng. Sang bên phải, bạn vẽ hình bát diện dài bao nhiêu theo $z$. Lên trên, bạn vẽ hình mẫu thứ hai của cặp, trong đó $x$ dài ra và $y$ ngắn lại còn $z$ giữ nguyên. Trong mặt phẳng này, "dài theo $x$" và "dài theo $y$" nằm ở 120° và 240°, vì chính lí do đã có ở @eq:oct-third-leaf.

Bây giờ hãy đi quanh điểm giữa ở một khoảng cách cố định. Ở mỗi hướng, một hỗn hợp nào đó của $z^2$ và $x^2-y^2$ đi xuống với cùng một độ dốc. Vậy năng lượng chỉ phụ thuộc vào khoảng cách đến điểm giữa. Nó trông như một cái mũ: ở giữa có một chóp nhọn, quanh chóp là một cái vòng. *Nếu chỉ có thế, hình bát diện có thể đi quanh vòng mà không tốn gì.*

Nhưng không chỉ có thế. Những số hạng nhỏ mà ta đã bỏ qua nâng cái vòng lên ở vài chỗ và hạ nó xuống ở vài chỗ khác. Các phép đưa hình bát diện dài này thành hình kia, nên ba hình ấy vẫn bằng nhau. Nằm xen giữa là ba hình dẹt, ở 60°, 180° và 300°. Ba hình dẹt cũng bằng nhau.

::: figure fig:brk-hat {fig=f7-12-hat-with-three-dips width=1 interactive=hat-with-three-dips}
Năng lượng theo hai cách đổi dạng. Hình bát diện đều là chóp nhọn ở giữa. Trên cái vòng có ba chỗ trũng, mỗi chỗ cho một hình bát diện dài, và ba cái đèo, mỗi đèo cho một hình dẹt. Chiều cao là của một mô hình với những con số do chúng tôi chọn.
:::

*Chỗ trũng dành cho hình dài hay cho hình dẹt?* Độ dốc lúc bắt đầu bằng nhau cho cả hai, và đối xứng không quyết định. Phần lớn các tinh thể đã đo có dạng dài, và chỉ một ít có dạng dẹt [@wikipediajahnteller2026]. Muốn quyết định thì cần các số hạng nhỏ, và muốn có chúng thì cần một phép tính hoặc một thí nghiệm.

::: figure fig:brk-check-filling {fig=f7-12-check-which-filling width=0.9}
Cho phần tự kiểm tra: sáu cách điền hai mức của một hình bát diện. Ba mức thấp được vẽ thành một ngăn có ba chỗ, và hai mức cao thành một ngăn có hai chỗ.
:::

::: check chk:brk-theorem
1. Chỉ nhìn ngăn trên. Trong sáu cách điền ở @fig:brk-check-filling, những cách nào có độ dốc do cặp gây ra?
2. Phần được lợi là $A^2/2k$. Một kim loại thứ hai có độ dốc bằng một nửa và cùng một lò xo. Phần được lợi của nó lớn bao nhiêu so với kim loại thứ nhất?
3. Một nguyên tử có một electron trong orbital s có hai trạng thái cùng năng lượng, spin lên và spin xuống. Định lí có nói gì về nó không?
4. Một người bạn nói: "Theo @prop:brk-flat-point, hình bát diện với một mức đơn không có độ dốc, nên nó bền." Còn thiếu điều gì?
:::
