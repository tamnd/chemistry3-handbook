---
title: Cánh cửa chật
source: content/O1-organic-chemistry-i/08-sn2-and-sn1/03-the-crowded-door.md
source_hash: c65f461e
translator: agent:vi-2026-12
reviewed_by: ""
---

Tác nhân nucleophile phải đến từ phía sau. Vậy phía sau nguyên tử carbon phải có chỗ. Điều gì xảy ra với tốc độ nếu có thứ gì đó đứng chắn đường?

Năm 1946, Dostrovsky và Hughes so sánh năm bromide với cùng một bạn phản ứng, ion ethoxide trong ethanol khan, ở 55 °C [@dostrovsky1946]. Cả năm chất có bromine ở đầu mạch, trên một nguyên tử carbon mang hai nguyên tử hydrogen, hoặc ba với bromomethane. Chỉ phần còn lại của phân tử là khác nhau. @fig:sub-methyl-to-neopentyl cho thấy các tốc độ.

::: figure fig:sub-methyl-to-neopentyl {fig=o1-08-methyl-to-neopentyl width=1}
Hằng số $k_2$ của năm bromide với ethoxide ở 55 °C. Mỗi bậc trên trục là một thừa số mười. Các số cạnh điểm cho biết tốc độ gấp mấy lần tốc độ của bromoethane.
:::

Một trục như thế che mất các chênh lệch lớn đến đâu, nên ta hãy đổi các hằng số ra thời gian.

::: example ex:sub-half-life
**Từ giây đến năm.** *Mỗi bromide nhận cùng một lượng lớn ethoxide, 1 mol/L, ở 55 °C. Chu kì bán huỷ của mỗi chất dài bao nhiêu nếu không có phản ứng nào khác chạy bên cạnh?*

*Lời giải.* Khi có nhiều ethoxide hơn bromide rất nhiều, lượng ethoxide gần như không đổi, và @eq:sub-second-order trở thành quy luật của một phản ứng bậc một với hằng số $k_2 c_\mathrm{Nu}$. Chu kì bán huỷ là $0{,}693$ chia cho $k_2 c_\mathrm{Nu}$. Với bromomethane, $k_2 = \qty{0.0344}{L/(mol.s)}$, vậy
<!-- chb:allow U003 the numbers stand without their units, which cancel to seconds -->
$$ t_{1/2} = \frac{\qty{0.693}{}}{\qty{0.0344}{} \times 1} = \qty{20}{s}. $$
Cũng như thế, bromoethane cần 6 phút, 1-bromopropane 21 phút, 1-bromo-2-methylpropane 3,3 giờ, và 1-bromo-2,2-dimethylpropane 2,7 năm.

*Kiểm tra.* Hằng số của chất cuối là $8{,}26 \times 10^{-9}$ L/(mol s), nhỏ hơn hằng số của chất đầu 4,2 triệu lần. Và 20 giây nhân 4,2 triệu là $8{,}4 \times 10^{7}$ s, tức 2,7 năm.

Những thời gian này là số tính, không ai đợi hàng năm trời. Hằng số của bromide chậm nhất được đo ở 95 và 125 °C, và từ đó các tác giả tính ra giá trị cho 55 °C. Với 1-bromo-2-methylpropane, một phản ứng thứ hai chạy bên cạnh phản ứng thế và tạo ra một alkene. Ở 95 °C, nó lấy 58% số phân tử. Các hằng số ở đây chỉ tính phản ứng thế, còn phản ứng kia có ở Chương 9.
:::

Từ 20 giây đến 2,7 năm: cũng liên kết ấy đứt, và cũng liên kết ấy tạo thành. Cái gì làm nên chênh lệch này?

## Nhìn từ phía sau {#sec:sub-from-behind}

@fig:sub-doors cho thấy năm phân tử nhìn từ phía mà ion ethoxide đi đến. Hãy tìm nguyên tử carbon mang bromine. Nó màu xanh lục. Bạn nhìn thấy được bao nhiêu phần của nó?

::: figure fig:sub-doors {fig=o1-08-door-models width=1 interactive=door-models}
Năm bromide nhìn từ phía sau, mỗi nguyên tử vẽ to bằng khoảng không mà nó chiếm. Bromine khuất ở phía bên kia. Mỗi mạch được xoay về dạng xen kẽ nào để cửa mở rộng nhất.
:::

