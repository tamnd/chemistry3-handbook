---
title: Chặt và lỏng
source: content/P4-chemical-kinetics/08-over-the-pass/04-tight-and-loose.md
source_hash: c5af282b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai con đèo có cùng độ cao. Một con đèo là khe hở giữa hai tảng đá, hẹp đến mức mỗi lần chỉ một người lách qua được, phải đi nghiêng. Con đèo kia là một đồng cỏ rộng. Trong cả hai thung lũng đều có một nghìn người đi lại như nhau. Sau một giờ, đồng cỏ đã cho nhiều người qua hơn hẳn.

Với một phân tử, "rộng" nghĩa là *nhiều trạng thái*. Ở một con đèo lỏng, các nguyên tử có thể dao động, uốn và xoay theo nhiều cách mà vẫn ở trên đèo. Ở một con đèo chặt, mỗi nguyên tử phải ở đúng chỗ của nó, và gần như mọi cách sắp xếp khác đều trượt khỏi đèo. Đó là điều mà entropy đếm (@fig:pas-tight-and-loose).

::: definition def:pas-entropy-of-activation (Entropy hoạt hoá) {lean="none: một định nghĩa"}
**Entropy hoạt hoá** $\Delta S^\ddagger$ là phần $-\mathrm{d}\Delta G^\ddagger/\mathrm{d}T$ của độ cao, phần thuộc về chỗ trên đèo so với chỗ trong thung lũng. Nó lớn hơn 0 với một con đèo lỏng và nhỏ hơn 0 với một con đèo chặt. Khi có nhiều hơn một hạt tham gia, nó gắn với một nồng độ chuẩn.
:::

::: figure fig:pas-tight-and-loose {fig=p4-08-tight-and-loose width=1}
Hai con đèo có cùng độ cao. Bên trái, một khe hở: chặt. Bên phải, một đồng cỏ: lỏng. Độ rộng của mũi tên là số người trong một giờ. Hình vẽ minh hoạ.
:::

## Dấu của entropy {#sec:pas-sign}

Ba kiểu giai đoạn cho bạn thấy cần tìm điều gì.

**Một liên kết đứt.** Ethane vỡ thành hai nửa, $\ce{C2H6 -> 2CH3}$. Ở trên đèo, liên kết dài đến mức hai nửa hầu như không còn cảm thấy nhau. Mỗi nửa bắt đầu xoay như một vật tự do. Trong thung lũng chúng không làm được điều này. Vậy con đèo lỏng, và entropy lớn hơn 0 (@fig:pas-bond-that-breaks).

::: figure fig:pas-bond-that-breaks {fig=p4-08-bond-that-breaks width=0.9}
Ethane, và hai nửa ở trên đèo. Các mũi tên cho thấy những chuyển động xoay được giải phóng. Hình vẽ minh hoạ.
:::

**Một vòng khép lại.** Một mạch có những liên kết xoay được, và hai đầu của nó lúc ở chỗ này, lúc ở chỗ kia. Để khép thành vòng, hai đầu phải gặp nhau. Mỗi liên kết của mạch phải dừng ở một vị trí, và sự xoay bị mất. Con đèo chặt, và entropy nhỏ hơn 0 (@fig:pas-ring-that-closes).

::: figure fig:pas-ring-that-closes {fig=p4-08-ring-that-closes width=1}
Ether $\ce{CH2=CH-O-CH2-CH=CH2}$ trên đường trở thành một aldehyde. Bên trái, mạch với ba liên kết xoay được. Bên phải, con đèo: sáu nguyên tử trong một vòng, và không gì xoay. Các đường gạch là những liên kết đang hình thành và đang đứt.
:::

**Hai hạt nhập lại.** Trước đó, mỗi hạt bay và xoay thế nào tuỳ ý. Ở trên đèo chúng đi cùng nhau, như một vật. Cả một nhóm chuyển động tự do bị mất. Entropy nhỏ hơn 0 rất nhiều, với chuẩn thường dùng là 1 mol/L hoặc 1 bar.

