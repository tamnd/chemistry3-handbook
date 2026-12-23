---
title: Logarit của một đại lượng
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/03-the-logarithm-of-a-quantity.md
source_hash: 000f43ac
translator: agent:vi-2026-12
reviewed_by: ""
---

Đầu thuỷ tinh của máy đo pH nằm trong một dung dịch có 0,001 mol/L ion hydrogen. Màn hình hiện 3,00. Bây giờ hãy viết cùng nồng độ ấy bằng các đơn vị khác. Nó là 1 mmol/L, và nó là 1000 µmol/L. Logarit của ba con số ấy là $-3$, 0 và 3. Lần nào cũng là cùng một dung dịch. Máy dùng số nào trong ba số?

Trước khi chọn, hãy tìm chỗ sai trong câu hỏi. Các con số 0,001; 1 và 1000 không phải là nồng độ. Mỗi số chỉ là một phần của nó, và đơn vị là phần còn lại.

## Chia trước đã {#sec:lgs-reference}

0,001 mol/L là mười mũ mấy? Không có luỹ thừa nào của mười là một nồng độ, nên không có câu trả lời. Nhưng bạn có thể hỏi: *nó gấp bao nhiêu lần 1 mol/L?* Nó bằng 0,001 lần 1 mol/L. Bây giờ đơn vị đã mất, và 0,001 là một con số thuần tuý. @fig:lgs-reference cho thấy hai bước ấy.

::: figure fig:lgs-reference {fig=f1-02-reference width=1}
Từ một nồng độ đến một pH. Trước hết chia cho giá trị quy chiếu, và đơn vị được giản ước. Sau đó hỏi xem là mười mũ mấy, rồi đổi dấu.
:::

Đại lượng mà bạn đem chia cho gọi là [giá trị quy chiếu]{.idx}. Với pH, người làm hoá học đã thống nhất lấy 1 mol/L:

