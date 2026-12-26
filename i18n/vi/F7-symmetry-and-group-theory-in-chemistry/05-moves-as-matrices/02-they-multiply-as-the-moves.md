---
title: Chúng nhân với nhau như các phép
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/02-they-multiply-as-the-moves.md
source_hash: be437c5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có sáu ma trận cho ammonia. Chúng chỉ là một danh sách tên gọi thứ hai, hay chúng làm được điều mà tên gọi không làm được? Đây là một phép thử. Ở Chương 4, tấm bìa nói rằng phép quay rồi phép gương $\sigma_1$ cho $\sigma_2$. Các con số không biết gì về tấm bìa. Hãy xem chúng nói gì.

## Một ô, bằng số {#sec:mtx-one-box}

::: example ex:mtx-product-check (Phép quay nhân phép gương là một phép gương khác)
*Câu hỏi.* $\mathsf{D}(\sigma_1)\,\mathsf{D}(C_3)$ có bằng $\mathsf{D}(\sigma_2)$ không?

*Đặt phép tính.* Phép quay được làm trước, nên nó đứng bên phải, cạnh mũi tên. Ta lấy các ma trận cho $x$ và $y$ từ @fig:mtx-ammonia-six.
$$ \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} \\ \tfrac{\sqrt3}{2} & -\tfrac12 \end{pmatrix} = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} \\ -\tfrac{\sqrt3}{2} & \tfrac12 \end{pmatrix} $$

*Đọc kết quả.* Ma trận bên trái giữ hàng thứ nhất và đổi dấu hàng thứ hai. Bây giờ hãy so sánh. Gương $\sigma_2$ đứng ở 120°. Với $2\varphi = 240°$ trong @eq:mtx-mirror, bạn có $\cos 240° = -\tfrac12$ và $\sin 240° = -\tfrac{\sqrt3}{2}$. Đó là cùng một ô vuông.

*Thứ tự kia.* Bây giờ $\sigma_1$ đứng bên phải. Nó giữ *cột* thứ nhất của phép quay và đổi dấu cột thứ hai. Kết quả có các hàng $(-\tfrac12; \tfrac{\sqrt3}{2})$ và $(\tfrac{\sqrt3}{2}; \tfrac12)$. Đó là $\sigma_3$, đúng như tấm bìa đã nói.
:::

::: figure fig:mtx-one-box {fig=f7-05-box-of-the-table-in-numbers width=1}
Một ô trong bảng của ammonia. Hàng cho biết phép làm sau và đứng bên trái. Cột cho biết phép làm trước và đứng bên phải.
:::

