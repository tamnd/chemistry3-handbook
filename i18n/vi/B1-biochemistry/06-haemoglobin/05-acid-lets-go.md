---
title: Acid làm buông tay
source: content/B1-biochemistry/06-haemoglobin/05-acid-lets-go.md
source_hash: 6cd55681
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cơ bắp làm việc nặng cần nhiều oxygen hơn một cơ bắp đang nghỉ. Nó cũng tạo ra nhiều carbon dioxide và acid hơn. Năm 1904 ở Copenhagen, Christian Bohr, Karl Hasselbalch và August Krogh đặt máu dưới những chất khí có nhiều và có ít carbon dioxide. Khi có nhiều, máu giữ *ít* oxygen hơn [@wikipediabohreffect2026]. Cứ như thể đồ thải lên tiếng gọi hàng mới về. Làm sao một proton làm được việc này?

## Đường cong dời đi {#sec:hbn-curve-moves}

::: definition def:hbn-bohr-effect (Hiệu ứng Bohr) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **hiệu ứng Bohr**, acid và carbon dioxide làm haemoglobin giữ oxygen lỏng hơn. Áp suất nửa đầy tăng lên, và đường cong liên kết dời sang phải.
:::

Hiệu ứng này có một con số. Nhiều phép đo gộp lại cho biết lôgarit của áp suất nửa đầy giảm 0,48 khi pH tăng thêm một [@boning2023]:

