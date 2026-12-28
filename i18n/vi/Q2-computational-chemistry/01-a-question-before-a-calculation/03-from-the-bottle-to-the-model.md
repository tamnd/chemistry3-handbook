---
title: Từ cái chai đến mô hình
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/03-from-the-bottle-to-the-model.md
source_hash: "7fd129fa"
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà hoá học có những câu hỏi về cái chai. Chương trình có những câu trả lời về vài hạt nhân trong khoảng không. Mục này đi từ bên này sang bên kia, và ở mỗi bước ghi lại thứ bị mất.

## Bốn bước đi xuống {#sec:pln-four-steps}

Hãy lấy 100 g ethanol trong cốc. Trong đó có $1{,}3 \times 10^{24}$ phân tử. Chúng va vào nhau, nắm lấy nhau ở nhóm $\ce{O-H}$, xoay và gập, và còn có lẫn ít nước nữa. Không máy tính nào nhận nổi. Vì vậy ta thu nhỏ nó lại, trong bốn bước.

::: figure fig:pln-bottle {fig=q2-01-from-bottle-to-model width=1}
Từ cái chai đến tệp đầu vào. Mỗi bước có một thứ rơi mất, và thứ ấy ghi bên cạnh mũi tên.
:::

*Một phân tử trong muôn vàn phân tử.* Ta giữ lại một phân tử và quên hàng xóm của nó. Những bàn tay nó chìa cho hàng xóm không còn nữa, và lí do khiến ethanol là chất lỏng cũng mất theo.

*Khoảng không.* Quanh phân tử không có gì: không thuỷ tinh, không không khí, không nước. Đó là trạng thái của một chất khí loãng. "Trong nước" không nằm trong mô hình, chừng nào chưa có ai đặt nó vào.

*Một hình dạng.* Phân tử thật đi qua nhiều hình dạng. Mô hình chỉ có một, và bạn là người chọn, dù bạn có nhận ra hay không.

*Lạnh và đứng yên.* Các hạt nhân đứng ở chỗ của chúng như đinh ghim trên bảng, và đó là những chỗ có người gõ vào, chứ không phải những chỗ tốt nhất. Không nhiệt độ, không chuyển động, ngay cả sự rung nhẹ vẫn còn ở 0 K cũng không có.

Sau bước thứ tư chỉ còn một điểm trên một mặt thế năng (@def:dyn-surface). Chương trình có thể tính độ cao của nó, và để làm vậy nó tự bước thêm hai bước nữa. Nó dùng một phương pháp chỉ tính được một phần lực đẩy giữa các electron, và nó dựng các orbital từ một số hàm có hạn. Vậy giữa cái chai và con số có sáu thứ.

::: figure fig:pln-falls-away {fig=q2-01-what-falls-away width=1}
Những gì đã rơi mất trên đường đi xuống, và chương nào của tập này đưa nó trở lại.
:::

| Mất trên đường | Nó làm thay đổi gì | Được đưa trở lại ở |
| --- | --- | --- |
| cách các electron tránh nhau | mọi năng lượng | Chương 2 |
| những hàm còn lại | mọi năng lượng, và moment lưỡng cực | Chương 3 |
| chỗ tốt nhất cho từng hạt nhân | độ dài, góc, sóng | Chương 4 |
| chuyển động và nhiệt độ | nhiệt, entropy, $\Delta G$ | Chương 6 |
| những hình dạng khác | tỉ lệ các dạng, phổ, mọi trung bình | Chương 7 |
| hàng xóm | độ tan, acid, mọi thứ có điện tích | Chương 8 |

Với một phân tử lớn nhỏ bất kì, không ai đưa cả sáu thứ trở lại cùng một lúc. Cái khéo là biết câu hỏi của bạn cần thứ nào. Với câu "ether hay ethanol?" thì phương pháp quan trọng nhất. Với câu "alanine có hình dạng nào trong nước?" thì hàng xóm quyết định, và thiếu họ thì phương pháp giỏi nhất thế giới cũng thua.

::: figure fig:pln-crowd {fig=q2-01-ethanol-in-a-crowd width=1}
Cùng một phân tử, hai lần. Bên trái nó có hàng xóm nắm lấy nhóm $\ce{O-H}$. Bên phải không có ai, và đó là phân tử mà chương trình nhìn thấy nếu bạn không nói gì thêm.
:::

## Ethanol nào? {#sec:pln-which-ethanol}

