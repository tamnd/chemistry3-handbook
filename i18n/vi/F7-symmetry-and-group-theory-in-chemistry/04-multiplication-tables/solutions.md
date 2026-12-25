---
title: Lời giải
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/solutions.md
source_hash: fcb8bab0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtb-one-then-the-other
1. Phép gương $\sigma_3$ giữ chỗ 3 và đổi chỗ 1 với chỗ 2. Bạn đọc được b a c. Cũng phép gương ấy đưa chúng trở lại.
2. $\sigma_1C_3 = \sigma_2$, $C_3\sigma_2 = \sigma_1$ và $\sigma_2\sigma_3 = C_3$. Không cần tấm bìa: ở mỗi hàng ấy, năm ô đã đầy, và phép thứ sáu là phép còn thiếu.
3. Phép gương $\sigma_1$ thuộc về chỗ 1 của cái bàn chứ không thuộc về một đỉnh của tấm bìa. Nằm ở chỗ 1 là c. Vậy c ở lại, còn a và b đổi chỗ. Bạn đọc được c b a.
4. Đó là $\sigma_2$. Phép gương được làm trước tiên. Hai phép quay sau nó là trọn một vòng.
:::

::: answer chk:mtb-group
1. Có. Tổng của hai số nguyên là một số nguyên, 0 không làm gì, đường về của 3 là −3, và trong một tổng thì dấu ngoặc không quan trọng. Các số lẻ không phải là nhóm: 1 và 1 là 2, và thiếu số 0.
2. $S_4$ hai lần là $C_2$, ba lần là $S_4^3$, bốn lần là $E$. Vậy ngoài nó ra còn ít nhất $E$, $C_2$ và $S_4^3$.
3. $C_3\sigma_1 = \sigma_3$, và phép gương tự là đường về của mình: $\sigma_3$. Hoặc theo quy tắc: $\sigma_1C_3^2$, trong bảng là $\sigma_3$.
4. Hai phép gương cho phép quay nửa vòng $C_2$, và phép này bị thiếu. Thêm nó vào thì danh sách khép kín: đó là bốn phép của nước.
:::

::: answer chk:mtb-order
1. $E$ có bậc 1, hai phép quay một phần tư vòng có bậc 4, phép quay nửa vòng có bậc 2, và mỗi phép gương trong bốn phép gương có bậc 2.
2. $R^2$ có bậc 3, $R^3$ có bậc 2, và $R^4$ có bậc 3.
3. Không phép nào. $E$ đổi chỗ được với mọi phép.
4. Có. Từ lúc đầu, bạn đến $C_2(z)$, rồi $C_2(y)$, rồi $C_2(x)$, rồi $E$.
:::

::: answer chk:mtb-subgroup
1. Không, vì 5 không phải là ước của 12. Trong hình, hai hàng năm đã đầy, và thừa ra hai phép. Nếu hàng đầu khép kín, thì hai phép ấy phải có một hàng đầy của riêng chúng.
2. Chỉ $E$; $E$ với $C_2$; $E$ với gương này; $E$ với gương kia; cả bốn phép.
3. Chỉ 1 và 7. Phép gương có bậc 2, và 2 không phải là ước của 7. Vậy nó không thể có phép gương nào.
4. Mười. Số phép chia hết cho 5 và cho 2.
:::

::: answer chk:mtb-class
1. A và B. Ở A, hai phép quay là quay 60° về bên này và về bên kia, và một phép gương mang phép này thành phép kia. Ở B, cả hai gương đều đi qua hai nguyên tử carbon. Ở C, một gương đi qua các nguyên tử, còn gương kia đi giữa chúng. Ở D, một phép quay nửa vòng quanh trục vuông góc với vòng, còn phép kia quanh một trục nằm trong mặt phẳng của vòng.
2. Ba. Các phép quay đổi chỗ được cho nhau, nên $QC_3Q^{-1} = C_3$ với mọi $Q$ của nhóm. Ở ammonia, chính một phép gương biến $C_3$ thành $C_3^2$, mà cái chong chóng thì không có gương.
3. Không. Số phép của một lớp là ước của 10, và 4 thì không phải.
4. Trong $5 \times 8 = 40$ ô.
:::

