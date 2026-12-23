---
title: Bốn mươi lượt với những mẩu giấy
source: content/P4-chemical-kinetics/04-one-step-or-many/06-forty-turns-with-counters.md
source_hash: ed7b6362
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã chơi trò này mười nghìn lần, và các khả năng cũng đã được tính ra. Chưa có người nào chơi nó cho cuốn sách này.

## Câu hỏi

Trong trò chơi có hai quy tắc. Theo quy tắc thứ nhất, một A và một B làm thành một cặp, và theo quy tắc thứ hai, một cặp biến thành một sản phẩm. Sản phẩm chỉ đến từ quy tắc thứ hai, và quy tắc này không biết gì về A và B. Sản phẩm sẽ theo định luật nào? Hãy viết ra một phỏng đoán: số sản phẩm mới trong mười lượt giữ nguyên, hay giảm như A, hay giảm nhanh hơn A?

::: lab lab:ste-counters (Hai quy tắc và bốn mươi lượt) {kind=activity kit=kitchen materials="coin 1 piece"}

Việc này mất khoảng 40 phút. Bạn cần giấy, một cây bút chì và một đồng xu. Bạn cũng cần một cách để rút một số từ 1 đến 20: hai mươi mảnh giấy nhỏ trong một cái bát, hoặc một chiếc điện thoại cho số ngẫu nhiên.

::: safety

- **Vật nhỏ:** trẻ nhỏ có thể bị hóc một đồng xu hoặc một mẩu giấy. Trong lúc bạn chơi, trong phòng không có trẻ dưới sáu tuổi. Hãy đếm các mẩu và cất đi sau khi chơi. Khi có người bị hóc hoặc đã nuốt một đồng xu, hãy gọi số cấp cứu.
- **Sau khi làm:** giấy bỏ vào chỗ giấy bỏ đi.

:::

**Cái hộp.** Hãy vẽ hai hàng, mỗi hàng 20 ô vuông, và đánh số các ô trong mỗi hàng từ 1 đến 20. Đặt một mẩu giấy lên mỗi ô của hàng thứ nhất: đó là các A. Đặt một mẩu lên mỗi ô của hàng thứ hai: đó là các B. Mỗi mẩu là một mảnh giấy nhỏ. Bên cạnh hai hàng, hãy chừa một chỗ cho các cặp và một chỗ cho các sản phẩm.

**Một lượt.**

1. *Quy tắc 1, cuộc gặp.* Rút một số cho hàng A, bỏ mảnh giấy số trở lại, rồi rút một số cho hàng B. Nếu có mẩu giấy trên *cả hai* ô thì lấy cả hai ra. Chúng thành một cặp. Nếu một trong hai ô trống thì không có gì xảy ra.
2. *Quy tắc 2, sự biến đổi.* Tung đồng xu một lần cho mỗi cặp trên bàn, kể cả cặp mới. Mặt ngửa: cặp ấy thành một sản phẩm. Mặt sấp: nó vẫn là một cặp.
3. Ghi lại có bao nhiêu A, bao nhiêu cặp và bao nhiêu sản phẩm.

**Phần việc của bạn.**

4. Chơi 40 lượt. Sau mỗi lượt, ghi ba con số vào một bảng có bốn cột.
5. Vẽ A, các cặp và các sản phẩm theo số lượt, như ở @fig:ste-counters-example.
6. Trong mười lượt đầu có bao nhiêu sản phẩm, và trong mười lượt cuối có bao nhiêu?
7. Tính 1/A lúc đầu và sau 10, 20, 30 và 40 lượt. Vẽ nó theo số lượt. Có phải một đường thẳng không?
8. Bây giờ hãy thay đổi quy tắc 2. Trong mỗi lượt, chỉ tung đồng xu hai lần, cho *một* cặp chứ không cho mọi cặp. Hai lần mặt ngửa: cặp ấy thành một sản phẩm. Mọi cặp khác phải đợi. Chơi lại. Bây giờ các cặp ra sao, và các sản phẩm ra sao?

