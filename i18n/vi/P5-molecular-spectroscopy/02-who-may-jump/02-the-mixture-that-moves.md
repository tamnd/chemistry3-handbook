---
title: Trạng thái trộn thì chuyển động
source: content/P5-molecular-spectroscopy/02-who-may-jump/02-the-mixture-that-moves.md
source_hash: 795f507a
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một câu đố. Trong Q1, mỗi mức là một trạng thái đứng yên. Đám mây của nó hôm nay và ngày mai có cùng một hình dạng. Một đám mây đứng yên thì có moment lưỡng cực đứng yên. Vậy không mức nào nhận được ánh sáng, và không mức nào phát ra được ánh sáng. Nhưng ngọn lửa nào, ngọn đèn nào cũng nói rằng các nguyên tử làm được. Sự đung đưa từ đâu ra?

## Một trạng thái thì đứng yên {#sec:jmp-stands-still}

Hãy nhớ những cái kim đồng hồ ở @sec:ope-clock-hands. Một trạng thái có năng lượng xác định $E$ mang một cái kim quay $E/h$ lần trong một giây. Kim quay, nhưng mật độ không thấy điều đó. Mật độ là bình phương, và trong bình phương, cái kim gặp ảnh gương của chính nó. Tích của hai cái bằng một (@fig:jmp-stands-still).

::: figure fig:jmp-stands-still {fig=p5-02-one-state-stands-still width=1}
Trạng thái 1 của một cái hộp ở bốn thời điểm. Hàm sóng quay cái kim đồng hồ của nó. Mật độ ở bên dưới lần nào cũng giống nhau.
:::

Vậy một trạng thái thì không có nhịp. Thế là may: nếu đám mây của trạng thái thấp nhất mà đung đưa, nguyên tử nào cũng sẽ phát ra ánh sáng cho đến khi hết sạch năng lượng. Thế giới bền vì các trạng thái thấp nhất của nó đứng yên.

## Hai trạng thái thì sóng sánh {#sec:jmp-slosh}

