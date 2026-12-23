---
title: Tay trong một dòng
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/04-hands-in-a-line.md
source_hash: 662105ee
translator: agent:vi-2026-12
reviewed_by: ""
---

`CC(C(=O)O)N` là alanine. Nhưng là alanine nào? Protein được dựng bằng L-alanine, còn ảnh trong gương của nó có đúng những nguyên tử và liên kết ấy. Bạn của bạn vẽ theo dòng này thì phải để ngỏ chỗ ghi tay, vì trong dòng không có gì cho bạn ấy biết.

Nói *nitơ ở trên nét nêm đậm* có được không? Bạn ấy sẽ hỏi lại: nhìn từ đâu? Hình của bạn ấy xoay khác hình của bạn. Bạn cần một lời nhắn mà tờ giấy nằm thế nào cũng vẫn đúng.

## Nhìn từ nguyên tử đầu {#sec:smi-look}

Có một lời nhắn như thế. Quanh tâm có bốn láng giềng. Hãy đặt mắt ở chỗ một láng giềng rồi nhìn vào tâm. Ba láng giềng còn lại đứng quanh tâm như các vạch trên mặt đồng hồ, và bạn đọc được tên chúng theo thứ tự, *theo chiều kim đồng hồ* hoặc *ngược chiều kim đồng hồ*. Phân tử xoay thế nào cũng được: cứ nhìn từ láng giềng ấy thì thứ tự vẫn giữ nguyên. Ở ảnh trong gương, thứ tự đi theo chiều ngược lại.

Trong một dòng, các láng giềng đã có sẵn thứ tự: bạn đọc đến láng giềng nào trước thì nó đứng trước. Vì vậy một dấu là đủ, và @fig:smi-look cho biết cách đọc dấu ấy.

::: definition def:smi-turn (Dấu chiều quay) {lean="none: một quy tắc viết"}
Hãy nhìn vào tâm từ láng giềng đứng đầu tiên trong dòng. Dấu `@` nói rằng ba láng giềng kia, theo thứ tự trong dòng, đi ngược chiều kim đồng hồ. Dấu `@@` nói rằng chúng đi theo chiều kim đồng hồ.
:::

Để nhớ dấu nào là chiều nào, hãy lấy bút viết một dấu `@`. Bạn bắt đầu từ chữ a nhỏ ở giữa, rồi tay bạn vòng ra ngược chiều kim đồng hồ [@opensmiles2016]. Hai dấu như thế nghĩa là chiều kia.

::: figure fig:smi-look {fig=f4-12-look-from-the-first width=1 interactive=at-chooser}
Mắt đặt ở láng giềng đầu tiên. Với `@`, các số 2, 3 và 4 đi ngược chiều kim đồng hồ, còn với `@@` thì theo chiều kim đồng hồ.
:::

Dấu này đứng trong ngoặc vuông cùng với nguyên tử. Trong ngoặc vuông không có gì được thêm vào, nên bạn phải viết cả hydrogen: `[C@H]` hoặc `[C@@H]`. Hydrogen này cũng là một trong bốn láng giềng. Nó đứng trong thứ tự đúng ở chỗ bạn đọc thấy nó, ngay sau nguyên tử mà đường đi vừa rời.

::: example ex:smi-alanine (Đọc tay của L-alanine)
Dòng là `C[C@@H](C(=O)O)N`.

*Thứ tự.* Đầu tiên là nhóm methyl, rồi hydrogen trong ngoặc vuông, rồi carbon của nhóm $\ce{COOH}$, rồi nitơ.

*Chỗ nhìn.* Bạn nhìn từ nhóm methyl. Dấu là `@@`, nên H, $\ce{COOH}$ và $\ce{NH2}$ đi theo chiều kim đồng hồ.

*Hình vẽ.* Vẽ nhóm methyl ở gần mắt bạn nhất, trên một nét nêm đậm. Vẽ ba nhóm kia quanh tâm như ba nhánh của chữ Y, theo chiều kim đồng hồ: H, $\ce{COOH}$, $\ce{NH2}$. Đó là L-alanine. Nếu bạn thích hình gấp khúc quen thuộc hơn, hãy xoay hình bằng các phép xoay của Chương 6. @fig:smi-both có kết quả, và bên cạnh là ảnh trong gương của nó.
:::

::: figure fig:smi-both {fig=f4-12-alanine-both width=1}
L-alanine và D-alanine. Hai dòng khác nhau một dấu, và hai hình vẽ là ảnh trong gương của nhau.
:::

## Đổi thứ tự thì đổi dấu {#sec:smi-exchange}

Một người khác đi qua cũng phân tử ấy theo lối khác, và gặp các láng giềng theo thứ tự khác. Dấu sẽ ra sao?

Hãy thử với mặt đồng hồ. Ba vạch đi theo thứ tự 2, 3, 4, theo chiều kim đồng hồ. Đổi tên hai vạch cho nhau thì thứ tự 2, 3, 4 lại đi ngược chiều. Vậy mỗi lần đổi chỗ hai láng giềng, `@` thành `@@` hoặc ngược lại. Đổi hai lần thì dấu trở về như cũ. Điều này vẫn đúng khi một trong hai là láng giềng nơi đặt mắt. Nếu bạn còn ngờ, hãy thử trên một mô hình bằng đất nặn và tăm, với khung an toàn của @lab:dep-clay-chain ở trước mặt.

