---
title: Kiểu của vòng
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/02-the-pattern-of-the-ring.md
source_hash: 3848f84a
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba nhóm ngồi trên vòng, và ba nguyên tử hydrogen ngồi ở những chỗ còn lại. Trong những cái lược, ta không thấy được các nhóm. Nhưng ta thấy được trong các nguyên tử hydrogen ai *sát bên* ai, và một cái ghế trống nói được nhiều như một cái ghế có người.

## Ba kiểu vòng, ba loại lược {#sec:noe-three-combs}

Hãy xét lần lượt từng họ, và chỉ vẽ các nguyên tử hydrogen.

*Nhóm ở 1, 2, 3.* Các nguyên tử hydrogen ngồi ở 4, 5 và 6, cạnh nhau. Nguyên tử ở giữa có láng giềng ở cả hai bên. Vạch của nó bị tách hai lần với 8 Hz, và ta được một vạch ba (hoặc một hình trông như thế). Hai nguyên tử ở ngoài, mỗi nguyên tử có một láng giềng gần, nên mỗi nguyên tử là một vạch đôi với 8 Hz, kèm một bước nhỏ 2 Hz từ nguyên tử ở đầu bên kia.

*Nhóm ở 1, 3, 5.* Các nguyên tử hydrogen ngồi ở 2, 4 và 6. Giữa hai nguyên tử bất kì luôn có một nhóm. Không ai có láng giềng gần, và không tín hiệu nào có bước 8 Hz. Mọi bước đều nhỏ.

*Nhóm ở 1, 2, 4.* Các nguyên tử hydrogen ngồi ở 3, 5 và 6. Nguyên tử ở 5 và ở 6 sát bên nhau. Nguyên tử ở 3 đứng riêng. Vậy có hai tín hiệu với 8 Hz, và một tín hiệu không có. Nguyên tử ở 5 còn có một bước nhỏ 2 Hz, vì nó ở vị trí meta với nguyên tử ở 3.

::: figure fig:noe-three-patterns {fig=a2-11-three-ring-patterns width=1}
Ba họ và những cái lược của chúng. Hãy tìm bước lớn 8 Hz: nó có ở cả ba tín hiệu, hoặc không ở tín hiệu nào, hoặc ở hai tín hiệu. Tính ở 500 MHz với các bước 8, 2 và 0 Hz; các độ chuyển dịch là tự đặt, nên hãy so những cái lược chứ đừng so các vị trí.
:::

Bạn không cần học thuộc ba hình. Một câu hỏi là đủ: *bao nhiêu trong ba tín hiệu có một bước lớn?*

| Số tín hiệu có bước lớn | Nhóm ở | Nghi phạm |
| --- | --- | --- |
| ba | 1, 2, 3 | 1, 2, 3 |
| hai | 1, 2, 4 | 5, 6, 7, 8, 9, 10 |
| không có | 1, 3, 5 | 4 |

Một bước lớn không bao giờ thuộc về riêng một tín hiệu. Một tương tác luôn có hai đầu, và khi a có 7,7 Hz từ b thì b có 7,7 Hz từ a. Nếu bạn chỉ thấy một tín hiệu như thế, hãy tìm bạn cặp của nó dưới một vạch khác, hoặc đo lại.

## Cái vòng trong lọ {#sec:noe-ring-measured}

::: figure fig:noe-ring-measured {fig=a2-11-carvacrol-ring width=1}
Ba tín hiệu của vòng trong phổ của ta. Hai tín hiệu có một bước lớn, và đó là cùng một bước. Tín hiệu thứ ba là một vạch đơn. Số đo: bản ghi 1154 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi cắt ra một khoảng.
:::

::: example ex:noe-carvacrol (Vòng có kiểu nào?)
*Nhìn.* @fig:noe-ring-measured có hai vạch đôi và một vạch hẹp. Bản ghi liệt kê các vạch [@bmrb2026]: 7,0425 và 7,0272; 6,7316 và 6,7163; 6,6494.

*Tính các bước.* Ở 500 MHz, một ppm là 500 Hz.

- $(7{,}0425 - 7{,}0272) \times 500 = 7{,}65$, nên a có 7,7 Hz.
- $(6{,}7316 - 6{,}7163) \times 500 = 7{,}65$, nên b có 7,7 Hz.
- c có một vạch. Bước của nó nhỏ hơn bề rộng của vạch.

