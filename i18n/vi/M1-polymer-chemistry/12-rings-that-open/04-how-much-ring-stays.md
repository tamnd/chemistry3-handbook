---
title: Còn lại bao nhiêu vòng?
source: content/M1-polymer-chemistry/12-rings-that-open/04-how-much-ring-stays.md
source_hash: fcab3f90
translator: agent:vi-2026-12
reviewed_by: ""
---

Không gì rời đi, nên cũng không bơm được gì ra. Như thế chỉ có lợi thôi sao? Ở Chương 4 chiếc bơm là một thứ phiền phức, nhưng nó cũng là một đòn bẩy. Ở đây trong bình có mạch và có vòng, và chúng tự dàn xếp với nhau. Lúc nào cũng còn thừa lại một số vòng. Bao nhiêu?

## Vẫn định luật của styrene {#sec:rop-same-law}

::: derivation der:rop-ring-left (Phần còn lại của vòng) {lean="none: hai phương trình đã biết được đặt bằng nhau"}
Một mạch có $n$ vòng trong nó nhận thêm một vòng, và bước này đi lui được:
$$ \text{mạch}_n + \text{vòng} \rightleftharpoons \text{mạch}_{n+1}. $$
Khi cân bằng, hằng số là
$$ K = \frac{[\text{mạch}_{n+1}]}{[\text{mạch}_n]\,[\mathrm{M}]_\mathrm{eq}}. $$
Với mạch dài, số mạch có $n$ vòng gần bằng số mạch có $n+1$ vòng. Hai số ấy triệt tiêu nhau, và $K = 1/[\mathrm{M}]_\mathrm{eq}$, với nồng độ tính bằng mol/L. Bây giờ hãy đưa vào $\ln K = -\Delta H/(RT) + \Delta S/R$, trong đó $\Delta S$ là của 1 mol/L:
$$ \ln [\mathrm{M}]_\mathrm{eq} = \frac{\Delta H}{RT} - \frac{\Delta S}{R}. $$ {#eq:rop-ring-left}
Đây lại là @eq:cei-monomer-left, chỉ khác là tính từ 1 mol/L chứ không phải từ chất lỏng nguyên chất. Cách suy ra này không hề hỏi monomer có một liên kết đôi hay một chiếc vòng.
:::

Vậy cái trần của Chương 8 đi theo sang đây mà không cần ý nghĩ mới nào: đó là nhiệt độ mà ở đó $[\mathrm{M}]_\mathrm{eq}$ bằng nồng độ bạn đang có. Cái khác là độ lớn của các con số. Liên kết đôi toả nhiều nhiệt và mất nhiều tự do. Vòng toả ít và mất ít. Thương của chúng có thể vẫn thế.

::: figure fig:rop-ring-left {fig=m1-12-ring-left-against-heat width=1}
Lượng vòng còn lại khi cân bằng, với δ-valerolactone và γ-butyrolactone, tính bằng @eq:rop-ring-left từ nhiệt và entropy đo được [@olsen2016thermodynamic] [@monomerdesign2025]. Phía trên đường nét đứt của 1 mol/L, một dung dịch 1 mol/L không tạo thành mạch dài.
:::

::: example ex:rop-valerolactone (Một vòng sáu ở hai nhiệt độ)
**Cái gì còn lại trong bình.** *Với δ-valerolactone, $\Delta H = \qty{-12.2}{kJ/mol}$ và $\Delta S = \qty{-28.6}{}\ \text{J/(mol K)}$ ở 1 mol/L [@olsen2016thermodynamic]. Còn lại bao nhiêu vòng ở 25 °C và ở 120 °C, nếu bắt đầu với 1 mol/L? Và với 5 mol/L ở 25 °C?*

*Lời giải.* Ở 298 K
$$ \ln [\mathrm{M}]_\mathrm{eq} = \frac{-12200}{\qty{8.314}{} \times \qty{298.15}{}} + \frac{\qty{28.6}{}}{\qty{8.314}{}} = -\qty{4.92}{} + \qty{3.44}{} = -\qty{1.48}{}, $$
nên $[\mathrm{M}]_\mathrm{eq} = \qty{0.23}{mol/L}$. Trong 1 mol/L có 77 phần trăm nằm trong mạch. Ở 393 K, tổng ấy là $-3{,}73 + 3{,}44 = -0{,}29$ và còn lại 0,75 mol/L. Chỉ 25 phần trăm nằm trong mạch.

Với 5 mol/L ở 25 °C thì vẫn còn lại 0,23 mol/L, vì phương trình không biết lúc đầu có bao nhiêu. Bây giờ 95 phần trăm nằm trong mạch.

*Kiểm tra.* Ở 1 mol/L, cái trần là $12200/28{,}6 = \qty{427}{K}$, tức 153 °C. Bài báo ghi 155 °C.
:::

Hãy làm như thế với γ-butyrolactone, với −5,4 kJ/mol và −39,6 J/(mol K), và bạn được 13 mol/L ở 25 °C. Chất lỏng nguyên chất cũng chỉ chứa được chừng ấy. Vậy ở nhiệt độ phòng chiếc vòng này đứng đúng ở cái trần của nó, dù chẳng có dung môi nào. Một giá trị đo được với chất lỏng nguyên chất là 22 °C [@cederholm2022lactide]. Chẳng trách người ta gọi nó là chiếc vòng không polymer hoá được! Họ đã thử ở sai nhiệt độ.

## Dung môi cũng về phe {#sec:rop-solvent}

Ở Chương 8, dung môi chỉ làm một việc: nó làm monomer loãng đi. Năm 2022 một nhóm ở Stockholm tìm cái trần của lactide (lactit) trong năm dung môi, với cùng nồng độ 0,5 mol/L ở mỗi dung môi [@cederholm2022lactide]. Nếu dung môi chỉ chiếm chỗ thì mọi cái trần phải bằng nhau.

::: figure fig:rop-solvent {fig=m1-12-solvent-moves-the-ceiling width=1}
Trần của L-lactide ở 0,5 mol/L trong ba dung môi, từ những đường thẳng qua các điểm đo [@cederholm2022lactide].
:::

Chúng cách nhau hơn 200 độ.

::: example ex:rop-solvent (Dung môi trả cái gì)
**Hai đường thẳng, hai cái trần.** *Nhóm này giữ các mạch sống ở bốn nhiệt độ và đo lượng vòng còn lại. Độ dốc của đường thẳng cho nhiệt, như ở Chương 8. Trong dimethylformamide (đimetylfomamit) nó là −17 kJ/mol, với −43 J/(mol K) cho sự tự do. Trong chlorobenzene (clobenzen) nó là −21 kJ/mol, với −34. Cả hai entropy là của 0,5 mol/L. Bốn con số này đứng trong Hình 4 của bài báo [@cederholm2022lactide]. Hãy tính hai cái trần. Nhiệt hay sự tự do làm nên khác biệt?*

*Lời giải.* $17000/43 = \qty{395}{K}$ và $21000/34 = \qty{618}{K}$, tức 122 và 345 °C. Bài báo ghi 119 và 343 °C, từ những con số chưa làm tròn. Tính bằng kelvin, cái trần thứ hai gấp 1,56 lần cái thứ nhất. Nhiệt cho hệ số $21/17 = 1{,}24$, và sự tự do mất đi cho $43/34 = 1{,}26$. Mỗi bên làm một nửa.

*Kiểm tra.* Vì sao trong dimethylformamide nhiệt lại nhỏ hơn? Đó là một dung môi phân cực có một nhóm C=O. Nó giữ chiếc vòng tự do rất tốt, tốt hơn là giữ mạch. Khi vòng đi vào mạch, mối giữ này phải bỏ đi, và cái giá ấy bị trừ vào nhiệt. Nhưng hãy cẩn thận với phần của sự tự do. Bằng một mô hình trên máy tính, các tác giả thấy rằng phần này lẽ ra gần như nhau trong mọi dung môi. Và trong chlorobenzene, bình ấm nhất chỉ ở 125 °C, như bảng thứ ba của tệp kèm theo cho biết. Cái trần nằm cao hơn đó hơn 200 độ, ở nơi mà đường thẳng chỉ được kéo dài thêm.
:::

Các tác giả nói điều đó bằng ba chữ tiếng Anh: "like recycles like", chất giống nhau tái chế nhau. Một dung môi giống chiếc vòng thì gọi được chiếc vòng ra khỏi mạch.

::: pitfall pit:rop-ceiling-needs-three (Một cái trần cần ba điều đi kèm)
"Trần của polylactide là 343 °C" mới là nửa câu. Câu đủ thì nói: ở 0,5 mol/L, trong chlorobenzene. Với chất nóng chảy nguyên chất, cũng bài báo ấy nêu một cái trần trên 600 °C. Không mạch polylactide nào sống được đến nhiệt độ ấy, vì nó đã tan rã từ lâu theo những cách khác. Vậy lúc nào cũng hãy nói monomer, nồng độ và dung môi.
:::

## Trở về chiếc vòng {#sec:rop-back-to-the-ring}

Một cái trần thấp đem lại cho bạn điều gì? Một đường về. Nhóm ấy lấy polylactide (polilactit), trong một dung môi thích chiếc vòng, và đưa nó lên trên trần. Có một chất xúc tác ở đó, vì không có đầu đang sống thì không gì xảy ra (@law:cei-needs-an-active-end). Sau một giờ ở 140 °C, 96 phần trăm của nó lại là vòng, và sau hai giờ là 98 phần trăm.

::: figure fig:rop-back {fig=m1-12-back-to-the-ring width=1}
Polylactide trở về lactide ở 140 °C, các điểm đo được [@cederholm2022lactide]. Đường bên dưới là phần các vòng đã trở thành *meso*, chiếc vòng có một tay sai.
:::

Hãy nhìn cả đường bên dưới nữa. Tay của các đơn vị sống sót gần như trọn vẹn qua tất cả. Vì thế chiếc vòng trở về lại thành được một mạch tạo tinh thể. Và khi người ta lấy những mạch có đầu OH đã bị đóng, chúng giữ nguyên. Các vòng rời đi từng cái một từ đầu OH. Đó lại là chiếc khoá kéo của Chương 8, chỉ khác là mỗi răng của nó là một chiếc vòng.

Với một nhà máy, đây là một niềm hi vọng, chưa phải một thói quen. Rác phải được phân loại, dung môi phải được thu hồi, và tất cả đều tốn năng lượng. Chương 14 đặt con đường này bên cạnh những con đường khác. Không ai nên thử việc này với một chiếc cốc ở nhà: nhựa nóng toả ra hơi độc hại.

## Lối ra kia: nước {#sec:rop-water}

Một ester (este) cũng tách ra được bằng nước, và khi ấy không cần đến chiếc vòng.

::: example ex:rop-water-against-polylactide (Nước bằng một phần tư khối lượng)
**Nước cho mọi liên kết nối.** *Cần bao nhiêu nước để biến 72 g polylactide thành lactic acid (axit lactic)?*

*Lời giải.* Một đơn vị có 72,06 g/mol, và mỗi đơn vị có một liên kết nối ester. Vậy 72 g có một mol liên kết nối, và mỗi liên kết nối lấy một phân tử nước. Như thế là 18 g, bằng một phần tư khối lượng. Kết quả là 90 g lactic acid.

*Kiểm tra.* Khối lượng thì đúng: $72 + 18 = 90$, và lactic acid có 90,08 g/mol.
:::

Trong mỗi đống lá và trong mỗi lít nước biển có nhiều nước hơn thế rất nhiều. Vậy tại sao chiếc cốc không biến mất trong vườn? Vì cân bằng nói có mà tốc độ nói không. Dưới nhiệt độ chuyển thuỷ tinh của nó, gần 60 °C, chất dẻo này cứng [@wikipediapolylacticacid2026], nước vào chậm, và các liên kết nối phản ứng chậm. Trong phòng thí nghiệm, ở 37 °C phải mất 110 tuần thì một mẫu gồm các mạch L mới mất một nửa khối lượng của nó. Khi một nửa số đơn vị thuộc tay kia thì mất 10 tuần, vì những mạch như thế không tạo tinh thể [@aarsen2024designed].

::: figure fig:rop-compost {fig=m1-12-compost-needs-heat width=1}
Bảy môi trường mà người ta đã thử các chất dẻo, xếp theo nhiệt độ, từ một bài tổng quan [@aarsen2024designed]. Trong thời gian của các phép thử, polylactide chỉ phân huỷ ở hai nơi ấm nhất.
:::

Vậy chữ nhỏ trên chiếc cốc nói thật, nhưng nó có kèm một dòng chữ còn nhỏ hơn. *Compostable* nói về một nhà máy ủ phân giữ đống ủ của mình ở gần 58 °C. Nó không nói về khu vườn của bạn, và nó không nói về biển.

::: check chk:how-much-ring-stays
1. @fig:rop-check-left cho thấy đường của một chiếc vòng. Một bình bắt đầu với 2 mol/L. Khi nguội đi, đến nhiệt độ nào thì mạch bắt đầu hình thành? Ở điểm P còn lại bao nhiêu vòng?
2. Một bình bắt đầu với 1 mol/L một chất vòng và bình thứ hai với 4 mol/L. Cả hai đi đến cân bằng ở cùng nhiệt độ. Bình nào còn lại nhiều vòng hơn?
3. Vì sao một dung môi thích chiếc vòng lại hạ cái trần?
4. Polylactide có các đầu OH đã đóng được giữ ở trên trần của nó. Điều gì xảy ra?
:::

::: figure fig:rop-check-left {fig=m1-12-check-ring-left width=0.8}
Cho câu hỏi 1. Đường của một chiếc vòng do chúng tôi đặt ra. Điểm P nằm trên đường ấy.
:::
