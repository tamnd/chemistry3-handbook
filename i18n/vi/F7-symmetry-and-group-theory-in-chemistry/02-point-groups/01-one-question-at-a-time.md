---
title: Mỗi lần một câu hỏi
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/01-one-question-at-a-time.md
source_hash: 544687f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy từ ngăn kéo ra một mô hình của nước và một mô hình của sulfur tetrafluoride. Nước có ba nguyên tử và phẳng. Sulfur tetrafluoride có năm nguyên tử và trông như cái bập bênh. Chúng có gì chung? Hãy lập danh sách. Cả hai có "không làm gì", một phép quay nửa vòng và hai gương chứa trục. Trong hai danh sách không còn gì khác nữa.

## Một ô là một danh sách phép {#sec:knd-box}

Hãy cầm hai mô hình sao cho trục của chúng đều chỉ lên trên và các gương đứng theo cùng những hướng. Bây giờ mỗi phép của cái thứ nhất là một phép của cái thứ hai, và ngược lại. Đó là điều chúng tôi muốn nói khi viết "cùng một danh sách". Như thế không chỉ là cùng số phép. Các *loại* phép phải khớp, và vị trí của các trục và các gương đối với nhau cũng phải khớp.

::: definition def:knd-point-group (Nhóm điểm) {lean="none: một định nghĩa, không có gì để chứng minh"}
Tất cả các phép của một phân tử hợp lại là **nhóm điểm** của phân tử ấy. Hai phân tử có cùng nhóm điểm khi bạn có thể cầm chúng sao cho mỗi phép của phân tử này cũng là một phép của phân tử kia.
:::

Khi xếp loại, chúng tôi vẫn nói "ô", và khi dùng tên thì nói "nhóm". Có chữ "điểm" vì trong mọi phép đều có một điểm đứng yên. Điểm nào? Một phép chỉ đổi chỗ các nguyên tử cùng loại cho nhau. Vì thế điểm giữa của tất cả các nguyên tử, tức là trung bình các vị trí của chúng, trước và sau phép vẫn là một. Mọi trục, mọi gương và tâm của phân tử đều đi qua điểm ấy. Điều này giúp bạn khi tìm: hãy cầm mô hình ở chính giữa, thì trục nào cũng chạy qua ngón tay bạn.

Vì sao gọi là "nhóm"? Từ này là của toán học. Nó nói rằng hai phép trong danh sách, làm liền nhau, lại cho một phép trong danh sách. Chương 4 bắt đầu từ đó.

## Lối đi {#sec:knd-path}

::: figure fig:knd-path {fig=f7-02-one-question-at-a-time width=1}
Sáu câu hỏi. Bạn bắt đầu từ trên và dừng lại khi có một mũi tên rời lối đi. Ở mỗi điểm cuối có một phân tử lấy từ ngăn kéo.
:::

::: proposition prop:knd-questions (Sáu câu hỏi, theo thứ tự này) {lean="none: việc không còn ô nào khác cần một chứng minh dài hơn, tập này chỉ nêu mà không trình bày"}
1. *Có phải đường thẳng không?* Tất cả các nguyên tử có nằm trên một đường thẳng không?
2. *Có phải hình lập phương không?* Có từ hai trục bậc ba trở lên hay không?
3. *Trục chính là trục nào?* Bậc cao nhất của một trục là bao nhiêu? Nếu không có trục nào, hãy tìm một gương, rồi tìm tâm, và dừng lại.
4. *Có trục ngang không?* Có trục bậc hai nào vuông góc với trục chính không?
5. *Có gương ngang không?* Có gương nào vuông góc với trục chính không?
6. *Có gương dọc không?* Có gương nào chứa trục chính không?

Mọi phân tử đều rời lối đi này ở đúng một điểm cuối.
:::

Câu cuối cùng thì chúng tôi nêu ra mà không chứng minh. Điều bạn kiểm tra được là các câu hỏi rất rõ ràng: với mỗi mô hình, câu nào cũng có câu trả lời "có" hoặc "không", hoặc một con số mà bạn tìm được bằng ngón tay. Các chữ trong tên hiện ra dọc đường. Câu 1 và câu 2 cho những tên riêng. Câu 3 cho con số, câu 4 cho chữ in hoa, còn câu 5 và câu 6 cho chữ thường.

Một lối đi kiểu này được in cho các nhà hoá học vào năm 1968 [@carter1968]. Các sách vẽ nó theo nhiều cách, và thứ tự các câu hỏi không phải sách nào cũng giống nhau. Các ô thì giống nhau.

## Câu 1 và câu 2: cho những phân tử đặc biệt đi riêng {#sec:knd-first}

::: figure fig:knd-line-or-cube {fig=f7-02-line-or-cube-first width=1}
Hai câu hỏi đầu. Một đường thẳng phủ kín chính nó sau khi quay một góc bất kì. Một hình lập phương có nhiều trục bậc ba. Mọi phân tử khác đi tiếp đến câu 3.
:::

