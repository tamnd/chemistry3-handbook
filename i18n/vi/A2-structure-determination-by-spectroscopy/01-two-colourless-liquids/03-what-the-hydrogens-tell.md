---
title: Hydrogen kể điều gì
source: content/A2-structure-determination-by-spectroscopy/01-two-colourless-liquids/03-what-the-hydrogens-tell.md
source_hash: afd1cb43
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một công thức và chưa có hình vẽ nào. Trước khi vẽ bừa, hãy để công thức lên tiếng thêm một lần. Nó biết đôi điều về hình dạng. Trong Tập F4 bạn đã gặp phép đếm này lần đầu (@sec:ske-costs-two). Ở đây nó thành công cụ đầu tiên của mọi vụ án, nên ta xem lại nó, và xem từ một phía khác.

## Hydrogen ra đi từng cặp {#sec:clu-pairs}

Ba nguyên tử carbon trong một mạch có chỗ cho tám nguyên tử hydrogen: propane, $\ce{C3H8}$. Bây giờ hãy lấy đi hai hydrogen, mỗi đầu một cái, rồi nối hai đầu lại. Bạn có một vòng, $\ce{C3H6}$. Hoặc lấy chúng từ hai carbon láng giềng, rồi đặt liên kết thứ hai vào giữa hai carbon ấy. Bạn có một liên kết đôi, và lại là $\ce{C3H6}$ (@fig:clu-pairs).

::: figure fig:clu-pairs {fig=a2-01-pairs-of-hydrogen width=1}
Hai hydrogen ra đi, và hai nguyên tử carbon mỗi bên có một tay rảnh. Khi hai tay ấy nắm lấy nhau, bạn được một vòng hoặc một liên kết đôi. Công thức thì như nhau.
:::

Toàn bộ ý tưởng chỉ có thế. Mỗi vòng tốn hai hydrogen, và mỗi liên kết thứ hai hay thứ ba giữa hai nguyên tử cũng tốn hai. Nếu biết phân tử chứa được nhiều nhất bao nhiêu hydrogen, bạn đếm được còn thiếu bao nhiêu cặp. [[degree-of-unsaturation|Độ bất bão hoà]] $D$ chính là số ấy: số vòng cộng với số liên kết thêm (@def:ske-unsaturation).

## Đếm móc {#sec:clu-count-ends}

Trong F4, ta đã dựng phân tử lên từng nguyên tử một. Có một con đường ngắn hơn. Hãy hình dung mỗi nguyên tử là một viên bi nhỏ có móc. Carbon có bốn móc, nitơ ba, oxygen hai, còn hydrogen và các halogen có một. Một liên kết là hai cái móc móc vào nhau. Vậy số liên kết bằng một nửa số móc, và bạn biết nó trước cả khi biết nguyên tử nào là láng giềng của nguyên tử nào (@fig:clu-hooks).

::: figure fig:clu-hooks {fig=a2-01-count-the-ends width=1}
Các móc của $\ce{C3H6O}$: có 20 móc, vậy có 10 liên kết. Muốn giữ mười viên bi lại với nhau, bạn cần chín. Còn dư một liên kết, và nó làm thành một vòng hoặc một liên kết thứ hai.
:::

