---
title: Không ai nhận ra
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/01-nobody-can-tell.md
source_hash: ab635b4f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy chơi trò ấy với cái chong chóng giấy mà trẻ con cắm trên que. Chong chóng có ba cánh bằng nhau, cánh nào cũng cong về cùng một phía. Ta nhìn từ phía trước.

## Thế nào thì tính là một phép {#sec:kal-move}

::: figure fig:kal-game {fig=f7-01-turn-it-while-i-look-away width=1}
Trò chơi với một chong chóng ba cánh. Trước khi quay, lúc nhắm mắt, và sau khi quay. Trên một cánh có cái dấu nhỏ mà chỉ người bạn kia thấy được.
:::

Bạn kia quay chong chóng một phần ba vòng, tức 120°. Cánh nào cũng đến chỗ của cánh kế tiếp. Bạn không thấy gì khác. Quay hai phần ba vòng, 240°, thì cũng vậy. Quay ba phần ba vòng thì mỗi cánh về lại đúng chỗ của mình, và thế là bằng không làm gì. Với mọi góc khác, bạn thấy ngay là đã có người động vào.

Nếu bạn kia quay 480°, tức là trọn một vòng rồi thêm một phần ba vòng, thì sao? Bạn chỉ thấy được lúc cuối. Lúc cuối giống hệt như khi quay 120°, còn đường đi thì không quan trọng. Vậy 120° và 480° là một phép, chứ không phải hai. Cũng thế, một phần ba vòng sang trái chính là hai phần ba vòng sang phải.

::: definition def:kal-move (Phép đối xứng của một vật) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một *phép* của một vật đưa mỗi điểm của vật đến một chỗ, sao cho

- mọi khoảng cách giữa các điểm vẫn như trước, và
- vật phủ kín chính nó: chỗ nào trước đây có một thứ thì bây giờ có một thứ cùng loại.

Hai phép là một nếu mọi điểm đều đến cùng một chỗ. Tên đầy đủ trong sách là **phép đối xứng**.
:::

Dòng thứ nhất cấm uốn, cấm kéo dãn và cấm bẻ gãy. Dòng thứ hai chính là trò chơi. Với một phân tử, "cùng loại" nghĩa là hydrogen đến chỗ cũ của hydrogen, và nitơ đến chỗ cũ của nitơ. Ta coi các nguyên tử đứng yên, ở điểm giữa của dao động. Khi chúng chuyển động thì sao, đó là câu hỏi cho những chương sau.

Theo định nghĩa này, "không làm gì" cũng là một phép. Mọi khoảng cách giữ nguyên, và vật phủ kín chính nó. Phép ấy có một chữ cái riêng, $E$. Bạn có thể nghĩ đây là trò của những người thích danh sách gọn gàng. Nhưng thiếu $E$ thì chỗ nào cũng đếm sai. Chong chóng có ba phép: $E$, một phần ba vòng, hai phần ba vòng. Số cánh cũng là ba, và đó không phải là tình cờ. Hãy nhìn cái cánh có dấu kín. Nó có thể dừng ở ba chỗ, và mỗi chỗ ứng với một phép.

::: figure fig:kal-nothing {fig=f7-01-do-nothing-counts width=1}
Bốn vật và các phép quay của chúng trên mặt bàn. Hàng nào cũng bắt đầu bằng "không làm gì", nên vật nào không có phép nào khác thì có số 1, chứ không phải số 0.
:::

::: example ex:kal-card (Tấm bìa trong khung)
Một tấm bìa vuông có một mặt xanh, và mặt xanh phải ngửa lên trên.

*Góc có dấu.* Hãy hình dung một chấm nhỏ ở một góc của tấm bìa. Chấm ấy có thể đến 4 góc của khung. Khi chấm đã có chỗ thì mọi góc khác cũng có chỗ. Vậy có 4 cách: không làm gì, 90°, 180° và 270°.

