---
title: Trung bình của mọi phép
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/02-the-mean-of-all-moves.md
source_hash: 07e8635c
translator: agent:vi-2026-12
reviewed_by: ""
---

Người thợ gốm đặt một cục đất sét méo mó lên bàn xoay. Khi bàn quay, bàn tay lần lượt chạm vào mọi phía của cục đất, và các chỗ lồi mòn dần. Cuối cùng cái bình tròn quanh trục. Chỗ nào chỉ nhô lên ở một phía thì đã biến mất. Chỗ nào nhô lên khắp một vòng thì vẫn còn. Trong mục này, bạn làm đúng như thế với sáu phép của ammonia. Kết quả là điều có ích nhất của cả tập sách, và chỉ cần bốn dòng để chứng minh.

## Cộng những gì các phép tạo ra {#sec:chr-mean}

Hãy lấy một thứ cộng được: một mũi tên, hoặc một hình mẫu gồm các số trên các nguyên tử. Cho mỗi phép của nhóm tác động lên nó. Có bao nhiêu phép thì bạn có bấy nhiêu ảnh. Cộng chúng lại, rồi chia cho số phép $h$:
$$ \text{trung bình} = \frac{1}{h}\sum_R \mathsf{D}(R)\,\mathbf{v} . $$ {#eq:chr-mean}
Kí hiệu $\sum_R$ nói: hãy đi qua mọi phép $R$, và $E$ là một trong số đó.

::: example ex:chr-three-arrows-zero (Ba mũi tên cách nhau 120°)
*Câu hỏi.* Một mũi tên dài 1 chỉ theo góc $\alpha$. Hãy cộng nó với các ảnh của nó sau $C_3$ và $C_3^2$.

*Bằng cách đi bộ.* Đặt ba mũi tên nối đuôi nhau. Mỗi mũi tên quay 120° so với mũi tên trước, và cả ba dài bằng nhau. Bạn đi một vòng quanh một tam giác có ba cạnh bằng nhau, và dừng ở chỗ xuất phát. Tổng bằng không, với mọi $\alpha$ và mọi độ dài.

*Bằng số.* Với $\alpha = 20°$, các phần dọc theo $x$ là $\cos 20° = 0{,}940$, $\cos 140° = -0{,}766$ và $\cos 260° = -0{,}174$. Tổng của chúng là 0,000. Các phần dọc theo $y$ là 0,342; 0,643 và −0,985, và tổng của chúng cũng là 0,000.

*Bạn có đoán như thế không?* Nhiều người nghĩ sẽ còn lại một mũi tên ngắn. Nhưng nó sẽ chỉ về đâu? Trong mặt phẳng, không hướng nào hơn hai hướng kia.
:::

Câu hỏi cuối cùng ấy là toàn bộ ý tưởng. Nếu còn lại một thứ gì, thì phép quay 120° phải để yên nó. Trong mặt phẳng, không mũi tên nào làm được điều đó.

::: figure fig:chr-mean-arrow {fig=f7-06-mean-of-an-arrow width=1}
Một mũi tên đứng nghiêng trong ammonia, và sáu ảnh của nó. Các phần nằm ngang triệt tiêu nhau. Phần còn lại của mũi tên nằm trên trục.
:::

Trong không gian thì *có thể* còn lại một thứ. Mũi tên nghiêng có một phần dọc theo trục, và cả sáu phép đều để yên phần này. Trung bình giữ nó lại và xoá sạch phần kia. Chỉ trong một dòng, bạn vừa tìm lại được lí do vì sao ammonia có thể có lưỡng cực dọc theo trục mà không có lưỡng cực nằm ngang (Chương 3).

Bây giờ đến các hình mẫu trên ba nguyên tử hydrogen. Hãy cho chúng ba số bất kì $a$, $b$, $c$. Mỗi số ghé mỗi chỗ với số lần như nhau. Vậy sau khi lấy trung bình, mỗi nguyên tử có $(a + b + c)/3$.

::: figure fig:chr-survives {fig=f7-06-what-survives-the-mean width=1}
Ba hình mẫu trước và sau khi lấy trung bình của mọi phép. Hình thứ nhất còn nguyên, hình thứ hai còn phần đều, hình cuối không còn gì.
:::

Hình mẫu (1; 1; 1) vẫn như cũ. Hình mẫu (3; 0; 0) trở thành (1; 1; 1). Hình mẫu (2; −1; −1) trở thành (0; 0; 0). Cái còn lại là phần đều, phần không bị phép nào làm thay đổi.

## Vì sao như thế, với mọi nhóm {#sec:chr-why-mean}

Bạn đã thấy ba trường hợp. Đây là lí do, và nó hoàn toàn không dùng đến ammonia.

::: derivation der:chr-mean-is-fixed (Cái còn lại của trung bình thì không phép nào làm thay đổi)
Gọi $\mathbf{m}$ là trung bình ở @eq:chr-mean. Hãy làm thêm một phép $Q$ lên nó.

1. $Q$ tác động lên từng ảnh trong tổng: $\displaystyle \mathsf{D}(Q)\,\mathbf{m} = \frac{1}{h}\sum_R \mathsf{D}(Q)\,\mathsf{D}(R)\,\mathbf{v}$.
2. Các ma trận nhân với nhau như các phép (@eq:mtx-product): $\displaystyle \phantom{\mathsf{D}(Q)\,\mathbf{m}} = \frac{1}{h}\sum_R \mathsf{D}(QR)\,\mathbf{v}$.
3. Cho $R$ chạy qua mọi phép. Khi đó $QR$ chạy qua hàng của $Q$ trong bảng các phép. Trong một hàng, mỗi phép đứng một lần (@prop:mtb-each-once). Vậy tổng này có đúng các số hạng như trước, chỉ khác thứ tự.
4. Thứ tự trong một tổng không quan trọng. Vậy $\mathsf{D}(Q)\,\mathbf{m} = \mathbf{m}$.

Điều này đúng với mọi $Q$, với mọi $\mathbf{v}$ và với mọi nhóm hữu hạn.
:::

::: lean der:chr-mean-is-fixed
**Máy tính đã kiểm tra điều này.** Lean kiểm tra bốn dòng này cho mỗi nhóm hữu hạn và cho mỗi bộ ma trận nhân với nhau như các phép. Nó cũng kiểm tra @prop:chr-mean-is-zero: nếu ngoài số không ra, chẳng có gì được mọi phép để yên, thì trung bình bằng không, dù bạn bắt đầu từ đâu.
:::

::: figure fig:chr-order-only {fig=f7-06-order-of-the-sum-only width=1}
Sáu người nắm tay nhau thành vòng tròn và đổi chỗ. Mỗi phép đưa từng người đến một chỗ mới. Những ai đứng trong vòng thì không thay đổi.
:::

::: proposition prop:chr-mean-is-zero (Trung bình xoá sạch những gì không đứng yên)
Trung bình trên mọi phép là một thứ không bị phép nào làm thay đổi. Nếu trong một bộ ma trận, ngoài số không ra, chẳng có gì được mọi phép để yên, thì trung bình bằng không, dù bạn bắt đầu từ đâu.
:::

Câu thứ hai suy ra từ câu thứ nhất. Mọi phép đều để yên trung bình. Nếu chỉ số không mới được như thế, thì trung bình *là* số không.

::: figure fig:chr-four-lines {fig=f7-06-proof-in-four-lines width=1}
Vẫn chứng minh ấy, bằng bốn hình. Nó chỉ cần đúng một thứ là quy tắc "mỗi phép một lần".
:::

*Điều này đã chứng minh.* Nó đã được chứng minh cho nước, cho benzene, cho quả bóng đá và cho cả những nhóm mà không phân tử nào có. Không cần cái bảng nào, cũng không cần thử trên ví dụ nào. Nếu bạn chỉ nhớ một dòng của chương này, hãy nhớ dòng này.

## Hệ quả thứ nhất: tổng của các số {#sec:chr-sum-of-a-row}

Nếu trung bình của mọi mũi tên đều bằng không, thì ma trận tạo ra trung bình ấy bằng không:
$$ \frac{1}{h}\sum_R \mathsf{D}(R) = 0 . $$
Khi nào thì như vậy? Một hàng không cắt được. Nếu nó chứa một thứ mà mọi phép đều để yên, thì thứ ấy là một khối riêng, và khi đó hàng này là hàng toàn số 1. Vậy mọi hàng khác không chứa gì đứng yên, và trung bình của nó là một ma trận toàn số không. Ma trận như thế có tổng đường chéo bằng không. Nói gọn lại, với mọi hàng trừ hàng toàn số 1, *đặc biểu của mọi phép cộng lại bằng không*.

Hãy thử với bánh xe: ba lần 1 và ba lần −1. Hãy thử với cặp mũi tên: 2 cho $E$, −1 cho mỗi phép quay trong hai phép quay, và 0 cho mỗi phép gương trong ba phép gương, $2 - 2 + 0 = 0$. Bạn phải đếm từng phép, chứ không phải từng lớp. Cột của các phép gương thay mặt cho ba phép.

::: figure fig:chr-signs {fig=f7-06-mean-of-a-row-of-signs width=1}
Sáu số của mỗi hàng, mỗi phép một số. Hai hàng cộng lại bằng không, còn hàng toàn số 1 cộng lại bằng sáu.
:::

Hàng toàn số 1 là ngoại lệ. Thứ gì có hàng này thì *đúng là* được mọi phép để yên, và trung bình giữ nó nguyên vẹn. Tổng của nó là $h$.

Còn một hỗn hợp thì sao? Hãy lấy ba nguyên tử với các tổng 3; 0 và 1. Sáu số là 3; 0; 0; 1; 1; 1, và trung bình của chúng là $6/6 = 1$. Có một hình mẫu không bị phép nào làm thay đổi, đó là hình mẫu (1; 1; 1). Ở @exr:mtx-sf6-arrows, bạn đã cộng 48 số cho sulfur hexafluoride rồi chia cho 48, và kết quả là 1. Khi ấy ta đã nói đó không phải là tình cờ. Số 1 đếm một hình mẫu: cả sáu nguyên tử fluorine cùng đi ra xa. Ở Chương 7, bạn sẽ chứng minh rằng lúc nào trung bình cũng đếm các hình mẫu như thế.

::: pitfall pit:chr-classes-count (Quên cỡ của lớp)
"$2 - 1 + 0$ là 1 chứ đâu phải không, vậy quy tắc sai rồi." Tổng này đi qua các *phép*. Có hai phép quay, và mỗi phép góp −1. Đứng trước mỗi lớp là cỡ của nó. Từ giờ trở đi, hãy đưa nó vào mọi tổng. Khi một phân số hiện ra ở chỗ đáng lẽ là số nguyên, thì lí do thường nằm ở đây.
:::

::: figure fig:chr-does-survive {fig=f7-06-check-does-it-survive width=1}
Cho phần tự kiểm tra: năm hình mẫu trên ba nguyên tử hydrogen.
:::

::: check chk:chr-mean
1. Những hình mẫu nào trong @fig:chr-does-survive có trung bình khác không? Hãy viết trung bình của từng hình.
2. Với nước, có người tìm được một bộ gồm bốn số 1; −1; −1; −1. Đó có thể là các số của một hàng không? Hãy dùng tổng.
3. Nước có bốn phép. Trong không gian, trung bình của mũi tên (2; 3; 5) là gì? Trục là $z$.
4. Ở dòng 3 của phần chứng minh, chuyện gì sẽ hỏng nếu hai phép $R$ khác nhau cho cùng một $QR$?
:::
