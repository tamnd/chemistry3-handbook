---
title: Năm ý nghĩ sai
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/07-ideas-that-go-wrong.md
source_hash: 4fe6b364
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong chương này, cái bẫy nằm phía sau một phép tính đúng. Định thức đúng, hai con số đúng, rồi có người nói chúng *nghĩa là gì*. Năm khung dưới đây là những câu nói như thế. Đó là những lỗi mà chương này dễ dẫn đến, không phải danh sách lấy từ một công trình nghiên cứu. Hãy đọc mấy dòng đầu của mỗi khung và trả lời trước khi đọc tiếp.

::: misconception mis:eig-line-per-bond (Không phải mỗi liên kết một vạch)
"Carbon dioxide có hai liên kết, nên bảng số liệu ghi hai số sóng cho dao động kéo dãn, mỗi liên kết một số."

Đếm được hai thì đúng, còn lí do thì sai. Trong chuyển động ở 2349 cm⁻¹, cả hai liên kết cùng dao động, và trong chuyển động ở 1333 cũng thế. Một số sóng là của một *chuyển động của cả phân tử*. Bạn cũng thấy điều này trong phổ hồng ngoại. Với dao động kéo dãn, nó chỉ có một vạch, ở 2349, vì ánh sáng không lay được dao động kéo dãn đối xứng (@sec:eig-infrared). Nếu mỗi liên kết có một vạch thì hai liên kết bằng nhau phải cho hai lần cùng một vạch. Hãy thử câu nói ấy với số 667. @fig:eig-each-bond cũng có chuyển động đó. Ở đó không liên kết nào dài ra, và cả ba nguyên tử đều tham gia. Cái mà các bảng gọi là "dao động kéo dãn của liên kết C=O" là một chuyển động có phần lớn dao động nằm ở một liên kết. Cách gọi này dùng được khi các liên kết kề bên dao động ở những số sóng khác, vì khi ấy sự ghép ít tác dụng (@sec:eig-unequal). Với hai liên kết bằng nhau ở cùng một nguyên tử thì không bao giờ như vậy (@sec:eig-co2).
:::

::: figure fig:eig-each-bond {fig=f1-09-each-bond-its-tone width=1}
Ý nghĩ ấy và phân tử thật. Trái: mỗi liên kết có một âm riêng. Phải: những chuyển động mà phân tử có, với con số của từng chuyển động.
:::

::: misconception mis:eig-equal-shares (Mức thấp không thuộc đều về cả hai)
"Liên kết là dùng chung, vậy hai electron ở mức thấp có mặt ở hai nguyên tử thường xuyên như nhau."

Điều đó đúng với hai nguyên tử hydrogen, vì ở đó hai bên bằng nhau. Nếu một orbital thấp hơn thì hỗn hợp ở mức thấp gồm phần lớn là orbital ấy (@sec:eig-unequal). Khi khoảng cách gấp ba lần sự ghép, các phần là 92 và 8 phần trăm, như trong @fig:eig-shares-both. Nguyên tử kia có lại phần của mình ở mức cao, nhưng ở đó không có electron. Vậy một cặp electron dùng chung vẫn có thể ở phần lớn tại một nguyên tử, và liên kết phân cực là như thế.
:::

::: figure fig:eig-shares-both {fig=f1-09-shares-both-levels width=1}
Các phần ở cả hai mức, khi khoảng cách gấp ba lần sự ghép. Mỗi cột có 100 phần trăm, và mỗi hàng cũng vậy. Nhưng chỉ mức thấp có electron.
:::

::: misconception mis:eig-diagonal (Các giá trị riêng không nằm trên đường chéo)
"Ma trận có các hàng (4; 1) và (1; 3), vậy các giá trị riêng là 4 và 3."

Với chuỗi A → B → C thì làm thế được, và có lẽ bạn đã quen từ đó. Làm được là vì mọi con số phía trên đường chéo đều bằng không. Nếu các con số ở cả hai bên đều khác không thì các giá trị riêng dời đi. Với một sự ghép, giá trị trên đi lên và giá trị dưới đi xuống (@sec:eig-levels). Cả hai lần tổng đều là 7, nên thử bằng tổng thì không tìm ra lỗi này. Tích thì tìm ra: định thức là 11 chứ không phải 12. Các giá trị riêng là 4,62 và 2,38.
:::

::: misconception mis:eig-fast-rules (Bước nhanh không quyết định đoạn cuối)
"Bước thứ nhất có hằng số tốc độ lớn nhất, vậy nó quyết định phản ứng kéo dài bao lâu."

Nó quyết định phản ứng *bắt đầu* ra sao. Phần có con số lớn nhất tắt trước, và sau đó bạn không thấy nó nữa. Thứ còn lại lúc cuối là phần có giá trị riêng gần không nhất (@sec:eig-fast-dies). Khi nhiều người đi qua một cửa rộng rồi đến một cửa hẹp, cửa hẹp cho biết bạn phải chờ bao lâu.
:::

::: misconception mis:eig-trick (Giá trị riêng không chỉ là một mẹo để thi)
"Lấy đường chéo trừ đi λ, cho định thức bằng không, rồi giải. Hai con số ấy để làm gì thì không ai biết."

Cách làm ấy là phần ngắn nhất của câu chuyện. Hãy nói mũi tên là gì, và bạn biết con số là gì. Nếu mũi tên là một hỗn hợp hai dạng glucose thì con số là phần còn lại sau mười lăm phút. Nếu nó là một chuyển động thì con số là bình phương của một tần số. Nếu nó là một tổng của hai orbital thì con số là một năng lượng. Lần nào câu hỏi cũng như nhau: mũi tên nào giữ nguyên hướng? Bạn có thể hỏi câu ấy bằng một cây bút chì, không cần công thức nào (@sec:eig-stay). Khi có đáp án, hãy cho nó đi qua ma trận một lần nữa (@fig:eig-check-by-hand). Việc đó mất mười giây, và nó là phép thử tốt hơn mọi công thức.
:::