::: theorem thm:clu-count (Số vòng và liên kết đôi từ công thức) {lean="none: Lean đã kiểm tra phép đếm này ở Tập F4, der:ske-unsaturation, còn ở đây chúng tôi chứng minh lại bằng lời"}
Một phân tử liền một khối có $C$ nguyên tử carbon, $N$ nitơ, $O$ oxygen, $H$ hydrogen và $X$ halogen, và mỗi nguyên tử có đúng số liên kết thường gặp của nó: bốn, ba, hai, một và một. Khi đó số vòng cộng với số liên kết thêm của phân tử là
$$ D = \frac{2C + 2 + N - H - X}{2}. $$ {#eq:clu-count}
:::

::: derivation der:clu-count (Vì sao phép đếm đúng)
1. *Tất cả các móc.* Các nguyên tử có tổng cộng $4C + 3N + 2O + H + X$ móc. Không móc nào để trống, và mỗi liên kết dùng hai móc. Vậy có
$$ B = \tfrac12\,(4C + 3N + 2O + H + X) $$
liên kết, trong đó một liên kết đôi tính là hai.

2. *Những liên kết giữ phân tử thành một khối.* Hãy đặt $A$ nguyên tử lên bàn, với $A = C + N + O + H + X$. Liên kết đầu tiên nối hai nguyên tử. Mỗi nguyên tử tiếp theo cần một liên kết để nối vào phần đã có. Vậy $A - 1$ liên kết là đủ để làm thành một khối, và ít hơn thì nó rời ra.

3. *Những liên kết còn dư.* Có $B - (A - 1)$ liên kết như thế. Khi bạn đặt một liên kết dư vào, hai nguyên tử của nó vốn đã thuộc về khối. Nếu chúng là láng giềng, nó thành liên kết thứ hai hoặc thứ ba giữa chúng. Nếu không, nó khép lại một vòng. Cả hai trường hợp đều góp một vào $D$.

4. *Tổng.* $D = B - A + 1$. Mỗi nguyên tử carbon góp $2 - 1 = 1$, nitơ góp $\tfrac32 - 1 = \tfrac12$, oxygen $1 - 1 = 0$, hydrogen và các halogen $\tfrac12 - 1 = -\tfrac12$. Cùng với số 1 cuối, ta có @eq:clu-count.
:::

Hãy nhìn oxygen ở bước 4. Nó không góp gì. Một nguyên tử oxygen có hai móc, nên nó chen được vào giữa bất kì liên kết nào mà không làm thay đổi gì cho những nguyên tử khác. Vì thế trong công thức tính không có $O$.

Bạn có thể thử trong @fig:clu-builder. Mỗi lần hãy đổi một con số, và xem số nào làm $D$ thay đổi, số nào không.

::: figure fig:clu-builder {fig=a2-01-unsaturation-builder interactive=unsaturation-builder width=1}
Phép đếm đang làm việc. Hãy chọn số nguyên tử. Khi đáp số là một số có nửa, như 3,5, không có phân tử nào mang công thức ấy mà mọi electron đều ghép đôi.
:::

::: example ex:clu-five-formulas (Năm công thức)
*Hai cái chai.* $\ce{C3H6O}$: $D = (6 + 2 - 6)/2 = 1$. Một vòng hoặc một liên kết đôi, chứ không phải cả hai.

*Benzene.* $\ce{C6H6}$: $D = (12 + 2 - 6)/2 = 4$. Một vòng và ba liên kết đôi.

*Carvone, có mùi hạt caraway hoặc mùi bạc hà lục.* $\ce{C10H14O}$: $D = (20 + 2 - 14)/2 = 4$. Lại là 4, mà trong đó không có vòng benzene: một vòng, hai C=C và một C=O.

*Một chất có nitơ.* $\ce{C12H11NO}$: $D = (24 + 2 + 1 - 11)/2 = 8$. Nitơ thêm một chỗ cho hydrogen, nên nó mang dấu cộng.

*Một chất có chlorine (clo).* $\ce{C2H2Cl2}$: $D = (4 + 2 - 2 - 2)/2 = 1$. Mỗi chlorine đứng ở chỗ mà một hydrogen có thể đứng.
:::

## Số bốn có thể là gì {#sec:clu-four-means}

Gặp một công thức có $D = 4$ và từ sáu nguyên tử carbon trở lên, nhà hoá học nghĩ ngay đến benzene. Phỏng đoán đầu tiên ấy tốt. Nhưng nó không phải là manh mối, vì chưa có gì bị gạch bỏ. @fig:clu-eight có tám phân tử với $D = 4$.

::: figure fig:clu-eight {fig=a2-01-eight-of-four width=1}
Tám phân tử có $D = 4$. Ba phân tử có vòng benzene. Pyridine có vòng cùng kiểu nhưng có một nitơ ở trong, còn bốn phân tử kia không có gì giống thế.
:::

Maltol có mùi caramel, và uracil là một trong bốn chữ cái của RNA. Butadiyne là một thanh gồm bốn nguyên tử carbon với hai liên kết ba, nó không có vòng và cũng không có liên kết đôi nào. Vậy $D$ là một tổng. Nó nói cho bạn có bao nhiêu thứ phải tìm, và không bao giờ nói đó là những thứ gì.

## Nửa cái vòng {#sec:clu-half}

Thỉnh thoảng phép đếm cho ra một *số có nửa*, chẳng hạn 3,5. Không có nửa cái vòng nào cả, vậy có gì đó không ổn ở công thức hoặc ở số liên kết thường gặp. F4 kể ra ba nguyên nhân (@sec:ske-half): viết nhầm, một ion, hoặc một phân tử có electron không ghép đôi. Trong tập này, trường hợp thứ ba xuất hiện nhiều. Máy đo phổ khối lượng tạo ra những thứ như thế suốt ngày, và Chương 2 cần đến con số có một nửa như một công cụ.

::: check chk:clu-rings
@fig:clu-check-rings có năm khung.

1. Đọc $D$ từ mỗi hình: đếm số vòng và số liên kết thêm.
2. Viết năm công thức rồi tính $D$ từ chúng. Hai cách có khớp nhau không?
3. Hai khung nào trong năm khung có cùng công thức?
4. Một người bạn viết $\ce{C7H9}$ cho một khung trong số đó. Làm sao bạn thấy ngay là sai?
:::

::: figure fig:clu-check-rings {fig=a2-01-check-rings width=1}
Cho phần tự kiểm tra. Năm phân tử, không có tên và không có công thức.
:::
