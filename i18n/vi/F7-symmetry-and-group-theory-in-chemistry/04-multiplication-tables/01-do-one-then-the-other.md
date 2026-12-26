---
title: Làm phép này, rồi làm phép kia
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/01-do-one-then-the-other.md
source_hash: 0d98c33a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt lên bàn một hình tam giác bằng bìa có ba cạnh bằng nhau, và viết vào mỗi đỉnh một chữ: a, b và c. Nó thay cho ba nguyên tử hydrogen của ammonia, nhìn từ phía có nguyên tử nitơ. Các chữ là bí mật của chúng ta. Đối với ammonia thì không có chữ nào, nhưng thiếu chúng thì bạn sẽ chẳng thấy gì xảy ra.

## Chỗ và đỉnh {#sec:mtb-places}

Trước khi làm gì, hãy tách riêng hai thứ rất dễ lẫn. Trên bàn có ba *chỗ*, và ta cho chúng các số 1, 2 và 3. Chỗ 1 ở bên phải. Chỗ 2 và chỗ 3 theo sau, ngược chiều kim đồng hồ. Các số được viết trên bàn, và không bao giờ di chuyển. Các chữ được viết trên bìa, và chúng đi đây đi đó.

::: figure fig:mtb-places {fig=f7-04-corners-named-in-the-room width=1}
Bên trái: các chỗ 1, 2, 3, trục và ba đường gương thuộc về cái bàn. Bên phải: tấm bìa đã quay một phần ba vòng. Các chữ đã dời đi, còn các số và các đường thì không.
:::

Các gương cũng thuộc về cái bàn. Gương thứ nhất, $\sigma_1$, đứng trên đường thẳng đi qua chỗ 1. Nó vẫn đứng đó cả khi đỉnh b đã đến chỗ 1. Vậy "làm $\sigma_1$" nghĩa là: cái gì nằm ở chỗ 1 thì ở lại, cái nằm ở chỗ 2 và cái nằm ở chỗ 3 đổi chỗ cho nhau, bất kể đó là chữ nào. Cũng như vậy, $\sigma_2$ giữ chỗ 2 và $\sigma_3$ giữ chỗ 3.

Với tấm bìa, bạn gần như làm được một phép gương. Hãy cầm đỉnh ở chỗ 1 và lật tấm bìa, cho mặt sau lên trên. Nếu mỗi đỉnh có chữ của nó ở cả hai mặt, thì bây giờ nhìn từ trên bạn thấy đúng điều mà gương sẽ cho thấy. Để biết chữ nào ở chỗ nào, chúng ta chỉ cần thế. (Trong không gian, lật và soi gương là hai phép khác nhau. Chuyện đó để cho @exr:mtb-d3-and-c3v.)

::: definition def:mtb-product (Tích của hai phép) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy làm một phép $R$, rồi làm một phép $Q$. Phép duy nhất đưa vật từ cùng chỗ đầu đến cùng chỗ cuối ấy gọi là *tích* của hai phép, và ta viết $QR$. Phép làm *trước* đứng ở bên *phải*.
:::

Vì sao ở bên phải? Vật được đưa đi đứng ở bên phải các kí hiệu, giống như con số đứng trong $\sin x$. Trong $QR$, chữ $R$ đứng sát vật, nên nó tác động trước. Hãy đọc là "$Q$ sau $R$". Một hai ngày đầu, bạn sẽ thấy nó ngược ngạo. Ở Chương 5, các phép trở thành những ô vuông chứa số, và chúng cũng đứng theo thứ tự này.

## Một phép quay và một phép gương {#sec:mtb-first-box}

Bây giờ hãy làm. Đi từng bước qua @fig:mtb-do-two với tấm bìa của bạn ở bên cạnh, và sau mỗi bước hãy viết ra các chữ ở chỗ 1, 2, 3.

::: figure fig:mtb-do-two {fig=f7-04-do-one-then-the-other width=1}
Hai phép và tích của chúng, trên cái bàn có ba chỗ. Phía trên: trước là phép quay một phần ba vòng, sau là phép gương qua chỗ 1. Phía dưới: cũng hai phép ấy theo thứ tự kia.
:::

::: example ex:mtb-turn-then-mirror (Quay và soi gương, theo hai thứ tự)
Lúc đầu a, b, c nằm ở chỗ 1, 2, 3. Ta viết là a b c.

*Quay trước.* $C_3$ đưa cái ở chỗ 1 đến 2, cái ở 2 đến 3, và cái ở 3 đến 1. Bây giờ đọc được c a b. Rồi đến $\sigma_1$: cái ở chỗ 1 ở lại, còn 2 và 3 đổi cho nhau. Đọc được c b a.

Phép duy nhất nào biến a b c thành c b a? Đỉnh b ở đúng chỗ 2 của nó, còn a và c đã đổi chỗ. Đó là phép gương qua chỗ 2. Vậy
$$ \sigma_1 C_3 = \sigma_2 . $$

*Soi gương trước.* $\sigma_1$ cho a c b. Sau đó phép quay đưa a từ 1 đến 2, c từ 2 đến 3, và b từ 3 đến 1. Đọc được b a c. Ở đây c nằm đúng chỗ của nó, vậy
$$ C_3\,\sigma_1 = \sigma_3 . $$

