---
title: Những sai số mất đi
source: content/Q2-computational-chemistry/12-how-wrong-is-it/03-errors-that-go-away.md
source_hash: "221173a6"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học hiếm khi cần một năng lượng riêng lẻ. Họ cần một hiệu, và trong một hiệu, sai số có thể biến mất. Trong mục này bạn học xem khi nào thì nó biến mất, và cách chọn một câu hỏi để điều đó xảy ra.

## Hai số sai, một câu trả lời đúng {#sec:err-two-wrong}

Người ta đo chiều cao của hai người bạn bằng cùng một cái thước dây, và thước đã mất hai xentimet đầu. Cả hai chiều cao đều sai 2 cm. Ai cao hơn, và hơn bao nhiêu? Câu trả lời này thì đúng. Cái thước đã mắc cùng một sai số hai lần, và hiệu số không nhìn thấy nó.

Chương trình của chúng ta cũng làm y như vậy với methanol và ethanol. Cả hai giá trị tính được đều cao quá 6,7 kJ/mol. Đo thì ethanol nằm cao hơn methanol 0,4 kJ/mol. Tính thì nó cũng nằm cao hơn 0,4 kJ/mol. Bây giờ hãy lấy ethanol và ethyl acetate. Một chất sai +6,7, chất kia sai −3,4. Đo thì ethyl acetate nằm cao hơn ethanol 8,6 kJ/mol, còn tính thì nó nằm *thấp hơn* 1,5. Hai sai số đã đi về hai phía ngược nhau, và hiệu số sai 10,1 kJ/mol. Đến cả dấu cũng sai.

Vậy biết các sai số lớn bao nhiêu thì chưa đủ. Bạn phải biết chúng có đi cùng nhau không.

::: figure fig:err-hold-hands {fig=q2-12-errors-hold-hands width=1}
Các cặp hàng xóm, tức là hai phân tử cùng loại hơn kém nhau một nguyên tử carbon. Sai số của phân tử lớn gần bằng sai số của phân tử nhỏ. Độ tương quan là 0,95.
:::

@fig:err-hold-hands có 44 cặp hàng xóm. Nếu một phân tử trong cặp sai +6 thì phân tử kia cũng vậy. Vì sao lại thế? Vì cùng một phần dở của mô hình có mặt trong cả hai. Chương trình đặt một điện tích nào đó lên O và H của một alcohol, và điện tích ấy hơi sai. Nó sai theo cùng một cách ở methanol, ở ethanol và ở decanol.

