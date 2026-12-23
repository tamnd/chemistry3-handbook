---
title: Một liên kết xoay được
source: content/O1-organic-chemistry-i/05-molecules-that-turn/01-a-bond-that-turns.md
source_hash: 118c08e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Cánh cửa xoay quanh bản lề, và không góc nào tốn sức hơn góc nào. Núm vặn của một chiếc bếp cũ thì khác: nó nằm yên ở vài góc, và ở giữa các góc ấy tay bạn thấy như phải vượt một ngọn đồi nhỏ. Liên kết C-C giống cái nào?

Lúc đầu các nhà hoá học nghĩ đến cánh cửa, và họ có lí do chính đáng. Chưa ai tìm ra hai loại ethane, một loại có hai nửa đã xoay và một loại thì chưa. Ngày nay ta đo được chỗ xoay ấy, và nó giống núm vặn. Nhưng các ngọn đồi thì thấp.

## Ethane xoay một vòng {#sec:trn-ethane}

@fig:trn-ethane-turns vẽ ethane, $\ce{CH3CH3}$. Nửa bên trái đứng yên, nửa bên phải xoay theo chiều kim đồng hồ khi bạn nhìn từ đầu bên trái. Mọi liên kết giữ nguyên độ dài, và mọi góc giữa các liên kết giữ nguyên độ lớn. Chỉ có góc xoay $\varphi$ của @sec:dep-staggered thay đổi.

::: figure fig:trn-ethane-turns {fig=o1-05-ethane-turns width=1}
Ethane trong một phần ba vòng xoay. Dưới mỗi mô hình là hình vẽ của Newman ở cùng thời điểm. Những nguyên tử che nhau được vẽ lệch sang bên một chút để bạn thấy cả hai.
:::

Ở 0°, mỗi nguyên tử hydrogen phía sau đứng khuất sau một nguyên tử phía trước, còn ở 60° thì nguyên tử nào cũng đứng ở một khoảng trống. Ở 120°, bạn lại thấy hình đầu tiên. Một vòng đầy đủ có ba lần che khuất và ba lần xen kẽ.

::: definition def:trn-conformer (Cấu dạng và cấu dạng bền) {lean="none: tên gọi cho những hình dạng đổi qua lại với nhau"}
Hai hình dạng của một phân tử là hai **cấu dạng** của nó khi hình này đổi thành hình kia chỉ nhờ xoay quanh các liên kết đơn, không liên kết nào đứt. Một cấu dạng nằm trong một thung lũng của năng lượng, tức là xoay nhẹ về phía nào cũng tốn năng lượng, là một **cấu dạng bền**, tiếng Anh gọi là *conformer*. Có sách gọi nó là đồng phân cấu dạng.
:::

Ethane có vô số cấu dạng, mỗi góc một cấu dạng. Nó có ba thung lũng, nhưng không phép đo nào phân biệt được chúng, vì mọi nguyên tử hydrogen đều như nhau. Ta nói nó có một cấu dạng bền, dạng xen kẽ.

Xoay thì tốn bao nhiêu? @fig:trn-ethane-curve cho biết năng lượng trong một vòng đầy đủ.

::: figure fig:trn-ethane-curve {fig=o1-05-ethane-curve width=0.8}
Năng lượng của ethane theo góc xoay, tính từ hình dạng thấp nhất. Đường cong có chiều cao đã làm tròn 12,5 kJ/mol của sách giáo khoa. Các điểm lấy từ đường cong mà các nhà hoá học đã khớp với các phép đo trên chất khí [@cccbdbrotation2022]. Họ dùng cùng một dạng đường cong, nên chỉ có chiều cao là thử được đường của ta, và chiều cao ấy là 12,25 kJ/mol.
:::

::: definition def:trn-torsional-strain (Sức căng xoắn) {lean="none: tên gọi cho một phần của năng lượng đo được"}
Khi các nhóm trên hai nguyên tử cạnh nhau che nhau, hoặc gần như che nhau, phân tử có thêm năng lượng. Phần năng lượng thêm ấy là **sức căng xoắn**.
:::

Ngọn đồi cao 12,5 kJ/mol. Làm đứt một liên kết C-C tốn khoảng 331 kJ/mol (@sec:bon-mean-energies), nên một phần ba vòng xoay chỉ tốn bằng một phần 26 của số ấy. Dù vậy, nó vẫn lớn hơn $RT$, vì ở 25 °C $RT$ là 2,48 kJ/mol. Theo @eq:gas-tail, cứ 155 va chạm thì có một va chạm đủ mạnh, và trong chất khí mỗi phân tử va chạm hàng tỉ lần trong một giây. Vậy hai nửa của ethane không xoay tự do, nhưng cũng không đứng yên. Chúng nằm nghỉ trong một thung lũng, nhận một cú hích, rồi nhảy sang thung lũng bên cạnh.

## Mỗi cặp che nhau có một giá {#sec:trn-prices}

Trên ngọn đồi của ethane có ba cặp nguyên tử hydrogen che nhau. Ba cặp như nhau, nên mỗi cặp phải góp một phần bằng nhau vào ngọn đồi.

::: example ex:trn-ethane-prices (Ethane trả ba lần)
**Giá đầu tiên.** *Một cặp nguyên tử hydrogen che nhau tốn bao nhiêu?*

*Lời giải.* Ba cặp bằng nhau tốn tất cả 12,5 kJ/mol. Một cặp tốn
$$ \frac{\qty{12.5}{kJ/mol}}{3} = \qty{4.17}{kJ/mol}. $$

*Kiểm tra.* Ở 60° không cặp nào che nhau, và tổng bằng 0. Đó là thung lũng của đường cong.
:::