Cô bạn gõ "ethanol" vào một chương trình có hình vẽ, và một phân tử hiện ra. Phân tử nào? Hãy xoay nhóm $\ce{O-H}$ quanh liên kết $\ce{C-O}$, và ba thung lũng lần lượt đi qua (@fig:pln-three-shapes). Ở một thung lũng, nguyên tử hydrogen chỉ ra xa nhóm CH₃. Ta gọi hình dạng này là *dạng thẳng*. Ở hai thung lũng kia nó gập sang một bên, một lần sang trái và một lần sang phải. Hai dạng gập này là ảnh trong gương của nhau, nên năng lượng của chúng bằng nhau.

::: figure fig:pln-three-shapes {fig=q2-01-one-shape-of-three width=1}
Ba hình dạng của ethanol. Dạng thẳng không có bạn sinh đôi. Hai dạng gập là ảnh trong gương của nhau. Các hình tròn vẽ cảnh nhìn dọc theo liên kết, từ nguyên tử oxygen đến nguyên tử carbon.
:::

Trong pha khí, mỗi phân tử cứ đi từ thung lũng này sang thung lũng khác. Phép đo trên chất khí cho trung bình của tất cả. Phép tính chỉ cho *một*: thung lũng gần nhất với chỗ mà bạn, hay chương trình có hình vẽ, đã đặt nguyên tử hydrogen lúc đầu. Với ethanol, khoảng chênh chỉ có nửa kilôjun, nên với nhiều câu hỏi bạn sẽ không nhận ra là mình chọn nhầm. Với một phân tử có mười liên kết xoay được thì có hàng nghìn thung lũng, và Chương 7 nói về chúng.

::: figure fig:pln-still {fig=q2-01-cold-and-still width=1}
Một bức ảnh chụp và một hình vẽ duy nhất. Chất khí ở nhiệt độ phòng chạy qua nhiều cách sắp xếp. Mô hình là một cách trong số đó, được giữ yên.
:::

::: misconception mis:pln-button (Máy tính cho ra các tính chất của phân tử)
Trong đầu nhiều người là hình ảnh một cái máy có khe. Bạn thả một phân tử vào, bấm nút, và "các tính chất của nó" rơi ra: điểm sôi, màu, tính acid, điểm nóng chảy (@fig:pln-button).

Nhưng không tính chất nào trong danh sách ấy thuộc về một phân tử đứng yên trong khoảng không. Điểm sôi cần nhiều phân tử. Màu cần một trạng thái kích thích và, với chất lỏng, cần cả hàng xóm. Tính acid cần nước. Mọi thứ đó đã rơi mất ở @sec:pln-four-steps. Cái rơi ra là những con số của *mô hình*: năng lượng của một cách sắp xếp, các độ dốc của nó, moment lưỡng cực của nó. Từ đó đến một tính chất của chất là cả một công việc, và công việc ấy chiếm phần lớn tập sách này. Chúng tôi đoán rằng nhiều người mới học có ý nghĩ sai này, nhưng không tìm thấy nghiên cứu nào đã đếm họ.
:::

::: figure fig:pln-button {fig=q2-01-error-properties-button width=1}
Hình ảnh sai. Không có cái máy nào như thế, và hai thứ còn thiếu được vẽ màu xám: một câu hỏi và một mô hình.
:::

## Đọc to tệp đầu vào {#sec:pln-input}

Đây là tất cả những gì chương trình của cô bạn được nghe (@fig:pln-input). Đó là một tệp cho PySCF, và các chương trình khác có cách riêng để nói cùng điều ấy. Bạn chưa cần biết viết nó ngay bây giờ. Hãy đọc nó một lần như đọc một lá thư, thật chậm, và ở mỗi dòng hãy hỏi: ai đã quyết định điều này?

::: figure fig:pln-input {fig=q2-01-input-file-read-aloud width=1}
Tệp đầu vào đứng sau con số −76,02677, mỗi dòng có một lời ghi chú. Nó có mười dòng, và trong đó có năm quyết định.
:::

Quyết định thứ nhất là chỗ đứng của ba hạt nhân. Ở đây khoảng cách $\ce{O-H}$ là 95,78 pm và góc là 104,48°, gần với hình dạng đo được của nước. Tiếp theo là bộ hàm, điện tích của cả phân tử, và số electron độc thân. Phương pháp nằm gọn trong một từ, và dòng cuối xin một con số.

