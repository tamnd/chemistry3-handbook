---
title: Một phân tử ghép từ các nhóm
source: content/O3-physical-organic-chemistry/02-bond-energies-and-strain/02-a-molecule-from-groups.md
source_hash: 27d8ce52
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy propane và kéo dài mạch của nó, mỗi lần thêm một nhóm $\ce{CH2}$: butane, pentane, hexane và cứ thế. Nhiệt tạo thành thay đổi ra sao?

Bạn có thể lập luận như thế này. Trong một mạch dài, mỗi nhóm $\ce{CH2}$ mới nằm giữa hai nhóm khác trông y hệt nó. Nó không thể biết mạch dài bao nhiêu. Vậy nhóm nào cũng phải làm nhiệt thay đổi một lượng như nhau.

Đó là một lời dự đoán, và nó có thể thua. Nếu ở sâu bên trong mạch vẫn còn cảm thấy hai đầu, hoặc nếu các mạch dài cuộn lại và cọ vào chính mình, thì các bước sẽ lớn dần hoặc nhỏ dần.

::: figure fig:str-each-ch2 {fig=o3-02-each-ch2-the-same-step width=1}
Nhiệt tạo thành của tám mạch hở, từ ethane đến decane, theo số nhóm $\ce{CH2}$ [@linstrom2026]. Ở dưới là khoảng cách đến đường thẳng, vẽ lớn gấp bốn mươi lần. Phần còn lại không có hình dạng gì cả.
:::

Nó không thua. Ở @fig:str-each-ch2, tám giá trị nhiệt nằm trên một đường thẳng, và khoảng cách lớn nhất đến đường ấy là 0,5 kJ/mol, nhỏ hơn sai số của hầu hết các ngọn lửa. Mỗi bước là −20,7 kJ/mol. Con số này sẽ theo chúng ta suốt cả chương.

Còn đường thẳng bắt đầu ở đâu? Ở −84,2, khi không có nhóm $\ce{CH2}$ nào. Đó là giá của hai *đầu mạch*. Hãy nhớ hai đầu mạch ấy. Một vòng không có đầu nào.

## Cắt giữa các nguyên tử carbon {#sec:str-cut}

Vậy trong một mạch, nhóm $\ce{CH2}$ nào cũng như nhóm nào. Thế thì ta có thể gắn cho nó một cái giá, và gắn cho đầu mạch một cái giá khác. Chỉ những nhóm sát bên cạnh mới đáng kể.

::: figure fig:str-cut {fig=o3-02-cut-into-groups width=1}
2-Methylbutane bị cắt thành các nhóm. Một nhóm là một nguyên tử carbon cùng với các nguyên tử hydrogen của nó, kèm theo *tên* của những nguyên tử bên cạnh. Các nhát cắt đi qua những liên kết C−C, nên không liên kết nào bị bỏ sót và không liên kết nào bị đếm hai lần.
:::

::: definition def:str-group-additivity (Tính cộng tính theo nhóm) {lean="none: định nghĩa một cách ước lượng nhiệt"}
Một *nhóm* là một nguyên tử có ít nhất hai nguyên tử bên cạnh trong phân tử, cùng với các nguyên tử hydrogen gắn vào nó. Giá của nhóm phụ thuộc vào việc những nguyên tử nào ở bên cạnh nó.

**Tính cộng tính theo nhóm** là cách ước lượng một tính chất của phân tử bằng tổng giá của các nhóm trong phân tử ấy.
:::

Trong một alkane, bên cạnh chỉ có carbon hoặc hydrogen, nên bốn cái giá là đủ. S. W. Benson và H. E. O'Neal cho chúng trong một báo cáo năm 1970, sau khi khớp với nhiệt đo được của nhiều phân tử [@benson1970].

| Nhóm | Bạn gặp nó ở đâu | Giá, kJ/mol |
| --- | --- | --- |
| $\ce{CH3}$ | ở đầu mạch | −42,2 |
| $\ce{CH2}$ | trong mạch | −20,7 |
| $\ce{CH}$ | ở chỗ mạch rẽ một nhánh | −7,9 |
| $\ce{C}$ | ở chỗ mạch rẽ hai nhánh | +2,1 |