*Đường thẳng.* Trong $\ce{CO2}$, mọi nguyên tử nằm trên một đường thẳng. Bạn có thể quay nó quanh đường ấy một góc bất kì, 1° hay 77°, và không ai nhận ra. Không phân tử nào khác làm được thế. Vậy đường thẳng có một danh sách dài vô tận, và nó được một ô riêng. Chỉ cần nhìn thêm một lần nữa: hai đầu có giống nhau không? @sec:knd-lines có hai cái tên ấy.

*Hình lập phương.* Hãy tìm hai trục khác nhau có bậc từ ba trở lên. Methane có bốn trục như thế, mỗi trục đi qua một nguyên tử hydrogen. Nếu tìm được hai thì bạn sẽ còn tìm được thêm, và phân tử nằm vừa trong một hình lập phương, hoặc trong một quả cầu ghép từ mười hai mặt năm cạnh. Trong ngăn kéo chỉ có methane, silane, tetrachloromethane và sulfur hexafluoride thuộc loại này. Chúng có nhiều phép đến mức tìm từng phép một sẽ mất cả buổi chiều. Vì vậy lối đi cho chúng đi riêng trước. @sec:knd-cube đếm các phép ấy.

Sao không bắt đầu bằng trục chính? Hãy thử với methane. Bạn tìm được một trục bậc ba. Rồi bạn tìm các trục bậc hai vuông góc với nó, không thấy, tìm được ba gương chứa nó, và viết ra ô của ammonia. Từng bước một đều đúng, còn kết quả thì sai, vì bạn chưa hề hỏi xem có trục thứ hai giống trục thứ nhất hay không.

## Câu 3: trục chính {#sec:knd-main}

::: definition def:knd-main-axis (Trục chính) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Trục chính* của một phân tử là trục có bậc cao nhất. Trong sách tiếng Anh, trục này gọi là **principal axis**. Nếu có ba trục bậc hai vuông góc với nhau từng đôi một và không trục nào có bậc cao hơn, hãy xem có hai trục nào giống nhau không. Khi đó trục thứ ba là trục chính. Nếu không có hai trục nào giống nhau, hoặc cả ba đều giống nhau, thì chọn trục nào cũng được.
:::

Có hai gợi ý cho đôi tay. Một trục đi qua một nguyên tử, qua điểm giữa của một liên kết, qua tâm của một vòng, hoặc qua khoảng trống ở giữa các nguyên tử. Và bậc của trục phải là ước của số nguyên tử như nhau đứng quanh trục. Có ba nguyên tử như nhau quanh một đường: hãy thử 120°. Có sáu: hãy thử 60°, rồi 120°.

::: figure fig:knd-main-axis {fig=f7-02-find-the-main-axis width=1 interactive=find-the-main-axis}
Năm phân tử, mỗi phân tử có trục chính của mình. Dấu tô đặc ở đầu trục cho biết bậc. Ở phân tử cuối có ba trục bậc hai tranh nhau, và trục chạy dọc theo các nguyên tử carbon thì khác hai trục kia.
:::

Phân tử cuối trong @fig:knd-main-axis là allene, $\ce{C3H4}$. Nó có ba nguyên tử carbon thẳng hàng, và hai nhóm $\ce{CH2}$ ở hai đầu đặt chéo nhau thành chữ thập. Nó có ba trục bậc hai. Một trục chạy dọc theo các nguyên tử carbon, và trên cùng đường ấy có một $S_4$. Hai trục còn lại vuông góc với trục này, và hai trục ấy giống nhau. Vậy trục thứ nhất là trục chính. Chúng ta sẽ trở lại với allene, vì hai trục còn lại của nó rất dễ bị bỏ sót.

Nếu không có trục nào thì sao? Khi đó hãy hỏi xem có gương không, rồi có tâm không. Dù tìm thấy gì, lối đi cũng dừng ở đó. Mục sau bắt đầu với những ô nghèo nàn này.

::: figure fig:knd-first-question {fig=f7-02-check-first-question width=1}
Cho phần tự kiểm tra: sáu phân tử. Phân tử nào rời lối đi ở câu 1 hoặc câu 2?
:::

::: check chk:one-question
1. Trong @fig:knd-first-question, những phân tử nào rời lối đi ở câu hỏi thứ nhất, và những phân tử nào ở câu hỏi thứ hai?
2. Trục chính của $\ce{PF5}$ là đường nào, và bậc của nó là bao nhiêu? Phân tử có bao nhiêu trục bậc hai?
3. Ethene, $\ce{C2H4}$, là phân tử phẳng. Nó có ba trục bậc hai. Chúng nằm ở đâu? Gọi trục nào là trục chính thì có quan trọng không?
4. Một người bạn cho rằng ethyne, $\ce{C2H2}$, có trục chính bậc 6, "vì 60° thì khớp". Bạn sẽ nói gì?
:::
