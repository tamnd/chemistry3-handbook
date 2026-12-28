---
title: Một liên kết, hay trung bình của bốn
source: content/O3-physical-organic-chemistry/02-bond-energies-and-strain/01-one-bond-or-the-mean.md
source_hash: f27fb5f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn lửa không cân từng liên kết. Nó cân cả phân tử, với mọi liên kết và mọi nỗi khó chịu của phân tử ấy trong một tổng. Từ nhiều tổng như vậy, các nhà hoá học đã lập ra những bảng có một con số cho liên kết C−H và một con số cho liên kết C−C, như thể mỗi loại chỉ có một. Trước khi dùng chúng để tìm giá của một cái khớp bị uốn, chúng ta nên biết các con số ấy là gì.

::: figure fig:str-three-views {fig=o3-02-three-views-strain width=1}
Ba góc nhìn về một chất khí. Bạn nhìn thấy ngọn lửa, bạn vẽ một cái vòng, còn nhiệt lượng kế cho một giá trị nhiệt của cả phân tử. Không có gì trên trang này là ảnh chụp.
:::

## Tháo rời methane {#sec:str-four-steps}

Hãy bắt đầu với một phân tử chỉ có liên kết C−H, bốn liên kết và cả bốn như nhau. Giật ra một nguyên tử hydrogen. Rồi nguyên tử tiếp theo, rồi tiếp theo nữa, cho đến khi chỉ còn trơ một nguyên tử carbon.

$$ \ce{CH4 -> CH3 + H}, \quad \ce{CH3 -> CH2 + H}, \quad \ce{CH2 -> CH + H}, \quad \ce{CH -> C + H} $$

Bốn liên kết như nhau thì bốn cái giá có như nhau không? Hãy nói có hoặc không trước khi nhìn vào @fig:str-four-steps.

::: figure fig:str-four-steps {fig=o3-02-first-bond-and-mean-bond width=1}
Bốn bước của methane, tính ra từ nhiệt tạo thành của methane, của ba mảnh của nó và của hai loại nguyên tử [@linstrom2026]. Đường nét gạch là giá trị trung bình. Không bước nào nằm trên đường ấy.
:::

Các bước tốn 438, 459, 426 và 341 kJ/mol. Nguyên tử hydrogen cuối cùng rời ra với cái giá thấp hơn nguyên tử đầu tiên gần một trăm. Và hãy nhìn giá trị trung bình, 416 kJ/mol. Đó là con số trong các bảng năng lượng liên kết (@def:bon-bond-energy), vậy mà *không bước nào* trong bốn bước có con số ấy.

Sao lại thế được? Trong methane, bốn liên kết như nhau, nên liên kết nào cũng sẽ tốn 438 nếu nó là liên kết *đầu tiên*. Nhưng sau bước thứ nhất thì không còn methane nữa. Liên kết tiếp theo bị phá trong $\ce{CH3}$, một hạt khác: phẳng, với một electron độc thân. Cái mà ta gọi là "liên kết C−H thứ hai của methane" chính là liên kết thứ nhất của một hạt khác.

Vậy có hai đại lượng khác nhau, và chúng cần hai cái tên khác nhau.

::: definition def:str-bond-dissociation-energy (Năng lượng phân li liên kết) {lean="none: định nghĩa bằng nhiệt đo được của một bước"}
**Năng lượng phân li liên kết** của một liên kết là biến thiên enthalpy khi đúng một liên kết này của đúng một phân tử này đứt ra trong pha khí, và mỗi nguyên tử trong hai nguyên tử giữ lại một electron. Ở đây nó được cho ở 298 K.

Năng lượng liên kết *trung bình* là enthalpy để phá mọi liên kết cùng một loại trong một phân tử, chia cho số liên kết ấy.
:::

Hãy đọc lại câu thứ nhất: *đúng một liên kết này của đúng một phân tử này*. Đó là năng lượng của một bước, đi từ trạng thái này sang trạng thái khác. Nó không phải là một tính chất nằm chờ sẵn trong liên kết.

