---
title: Thứ tự cho các hộp
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/01-an-order-for-the-boxes.md
source_hash: 539477d3
translator: agent:vi-2026-12
reviewed_by: ""
---

Buổi sáng bạn mặc đồ. Đi tất trước rồi mới đi giày, còn áo thì mặc trước hay sau hai thứ ấy đều được. Chẳng ai dặn bạn thứ tự này. Nó có sẵn trong chuyện cái gì cần cái gì.

Sơ đồ dòng cũng vậy. Hộp nào cũng cần biết các dòng vào của mình. Biết các dòng vào thì tính được hộp, và thế là biết các dòng ra. Các dòng ra ấy lại là dòng vào của những hộp khác. Vậy tính được cái gì trước tiên?

::: figure fig:wfs-look-here-first {fig=t1-11-look-here-first width=1}
Hãy nhìn vào đây trước. Một vòng, và một cái kéo trên một mũi tên. Sau chỗ cắt, vòng trở thành một hàng.
:::

Với một hàng hộp, bạn bắt đầu từ đầu bên trái. Vòng thì không có đầu bên trái, nên bạn phải tự tạo ra một đầu (@fig:wfs-look-here-first). Nhưng đừng vội lấy kéo ra. Trong phần lớn các nhà máy, chỉ vài hộp nằm trong vòng, còn các hộp khác giải được mà không cần đoán gì.

## Gạch những hộp đã giải {#sec:wfs-strike-out}

Chỉ cần hai quy tắc sau.

1. Tìm một hộp mà bạn đã biết mọi dòng vào. Ghi cho nó số thứ tự tiếp theo rồi gạch đi. Bây giờ đã biết các dòng ra của nó. Tìm tiếp.
2. Nếu không còn hộp nào như thế, hãy đứng ở một hộp bất kì chưa gạch và đi *ngược lại*, ngược chiều một mũi tên mà bạn chưa biết. Cứ đi cho đến khi gặp một hộp bạn đã qua. Thế là bạn đã tìm ra một vòng. Hãy khoanh các hộp của vòng, coi chúng là một hộp lớn, rồi quay lại quy tắc 1.

Sao lại đi ngược? Vì bạn hỏi từng hộp: "Bạn còn chờ gì?" Nó chỉ sang một hộp khác, và hộp ấy cũng đang chờ. Nếu không hộp nào bắt đầu được, thì chuỗi chờ đợi ấy phải quay về chính nó.

::: example ex:wfs-order (Một nhà máy giấy tái chế)
*Câu hỏi.* Một nhà máy làm giấy mới từ giấy cũ. Nhà máy có mười hộp, và sơ đồ của chúng tôi đơn giản hơn mọi nhà máy thật. Bạn tính hộp nào trước, và những hộp nào dính với nhau?

| Hộp | Việc của hộp | Cần thứ đến từ |
| ----------- | -------------------------------- | ------------------ |
| A cắt | cắt nhỏ giấy cũ | bên ngoài |
| B ngâm | khuấy giấy với nước | A và D |
| C sàng | bỏ ghim và nhựa | B |
| D cô đặc | ép bớt nước, đưa nước về B | C |
| E pha | thêm tinh bột | D |
| F trải | trải thành tờ mỏng còn ướt | E và H |
| G ép | ép tờ giấy | F |
| H bể | gom nước của F và G, đưa về F | F và G |
| I sấy | làm bay hơi phần nước còn lại | G |
| J cuộn | cuốn thành cuộn | I |

*Quy tắc 1.* A chỉ cần thứ đến từ bên ngoài. Nó mang số 1. Gạch đi. Bây giờ B có một dòng vào đã biết và một dòng chưa biết. Không hộp nào khác sẵn sàng.

*Quy tắc 2.* Đứng ở B. B chờ D. D chờ C. C chờ B, mà B thì ta đã qua. Vậy B, C và D là một vòng, *nhóm thứ nhất*. Thứ duy nhất nhóm này cần từ bên ngoài đến từ A, và ta đã biết. Nhóm mang số 2.

*Quy tắc 1.* Giải xong nhóm ấy thì E sẵn sàng, số 3. Rồi F chờ H.

*Quy tắc 2.* F chờ H, H chờ G, G chờ F. Vòng thứ hai là F, G và H, số 4.

*Quy tắc 1.* I mang số 5 và J mang số 6.

*Trả lời.* Mười hộp, sáu lượt. Bốn hộp giải được lần lượt mà không phải đoán. Chỉ có hai nhóm cần đến kéo, và không bao giờ phải cắt cả hai cùng một lúc.
:::

::: figure fig:wfs-order-of-ten-boxes {fig=t1-11-order-of-ten-boxes width=1}
Mười hộp của @ex:wfs-order, ghi số lượt của từng hộp. Mỗi vòng có một dải màu bao quanh.
:::

Hãy nhìn hai vòng trong @fig:wfs-order-of-ten-boxes. Phải giải vòng nào trước? Vòng bên trái, vì vòng bên phải nhận nguyên liệu từ nó. Làm ngược lại thì không được: chẳng có gì chảy từ vòng phải sang vòng trái.