Đó có phải là may mắn không? Không. Ma trận $\mathsf{D}(R)$ cho biết $R$ đưa các mũi tên đến đâu. Cho các ảnh ấy đi tiếp qua $\mathsf{D}(Q)$, bạn có chỗ của các mũi tên sau cả hai phép. Mà đó chính là các cột của $\mathsf{D}(QR)$. Vậy với hai phép bất kì
$$ \mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R) . $$ {#eq:mtx-product}
Phép nhân ma trận sinh ra là để làm việc này: @def:eig-product nói "trước hết ma trận bên phải, rồi ma trận bên trái", đúng thứ tự ta viết các phép.

## Cả một cái bảng {#sec:mtx-six-by-six}

Như vậy ba mươi sáu ô phải ra đúng, không trừ ô nào. Một chương trình đã làm hết, và @fig:mtx-six-by-six cho thấy kết quả mà không có một cái tên nào. Mỗi ma trận trong sáu ma trận là một ô vuông nhỏ có bốn màu. Cũng sáu ô vuông ấy lấp đầy cái bảng, và không có ô vuông thứ bảy.

::: figure fig:mtx-six-by-six {fig=f7-05-six-by-six-with-matrices width=1}
Bảng của ammonia, mỗi ma trận là một ô vuông nhỏ. Xanh đậm là 1, xanh nhạt là một nửa hoặc 0,87, trắng là số không, và màu cam là các số nhỏ hơn không. Hãy so một ô bất kì với @fig:mtb-fill.
:::

::: definition def:mtx-representation (Biểu diễn ma trận) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy cho mỗi phép $R$ của một nhóm một ma trận vuông $\mathsf{D}(R)$, tất cả cùng cỡ. Nếu $\mathsf{D}(Q)\,\mathsf{D}(R) = \mathsf{D}(QR)$ đúng cho mọi cặp phép, và $\mathsf{D}(E)$ có số 1 trên đường chéo và số 0 ở mọi chỗ khác, thì bộ các ma trận này là một **biểu diễn ma trận** của nhóm.
:::

Tên dài này thường gặp trong sách, và chữ "biểu diễn" nói rất đúng: các ma trận đóng vai các phép, như một diễn viên đóng vai vua. Trong tập này, ta thường nói *một bộ ma trận*. Định nghĩa chỉ đòi một điều, là chúng nhân với nhau như các phép. Nó không đòi hai phép phải có hai ma trận khác nhau. Nó cũng không nói các ma trận tác động lên cái gì, và mục sau sẽ dùng đến điều này.

Có hai điều được cho không. Đường về của một phép có ma trận xoá được ma trận thứ nhất. Với phép quay hay phép gương, bạn không cần tính gì: hãy viết các hàng thành các cột. Cứ thử với $C_3$. Bạn được ma trận của $C_3^2$. Còn quy tắc dấu ngoặc của @def:mtb-group, mà tấm bìa chỉ cho thấy được từng trường hợp một, thì đúng cho mọi ma trận, vì một tổng các tích không quan tâm bạn bắt đầu cộng từ đâu.

## Cộng một và trừ một {#sec:mtx-hand}

Bây giờ bạn có thể hỏi một ma trận câu hỏi khó đối với con mắt: *bạn có phải là điều tôi làm được với một vật thật không?* Phép quay thì làm được với một mô hình trên tay. Phép gương, phép nghịch đảo và phép quay phản xạ thì không, vì chúng biến bàn tay phải thành bàn tay trái (@sec:kal-five).

@der:vec-hand của Tập F1 đã cho con số trả lời câu này. Hãy lấy ba cột làm ba cạnh của một cái hộp, và tính thể tích của nó có kèm dấu. Phép quay cho +1, phép gương cho −1. Số này là *định thức* của ma trận, $\det\mathsf{D}$. Với hai hàng $(a; b)$ và $(c; d)$, nó là $ad - bc$. Với phép quay, đó là $\cos^2\theta + \sin^2\theta = 1$, còn với phép gương là $-\cos^2 2\varphi - \sin^2 2\varphi = -1$.

::: figure fig:mtx-hand {fig=f7-05-sign-of-the-volume width=1 interactive=sign-of-the-volume}
Ba mũi tên và cái hộp dựng trên chúng. Qua một phép quay, chúng giữ thứ tự: nhìn từ đầu của $z$, bạn đi từ $x$ đến $y$ ngược chiều kim đồng hồ. Qua một phép gương, phép nghịch đảo hay phép quay phản xạ, thứ tự bị đảo ngược, và thể tích mang dấu trừ.
:::

Dấu này nhân với nhau như các phép. Trừ nhân trừ là cộng: hai phép gương cho một phép quay. Bạn đã thấy quy luật này rồi, trong bốn khối màu của @fig:mtb-colours. Nếu thay mỗi ma trận bằng riêng cái dấu, bạn lại có một bộ nhân với nhau như các phép. Các ma trận của bộ này có một hàng và một cột. Vậy định nghĩa bao gồm cả nó, và bạn có bộ thứ hai cho cùng một nhóm.

::: figure fig:mtx-find-error {fig=f7-05-check-find-the-error width=0.85}
Cho phần tự kiểm tra: ba tích. Một trong ba tích bị sai.
:::

::: check chk:mtx-multiply
1. Một tích trong @fig:mtx-find-error bị sai. Hãy tìm ra nó bằng cách hỏi mũi tên $x$, không cần tính hết. Người ta đã mắc lỗi gì?
2. Nhân ma trận của $C_3$ với chính nó. Bạn được phép nào?
3. Có người cho mỗi phép trong sáu phép của ammonia số 1. Đó có phải là một bộ theo nghĩa của @def:mtx-representation không?
4. Có người cho hai phép quay và $E$ số 1, và mỗi phép gương số 2. Ô nào của bảng không còn đúng?
:::
