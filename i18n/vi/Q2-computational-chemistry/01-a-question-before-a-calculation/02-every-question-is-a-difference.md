---
title: Mỗi câu hỏi là một hiệu số
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/02-every-question-is-a-difference.md
source_hash: "7706ade5"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một năng lượng toàn phần không nói được điều gì mà nhà hoá học muốn hỏi. Hai năng lượng thì có thể nói rất nhiều, nếu chúng được tính theo cùng một cách. Trong mục này bạn học cách tìm ra hai phép tính đứng sau một câu hỏi, và nhận ra khi nào một hiệu số không phải là câu trả lời.

## Tìm hai lần chạy {#sec:pln-two-runs}

Hãy nghĩ đến những câu người ta hay hỏi nhà hoá học. Phân tử này hay ở hình dạng nào hơn? Phản ứng này có toả nhiệt không? Thêm một nhóm methyl vào đây thì nó có dễ xảy ra hơn không? Trong nước nó có mạnh hơn trong pha khí không? Trông chúng khác nhau, mà câu nào cũng có hai vế.

::: figure fig:pln-question-as-difference {fig=q2-01-question-as-a-difference width=1}
Bốn câu hỏi và hai vế của mỗi câu. Hình dạng này và hình dạng kia, trước và sau, không có và có, chỗ này và chỗ kia.
:::

Hai câu cuối cần nhiều hơn hai lần chạy. Một phân tử khó xoay khi đỉnh đồi của nó cao hơn đáy thung lũng nhiều. Vậy mỗi vế của câu thứ ba đã là một hiệu số rồi, đỉnh trừ đáy, và trong mỗi hiệu ấy các nguyên tử đều cân bằng. Câu thứ tư cũng thuộc loại này: "mạnh hơn" là so một bước trong nước với đúng bước ấy trong pha khí.

::: law law:pln-difference (Câu hỏi là một hiệu số) {lean="none: một quy tắc làm việc tốt, không phải một mệnh đề toán học"}
Một câu hỏi hoá học đòi hỏi hiệu của hai con số. Hai con số ấy phải được tính theo cùng một cách: cùng phương pháp, cùng các hàm, cùng các thiết lập, và ở hai vế có cùng các nguyên tử và cùng số electron.
:::

Ta mang theo hai câu hỏi về ethanol suốt cả chương. Ở đây nó chỉ là chín hạt nhân trên giấy.

**Câu hỏi 1.** *Ethanol và dimethyl ether có cùng công thức, $\ce{C2H6O}$. Chất nào nằm thấp hơn, và thấp hơn bao nhiêu?* Bạn đã gặp cặp này trong Tập S14 (@sec:shr-one-formula-two-molecules). Dimethyl ether là một chất khí dễ bắt lửa [@cameodimethylether2026]. Hai lần chạy là mỗi chất một phân tử.

**Câu hỏi 2.** *Nhóm $\ce{O-H}$ của ethanol có thể chỉ ra xa mạch carbon, hoặc gập sang bên. Hình dạng nào nằm thấp hơn, và thấp hơn bao nhiêu?* Hai lần chạy là cùng một phân tử ở hai hình dạng.

Cả hai câu đều có đáp án đo được. Theo enthalpy tạo thành của hai chất khí, dimethyl ether nằm cao hơn ethanol 49,9 ± 2,1 kJ/mol ở 25 °C [@nistethanolgas2026; @nistdimethylether2026]. Còn theo ánh sáng mà chất khí hấp thụ, dạng gập của ethanol nằm cao hơn dạng thẳng khoảng 0,5 kJ/mol [@nandi2022]. Một khoảng chênh lớn và một khoảng chênh tí xíu, cho cùng chín nguyên tử. Hãy nhớ hai con số này, vì @sec:pln-four-is-enough sẽ rút ra từ chúng một bài học.

## Cái gì triệt tiêu {#sec:pln-what-cancels}

