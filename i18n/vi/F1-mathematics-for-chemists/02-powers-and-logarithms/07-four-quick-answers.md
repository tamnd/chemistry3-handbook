---
title: Bốn cách đọc sai
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/07-four-quick-answers.md
source_hash: 9adcd3b3
translator: agent:vi-2026-12
reviewed_by: ""
---

<!-- chb:allow W002, W003 the words are the title of the study -->
Năm 2006, Dianne và James Watters công bố một nghiên cứu với sinh viên năm thứ nhất học hoá sinh. Họ muốn biết vì sao pH lại khó với các sinh viên đến thế. Một sinh viên đã cho nghiên cứu ấy cái tên của nó: "Em không biết thật ra log là gì, em chỉ biết cái phím của nó nằm ở đâu trên máy tính." Khi không có máy tính bỏ túi, tất cả sinh viên trừ một người đều không làm được một phép tính nhỏ có logarit [@watters2006].

Bạn đã đi qua cả một chương mà không cần cái phím ấy. Bốn khung sau thử xem bạn đã thật sự bỏ được nó chưa. Hãy trả lời câu hỏi trong mỗi khung trước khi đọc tiếp.

::: misconception mis:lgs-button (Logarit là một cái phím)
Máy tính bỏ túi của bạn bị hỏng. Bạn có nói được $\log_{10} 5000$ nằm giữa hai số nguyên nào không?

Hãy đặt câu hỏi: 5000 là mười mũ mấy? Mười mũ ba là 1000, mười mũ bốn là 10 000. Vậy đáp số nằm giữa 3 và 4. Nó gần 4 hơn, vì 5000 kém 10 000 một lần chia đôi, và $4 - 0{,}30 = 3{,}70$. Máy trả lời mà không nói cho bạn biết câu hỏi (@fig:lgs-button). Khi biết câu hỏi, bạn thấy được một đáp số là sai (@sec:lgs-question).
:::

::: figure fig:lgs-button {fig=f1-02-button width=1}
Cùng một con số, hai lần. Bên trái, bạn biết cái gì hiện ra. Bên phải, bạn biết nó có nghĩa gì.
:::

::: misconception mis:lgs-twice (pH 3 không phải là acid gấp đôi pH 6)
Một dung dịch có pH 6, một dung dịch khác có pH 3. Dung dịch thứ hai có nhiều ion hydrogen gấp bao nhiêu lần?

Một nghìn lần. Ba bước pH là ba lần nhân mười (@fig:lgs-times-or-plus). Thương số của hai pH, $6/3 = 2$, hoàn toàn không có nghĩa. Nó sẽ thay đổi nếu ai đó chọn một giá trị quy chiếu khác 1 mol/L. *Hiệu* của hai pH thì có nghĩa, vì một bước trên thang logarit là một số lần. Số ion gấp đôi là một bước 0,30, từ pH 6 xuống 5,70 (@sec:lgs-factor).
:::

::: figure fig:lgs-times-or-plus {fig=f1-02-times-or-plus width=1}
Từ pH 6 đến pH 3. Mỗi bước, con số trên nhãn giảm đi một, còn số chấm tăng gấp mười lần.
:::

::: misconception mis:lgs-gone-after-two (Sau hai chu kì bán rã còn lại một phần tư)
Trong một chu kì bán rã, một nửa số nguyên tử phân rã. Sau hai chu kì có phải đã hết sạch không?

Còn lại một phần tư. Trong chu kì thứ hai, chỉ một nửa của số *còn lại* phân rã, mà số ấy ít hơn rồi. Cảm giác rằng mọi thứ phải hết là do ta nghĩ theo đường thẳng. Nếu nửa đầu mất 4 ngày thì theo đường thẳng, nửa sau cũng cần 4 ngày. Đó là một cây nến, mỗi giờ cháy ngắn đi một đoạn như nhau (@fig:lgs-candle-or-atoms). Một nguyên tử thì không biết bao nhiêu nguyên tử khác đã mất đi (@sec:lgs-half-life).
:::

::: figure fig:lgs-candle-or-atoms {fig=f1-02-candle-or-atoms width=1}
Một cây nến cần 4 ngày để cháy hết nửa đầu, bên cạnh 32 nguyên tử có chu kì bán rã 4 ngày. Sau 8 ngày cây nến đã hết, còn các nguyên tử vẫn còn một phần tư.
:::

::: misconception mis:lgs-mean (Trung bình của hai pH không phải là pH của hỗn hợp)
Câu này bạn đã đoán ở đầu chương. Trộn hai thể tích bằng nhau có pH 3 và pH 5. Hỗn hợp có pH 4 không?

Nó có pH 3,30. Các *ion* chia nhau thể tích mới, nên phải lấy trung bình của các nồng độ. Trong @fig:lgs-mean-of-ph, điểm giữa của cây thước pH không trùng với điểm giữa của số ion. Ở điểm giữa của cây thước pH chỉ có một phần mười số ion của pH 3, còn hỗn hợp có một nửa. Trên cây thước đếm số lần, số lớn hơn thắng (@sec:lgs-factor).
:::

::: figure fig:lgs-mean-of-ph {fig=f1-02-mean-of-ph width=1}
Hai điểm giữa. Ở trên, trên cây thước đếm ion, hỗn hợp nằm chính giữa hai dung dịch. Ở dưới, trên cây thước đếm số lần, cũng hỗn hợp ấy nằm sát dung dịch đặc hơn.
:::

Cả bốn có chung một gốc rễ. Logarit đếm số lần, còn ta thì quen với những cây thước đếm lượng. Vậy trước khi so hai con số trên một thang đo, hãy hỏi một bước của thang ấy có nghĩa gì. Một bước là *cộng thêm*, hay là *nhân lên*?