## Những bước đầu tiên

::: answer exr:mtb-water-table
(a) $C_2$: $(-x, -y, z)$. $\sigma$: $(x, -y, z)$. $\sigma'$: $(-x, y, z)$. (b) $E$ nằm trên cả đường chéo, và hai phép khác nhau trong số $C_2$, $\sigma$, $\sigma'$ cho phép thứ ba. (c) $E$ đi với $E$. Ba phép còn lại ghép thế nào cũng được, nên có 6 cách.
:::

::: solution exr:mtb-water-table
(b) Hãy theo dõi các dấu. $\sigma$ đổi dấu của $y$, rồi $\sigma'$ đổi dấu của $x$. Gộp lại thì cả hai dấu đều đổi, và đó là $C_2$. Các cặp khác cũng như vậy, và thứ tự không quan trọng, vì phép nào cũng chỉ đổi dấu.

| | $E$ | $C_2$ | $\sigma$ | $\sigma'$ |
| --- | --- | --- | --- | --- |
| $E$ | $E$ | $C_2$ | $\sigma$ | $\sigma'$ |
| $C_2$ | $C_2$ | $E$ | $\sigma'$ | $\sigma$ |
| $\sigma$ | $\sigma$ | $\sigma'$ | $E$ | $C_2$ |
| $\sigma'$ | $\sigma'$ | $\sigma$ | $C_2$ | $E$ |

(c) Bảng của tấm nệm theo cùng một quy tắc: phép nào làm hai lần cũng là $E$, và hai phép khác nhau cho phép thứ ba. Quy tắc ấy không ưu tiên phép nào trong ba phép. Vậy cách ghép nào trong $3 \times 2 \times 1 = 6$ cách cũng cho hai bảng khớp nhau.
:::

::: answer exr:mtb-way-back-s4
(a) $C_2$, $S_4^3$, $E$. (b) Bậc 4, và đường về là $S_4^3$. (c) Làm $C_4^3$ sau $S_4$ thì còn thừa một phép gương.
:::

::: solution exr:mtb-way-back-s4
(a) Hai lần: các góc quay cộng lại là 180°, và hai phép gương triệt tiêu nhau. Đó là $C_2$. Ba lần: còn lại 270° và một phép gương, tức là $S_4^3$. Bốn lần: 360° và bốn phép gương, tức là $E$.

(b) $E$ hiện ra ở lần thứ tư. Phép ngay trước nó, $S_4^3$, là đường về.

(c) $C_4^3$ xoá phép quay mà không xoá phép gương. Sau $S_4$ và $C_4^3$, vật đã bị soi gương ngang trục. Đường về phải xoá cả hai phần. Hơn nữa, methane hoàn toàn không có $C_4^3$.
:::

::: answer exr:mtb-one-sided-mattress
(a) $E$ và $C_2(z)$. (b) Một cái bảng bốn ô với $E$, $C_2$, $C_2$, $E$. Có, đó là một nhóm con. (c) Có: lần nào cũng để nó nằm mà xoay. (d) Quay một phần tư vòng thì nó không vừa giường.
:::

::: solution exr:mtb-one-sided-mattress
(a) $C_2(x)$ và $C_2(y)$ đưa mặt cứng lên trên, nên không được phép.

(b) $C_2C_2 = E$, nên hai phép ấy khép kín.

(c) Có hai tư thế, và một phép bậc 2 đi qua cả hai. Điều không thể làm được với tấm nệm hai mặt tốt thì ở tấm nệm này lại dễ.

(d) Quay một phần tư vòng không phải là một phép của hình chữ nhật. Tấm nệm sẽ nằm ngang giường và thò ra $(200 - 90)/2 = \qty{55}{cm}$ ở mỗi bên. Cửa hàng muốn nói quay nửa vòng.
:::

::: answer exr:mtb-say-it-before
(a) Sau $R$: phía sau, bên phải, phía trên. Sau $Q$: phía sau, bên trái, phía dưới. (b) Sau $Q$: phía trước, bên trái, phía dưới. Sau $R$: phía trước, bên phải, phía dưới. (d) 2.
:::