Các con số thật có đồng ý không? Một tuyển tập có phê phán từ năm 1970 có thừa số $A$ của hàng trăm phản ứng khí một phân tử [@benson1970]. Chúng tôi lấy sáu giá trị mà nó ưu tiên và đổi chúng thành entropy bằng @eq:pas-link.

| Chất phản ứng | Chuyện xảy ra ở trên đèo | $T$, K | $\log_{10}A$ | $\Delta S^\ddagger$, J/(K mol) |
| --- | --- | --- | --- | --- |
| ethane | vỡ thành hai $\ce{CH3}$ | 850 | 16,75 | +59 |
| 2,2,3,3-tetramethylbutane | vỡ thành hai nửa | 1050 | 16,07 | +44 |
| cyclobutane | một vòng mở ra | 725 | 15,6 | +38 |
| cyclopropane | một vòng mở ra | 750 | 15,2 | +30 |
| $\ce{CH2=CH-O-CH2-CH=CH2}$ | một vòng sáu khép lại | 455 | 11,70 | −33 |
| 1,5-hexadiene (có bốn D) | một vòng sáu khép lại | 530 | 11,1 | −46 |

Các dấu đúng như chúng ta đã nói. Giai đoạn của hai hạt không có ở đây, vì tuyển tập ấy không có giai đoạn nào như thế. Hãy lấy một giai đoạn từ tập về hoá học hữu cơ. Năm 1935, trong một dung dịch, ion iodide đổi chỗ với iodine của một phân tử hữu cơ, với $E_\mathrm{a} = \qty{75.4}{kJ/mol}$ và $k = \qty{7.7e-4}{L/(mol.s)}$ ở 25 °C [@hughes1935] (@sec:hil-two-heights ở O1). Vậy $\Delta H^\ddagger = \qty{72.9}{kJ/mol}$ và $\Delta G^\ddagger = \qty{90.8}{kJ/mol}$. Entropy là $(72{,}9 - 90{,}8)/298 = -0{,}060$ kJ/(K mol), tức −60 J/(K mol) ở 1 mol/L.

::: remark rem:pas-solvent-counts (Chất lỏng cũng tính vào)
Trong một chất lỏng, dung môi thuộc về con đèo. Khi hai ion trái dấu đến với nhau, các phân tử nước đang đứng có trật tự quanh chúng được giải phóng, và entropy có thể tăng dù hai hạt nhập lại. Khi một phân tử trung hoà bắt đầu tách thành ion, nước đi vào trật tự, và entropy có thể giảm dù một liên kết đứt. Vậy trong nước, dấu nói điều gì đó về *cả* đám đông ở trên đèo, chứ không chỉ về phân tử mà bạn đã vẽ.
:::

## Cùng độ cao, nhanh gấp mười một {#sec:pas-same-height}

Bây giờ hãy trở lại với điều bạn đoán ở đầu chương. Hai phản ứng "đi qua một ngọn đồi 90 kJ/mol", và một phản ứng nhanh gấp mười. Có thể như thế không?

Câu trả lời đúng là một câu hỏi: *bạn muốn nói độ cao nào?* Nếu 90 kJ/mol là $\Delta G^\ddagger$ của cả hai, ở cùng nhiệt độ, thì không thể (với $\kappa = 1$). $\Delta G^\ddagger$ là hằng số trong bộ quần áo khác, và độ cao bằng nhau là hằng số bằng nhau. Nếu 90 kJ/mol là $\Delta H^\ddagger$, hoặc là năng lượng hoạt hoá, hoặc là đỉnh của một đường cong năng lượng tính được, thì có thể. Một con đèo rộng hơn con đèo kia.