Bây giờ đến phần hay hơn: tệp ấy *không* nói gì?

::: figure fig:pln-not-said {fig=q2-01-what-the-file-does-not-say width=1}
Bảy điều mà tệp im lặng. Với vài điều, chương trình có sẵn giá trị của nó. Những điều khác thì hoàn toàn không có trong mô hình.
:::

Có hai kiểu im lặng, và chúng không nguy hiểm như nhau. *Có những chỗ trống chương trình tự điền.* Nó có quy tắc để biết khi nào các vòng tính đã đứng yên, có phỏng đoán đầu tiên về đám mây, có đơn vị cho các khoảng cách. Đó là các *giá trị mặc định* của nó. Chúng thường hợp lí, chúng có thể khác nhau giữa các chương trình, và có thể đổi ở phiên bản sau. Người cẩn thận tra chúng và ghi lại.

*Có những chỗ trống không ai điền.* Tệp không nói "khí". Nó không nói "ở 0 K, không có chuyển động nào". Nó không nói "một trong ba hình dạng". Chương trình cũng không cảnh báo bạn, vì với nó thì chẳng thiếu gì cả. Những dòng ấy bạn phải tự thêm, bằng lời, bên cạnh con số.

Vậy là với câu hỏi của cô bạn, ta đã có sáu trong bảy ô. Một phân tử trong khoảng không. $\ce{O-H}$ 95,78 pm, góc 104,48°. Hartree-Fock. Bộ hàm cc-pVDZ. Hartree. Không có nhiệt độ. Chỉ còn ô cuối cùng bỏ trống: để làm gì?

## Những câu hỏi mà một phân tử không trả lời được {#sec:pln-cannot}

::: example ex:pln-three-questions (Ba câu hỏi cho một phân tử ethanol)
*Bạn có năng lượng tốt nhất thế giới cho một phân tử ethanol đứng yên. Với nó bạn trả lời được câu nào? (a) Ethanol có trộn lẫn với nước không? (b) Trong chai, nó biến thành thứ khác nhanh chậm thế nào? (c) Nó có mùi ra sao?*

*(a)* Không. Trộn lẫn là hiệu giữa một phân tử ở giữa đồng loại và một phân tử ở giữa nước, cùng với mọi sự tự do mà cả hai bên có. Bạn cần hàng xóm ở cả hai vế, và cần entropy. Chương 8 làm nửa có nước.

*(b)* Không. "Thành thứ khác" cần một phân tử thứ hai, cần độ cao của con đèo giữa hai bên, và cần một nhiệt độ. Còn "trong chai" thì hỏi cả những thứ khác ở trong đó: không khí, ánh sáng, vết kim loại. Chương 5 tìm con đèo cho những trường hợp đơn giản. Với các vết tạp thì không phép tính nào giúp được, vì không ai biết chúng.

*(c)* Không, và ở đây máy tính lớn hơn cũng vô ích. Mùi là câu trả lời của một cái mũi và một bộ não. Phép tính có thể nói một phân tử nằm trong một protein như thế nào. Từ đó đến "nó có mùi ngọt" là một khoảng trống mà không chương nào của tập này lấp được.

*Điểm chung của cả ba.* Con số cho một phân tử được cần đến ở đâu đó trong (a) và (b), nhưng nó không bao giờ là toàn bộ câu trả lời. Trước khi tính, hãy viết ra xem câu hỏi còn cần gì nữa.
:::

::: check chk:pln-gas-or-bottle
1. @fig:pln-gas-or-bottle có sáu câu. Câu nào nói về một phân tử đứng yên, câu nào về một chất khí, và câu nào về một cái chai?
2. Một chương trình cho moment lưỡng cực của một hình dạng ethanol. Phép đo trên chất khí cho một giá trị hơi khác. Hãy nêu hai lí do không dính gì đến phương pháp.
3. Trong sáu thứ bị mất ghi ở bảng, câu hỏi "Trong nước, chất nào là acid mạnh hơn?" cần thứ nào nhất?
4. Hai người tính "ethanol" bằng cùng chương trình, cùng phương pháp, cùng bộ hàm, mà năng lượng của họ chênh nhau 0,0002 $E_\mathrm{h}$. Bạn xem cái gì trước tiên?
:::

::: figure fig:pln-gas-or-bottle {fig=q2-01-check-gas-or-bottle width=1}
Dành cho câu 1 của @chk:pln-gas-or-bottle.
:::