::: figure fig:str-take-one {fig=o3-02-take-one-hydrogen width=1}
Từ một phân tử đến hai mảnh. Năng lượng phân li liên kết là khoảng cách giữa hai mức. Nó cần nhiệt của ba thứ: phân tử, mảnh có electron độc thân, và nguyên tử hydrogen.
:::

@fig:str-take-one cho thấy trên thực tế người ta làm ra một con số như vậy thế nào. Viết bằng kí hiệu, cho một phân tử $\ce{RH}$,

$$ D(\ce{R-H}) = \Delta_\text{f}H(\ce{R}) + \Delta_\text{f}H(\ce{H}) - \Delta_\text{f}H(\ce{RH}). $$

Nhiệt của phân tử có được từ một ngọn lửa. Nhiệt của mảnh R mới là phần khó, vì một gốc tự do chỉ sống trong chớp mắt. Người ta tìm nó từ các phản ứng nhanh hoặc từ các ion, với sai số vài kJ/mol. Chúng tôi in các số nguyên, và chẳng ai dám cược nhiều vào chữ số cuối cùng.

## Nguyên tử hydrogen nào đi trước? {#sec:str-which-first}

Bây giờ là một phân tử có những vị trí khác nhau. 2-Methylbutane có mười hai nguyên tử hydrogen ở bốn loại nguyên tử carbon.

::: figure fig:str-which-hydrogen {fig=o3-02-which-hydrogen-goes-first width=1}
2-Methylbutane với ba loại liên kết C−H của nó. Các năng lượng là của những phân tử mẫu ethane, propane và 2-methylpropane. Liên kết yếu nhất nằm ở nguyên tử carbon có ba carbon bên cạnh.
:::

Bạn đã gặp thứ tự này ở @sec:rad-weakest: liên kết ở nguyên tử carbon có một carbon bên cạnh là bền nhất, rồi đến hai, rồi đến ba. Ở đó các con số lấy từ một bài tổng quan. Đây là con đường thứ hai đến chúng. Chúng ta lấy nhiệt tạo thành của bốn phân tử và của các gốc tự do của chúng từ WebBook rồi đặt vào công thức ở trên.

::: example ex:str-weakest (Liên kết yếu nhất từ ba giá trị nhiệt)
**Một liên kết C−H của 2-methylpropane.** *Nhiệt tạo thành của phân tử là −134,2 kJ/mol, của gốc tự do thiếu nguyên tử hydrogen ở giữa là 48,0, và của một nguyên tử hydrogen là 218,0 [@linstrom2026]. Liên kết này tốn bao nhiêu?*

*Lời giải.*
$$ D = \qty{48.0}{} + \qty{218.0}{} - (\qty{-134.2}{}) = \qty{400.2}{kJ/mol}. $$

*Kiểm tra.* Bài tổng quan ghi 404 [@blanksby2003]. Hai số lệch nhau 4 kJ/mol, cỡ bằng sai số nhiệt của các gốc tự do. Cả hai đều nằm thấp hơn hẳn số 440 của methane.
:::

::: figure fig:str-ladder {fig=o3-02-ladder-of-c-h width=1}
Liên kết C−H thứ nhất của sáu phân tử theo hai cách: dấu đặc từ các giá trị nhiệt của WebBook [@linstrom2026], dấu rỗng từ một bài tổng quan [@blanksby2003]. Hai cách không bao giờ lệch nhau quá 4 kJ/mol. Đường nét gạch là trung bình của bốn liên kết trong methane.
:::

Cái thang ở @fig:str-ladder đi từ 375 kJ/mol đến 474. Đầu thấp là toluene, một chất lỏng dễ bắt lửa và có thể gây hại cho thai nhi [@pubchem2026]. Nguyên tử hydrogen của nó rời ra từ nhóm $\ce{CH3}$. Đầu cao là benzene, một chất lỏng có thể gây ung thư [@pubchem2026]. Nếu chỉ dùng một "năng lượng của liên kết C−H" thì có thể sai đến 60 kJ/mol. Với tốc độ ở nhiệt độ phòng, đó là một thừa số mười tỉ.

