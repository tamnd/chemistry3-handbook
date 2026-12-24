---
title: Mười nghi phạm, một hồ sơ
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/08-ten-suspects-from-a-file.md
source_hash: a3077373
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:noe-file-question}

Bạn đã thấy vụ án được giải bằng hai đốm. Nhưng một kết luận không nên treo trên hai đốm khi hồ sơ còn nhiều hơn thế. *Với mỗi nghi phạm sai trong chín nghi phạm, bạn có nêu được một manh mối loại nó không, và bạn có tìm được manh mối thứ hai cho thymol không?*

Bạn cần giấy và một cây bút chì. Không dùng chất nào, và cũng không ai cần đến chất nào: các tờ phổ là số liệu.

::: lab lab:noe-two-phenols (Mười nghi phạm, một hồ sơ) {kind=data data=bmrb-carvacrol}

*Các proton:* a 7,03 (d, 7,7 Hz, 1H), b 6,72 (d, 7,7 Hz, 1H), c 6,65 (s, 1H), d 4,76 (s, OH), e 2,82 (sept, 6,9 Hz, 1H), f 2,21 (s, 3H), g 1,22 (d, 6,9 Hz, 6H) [@bmrb2026].

*Một liên kết (HSQC), từ danh sách của bản ghi:*

| Proton | a | b | c | e | f | g |
| --- | --- | --- | --- | --- | --- | --- |
| Nguyên tử carbon | C 130,8 | E 118,8 | F 113,0 | G 33,7 | I 15,3 | H 24,0 |

A 153,6; B 148,4 và D 120,8 không có nguyên tử hydrogen nào.

*Hai hoặc ba liên kết (HMBC).* Các chiều cao tính theo đơn vị nhiễu. Chúng tôi đọc chúng từ tệp số liệu thô, vì bản ghi không có danh sách. Dấu gạch có nghĩa là không có gì cao hơn nhiễu một cách rõ ràng, hoặc đốm ấy thấp hơn một phần hai mươi của đốm cao nhất trong cột của nó.

| Proton | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a | 1246 | 1294 | - | - | - | - | - | - | 843 |
| b | - | - | - | 985 | - | 981 | 423 | - | - |
| c | 446 | - | - | 764 | 1074 | - | 616 | - | - |
| d, OH | 1059 | - | - | 1344 | - | 1222 | - | - | - |
| e | - | 668 | - | - | 507 | 524 | - | 896 | - |
| f | 7339 | 498 | 8120 | 8130 | - | - | - | - | - |
| g | - | 10146 | - | - | - | - | 9664 | 10348 | - |

1. Hãy chép mười vòng của @fig:noe-ten-ways và viết các số bên cạnh.
2. Dùng những cái lược trước. Nghi phạm nào ra đi, và vì vạch nào?
3. Với mỗi nghi phạm còn lại, hãy viết ra f phải thấy gì qua hai và ba liên kết, và e phải thấy gì. Gạch bỏ ở chỗ hồ sơ không đồng ý.
4. Bây giờ hãy tìm một manh mối *thứ hai* chống lại thymol mà hoàn toàn không dùng đến f.
5. Hãy nhìn các hàng a, b và c, và chỉ nhìn các cột G và I. Ai trong ba nguyên tử ngồi cạnh nhóm $\ce{CH3}$? Ai ngồi cạnh nhóm propan-2-yl?
6. Hãy đặt các chữ cái từ A đến F quanh vòng. Bắt đầu ở A và dùng hàng của d. Có phải chỉ có một cách không?
7. Trong hàng của f, đốm ở B thì nhỏ. Bạn sẽ kết luận gì nếu coi nó là đốm qua ba liên kết? Nhờ đâu bạn nhận ra sai lầm?

:::

::: figure fig:noe-summary {fig=a2-11-summary-place-on-a-ring width=1}
Từ những cái lược đến một đốm, theo thứ tự của vụ án. Hãy chép lại, và viết vào đó các chữ cái của vụ án của bạn.
:::

