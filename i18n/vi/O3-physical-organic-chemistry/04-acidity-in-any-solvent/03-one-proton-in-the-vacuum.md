---
title: Một proton trong chân không
source: content/O3-physical-organic-chemistry/04-acidity-in-any-solvent/03-one-proton-in-the-vacuum.md
source_hash: dd48cdd2
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã đổi dung môi một lần, và các con số dời đi tới mười bốn luỹ thừa của mười. Vậy *tự nó* thì một acid mạnh đến đâu? Chỉ có một cách thành thật để biết: bỏ hết mọi dung môi. Một phân tử, một chân không tốt, và một cỗ máy giữ được ion bằng điện trường và từ trường. Nghe như một thí nghiệm tưởng tượng, nhưng các bảng của NIST đầy những giá trị như thế [@linstrom2026].

## Một cái giá không có người đón {#sec:sup-gas}

::: definition def:sup-gas-phase-acidity (Độ acid trong pha khí) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ acid trong pha khí** của một acid HA là năng lượng cần cho
$$ \ce{HA} \longrightarrow \ce{H+} + \ce{A-} $$ {#eq:sup-gas}
khi cả ba là những hạt riêng lẻ trong một chất khí. Viết dưới dạng nhiệt ở 298 K thì kí hiệu là $\Delta H_\mathrm{acid}$, viết dưới dạng năng lượng Gibbs thì là $\Delta G_\mathrm{acid}$. Giá trị *lớn* nghĩa là acid *yếu*.
:::

Trong phương trình này, proton không có ai đón. Trong nước thì bao giờ cũng có một phân tử đón nó (@sec:pro-never-alone). Ở đây không ai nhận nó. Vì vậy cái giá rất cao.

::: figure fig:sup-vacuum {fig=o3-04-proton-in-a-vacuum width=1}
Lấy một proton đi thì tốn bao nhiêu, trong nước và trong pha khí, trên cùng một thang. Các cột cho nước là năng lượng Gibbs ứng với p$K_\mathrm{a}$. Trong pha khí, ngay cả hydrogen iodide cũng phải trả 1315 kJ/mol.
:::

Trong nước, proton của methanol tốn $15{,}5 \times 5{,}71 = 88$ kJ/mol. Trong pha khí nó tốn 1597 ± 8 kJ/mol. Con số ấy gấp khoảng bốn lần cái giá phải trả để bẻ liên kết của HCl thành hai nguyên tử. Giờ thì đã rõ vì sao khí HCl là một chất khí gồm những phân tử nguyên vẹn và chẳng phải là acid gì cả. Nếu bạn cứ đòi một p$K_\mathrm{a}$ của methanol trong chân không thì bạn cần năng lượng Gibbs của bước này, 1573 kJ/mol (@sec:sup-cycle dùng nó), và kết quả sẽ là khoảng 276. Không ai viết những con số như thế, nên pha khí có một cái thang tính bằng kJ/mol.

| Acid | $\Delta H_\mathrm{acid}$, kJ/mol | Acid | $\Delta H_\mathrm{acid}$, kJ/mol |
| ------------------------ | ------------ | ------------------------ | ------------ |
| benzoic acid | 1423 ± 9 | *tert*-butanol | 1568 ± 4 |
| benzenethiol | 1424 ± 9 | 2-propanol | 1569 ± 4 |
| acetic acid | 1457 ± 6 | ethanol | 1587 ± 4 |
| phenol | 1462 ± 10 | methanol | 1597 ± 8 |
| cyclopentadiene | 1481 ± 9 | toluene | 1600 ± 2 |
| 2,2,2-trifluoroethanol | 1513 ± 10 | nước | 1635 |

Các giá trị lấy từ NIST [@linstrom2026], riêng giá trị của nước lấy từ các bảng của Reich [@reich2024].

::: figure fig:sup-gas-ladder {fig=o3-04-gas-ladder width=1}
Bảy acid trong pha khí. Acid tốt nhất đứng dưới cùng. Hãy tìm ba alcohol, rồi nhìn xem ai đứng cạnh methanol.
:::

## Ba điều bất ngờ {#sec:sup-surprises}

- *Các alcohol đứng theo thứ tự ngược lại.* *tert*-Butanol, 2-propanol, ethanol, methanol. Càng nhiều nguyên tử carbon thì acid càng tốt.
- *Toluene là acid tốt ngang methanol.* Hai giá trị 1600 ± 2 và 1597 ± 8 bằng nhau trong phạm vi sai số. Trong nước, giữa chúng là 25 luỹ thừa của mười. Đầu chương đã nhờ bạn đoán điều này. Bạn có đoán không?
- *Nước là acid kém nhất trong mười hai acid.* Trong chất lỏng của chính mình, nước đứng trước methanol. Trong pha khí, đến toluene cũng cho proton đi với giá rẻ hơn. Một phân tử nước cần những phân tử nước khác thì mới là acid mà bạn quen biết.

Còn cái lí do cũ, rằng các nhóm methyl đẩy electron về phía nguyên tử oxygen và làm anion khó chịu hơn thì sao? Nó dự đoán pha khí có *đúng* thứ tự như trong nước, vì một cú đẩy ở bên trong phân tử không hỏi phân tử đang ở đâu. Pha khí thì có thứ tự ngược lại. Vậy số liệu loại bỏ lí do này trong vai lí do chính. Điều đó không có nghĩa là các nhóm methyl chẳng làm gì. Nó có nghĩa là có một thứ khác mạnh hơn.

## Vì sao anion to thì tốt hơn {#sec:sup-bigger}

Anion ở trong một chất lỏng thì dựa được vào hàng xóm. Trong pha khí, nó chỉ có chính mình.

::: figure fig:sup-bigger {fig=o3-04-bigger-alkyl-spreads-charge width=1}
Methoxide và anion của *tert*-butanol trong pha khí. Dấu trừ đẩy các đám mây electron của liên kết C−H và C−C ra xa mình một chút. Ở gần đó càng nhiều đám mây thì chúng cùng nhường được càng nhiều, và anion nằm càng thấp.
:::

Dấu trừ trên nguyên tử oxygen đẩy mọi đám mây electron quanh nó. Các đám mây nhường đi một chút, và phía xa của chúng giàu electron thêm. Bằng cách ấy, mỗi nhóm ở gần điện tích gánh đỡ một phần sức nặng. Một đám mây nhường dễ đến đâu là độ phân cực hoá của nó (bạn sẽ gặp lại chữ này trong Q1), và một nhóm lớn có nhiều hơn một nhóm nhỏ (@fig:sup-bigger). Nguyên tử hydrogen thì gần như không có. Vì vậy anion của *tert*-butanol, với ba nhóm methyl, dễ chịu hơn methoxide, còn anion của nước, với một nguyên tử hydrogen, khó chịu nhất.

Dấu trừ trên anion của toluene nằm ở carbon, một chỗ ở tồi. Nhưng nó trải vào cái vòng, mà cái vòng thì lớn và mềm. Hai điều ấy gộp lại đưa toluene lên ngang methanol.

## Cân một proton khi chẳng có ai xung quanh {#sec:sup-how-measured}

Không có bình thì đo 1597 kJ/mol bằng cách nào? Người ta không đo thẳng ra nó. Người ta để hai acid giành nhau một proton.

::: figure fig:sup-build {fig=o3-04-how-the-gas-ladder-is-built width=1}
Hai anion và một proton trong một cái bẫy. Cuối cùng, hỗn hợp cho thấy ai giữ proton chặt hơn, và chặt hơn bao nhiêu. Nhiều cặp như thế nối thành một chuỗi, và một đầu của chuỗi được buộc vào một acid có giá trị suy ra từ những số liệu khác.
:::

Hãy đưa anion $\ce{B-}$ và acid AH vào bẫy. Proton đi sang rồi lại đi về,
$$ \ce{AH + B- <=> BH + A-}, $$ {#eq:sup-compete}
và sau một thời gian, máy đếm các ion. Tỉ số của chúng là một hằng số cân bằng, và hằng số ấy cho $\Delta G$, tức là *hiệu* của hai acid. Phần lớn các giá trị trong bảng đến từ những hiệu như thế [@linstrom2026]. Một cặp cho một bậc thang, và nhiều cặp cho một cái thang. Nhưng cái thang còn lơ lửng trên không cho đến khi có một bậc được buộc xuống đất. Để làm việc đó, người ta lấy một acid có giá trị từ một loại thí nghiệm khác, chẳng hạn HCl (Mục 4.4).

Điều này đem lại một kết quả có ích về sai số. Nếu cái bậc được buộc lệch đi 8 kJ/mol thì mọi bậc đều lệch đi đúng 8 ấy. Khoảng cách giữa hai bậc của cùng một bài báo thì không đổi. Về bốn alcohol, có ba bài báo cho đủ cả thang, và từ methanol xuống *tert*-butanol, chúng cho 23, 29 và 26 kJ/mol. Vậy các giá trị tuyệt đối chỉ biết được trong khoảng 4 đến 10 kJ/mol, thế mà không ai nghi ngờ thứ tự.

::: figure fig:sup-errors {fig=o3-04-error-bars-of-the-ladder width=1}
Cái thang của pha khí với các sai số. Ở chỗ hai thanh chồng lên nhau, bảng này không nói được acid nào mạnh hơn.
:::

::: example ex:sup-phenol-and-acetic (Phenol và giấm)
*Trong nước, acetic acid có 4,76 và phenol có 9,99. Trong pha khí, chúng có 1457 ± 6 và 1462 ± 10 kJ/mol. Acid nào mạnh hơn?*

*Lời giải.* Trong nước thì đó là acetic acid, hơn 5,23 đơn vị. Đó là một thừa số 170 000, hay 29,9 kJ/mol. Trong pha khí, hiệu là 5 kJ/mol. Sai số của hiệu là $\sqrt{6^2 + 10^2} = 12$ kJ/mol. Một hiệu 5 ± 12 không có dấu nào đáng tin. Hai acid *bằng nhau trong phạm vi sai số*.

*Điều đó có nghĩa gì.* Acetate có dấu trừ trên hai nguyên tử oxygen, còn phenoxide có nó trên một nguyên tử oxygen và một cái vòng. Tự chúng thì hai bên tốt như nhau. Nước phá thế hoà. Nó giữ được hai nguyên tử oxygen bằng các liên kết hydrogen, và chẳng giúp được mấy cho các nguyên tử carbon của một cái vòng.
:::

::: figure fig:sup-check-gas {fig=o3-04-check-gas-or-water width=1}
Ba cái thang không ghi tên, cho @chk:sup-gas. Một cái là nước, một cái là DMSO, và một cái là pha khí.
:::

::: check chk:sup-gas
1. Trong @fig:sup-check-gas, cái thang nào ứng với môi trường nào? Bạn tìm ra bằng cách nào?
2. "$\Delta H_\mathrm{acid}$ của methane là 1744 kJ/mol, vậy methane là một acid mạnh." Sai ở đâu?
3. Bạn đặt 1-propanol vào chỗ nào trên cái thang của pha khí? Hãy cho hai con số mà nó phải nằm ở giữa.
4. Một trường hợp bịa ra: hai bài báo cho 1451 ± 9 và 1462 ± 10 với hai acid. Bài thứ ba để cả hai acid trong một cái bẫy, và ở đó acid thứ nhất tốt hơn 11 ± 1. Bây giờ bạn biết thêm điều gì mà trước đó bạn chưa biết?
:::