::: solution exr:mtb-say-it-before
(a) Nhìn từ trên, ngược chiều kim đồng hồ, góc phía trước bên phải đi đến phía sau bên phải. Độ cao không đổi. Phép quay nửa vòng quanh trục chỉ về phía bạn đổi trái với phải và trên với dưới, còn trước vẫn là trước, sau vẫn là sau. Vậy cái nhãn đi từ phía sau, bên phải, phía trên đến phía sau, bên trái, phía dưới.

(b) Phép quay nửa vòng đưa nó từ phía trước, bên phải, phía trên đến phía trước, bên trái, phía dưới. Nhìn từ trên, quay một phần tư vòng ngược chiều kim đồng hồ thì góc trước bên trái đến góc trước bên phải. Cuối cùng nó ở phía trước, bên phải, phía dưới.

(c) Nhìn từ phía trước, cái hộp là một hình chữ nhật cao, nhìn từ trên thì nó là một hình vuông. Lúc đầu, cái chấm ở góc trên bên phải của hình nhìn từ phía trước. Ở hình nhìn từ trên, với cạnh trước nằm phía dưới, nó ở góc dưới bên phải. Lúc cuối, cái nhãn ở phía sau và phía dưới, nên bạn không thấy nó trong cả hai hình. Nhìn từ phía trước, vòng rỗng ở góc dưới bên trái. Nhìn từ trên, nó ở góc trên bên trái.

(d) Hãy dùng $(x, y, z)$ với $x$ sang phải, $y$ ra xa bạn và $z$ lên trên. $R$ cho $(-y, x, z)$, rồi $Q$ cho $(y, x, -z)$. Làm hai lần thì $(x, y, z)$ trở lại. Đó là phép quay nửa vòng quanh một đường thẳng đi qua tâm hộp và song song với một đường chéo của đáy hộp.
:::

::: answer exr:mtb-find-the-error
(a) Ô ở hàng Y và cột P. Trong đó phải là Z. (b) E có bậc 1, P và Q có bậc 3, X, Y và Z có bậc 2. (c) Trong 18 ô, tức là 3 lớp.
:::

::: solution exr:mtb-find-the-error
(a) Ở hàng Y, phép X đứng hai lần, và thiếu Z. Ở cột P, phép X cũng đứng hai lần, và thiếu Z. Cột Q có mỗi phép một lần. Vậy ô nơi hàng Y và cột P gặp nhau bị sai, và trong đó phải là Z.

(b) Hãy đọc đường chéo: PP là Q và QQ là P, còn PQ là E, nên cả hai có bậc 3. XX, YY và ZZ là E.

(c) Hàng và cột của E cho 11 ô, P và Q cho 4 ô, còn ba phép bậc 2 với chính chúng cho 3 ô. Cộng lại là 18, và $18/6 = 3$. Đây là cái bảng của ammonia với những cái tên khác.
:::

## Cần nghĩ thêm

::: answer exr:mtb-three-empty
(a) Các hàng là E A B C; A B C E; B C E A; C E A B. (b) Các hàng là E A B C; A E C B; B C E A; C B A E. (c) Bậc của một phép chỉ có thể là 1, 2 hoặc 4.
:::

::: solution exr:mtb-three-empty
(a) Hàng của $A$ bắt đầu bằng $A$, $B$. Trong ô $AB$ có thể là $C$ hoặc $E$. Nếu ở đó là $E$, thì $AC$ sẽ là $C$. Nhưng trong cột của $C$, ô đầu tiên đã là $C$. Vậy $AB = C$ và $AC = E$. Cũng lập luận ấy cho cột của $A$ thì được $BA = C$ và $CA = E$.

Ở hàng của $B$, hai ô $BB$ và $BC$ phải chứa $E$ và $A$. Nếu $BC$ là $E$, thì cột của $C$ sẽ có $E$ hai lần, vì $AC = E$. Vậy $BB = E$ và $BC = A$. Hàng cuối suy ra từ đó: $CB = A$ và $CC = B$.

(b) Đường chéo là $E$. Hàng của $A$ đã có $A$ và $E$, nên $AB$ là $B$ hoặc $C$. Cột của $B$ đã có $B$. Vậy $AB = C$, và phần còn lại suy ra theo cùng cách.