Ở bromomethane, nguyên tử xanh lục lộ hẳn ra. Ở bromoethane, một nhóm đứng bên cạnh cửa. Ở 1-bromo-2,2-dimethylpropane, một nhóm methyl đứng ngay giữa cửa.

Có một điểm dễ nhầm. Hãy đếm các láng giềng carbon của nguyên tử xanh lục. Ở bromoethane là một, và ở phân tử chậm nhất cũng là một. Cả hai đều là bromide bậc một. Ba nhánh bịt cửa không nằm ở nguyên tử carbon xanh lục. Chúng ở xa hơn một nguyên tử.

Vậy vì sao 1-bromo-2-methylpropane lại nhanh hơn chất chậm nhất nhiều đến thế? Nó có hai nhánh ở nguyên tử kế bên, còn chất chậm nhất có ba. @fig:sub-one-away có câu trả lời. Mạch có thể xoay quanh liên kết của mình.

::: figure fig:sub-one-away {fig=o1-08-branch-one-away width=1}
Nhìn dọc theo liên kết giữa hai nguyên tử carbon đầu tiên, với ba bromide. Tác nhân nucleophile đến từ phía đối diện với nguyên tử bromine, ở bên dưới. Khi có một hoặc hai nhánh, mạch xoay được cho đến khi một nguyên tử hydrogen đứng ở đó. Khi có ba nhánh thì không được.
:::

Khi có một hoặc hai nhánh, mạch xoay cho đến khi chỉ còn một nguyên tử hydrogen đứng ở cửa. Khi có ba nhánh thì không có cách xoay nào như thế. Ở dạng xen kẽ nào cũng có một nhóm methyl cản đường.

Nhưng như vậy thì ba chất đầu phải nhanh như nhau, mà chúng không như nhau. Tốc độ của chúng là 1; 0,28 và 0,030. Một lí do là số cách xoay để cửa mở. Một mạch có ba dạng xen kẽ. Ở bromoethane, cả ba dạng đều có một nguyên tử hydrogen đứng ở cửa, ở 1-bromopropane có hai dạng, và ở 1-bromo-2-methylpropane chỉ có một dạng. Lí do kia là ngọn đồi cao hơn, như bạn sẽ thấy ở @sec:sub-two-reasons.

Còn một cách trực tiếp hơn để làm cửa chật: đặt các nhánh ngay trên nguyên tử xanh lục. Với ba bromide và hydroxide trong ethanol pha nước ở 55 °C, các hằng số là 0,0214 L/(mol s) cho bromomethane, 0,00171 cho bromoethane và 0,0000475 cho 2-bromopropane [@bateman1940]. Một nhánh làm phản ứng chậm đi 13 lần, và nhánh thứ hai lại làm chậm thêm 36 lần nữa. Bạn gặp các số này cạnh những số khác trong @fig:sub-two-reasons.

::: model mod:sub-crowding (Chật thì SN2 chậm) {lean="none: tóm tắt các kết quả đo"}
Trong phản ứng SN2, mỗi nhánh ở nguyên tử carbon mang nhóm rời làm phản ứng chậm đi: methyl, rồi bậc một, rồi bậc hai. Ở nguyên tử carbon bậc ba, lối SN2 chậm đến mức trong phần lớn các bình không ai nhìn thấy nó. Các nhánh ở nguyên tử carbon *kế bên* cũng làm phản ứng chậm đi, và ba nhánh thì gần như bịt kín cửa.
:::

## Đồi cao hơn, hay ít lần gặp đúng hướng hơn? {#sec:sub-two-reasons}

Một tốc độ có thể nhỏ vì hai lí do, và bạn biết chúng từ phương trình Arrhenius, $k_2 = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$. Ngọn đồi có thể cao, khi đó $E_\mathrm{a}$ lớn. Hoặc chỉ một ít lần gặp có đúng hướng, khi đó $A$ nhỏ. Một cánh cửa chật có thể gây ra cả hai. Bài báo năm 1946 cho cả hai con số, vì mỗi tốc độ được biết ở hai nhiệt độ trở lên. Với bromoethane, chúng lấy từ một bài báo cũ hơn.