Năng lượng toàn phần của mỗi phân tử sai cỡ một nghìn kilôjun. Khoảng chênh bạn tìm là 50. Hiệu của hai con số như thế thì dùng được vào việc gì?

Hãy nhìn vào số. Cơ sở dữ liệu công khai CCCBDB giữ năng lượng của nhiều phân tử nhỏ, tính bằng nhiều phương pháp [@cccbdbenergy2022]. Chúng tôi lấy ethanol và dimethyl ether từ đó, theo hai phương pháp với bảy bộ hàm. Tên các bộ hàm được giải thích ở Chương 3. Từ trên xuống dưới, bộ hàm lớn dần, chỉ có một ngoại lệ: 6-31G** và cc-pVDZ lớn gần như nhau. Mỗi phân tử đứng ở hình dạng thấp nhất mà chính dòng của nó tìm ra.

| Bộ hàm | Ethanol dạng thẳng theo Hartree-Fock, $E$ theo $E_\mathrm{h}$ | Ether − ethanol theo Hartree-Fock, kJ/mol | Ether − ethanol theo B3LYP, kJ/mol |
| --- | --- | --- | --- |
| STO-3G | −152,13268 | −3,2 | −16,4 |
| 3-21G | −153,22268 | 24,9 | 15,7 |
| 6-31G* | −154,07575 | 28,9 | 23,0 |
| 6-31G** | −154,09016 | 42,1 | 34,8 |
| cc-pVDZ | −154,09278 | 42,9 | 36,3 |
| cc-pVTZ | −154,14366 | 43,1 | 42,3 |
| cc-pVQZ | −154,15557 | 44,0 | 44,5 |

::: figure fig:pln-what-cancels {fig=q2-01-what-cancels width=1}
Ethanol và dimethyl ether theo Hartree-Fock với bảy bộ hàm. Bên trái là hai năng lượng toàn phần, tính từ giá trị thấp nhất của đồ thị. Chúng rơi 5300 kJ/mol mà vẫn đi sát bên nhau. Bên phải là hiệu của hai năng lượng, trên một thang mịn hơn khoảng tám mươi lần. Đường đứt nét là nhiệt đo được, 49,9 kJ/mol.
:::

Đọc cột thứ hai từ trên xuống. Năng lượng của ethanol rơi 5311 kJ/mol, gấp một trăm lần khoảng chênh ta tìm. Giờ đọc cột thứ ba. Khoảng chênh nhích đi 47 kJ/mol, cỡ một phần trăm của số kia. Trong ba dòng cuối, năng lượng toàn phần còn rơi 165 kJ/mol, mà khoảng chênh chỉ nhích 1. Sao lại thế được?

Sai số của năng lượng toàn phần nằm phần lớn ở gần các hạt nhân. Ở đó electron chạy nhanh và chen chúc, và một bộ hàm nhỏ tả chúng rất dở. Nhưng nó tả dở *như nhau* trong cả hai phân tử, vì cả hai có cùng hai nguyên tử carbon và cùng một nguyên tử oxygen. Khi lấy hiệu, phần này biến mất. Còn lại là phần sai số mà hai phân tử không có chung, và ở đây nó nhỏ hơn khoảng một trăm lần.

Lại là ông thuyền trưởng trên tàu. Cái cân tàu có thể sai mười tấn. Nếu cả hai lần nó đều sai đúng mười tấn ấy thì ông thuyền trưởng vẫn nặng 70 kg.

Sự triệt tiêu có giới hạn, và bảng cũng cho thấy điều đó. Bộ hàm nhỏ nhất đặt ether *thấp hơn* ethanol, theo cả hai phương pháp. Và hãy nhìn bước từ 6-31G* đến 6-31G**. Các hàm mới nằm trên các nguyên tử hydrogen. Ethanol có một nguyên tử hydrogen gắn vào oxygen, ether thì không. Vậy các hàm mới giúp ethanol nhiều hơn, và khoảng chênh nhảy lên 13 kJ/mol. Cái gì hai phân tử không có chung thì không triệt tiêu.