(c) Bậc của một phép là ước của 4. Nếu có một phép bậc 4, hãy gọi nó là $A$ và gọi bình phương của nó là $B$. Khi đó (a) là cái bảng. Nếu không phép nào có bậc 4, thì $A$, $B$ và $C$ có bậc 2, và (b) là cái bảng. Không có trường hợp thứ ba. Các phép quay một phần tư vòng của tấm bìa vuông thuộc về (a), còn tấm nệm và nước thuộc về (b).
:::

::: answer exr:mtb-d3-and-c3v
(a) Lật quanh đường thẳng qua chỗ $k$ thì giữ chỗ này và đổi chỗ hai chỗ kia, đúng như $\sigma_k$ làm. (b) $E$; hai phép quay một phần ba vòng; ba phép quay nửa vòng. (c) Các phép quay nửa vòng đưa mặt sau của tấm bìa lên trên, các phép gương thì không. (d) Chín. Còn thiếu phép gương trong mặt phẳng phân tử và hai phép quay phản xạ $S_3$, mỗi chiều một phép.
:::

::: solution exr:mtb-d3-and-c3v
(a) Cái bảng đã được điền bằng cách đọc các chữ ở các chỗ. Mỗi phép trong sáu phép của tấm bìa làm với các chữ đúng điều mà phép tương ứng của ammonia làm. Trong sáu phép, không có hai phép nào làm với các chữ cùng một điều. Vậy ai chỉ đọc các chữ thì được đúng ba mươi sáu kết quả như thế.

(b) Muốn tìm các lớp thì chỉ cần cái bảng, không cần gì khác. Hai bảng khớp nhau, nên các lớp lại có 1, 2 và 3 phép.

(c) Phép quay nửa vòng là điều bạn làm được với một vật thật. Nó giữ bàn tay phải là bàn tay phải. Phép gương thì không. Cái bảng không thấy được chuyện này. Nó cho biết các phép ghép với nhau thế nào, chứ không cho biết chúng làm gì với một bàn tay. Đối với Chương 3, đây mới là điểm đáng kể: một phân tử có nhóm thứ nhất và không có phép nào khác thì có tay, còn phân tử có nhóm thứ hai thì không có tay.

(d) Cả hai nhóm đều chứa $E$, $C_3$ và $C_3^2$. Gộp lại, chúng có $6 + 6 - 3 = 9$ phép. Quay nửa vòng quanh đường thẳng qua chỗ 1, rồi soi gương thẳng đứng qua cũng đường thẳng ấy, thì được phép gương trong mặt phẳng phân tử. Cùng với hai phép quay, nó cho $S_3$ theo cả hai chiều. Như vậy là mười hai.
:::

::: answer exr:mtb-square-card
(a) Đường qua đỉnh luôn đến một đường qua đỉnh, và đường qua cạnh luôn đến một đường qua cạnh. (b) Không phép nào mang loại này đến loại kia. (c) 1, 1, 2, 2, 2. (d) Xem lời giải chi tiết. (e) Hãy đọc hai cột, cột này tiếp cột kia.
:::

::: solution exr:mtb-square-card
(a) Phép nào cũng đưa đỉnh đến đỉnh. Phép quay một phần tư vòng đổi chỗ hai đường qua đỉnh cho nhau, và đổi chỗ hai đường qua cạnh cho nhau. Một phép gương qua đỉnh giữ cả hai đường qua đỉnh và đổi chỗ hai đường kia. Một phép gương qua cạnh thì làm ngược lại.

(b) $QRQ^{-1}$ là phép gương trên đường mà $Q$ đưa đường của $R$ đến. Theo (a), đường ấy không bao giờ thuộc loại kia.

(c) $E$; phép quay nửa vòng; hai phép quay một phần tư vòng, do một phép gương đổi cho nhau; hai phép gương qua đỉnh; hai phép gương qua cạnh. $1 + 1 + 2 + 2 + 2 = 8$, và 1 và 2 là ước của 8.