::: figure fig:sub-two-reasons {fig=o1-08-two-reasons-for-slow width=1}
Bên trái: các nhánh ở ngay nguyên tử carbon ấy, với hydroxide trong ethanol pha nước. Bên phải: chậm hơn bromomethane bao nhiêu lần, chia thành phần của ngọn đồi và phần của các lần gặp, với ethoxide trong ethanol khan.
:::

Hãy lấy phân tử chậm nhất. Ngọn đồi của nó cao 110 kJ/mol (26,2 kcal/mol trong bài báo), còn của bromomethane là 84 kJ/mol (20,0 kcal/mol). Ở 55 °C, ngọn đồi cao hơn làm nó chậm đi 13 000 lần. Thừa số $A$ của nó nhỏ hơn 313 lần. Gộp cả hai được $13\,000 \times 313 \approx 4$ triệu, đúng là con số ta đã thấy ở trên.

Vậy phần lớn là do ngọn đồi. Ở trạng thái chuyển tiếp, có năm bạn đứng quanh nguyên tử carbon thay vì bốn, và các nguyên tử bị ép vào nhau. Phần nhỏ hơn là do hướng. Trong tất cả các cách mà hai hạt có thể gặp nhau, có ít cách đi qua được cửa hơn. Các tác giả nhắc rằng $A$ và $E_\mathrm{a}$ chỉ lấy từ hai nhiệt độ, và họ không nói chúng thật chính xác.

Còn một điều nghi ngờ. Các ion trong bình được dung môi bọc quanh. Có thể chính lớp bọc mắc ở cửa, chứ không phải ion. Bạn thử được điều này nếu bỏ dung môi đi, như trong @fig:sub-gas.

::: figure fig:sub-gas {fig=o1-08-gas-tells-the-same width=1}
Các ion cyanide với ba iodide ở thể khí áp suất thấp, không có dung môi. Với chất cuối, bài báo chỉ cho một giới hạn trên, nên thanh của nó để hở.
:::

Ở thể khí, mỗi ion cyanide gặp một phân tử và không gì khác. Các hằng số cho iodomethane, iodoethane và 2-iodo-2-methylpropane là 12,8; 2,99 và dưới 0,1, tính bằng $10^{-11}$ cm³/s [@hamlin2018]. Thứ tự giống như ở trong bình. Vậy cảnh chen chúc là do chính phân tử gây ra, không phải do dung môi.

Bây giờ là một câu đố cho mục sau. Nếu chật chỉ làm mọi thứ chậm đi, thì 2-bromo-2-methylpropane, có ba nhánh ở nguyên tử carbon, phải là chất chậm nhất trong mọi bình. Thế mà trong ethanol pha nước, không có base nào cả, một nửa của nó đã hết trong chưa đầy một phút ở 55 °C [@bateman1940]. Ở phần lớn các phân tử, chính dung môi vào thế chỗ bromine. Phản ứng thế như vậy gọi là **dung môi phân** (solvolysis). Cửa sau đã bịt, và không có tác nhân nucleophile mạnh nào gõ cửa. Vậy bromine ra bằng cách nào?

::: check chk:sub-doors
1. Hãy xếp năm công thức khung của @fig:sub-check-doors từ nhanh nhất đến chậm nhất trong phản ứng SN2 với cùng một bạn phản ứng.
2. Ba chất trong đó là bậc một, và một trong ba chậm gần như cửa đã bịt kín. Chất nào, và vì sao?
3. Một bạn cùng lớp nói rằng 1-bromo-2,2-dimethylpropane chậm vì liên kết C−Br của nó mạnh hơn. Quan sát nào trong mục này làm bạn nghi ngờ điều đó?
4. Ngọn đồi của hai phản ứng chênh nhau 10 kJ/mol, còn thừa số $A$ của chúng như nhau. Ở 55 °C, phản ứng có ngọn đồi cao hơn chậm hơn bao nhiêu lần?
:::

::: figure fig:sub-check-doors {fig=o1-08-check-order-the-doors width=1}
Năm bromide cho các câu tự kiểm tra.
:::