Trông như một trò ảo thuật, vì ta lấy một con số ra từ một con số. Nó có ích khi ta sang phân tử tiếp theo. Khi một nhóm methyl thay chỗ một nguyên tử hydrogen, có một cặp che nhau là $\ce{CH3}$ với H, và cặp này đắt hơn. Khi hai nhóm methyl che nhau, giá còn cao hơn nữa. @fig:trn-three-prices là cả bảng giá. Ở @sec:trn-butane bạn sẽ thấy giá thứ hai và giá thứ ba từ đâu ra.

::: figure fig:trn-three-prices {fig=o1-05-three-prices width=0.8}
Giá của một cặp che nhau. Nhóm phía trước màu đen, nhóm phía sau màu đỏ.
:::

Có bảng giá, bạn đoán trước được một ngọn đồi mà bạn chưa từng thấy. Propane là ethane có một nhóm methyl thay cho một nguyên tử hydrogen. Trên ngọn đồi của nó, một cặp là $\ce{CH3}$ che H, và hai cặp là H che H. Tổng là $5{,}9 + 4{,}2 + 4{,}2 = \qty{14.3}{kJ/mol}$, như trong @fig:trn-propane. Ba ngọn đồi cao bằng nhau, vì trong một vòng, nhóm methyl lần lượt đi qua từng nguyên tử hydrogen trong ba nguyên tử.

::: figure fig:trn-propane {fig=o1-05-prices-of-propane width=0.8}
Các ngọn đồi của ethane, và những ngọn đồi mà bảng giá đoán trước cho propane. Đường cong của propane là một tổng, không phải một phép đo.
:::

::: model mod:trn-price-list (Bảng giá) {lean="none: một quy tắc khớp với các phép đo trong khoảng vài kJ/mol"}
Năng lượng của một dạng che khuất là tổng giá của ba cặp che nhau trong đó. H che H tốn 4,2 kJ/mol, $\ce{CH3}$ che H tốn 5,9, và $\ce{CH3}$ che $\ce{CH3}$ tốn 10,7. Mỗi cặp trả tiền như thể không có hai cặp kia.
:::

Đây là một mô hình, và câu cuối là chỗ yếu của nó. Các cặp có để ý đến nhau. Bảng giá làm từ những con số đã làm tròn của sách giáo khoa, và ở @sec:trn-butane bạn sẽ thấy các ngọn đồi của khí butane thật thấp hơn một hoặc hai kJ/mol. Hãy chờ đợi những sai lệch cỡ ấy, và lớn hơn nữa khi các nhóm lớn.

## Vì sao lại có ngọn đồi? {#sec:trn-why}

Có lẽ bạn đã có sẵn câu trả lời: các nguyên tử hydrogen vướng vào nhau. Với ethane, điều này không chắc như ta tưởng. @fig:trn-why cho thấy ba hiệu ứng, và cái nào cũng có thật.

::: figure fig:trn-why {fig=o1-05-why-a-barrier width=1}
Ba hiệu ứng làm dạng che khuất đắt hơn hoặc dạng xen kẽ rẻ hơn. Các quả cầu đỏ trong hình thứ ba có bán kính 1,20 Å, và chúng lấn vào nhau 0,14 Å.
:::

Ở hiệu ứng thứ nhất, các đám mây electron của hai liên kết che nhau đẩy nhau. Ở hiệu ứng thứ hai, dạng *xen kẽ* được giảm giá. Trong dạng ấy, một liên kết C-H đứng đối diện một liên kết C-H khác, và đám mây của nó có thể vươn một chút vào mức trống phía sau liên kết kia. Ở hiệu ứng thứ ba, chính các nguyên tử thiếu chỗ. Nhưng hãy xem chúng thiếu ít đến mức nào: các quả cầu chỉ lấn vào nhau 0,14 Å. Đó là một lí do khiến người ta nghi ngờ vai trò của sự chật chội.

Với một phân tử thật, không ai có thể tắt đi một hiệu ứng rồi đo phần còn lại. Việc ấy chỉ làm được trong tính toán, và câu trả lời tuỳ vào cách bạn cắt năng lượng thành từng phần. Năm 2001, một nhóm tìm ra rằng phần giảm giá quyết định, còn sự chật chội thì không [@pophristic2001]. Năm 2007, một nhóm khác cắt theo cách khác và tìm ra rằng sự chật chội góp phần lớn nhất [@mo2007]. Chúng tôi chỉ đọc phần tóm tắt ngắn của hai bài báo. Với cuốn sách này, câu hỏi vẫn còn để ngỏ.

Hãy để ý điều gì *không* còn để ngỏ. Chiều cao của ngọn đồi là số đo được, và không bên nào trong cuộc tranh luận nghi ngờ nó. Bạn dùng được bảng giá mà không cần biết ai đúng.

::: check chk:trn-turns
1. Trong một vòng đầy đủ, ethane đứng trên ngọn đồi mấy lần, và ở trong thung lũng mấy lần?
2. Ethane ở 120° và ethane ở 180° cách nhau bao nhiêu kJ/mol?
3. @fig:trn-check-price có ba vòng tròn A, B và C. Các tổng, trước khi làm tròn, là 14,3; 17,8 và 20,8 kJ/mol. Tổng nào là của vòng tròn nào?
4. Một người bạn nói: "Ở 25 °C ethane không có năng lượng để xoay, vì 12,5 lớn hơn 2,48." Sai ở đâu?
:::

::: figure fig:trn-check-price {fig=o1-05-check-price-of-a-circle width=0.8}
Ba dạng che khuất. Các nhóm phía sau được vẽ lệch sang bên một chút.
:::
