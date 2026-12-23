---
title: Enthalpy
source: content/P2-general-chemistry-reactions-and-energy/03-where-does-the-heat-come-from/02-enthalpy.md
source_hash: b6b3453b
translator: agent:vi-2026-12
reviewed_by: ""
---

Rót giấm lên baking soda. Nó sủi bọt, và chất lỏng lạnh đi. Giấm đem ion hydrogen đến, còn khí trong bọt là carbon dioxide:

::: reaction rxn:hea-soda (Baking soda và một acid)
$$
\ce{NaHCO3(s) + H+(aq) -> Na+(aq) + CO2(g) + H2O(l)}
$$
:::

Khí cần chỗ. Trước đó nó không chiếm chỗ nào, vì nó là một phần của chất rắn. Bây giờ nó đẩy không khí trong bếp ra, và không khí đẩy lại. Làm một vật dịch chuyển chống lại một lực đẩy tức là sinh [công]{.idx}, và sinh công thì tốn năng lượng. Đây là cách thứ hai để năng lượng rời khỏi hệ, và nó chẳng liên quan gì đến nhiệt độ chênh nhau.

Nhiệt có phụ thuộc vào công này không? Hãy nghĩ về phản ứng ấy hai lần, và chỉ nghĩ trên giấy thôi, vì khí trong một bình kín có thể làm vỡ bình. Lượng các chất như nhau, và lần nào nhiệt cũng đi vào cho đến khi chất lỏng trở về 25 °C. Lần thứ nhất, bình đậy kín bằng một cái nắp không dịch chuyển được. Lần thứ hai, bình để hở. @fig:hea-piston-work vẽ không khí thành một pit-tông nằm trên khối khí.

::: figure fig:hea-piston-work {fig=p2-03-piston-work width=1}
Cùng một phản ứng với 0,200 mol soda, bắt đầu và kết thúc đều ở 25 °C. (a) Nắp cố định, nên không có công, và 5,77 kJ nhiệt đi vào. (b) Khí nâng pit-tông lên và phải trả 0,50 kJ cho việc đó, nên 6,27 kJ nhiệt đi vào. Tính từ [@wagman1968], như thể toàn bộ khí thoát ra khỏi chất lỏng. Đây chỉ là hình vẽ: trong một bình kín, áp suất sẽ tăng và có thể làm vỡ bình, vì vậy đừng bao giờ đậy kín.
:::

Phản ứng thì như nhau mà nhiệt thì không. Vậy nhiệt không phải là một tính chất của các chất. Nó phụ thuộc vào việc bạn làm gì dọc đường. Với một khoa học về nhiệt thì đó có vẻ là tin xấu. Ta cứu nó bằng một điều kiện.

## Nhiệt ở áp suất không đổi {#sec:hea-constant-pressure}

Hãy cộng tất cả năng lượng mà hệ có bên trong, chuyển động của các hạt và lực hút giữa chúng. Tổng ấy là [nội năng]{.idx} $U$. Không ai biết trọn tổng này, và cũng không ai cần, vì trong thí nghiệm chỉ sự thay đổi của nó hiện ra.