*Xanh cả hai mặt.* Chấm vẫn đến được 4 góc. Nhưng với mỗi góc, bây giờ bạn còn có thể lật tấm bìa. Vậy có $4 \times 2 = 8$ cách.
:::

::: figure fig:kal-card {fig=f7-01-card-in-its-frame width=1}
Bốn cách của tấm bìa có một mặt xanh, và bốn cách thêm vào khi cả hai mặt đều xanh. Cái chấm đi theo một góc.
:::

Bạn có viết 4 và 8 không? Nếu bạn viết 1 và 2 thì bạn đã đếm vẻ ngoài, vì lần nào tấm bìa trông cũng thế. Mấu chốt là ở đó: các cách thì khác nhau, còn vẻ ngoài thì không.

## Hai loại phép của một vật phẳng {#sec:kal-flat}

Bạn quay chong chóng thế nào cũng được, nhưng có một điều không bao giờ xảy ra: các cánh không bao giờ cong sang phía bên kia. Muốn thế, bạn cần ảnh của nó trong gương, tức là một chong chóng mà người ta gấp ngược lại. Ảnh trong gương cũng giữ nguyên mọi khoảng cách (@sec:vec-mirror). Vậy nó qua được dòng thứ nhất của @def:kal-move. Còn dòng thứ hai thì tuỳ từng vật.

::: figure fig:kal-propeller {fig=f7-01-propeller-has-no-mirror width=1}
Ba phép quay thì khớp, còn một phép gương thì không. Ảnh trong gương của chong chóng có các cánh cong sang phía bên kia, và quay kiểu nào trên bàn cũng không đặt nó trùng lên hình đầu.
:::

Chong chóng thì hỏng. Một ngôi sao đơn giản có ba nhánh bằng nhau thì qua được: đường chạy dọc theo một nhánh là một đường gương, và có ba đường như thế. Vậy trong mặt phẳng của mình, ngôi sao có sáu phép, còn chong chóng có ba.

Hãy nhìn lại hai vật ấy. Chong chóng có kém đối xứng hơn không? Nó có ít phép hơn, và ở đây chữ "kém" chỉ có thể mang nghĩa ấy. Nhưng chong chóng có ba phép dù bên trái không giống bên phải, nhìn theo hướng nào cũng vậy. Nếu bạn chỉ chịu thấy đối xứng ở nơi có gương, bạn bỏ sót nó ở đây.

Chữ in hoa là thứ rất tốt để luyện tập. Ta vẽ chữ như một hình phẳng, mọi nét dày như nhau. Chẳng hạn chữ E có hai phép: $E$, và phép gương qua đường giữa nằm ngang. (Ở đây, phép và chữ cái dùng chung một kí hiệu. Rủi thay là vậy.)

::: figure fig:kal-letters {fig=f7-01-check-count-the-letters width=0.8}
Cho phần tự kiểm tra: năm chữ cái coi như hình phẳng. Chữ O có bề cao lớn hơn bề rộng.
:::

::: check chk:nobody-can-tell
1. Mỗi chữ trong @fig:kal-letters, coi như hình phẳng, có mấy phép? Tính cả phép quay, phép gương và $E$.
2. Một người bạn nói: "Chữ F không có đối xứng nào cả, nên số của nó là 0." Câu ấy sai ở đâu?
3. Một chong chóng có năm cánh bằng nhau, đều cong về một phía. Trong mặt phẳng, nó có mấy phép? Còn ngôi sao có năm nhánh thẳng bằng nhau?
4. Bạn kia đã quay một bánh xe có tám nan hoa giống nhau đi 405°. Bạn có nhận ra không? Góc nào dưới 360° cũng là phép ấy?
:::

Bây giờ bạn đếm được các phép của một vật phẳng. Phân tử thì không phẳng, và một vật cầm trong tay có thể quay quanh nhiều đường thẳng. Vậy mục sau hỏi những đường thẳng ấy ở đâu.