(d) Để một cạnh của tấm bìa quay về phía bạn. Trước và sau, bạn nhìn tấm bìa từ mép của nó: một đường mỏng nằm ngang, dài bằng cạnh. Khi lật quanh đường giữa chạy ra xa bạn, ở giữa chuyển động tấm bìa đứng thẳng, mép quay về phía bạn: một đường mỏng thẳng đứng. Khi lật quanh đường giữa chạy từ trái sang phải, bạn thấy cả hình vuông. Khi lật quanh một đường qua đỉnh, bạn thấy một hình thoi rộng bằng cạnh và cao gấp khoảng 1,4 lần.

(e) Gọi hai phép ấy là $R$ và $S$. Muốn tìm $P$ sau $RS$, hãy dùng $P(RS) = (PR)S$. Ô $PR$ nằm trong cột của $R$. Lấy phép ở đó làm hàng, rồi đi đến cột của $S$. Phép nào của hình vuông cũng ghép được từ $R$ và $S$, nên bạn có được mọi cột. Như vậy là 16 ô trên 64.
:::

::: answer exr:mtb-boxes-of-sf6
(a) 2304 ô, khoảng 19 giờ. (b) $P(RS) = (PR)S$. (c) 96 ô, khoảng 4% cái bảng, trong khoảng 50 phút. (d) Chỉ với $R$ thì bạn chỉ đến được các lần lặp lại của $R$.
:::

::: solution exr:mtb-boxes-of-sf6
(a) $48 \times 48 = 2304$. Mỗi phút hai ô thì cần 1152 phút, tức 19,2 giờ.

(b) Ở hàng của $P$, hãy đọc cột của $R$. Phép ở đó là $PR$. Đi đến hàng của phép này, và đọc cột của $S$. Phép ở đó là $(PR)S$, và đó là $P(RS)$.

(c) Hai cột có $2 \times 48 = 96$ ô, và $96/2304 = 4{,}2\,\%$. Làm bằng tay thì mất 48 phút. Mọi cột khác có được bằng cách đọc.

(d) Từ cột của $R$ bạn có được các cột của $R^2$, $R^3$, cứ thế cho đến khi $E$ hiện ra. Không phép nào của phân tử này có bậc lớn hơn 6. Vậy bạn có nhiều nhất sáu cột, và không bao giờ có 48.
:::

::: answer exr:mtb-three-moves-make-methane
(a) 1 ở lại, 2 đến 3, 3 đến 4, 4 đến 2. Một phép quay một phần ba vòng. (b) Một phép quay phản xạ $S_4$: 1 đến 4, 4 đến 2, 2 đến 3, 3 đến 1. (c) Số phép chia hết cho 3 và cho 4. (d) Sáu. Chúng giữ nguyên nguyên tử 4.
:::

::: solution exr:mtb-three-moves-make-methane
(a) $\sigma_b$ đưa 3 đến 4 và 4 đến 3, rồi $\sigma_a$ đưa 3 đến 2 và 2 đến 3. Vậy 2 đến 3, 3 đến 4, còn 4 đến 3 rồi đến 2. Nguyên tử 1 ở lại. Đó là một phép $C_3$ quanh liên kết của nguyên tử 1.

(b) $\sigma_c$ đổi chỗ 1 với 4. Vậy 1 đến 4, 3 đến 4 rồi đến 1, còn 4 đến 2 và 2 đến 3 như trước. Cả bốn nguyên tử đi vòng trong một vòng tròn, và lần lặp thứ tư là $E$. Methane không có phép quay nào bậc 4, nên đây là một phép $S_4$.

(c) Bậc của mỗi phép là ước của số phép. Vậy số này chia hết cho 3 và cho 4, do đó chia hết cho 12. Nó là 12 hoặc 24. Trong cái cây của methane chỉ có một nhóm con 12 phép, và nhóm ấy chỉ có phép quay. Nhưng ở đây có phép gương. Vậy đó là 24.

(d) Không phép nào trong ba phép dời nguyên tử 4. Đó là ba phép gương qua liên kết của nguyên tử 4. Những phép giữ nguyên một nguyên tử chính là sáu phép của ammonia.
:::

::: answer exr:mtb-four-cups
(a) Bước nào cũng có bậc 2, và có. (b) 8. (c) Không. (d) 16.
:::

