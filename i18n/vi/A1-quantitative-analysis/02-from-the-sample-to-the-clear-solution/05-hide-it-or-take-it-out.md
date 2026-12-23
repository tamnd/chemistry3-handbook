---
title: Che đi hay lấy ra
source: content/A1-quantitative-analysis/02-from-the-sample-to-the-clear-solution/05-hide-it-or-take-it-out.md
source_hash: 59b0e0d9
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ mọi thứ đã ở trong dung dịch: chất phân tích, và tất cả những chất khác. Bạn đặt câu hỏi bằng cách thêm một chất đối tác phản ứng với chất phân tích, hoặc bằng cách cho ánh sáng đi qua. Ai trả lời?

## Hỏi một, hai người trả lời {#sec:sep-two-answer}

Một loại nước khoáng có calcium và magnesium. Bạn muốn biết calcium, và Chương 7 sẽ cho bạn một chất đối tác nắm lấy ion calcium rồi giữ chặt. Đó là một chất đối tác tuyệt vời. Nhưng nó cũng nắm lấy cả ion magnesium (@fig:sep-two-answer).

::: figure fig:sep-two-answer {fig=a1-02-two-answer-one-asks width=1}
Chất đối tác tìm calcium và lấy luôn cả magnesium. Lượng chất đối tác không phân biệt được hai ion ấy.
:::

::: definition def:sep-interference (Sự cản trở) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự cản trở** là sự thay đổi của kết quả do một thứ trong mẫu không phải là chất phân tích gây ra. Thứ ấy có thể trả lời thay cho chất phân tích, hoặc làm cho chất phân tích trả lời yếu đi hay mạnh lên.
:::

Giả sử nước ấy có 2,0 mmol/L calcium và 0,8 mmol/L magnesium. Chất đối tác báo 2,8. Như vậy là thừa 40 phần trăm, và lần đo thứ hai, thứ ba cũng sẽ lại báo 2,8. Sự cản trở thì ổn định. Nó cư xử rất lịch sự, và chính vì thế mà nó nguy hiểm.