:::

::: figure fig:ste-counters {fig=p4-04-lab-counters width=1}
Cái hộp sau vài lượt. Một ô trống khi mẩu giấy của nó đã vào một cặp. Hai quy tắc ghi ở bên cạnh.
:::

## So sánh

Hãy chơi trước đã. Đây là các con số của chúng tôi.

::: figure fig:ste-counters-example {fig=p4-04-lab-counts-example width=1}
Bên trái là một ván mà chương trình đã chơi, với vận may tự đặt ra. Bên phải là trung bình của mọi ván, tính từ các khả năng: A, các cặp và các sản phẩm. Đường đứt nét là định luật của hai hạt gặp nhau, $a = 1/(\tfrac{1}{20} + \tfrac{t}{400})$.
:::

- **Các cặp.** Chúng có ít, phần lớn thời gian là không có cặp nào hoặc có một. Trong gần như mọi ván, không bao giờ có quá ba cặp cùng lúc. Chúng nấp đi theo kiểu của một chất trung gian: được tạo ra nhiều lần, và mất đi ngay.
- **Các sản phẩm.** Trong mười lượt đầu, trung bình có 6,4 sản phẩm, và trong mười lượt cuối có 1,4. Số A giảm từ 20 xuống 13; 10; 8 và 6,5.
- **Định luật.** Trong một lượt, khả năng có một cuộc gặp là $\tfrac{a}{20} \times \tfrac{b}{20}$, và $a = b$. Vậy số A giảm $a^2/400$ mỗi lượt, và 1/A tăng 1/400 trong mỗi lượt: từ 0,050 lên 0,075; 0,100; 0,125 và 0,150. Trung bình của các ván theo sát điều này, và lúc cuối nó hơi thấp hơn: 6,5 A chứ không phải 6,7. Phần lớn sự chênh lệch này đến từ cái lượt. Một lượt là trọn một bước thời gian, và nó tính với số A lúc bắt đầu lượt, dù một phần A mất đi ngay trong lượt ấy. Phần còn lại là may rủi: những ván có nhiều A mất nhiều hơn số mà những ván có ít A tiết kiệm được, vì $a^2$ tăng nhanh hơn $a$. Các sản phẩm đi theo A với một chút chậm trễ. Chúng có định luật của quy tắc 1, dù chính quy tắc 2 tạo ra chúng.
- **Ván của chính bạn.** Nó sẽ nhảy lên nhảy xuống. Sau 40 lượt, số A có độ lệch chuẩn 1,3, nên còn lại 5 hay 8 thì chẳng có gì đặc biệt. Hai ván gộp lại tốt hơn một ván.
- **Quy tắc đã đổi.** Bây giờ quy tắc 2 chậm. Các cặp dồn lại, trung bình đến 5 cặp ở giữa ván. Sản phẩm đến đều 2,5 trong mỗi mười lượt, từ mười lượt đầu đến mười lượt cuối, như thể A không quan trọng. Trên giấy vẫn là hai quy tắc ấy, mà định luật đã khác.

**Trò chơi loại bỏ điều gì.** Rằng bạn đọc được định luật từ quy tắc tạo ra sản phẩm. Trong ván đầu, quy tắc 2 vẫn thế, một cặp và một đồng xu, còn sản phẩm thì theo hai hạt gặp nhau.

**Nó không cho biết được điều gì.** Trò chơi không có chiều nghịch, không có nhiệt độ, và 20 mẩu giấy không phải là một mol. Chương 6 tách riêng quy tắc chậm và quy tắc nhanh, và nói khi nào chất nấp bên trong luôn có ít.

::: note {for=teachers}
Bốn cặp học sinh có thể gộp các bảng của mình. Khi đó trung bình đủ trơn để thấy đường thẳng của 1/A. Hãy cho một nhóm chơi quy tắc đã đổi mà không nói với các nhóm khác, rồi nhờ cả lớp tìm ra từ các bảng xem đó là nhóm nào.
:::