*Đọc.* Hai tín hiệu có bước lớn, và cả hai có cùng một bước. Vậy a và b sát bên nhau. c đứng riêng. Đó là kiểu 1, 2, 4.

*Gạch bỏ.* Các nghi phạm 1, 2 và 3 bị loại, vì với chúng phải có tín hiệu thứ ba mang bước lớn. Nghi phạm 4 bị loại, vì nó không thể có bước lớn nào. Sáu nghi phạm còn trong danh sách: từ 5 đến 10.

*Điều còn sót.* Theo quy tắc, b phải bị c tách thêm một lần nữa với khoảng 2 Hz, và c cũng bị b tách như vậy. Trong đường cong đo được, các vạch rộng hơn thế nên ta không thấy. Ta nói điều đó trong bản báo cáo. Kết luận không cần đến nó.
:::

Một hình vẽ những cái lược đã lấy bốn tên khỏi danh sách. Nhưng con số còn lại là sáu chứ không phải hai. Đừng để tên của các loại lá thơm giục bạn.

::: figure fig:noe-six-left {fig=a2-11-six-are-left width=1}
Tấm bảng sau manh mối thứ nhất. Bốn nghi phạm bị gạch bỏ, và bên cạnh mỗi nghi phạm có ghi lí do. Sáu nghi phạm còn lại đều có kiểu 1, 2, 4.
:::

## Điều những cái lược không nói {#sec:noe-combs-silent}

Những cái lược nói những ghế *nào* đã có người. Chúng không nói *ai* ngồi. Với hai nguyên tử hydrogen a và b, một OH hay một $\ce{CH3}$ ngồi ở đỉnh bên cạnh thì cũng như nhau. Sáu nghi phạm của họ cuối cùng có cùng một kiểu.

Đến đây thì có một điều cám dỗ. Ba tín hiệu không chỉ có những cái lược, chúng còn có *vị trí*: 7,03; 6,72 và 6,65 ppm. Một nhóm OH đẩy electron vào vòng, và những nguyên tử hydrogen ở vị trí ortho và para với nó dời sang phải (Chương 7). Vậy bạn có thể nói rằng b và c ở gần OH, còn a ở xa, rồi chọn một nghi phạm.

Làm gợi ý thì điều này tốt. Nó còn chỉ đúng hướng nữa, như bạn sẽ thấy. Nhưng hãy xem bạn cần gì để kết luận. Cả thymol lẫn carvacrol đều có hai nguyên tử hydrogen ở vị trí ortho hoặc para với OH và một nguyên tử không ở vị trí ấy. (Hãy kiểm tra trên @fig:noe-ten-ways: ở cả hai, có một nguyên tử hydrogen ở vị trí meta với OH.) Vậy cả hai có hai tín hiệu nằm bên phải hơn và một tín hiệu nằm bên trái hơn. Hai chất chỉ khác nhau vài phần trăm ppm hoặc một phần mười ppm. Mà một phần mười là khoảng dời mà một dung môi khác, hoặc một lượng chất khác trong ống, có thể gây ra cho một vạch.

Một manh mối cần đến phần trăm, và một sai số cỡ phần mười: đó không phải là manh mối tốt. Ta muốn một câu hỏi mà một nghi phạm trả lời có, còn nghi phạm kia trả lời không.

::: figure fig:noe-check-pattern {fig=a2-11-check-pattern width=1}
Cho @chk:noe-pattern. Ba vòng A, B và C, mỗi vòng có ba nhóm. Tính ở 500 MHz; các độ chuyển dịch là tự đặt.
:::

::: check chk:noe-pattern
Hãy nhìn @fig:noe-check-pattern.

1. Trong A, trong B và trong C, có bao nhiêu tín hiệu mang một bước lớn?
2. Mỗi vòng có kiểu nào?
3. Trong một vòng, hai tín hiệu có cùng độ chuyển dịch và đứng chồng lên nhau. Đó là vòng nào, và nhờ đâu bạn nhận ra?
4. Một vòng có một tín hiệu d, 8,2 Hz, và một bạn cặp với 8,2 Hz. Đó có thể là một vòng có *hai* nhóm không?
:::