Bốn dòng này đều là L-alanine:

| Dòng | Thứ tự của bốn láng giềng |
|:-----|:-----|
| `C[C@@H](C(=O)O)N` | $\ce{CH3}$, H, COOH, $\ce{NH2}$ |
| `C[C@H](N)C(=O)O` | $\ce{CH3}$, H, $\ce{NH2}$, COOH |
| `N[C@@H](C)C(=O)O` | $\ce{NH2}$, H, $\ce{CH3}$, COOH |
| `OC(=O)[C@H](C)N` | COOH, H, $\ce{CH3}$, $\ce{NH2}$ |

Từ hàng thứ nhất sang hàng thứ hai có một lần đổi chỗ, giữa COOH và $\ce{NH2}$, và dấu đã đổi. Từ hàng thứ nhất sang hàng thứ ba có hai lần, và dấu không đổi.

::: pitfall
`@` không có nghĩa là R, và `@@` không có nghĩa là S. Theo các chữ cái của Chương 11, L-alanine là S, vậy mà bạn vừa thấy nó với cả hai dấu. Chữ cái tuỳ vào các láng giềng là gì. Dấu thì tuỳ vào thứ tự mà riêng dòng này kể các láng giềng.
:::

## Hai gạch chéo cho một liên kết đôi {#sec:smi-strokes}

But-2-ene có hai dạng. Hai nhóm methyl của nó ở cùng một phía hoặc ở hai phía của liên kết đôi, và ở nhiệt độ phòng không có gì xoay được dạng này thành dạng kia. Dòng `CC=CC` hợp với cả hai.

Ở đây dòng cần có *lên* và *xuống*. Một gạch chéo giữa hai nguyên tử là một liên kết đơn, và nó cho biết nguyên tử nào ở cao hơn trên giấy. Với `/`, nguyên tử đọc sau ở cao hơn, với `\`, nguyên tử đọc sau ở thấp hơn. Nhìn gạch là biết nghĩa: khi bạn đọc từ trái sang phải, `/` đi lên và `\` đi xuống. @fig:smi-strokes viết cả hai dòng theo cách ấy.

::: figure fig:smi-strokes {fig=f4-12-strokes-of-a-double-bond width=1}
Hai dạng của but-2-ene. Đi theo mỗi dòng từ trái sang phải, gặp `/` thì lên, gặp `\` thì xuống.
:::

Hãy đọc `C/C=C/C`. Từ carbon đầu, bạn đi lên đến liên kết đôi, nên nhóm methyl thứ nhất ở dưới liên kết ấy. Sau liên kết đôi bạn lại đi lên, nên nhóm methyl cuối ở trên. Hai nhóm ở khác phía, và đây là dạng *E*. Với `C/C=C\C`, bạn đi lên, đi ngang, rồi đi xuống. Cả hai nhóm methyl đều ở dưới: dạng *Z*.

Một gạch mà thiếu gạch kia thì không nói được gì, vì *ở dưới* chẳng có nghĩa khi không biết đầu bên kia ở đâu. Và dòng của một phân tử có thể lật ngược từ trên xuống dưới: `C\C=C\C` vẫn là dạng *E*.

::: example ex:smi-cinnamaldehyde (Mùi quế)
Cinnamaldehyde có một vòng benzene ở một đầu của liên kết đôi và một nhóm CHO ở đầu kia, khác phía. Hãy viết dòng của nó, có ghi hai phía của liên kết.

*Khi chưa có gạch chéo.* Bắt đầu từ oxygen: `O=CC=Cc1ccccc1`.

*Khi có gạch chéo.* Liên kết đôi cần xét là liên kết giữa hai carbon. Nguyên tử đứng trước nó là carbon của nhóm CHO, nguyên tử đứng sau nó là carbon thứ nhất của vòng. Đi lên đến liên kết đôi, `/`, thì nhóm CHO ở dưới. Vòng phải ở trên, nên lại đi lên: `O=C/C=C/c1ccccc1`.

*Liên kết* `O=C` *có cần gạch chéo không?* Không. Oxygen không có láng giềng nào khác, nên chẳng có gì để nằm ở phía này hay phía kia của nó.
:::

Một dòng không có những dấu này không phải là dòng sai. Nó chỉ nói ít hơn. `CC(C(=O)O)N` có thể nghĩa là chưa ai biết tay nào, hoặc trong bình có cả hai tay, hoặc người viết đang vội. Nhìn dòng thì không biết là trường hợp nào, nên bạn hãy hỏi.

::: check chk:hands
1. `N[C@H](C)C(=O)O` là L-alanine hay D-alanine?
2. Trong menthol, `CC1CCC(C(C1)O)C(C)C`, có mấy carbon mang được dấu chiều quay?
3. Mùi cỏ mới cắt có một phần là của alcohol `CC/C=C\CCO`. Hai phần của mạch có ở cùng một phía của liên kết đôi không?
4. Viết một dòng cho dạng *E* của but-2-ene, bắt đầu từ một carbon của liên kết đôi: `C(/C)=C`, rồi viết tiếp.
:::