::: law law:err-difference (Sai số của một hiệu) {lean="none: đồng nhất thức eq:prp-cross của tập F3 với dấu trừ, lấy trung bình trên một danh sách"}
Cho sai số của hai con số tính được có độ lệch chuẩn $s_1$ và $s_2$ và độ tương quan $r$. Khi đó sai số của hiệu giữa chúng có độ lệch chuẩn
$$ s = \sqrt{s_1^2 + s_2^2 - 2\,r\,s_1 s_2} . $$ {#eq:err-difference}
Các sai số trung bình cũng được trừ cho nhau. Khi $r = 0$, các bình phương cộng lại, như trong @law:prp-squares. Khi $r = 1$ và $s_1 = s_2$ thì không còn lại gì.
:::

Bạn đã biết cách suy ra điều này từ F3, ở đó hai kết quả đến từ cùng một cái pipet (@der:prp-shared). Ở đó sai số chung gây hại, vì các kết quả được cộng lại. Ở đây chúng ta trừ, và cũng số hạng ấy lại là một món quà. Khi một sai số rời khỏi một hiệu vì nó có mặt ở cả hai vế, ta gọi đó là **sự triệt tiêu sai số**.

::: example ex:err-cancel (Một người bạn đáng giá bao nhiêu?)
*Với mỗi phân tử trong hai phân tử, một phương pháp có sai số với độ lệch chuẩn 20 kJ/mol. Sai số của hiệu lớn bao nhiêu?*

*Không có liên hệ nào,* $r = 0$: $\sqrt{20^2 + 20^2} = 28$ kJ/mol. Hiệu số tệ hơn từng phần của nó.

*Với $r = 0{,}95$:* $\sqrt{400 + 400 - 2 \times 0{,}95 \times 400} = \sqrt{40} = 6{,}3$ kJ/mol.

*Với $r = 0{,}99$:* $\sqrt{8} = 2{,}8$ kJ/mol.

*So sánh với danh sách của chúng ta.* Hiệu của hai phân tử cùng loại sai 1,7 kJ/mol, tính theo căn của trung bình bình phương trên cả 481 cặp như vậy. Với hai phân tử khác loại thì là 5,3 kJ/mol. Chương trình vẫn thế. Câu hỏi thì khác.
:::

::: figure fig:err-cancel-or-add {fig=q2-12-cancel-or-add width=1 interactive=cancel-or-add}
Sai số của một hiệu theo độ tương quan của hai sai số, khi mỗi sai số là 20 kJ/mol. Phần lớn cái lợi đến ở cuối, từ 0,9 đến 1. Trên màn hình, bạn thay đổi độ tương quan và nhìn thấy 200 cặp.
:::

## Hãy đếm liên kết {#sec:err-count-the-bonds}

Làm sao tìm được hai phân tử có sai số đi cùng nhau, khi bạn chưa biết các sai số? Hãy nhìn vào các liên kết. Một phương pháp sai 5 kJ/mol cho một liên kết $\ce{C-H}$ thì cũng sai chừng ấy cho một liên kết $\ce{C-H}$ khác. Vậy hãy viết một phản ứng có cùng các liên kết ở cả hai vế.

::: definition def:err-isodesmic (Phản ứng isodesmic) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phản ứng isodesmic** có số liên kết của mỗi loại bằng nhau ở hai vế. Chỉ có hàng xóm của chúng thay đổi.
:::

Từ này gốc Hi Lạp và có nghĩa là "các liên kết bằng nhau". Những phản ứng như vậy thường chỉ có trên giấy [@wikipediaisodesmic2026]. Điều đó không sao. Nhiệt phụ thuộc vào điểm đầu và điểm cuối, không phụ thuộc vào con đường (@law:hea-hess), nên một phản ứng chưa cái bình nào từng thấy cũng tốt như mọi phản ứng khác.

::: figure fig:err-same-bonds {fig=q2-12-same-bonds-both-sides width=1}
Một phản ứng trên giấy. Một nhóm OH chuyển từ methanol sang ethane. Mỗi vế có một liên kết $\ce{C-C}$, một $\ce{C-O}$, một $\ce{O-H}$ và chín $\ce{C-H}$.
:::

Hãy đếm chúng trong @fig:err-same-bonds. Methanol có ba $\ce{C-H}$, một $\ce{C-O}$ và một $\ce{O-H}$. Methanol độc và hơi của nó cháy được [@pubchemmethanol2026], nhưng ở đây nó chỉ nằm trên giấy. Ethane có sáu $\ce{C-H}$ và một $\ce{C-C}$. Ở vế bên kia, ethanol có năm $\ce{C-H}$, một $\ce{C-C}$, một $\ce{C-O}$ và một $\ce{O-H}$, còn methane có bốn $\ce{C-H}$. Chín, một, một và một ở mỗi vế. Công thức làm rất ngắn.

::: algorithm alg:err-build (Dựng một phản ứng với các liên kết bằng nhau)
1. Viết phân tử bạn muốn ở vế phải.
2. Cắt nó trong đầu thành những mảnh nhỏ, mỗi mảnh có hai nguyên tử nặng. Đóng các đầu hở bằng H.
3. Viết những phân tử nhỏ này ở vế trái.
4. Các nguyên tử ở giữa bây giờ có mặt hai lần ở vế trái. Viết mỗi nguyên tử ấy một lần ở vế phải, đóng bằng H, chẳng hạn thành $\ce{CH4}$.
5. Đếm liên kết của từng loại ở cả hai vế. Nếu chúng không khớp, quay lại quy tắc 2.
6. Tra nhiệt đo được của mọi phân tử, trừ phân tử đầu tiên.
:::

Quy tắc 6 là cái giá. Các phân tử nhỏ phải có giá trị đo tốt, vì sai số của chúng đi thẳng vào câu trả lời của bạn.

## Ba con đường đến một nhiệt lượng {#sec:err-three-ways}

Chúng ta muốn một con số cho ethanol, là năng lượng của nó khi các hạt nhân đứng yên. Có ba con đường để tính.

- *Từ các nguyên tử:* $\ce{C2H5OH -> 2 C + 6 H + O}$. Cả tám liên kết đều đứt, và không có gì triệt tiêu.
- *Từ hai chất khí:* $\ce{2 CO + 4 H2 -> C2H5OH + H2O}$. Carbon monoxide là khí độc [@nhscarbonmonoxide2025], còn ở đây nó là một công thức. Các cặp electron vẫn là cặp, nhưng những liên kết mạnh biến thành những liên kết khác.
- *Với các liên kết bằng nhau:* $\ce{CH3OH + C2H6 -> C2H5OH + CH4}$.

Giá trị quy chiếu cho ba con đường là 3394,2; −363,1 và −21,3 kJ/mol, lấy từ bộ W4-11 [@karton2011]. Nếu một phương pháp là hoàn hảo thì con đường nào cũng cho đúng năng lượng của ethanol. Trước khi đọc tiếp, hãy xếp thứ tự cho cả ba. Trên con đường nào thì một phương pháp kém gây hại ít nhất?

Hãy đếm xem ở vế phải có gì mới. Trên con đường thứ nhất, cả tám liên kết của ethanol đều mất, và một sai số ở năng lượng của một liên kết được lặp lại tám lần với cùng một dấu. Trên con đường thứ hai, số cặp electron vẫn như trước, nhưng liên kết của carbon monoxide và các liên kết của hydrogen đã trở thành các liên kết $\ce{C-H}$, $\ce{C-C}$, $\ce{C-O}$ và $\ce{O-H}$. Nếu phương pháp sai ở loại này một kiểu, ở loại kia một kiểu, thì nó lộ ra ở đây. Trên con đường thứ ba, mỗi liên kết tìm được bạn của mình ở vế bên kia. Chỉ có hàng xóm là khác.

Đây là sai số của chín mức lí thuyết có thật.

| Phương pháp và bộ hàm | Từ các nguyên tử | Từ hai chất khí | Với liên kết bằng nhau |
| --- | ---: | ---: | ---: |
| HF/STO-3G | −421,5 | −103,3 | +10,3 |
| HF/cc-pVTZ | −900,3 | +85,2 | +3,2 |
| PBE/cc-pVTZ | +41,4 | −35,8 | +0,6 |
| B3LYP/6-31G* | −36,3 | +43,0 | +1,9 |
| B3LYP/cc-pVTZ | −23,0 | +18,3 | +1,2 |
| ωB97X-D/cc-pVTZ | −17,7 | −23,9 | +1,3 |
| MP2/cc-pVTZ | −50,5 | +13,8 | −1,3 |
| CCSD(T)/cc-pVDZ | −251,1 | +100,0 | +2,3 |
| CCSD(T)/cc-pVTZ | −84,0 | +30,0 | +0,2 |

Các sai số tính bằng kJ/mol, lấy số tính được trừ đi giá trị quy chiếu. Chúng tôi làm ra chúng từ các năng lượng riêng lẻ trong cơ sở dữ liệu CCCBDB [@cccbdbenergy2022]. Mỗi phân tử có cấu trúc do chính mức lí thuyết ấy tìm ra. Có một ngoại lệ là ethanol với CCSD(T), được đặt ở cấu trúc của B3LYP/6-31G*. Với methanol, một thay đổi như thế tốn chưa đến 1 kJ/mol.

Hãy cẩn thận với các dấu. Trên con đường thứ nhất, ethanol đứng ở vế trái của mũi tên, còn trên hai con đường kia nó đứng ở vế phải. Vậy dấu *trừ* ở cột đầu và dấu *cộng* ở các cột khác có cùng một nghĩa: năng lượng của ethanol ra cao quá. Ở dòng ωB97X-D, hai sai số đầu đều âm. Số thứ nhất đặt ethanol cao quá, số thứ hai đặt nó thấp quá.

::: figure fig:err-three-ways {fig=q2-12-three-ways-to-one-heat width=1}
Sai số của một năng lượng của ethanol theo ba con đường, cho sáu phương pháp với cc-pVTZ. Mọi cột có cùng thang đo. Các năng lượng lấy từ CCCBDB [@cccbdbenergy2022], giá trị quy chiếu là W4-11 [@karton2011].
:::

Hãy đi dọc theo dòng HF/cc-pVTZ. Từ các nguyên tử, nó sai 900 kJ/mol, hơn một phần tư của cả năng lượng. Từ hai chất khí, nó sai 85, và với liên kết bằng nhau thì sai 3. Phương pháp vẫn là một, ethanol cũng vẫn là một. Chỉ có câu hỏi đã đổi.

Bạn xếp thứ tự có đúng không? Con đường với liên kết bằng nhau tốt nhất ở cả chín dòng. Hai con đường kia thì gần nhau hơn bạn tưởng. Ở bảy dòng, con đường từ các chất khí thắng con đường từ các nguyên tử, và ở hai dòng thì không.

Bây giờ hãy nhìn dòng cuối. Trong nhiều phép thử, CCSD(T) là trọng tài, vậy mà ở đây nó lệch 84 kJ/mol với năng lượng từ các nguyên tử. B3LYP lệch 23. Trọng tài này không dùng được sao? Hãy so sánh hai dòng của CCSD(T). Một bộ hàm lớn hơn đã lấy đi hai phần ba sai số, nên ít nhất phần ấy thuộc về bộ hàm chứ không thuộc về phương pháp. Trong một phân tử có nhiều electron ở gần nhau hơn là trong các nguyên tử riêng lẻ, và một bộ hàm nhỏ cho chúng quá ít chỗ để tránh nhau. Vậy một phương pháp mà không kèm bộ hàm thì không có sai số nào để bạn gọi tên, và một mức lí thuyết mà không kèm câu hỏi thì cũng không.

Con đường thứ ba có một cái bẫy. Phản ứng với liên kết bằng nhau đòi hỏi ít ở phương pháp. Cả năng lượng của nó chỉ là 21 kJ/mol, và một phương pháp nói "không" cũng chỉ sai 21. Sai số của HF/STO-3G, 10 kJ/mol, trông nhỏ trong bảng, mà nó bằng nửa của cả năng lượng. Toàn bộ phần hoá học đã đi vào nhiệt đo được của ba phân tử kia. Như thế cũng được, miễn là bạn nói ra.

## Những sai số lớn dần {#sec:err-that-grow}

Hãy đi lại con đường từ các nguyên tử và làm cho phân tử dài thêm. Mỗi nhóm $\ce{CH2}$ mới đem theo hai liên kết $\ce{C-H}$ và một liên kết $\ce{C-C}$, và phương pháp lặp lại sai số nhỏ của nó thêm một lần.

::: figure fig:err-per-molecule {fig=q2-12-error-per-molecule-or-atom width=1}
Sai số của năng lượng tách một phân tử thành các nguyên tử, cho 18 phân tử và hai phương pháp với cc-pVTZ. Một nét đứt nối hai phân tử có công thức hơn kém nhau một $\ce{CH2}$. Các năng lượng lấy từ CCCBDB [@cccbdbenergy2022], giá trị quy chiếu là W4-11 [@karton2011].
:::

Các nét đứt trong @fig:err-per-molecule gần như song song. Có sáu lần một phân tử lớn thêm một $\ce{CH2}$, và lần nào sai số của CCSD(T)/cc-pVTZ cũng tăng từ 23 đến 29 kJ/mol, trung bình là 27. Với HF, lần nào cũng khoảng 290. Một sai số đến đều đặn như thế thì đoán trước được. Với ethanol nó là −84, vậy với propan-1-ol hãy chờ khoảng −111 kJ/mol.

Các điểm của B3LYP không rơi như vậy. Thêm một $\ce{CH2}$ thì sai số của nó thay đổi một lượng nào đó từ −10 đến +7 kJ/mol. Các sai số nhỏ hơn, và bạn không đoán được cái tiếp theo từ cái vừa rồi.

Vậy sai số tuyệt đối trung bình của loại năng lượng này phụ thuộc vào cỡ của các phân tử trong danh sách. Trong nghiên cứu ở @sec:err-tell-a-friend, các sai số lớn lên theo số nguyên tử, vì thế các tác giả cũng cho sai số tính trên mỗi nguyên tử [@pernot2018]. Nếu phân tử của bạn lớn gấp ba lần các phân tử trong danh sách, đừng chờ đợi sai số của danh sách.

::: example ex:err-fifteen (Một phương pháp và nhiều điểm số)
*Sai số tuyệt đối trung bình của HF/cc-pVTZ lớn bao nhiêu?*

*Với 18 phân tử của @fig:err-per-molecule, từ các nguyên tử,* nó là 546 kJ/mol.

*Với mười lăm phản ứng của Chương 2* (@sec:lev-fifteen-reactions), nó là 28 kJ/mol. Chúng được làm từ chính 18 phân tử ấy.

*Hãy chia nhóm mười lăm phản ứng.* Hai phản ứng có khí oxygen tham gia, và ở đó trung bình là 115 kJ/mol. Ba phản ứng khác có carbon monoxide, và ở đó là 30. Với mười phản ứng còn lại là 9,7.

*Với một phản ứng có liên kết bằng nhau,* nó đã là 3,2 kJ/mol.

*So sánh với một phương pháp tốt hơn.* Ở đúng sáu chỗ ấy, CCSD(T)/cc-pVTZ có 53; 9,0; 32; 10; 4,1 và 0,2 kJ/mol. Con số nào cũng nhỏ hơn, và chúng lên xuống theo cùng một kiểu.

*Vậy* câu hỏi không có một câu trả lời duy nhất. Từ chỗ tốt nhất đến chỗ tệ nhất, điểm số của HF thay đổi 170 lần. Giữa hai phương pháp, nó thay đổi từ 2 đến 16 lần. Khi một bài báo cho bạn một con số cho một phương pháp, trước hết hãy hỏi trong danh sách có những câu hỏi nào.
:::

## Đúng nhờ may mắn {#sec:err-luck}

Có một cách thứ hai để sai số triệt tiêu nhau, và nó không phải là bạn. Hai sai số có nguyên nhân khác nhau có thể trái dấu. Hãy đặt 15 alcohol và 21 ester của chúng ta vào một danh sách. Tính trung bình, các alcohol sai +6,0 còn các ester sai −2,8. Sai số trung bình của danh sách trộn là +0,9 kJ/mol. Trông như một phương pháp tốt. Nhưng cả hai loại đều sai, mỗi loại về một phía.

::: figure fig:err-luck {fig=q2-12-luck-has-two-errors width=1}
Hai loại phân tử trong một danh sách. Các alcohol sai về một phía và các ester sai về phía kia. Sai số trung bình của cả hai gộp lại, +0,9 kJ/mol, nằm ở chỗ không có phân tử nào của danh sách.
:::

Trung bình nhỏ ấy không nói gì về phân tử của bạn. Nếu nó là một alcohol, hãy chờ khoảng +6, còn nếu là một ester, hãy chờ khoảng −3. Trung bình ấy còn phụ thuộc vào cách trộn. Nếu số ester cùng kiểu nhiều gấp bốn, trung bình sẽ dời đến −1,5 kJ/mol, dù không phép tính nào thay đổi. Sai số *tuyệt đối* trung bình thì không bị lừa, vì trong nó các dấu không triệt tiêu được nhau. Với danh sách này nó là 4,2 kJ/mol. Vậy khi sai số trung bình nhỏ hơn hẳn sai số tuyệt đối trung bình, hãy đi tìm hai đống.

Làm sao phân biệt một người bạn với một lần may mắn? Hãy hỏi lí do. Trong phản ứng với liên kết bằng nhau, bạn nói được sai số *nào* mất đi và vì sao. Trong một trường hợp may mắn, bạn chỉ nói được là nó đã mất. May mắn chấm dứt khi bạn thay đổi một thứ, chẳng hạn cỡ của phân tử hay bộ hàm.

Bảng của @sec:err-three-ways có một trường hợp như thế. Từ các nguyên tử, HF lệch 421,5 kJ/mol với bộ hàm nhỏ nhất và lệch 900,3 với một bộ tốt. Sao bộ tốt hơn lại có thể tệ hơn? Hartree-Fock giữ một phân tử lại với nhau yếu quá nhiều. Bộ hàm nhỏ STO-3G đẩy về phía ngược lại và làm năng lượng liên kết lớn hơn 479 kJ/mol so với bộ tốt. Hai sai số trái dấu nhau, nên mức lí thuyết kém đã giấu cái này sau cái kia. Bộ tốt bỏ đi sai số của chính nó, và toàn bộ sai số của phương pháp lộ ra ngoài ánh sáng.

::: check chk:err-cancels
1. Hai phân tử có sai số +12 và +9 kJ/mol. Sai số của hiệu là bao nhiêu, và nó sẽ là bao nhiêu với +12 và −9?
2. Trong ba phản ứng ở @fig:err-build-check, phản ứng nào có liên kết bằng nhau ở cả hai vế? Hãy sửa một trong hai phản ứng còn lại.
3. Trong một danh sách, $s_1 = s_2 = 4$ kJ/mol và $r = 0{,}5$. Sai số của một hiệu lớn bao nhiêu?
4. Có người nói: "Tôi làm phép trừ, nên mọi sai số đều mất đi." Hãy đưa cho người ấy một trường hợp trong mục này mà chuyện lại ngược hẳn.
:::

::: figure fig:err-build-check {fig=q2-12-check-build-a-reaction width=1}
Ba phản ứng trên giấy. Hãy đếm liên kết của từng loại.
:::
