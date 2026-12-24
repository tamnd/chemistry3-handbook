---
title: Mười nghi phạm trên một vòng
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/01-ten-suspects-on-a-ring.md
source_hash: b4a0c5ee
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi hỏi cung ai, phải có một danh sách. Trong Chương 1 bạn đã lập danh sách từ một công thức. Ở đây ta biết nhiều hơn một công thức, và danh sách sẽ đủ ngắn để nhìn tận mặt từng nghi phạm.

## Những điều ta đã biết {#sec:noe-already}

Các chương trước đã làm xong phần của mình, nên đoạn này đi nhanh.

*Công thức* là $\ce{C10H14O}$. Nó có $D = 4$ (Chương 1). Một vòng benzene dùng hết cả bốn: một vòng và ba liên kết đôi.

*Các nhóm* lộ mặt trong phổ proton. Đây là toàn bộ phổ ấy, với các chữ cái từ trái sang phải. Phổ được đo ở 500 MHz trong $\ce{CDCl3}$ [@bmrb2026].

| Vạch | Độ chuyển dịch, ppm | Cái lược và diện tích | Nó nói gì |
| --- | --- | --- | --- |
| a | 7,03 | d, 7,7 Hz, 1H | trên vòng |
| b | 6,72 | d, 7,7 Hz, 1H | trên vòng |
| c | 6,65 | s, 1H | trên vòng |
| d | 4,76 | s, 1H | OH |
| e | 2,82 | sept, 6,9 Hz, 1H | một CH có sáu láng giềng như nhau |
| f | 2,21 | s, 3H | một $\ce{CH3}$ trên vòng |
| g | 1,22 | d, 6,9 Hz, 6H | hai nhóm $\ce{CH3}$ cạnh một CH |

Hai vạch e và g đi với nhau. Một nguyên tử hydrogen có sáu láng giềng, sáu nguyên tử hydrogen có một láng giềng: đó là nhóm $\ce{-CH(CH3)2}$, nhóm *propan-2-yl*. (Sách cũ gọi là isopropyl.)

Hãy cộng lại. Vòng cho $\ce{C6H3}$, các nhóm cho $\ce{CH3}$, $\ce{C3H7}$ và $\ce{OH}$. Tất cả là $\ce{C10H14O}$. Không thiếu gì và không thừa gì.

Vậy ta có một vòng, và ba nhóm khác nhau trên đó. Điều ta chưa có là *thứ tự*.

## Có bao nhiêu? {#sec:noe-count-them}

Hãy lấy một vòng có sáu chỗ và viết số lên các đỉnh. Đặt nhóm OH vào một đỉnh: sáu cách. Khi ấy nhóm $\ce{CH3}$ còn năm chỗ, và nhóm propan-2-yl còn bốn. Vậy có $6 \times 5 \times 4 = 120$ hình vẽ.

Một trăm hai mươi nghi phạm ư? Hãy nhìn hai trong số các hình vẽ ở @fig:noe-place-three. Trong hình thứ hai, mọi thứ đã dời đi một đỉnh. Nhưng nếu bạn xoay tờ giấy thì nó lại là hình thứ nhất. Phân tử không biết ta đã gọi đỉnh nào là số một.

::: figure fig:noe-place-three {fig=a2-11-place-three-groups width=1 interactive=place-three-groups}
Một chất, mười hai hình vẽ. Vòng có thể xoay đến sáu tư thế, rồi lật úp như một chiếc bánh xèo và xoay tiếp. Trên màn hình, bạn tự đặt ba nhóm, và danh sách cho thấy bạn đã làm được những nghi phạm nào trong mười nghi phạm.
:::

*Một* chất có bao nhiêu hình vẽ? Bạn xoay vòng được đến sáu tư thế. Bạn cũng có thể lật nó lại, rồi lại xoay đến sáu tư thế nữa. Tất cả là mười hai, và với ba nhóm khác nhau thì trong mười hai hình không có hai hình nào giống nhau. Vậy mỗi chất đã bị đếm mười hai lần, và

$$\frac{120}{12} = 10.$$

Có mười nghi phạm. Đó là kết quả của phép đếm, và nó đến nhanh. Nhưng thám tử thì muốn nhìn thấy mặt. Ta hãy tìm mười nghi phạm bằng một cách thứ hai, lần lượt từng người.

::: example ex:noe-ten (Mười, trong ba họ)
*Ý tưởng.* Trước hết hãy nhìn các *chỗ* và quên đi ai ngồi ở đó. Trên một vòng sáu đỉnh, ba đỉnh có người chỉ có thể xếp theo ba kiểu.

- *Cạnh nhau:* 1, 2, 3.
- *Hai chỗ cạnh nhau và một chỗ đứng riêng:* 1, 2, 4.
- *Cứ cách một đỉnh lại có một nhóm:* 1, 3, 5.

Mọi cách chọn khác đều là một trong ba kiểu này sau khi xoay. Thử 1, 2, 5: đi vòng theo chiều kia thì nó là 1, 2, 4.