::: solution exr:mtb-four-cups
(a) Một cái cốc lật hai lần thì lại như trước. Với mỗi cái cốc, chỉ đáng kể nó được lật bao nhiêu lần, chứ không đáng kể lúc nào. Vậy mọi bước đều đổi chỗ được cho nhau.

(b) Mỗi bước trong ba bước thì làm hoặc không làm. Như vậy có $2 \times 2 \times 2 = 8$ phép. Chúng đều khác nhau: hãy nhìn cốc 1 để biết $A$, cốc 4 để biết $C$, rồi cốc 2 để biết $B$.

(c) Bước nào cũng lật hai cái cốc. Số cốc bị úp thay đổi 2, 0 hoặc −2. Lúc đầu số ấy lẻ, và nó cứ lẻ mãi. Nó không bao giờ là 0 được. Không cứu được cái cốc ấy.

(d) Với bốn cái cốc, tất cả chỉ có $2^4 = 16$ phép, vì mỗi cốc thì lật hoặc không lật. Tám phép ở (b) là một nhóm con của nhóm mới. Vậy bậc của nhóm mới chia hết cho 8. Nó lớn hơn 8, vì bước mới lật ba cái cốc, và nhiều nhất là 16. Vậy nó là 16, và bây giờ hàng cốc nào cũng sửa lại được.
:::

::: answer exr:mtb-dancers
(a) 4 và 2. (b) 24 cách, và đến được 8 cách trong đó. (c) Có: vòng ba lần, chéo, vòng. (d) Cả 24 cách.
:::

::: solution exr:mtb-dancers
(b) Người thứ nhất có bốn chỗ để chọn, người tiếp theo ba, rồi hai, rồi một: $4 \times 3 \times 2 \times 1 = 24$. Vòng là phép quay một phần tư vòng của một hình vuông. Chéo giữ chỗ 2 và 4, đổi chỗ 1 với 3: đó là phép gương qua hai đỉnh. Cả hai đều là phép của hình vuông, mà hình vuông có tám phép. Một phép quay một phần tư vòng và một phép gương làm ra đủ tám phép. Hai người lúc đầu đứng đối diện thì luôn đứng đối diện.

(c) Đó là cũng động tác ấy nhìn từ phía khác. Quay vòng trở lui, làm chéo, quay vòng đi tới. Lui một chỗ thì cũng như đi tới ba chỗ. Viết bằng kí hiệu là $RKR^{-1}$, với $R$ là vòng và $K$ là chéo.

(d) Động tác mới đưa hai người đối diện đến đứng cạnh nhau, nên nó không nằm trong tám phép. Tám phép ấy là một nhóm con của nhóm mới, nên bậc của nhóm mới chia hết cho 8. Nhóm mới là một nhóm con của cả 24 phép, nên bậc của nó là ước của 24. Giữa 8 và 24 không có số nào khác như thế. Vậy đó là 24.
:::

## Khó hơn

::: hint exr:mtb-own-way-back
Tích $QR$ cũng là một phép của nhóm. Bạn biết gì về nó?
:::

::: answer exr:mtb-own-way-back
(a) Từ $(QR)(QR) = E$ suy ra $QR = RQ$. (b) Hai phép khác nhau bất kì, không kể $E$, làm ra một nhóm con bốn phép. (c) Nước, tấm nệm, những cái cốc, viên gạch. Điều ngược lại là sai.
:::

::: solution exr:mtb-own-way-back
(a) $QR$ tự là đường về của mình. Nhưng đường về của "trước $R$, sau $Q$" là $R^{-1}Q^{-1}$, và ở đây đó là $RQ$. Vậy $QR = RQ$.

(b) Nếu có nhiều hơn hai phép, hãy lấy hai phép khác nhau, $Q$ và $R$, đều không phải $E$. Khi đó $QR$ là phép thứ tư. Nó không phải $E$, vì $R$ không phải là đường về của $Q$. Nó không phải $Q$ và không phải $R$, vì trong hai phép không có phép nào là $E$. Bốn phép $E$, $Q$, $R$, $QR$ khép kín: thứ tự không quan trọng, và phép nào cũng tự là đường về của mình. Vậy chúng là một nhóm con bốn phép, và 4 là ước của bậc của nhóm.