Quy tắc này có cái giá của nó, nằm trong mấy chữ "theo cùng một cách". Hãy lấy ethanol từ một dòng của bảng và ether từ dòng khác (@fig:pln-apples).

::: figure fig:pln-apples {fig=q2-01-apples-and-pears width=1}
Hai con số từ hai dòng của bảng. Không có gì triệt tiêu, và hiệu số nói về hai bộ hàm chứ không nói về hai phân tử.
:::

Ethanol với cc-pVDZ và ether với cc-pVTZ cho −90 kJ/mol: ether hoá ra nằm sâu dưới ethanol. Đổi ngược lại thì bạn được +176. Cả hai đều sai hơn 100 kJ/mol, và trong các con số không có gì báo cho bạn biết. Sai lớn cỡ này thì có khi bạn nhận ra. Trường hợp nguy hiểm là khi sai nhỏ: một bài báo lấy một con số từ chương trình của mình, con số kia từ bảng của người khác, với các thiết lập "gần như giống nhau". Khi ấy hiệu số sai 5 hay 20 kJ/mol, mà trông nó cũng như mọi hiệu số khác.

## Các nguyên tử phải cân bằng {#sec:pln-balance}

Cô bạn lại viết. "Mình tính cả ethanol rồi. Nó được −154,09 $E_\mathrm{h}$, còn nước chỉ có −76,03. Vậy ethanol bền gấp đôi nước à?"

::: figure fig:pln-which-is-lower {fig=q2-01-check-which-is-lower width=1}
Hai phân tử và hai năng lượng, theo Hartree-Fock với cc-pVDZ. Trước khi đọc tiếp: phân tử nào "bền hơn", và bền hơn so với cái gì?
:::

::: misconception mis:pln-lower-is-stabler (Số thấp hơn là phân tử bền hơn)
Nghe thì đúng, vì trên cùng một mặt thế năng, thấp hơn *đúng là* bền hơn. Thế là người ta mang quy tắc ấy sang hai phân tử khác nhau. Ở đó nó hỏng, như @sec:pln-what-it-counts cho bạn thấy. Mỗi con số được đếm từ đống hạt nhân và electron của riêng nó, mà hai đống thì khác nhau. Chúng tôi đoán rằng ai lần đầu nhìn một danh sách năng lượng toàn phần cũng dễ mắc lỗi này. Chúng tôi không tìm thấy nghiên cứu nào về nó.
:::

Ethanol có 26 electron và chín hạt nhân. Nước có 10 electron và ba hạt nhân. Mỗi phân tử được đếm từ đống hạt của riêng nó. Đống lớn hơn thì rơi sâu hơn, dù phân tử của nó có bền hay không. Vậy câu trả lời cho cô bạn là không. Muốn so thì hai vế phải là cùng một đống, và phương trình của một phản ứng cho bạn đúng điều đó (@fig:pln-balance).

::: figure fig:pln-balance {fig=q2-01-atoms-must-balance width=1}
Hai vế có cùng các hạt nhân và cùng số electron. Chỉ khi ấy số không mới biến mất, và hiệu số mới thuộc về phản ứng.
:::

Với $\ce{CH3OCH3 -> C2H5OH}$, mỗi vế có hai nguyên tử carbon, sáu nguyên tử hydrogen, một nguyên tử oxygen và 26 electron, nên hiệu số có nghĩa. Với "nước so với ethanol" thì không có phương trình như thế, trừ khi bạn thêm những phân tử khác vào. "A có bền hơn B không?" chỉ là một câu hỏi trọn vẹn khi A có thể biến thành B, ít nhất là trên giấy.

## Từ E đến một thứ đo được {#sec:pln-from-e-to-h}