Số −20,7 trong bảng do những người khác khớp ra, với cả những phân tử khác nữa, vậy mà nó đúng bằng độ dốc của đường thẳng của chúng ta. Và hai lần −42,2 là −84,4, giá của hai đầu mạch.

::: law law:str-groups (Nhiệt tạo thành là tổng theo các nhóm) {evidence=lab:str-price-of-a-ring lean="none: một quy tắc tìm ra từ các nhiệt đo được, với những ngoại lệ nêu trong bài"}
Với chất khí ở 298 K, nhiệt tạo thành của một phân tử gần bằng tổng giá của các nhóm, cộng một phần hiệu chỉnh cho mỗi chỗ mà những nhóm *không* ở cạnh nhau chèn ép nhau.

Với các alkane mạch hở, tổng này thường đúng trong khoảng 3 kJ/mol. Với mọi loại phân tử nói chung, hãy tính đến sai số 10 kJ/mol [@wikipediabenson2026].
:::

Chữ "gần" phải chứng tỏ là nó đáng có mặt ở đó. Vậy ta hãy lập một hoá đơn và nhìn dòng cuối.

::: example ex:str-bill (Hoá đơn của 2-methylbutane)
*Các nhóm cho nhiệt tạo thành bao nhiêu? Giá trị đo được là −153,7 kJ/mol [@linstrom2026].*

*Lời giải.* Phân tử ở @fig:str-cut có ba đầu mạch, một nhóm $\ce{CH2}$ và một chỗ rẽ nhánh:
$$ 3 \times (\qty{-42.17}{}) + (\qty{-20.71}{}) + (\qty{-7.95}{}) = \qty{-155.2}{kJ/mol}. $$

*Kiểm tra.* Tổng này thấp hơn nhiệt đo được 1,5 kJ/mol. Một bộ giá khác, lập từ vỏn vẹn bốn phân tử nhỏ, là −10,01; −4,99; −2,03 và −0,12 kcal/mol [@wikipediabenson2026]. Nó cho −37,05 kcal/mol, tức là −155,0 kJ/mol. Vậy hoá đơn không tuỳ vào sở thích của một tác giả nào.
:::

::: figure fig:str-sum {fig=o3-02-sum-of-groups width=1}
Vẫn phân tử ấy, viết thành hoá đơn. Dòng áp chót là một phần hiệu chỉnh mà mục sau sẽ giải thích. Có nó thì tổng là −151,8 kJ/mol, không có nó thì tổng là −155,2. Nhiệt đo được nằm giữa hai số.
:::

Hãy để ý xem hexane và 2,2-dimethylbutane bây giờ ra sao, cặp mà cái túi liên kết không phân biệt được. Hexane là hai đầu mạch và bốn mắt xích, −167,2. Phân tử kia là bốn đầu mạch, một mắt xích và một nguyên tử carbon có bốn carbon bên cạnh, −187,3 khi chưa hiệu chỉnh. Bây giờ chúng khác nhau, và hiệu của chúng có dấu đúng và độ lớn gần đúng.

Bạn hãy tự lập thêm vài hoá đơn.

::: figure fig:str-builder {fig=o3-02-group-builder width=1 interactive=group-builder}
Mười hai alkane từ hai lựa chọn: mạch kết thúc như thế nào, và mạch có bao nhiêu nhóm $\ce{CH2}$. Hoá đơn và nhiệt đo được đứng cạnh nhau [@benson1970; @linstrom2026].
:::

Hãy đi qua cả mười hai phân tử và chỉ nhìn con số cuối cùng, độ lệch. Với các mạch không nhánh, nó luôn dưới 1 kJ/mol. Có một nhánh thì nó nhiều nhất là 2. Còn khi có hai nhánh ở cùng một nguyên tử carbon, nó lên đến 5. Ở đó còn thiếu một thứ gì, và lần nào nó cũng dính đến những chỗ chật chội.

## Khi các nhóm chèn ép nhau {#sec:str-crowd}

Một nhóm biết tên những nguyên tử sát bên cạnh nó, và không biết gì hơn. Thế còn hàng xóm của các hàng xóm thì sao?