Có thể viết điều đó ra, với một trọng số cho mỗi chất. Nếu phương pháp thấy một đơn vị của chất bên cạnh với độ nhạy $k_\text{I}$, và một đơn vị của chất phân tích với độ nhạy $k_\text{A}$, thì tín hiệu là
$$ S = k_\text{A} c_\text{A} + k_\text{I} c_\text{I} . $$ {#eq:sep-signal}
Ba con số quyết định chuyện này tệ đến đâu: chất bên cạnh trả lời mạnh thế nào, có bao nhiêu chất ấy, và có bao nhiêu chất phân tích. Tiếng trả lời yếu ớt của cả một đám đông có thể át đi một giọng nói rõ ràng. Trong nước biển có lượng vết sắt, đám đông lúc nào cũng ồn hơn.

Có ba lối ra. Bạn có thể tìm một câu hỏi mà chỉ chất phân tích trả lời. Bạn có thể bịt miệng chất bên cạnh. Hoặc bạn có thể mời nó ra khỏi phòng.

## Che chất bên cạnh {#sec:sep-masking}

Sắt ở trong dung dịch cùng với nhôm, và chất đối tác lấy cả hai. Bây giờ các ion fluoride đi vào. Chúng ngồi xuống quanh nhôm, nhiều nhất là sáu ion, và giữ nó chặt đến nỗi chất đối tác không còn tìm được chỗ nào nữa (@fig:sep-mask). Nhôm vẫn ở trong cốc. Nó chỉ thôi trả lời. Fluoride cũng liên kết với sắt(III), nhưng một chất đối tác tốt liên kết với sắt còn mạnh hơn, và lấy lại được sắt.

::: figure fig:sep-mask {fig=a1-02-mask-over-aluminium width=1}
(a) Chất đối tác muốn lấy cả hai kim loại. (b) Khi có fluoride, ion nhôm có một vòng bao quanh. Chất đối tác không mở được vòng này, nên chỉ có sắt trả lời. (c) Ion $\ce{AlF6^3-}$, với một fluoride ở mỗi đỉnh trong sáu đỉnh của nó. Các muối fluoride có độc.
:::

::: definition def:sep-masking (Sự che) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Che** một chất bên cạnh là liên kết với nó ngay trong dung dịch, mạnh đến nỗi nó không trả lời nữa. Nó vẫn ở lại trong dung dịch. Chất liên kết với nó gọi là *chất che*.
:::

Đây là một trường hợp thật, lấy từ một giáo trình: fluoride che nhôm và để sắt lại trong dung dịch [@harveyac21prep, Section 7.6]. Các bảng chất che kín cả nhiều trang giấy. Trong đó có ammonia, thiosulfate, tartrate và oxalate, mỗi chất kèm một danh sách những kim loại mà nó giữ được.

Nói một chút về mối nguy. Các muối fluoride có độc khi nuốt phải [@pubchem2026], và gặp acid thì chúng tạo thành hydrofluoric acid. Acid này là một trong những chất đáng sợ nhất của mọi phòng thí nghiệm, vì nó đi qua da và làm hại cơ thể ở sâu bên trong [@pubchem2026]. Phòng thí nghiệm nào dùng fluoride làm chất che thì có quy tắc viết sẵn cho việc ấy, và có người đã được đào tạo. Ở nhà không có chỗ cho một chất che như vậy, và không bài thực hành nào của cuốn sách này dùng nó.

Một chất che tốt phải qua được hai phép thử. Nó phải giữ chất bên cạnh *mạnh hơn* chất đối tác giữ. Và nó phải giữ *chất phân tích* yếu hơn chất đối tác giữ. Ở đây oxalate trượt phép thử thứ hai, vì nó che cả nhôm lẫn sắt như nhau. Một chất che giấu cả hai thì là tấm màn kéo kín cả sân khấu. Chương 7 đưa con số vào chữ "mạnh hơn".

## Lấy nó ra {#sec:sep-take-out}

Lối kia là tách thật sự. Một trong hai chất rời khỏi dung dịch, hoặc chuyển sang một chất lỏng khác, hoặc ở lại trên một cái cột. Với nước khoáng có một cách cũ và đơn giản. Khi làm cho nước có tính base mạnh, magnesium kết tủa dưới dạng hydroxide, còn phần lớn calcium vẫn tan. Khi đó chỉ calcium trả lời. Chương 7 sẽ làm phép tính này.

@fig:sep-mask-or-remove đặt hai lối cạnh nhau.

::: figure fig:sep-mask-or-remove {fig=a1-02-mask-or-remove width=1}
Hai lối để chất bên cạnh im tiếng. Che thì nhanh và không làm mất gì, nhưng phải có sẵn chất che. Tách thì lúc nào cũng có cách làm được, nhưng nó có đủ mọi mất mát của chương này.
:::

Một phép tách có một độ thu hồi cho mỗi chất, và bạn muốn hai số ấy cách nhau thật xa: gần 100 phần trăm cho chất phân tích và gần 0 cho chất bên cạnh.

::: example ex:sep-two-recoveries (Hai sai số bắt tay nhau)
Một mẫu có lượng sắt và lượng nhôm bằng nhau, và phương pháp thấy cả hai như nhau. Một phép tách cho 97 phần trăm sắt đi qua, và cho cả 2 phần trăm nhôm đi qua. (Các con số do chúng tôi đặt ra.) Kết quả sai bao nhiêu?

Phần sắt bị mất làm kết quả thấp đi 3 phần trăm. Phần nhôm đi theo làm nó cao lên 2 phần trăm. Vậy kết quả thấp hơn 1 phần trăm.
:::

Một phần trăm nghe thật tốt. Nhưng đó không phải là một phương pháp tốt. Đó là một phương pháp có hai sai số tình cờ trái dấu nhau. Nếu mẫu sau có nhôm nhiều gấp ba thì sai số thứ hai là 6 phần trăm, và kết quả *cao* hơn 3 phần trăm. Mà trên bàn thì không có gì thay đổi cả.

Vậy thử với một mẫu duy nhất là không đủ. Người ta thử một phương pháp với những mẫu có lượng chất bên cạnh khác nhau. Nếu kết quả chạy theo chất bên cạnh thì bạn đã tìm ra một sự cản trở, dù bạn chưa biết nó là gì.

## Có còn việc gì phải làm không? {#sec:sep-nothing}

Nhiều khi cách tốt nhất là không đổi gì trong cốc, mà đặt một câu hỏi hay hơn. Trong giấy chứng nhận ở @fig:qst-one-report, máy dò nhận ra calcium nhờ một màu ánh sáng mà chỉ calcium có. Nó không cần chất che. Những thiết bị tốt đã làm cho nhiều phép tách không còn cần nữa. Chúng không làm cho việc mở mẫu thành thừa: không thiết bị nào thấy được thứ còn nằm trên giấy lọc.

::: check chk:sep-who-interferes
1. @fig:sep-check-who có ba cặp. Trong cặp nào chất bên cạnh cũng trả lời? Bạn sẽ làm gì?
2. Một cái lọc giữ cát lại là che hay là tách?
3. Thêm nhiều chất che hơn mà kết quả không thay đổi. Điều này cho bạn biết gì?
:::

::: figure fig:sep-check-who {fig=a1-02-check-who-interferes width=1}
Cho phần tự kiểm tra. Một chất phân tích, chất bên cạnh nó, và cách phương pháp đặt câu hỏi.
:::