$$ \mathrm{pH} = -\log_{10}\frac{[\ce{H+}]}{\qty{1}{mol/L}}. $$ {#eq:lgs-ph}

Dấu ngoặc vuông nghĩa là "nồng độ của". Có dấu trừ là vì phần lớn dung dịch có ít hơn 1 mol/L ion hydrogen. Không có nó thì hầu như pH nào cũng âm.

Hãy thử lại ba đơn vị. 1 mmol/L chia cho 1 mol/L là một phần nghìn. 1000 µmol/L chia cho 1 mol/L cũng là một phần nghìn. Lần nào pH cũng là 3, và chọn đơn vị nào không còn quan trọng nữa.

Phần lớn sách in $\mathrm{pH} = -\log_{10}[\ce{H+}]$. Họ muốn nói @eq:lgs-ph và bỏ giá trị quy chiếu đi cho đỡ tốn mực. Bạn cũng có thể làm như vậy, miễn là đổi nồng độ ra mol/L trước. (Thật ra máy đo pH cho biết một đại lượng hơi khác, gọi là hoạt độ. Trong dung dịch loãng hai đại lượng này khớp nhau, và Tập P2, Chương 8 nói kĩ hơn.)

Phép chia thầm lặng ấy còn có ở những chỗ khác. Logarit chỉ nhận con số thuần tuý, nên sau mỗi logarit của một đại lượng đều có một giá trị quy chiếu. Khi gặp một logarit mới, hãy hỏi: chia cho cái gì?

Nếu người làm hoá học đã thống nhất lấy 1 mmol/L thì sao? Khi đó mọi pH trên thế giới sẽ thấp hơn 3 đơn vị. Nhưng bước đi từ dung dịch này sang dung dịch kia vẫn như bây giờ. Gọi hai nồng độ là $a$ và $b$, giá trị quy chiếu là $r$. Theo quy tắc cho thương số, @eq:lgs-quotient,

<!-- chb:allow U003, U004 a, b and r are concentrations, and only their quotients stand in a logarithm -->
$$ \log_{10}\frac{a}{r} - \log_{10}\frac{b}{r} = \log_{10}\left(\frac{a}{r} \cdot \frac{r}{b}\right) = \log_{10}\frac{a}{b}. $$ {#eq:lgs-difference}

Giá trị quy chiếu đã được giản ước. Vậy một pH cần giá trị quy chiếu, nhưng *hiệu* của hai pH thì không cần. Một hiệu pH là một số lần, và chỉ thế thôi.

## 0,30 có nghĩa gì {#sec:lgs-factor}

@fig:lgs-ph-three-views vẽ hai dung dịch, một có pH 3 và một có pH 5. Bằng mắt bạn không phân biệt được chúng. Hiệu là 2, nên số ion chênh nhau $10^2$ lần, tức là 100 lần.

::: figure fig:lgs-ph-three-views {fig=f1-02-ph-three-views width=1}
Hai dung dịch trong suốt. Trong một khối lập phương cạnh 55 nm, trung bình có 100 ion hydrogen ở pH 3 và một ion ở pH 5. Khối ấy còn chứa hơn năm triệu phân tử nước, ở đây không vẽ.
:::

Bây giờ xét một hiệu nhỏ hơn. Giả sử pH của một dung dịch giảm từ 5,00 xuống 4,70. Trông như gần như không có gì. Nhưng hiệu là 0,30, và 0,30 là độ dài của 2 trên cây thước. Vậy số ion hydrogen nhiều gấp đôi lúc trước. Bảng nhỏ này đổi hiệu của hai pH thành số lần:

| Hiệu pH | 0,01 | 0,10 | 0,30 | 0,48 | 0,70 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số lần của $[\ce{H+}]$ | 1,02 | 1,26 | 2,0 | 3,0 | 5,0 | 10 | 100 | 1000 |

Bạn chỉ cần học thuộc hai cột, 0,30 và 1. Các cột kia suy ra được từ chúng, đúng hẳn hoặc gần đúng.

Riêng chữ p cũng có việc của nó. Nó nghĩa là "lấy logarit rồi đổi dấu". Mỗi acid có một hằng số $K_\mathrm{a}$, cho biết nó dễ cho đi ion hydrogen đến mức nào, và $\mathrm{p}K_\mathrm{a}$ là $-\log_{10} K_\mathrm{a}$. Bảng trên cũng dùng được ở đây. Nếu một acid có $\mathrm{p}K_\mathrm{a}$ thấp hơn 0,30 thì $K_\mathrm{a}$ của nó lớn gấp đôi. Tập P2, Chương 8 nói từ đó suy ra được gì.

Bây giờ bạn đã có đủ để xét dấu chéo mà bạn vẽ ở đầu chương.

::: example ex:lgs-mix (Dấu chéo của bạn nằm ở đâu?)
Người ta trộn hai thể tích bằng nhau của một dung dịch pH 3 và một dung dịch pH 5. pH bằng bao nhiêu? Trên giấy, hãy lấy mỗi thứ một lít. Quy tắc cho logarit của một tổng, hay đúng hơn là việc không có quy tắc ấy, bảo ta: hãy trở về với các ion, cộng ở đó, rồi quay lại.

*Đếm ion.*
$$ n_1 = \qty{1e-3}{mol/L} \times \qty{1}{L} = \qty{1.00e-3}{mol}, \qquad n_2 = \qty{1e-5}{mol/L} \times \qty{1}{L} = \qty{0.01e-3}{mol}. $$

*Cộng lại.* Trong hai lít có $\qty{1.01e-3}{mol}$. Vậy nồng độ là
$$ [\ce{H+}] = \frac{\qty{1.01e-3}{mol}}{\qty{2}{L}} = \qty{5.05e-4}{mol/L}. $$

*Quay lại.* $\mathrm{pH} = -\log_{10}(5{,}05\times10^{-4}) = 3{,}30$.

*Có hợp lí không?* Trên đoạn thẳng 4 cm của bạn, hỗn hợp nằm ở 0,6 cm, sát đầu trái. Dung dịch thứ hai hầu như không mang ion nào đến, chỉ 1 ion cho mỗi 100 ion của dung dịch thứ nhất. Nó mang nước đến. Bây giờ các ion của dung dịch thứ nhất có chỗ rộng gấp đôi, nên nồng độ của chúng còn một nửa, và pH tăng 0,30. @fig:lgs-mix-3-and-5 vẽ điều đó.
:::

::: figure fig:lgs-mix-3-and-5 {fig=f1-02-mix-3-and-5 width=1}
Trước và sau khi trộn. Mỗi chấm là $\qty{1e-5}{mol}$ ion hydrogen: 100 chấm trong lít thứ nhất, một chấm trong lít thứ hai, 101 chấm trong hai lít trộn chung. Thay dung dịch pH 5 bằng nước tinh khiết thì kết quả cũng gần như vậy.
:::

Nếu bạn đánh dấu chéo vào chính giữa, ở số 4, thì rất nhiều người cũng nghĩ như bạn. Điểm giữa của hai pH là điểm giữa của hai *độ dài* trên cây thước. Các ion không biết gì về cây thước. Chúng được đếm, và trộn là cộng. Muốn từ một lít pH 3 có được pH 4, bạn cần đến mười lít dung dịch pH 5.

Có phải lúc nào cũng thế, hay chỉ với 3 và 5? Những dòng sau trả lời cho hai dung dịch bất kì, miễn là các ion chỉ chia nhau thể tích mới.

::: derivation der:lgs-mixture (pH khi trộn hai thể tích bằng nhau)
Trộn hai thể tích bằng nhau của hai dung dịch. Gọi pH nhỏ hơn là $\mathrm{pH}_1$ và pH lớn hơn là $\mathrm{pH}_2$. Sau khi chia cho giá trị quy chiếu, hai nồng độ là $x = 10^{-\mathrm{pH}_1}$ và $y = 10^{-\mathrm{pH}_2}$, trong đó $x$ lớn hơn.

1. Mỗi lít hỗn hợp chứa nửa lít của mỗi dung dịch. Vậy nồng độ của nó là $(x + y)/2$.
2. Dung dịch thứ hai có mang ion đến, nhưng ít hơn dung dịch thứ nhất. Vì thế $(x + y)/2$ lớn hơn $x/2$ và nhỏ hơn $x$. Nồng độ còn một nửa thì pH cao hơn $\log_{10} 2 = 0{,}30$. Vậy pH của hỗn hợp nằm giữa $\mathrm{pH}_1$ và $\mathrm{pH}_1 + 0{,}30$.
3. Điểm giữa của hai pH, $(\mathrm{pH}_1 + \mathrm{pH}_2)/2$, ứng với nồng độ $\sqrt{xy}$, vì trung bình của hai logarit là logarit của căn bậc hai của tích. Hỗn hợp có nồng độ lớn hơn thế:
$$ \frac{x + y}{2} - \sqrt{xy} = \frac{\left(\sqrt{x} - \sqrt{y}\right)^2}{2} > 0. $$
Vậy pH của nó thấp hơn điểm giữa.
:::

::: lean der:lgs-mixture
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng với hai pH khác nhau bất kì, pH của hỗn hợp hai thể tích bằng nhau cao hơn pH nhỏ một khoảng chưa đến $\log_{10} 2$, và thấp hơn điểm giữa của hai pH. Có một điều được đưa vào mà không chứng minh: các ion hydrogen chỉ chia nhau thể tích, không có ion nào sinh ra hay mất đi. Với acid mạnh trong nước, đó là một giả thiết tốt. Trong dung dịch đệm, hay khi acid gặp base, các ion phản ứng với nhau, và mệnh đề này không nói gì về trường hợp ấy.
:::

## Một bước nhỏ là một số phần trăm {#sec:lgs-small}

Giả sử một máy đo pH đúng đến 0,02 và đang hiện 4,26. Khi đó pH nằm đâu đó từ 4,24 đến 4,28. Bạn biết nồng độ chính xác đến mức nào?

::: derivation der:lgs-small (Một bước 0,01 có nghĩa gì) {lean="none: đây là một bảng các luỹ thừa của mười"}
Hai dung dịch có pH chênh nhau 0,01. Theo @eq:lgs-difference, tỉ số giữa hai nồng độ là
$$ 10^{\qty{0.01}{}} = \qty{1.0233}{}. $$
Nồng độ này lớn hơn nồng độ kia 2,33 %. Với các bước lớn hơn, hãy làm tương tự:

| Bước pH | Số lần | Số ion hydrogen tăng thêm | 230 % nhân với bước |
| --- | --- | --- | --- |
| 0,01 | 1,0233 | 2,33 % | 2,3 % |
| 0,02 | 1,0471 | 4,71 % | 4,6 % |
| 0,04 | 1,0965 | 9,65 % | 9,2 % |
| 0,10 | 1,2589 | 25,89 % | 23 % |
| 0,30 | 1,9953 | 99,53 % | 69 % |

Hãy nhìn hai cột cuối. Với bước nhỏ, số phần trăm bằng khoảng 230 lần bước ấy. Bước gấp đôi thì số phần trăm gấp đôi. Ở 0,10 quy tắc áng chừng này đã hơi lệch, và ở 0,30 thì nó sai. Vậy chỉ dùng nó khi bước dưới 0,05, còn lại thì dùng luỹ thừa của mười.
:::

Con số 230 từ đâu ra? Lúc này ta mới chỉ thấy nó trong bảng. Mục tiếp theo, @sec:the-number-e, sẽ tìm ra lí do.

::: example ex:lgs-meter (Một số chỉ của máy đáng tin đến đâu)
Máy hiện 4,26 và đúng đến 0,02. Giá trị tốt nhất là
$$ [\ce{H+}] = 10^{-\qty{4.26}{}}\ \mathrm{mol/L} = \qty{5.5e-5}{mol/L}. $$
Ở 4,28 nó sẽ là $\qty{5.2e-5}{mol/L}$, và ở 4,24 sẽ là $\qty{5.8e-5}{mol/L}$. Vậy ta biết nồng độ chính xác đến khoảng 5 %, đúng như bảng cho thấy.

Vì thế kết quả có hai chữ số, 5,5, chứ không phải ba. Trong một pH, phần đứng trước dấu phẩy chỉ cho biết luỹ thừa của mười. Các chữ số *sau* dấu phẩy mới mang kết quả đo. Một pH có hai chữ số sau dấu phẩy ứng với một nồng độ có hai chữ số.
:::

@fig:lgs-ph-error vẽ điều này với độ không đảm bảo 0,10, vì 0,02 thì mảnh quá không nhìn thấy. Hãy so chiều cao của hai dải, rồi so mỗi chiều cao với chỗ của chính nó.

::: figure fig:lgs-ph-error {fig=f1-02-ph-error width=1}
Cùng một độ không đảm bảo, 0,10 đơn vị pH, ở hai chỗ. Dọc theo trục pH, hai dải rộng bằng nhau. Dọc theo trục nồng độ, dải thứ nhất rộng gấp mười lần dải thứ hai. Nhưng cả hai chiếm cùng một tỉ lệ của giá trị ở chỗ mình.
:::

::: pitfall pit:lgs-percent (Đừng lấy phần trăm của một pH)
0,02 trên 4,26 là 0,5 %, nghe như một phép đo rất tốt. Nhưng con số ấy không có nghĩa gì. Với một giá trị quy chiếu khác, cùng số chỉ ấy sẽ là 1,26, và cùng sai số ấy sẽ là 1,6 %. pH là một vị trí trên cây thước, và số 0 của cây thước ấy do con người chọn. Hãy ghi độ không đảm bảo của pH bằng một bước, 0,02. Còn độ không đảm bảo của *nồng độ* thì hãy ghi bằng phần trăm.
:::

## Ánh sáng qua kính màu {#sec:lgs-light}

Trong phòng thí nghiệm còn một đại lượng nữa thật ra cũng là logarit. Hãy cầm một miếng kính màu xám trước ngọn đèn. Giả sử nó cho một phần mười ánh sáng đi qua. Hai miếng như vậy đặt trước sau thì sao? Miếng thứ hai nhận được một phần mười, và nó cho một phần mười của chỗ ấy đi qua. Còn lại một phần trăm. Sau ba miếng là một phần nghìn, như trong @fig:lgs-absorbance.

::: figure fig:lgs-absorbance {fig=f1-02-absorbance width=1}
Ba miếng kính giống nhau, đặt trước sau. Mỗi miếng cho đi qua một phần mười ánh sáng chiếu tới nó. Ánh sáng thì nhân, còn độ hấp thụ thì cộng.
:::

Các phân số nhân với nhau, nên logarit của chúng cộng với nhau. Người làm hoá học dùng điều này. Khi ánh sáng đi vào với cường độ $I_0$ và đi ra với cường độ $I$, [độ hấp thụ]{.idx} là

$$ A = \log_{10}\frac{I_0}{I}. $$ {#eq:lgs-absorbance}

Chia cho cái gì? Lần này giá trị quy chiếu không do ai thống nhất. Nó được đo: đó là ánh sáng đi vào. Vì $I_0$ nằm ở tử số nên $A$ dương, và không cần dấu trừ.

::: example ex:lgs-filter (Độ hấp thụ 1, 2 và 3)
Một miếng kính cho một phần mười đi qua. Khi đó $I_0/I = 10$, và $A = 1$. Hai miếng có $A = 1 + 1 = 2$ và cho 1 % đi qua. Ba miếng có $1 + 1 + 1 = 3$ và cho 0,1 % đi qua.

Một miếng kính mỏng có $A = 0{,}30$. Khi đó $I_0/I = 10^{0{,}30} = 2{,}0$, và một nửa ánh sáng đi qua. Hãy đặt nó sau miếng thứ nhất. Độ hấp thụ là $1 + 0{,}30 = 1{,}30$, và $10^{-1{,}30} = 0{,}050$. Vậy còn lại 5 % ánh sáng. Đó là một nửa của một phần mười, đúng như phải thế.
:::

Dung dịch có màu trong ống nghiệm cũng làm như miếng kính. Lớp dung dịch dày gấp đôi thì như hai miếng kính, và nồng độ gấp đôi cũng vậy. Đó là lí do người làm hoá học tìm nồng độ từ độ hấp thụ chứ không từ ánh sáng. Độ hấp thụ tăng đều theo nồng độ, còn ánh sáng thì không. Phép đo này có ở Tập P2, Chương 2.

## Cứ 5,7 kilôjun là gấp mười lần {#sec:lgs-energy}

Một phản ứng đi được bao xa? Hằng số cân bằng $K$ cho biết điều đó: $K$ lớn nghĩa là gần như toàn bộ các chất ban đầu biến thành sản phẩm. Người làm hoá học lấy $K$ từ một năng lượng, năng lượng Gibbs chuẩn của phản ứng, $\Delta_\mathrm{r}G^\circ$. Tập P2, Chương 5 cho biết định luật nối hai đại lượng này từ đâu ra. Ở 25 °C nó là

$$ \Delta_\mathrm{r}G^\circ = -\qty{5.708}{kJ/mol} \times \log_{10} K. $$ {#eq:lgs-gibbs}

Khoan hỏi 5,708 từ đâu ra. Hãy đọc công thức như một cây thước. Nếu $K$ lớn gấp mười lần thì $\log_{10} K$ tăng thêm 1, và năng lượng giảm 5,708 kJ/mol. Năng lượng thì *cộng*, còn hằng số thì *nhân*. @fig:lgs-k-and-energy đặt hai cây thước cạnh nhau.

::: figure fig:lgs-k-and-energy {fig=f1-02-k-and-energy width=1}
Năng lượng của một phản ứng và hằng số cân bằng của nó ở 25 °C. Cây thước trên có những bước năng lượng bằng nhau, cây thước dưới có những số lần bằng nhau. Ở năng lượng bằng không, $K$ bằng 1.
:::

::: example ex:lgs-gibbs (Từ năng lượng đến hằng số)
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
Một phản ứng có $\Delta_\mathrm{r}G^\circ = \qty{-20}{kJ/mol}$ ở 25 °C. $K$ lớn bao nhiêu? Từ @eq:lgs-gibbs
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
$$ \log_{10} K = \frac{\qty{20}{kJ/mol}}{\qty{5.708}{kJ/mol}} = \qty{3.504}{}, \qquad K = 10^{\qty{3.504}{}} = \qty{3.2}{}\times10^{3}. $$

<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
Bây giờ cho năng lượng lớn gấp đôi, thành $\qty{-40}{kJ/mol}$. Logarit gấp đôi thành 7,008, và $K = 1{,}0\times10^{7}$. Đó không phải là gấp đôi hằng số thứ nhất. Đó là *bình phương* của nó, theo @eq:lgs-power.

*Xem một sai số lớn đến đâu.* Giả sử năng lượng sai 1 kJ/mol. Chừng ấy chỉ là một phần hai mươi của nó. Nhưng $1/5{,}708 = 0{,}175$, và $10^{0{,}175} = 1{,}50$. Hằng số sai đi một nửa giá trị của nó.
:::

Ở đây $K$ không có đơn vị. Nó được ghép từ các nồng độ, và mỗi nồng độ đã chia cho giá trị quy chiếu trước khi đưa vào, giống như ở pH.

::: check chk:the-logarithm-of-a-quantity
1. Một dung dịch có 3,0 mmol/L ion hydrogen. Một bạn bấm $-\log_{10} 3{,}0$ và được pH bằng $-0{,}48$. Sai ở đâu, và pH bằng bao nhiêu?
2. Acid A có $\mathrm{p}K_\mathrm{a}$ là 4,8, còn acid B là 2,8. Acid nào có $K_\mathrm{a}$ lớn hơn, và lớn gấp bao nhiêu lần?
3. Trộn một lít dung dịch pH 2,00 với một lít nước tinh khiết. Bây giờ pH là bao nhiêu? Còn nếu dùng chín lít nước thay cho một lít?
4. Một miếng kính màu cho 20 % ánh sáng đi qua. Độ hấp thụ của nó là bao nhiêu? Hai miếng như thế cho bao nhiêu ánh sáng đi qua, và độ hấp thụ chung là bao nhiêu?
5. Một phản ứng có $K = 1000$ ở 25 °C. $\Delta_\mathrm{r}G^\circ$ bằng bao nhiêu?
:::

Trong mục này có hai con số được đưa ra mà không có lí do: số 230 trong quy tắc cho bước nhỏ và số 5,708 trong định luật về năng lượng. Chúng có cùng một nguồn gốc. Cả hai xuất hiện vì ta đếm theo bước mười, mà thiên nhiên chẳng có lí do gì để làm thế. Có cơ số nào hợp hơn không?