Dòng cuối của bảng nói rằng theo B3LYP, ether nằm cao hơn ethanol 44,5 kJ/mol. Phép đo nói 49,9. Vậy phương pháp sai 5,4 kJ/mol à? Khoan đã. Hai con số không đếm cùng một thứ. Con số tính được giữ các hạt nhân đứng yên. Trong nhiệt lượng kế, các hạt nhân chuyển động, và ngay ở 0 K mỗi dao động vẫn giữ nửa lượng tử. Vậy không thể đem hiệu trần trụi của $E$ so với một nhiệt đo được [@bursch2022].

::: example ex:pln-ethanol-and-ether (Ether nằm trên ethanol, từ E đến nhiệt)
*Ở 25 °C, enthalpy của khí dimethyl ether cao hơn enthalpy của khí ethanol bao nhiêu?*

*Ba phần.* Tất cả theo B3LYP với cc-pVTZ, vì ở dòng này cơ sở dữ liệu có cả các dao động [@cccbdbenergy2022]. Dòng đầu, với hai phân tử, tính theo $E_\mathrm{h}$, mọi thứ còn lại theo kJ/mol.

| Phần | Ethanol dạng thẳng | Ether | Ether − ethanol |
| --- | --- | --- | --- |
| $E$, các hạt nhân đứng yên | −155,10598 | −155,08986 | 42,3 |
| nửa lượng tử cho mỗi dao động trong 21 dao động | 209,1 | 208,3 | −0,8 |
| làm ấm từ 0 K đến 25 °C | 13,8 | 13,9 | 0,0 |

Ở dòng cuối, hiệu số trước khi làm tròn là 0,04, nên 13,8 và 13,9 mới đứng cạnh 0,0.

*Tổng.* $42{,}3 - 0{,}8 + 0{,}0 = \qty{41.5}{kJ/mol}$.

*So sánh.* Giá trị đo được 49,9 ± 2,1 đếm đúng thứ ấy. Vậy phép tính thấp hơn 8,4 kJ/mol, gấp bốn lần dải sai số của phép đo.

*Những gì đã bỏ qua.* Một phần các phân tử ethanol ở dạng gập chứ không thẳng. Theo câu hỏi 2, điều này làm trung bình đổi chưa đến nửa kilôjun. Các dao động được tính như thể lò xo nào cũng hoàn hảo, và phần lớn sai số ấy biến mất khi lấy hiệu.
:::

Bạn chưa cần biết dòng thứ hai và thứ ba được tính ra sao. Đó là việc của Chương 6. Bây giờ chỉ cần rút ra một điều từ ví dụ: chuyển động làm khoảng chênh này đổi chưa đến 1 kJ/mol, nên gần như toàn bộ chỗ sai thuộc về phương pháp và bộ hàm của nó. Sở dĩ như vậy là vì hai phân tử có cùng số dao động, và phần lớn các dao động ấy giống nhau. Trong một phản ứng ghép hai phân tử thành một, chuyển động nặng cân hơn nhiều. Muốn thấy điều này, trước khi so bạn phải hỏi từng con số trong hai con số đếm cái gì.

::: check chk:pln-differences
1. Nhìn @fig:pln-find-runs. Hai lần chạy nào trả lời từng câu hỏi?
2. Hai lần chạy để tìm khoảng chênh giữa hai hình dạng dùng cùng phương pháp và cùng bộ hàm, nhưng một lần được khởi động với lưới điểm mịn hơn lần kia. Quy tắc có được giữ không?
3. Trong một bảng, các năng lượng toàn phần sai 0,4 $E_\mathrm{h}$, còn các hiệu số thì đúng đến 4 kJ/mol. Bao nhiêu phần trăm của sai số đã triệt tiêu?
4. Cô bạn hỏi: "Oxygen hay nitrogen bền hơn?" Hãy cho cô hai câu hỏi trọn vẹn mà có thể cô đang muốn hỏi.
:::

::: figure fig:pln-find-runs {fig=q2-01-check-find-the-two-runs width=1}
Dành cho câu 1 của @chk:pln-differences. Ba câu hỏi, mỗi câu có hai ô trống cho hai lần chạy.
:::
