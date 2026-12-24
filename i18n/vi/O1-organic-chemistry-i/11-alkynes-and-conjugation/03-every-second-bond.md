---
title: Cứ cách một liên kết
source: content/O1-organic-chemistry-i/11-alkynes-and-conjugation/03-every-second-bond.md
source_hash: 80c5000d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử có thể có nhiều hơn một liên kết đôi. Một hydrocarbon có hai liên kết đôi là một **diene**. Chúng cách nhau bao xa, như trong @fig:cjg-three-kinds, thì có quan trọng không? Có lẽ bạn sẽ nói không. Liên kết đôi là liên kết đôi, có hai cái thì có cùng một thứ hai lần.

::: figure fig:cjg-three-kinds {fig=o1-11-apart-side-by-side-every-second width=1}
Ba diene có năm nguyên tử carbon: hai liên kết đôi chung một nguyên tử carbon, hoặc cách nhau một liên kết đơn, hoặc cách nhau xa hơn.
:::

Ba chất trong @fig:cjg-three-kinds chỉ khác nhau ở chỗ của các liên kết đôi. Chất bên phải quả thật cư xử như hai alkene trong một phân tử. Chất ở giữa thì không, và phần còn lại của chương nói về nó.

::: definition def:cjg-conjugation (Sự liên hợp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai liên kết đôi là **liên hợp** khi giữa chúng có đúng một liên kết đơn. Trong kiểu đôi, đơn, đôi, mỗi nguyên tử carbon có một orbital p, và những nguyên tử cạnh nhau có thể xen phủ dọc theo cả dãy. Sự xen phủ qua liên kết đơn ấy được gọi là **sự liên hợp**.
:::

Dãy có thể dài hơn hai liên kết đôi. Nó kết thúc ở chỗ có một nguyên tử carbon không có orbital p, ví dụ một nhóm $\ce{CH2}$ có bốn liên kết đơn.

## Đặt chúng lên cái thang nhiệt {#sec:cjg-scale}

Làm sao biết hai liên kết đôi có giúp nhau hay không? Bạn cho chúng phản ứng với hydrogen cho đến khi không còn liên kết đôi nào, và đo nhiệt. Chất nằm thấp hơn cho ít nhiệt hơn.

Phản ứng của một liên kết đôi ở đầu mạch cho 125,0 kJ/mol. Đó là giá trị của but-1-ene, tính từ nhiệt tạo thành của nó và của butane [@linstrom2026]. Hai liên kết riêng rẽ phải cho gấp đôi. Trước hết là một phép thử: penta-1,4-diene có hai liên kết như thế, và một nhóm $\ce{CH2}$ giữ chúng cách xa nhau. Nó cho 253,1 kJ/mol, còn hai lần 125,0 là 250,0. Vậy quy tắc cộng dùng tốt cho các liên kết ở xa nhau, sai trong khoảng 3 kJ/mol. Bây giờ đến trường hợp kia.

::: derivation der:cjg-extra-stability (Cặp liên hợp nằm thấp hơn bao nhiêu) {lean="none: một tổng của các lượng nhiệt đo được"}
Gọi $q_1 > 0$ là nhiệt mà một liên kết đôi ở đầu mạch cho khi nhận hydrogen, và $q_2$ là nhiệt mà diene cho với cả hai liên kết của mình. Hãy tưởng tượng một diene thứ hai, trong đó hai liên kết không cảm thấy nhau. Nó sẽ cho $2q_1$. Cả hai diene đều kết thúc ở cùng một alkane, nên hai cú rơi kết thúc ở cùng một độ cao. Diene có cú rơi ngắn hơn đã bắt đầu thấp hơn, và hiệu là
$$ E_\mathrm{conj} = 2q_1 - q_2. $$ {#eq:cjg-extra}

Đây là định luật Hess và không có gì hơn (@law:hea-hess). Giả định duy nhất là diene tưởng tượng. Không ai cho nó vào bình được, vì vậy con số phụ thuộc vào alkene mà bạn chọn để lấy $q_1$.
:::

::: example ex:cjg-fifteen
**Mười lăm kilôjun.** *Buta-1,3-diene có nhiệt tạo thành +108,8 kJ/mol, but-1-ene −0,6 và butane −125,6 [@linstrom2026]. Diene nằm thấp hơn hai liên kết đôi riêng rẽ bao nhiêu?*

*Lời giải.* Nhiệt của các phản ứng với hydrogen là
$$ q_1 = \qty{-0.6}{} + \qty{125.6}{} = \qty{125.0}{kJ/mol}, \qquad q_2 = \qty{108.8}{} + \qty{125.6}{} = \qty{234.4}{kJ/mol}. $$
Theo @eq:cjg-extra,
$$ E_\mathrm{conj} = 2 \times \qty{125.0}{} - \qty{234.4}{} = \qty{15.6}{kJ/mol}. $$

*Kiểm tra.* Con số dương, vậy diene nằm thấp hơn, như ta đã nghĩ. So với 234 kJ/mol của cả cú rơi thì nó nhỏ, khoảng 7 %. Một phép so sánh đúng đến 3 kJ/mol vẫn nhìn thấy nó.
:::

@fig:cjg-diene-heats đặt hai cú rơi cạnh nhau.

::: figure fig:cjg-diene-heats {fig=o1-11-diene-heats width=1}
Cú rơi của hai liên kết đôi riêng rẽ, và cú rơi đo được của buta-1,3-diene. Diene bắt đầu thấp hơn 15,6 kJ/mol.
:::

Một con số dựa trên một hiệu nhỏ duy nhất thì nên được thử lại bằng cách thứ hai. Hãy lấy các hexadiene. Hexa-1,5-diene có hai liên kết đôi ở hai đầu, cách xa nhau. Trong hexa-2,4-diene chúng liên hợp, và cả hai đều ở bên trong mạch. Nhiệt tạo thành đo được là 85 và 44 kJ/mol, mỗi số đúng đến 2 [@linstrom2026]. Chất liên hợp nằm thấp hơn 41 kJ/mol. Có phải chỉ do sự liên hợp không? Không, vì một liên kết đôi bên trong mạch bao giờ cũng nằm thấp hơn một liên kết ở đầu mạch. Với các butene thì phần này là 10,2 kJ/mol, và ở đây nó được tính hai lần. Vậy bạn chờ đợi $2 \times 10{,}2 + 15{,}6 = 36$ kJ/mol. Giá trị đo được là 41, với độ không đảm bảo khoảng 3, lớn hơn một chút, nhưng bức tranh vẫn đứng vững.

## Một đám mây dài {#sec:cjg-cloud}

15,6 kJ/mol ấy từ đâu ra? Trong buta-1,3-diene, mỗi nguyên tử trong bốn nguyên tử carbon có một orbital p. Cả bốn orbital đứng ngang mặt phẳng phân tử, cạnh nhau. Nguyên tử thứ hai và nguyên tử thứ ba cũng là láng giềng, dù bạn chỉ vẽ một liên kết đơn giữa chúng. Vì vậy các cặp electron không bị nhốt giữa hai nguyên tử (@fig:cjg-one-long-cloud).

::: figure fig:cjg-one-long-cloud {fig=o1-11-one-long-cloud width=1}
Hai mức đầy của các electron pi trong buta-1,3-diene, vẽ bằng một mô hình đơn giản. Ở mức thấp nhất, một đám mây duy nhất nằm trên cả bốn nguyên tử carbon. Ở mức kế tiếp, đám mây bị ngắt ở giữa.
:::

@fig:cjg-one-long-cloud cho thấy hai mức chứa bốn electron. Ở mức thấp hơn, đám mây phủ cả bốn nguyên tử mà không bị ngắt. Một electron có nhiều chỗ hơn thì nằm thấp hơn, và ở đây hai electron có nhiều chỗ hơn trong ethene. Đó là phần được lợi. Ở mức trên có một chỗ ngắt ở giữa, và mức này lấy lại một phần của cái lợi ấy. Vì vậy liên kết ở giữa hơn một liên kết đơn một chút, và vẫn kém một liên kết đôi rất nhiều.

Bạn thấy được điều này ở các độ dài. Liên kết ở giữa dài 147,6 pm, còn liên kết đơn trong ethane dài 153,6 pm. Hai liên kết ngoài là liên kết đôi như của ethene [@nistgeometry2022]. Trong @fig:cjg-middle-bond bạn thấy liên kết ở giữa đã dời đi bao xa. Đó là một phần nhỏ của con đường. Một phần khác của sự co ngắn không liên quan gì đến đám mây: nguyên tử có ba bạn giữ mỗi bạn gần hơn nguyên tử có bốn bạn.

::: figure fig:cjg-middle-bond {fig=o1-11-middle-bond-shorter width=1}
Độ dài đo được của các liên kết giữa các nguyên tử carbon, tính bằng picômét.
:::

Sự xen phủ có giá của nó. Các orbital p phải đứng cạnh nhau, vì vậy phân tử phẳng có năng lượng thấp nhất. Hãy xoay liên kết ở giữa trong @fig:cjg-diene-turns và theo dõi đám mây. Ở 180° và ở 0° nó còn nguyên. Ở 90° hai nửa đứng vuông góc, và bạn có hai alkene, mỗi alkene với đám mây riêng.

::: figure fig:cjg-diene-turns {fig=o1-11-diene-turns width=1 interactive=diene-turns}
Liên kết ở giữa của buta-1,3-diene ở ba góc. Ở 180° mạch là một đường gấp khúc phẳng, và ở 0° là một cái móc phẳng. Ở 90° đám mây dài bị ngắt.
:::

## Một điện tích ở hai chỗ {#sec:cjg-two-places}

Bây giờ một ion hydrogen từ hydrogen bromide đến với buta-1,3-diene. Nó đến nguyên tử carbon nào? Nếu nó đến một trong hai nguyên tử ở giữa, điện tích dương sẽ còn lại ở đầu mạch, chỉ có một láng giềng carbon. Liên kết đôi kia không giúp được. Nếu nó đến đầu mút, điện tích ở trên nguyên tử ngay cạnh liên kết đôi kia. Cặp electron của liên kết đôi ấy có thể ngả sang, và khi đó điện tích ở đầu xa. @fig:cjg-two-places có cả hai hình vẽ.

::: figure fig:cjg-two-places {fig=o1-11-charge-in-two-places width=1}
Buta-1,3-diene nhận một ion hydrogen ở đầu mút. Cation sinh ra có hai hình vẽ. Trong một hình, dấu cộng ở nguyên tử carbon thứ hai, trong hình kia ở nguyên tử thứ tư.
:::

::: definition def:cjg-allylic (Vị trí allyl) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chỗ ngay cạnh một liên kết đôi, trên một nguyên tử carbon không thuộc liên kết đôi ấy, là **ở vị trí allyl**. Trong một cation allyl, điện tích dương trải ra trên hai đầu của một dãy ba nguyên tử carbon.
:::

Mũi tên giữa hai hình vẽ là $\leftrightarrow$ (@def:arr-resonance-arrow). Nó không nói rằng điện tích nhảy qua nhảy lại. Chỉ có một ion với một đám mây trên ba nguyên tử, và mỗi đầu trong hai đầu đều thiếu một phần của một cặp electron. Một hình vẽ không cho thấy điều này được, nên ta vẽ hai hình.

Và bây giờ bạn thấy rắc rối đang đến. Có một ion bromide ở gần, và nó tìm một chỗ nghèo electron. Cation này có hai chỗ như thế.

::: check chk:cjg-dienes
1. Hãy xếp ba hexadiene trong @fig:cjg-check-dienes từ chất cao nhất đến chất thấp nhất.
2. Trong penta-1,2-diene, hai liên kết đôi chung một nguyên tử carbon. Hãy nghĩ đến @fig:cjg-two-clouds. Hai đám mây của chúng có tạo thành một đám mây dài không?
3. Hexa-1,3,5-triene nhận ba phân tử hydrogen. Nhiệt sẽ nhiều hơn hay ít hơn $3 \times 125{,}0 = 375$ kJ/mol?
4. Một ion hydrogen đến nguyên tử carbon thứ hai của hexa-2,4-diene. Khi đó điện tích dương ở trên hai nguyên tử carbon nào?
:::

::: figure fig:cjg-check-dienes {fig=o1-11-check-more-stable-diene width=1}
Ba hexadiene cho câu 1.
:::