Hai kết quả khác nhau. Nếu ở cuối trang trước bạn đã viết "có", thì nhiều người cũng như bạn, và @sec:mtb-order-counts là dành cho bạn.
:::

Hãy để ý xem ví dụ này *không* cần gì: không phải tính góc nào, không phải tra quy tắc nào. Bạn đọc kết quả ngay trên tấm bìa. Hãy làm như thế lần nào cũng vậy, cho đến khi bảng đầy. Một quy tắc học thuộc lòng cho việc này sẽ bỏ rơi bạn ở phân tử tiếp theo, còn tấm bìa thì không.

## Ba mươi sáu ô {#sec:mtb-table}

Phép làm trước có sáu cách chọn, phép làm sau cũng có sáu. Vậy có ba mươi sáu cặp. Ta xếp chúng vào một cái bảng. *Cột* cho biết phép nào làm trước, *hàng* cho biết phép nào làm sau. Trong ô là tích, hàng nhân cột. (Có sách làm ngược lại. Trước khi tin một cái bảng lấy từ nơi khác, hãy nhìn ô của một phép quay và một phép gương.)

Có một hàng không tốn công gì. Khi $E$ là phép làm sau, thì chẳng có gì theo sau, và ô lặp lại đầu cột. Cột của $E$ cũng dễ như thế.

::: figure fig:mtb-first-row {fig=f7-04-fill-the-first-row width=0.85}
Cái bảng lúc bắt đầu. Hàng và cột của phép "không làm gì" đã đầy trước khi bạn làm. Hai ô lấy từ ví dụ cũng đã điền.
:::

Còn lại hai mươi ba ô. Các phép quay với nhau thì nhanh: một phần ba và một phần ba là hai phần ba, hai phần ba và một phần ba là trọn một vòng. Rồi đến các phép gương. Một phép gương làm hai lần là $E$. Hai gương khác nhau làm với nhau góc 60°, nên theo @prop:kal-two-mirrors chúng cho phép quay 120°, theo hướng từ gương làm trước đến gương làm sau. Các ô còn lại thì hãy dùng tấm bìa.

::: figure fig:mtb-fill {fig=f7-04-fill-the-table-of-ammonia width=1}
Bảng của sáu phép của ammonia, điền theo bốn bước: với $E$, các phép quay với nhau, một phép quay và một phép gương, và hai phép gương.
:::

Bây giờ hãy ngả người ra và nhìn cả bảng đã đầy. Trong ba mươi sáu ô chỉ có đúng sáu phép mà bạn bắt đầu. Không có phép thứ bảy nào hiện ra. Bạn có thể cứ làm mãi, phép này tiếp phép kia, mà không bao giờ ra khỏi danh sách ấy. Mọi chuyện đã có thể khác đi, như bạn sẽ thấy ở mục sau.

::: figure fig:mtb-colours {fig=f7-04-table-with-colours width=0.85}
Cũng cái bảng ấy, với phép quay và phép gương tô hai màu. Nó chia thành bốn khối. "Không làm gì" được kể là một phép quay, quay 0°.
:::

Màu tô cho thấy thêm một điều. Quay rồi quay là một phép quay. Soi gương rồi soi gương cũng là một phép quay. Một phép quay và một phép gương thì cho một phép gương, theo thứ tự nào cũng vậy. Đó đúng là quy luật về dấu của các số: cộng nhân cộng là cộng, trừ nhân trừ là cộng, cộng nhân trừ là trừ. Một phép gương đổi trái với phải, hai phép gương thì đổi trở lại, còn phép quay để nguyên. Hãy nhớ quy luật này. Ở Chương 6 bạn gặp lại nó dưới dạng một hàng các số 1 và −1.

::: figure fig:mtb-two-in-space {fig=f7-04-ammonia-two-moves width=1 interactive=ammonia-two-moves}
Cũng hai phép ấy với phân tử trong không gian. Một nguyên tử hydrogen mang dấu, điều mà nguyên tử thật không có. Hãy chọn hai phép và làm chúng liền nhau. Rồi đổi thứ tự, và xem dấu ấy dừng ở đâu.
:::

::: figure fig:mtb-three-boxes {fig=f7-04-check-three-boxes width=0.85}
Cho phần tự kiểm tra: ba ô còn trống.
:::

::: check chk:mtb-one-then-the-other
1. Các chữ đang nằm a b c. Bạn làm $\sigma_3$. Bây giờ bạn đọc được gì? Phép nào đưa chúng trở lại?
2. Trong @fig:mtb-three-boxes có ba ô trống. Hãy điền chúng bằng tấm bìa. Sau đó hãy tìm một cách điền mà không cần tấm bìa.
3. Tấm bìa đang nằm c a b, và bạn làm $\sigma_1$. Một bạn nói: "Đỉnh a ở lại, vì $\sigma_1$ là gương của a." Câu ấy sai ở đâu?
4. $C_3\,C_3^2\,\sigma_2$ là phép nào? Phép nào được làm trước tiên?
:::
