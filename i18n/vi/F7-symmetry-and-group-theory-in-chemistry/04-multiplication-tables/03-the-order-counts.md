---
title: Thứ tự là quan trọng
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/03-the-order-counts.md
source_hash: 3003e680
translator: agent:vi-2026-12
reviewed_by: ""
---

Với các số thì ba nhân năm bằng năm nhân ba, và chẳng ai phải hỏi. Với các phép thì bạn phải hỏi. Tin vui là cái bảng trả lời cho mọi cặp cùng một lúc.

## Mười tám và mười tám {#sec:mtb-order-counts}

Hãy tưởng tượng bạn gấp cái bảng của ammonia theo đường chéo, từ góc trên bên trái đến góc dưới bên phải. Khi đó ô "$Q$ sau $R$" chồng lên ô "$R$ sau $Q$". Nếu cả hai chứa cùng một phép, thì với cặp này thứ tự không quan trọng. Ta đánh dấu vào những ô ấy.

::: figure fig:mtb-same {fig=f7-04-same-or-not-same width=0.85}
Lại là cái bảng của ammonia. Ô tô màu nghĩa là hai phép cho cùng một kết quả theo cả hai thứ tự. Ở các ô khác, thứ tự là quan trọng.
:::

Hãy đếm các dấu. Hàng và cột của $E$ có mười một. Hai phép quay với nhau và với chính mình có bốn. Mỗi phép gương với chính nó có một, cộng lại là ba. Tất cả là 18 trong 36, đúng một nửa. Ở nửa kia là mọi cặp gồm một phép quay và một phép gương, và mọi cặp gồm hai phép gương khác nhau.

Vậy cả câu "thứ tự là quan trọng" lẫn câu "thứ tự không quan trọng" đều không phải là định luật. Đó là câu hỏi phải đặt ra cho từng cặp. Có những câu trả lời không cần đến bảng:

- Hai phép quay quanh cùng một trục luôn đổi chỗ được cho nhau. Một phần ba vòng rồi một phần sáu vòng là nửa vòng, và một phần sáu rồi một phần ba cũng vậy.
- $E$ đổi chỗ được với mọi phép, và phép nào cũng đổi chỗ được với chính nó và với đường về của nó.
- Hai phép gương đổi chỗ được khi hai gương làm với nhau góc 90°. Ở 60°, thứ tự này cho phép quay 120° ngược chiều kim đồng hồ, thứ tự kia cho phép quay 120° theo chiều kim đồng hồ.

Nhóm nào mà *mọi* cặp đều đổi chỗ được thì có một cái bảng không thay đổi khi bạn gấp nó. Bốn phép của nước làm thành một cái bảng như thế, và bạn sẽ viết nó ra ở @exr:mtb-water-table.

::: figure fig:mtb-error-order {fig=f7-04-error-order-does-not-count width=1}
Cũng hai phép của một tấm bìa theo cả hai thứ tự. Hai phép quay quanh một trục cho cùng một hình. Một phép quay và một phép gương thì không.
:::

::: pitfall pit:mtb-exchange (Hai phép lúc nào cũng đổi chỗ được)
Rất dễ trượt chân ở đây, vì ta viết các phép cạnh nhau như viết các con số. Khi đó tay viết $C_3\sigma_1C_3 = C_3^2\sigma_1$ trước khi đầu kịp nhìn. Hãy làm bằng tấm bìa. Vế trái là $\sigma_1$, còn vế phải là $\sigma_2$.

Bạn chỉ được đổi chỗ hai phép cạnh nhau sau khi đã hỏi chính cặp ấy. Điều luôn được phép là đặt một đường về cạnh phép của nó, ở cùng một đầu của cả hai vế.
:::

## Bao nhiêu lần thì trở lại {#sec:mtb-order-of-move}

Hãy lấy một phép và lặp lại nó: một lần, hai lần, ba lần. Một phân tử chỉ có chừng ấy phép, nên đến lúc nào đó một phép phải hiện ra lần nữa, và phép đầu tiên hiện ra lần nữa là $E$. Số lần cho đến khi $E$ hiện ra gọi là *bậc của phép*. Phép quay một phần ba vòng có bậc 3. Phép gương có bậc 2. Chính $E$ có bậc 1.

Bạn đã biết chữ này từ các trục. Trục bậc $n$ mang một phép quay bậc $n$. Nhưng hãy để ý: phép quay 180° quanh một trục bậc bốn thì có bậc 2, vì làm nó hai lần là trọn một vòng. Bậc thuộc về phép, chứ không chỉ thuộc về trục của phép.

Bậc của phép chính là điều mà người chủ tấm nệm muốn biết. Nếu có một phép cho thấy đủ bốn tư thế, thì $E$ phải hiện ra ở lần thứ tư chứ không sớm hơn. Câu hỏi ở trang đầu là câu này: *tấm nệm có phép nào bậc 4 không?*

## Tấm nệm {#sec:mtb-mattress}

::: figure fig:mtb-mattress-table {fig=f7-04-mattress-table width=0.85}
Mười sáu ô của một tấm nệm. Hãy nhìn đường chéo từ góc trên bên trái đến góc dưới bên phải.
:::