::: example ex:pas-same-height (Độ rộng mang lại gì?)
Cả hai giai đoạn có $\Delta H^\ddagger = \qty{90}{kJ/mol}$. Giai đoạn thứ nhất có $\Delta S^\ddagger = \qty{-10}{J/(K.mol)}$ và giai đoạn thứ hai có $\qty{+10}{J/(K.mol)}$. Tỉ số hai hằng số của chúng là
$$ \frac{k_2}{k_1} = \mathrm{e}^{20/\qty{8.3145}{}} = 11. $$
Trong con số này không có nhiệt độ. Ấm hay lạnh thì giai đoạn thứ hai vẫn nhanh gấp 11 lần. Trong hình của Arrhenius, hai giai đoạn là hai đường thẳng song song. Để có một thừa số mười, bạn cần $R\ln 10 = 19$ J/(K mol), và ở 25 °C điều này đáng giá đúng 5,7 kJ/mol như mọi khi: $298 \times 0{,}0191 = 5{,}7$.
:::

::: figure fig:pas-narrow-the-pass {fig=p4-08-narrow-the-pass width=1 interactive=narrow-the-pass}
Độ cao giữ nguyên, còn độ rộng thay đổi. Trên trang web bạn đặt độ rộng rồi đọc số người đi qua trong một giờ và entropy ứng với nó.
:::

Nếu hai giai đoạn có độ cao khác nhau *và* độ rộng khác nhau thì nhiệt độ quyết định ai thắng. Khi lạnh, đèo thấp hơn thắng. Khi nóng, đèo rộng hơn thắng, vì $T\Delta S^\ddagger$ tăng theo $T$. Vậy ngọn đồi thấp hơn không phải lúc nào cũng nhanh hơn. Một trong những ý nghĩ sai ở @sec:two-ideas-about-the-top dựng trên điều này.

## Một cánh tay đòn dài {#sec:pas-long-lever}

Entropy đến từ chỗ đường thẳng Eyring gặp $1/T = 0$. Đó chính là nơi xa xôi mà ở đó Chương 5 đọc thừa số $A$ (@sec:war-long-lever). Cánh tay đòn cũng như thế: khoảng cách đến cái trục lớn gấp tám lần bề rộng của các điểm năm 1921.

Vậy $\Delta S^\ddagger$ thừa hưởng chỗ yếu của $\ln A$. Theo @eq:pas-link, hai thứ ấy là một con số, chỉ khác thừa số $R$ và một hằng số. Một thừa số $A$ không chắc chắn đến một lần rưỡi trông vô hại. Cũng sự không chắc chắn ấy trong entropy là ± 3 J/(K mol), và bây giờ nó có thể quyết định một *dấu* (@fig:pas-entropy-from-far-away).

::: figure fig:pas-entropy-from-far-away {fig=p4-08-entropy-from-far-away width=1}
Năm điểm của năm 1921 ở bên phải, và trục $1/T = 0$ ở bên trái. Dải này chứa những đường thẳng mà các điểm cho phép, với một sai số chuẩn, vẽ rộng gấp mười lần thật. Entropy được đọc ở đầu bên trái.
:::

Vậy hãy nhìn một entropy hoạt hoá một cách cẩn thận. Một quy tắc đáng nhớ: sai số 1 kJ/mol trong enthalpy làm ra sai số khoảng 3 J/(K mol) trong entropy ở nhiệt độ phòng, vì $1000/318 = 3{,}1$. Một cái bảng tốt trải trên 40 độ cho bạn ± 1 kJ/mol, như bảng của năm 1921. Một cái bảng ba điểm với nhiễu 5 phần trăm có thể cho ± 9, và một entropy có thể mang sai dấu. Nếu một bài báo rút ra kết luận từ −8 J/(K mol), trước hết hãy tìm sai số.

## Một mối buộc do nhiễu tạo ra {#sec:pas-tie}

Chương 5 cho thấy độ dốc và thừa số bị buộc vào nhau (@fig:war-tied): một đường thẳng lỡ quá dốc thì gặp cái trục xa ở chỗ quá cao, mà nó vẫn đi qua giữa các điểm. Với con đèo, điều này có một hệ quả dễ bị bỏ qua.