(c) Điều ngược lại là sai. Cái chong chóng có $E$, $C_3$ và $C_3^2$. Ở đó không có thứ tự nào là quan trọng, mà $C_3$ không tự là đường về của mình.
:::

::: hint exr:mtb-two-groups-of-eight
Nếu hai bảng khớp nhau, không kể tên gọi, thì hai phép ghép với nhau có cùng bậc. Vậy hãy đếm các phép bậc 2.
:::

::: answer exr:mtb-two-groups-of-eight
(a) Hình vẽ phẳng của một hình vuông có năm phép bậc 2. Một viên gạch, kể cả các gương, có bảy. (b) Một cái chong chóng bốn cánh cong, cắt từ bìa phẳng có hai mặt như nhau, có ba. (c) Viên gạch và cái chong chóng.
:::

::: solution exr:mtb-two-groups-of-eight
(a) Hình vuông có $E$, hai phép quay một phần tư vòng bậc 4, phép quay nửa vòng và bốn phép gương. Như vậy có năm phép bậc 2. Viên gạch có $E$, ba phép quay nửa vòng, ba phép gương và phép nghịch đảo. Cả bảy phép đều tự là đường về của mình. Hai phép ghép với nhau phải có cùng bậc, nên không có cách ghép nào.

(b) Cái chong chóng có bốn phép quay. Phép gương trong mặt phẳng tấm bìa cũng khớp. Sau mỗi phép quay, bạn có thể làm phép gương này: như vậy được chính phép gương ấy, phép nghịch đảo, và một phép $S_4$ theo mỗi chiều. Bậc 1 có một lần, bậc 2 có ba lần (phép quay nửa vòng, phép gương, phép nghịch đảo) và bậc 4 có bốn lần.

(c) Với viên gạch, hãy dùng @exr:mtb-own-way-back. Với cái chong chóng, mọi phép quay đều quanh một trục, và gương ngang trục đổi chỗ được với từng phép. Ở hình vuông, thứ tự là quan trọng đối với một phép quay một phần tư vòng và một phép gương.

Còn nhiều điều để tìm nữa. Allene cũng có tám phép, và hai trong số đó là $S_4$. Bảng của nó khớp với bảng của hình vuông: hai phép bậc 4 và năm phép bậc 2. Những vật khác nhau có thể có cùng một cái bảng.
:::

::: hint exr:mtb-classes-do-not-overlap
Ở (b), hãy giải $S = QRQ^{-1}$ để tìm $R$. Ở (c), hãy thay đẳng thức này vào đẳng thức kia, và dùng đường về của một tích.
:::

::: answer exr:mtb-classes-do-not-overlap
(a) Lấy $Q = E$. (b) Lấy $Q^{-1}$. (c) Lấy tích của hai phép. (d) Khép kín ở (c), đường về ở (b), và $E$ ở (a).
:::

::: solution exr:mtb-classes-do-not-overlap
(a) $ERE^{-1} = R$.

(b) Từ $S = QRQ^{-1}$ suy ra $Q^{-1}SQ = R$. Đẳng thức này có đúng dạng ta cần, với $Q^{-1}$ ở vị trí của $Q$. Đường về của $Q^{-1}$ là $Q$.

(c) Cho $S = QRQ^{-1}$ và $T = PSP^{-1}$. Khi đó $T = PQRQ^{-1}P^{-1} = (PQ)R(PQ)^{-1}$.

(d) Cho lớp của $R$ và lớp của $T$ có chung phép $S$. Lấy một phép bất kì trong lớp của $T$. Nó thuộc về nhau với $T$, theo (b) thì $T$ thuộc về nhau với $S$, và $S$ với $R$. Theo (c), nó thuộc về nhau với $R$. Vậy lớp của $T$ nằm trong lớp của $R$. Cũng lập luận ấy theo chiều kia cho thấy hai lớp bằng nhau. Theo (a), không phép nào bị bỏ sót.

Việc nhóm khép kín được dùng cho $PQ$ ở (c). Việc phép nào cũng có đường về được dùng ở (b). Còn (a) cần $E$. Đó là ba trong bốn câu của @def:mtb-group. Câu thứ tư, về dấu ngoặc, được dùng ở mỗi dòng mà ta dời một dấu ngoặc.
:::