*Bây giờ xếp chỗ cho khách.*

*1, 2, 3.* Chỗ ở giữa thì đặc biệt, hai chỗ ở ngoài như nhau. Vậy chỉ một điều đáng kể: ai ngồi giữa? Ba vị khách, 3 chất.

*1, 3, 5.* Cả ba chỗ như nhau. Ai ngồi đâu cũng vậy, bạn cứ xoay vòng là được. 1 chất.

*1, 2, 4.* Ở đây cả ba chỗ đều khác nhau. Chỗ 1 có một nhóm bên cạnh, ở 2, và một nhóm đối diện, ở 4. Chỗ 2 có một nhóm bên cạnh và một nguyên tử hydrogen đối diện. Chỗ 4 không có nhóm nào bên cạnh cả. Ba vị khách trên ba chiếc ghế khác nhau: $3 \times 2 \times 1 = 6$ chất.

*Tổng.* $3 + 1 + 6 = 10$. Hai cách đếm, một con số. Vậy không sót ai.
:::

::: figure fig:noe-ten-ways {fig=a2-11-ten-ways width=1}
Mười nghi phạm trong ba họ, với những con số mà ta dùng trong chương này. Số 5 là thymol, và số 6 là carvacrol. Hãy so hai chất này: chỉ có $\ce{OH}$ ngồi ở đỉnh khác.
:::

Đây là tên của các chất, để bạn gọi được chúng khi nói chuyện chứ không chỉ trên giấy.

| Số | Kiểu | Tên | Bên cạnh OH |
| --- | --- | --- | --- |
| 1 | 1,2,3 | 2-methyl-6-(propan-2-yl)phenol | cả hai nhóm |
| 2 | 1,2,3 | 2-methyl-3-(propan-2-yl)phenol | $\ce{CH3}$ |
| 3 | 1,2,3 | 3-methyl-2-(propan-2-yl)phenol | propan-2-yl |
| 4 | 1,3,5 | 3-methyl-5-(propan-2-yl)phenol | không có ai |
| 5 | 1,2,4 | 5-methyl-2-(propan-2-yl)phenol, thymol | propan-2-yl |
| 6 | 1,2,4 | 2-methyl-5-(propan-2-yl)phenol, carvacrol | $\ce{CH3}$ |
| 7 | 1,2,4 | 4-methyl-2-(propan-2-yl)phenol | propan-2-yl |
| 8 | 1,2,4 | 2-methyl-4-(propan-2-yl)phenol | $\ce{CH3}$ |
| 9 | 1,2,4 | 4-methyl-3-(propan-2-yl)phenol | không có ai |
| 10 | 1,2,4 | 3-methyl-4-(propan-2-yl)phenol | không có ai |

Hãy nhìn cột cuối. Ta sẽ cần nó ở Mục 11.3.

::: remark rem:noe-from-the-plant (Sao phải giữ mười, khi cây chỉ làm ra hai?)
Bạn có thể nói: trong lọ là lá thơm, mà lá thơm thì làm ra thymol và carvacrol, nên chỉ có hai nghi phạm. Đoán như vậy có lí, và cuối cùng có thể là đúng. Nhưng khi ấy bạn đã dùng *cái lọ* làm nhân chứng, mà cái lọ thì không có nhãn. Tiệm có thể đã nhầm. Hãy coi danh sách ngắn là một gợi ý xem nên tìm ở đâu trước, và gạch bỏ trên danh sách dài.
:::

## Giống nhau hay không? {#sec:noe-same-drawing}

Phần khó của một danh sách là nhận ra khi nào hai hình vẽ là một chất. Xoay tờ giấy trong đầu thì mệt. Có một cách chắc chắn hơn, và cách ấy không cần đến hình.

Hãy bắt đầu ở một nhóm, chẳng hạn ở OH. Đi quanh vòng và viết ra những gì bạn gặp, đỉnh trống thì viết H. Rồi bắt đầu lại và đi theo chiều kia. Với thymol, bạn được như sau, trong đó P là nhóm propan-2-yl:

- chiều này: OH, P, H, H, $\ce{CH3}$, H;
- chiều kia: OH, H, $\ce{CH3}$, H, H, P.

Hai hình vẽ cho thấy cùng một chất khi một trong hai hàng này giống nhau. Không phải xoay hình nào cả.

::: figure fig:noe-check-same {fig=a2-11-check-same-or-not width=1}
Cho @chk:noe-same. Bốn hình vẽ trên bốn vòng đã xoay.
:::

::: check chk:noe-same
Trong @fig:noe-check-same, hai trong bốn hình vẽ là cùng một chất.

1. Hãy viết hàng cho mỗi hình vẽ, bắt đầu ở OH.
2. Hai hình nào giống nhau?
3. Những hình khác có số nào trong @fig:noe-ten-ways?
4. Một người bạn vẽ nghi phạm thứ mười một. Bạn nói gì với bạn ấy, trước cả khi nhìn hình?
:::