Một $\Delta H^\ddagger$ quá lớn luôn đi cùng một $\Delta S^\ddagger$ quá lớn. Để xem mối buộc này chặt đến đâu, chúng tôi làm ra 300 bản sao tự đặt ra của cái bảng năm 1921, mỗi bản có một nhiễu mới 4 phần trăm, rồi vẽ cả 300 đường thẳng. @fig:pas-tied cho thấy các cặp. Chúng nằm trên một đường hẹp của riêng chúng, dù trong hoá học chẳng có gì thay đổi.

::: figure fig:pas-tied {fig=p4-08-enthalpy-and-entropy-tied width=0.9}
Ba trăm bản sao tự đặt ra của một cái bảng. Mỗi vòng tròn là enthalpy và entropy của một bản sao. Đường thẳng có độ dốc 317,5 K, nhiệt độ trung bình của các lần đo. Mọi vòng tròn thuộc về cùng một phản ứng. Nhiễu tự đặt ra.
:::

Độ dốc của đường này là một nhiệt độ. Bạn đoán được là nhiệt độ nào: nhiệt độ ở giữa các điểm, lấy theo trung bình của $1/T$. Ở đó mọi đường thẳng cắt nhau, nên ở đó $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$ hầu như không đổi từ bản sao này sang bản sao khác.

Điều này quan trọng khi bạn đọc các bài báo. Thường có người nghiên cứu một họ phản ứng tương tự nhau và vẽ $\Delta H^\ddagger$ theo $\Delta S^\ddagger$ của chúng. Các điểm nằm trên một đường thẳng, và bài báo nói đến một định luật của tự nhiên. Có thể đúng là thế. Nhưng năm 1976, ba tác giả cho thấy rằng sai số cũng làm được như vậy. Trong phần tóm tắt, họ nói rằng những đường thẳng như thế "trong phần lớn trường hợp" giải thích được là một hệ quả giả của thống kê hoặc của cách xử lí dữ liệu. Họ thêm rằng một hệ số tương quan lớn hơn 0,95 "không có nghĩa là có nguyên nhân hoá học" [@krug1976]. Họ cũng đưa ra một phép thử. Hãy vẽ $\Delta H^\ddagger$ theo $\Delta G^\ddagger$ ở nhiệt độ trung bình của các lần đo. Hai đại lượng này không bị nhiễu buộc vào nhau. Nếu ở đó vẫn còn một quy luật thì đó là hoá học.

::: check chk:tight-and-loose
1. @fig:pas-check-sign cho thấy bốn giai đoạn. Hãy nêu dấu của $\Delta S^\ddagger$ cho từng giai đoạn, trước khi bạn nhìn vào bất kì con số nào.
2. Một giai đoạn có $A = \qty{2e10}{1/s}$ ở gần 25 °C. Con đèo của nó chặt hay lỏng, và $\Delta S^\ddagger$ bằng bao nhiêu?
3. Đèo X có $\Delta H^\ddagger = \qty{80}{kJ/mol}$ và $\Delta S^\ddagger = \qty{-40}{J/(K.mol)}$. Đèo Y có 100 kJ/mol và +20 J/(K mol). Ở nhiệt độ nào thì chúng nhanh như nhau?
4. Có người báo cáo $\Delta S^\ddagger = -4 \pm 12$ J/(K mol) và nói rằng con đèo chặt. Bạn nói gì?
:::

::: figure fig:pas-check-sign {fig=p4-08-check-sign width=1}
Dành cho câu hỏi 1 của phần tự kiểm tra. Bốn giai đoạn trong một chất khí: một mạch khép thành vòng, một liên kết đứt, hai phân tử nhập lại, và một vòng cứng mở ra.
:::

Đến giờ, các số đếm vẫn nấp trong một chữ cái, chữ của entropy. Với một phân tử nhỏ, bạn có thể viết hết từng số ra. Ba nguyên tử hydrogen là đủ nhỏ.