Năng lượng được bảo toàn. Vậy $U$ chỉ thay đổi do những gì đi qua ranh giới: nhiệt $q$ và công $w$. Ta tính công giống như nhiệt, dương khi nó đi vào hệ.
$$ \Delta U = q + w $$ {#eq:hea-first-law}

::: derivation der:hea-constant-pressure (Nhiệt ở áp suất không đổi) {lean="none: hai dòng đại số, còn phần vật lí nằm trong các giả thiết"}
Lúc đầu hệ có thể tích $V_1$ và nội năng $U_1$, lúc cuối là $V_2$ và $U_2$. Không khí ép lên nó với áp suất $p$ không đổi, và chính hệ cũng có áp suất này ở lúc đầu và lúc cuối.

Công là bao nhiêu? Công bằng lực nhân với quãng đường. Không khí đẩy pit-tông bằng một lực, và lực này bằng áp suất nhân với diện tích của pit-tông. Diện tích nhân với quãng đường pit-tông đi được chính là phần thể tích mà hệ có thêm, $V_2 - V_1$. Vậy hệ sinh công $p\,(V_2 - V_1)$ lên không khí. Năng lượng này rời khỏi hệ, nên nó mang dấu trừ:
$$ w = -p\,(V_2 - V_1). $$
Thay vào @eq:hea-first-law rồi rút nhiệt ra:
$$ q = U_2 - U_1 + p\,(V_2 - V_1). $$
Bây giờ xếp lại các số hạng, lúc cuối trước, lúc đầu sau:
$$ q = (U_2 + pV_2) - (U_1 + pV_1). $$
Mỗi dấu ngoặc thuộc về một trạng thái của hệ. Không còn chữ nào nói về đường đi giữa hai trạng thái ấy.
:::

Nhiệt là hiệu của cùng một đại lượng giữa lúc cuối và lúc đầu. Một đại lượng làm được việc ấy đáng được đặt tên.

::: definition def:hea-enthalpy (Enthalpy) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Enthalpy** của một hệ có nội năng $U$, áp suất $p$ và thể tích $V$ là
$$ H_\mathrm{sys} = U + pV. $$ {#eq:hea-enthalpy}
Đơn vị của nó là jun. Ở áp suất không đổi, và khi không có công nào khác ngoài công của thể tích, nhiệt chính là biến thiên enthalpy:
$$ q = \Delta H_\mathrm{sys}. $$ {#eq:hea-q-is-dh}
:::

Hãy nghĩ đến một ngọn núi. Hai con đường mòn đi từ một trạm nghỉ đến một trạm cao hơn, như trong @fig:hea-state-not-route. Một con đường lên đều đều, con đường kia vượt qua một đỉnh rồi lại đi xuống trạm. Mỗi đường làm bạn đổ mồ hôi một khác. Nhưng độ chênh cao giữa hai trạm thì như nhau, và bạn tra được trên bản đồ trước khi đi. Enthalpy giống như độ cao, còn nhiệt của một thí nghiệm làm ẩu thì giống như mồ hôi. Ở áp suất không đổi, bạn đọc được độ cao từ mồ hôi.

::: figure fig:hea-state-not-route {fig=p2-03-state-not-route width=0.8}
Hai con đường, một độ chênh cao. Với một đại lượng như độ cao hay enthalpy, chỉ điểm đầu và điểm cuối là quan trọng. Đây là hình vẽ, không theo tỉ lệ.
:::

Một đại lượng chỉ phụ thuộc vào trạng thái, chứ không phụ thuộc vào việc hệ đã đến đó bằng cách nào, gọi là một [hàm trạng thái]{.idx}. Thể tích là một hàm như thế, $U$ và $H_\mathrm{sys}$ cũng vậy. Nhiệt và công thì không.

Công của thể tích đáng giá bao nhiêu? Ta hãy trở lại với soda.

::: example ex:hea-soda (Nâng không khí lên)
Với \ce{NaHCO3(s) + H+(aq) -> Na+(aq) + CO2(g) + H2O(l)}, bảng số liệu cho $\Delta H^\circ = \qty{31.35}{kJ/mol}$. Bạn lấy $n = \qty{0.200}{mol}$ soda, khoảng 17 g, ở $T = \qty{298.15}{K}$. Bao nhiêu phần của nhiệt đi vào việc nâng không khí?

Nhiệt ở áp suất không đổi là
$$ q = n \times \qty{31.35}{kJ/mol} = \qty{6.27}{kJ}. $$
Phần thể tích mới là của khí, vì chất lỏng hầu như không đổi thể tích. Với một khí loãng, $p\,\Delta V = n R T$, nên
$$ w = -n \times \const[4]{R} \times T = \qty{-496}{J}. $$
Nội năng tăng lên bằng tổng của hai số ấy:
$$ \Delta U = q + w = \qty{5.77}{kJ}. $$
Tám phần trăm của nhiệt đã đi vào không khí. Cũng 496 J ấy có thể nâng một chai nước một lít lên cao 50 mét.
:::

Ở đây một chất khí sinh ra từ những thứ không phải khí, nên công lớn. Khi chỉ có chất lỏng và chất rắn tham gia, thể tích thay đổi chừng một mililít, và công vào khoảng một phần mười jun. Khi đó, cho mọi việc trong quyển sách này, $\Delta H_\mathrm{sys}$ và $\Delta U$ là như nhau.

## Tính cho mỗi mol của phương trình {#sec:hea-per-mole}

Gấp đôi soda thì nhận gấp đôi nhiệt. Muốn có một con số thuộc về phản ứng chứ không thuộc về cái thìa của bạn, hãy chia cho độ tiến triển $\xi$ của Chương 1:
$$ \Delta H = \frac{\Delta H_\mathrm{sys}}{\xi}. $$ {#eq:hea-per-mole}
Đây là [biến thiên enthalpy của phản ứng]{.idx}. Đơn vị của nó là kJ/mol, và "mol" ở đây nghĩa là một mol của phương trình đúng như bạn đã viết. Một vòng tròn nhỏ, như trong $\Delta H^\circ$, nói rằng mỗi chất ở [trạng thái chuẩn]{.idx} của nó. Với chất khí, chất lỏng hay chất rắn, đó là chất tinh khiết ở áp suất 1 bar, và chất khí được coi là khí lí tưởng. Với chất tan, đó là 1 mol/L, và các hạt được coi như không tác dụng lên nhau. Các giá trị trong tập này là ở 25 °C.

Dấu thì theo cách của nhiệt. Phản ứng thu nhiệt có $\Delta H > 0$, phản ứng toả nhiệt có $\Delta H < 0$.

@fig:hea-ladder-water vẽ các enthalpy khi hydrogen cháy. Một hình vẽ kiểu này gọi là thang năng lượng. Mỗi bậc là một nhóm chất, và một mũi tên đi xuống là nhiệt đi ra.

::: figure fig:hea-ladder-water {fig=p2-03-enthalpy-ladder-water width=0.8}
Một mol $\ce{H2}$ và nửa mol $\ce{O2}$ nằm trên thứ nước mà chúng tạo thành, vẽ đúng tỉ lệ. Các mũi tên cho $\Delta H^\circ$ theo kJ/mol ở 25 °C [@wagman1968]. Chỉ các hiệu được vẽ, nên thang này không có số không.
:::

Từ hình này bạn đọc được ba điều.

**Phải để ý đến thể của các chất.** Nếu sản phẩm là hơi nước, có 241,82 kJ đi ra. Nếu là nước lỏng, có 285,83 kJ. Phần chênh \qty{44.01}{kJ} giữa hai số ấy thoát ra khi hơi nước ngưng tụ. Vậy hãy viết (g) hay (l) trong phương trình, nếu không thì con số chẳng có nghĩa gì.

**Đường về mang dấu ngược lại.** Muốn tách một mol nước lỏng, bạn phải leo đúng bậc ấy, với $+285{,}83$ kJ.

**Phải để ý đến phương trình.** Không có gì trong thang bảo bạn phải đốt một mol. Với $\ce{2H2 + O2 -> 2H2O}$, mọi bậc cao gấp đôi, và $\Delta H^\circ$ là $-571{,}66$ kJ/mol. Ngọn lửa thì vẫn thế.

::: pitfall pit:hea-per-mole-of-what (Mỗi mol của cái gì?)
Một câu như "nước có $-571{,}66$ kJ/mol" thì không dùng được. Hãy ghi phương trình bên cạnh con số, kèm theo thể của các chất. Nếu bạn muốn nhiệt cho mỗi mol nước, hãy chia cho hệ số của nước.
:::

## Quy tắc dừng lại ở đâu {#sec:hea-where-it-stops}

Quy tắc $q = \Delta H_\mathrm{sys}$ có hai điều kiện, và điều kiện nào cũng có khi không được thoả mãn.

- **Áp suất thay đổi.** Trong một bình thép đóng kín, thể tích mới là thứ không đổi. Ở đó nhiệt bằng $\Delta U$, như ở phần (a) của @fig:hea-piston-work, và bạn phải tự cộng thêm phần $pV$.
- **Có công khác.** Trong một pin nhiên liệu, hydrogen và oxygen cũng biến thành nước, và dòng điện của chúng làm quay một động cơ. Bậc trên thang vẫn là $-285{,}83$ kJ. Nhưng một phần của nó đi ra dưới dạng công điện, nên nhiệt đi ra ít hơn.

Trong cả hai trường hợp, $\Delta H^\circ$ trong bảng vẫn như cũ. Chỉ có nhiệt là khác đi.

Nhiệt độ là mối lo nhỏ hơn. Lúc đầu và lúc cuối phải có cùng một nhiệt độ, và bảng lấy 25 °C. Với nước lỏng tạo thành từ các đơn chất, $\Delta H^\circ$ ở 100 °C khác đi khoảng 2,4 kJ/mol, tính với các nhiệt dung không đổi lấy từ bảng. Như thế là chưa đến một phần trăm.

::: check chk:enthalpy
1. Thạch cao đông cứng trong một cái xô không đậy và ấm lên. Hệ là thạch cao cùng với nước của nó. Khi hệ đã trở về nhiệt độ phòng, $q$ và $\Delta H_\mathrm{sys}$ có dấu gì?
2. Với $\ce{N2(g) + 3H2(g) -> 2NH3(g)}$ ở áp suất không đổi, không khí sinh công lên hệ hay hệ sinh công lên không khí?
3. Một bảng cho $\Delta H^\circ = -890{,}36$ kJ/mol với $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}$. Nếu sản phẩm là $\ce{H2O(g)}$ thì nó là bao nhiêu? Hãy dùng @fig:hea-ladder-water.
4. Hai học sinh đo nhiệt của cùng một phản ứng. Một bạn dùng bình thép đóng kín, bạn kia dùng cốc hở, và hai giá trị khác nhau 2 phần trăm. Có nhất thiết là một bạn làm sai không?
5. "Enthalpy của hệ là nhiệt nằm trong hệ." Hãy nêu một lí do vì sao câu này không thể đúng.
:::

Ta đã có một đại lượng thuộc về các chất, và một quy tắc biến nhiệt thành đại lượng ấy. Cái còn thiếu là nhiệt. Không dụng cụ nào chỉ ra số jun đi qua một ranh giới. Nhiệt kế chỉ độ. Làm sao đi từ cái này sang cái kia, với một chiếc cốc trong bếp?