*Còn hồ sơ của thymol?* Chúng tôi muốn đặt nó bên cạnh hồ sơ này. Chúng tôi đã tìm một danh sách đo được của thymol mà chúng tôi được phép đưa vào đây, và không tìm thấy danh sách nào mở ra được. Có một bản ghi trong cơ sở dữ liệu nmrshiftdb2, mang số [10.18716/nmrshiftdb2/10008971](https://doi.org/10.18716/nmrshiftdb2/10008971). Chúng tôi không đọc được nó, nên không trích giá trị nào từ đó. Nếu bạn mở được, bạn có một vụ án thứ hai: hãy làm các bước từ 2 đến 6 với nó, và xem carvacrol có ngã không.

## So sánh {#sec:noe-file-compare}

*Những cái lược.* 1, 2 và 3 cần một tín hiệu thứ ba có bước lớn, mà c thì không có bước nào. 4 không có cặp nào sát bên nhau, còn a và b có một bước 7,7 Hz.

*Điều f nói.* Trong 5, 7, 9 và 10, nhóm $\ce{CH3}$ không ở cạnh OH, nên f đáng lẽ không có đốm cao ở A. Nó có 7339. Điều đó loại cả bốn. Trong 8, nhóm $\ce{CH3}$ ngồi cạnh OH, nhưng CH ở phía bên kia của nó là nguyên tử đứng một mình, c, với nguyên tử carbon F. f có đốm cao ở C, còn ở F chỉ có 344.

*Chống lại thymol, không dùng f.* Có nhiều manh mối. Trong thymol, OH ngồi cạnh nguyên tử carbon mang nhóm propan-2-yl. Vậy d phải thấy B, và không được thấy D, nguyên tử carbon mang nhóm $\ce{CH3}$. Thực tế thì ngược lại: D có 1344, và B không có gì. Hoặc hãy lấy c. Trong thymol, nguyên tử hydrogen đứng một mình ngồi giữa OH và nhóm $\ce{CH3}$, và đường từ nó đến CH của nhóm propan-2-yl dài bốn liên kết. Thế mà c có một đốm ở G, 616. Hoặc a: nó thấy A qua ba liên kết, nên a ở vị trí *meta* với OH, và nó thấy I, nên nó ngồi cạnh nhóm $\ce{CH3}$. Trong thymol, nguyên tử hydrogen ở vị trí meta với OH ngồi cạnh nhóm propan-2-yl.

*Các cột G và I.* a thấy nhóm $\ce{CH3}$. b và c thấy CH của nhóm propan-2-yl, nên nhóm này ngồi giữa chúng.

*Quanh vòng.* A mang OH. Láng giềng của nó là D, mang nhóm $\ce{CH3}$, và F, mang c. C, mang a, đến sau D. E, mang b, đến sau C. B, mang nhóm propan-2-yl, ngồi giữa E và F. Vòng là A, D, C, E, B, F, và nó khép lại. Không thứ tự nào khác hợp với mọi hàng.

*Đốm nhỏ.* Nếu coi là đốm qua ba liên kết thì f và B sẽ đặt nhóm $\ce{CH3}$ cạnh nhóm propan-2-yl. Bạn nhận ra sai lầm bằng hai cách: 498 thấp hơn 16 lần so với 8130 trong cùng hàng, và b, vốn ngồi giữa hai nhóm, sẽ không còn chỗ.

## Thay đổi một điều {#sec:noe-file-change}

Hãy bỏ đi một hàng, chẳng hạn hàng của f, như thể có người đã cắt tấm bản đồ. Bạn có còn loại được cả chín nghi phạm không? Hãy thử trước khi đọc tiếp.

Bạn loại được. Những cái lược để lại từ 5 đến 10. Hàng của d nói rằng ở một bên của OH là một nguyên tử carbon không có hydrogen, D, và B không phải là láng giềng. Hàng của a nói rằng nguyên tử hydrogen cạnh nhóm $\ce{CH3}$ là một vạch đôi, và nó thấy A. Chỉ có 6 khớp. Bây giờ hãy cắt luôn hàng của a, và xem kết luận sống được bao lâu. Bằng cách ấy bạn biết nó mạnh đến đâu.
