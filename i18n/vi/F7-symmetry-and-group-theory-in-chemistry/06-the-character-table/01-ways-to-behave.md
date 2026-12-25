---
title: Những cách xử sự
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/01-ways-to-behave.md
source_hash: 20bbc0c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái trống, một cái đu và một đám mây chẳng liên quan gì đến nhau. Hãy hình dung từng thứ đứng trước một tấm gương, và chỉ hỏi một câu: *so với lúc trước, bây giờ trông nó thế nào?* Cái trống tròn trông vẫn thế. Cái đu đang ở bên trái thì sang bên phải. Đám mây tối ở phía dưới bên trái và sáng ở mọi chỗ khác thì thành tối ở phía dưới bên phải. Như vậy không phải là giữ nguyên, cũng không phải là ngược lại, mà là một thứ khác. Câu hỏi này nghèo nàn đến mức ba thứ khác hẳn nhau có thể cho cùng một câu trả lời. Chính vì thế mà nó có ích.

::: figure fig:chr-ways {fig=f7-06-ways-to-behave width=1}
Ba thứ trong cùng một tấm gương, và ba cách trả lời: "tôi vẫn như trước", "tôi ngược lại", và "tôi đã thành một thứ khác". Với câu trả lời thứ ba, bạn cần thêm một bạn cùng cặp.
:::

## Ba thứ đặt vào ammonia {#sec:chr-three-things}

Hãy dựng phân tử đứng lên, nguyên tử nitơ ở trên ba nguyên tử hydrogen và trục $z$ thẳng đứng. Đặt ba thứ vào đó.

*Một mũi tên nằm trên trục.* Nó chỉ từ phía các nguyên tử hydrogen lên nguyên tử nitơ. Quay phân tử 120°: mũi tên vẫn như trước. Soi gương: gương chứa trục, và mũi tên nằm trong gương. Vẫn như trước. Mỗi phép trong sáu phép cho mũi tên này số 1.

*Một bánh xe nhỏ trên trục.* Nó nằm ngang, và nhìn từ trên thì nó quay ngược chiều kim đồng hồ. Khi phân tử quay, bánh xe được đưa đi theo, và nó vẫn quay ngược chiều kim đồng hồ. Vậy các phép quay cho số 1. Còn gương thì sao?

::: figure fig:chr-wheel {fig=f7-06-wheel-in-a-mirror width=1}
Hãy hình dung một cái đồng hồ nằm trên bàn, phía sau là một tấm gương thẳng đứng. Trong gương, các kim chạy ngược. Nếu gương nằm dưới đồng hồ, hoặc nếu mặt đồng hồ quay vào gương, thì chiều quay trong căn phòng không đổi.
:::

Chỉ cần một ngón tay trong không khí là bạn thấy điều đó. Hãy khuấy một cái cốc tưởng tượng trước tấm gương treo trên tường phòng tắm. Trong gương, một ngón tay khác khuấy theo chiều kia. Vậy mỗi phép gương trong ba phép gương của ammonia cho bánh xe số −1. Bánh xe không bao giờ đứng yên và không bao giờ rời chỗ. Nó chỉ biết hai câu trả lời.

*Một cặp mũi tên nằm ngang.* Đó là $x$ và $y$ của Chương 5. Phép quay 120° biến mỗi mũi tên thành một hỗn hợp của cả hai. Vì thế không có con số nào cho riêng từng mũi tên của cặp. Cặp này có một ô vuông gồm bốn số, và bạn đã biết các tổng đường chéo của nó: 2; −1 và 0.

::: figure fig:chr-three {fig=f7-06-arrow-wheel-and-pair width=1 interactive=arrow-wheel-and-pair}
Mũi tên, bánh xe và cặp mũi tên trong ammonia, sau một phép. Các nét mờ cho thấy lúc trước chúng ở đâu.
:::

::: pitfall pit:chr-wheel (Phép quay không phải là mũi tên)
Sách vẽ một chuyển động quay thành một mũi tên dọc theo trục, theo quy tắc bàn tay phải. Đó chỉ là một cách vẽ. Phép gương chứa trục để yên một mũi tên thật nằm trên trục, nhưng nó đảo ngược chiều quay. Vì thế $z$ và chuyển động quay quanh $z$ thuộc về hai hàng khác nhau. Sách viết $R_z$ cho chuyển động quay quanh $z$, và $R_x$, $R_y$ cho hai chuyển động kia.

Nếu bạn không tin mắt mình: khi quay phân tử, bánh xe làm đúng như mũi tên. Với phép gương, phép nghịch đảo và phép quay phản xạ, nó làm như mũi tên, nhân với −1. Đó là dấu của thể tích ở @sec:mtx-hand.
:::

## Một hàng {#sec:chr-row}

Viết các số của ba thứ này xuống dưới nhau, và bạn có ba hàng.

::: figure fig:chr-numbers {fig=f7-06-numbers-of-the-three width=0.85}
Ba hàng, có được chỉ nhờ nhìn. Với cặp mũi tên, mỗi ô chứa tổng đường chéo.
:::