$$\lg p_{50}(\mathrm{pH}) = \lg p_{50}(\qty{7.4}{}) - \qty{0.48}{}\,(\mathrm{pH} - \qty{7.4}{}) . $$ {#eq:hbn-bohr}

::: figure fig:hbn-acid {fig=b1-06-acid-moves-the-curve width=1}
Đường cong của máu ở ba giá trị pH, tính bằng @eq:hbn-bohr với hệ số Hill 2,7. Ở áp suất của phổi, ba đường gần như gặp nhau. Xuống thấp hơn, chúng tách ra.
:::

::: example ex:hbn-acid (Một chút acid)
Trong một cơ bắp, pH giảm từ 7,4 xuống 7,2. Áp suất nửa đầy dời bao xa? Điều đó làm thay đổi gì ở 5,3 kPa, và gì ở phổi tại 13,3 kPa?

*Lời giải.* $\lg p_{50}$ tăng $0{,}48 \times 0{,}2 = 0{,}096$, nên $p_{50}$ tăng $10^{0{,}096} = 1{,}25$ lần, từ 3,55 lên *4,43 kPa* (26,6 lên 33,2 mmHg). Ở 5,3 kPa, độ bão hoà giảm từ 0,75 xuống *0,62*. Ở 13,3 kPa, nó chỉ giảm từ 0,97 xuống 0,95.

*Kiểm tra.* Cơ bắp nhận thêm 13 trên 100 chỗ, còn phổi mất 2. Hiệu ứng ra tay ở nơi nó có ích, vì đường cong dốc ở nơi này và thoải ở nơi kia. Không cần một cảm biến nào, cũng không cần một dây thần kinh nào.
:::

## Proton ngồi ở đâu {#sec:hbn-where-proton}

Vì sao một proton lại tác động đến oxygen? Hai bên đâu có tranh nhau một chỗ. Proton ngồi ở xa nguyên tử sắt, tận cuối chuỗi β, và nó tác động qua hình dạng.

Gốc cuối cùng của chuỗi β là một histidine, His 146. Trong hình dạng T, vòng của nó cách mạch bên âm của Asp 94 trong cùng chuỗi 2,6 Å. Một histidine nhận thêm một proton thì mang điện tích dương, và đứng cạnh một láng giềng âm thì proton ấy được giữ chắc hơn. Trong hình dạng R, đầu chuỗi đã dời đi, và cũng hai nguyên tử ấy giờ cách nhau 12,3 Å. Ở đó proton không có bạn như vậy (@fig:hbn-protons).

::: figure fig:hbn-protons {fig=b1-06-where-protons-sit width=1}
Đầu cuối của một chuỗi β trong hai hình dạng. Bên trái, histidine cùng proton của nó nằm cạnh một mạch bên âm. Bên phải, bạn ấy ở quá xa, và ở pH 7,4 proton rời đi. Các khoảng cách là của 2DN2 và 2DN1.
:::

Một mạch bên histidine tự do có $\mathrm{p}K_\mathrm{a} = 6{,}5$, nên ở pH 7,4 cứ chín mạch thì chỉ một còn proton. Láng giềng âm nâng giá trị này lên, vì proton được giữ chắc hơn. Trong hình dạng T, nhiều histidine trong số này có proton, và trong hình dạng R phần lớn không có. Vậy sự chuyển từ R sang T *nhận vào* proton. Hãy lật ngược lại: nhiều proton đẩy phân tử về phía T, và T giữ oxygen lỏng.

::: remark rem:hbn-which-way (Đường cong dời về phía nào?)
Hãy hỏi một câu. *Ở hình dạng nào thì người khách kia được giữ chắc hơn?* Cái gì ngồi chắc hơn trong T thì dời đường cong sang phải, và máu cho đi nhiều hơn. Cái gì ngồi chắc hơn trong R thì dời nó sang trái. Bạn không cần quy tắc mới nào cho việc này. Đó là sự dời của một cân bằng, như ở @sec:push-the-balance.
:::

## Hai khách nữa {#sec:hbn-more-guests}

*Carbon dioxide* tác động theo hai cách. Phần lớn nó phản ứng với nước thành hydrogencarbonate và một proton, và một enzyme trong hồng cầu làm cho việc này nhanh. Proton ấy làm điều bạn vừa thấy. Một phần nhỏ hơn gắn vào chính chuỗi. Các nguồn không thống nhất về độ lớn của phần này, và các con số đi từ một phần mười đến một phần tư lượng được chở đi [@wikipediahemoglobin2026]. Nó gắn vào nhóm amino ở đầu một chuỗi, nơi không có oxygen nào ngồi. Sản phẩm mang một điện tích âm, và nằm khớp hơn trong hình dạng T. Cả hai cách đều dẫn sang phải.

*Một phân tử nhỏ trong khe.* Hồng cầu chứa khoảng 5 mmol/L một phân tử nhỏ có một nhóm acid và hai nhóm phosphate, tất cả đều âm ở pH của máu. Tên nó là 2,3-bisphosphoglycerate, và ta viết *BPG*. Nó rộng khoảng 9 Å. Trong hình dạng T, khe giữa hai chuỗi β có chỗ cho nó, và quanh đó là những mạch bên lysine và histidine mang điện tích dương. Trong hình dạng R, khe quá hẹp [@wikipediabpg2026]. Vậy BPG giữ cho hình dạng T khỏi rời ra, một phân tử cho bốn chỗ. Không có nó, oxygen sẽ bị giữ chặt hơn, và máu sẽ giao được ít hơn.

Cũng cái khe ấy giải thích một em bé nhận oxygen thế nào trước khi ra đời. Máu của mẹ và máu của con không trộn vào nhau. Chúng chảy bên nhau, và oxygen đi qua một bức vách mỏng. Vậy em bé cần một chất chở giữ chặt hơn. Trong haemoglobin của em bé, chuỗi γ thay cho chuỗi β, và ở trong khe một serine thay cho một histidine. Ở đó thiếu một điện tích dương, BPG bị giữ lỏng hơn, và áp suất nửa đầy thấp hơn: khoảng 2,5 kPa thay vì 3,6 [@wikipediafetalhb2026].

Hơi ấm cũng dời đường cong sang phải, vì khi oxygen gắn vào thì nhiệt toả ra. Mỗi độ làm $\lg p_{50}$ tăng 0,024 [@boning2023].

::: check chk:hbn-warm-muscle
@fig:hbn-warm-muscle có đường cong của máu ở 37 °C và ở 40 °C.

1. Đường nào là đường nào?
2. Ở 5,3 kPa, cơ bắp ấm nhận thêm được bao nhiêu?
3. Về đến phổi, máu lại ở 37 °C. Ở phổi, cơ bắp ấm có làm mất gì không?
4. Một khách ngồi trong hình dạng R chắc hơn trong hình dạng T. Khách ấy dời đường cong về phía nào?
:::

::: figure fig:hbn-warm-muscle {fig=b1-06-check-warm-muscle width=1}
Cho @chk:hbn-warm-muscle. Tính với hệ số 0,024 cho mỗi độ.
:::