Vì sao ở nguyên tử carbon giữa của 2-methylpropane thì tốn ít như vậy? Câu trả lời quen thuộc là liên kết ấy yếu. Nhưng năng lượng liên kết là hiệu của hai mức, nên lúc nào cũng có hai câu trả lời. Có thể phân tử đứng cao. Hoặc là các mảnh đứng thấp. Khi nguyên tử hydrogen đã đi rồi, phần còn lại không giữ nguyên như cũ: nguyên tử carbon trở nên gần như phẳng, và electron của các nhóm bên cạnh cho nó mượn một ít mật độ (@sec:rad-weakest). Mọi sự thả lỏng ấy đều nằm trong con số. Trả lại phần năng lượng ấy là các *mảnh*, sau khi liên kết đã mất.

::: remark rem:str-both-ends (Một hiệu có hai đầu)
Mỗi khi có ai giải thích một hiệu mà chỉ nhìn vào một đầu, bạn hãy hỏi về đầu kia. Chương này sẽ cần câu hỏi ấy ba lần nữa: cho sức căng của một vòng, cho việc chọn mốc của sức căng ấy, và cho tốc độ mở của vòng.
:::

## Câu hỏi của bạn cần con số nào? {#sec:str-which-number}

Vậy là có hai đại lượng. Khi nào thì dùng cái nào?

Hãy xem trong câu hỏi của bạn có chuyện gì xảy ra. Nếu một phản ứng *bắt đầu* bằng việc phá một liên kết thì bước đầu tiên mới đáng kể, và nó chọn liên kết yếu nhất mà nó tìm được. Giá trị trung bình không nói gì về chuyện đó. Còn nếu bạn muốn nhiệt của cả một phản ứng, và mọi liên kết của một phân tử đều vào tổng, thì giá trị trung bình là chỗ bắt đầu tạm được. Bốn bước của methane cộng lại là 1663 kJ/mol, và bốn lần giá trị trung bình cũng bằng thế, theo định nghĩa.

Còn giá trị trung bình của các phân tử *khác* thì sao? Một bảng có một số cho C−H và một số cho C−C coi phân tử nào cũng như một túi liên kết. Hãy xem bảng ấy làm gì với hai phân tử có cùng công thức $\ce{C6H14}$, hexane và 2,2-dimethylbutane. Cả hai có năm liên kết C−C và mười bốn liên kết C−H, nên với cái bảng thì chúng là một. Nhiệt tạo thành đo được là −167,2 và −185,6 kJ/mol. Sai 18 kJ/mol thì cũng ổn nếu chỉ nhìn qua một ngọn lửa. Với những ống hút bị uốn của chúng ta thì như thế là quá nhiều, vì *toàn bộ* giá của vài vòng cũng chẳng lớn hơn bao nhiêu.

::: figure fig:str-check-one-or-mean {fig=o3-02-check-one-or-mean width=1}
Dành cho @chk:str-one-or-mean. Bên trái là bốn câu hỏi. Bên phải là hai con số cho một loại liên kết.
:::

::: check chk:str-one-or-mean
1. Hãy nối mỗi câu hỏi ở @fig:str-check-one-or-mean với con số mà nó cần. Có một câu không cần số nào trong hai số ấy. Câu nào?
2. Các bước của nước là 499 kJ/mol cho $\ce{H2O -> OH + H}$ và 428 cho $\ce{OH -> O + H}$ [@linstrom2026]. Giá trị trung bình là bao nhiêu, và con số nào cho bạn biết liên kết nào đứt trước trong một hỗn hợp nước và methane?
3. Một người bạn nói: "Liên kết trong toluene yếu, vậy toluene phải có năng lượng cao." Bạn ấy đã bỏ quên điều gì?
:::

Chúng ta cần một thứ tốt hơn cái túi liên kết. Nhiệt của một alkane phải tính đúng đến hai hoặc ba kJ/mol, rồi ta mới nói được rằng một vòng *quá* đắt. Hoá ra chỉ cần một thay đổi nhỏ. Đừng đếm liên kết. Hãy đếm nhóm.