Ở Chương 5, bạn đã lấy một bộ ma trận cho ba nguyên tử và xoay các hướng của mình cho đến khi nó tách ra thành hai bộ nhỏ hơn. Hai bộ nhỏ ấy không cắt được nữa. Những bộ không cắt được nữa là tiền lẻ của cả môn này: mọi thứ khác đều do chúng ghép lại. Chúng cần một cái tên.

::: definition def:chr-row (Hàng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một bộ ma trận cho các phép của một nhóm là một **biểu diễn bất khả quy** nếu không có cách chọn hướng nào làm nó tách ra thành các khối. Trong sách này ta gọi nó là một *hàng*, vì các tổng đường chéo của nó, mỗi lớp một tổng, được in thành một hàng. Hai bộ như thế, nếu chỉ khác nhau ở cách chọn hướng, thì là cùng một hàng.
:::

Cái tên dài nói đúng điều đó bằng chữ Hán Việt: một biểu diễn không thể quy về những biểu diễn nhỏ hơn. Bạn sẽ gặp nó trong mọi cuốn sách và trên nhiều trang mạng. "Hàng" ngắn hơn, và nó cho bạn biết phải nhìn vào đâu.

Một bộ mà mỗi phép chỉ có một số thì không cắt được, vì chẳng có gì để cắt. Vậy mũi tên và bánh xe mỗi thứ cho một hàng. Với cặp mũi tên, chính bạn đã đi tìm chỗ cắt ở @fig:mtx-cut, và không có chỗ nào.

::: definition def:chr-table (Bảng đặc biểu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bảng đặc biểu** của một nhóm có một dòng cho mỗi hàng của nhóm ấy và một cột cho mỗi lớp các phép. Trong mỗi ô là đặc biểu, tức là tổng đường chéo, của hàng này cho một phép của lớp này.
:::

Vậy một cột nói: "bạn làm *điều này* với phân tử". Một hàng nói: "bạn là *loại* như thế này". Con số cho biết khi đó xảy ra chuyện gì. 1 nghĩa là "vẫn như trước", còn −1 nghĩa là "ngược lại". Trong một hàng có hai hướng, 2 nghĩa là cả hai vẫn như trước, 0 nghĩa là chúng bù trừ nhau, và −1 nghĩa là tính chung lại chúng đã ngược đi một nửa.

## Cái bảng không nói về ammonia {#sec:chr-not-ammonia}

Hãy nhìn lại ba hàng. Trong chín con số, số nào có liên quan đến nitơ? Không số nào. Ta chỉ dùng sáu phép, ngoài ra không dùng gì. Cũng cái bảng ấy đúng cho mọi vật có đúng sáu phép đó: cho chloroform, cho phosphorus trichloride, cho một cái ghế ba chân bằng nhau. Và nó đúng cho bất cứ thứ gì bạn đặt vào hình dạng ấy: một lực đẩy, một âm thanh, một nhịp rung của các chân ghế, một orbital. Một âm thanh trong căn phòng có ba góc như nhau phải nhận một trong ba hàng, hoặc là hỗn hợp của chúng.

::: misconception mis:chr-own-table (Mỗi phân tử có bảng riêng)
**Ý nghĩ ấy:** "Đây là bảng của ammonia. Bây giờ tôi cần bảng của chloroform."

**Sự thật:** Một cái bảng thuộc về một *nhóm* các phép. Mọi phân tử trong ô $\mathrm{C_{3v}}$ dùng chung một bảng (@sec:chr-not-ammonia). Có hàng nghìn phân tử mà chỉ có vài chục ô, và vì thế các bảng nằm gọn trong vài trang ở cuối sách.

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Nó dễ mắc, vì chương sách nào cũng đặt bảng của mình cạnh một phân tử.
:::

::: figure fig:chr-error-own {fig=f7-06-error-table-is-about-the-molecule width=1}
Ba vật và một cái bảng. Cái chung của chúng là sáu phép.
:::

::: figure fig:chr-give {fig=f7-06-check-give-the-number width=0.85}
Cho phần tự kiểm tra: một hình mẫu gồm các dấu cộng và trừ trên một tam giác, và một cái gương.
:::

::: check chk:chr-ways
1. Trong @fig:chr-give, phép gương tác động lên hình mẫu. Nó cho số nào: 1, −1, hay không phải số nào trong hai số ấy?
2. Phép quay 120° tác động lên cũng hình mẫu ấy. Nó cho số nào? Đây là hàng nào trong ba hàng?
3. Một bánh xe dựng đứng, trục của nó dọc theo $x$, trước một tấm gương thẳng đứng chứa trục $x$. Ảnh của nó quay cùng chiều hay ngược chiều?
4. Có người nói: "Hàng 2; −1; 0 cho biết phép gương phá huỷ cặp mũi tên, vì con số bằng không." Số không ấy có nghĩa gì?
:::
