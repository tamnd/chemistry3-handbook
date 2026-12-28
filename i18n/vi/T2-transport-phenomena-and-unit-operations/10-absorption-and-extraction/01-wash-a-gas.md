---
title: Rửa một chất khí
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/01-wash-a-gas.md
source_hash: 083dd6c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lật ngược cái chai trong đầu bạn. Khí rời thức uống thì đi lên vào không khí. Khí bị rửa thì rời không khí và đi xuống cùng nước. Cả hai là một chuyện, chỉ có mũi tên là quay ngược.

## Vào nước, ra khỏi nước {#sec:abx-in-and-out}

Cái gì quyết định chiều đi? Bạn đã biết từ hai lớp màng của Chương 4. Khí và nước, bên nào cũng có một lượng carbon dioxide. Nếu nước có *ít* hơn lượng nó sẽ có khi cân bằng với khí này thì các phân tử đi vào. Nếu nước có *nhiều* hơn thì chúng đi ra.

::: figure fig:abx-bottle-backwards {fig=t2-10-bottle-backwards width=1}
Bên trái là một cốc thức uống để hở. Nó có nhiều khí hơn hẳn lượng mà không khí ở trên đòi, nên khí đi ra. Bên phải là nước sạch ở dưới một chất khí giàu. Khí đi vào.
:::

Cái chai đã được nạp dưới áp suất, bằng khí gần như tinh khiết. Trong phòng, không khí có 0,04 phần trăm carbon dioxide. Thức uống giữ nhiều hơn rất xa so với lượng cân bằng với không khí ấy, nên nó mất khí (@fig:abx-bottle-backwards). Trong tháp thì khí giàu và nước sạch. Vì thế nước nhận thêm khí.

::: definition def:abx-absorption (Hấp thụ và nhả khí) {lean="none: một định nghĩa"}
Trong **sự hấp thụ khí**, chất lỏng lấy một chất ra khỏi khí, vì nó có ít chất ấy hơn lượng nó sẽ có khi cân bằng với khí này. Chất lỏng là *dung môi*, hay nước rửa. Nếu chất lỏng có nhiều hơn lượng ấy thì khí lấy chất đó ra khỏi chất lỏng. Việc này gọi là [nhả khí]{.idx} (tiếng Anh: stripping).
:::

Từ này có một anh em sinh đôi. Trong *hấp phụ*, các phân tử nằm lại trên bề mặt của một chất rắn, và Chương 12 dùng nó. Ở đây, chúng đi vào trong, giữa các phân tử của chất lỏng.

Rửa thì không phá huỷ thứ gì. Khí mất gì thì nước có nấy. Hãy nhớ câu này, vì Mục 10.5 sẽ phải trả giá cho nó.

## Một quy tắc cho cân bằng {#sec:abx-agreement}