::: example ex:mtb-mattress (Tấm nệm không có phép nào tốt nhất)
Một tấm nệm có hai mặt như nhau là một viên gạch (@fig:kal-cube). Xem như một vật mà bạn nhấc lên rồi đặt xuống được, nó có bốn phép: $E$ và ba phép quay nửa vòng. Trục $x$ chạy dọc theo tấm nệm, từ phía chân lên phía đầu, còn trục $z$ thẳng đứng.

- $C_2(x)$: lật nó qua cạnh dài, như lật bánh xèo. Đầu vẫn là đầu, còn mặt dưới thì lên trên.
- $C_2(y)$: lật nó từ đầu sang chân. Cả hai thứ đều đổi.
- $C_2(z)$: để nằm nguyên và xoay. Phía đầu sang phía chân, và vẫn mặt ấy ở trên.

*Điền bảng.* Phép nào trong ba phép ấy làm hai lần cũng là $E$. Hai phép khác nhau cho phép thứ ba: lật nó như lật bánh, rồi để nằm mà xoay. Bây giờ mặt trên ở dưới, và phía đầu ở chỗ chân, đúng là việc mà $C_2(y)$ làm. Theo thứ tự kia, bạn cũng được như vậy.

*Đọc đường chéo.* Bốn lần $E$. Vậy $E$ có bậc 1, và ba phép kia có bậc 2. Không phép nào có bậc 4.

*Câu trả lời.* Dù bạn chọn phép nào để dán lên giường, nó cũng chỉ cho bạn thấy hai tư thế và không bao giờ cho thấy hai tư thế kia. Không phải vì bạn thiếu khéo léo. Điều đó nằm sẵn trong bảng.
:::

::: figure fig:mtb-mattress-walk {fig=f7-04-mattress-walk width=1}
Một phép, lặp lại mãi. Ở mỗi hàng trong ba hàng, chỉ có hai trong bốn tư thế hiện ra. Ở hàng cuối, hai phép thay phiên nhau, và cả bốn tư thế đều hiện ra.
:::

Đừng ra về tay không. Hai phép thay phiên nhau thì làm được: mùa xuân lật qua cạnh dài, mùa thu lật từ đầu sang chân, mùa xuân sau lật qua cạnh dài, mùa thu sau lật từ đầu sang chân. Từ lúc đầu, bạn lần lượt đến các tư thế $C_2(x)$, $C_2(z)$, $C_2(y)$ rồi trở lại $E$. Vậy tờ giấy dán trên giường cần hai phép và hai mùa. (Có những tấm nệm chỉ có một mặt để nằm. Về chúng, xem @exr:mtb-one-sided-mattress.)

Một tấm nệm nặng thì cần hai người, cái bảng nói gì cũng mặc.

## Tấm bìa làm được điều đó {#sec:mtb-square-card}

Bây giờ hãy lấy một tấm bìa vuông chỉ có dấu cộng ở một mặt, và đặt nó vào một cái khung vuông, dấu cộng lên trên. Mặt sau để trắng, nên phải nằm ở dưới. Tấm bìa có bốn tư thế, như tấm nệm. Hãy quay nó một phần tư vòng. Làm lại, làm lại, và làm lại lần nữa.

::: figure fig:mtb-plus-cards {fig=f7-04-plus-sign-cards width=1}
Một tấm bìa vuông có dấu cộng ở một mặt và một cái chấm ở một góc. Phép quay một phần tư vòng, lặp đi lặp lại, đi qua đủ bốn tư thế.
:::

Bốn phép và bốn phép, mà là hai cái bảng khác nhau. Ở bảng này, $E$ lấp đầy đường chéo. Ở bảng kia, trên đường chéo nó chỉ đứng hai lần, ở $E$ và ở phép quay nửa vòng. Vậy số phép không cho bạn biết mình có nhóm nào. Cái bảng thì cho biết. Ngoài hai bảng này không còn bảng bốn phép nào khác, nếu không kể tên gọi của các phép. (Vì sao thế, bạn tìm ra ở @exr:mtb-three-empty.)

Nhìn bảng, bạn có thấy được hai nhóm có "là một" không? Hãy ghép mỗi phép của nhóm này với một phép của nhóm kia. Nếu khi đó hai bảng khớp nhau từng ô một, thì hai nhóm chỉ khác nhau ở tên gọi. Tấm nệm và phân tử nước ghép được như thế, tuy tấm nệm có ba phép quay nửa vòng, còn nước có một phép quay nửa vòng và hai phép gương. Khi đó bậc của các phép cũng phải khớp nhau. Vậy nếu một nhóm có một phép bậc 4 mà nhóm kia không có, thì bạn thôi không cần tìm nữa.

::: figure fig:mtb-order-check {fig=f7-04-check-order-of-a-move width=0.85}
Cho phần tự kiểm tra: tám phép của một hình vuông trên bàn, bốn phép quay và bốn phép gương.
:::

::: check chk:mtb-order
1. Cho biết bậc của mỗi phép trong tám phép ở @fig:mtb-order-check.
2. Một phép $R$ có bậc 6. $R^2$, $R^3$ và $R^4$ có bậc bao nhiêu?
3. Trong một cái bảng, có một cặp mà thứ tự là quan trọng. Trong cặp ấy có thể có bao nhiêu phép là $E$?
4. Bạn của bạn bán giường và viết: "Mùa xuân để nằm mà xoay, mùa thu lật qua cạnh dài." Làm thế có đi qua đủ bốn tư thế không?
:::