Bây giờ có người muốn tiết kiệm nước. Anh đặt thêm một ống, từ bể H về hộp B. Ý ấy hay, và các nhà máy giấy thật cũng làm thế. Nhưng hãy xem thứ tự của bạn ra sao. Giờ thì B chờ H, H chờ G và F, F chờ E, E chờ D, còn D chờ C và B. Chỉ *một* ống mà bảy hộp dính vào nhau. Bạn sẽ còn gặp chuyện này nhiều: ống nào giúp tiết kiệm cũng buộc các phần của nhà máy chặt thêm vào nhau.

## Cắt ở đâu {#sec:wfs-where-to-cut}

::: definition def:wfs-tear-stream (Dòng cắt) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Dòng cắt** là một dòng của vòng mà tại đó ta tưởng tượng cắt vòng ra. Ta đoán trong dòng ấy có gì, và với số đoán ấy thì giải được lần lượt các hộp của vòng.
:::

Nhà máy không hề biết chỗ cắt của bạn. Bạn chỉ cắt trên giấy. Trong lúc bạn nghĩ, khí vẫn chảy.

Bạn cần cắt đủ để mở mọi vòng, và không nên cắt nhiều hơn. Mỗi chỗ cắt bắt bạn đoán cả một dòng, và số đoán nào cũng phải sửa dần cho tốt.

::: figure fig:wfs-two-loops-that-share {fig=t1-11-two-loops-that-share width=1}
Hai vòng có chung một mũi tên. Cắt ở mũi tên chung thì mở được cả hai. Cắt ở chỗ khác chỉ mở được một.
:::

Trong @fig:wfs-two-loops-that-share, hai vòng cùng đi qua một mũi tên. Cắt ở đó thì một nhát kéo là đủ. Làm sao tìm ra mũi tên như thế? Hãy viết mỗi vòng thành một danh sách các mũi tên, rồi tìm mũi tên có mặt trong cả hai danh sách.

Trong một vòng thì cắt mũi tên nào là tốt nhất? Vòng ammonia có bốn chỗ để chọn: các dòng 2, 3, 5 và 7.

::: figure fig:wfs-four-places-to-cut {fig=t1-11-four-places-to-cut width=1}
Bốn chỗ cắt trên cùng một vòng, và số con số phải đoán ở mỗi chỗ.
:::

Hãy đếm xem phải đoán bao nhiêu số (@fig:wfs-four-places-to-cut). Dòng 2 có nitơ, hydrogen và argon. Thế là ba số. Dòng 3 có thêm ammonia nên cần bốn số. Dòng 5 và dòng 7 mỗi dòng ba số. Trong nhà máy của ta, nitơ và hydrogen luôn đi cùng nhau theo tỉ lệ một trên ba, nên chỗ nào cũng bớt được một số: ba số đoán ở dòng 3, và hai số ở mỗi dòng còn lại.

Ta chọn dòng 7, dòng tuần hoàn. Nó chỉ có hai số, và nó nằm ngay trước chỗ khí mới đi vào. Vậy hộp đầu tiên sau chỗ cắt có một dòng vào mà ta biết chắc.

## Đếm cả nhà máy một lần {#sec:wfs-count}

Có nhất thiết phải đoán không? Về nguyên tắc, bạn có thể viết ra *tất cả* phương trình của nhà máy rồi giải cùng một lúc. Hãy đếm xem có đủ phương trình không.

::: figure fig:wfs-count-of-the-whole {fig=t1-11-count-of-the-whole width=1}
Phép đếm cho cả nhà máy ammonia. Bên trái là những con số chưa ai biết, bên phải là các phương trình của từng hộp.
:::

Đọc @fig:wfs-count-of-the-whole từ bên trái. Các dòng từ 2 đến 7 có 17 số chưa biết, và lượng phản ứng là số thứ 18. Bên phải, mỗi hộp cho một phép cân bằng ứng với mỗi chất đi qua nó. Thiết bị phản ứng còn có quy tắc riêng: mỗi lượt một phần năm phản ứng. Chỗ chia có thêm ba quy tắc: một phần bốn mươi lượng khí rời khỏi vòng, và thành phần ở hai nhánh như nhau, điều này tính là hai. Tổng cộng là 18 phương trình. Bằng đúng số ẩn, nên không có gì còn tự do, và cũng không có gì nói hai lần.

Giải mười tám phương trình cùng một lúc là việc của máy tính. Có những chương trình tính nhà máy làm đúng như thế, còn những chương trình khác thì đi vòng, như bạn sắp làm. Với một người cầm bút chì thì dễ chọn thôi: đoán hai số, hay giải mười tám phương trình?

::: figure fig:wfs-check-where-to-cut {fig=t1-11-check-where-to-cut width=1}
Câu hỏi tự kiểm tra. Năm hộp và hai vòng. Có mũi tên nào mà cắt ở đó thì mở được cả hai vòng không?
:::

::: check chk:wfs-order
1. Trả lời câu hỏi của @fig:wfs-check-where-to-cut.
2. Trong @ex:wfs-order, nước từ bể H chảy về hộp sàng C chứ không về F nữa. Bây giờ những hộp nào dính với nhau?
3. Một hộp của hàng có thêm một dòng vào là nước sạch, và bạn biết lượng nước ấy. Thứ tự có thay đổi không?
4. Có người nói: "Tôi cắt hết các mũi tên của vòng, thế là khỏi phải đi vòng." Kế hoạch này sai ở đâu?
:::