Bây giờ hãy để electron ở trong một *trạng thái trộn* của hai trạng thái, với hai phần bằng nhau của trạng thái 1 và 2 của cái hộp. Mỗi phần có cái kim riêng, và hai cái kim quay nhanh chậm khác nhau. Trong mật độ, bình phương của mỗi phần đứng yên. Tích của hai phần thì không:
$$ \rho(x,t) = \tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\cos\frac{2\pi(E_2 - E_1)t}{h}. $$ {#eq:jmp-slosh}
@der:ope-swing đã tính ra công thức này. Hãy nhìn số hạng cuối. Ở bên trái, $\psi_1$ và $\psi_2$ cùng dấu, nên lúc đầu mật độ cao hơn. Ở bên phải, chúng trái dấu, nên mật độ thấp hơn. Nửa lượt sau, cosin bằng −1, và mọi chuyện đảo lại. Đám mây sóng sánh từ trái sang phải rồi trở về, như nước trong cái bát mà ai đó đang bưng (@fig:jmp-sloshes).

::: figure fig:jmp-sloshes {fig=p5-02-mixture-sloshes width=1 interactive=mixture-sloshes}
Mật độ của một trạng thái trộn đều từ trạng thái 1 và 2 của một cái hộp 1 nm, ở năm thời điểm. Dấu nhọn là vị trí trung bình. Tính ra từ hai hàm. Trên trang web, bạn chọn hai trạng thái và cho thời gian chạy.
:::

Electron có điện tích. Khi vị trí trung bình của đám mây đung đưa, một lưỡng cực đung đưa. Đây chính là chỗ bám mà ánh sáng cần, và nó chỉ có trong trạng thái trộn.

## Nhịp là một hiệu {#sec:jmp-pace}

Nó sóng sánh nhanh đến đâu? @eq:jmp-slosh chỉ chứa $E_2 - E_1$. Đám mây trở về hình dạng ban đầu sau thời gian $h/(E_2 - E_1)$, nên nó đung đưa với tần số
$$ \nu = \frac{E_2 - E_1}{h}. $$ {#eq:jmp-beat}

Bạn biết công thức này rồi: một vạch thuộc về *hiệu* của hai mức (@sec:box-jump). Trong Chương 1, photon phải mang đến đúng phần năng lượng còn thiếu. Ở đây, chính con số ấy hiện ra làm nhịp của một đám mây. Hai bức tranh khớp nhau, và bức này giải thích điều mà bức kia để ngỏ. Photon nói vì sao năng lượng phải vừa. Đám mây nói ánh sáng bám vào đâu.

Hãy nghĩ đến hai cái đồng hồ. Một cái kim đi hết một vòng trong 11,0 fs, đó là kim của trạng thái 1 trong cái hộp 1 nm. Kim kia đi hết một vòng trong 2,75 fs. Không ai thấy được riêng một cái kim nào. Nhưng thời gian từ lần hai kim gặp nhau đến lần gặp tiếp theo thì thấy được, và đó là 3,67 fs (@fig:jmp-beat).

::: figure fig:jmp-beat {fig=p5-02-beat-gives-the-colour width=1}
Hai cái kim của trạng thái 1 và 2 trong cái hộp. Sau 3,67 fs, kim nhanh đã quay hơn kim chậm đúng một vòng, và cả hai lại trỏ về cùng một hướng. Thời gian này cho ta tần số của ánh sáng.
:::

Mốc 0 của năng lượng cũng tự mất đi. Nếu bạn đếm mọi năng lượng từ một sàn khác, cả hai kim quay nhanh thêm như nhau, và các lần gặp nhau vẫn ở chỗ cũ.

## Không phải trạng thái trộn nào cũng sóng sánh {#sec:jmp-breathes}

Hãy trộn trạng thái 1 và 3 của cái hộp. Lại có một tích đung đưa, và nhịp của nó là $(E_3 - E_1)/h$. Nhưng lần này hãy nhìn hình dạng. Cả hai hàm đều giống nhau ở bên trái và bên phải. Tích của chúng cũng vậy. Khi mật độ ở gần tường trái tăng lên, thì ở gần tường phải nó tăng lên đúng bằng thế. Đám mây dạt ra hai tường rồi trở về giữa. Nó *thở* (@fig:jmp-one-and-three).

::: figure fig:jmp-one-and-three {fig=p5-02-mixture-of-one-and-three width=1}
Mật độ của một trạng thái trộn đều từ trạng thái 1 và 3, ở năm thời điểm. Nó chuyển động, còn vị trí trung bình vẫn ở chính giữa.
:::

Vị trí trung bình không bao giờ rời điểm giữa. Không có lưỡng cực nào đung đưa, và một sóng dài không tìm thấy chỗ bám. Năng lượng thì vừa. Nhịp thì vừa. Vậy mà không có gì xảy ra. Bạn vừa tìm ra vạch bị cấm đầu tiên của mình, và chẳng có ai cấm nó cả.

::: check chk:jmp-does-it-move
@fig:jmp-check-move cho thấy ba trạng thái trộn, mỗi trạng thái ở lúc đầu và ở nửa lượt sau. Với mỗi trạng thái: vị trí trung bình có di chuyển để ánh sáng bám vào được không? Trong ba trạng thái, bạn quyết định được trạng thái nào mà không cần công thức?
:::

::: figure fig:jmp-check-move {fig=p5-02-check-does-it-move width=1}
Dành cho câu hỏi. Ba trạng thái trộn từ hai trạng thái trong một cái hộp, ở lúc đầu (đường liền) và ở nửa lượt sau (đường đứt). Tên các trạng thái không được cho biết.
:::

## Trạng thái trộn từ đâu ra? {#sec:jmp-who-mixes}

Lúc đầu, electron chỉ ở trạng thái 1. Rồi ánh sáng đến. Trường của nó kéo đám mây sang bên này một chút rồi sang bên kia một chút. Một đám mây bị kéo sang một bên thì không còn là trạng thái 1 nữa. Nó là trạng thái 1 cộng thêm một phần nhỏ của các trạng thái khác. Nếu nhịp của ánh sáng đúng bằng nhịp sóng sánh giữa 1 và 2, phần của trạng thái 2 lớn lên sau mỗi lượt. Nếu nhịp khác, một phần nhỏ đến rồi đi, và tính trung bình thì không còn lại gì.

Vậy trạng thái trộn không phải là điều kiện mà ai đó phải chuẩn bị trước. Ánh sáng vừa tạo ra nó vừa bám vào nó, trong cùng một việc. P16 theo dõi chuyện này theo thời gian, bằng một phương trình. Ở đây chúng ta chỉ cần lấy một điều từ đó: đám mây sóng sánh *xa* đến đâu? Nếu nó đi xa, chỗ bám tốt. Khoảng cách ấy là một con số cho mỗi cặp trạng thái.

Thế còn một trạng thái phát ra ánh sáng, trong bóng tối, không có sóng nào kéo nó? Một nguyên tử bị kích thích đứng một mình cũng làm việc này. Câu trả lời cần một lí thuyết trong đó chính trường cũng tuân theo cơ học lượng tử, và đó lại là chủ đề của P16. Chúng ta lấy một kết quả từ đó. Với ánh sáng đi ra, chính con số ấy quyết định, và mục tiếp theo sẽ làm ra nó.