Ta cần một con số cho "cân bằng với nhau". Gọi $y$ là phần của chất ấy trong khí, và $x$ là phần của nó trong chất lỏng, cả hai đều tính theo số phân tử. Khi chất ấy còn ít thì định luật Henry đúng, và hai phần đi cùng nhau:
$$ y^* = K\,x . $$ {#eq:abx-equilibrium}
Hãy đọc $y^*$ là "phần mà một chất khí sẽ có khi cân bằng với chất lỏng này". Đây là một *định luật có giới hạn*: nó đúng cho hỗn hợp loãng, ở một nhiệt độ và một áp suất.

Con số $K$ cho biết chất lỏng giữ chất ấy kém đến mức nào. $K$ nhỏ là nắm chặt. Với $K$ = 1,2, khí ở cân bằng có nhiều hơn nước một chút, so phần với phần. Đó là số tròn của chúng tôi cho phép rửa trong chương này, và nó gần với ammonia trên nước ấm. Với carbon dioxide trên nước ở 25 °C và 1 bar, $K$ vào khoảng 1600. Nước rửa nó rất kém.

Có hai thứ làm cho $K$ nhỏ đi, và cả hai đều có bán. Một là *lạnh*. Phần lớn chất khí tan tốt hơn trong nước lạnh, và @lab:abx-which-gas có một bảng cho mười chất. Thứ kia là *áp suất*. Ở áp suất gấp mười, một mét khối khí có số phân tử gấp mười. Cùng một phần $y$ khi ấy ép mạnh gấp mười, và $K$ giảm còn một phần mười.

## Cân bằng quanh đỉnh tháp {#sec:abx-balance}

Hãy vẽ một đường kín quanh đầu trên của tháp, như trong @sec:eqs-line. Bốn dòng đi qua nó: khí sạch ra ở đỉnh, nước sạch vào ở đỉnh, khí từ dưới đi vào, và nước đi ra ở phía dưới. Gọi lưu lượng của khí là $\dot n_\mathrm{G}$ và của chất lỏng là $\dot n_\mathrm{L}$, tính bằng mol mỗi giây. Nếu chỉ rửa ra một ít thì cả hai lưu lượng giữ nguyên trên suốt đường đi.

Vào bao nhiêu thì ra bấy nhiêu:
$$ y = y_\mathrm{out} + \frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\,(x - x_\mathrm{in}) . $$ {#eq:abx-line}

Đây là một đường làm việc. Nó là một phép cân bằng vật chất, nên nó đúng trong mọi cái tháp, có mâm hay có vòng. Nó nối khí với chất lỏng *đi ngang qua nhau ở cùng một độ cao*. Độ dốc của nó là lưu lượng chất lỏng chia cho lưu lượng khí. Nó bắt đầu từ đỉnh tháp, ở điểm $(x_\mathrm{in}, y_\mathrm{out})$, nơi cả hai dòng đều sạch nhất.

::: figure fig:abx-line-above-the-curve {fig=t2-10-line-above-the-curve width=1}
Ba cái tháp và ba hình. Trong chưng cất, đường thẳng nằm phía dưới đường cong, và hơi nhận thêm. Trong hấp thụ, nó nằm phía trên đường cong, và khí mất đi. Trong nhả khí, nó lại nằm phía dưới.
:::

Bây giờ hãy so đường thẳng với đường cân bằng $y^* = Kx$ (@fig:abx-line-above-the-curve). Khi rửa khí, đường thẳng nằm *phía trên* nó. Ở độ cao nào, khí cũng có nhiều hơn lượng nó sẽ có khi cân bằng với chất lỏng bên cạnh. Vì thế, ở khắp nơi trong tháp, chất ấy đi từ khí vào chất lỏng. Khoảng cách từ đường thẳng xuống đường cong, $y - y^*$, là cái đẩy nó đi. Khi nhả khí thì đường thẳng nằm dưới, và mũi tên quay ngược.

*Phía trên đường cong thì vào chất lỏng. Phía dưới đường cong thì ra khỏi nó.* Nhìn hình là bạn đọc được chiều đi, chưa cần tính gì cả.

::: example ex:abx-first-line (Một đường thẳng từ bốn con số)
Một dòng khí có $y_\mathrm{in}$ = 2 phần trăm một chất, và phải ra với $y_\mathrm{out}$ = 0,1 phần trăm. Nước đi vào thì sạch. Cứ mỗi mol khí bạn dùng 1,71 mol nước. Cái gì đi ra cùng với nước?

*Cân bằng của cả tháp.* Mỗi mol khí mất $0{,}020 - 0{,}001 = 0{,}019$ mol. Chỗ này đi vào 1,71 mol nước:
$$ x_\mathrm{out} = \frac{\qty{0.019}{}}{\qty{1.71}{}} = \qty{0.0111}{} . $$

*Đường thẳng.* Nó đi từ (0; 0,1) ở đỉnh đến (1,11; 2) ở đáy, tính bằng phần trăm.

*Chiều nào?* Với $K$ = 1,2, nước ở đáy đồng ý với khí có $1{,}2\times1{,}11 = 1{,}33$ phần trăm. Khí ở đó có 2 phần trăm. Như thế là nhiều hơn, nên chất ấy đi vào nước, đúng như phải thế.

*Nhìn lại.* Không ai hỏi tháp cao bao nhiêu hay trong đó có gì. Phép cân bằng không biết điều ấy.
:::

## Khi có nhiều chất ấy {#sec:abx-ratios}

Khí của trang trại mất 39 trong 100 phân tử của nó trên đường đi. Vì thế $\dot n_\mathrm{G}$ ở đỉnh không bằng ở đáy, và đường thẳng của @eq:abx-line bị cong. Có một mẹo làm cho nó thẳng lại. Đừng tính cho mỗi mol *khí*. Hãy tính cho mỗi mol của thứ ở lại trong khí, ở đây là methane:
$$ Y = \frac{y}{1-y} , \qquad X = \frac{x}{1-x} . $$ {#eq:abx-ratios}
Những con số như thế gọi là [tỉ số mol]{.idx}. Với 40 phần trăm, cứ 60 phân tử methane thì có 40 phân tử carbon dioxide đi cùng, và $Y$ = 0,667. Với 2 phần trăm, $Y$ là 0,0204. Dòng methane và dòng nước không đổi trên đường đi. Vì thế, theo $X$ và $Y$, phép cân bằng là một đường thẳng (@fig:abx-in-ratios-it-is-straight).

::: figure fig:abx-in-ratios-it-is-straight {fig=t2-10-in-ratios-it-is-straight width=1}
Cùng một cái tháp vẽ hai lần, với 40 phần trăm đi vào và 2 phần trăm đi ra. Theo phần mol thì đường làm việc bị cong. Theo tỉ số mol thì nó thẳng, và đến lượt đường cân bằng bị cong. Do tính ra.
:::

Với hỗn hợp loãng, hai cách tính cho kết quả như nhau. Ở 2 phần trăm, $y$ và $Y$ khác nhau hai phần trong một trăm. Vậy hãy dùng phần mol khi chất ấy còn dưới vài phần trăm, và dùng tỉ số mol khi nhiều hơn.

::: figure fig:abx-check-direction {fig=t2-10-check-direction width=1}
Cho câu tự kiểm tra thứ nhất. Bốn điểm trong một cái tháp, và đường cân bằng. Các con số là bịa ra.
:::

::: check chk:wash-a-gas
1. Trong @fig:abx-check-direction, ở điểm nào trong bốn điểm thì chất lỏng nhận chất ấy, và ở điểm nào nó nhả ra? Điều gì xảy ra ở điểm nằm trên đường cong?
2. Một dòng khí đi vào với 3 phần trăm và đi ra với 0,3 phần trăm. Cứ mỗi mol khí thì có 1,35 mol chất lỏng sạch. $x_\mathrm{out}$ là bao nhiêu?
3. Bạn tăng gấp đôi áp suất trong một cái tháp, còn mọi thứ khác giữ nguyên. Đường cong thay đổi ra sao, và khoảng cách từ đường thẳng đến đường cong thay đổi ra sao?
4. Một dòng khí có 25 phần trăm một chất. $Y$ là bao nhiêu?
:::
