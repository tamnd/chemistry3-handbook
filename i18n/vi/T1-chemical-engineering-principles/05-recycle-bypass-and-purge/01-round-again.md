---
title: Đi thêm một vòng
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/01-round-again.md
source_hash: d6430756
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn tìm chùm chìa khoá. Năm ngăn kéo đã lục hết mà không thấy. Bạn làm gì? Bạn lục lại từ đầu. Nhìn thêm lần nữa chẳng tốn bao nhiêu, và thứ lần đầu không thấy thì lần sau có thể thấy.

Nhà máy cũng làm như thế với khí của mình. Phần chưa phản ứng vẫn còn tốt. Nó chỉ cần thêm một cơ hội.

::: figure fig:rec-look-here-first {fig=t1-05-look-here-first width=1}
Hãy nhìn vào đây trước. Một mũi tên ra khỏi hộp ở bên phải, uốn cong rồi trở về bên trái.
:::

Đặt ngón tay lên mũi tên ra khỏi hộp trong @fig:rec-look-here-first rồi lần theo. Nó kết thúc ở chỗ có thể bắt đầu lại. Vòng tuần hoàn chỉ có thế. Mọi điều khác trong chương này đều từ đó mà ra.

## Đặt tên cho đường quay về {#sec:rec-way-back}

::: definition def:rec-recycle (Dòng tuần hoàn) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Dòng tuần hoàn** là dòng đi ra khỏi một cái hộp rồi được dẫn về một điểm nằm trước hộp ấy. Các hộp và ống mà nó chạy qua họp thành một *vòng tuần hoàn*, gọi tắt là vòng.
:::

Trong tiếng Anh, từ này là *recycle*, và nó còn một nghĩa nữa mà bạn đã gặp ở các thùng rác ngoài phố: tái chế. Giấy đi từ nhà bạn đến nhà máy rồi lại thành giấy. Vòng ấy chạy khắp cả một thành phố, và Tập T3 sẽ đi theo nó. Còn ở đây, đường quay về là một đường ống nằm trong một nhà máy.

::: figure fig:rec-four-points-of-a-loop {fig=t1-05-four-points-of-a-loop width=1}
Bốn điểm của một vòng tuần hoàn: hai dòng trộn vào nhau, có chất phản ứng, sản phẩm được tách ra, và phần còn lại được chia làm hai dòng.
:::

Gần như vòng nào cũng có bốn điểm giống nhau (@fig:rec-four-points-of-a-loop):

1. *Trộn.* Khí mới gặp dòng tuần hoàn, và chỉ còn một dòng đi tiếp.
2. *Phản ứng.* Một phần của dòng ấy biến thành sản phẩm.
3. *Tách.* Sản phẩm được lấy ra. Phần chưa phản ứng đi tiếp.
4. *Chia.* Phần lớn quay về. Một ít rời khỏi nhà máy, và Mục 5.4 cho biết vì sao.

Các dòng giữ nguyên số của mình trong cả chương: 1 là khí mới, 2 đi vào thiết bị phản ứng, 3 đi ra khỏi đó, 4 là sản phẩm, 5 là phần còn lại, 6 rời khỏi nhà máy, và 7 là dòng tuần hoàn. Hãy tự tay chép lại hình này một lần, rồi khá lâu nữa bạn sẽ không cần hình nào khác.

Trong bốn điểm ấy có hai điểm trông giống nhau mà lại khác nhau. *Tách* là một cái hộp phải làm việc. Hai dòng đi ra khỏi nó khác hẳn nhau, một dòng có ammonia, một dòng không. *Chia* chỉ là một chỗ ống rẽ nhánh. Cả hai dòng phía sau đều có thành phần giống hệt dòng phía trước. Không có gì dễ lắp hơn, và cũng không có gì dễ lẫn hơn khi làm tính.

## Những vòng bạn đã biết {#sec:rec-loops-you-know}

::: figure fig:rec-everyday-loops {fig=t1-05-everyday-loops width=1}
Bốn vòng trong đời thường. Vòng nào có lối ra cho thứ gom lại trong đó?
:::

Hãy tìm bốn điểm ấy trong @fig:rec-everyday-loops. Ở đài phun nước, máy bơm cứ đưa mãi một lượng nước ấy lên cao. Nước mới chỉ vào để bù cho phần gió và nắng lấy đi. Chai của tiệm sữa quay về, được rửa sạch rồi lại rót đầy. Giấy vụn trở lại bể bột giấy. Còn nước trong bồn rửa bát thì gặp hết cái đĩa này đến cái đĩa khác.

Vòng nào có lối ra cho thứ gom lại? Tiệm sữa có: có người nhìn từng chai và nhặt riêng những chai bị nứt. Bồn rửa bát thì không, cho đến khi bạn rút nút bồn. Bạn biết nước ấy trông thế nào sau cái đĩa thứ mười rồi đấy.

::: figure fig:rec-loop-of-the-mill {fig=t1-05-loop-of-the-mill width=1}
Vòng tuần hoàn trong nhà máy đường của Chương 1, ghi số tấn cho 100 tấn mía. Si-rô văng ra khỏi thùng quay thì trở về nồi. Mật rỉ là lối ra nhỏ.
:::

Bạn còn gặp một vòng nữa rồi. Trong nhà máy đường ở @sec:pla-main-road, một thùng quay vắt khô các tinh thể. Si-rô văng ra vẫn còn nhiều đường, nên nó được đưa về nồi (@fig:rec-loop-of-the-mill). Tính ra số, cho 100 tấn mía: 13 t đường đến vòng này cùng với si-rô mới, và 6 t quay lại. Vậy 19 t ra khỏi nồi, trong đó 11 t nằm trong đường thô.

Bây giờ hãy đọc hàng "chất khác" trong cùng hình ấy. Si-rô mới mang theo một tấn. Bao nhiêu trong đó đi ra cùng đường thô? Không chút nào. Vậy nếu không có mật rỉ thì nó sẽ ở lại trong vòng mãi mãi. Mật rỉ mang ra một tấn ấy, và đáng tiếc là kéo theo cả 2 t đường. Hãy nhớ hình này. Toàn bộ Mục 5.4 nằm gọn trong một cái thùng quay.

::: figure fig:rec-check-name-the-points {fig=t1-05-check-name-the-points width=1}
Câu hỏi tự kiểm tra. Một vòng không ghi tên. Ở đâu trộn, ở đâu phản ứng, ở đâu tách và ở đâu chia?
:::

::: check chk:rec-round-again
1. Ghép mỗi chữ cái trong @fig:rec-check-name-the-points với một trong bốn từ ấy.
2. Một dòng 60 mol/h có 20 phần trăm argon được chia làm hai. Sang trái là 50 mol/h. Dòng sang phải có bao nhiêu phần trăm argon, và lớn bao nhiêu?
3. Một người bạn nói: "Đài phun nước không cần nước mới, vì nó là một vòng kín." Bạn trả lời thế nào?
4. Trong nhà máy đường, hãy vẽ đường nét chấm bao quanh cả nồi lẫn thùng quay. Nó cắt những dòng nào? Si-rô đi vòng có nằm trong số đó không?
:::