::: figure fig:str-crowd {fig=o3-02-neighbours-too-close width=1}
2,2,3,3-Tetramethylbutane, nhìn dọc theo liên kết giữa của nó, và nhìn từ bên cạnh. Ba nhóm $\ce{CH3}$ ở phía trước, ba nhóm ở phía sau. Mỗi nhóm phía trước đứng giữa hai nhóm phía sau, vậy có sáu cặp gần nhau.
:::

Hãy nhìn dọc theo liên kết giữa ở @fig:str-crowd. Sáu cặp nhóm $\ce{CH3}$ đứng chỉ cách nhau 60°, và xoay kiểu gì cũng không đỡ. Xoay một nửa thì còn tệ hơn. Bạn đã biết một cặp như vậy từ butane: dạng có hai đầu mạch cách nhau 60° tốn hơn dạng duỗi thẳng khoảng 3 kJ/mol (@sec:trn-steric). Hoá đơn cần một dòng cho chuyện này. Benson và O'Neal lấy 3,3 kJ/mol cho mỗi cặp gần nhau, đếm ở dạng tốt nhất của phân tử.

Với phân tử chật chội của chúng ta, các nhóm khi chưa hiệu chỉnh cho −248,9 kJ/mol. Nhiệt đo được là −225,9. Độ lệch 23 lớn hơn nhiều so với sai số của bất kì ngọn lửa nào. Với sáu cặp gần nhau, hoá đơn cho −228,8, và chỉ còn lệch 2,9.

Vậy là cần phần hiệu chỉnh. Nhưng nó có *đúng* không? Chỗ này phải cẩn thận. Trong 2-methylbutane có một cặp gần nhau, và phần hiệu chỉnh làm hoá đơn kém đi một chút: lệch 1,9 thay vì 1,5. Trong 2,2-dimethylbutane, nó đi đúng hướng mà sai lượng. Nó đổi độ lệch 2 ở phía dưới thành độ lệch 5 ở phía trên, thế cũng là tệ hơn. Trong 2,3-dimethylbutane, với hai cặp, nó đúng ngay tại chỗ. Một con số chung cho mọi cặp gần nhau là một dụng cụ thô.

::: remark rem:str-how-good (Một hoá đơn được phép lệch bao nhiêu?)
Hãy lấy cả mười bốn alkane của mục này. Các độ lệch nằm giữa −5,0 và +2,9 kJ/mol, và căn bậc hai của trung bình các bình phương là 2,3. Vậy với một alkane mới, hãy viết "trong khoảng 5 kJ/mol", đừng viết "trong khoảng 0,1", dù các cái giá có hai chữ số thập phân. Khi hoá đơn của một phân tử lệch đến 20 thì trong phân tử ấy có một thứ mà không nhóm nào biết. Một cái vòng, chẳng hạn.
:::

Đó mới là công dụng thật của hoá đơn. Nó không sinh ra để thay cho ngọn lửa. Việc của nó là nói một phân tử sẽ có giá bao nhiêu nếu phân tử ấy *không có gì đặc biệt*. Rồi ai đó đốt chất ấy và đo nhiệt, và độ lệch chính là phần đặc biệt.

::: figure fig:str-check-bill {fig=o3-02-check-the-bill width=1}
Dành cho @chk:str-bill. Có người đã lập hoá đơn này cho 2,3-dimethylbutane, và nó không khớp với nhiệt đo được.
:::

::: check chk:str-bill
1. Có một dòng của @fig:str-check-bill bị sai. Hãy tìm nó mà không dùng nhiệt đo được, rồi dùng nhiệt ấy để kiểm tra câu trả lời của bạn.
2. Hãy lập hoá đơn cho 2-methylpropane. Nhiệt đo được là −134,2 kJ/mol. Độ lệch là bao nhiêu?
3. Một hoá đơn cho hexane thấp quá 60 kJ/mol. Có gì đặc biệt trong hexane, hay có gì đặc biệt ở người lập hoá đơn?
4. Một alkane mạch hở có $T$ nguyên tử carbon mà ở đó mạch rẽ một nhánh và $Q$ nguyên tử mà ở đó mạch rẽ hai nhánh. Hãy chứng tỏ nó có $2 + T + 2Q$ đầu mạch.
:::

Còn lại một điều từ hình đầu tiên của mục này. Hãy nối hai đầu của một mạch lại, thế là các đầu mạch biến mất. Hoá đơn của một vòng là bao nhiêu?
