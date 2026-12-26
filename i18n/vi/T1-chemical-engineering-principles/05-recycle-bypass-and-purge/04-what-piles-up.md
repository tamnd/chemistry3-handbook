---
title: Thứ gì tích lại
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/04-what-piles-up.md
source_hash: c526028b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phần trăm của khí mới là argon. Trong không khí có một ít argon, và nó đi theo khi người ta lấy nitơ cho nhà máy từ không khí. Lấy 100 mol nitơ từ không khí thì kèm theo hơn 1 mol argon một chút [@nasaearthfacts2026]. Với 24,75 mol nitơ trong nguyên liệu của ta thì thành 0,3 mol. Con số 1 phần trăm của chúng tôi là số tròn, và nhiều hơn phần mà riêng không khí mang vào. Trong nhà máy thật, methane tích lại cùng với argon, và trong các phép tính của ta thì argon đóng vai của cả hai. Nó không tham gia phản ứng, cũng không làm tắc ống nào. (Trong phòng kín thì lại là chuyện khác: ở đó argon có thể chiếm chỗ của không khí mà người ta thở.) Vậy tại sao ở mục trước, chỉ vì 1 mol argon mà ta để 10 mol khí, phần lớn vẫn còn tốt, rời khỏi vòng?

Hãy thử đóng lối ra ấy lại một lúc xem sao.

## Vị khách không bao giờ về {#sec:rec-visitor}

::: example ex:rec-no-purge (Sau một ngày)
*Câu hỏi.* Vòng tuần hoàn của @ex:rec-loop chạy mà không có dòng 6. Chỉ ammonia được đi ra. Khí đi hết một vòng trong một phút, và trong một phút ấy có 100 mol khí mới đi vào. Trong khí trước thiết bị phản ứng có bao nhiêu argon sau một giờ, và sau một ngày?

*Đường bao* quanh cả nhà máy. *Tích lại = vào trừ ra,* tính cho argon. Vào: mỗi phút 1 mol. Ra: không có gì. Vậy mỗi phút tích lại 1 mol, hôm nay cũng thế và ngày mai cũng thế.

*Sau một giờ,* trong dòng trước thiết bị phản ứng có 60 mol argon. Muốn dùng 99 mol chất phản ứng với 20 phần trăm mỗi lượt thì phải có 495 mol đi vào. Vậy argon chiếm $60/555 = 11$ phần trăm.

*Sau một ngày,* bên cạnh 495 mol chất phản ứng có 1440 mol argon: 74 phần trăm.

*Nhìn lại.* Nó không dừng ở đó. Dòng trước thiết bị phản ứng đã lớn gấp bốn, mà gần như toàn là thứ khí chẳng làm gì. Nhà máy thật thì đã phải ngừng từ lâu.
:::

::: figure fig:rec-argon-climbs {fig=t1-05-argon-climbs width=1}
Argon trong khí trước thiết bị phản ứng, khi ngoài ammonia không gì được đi ra. Đường này thẳng, và không có điểm dừng.
:::

Ở phần *Dự đoán* bạn đã viết gì? Nếu bạn viết "một phần trăm" thì bạn nghĩ đến khí mới. Nếu bạn viết "mười phần trăm" thì bạn đã cảm thấy có thứ gì đó gom lại, rồi đến một mức nào đó sẽ thôi. Nhưng nó thôi ở đâu được? Argon đã nằm bên trong không ngăn được argon mới đi vào. Chẳng có gì đẩy ngược lại, nên đường trong @fig:rec-argon-climbs là đường thẳng.

::: figure fig:rec-argon-in-the-dots {fig=t1-05-argon-in-the-dots width=1}
Khí trước thiết bị phản ứng lúc đầu, sau một giờ và sau một ngày. Số phân tử nitơ và hydrogen vẫn như trước. Số nguyên tử argon thì tăng lên.
:::

@fig:rec-argon-in-the-dots cho thấy cùng điều ấy bằng các hạt. Trong phép tính của ta, hình nào cũng có số chất phản ứng như nhau. Thực tế còn tệ hơn: khi argon chen vào giữa, chúng ít gặp nhau hơn, và độ chuyển hoá một lượt giảm xuống.

## Mọi thứ không có lối ra {#sec:rec-no-way-out}

::: figure fig:rec-what-collects {fig=t1-05-what-collects width=1}
Các vòng tuần hoàn và vị khách của chúng. Ở mỗi hàng đều có một thứ đi vào mà cả phản ứng lẫn sản phẩm đều không mang ra.
:::

Argon có rất nhiều họ hàng (@fig:rec-what-collects). Muốn tìm ra chúng, với mỗi chất đi vào cùng nguyên liệu, hãy hỏi ba câu. Nó có phản ứng không? Nó có đi ra cùng sản phẩm không? Nó có lối ra nào khác không? Ba lần "không" thì nó tích lại. Đi vào ít hay nhiều không quan trọng. Dòng nhỏ thì chỉ lâu hơn mà thôi.

Câu hỏi thứ ba đã cứu nhiều nhà máy, và cũng cho thấy vì sao nhiều sản phẩm bị hỏng. Khi vòng không có lối ra, vị khách tìm đến lối tốt thứ nhì: nó lẻn vào sản phẩm.

::: figure fig:rec-history-closed-loop-mill {fig=t1-05-history-closed-loop-mill width=1}
Một nhà máy không thải ra chút nước nào, và phần xử lí mà về sau họ lắp thêm vào vòng. Các con số là lượng chất hoà tan trong nước của nhà máy.
:::

Ở Zülpich, nước Đức, có một nhà máy làm giấy dày để đóng hộp từ giấy cũ. Làm giấy phải qua rất nhiều nước, mà nhà máy này không thải đi chút nào. Họ chạy như thế gần hai mươi năm. Nước chỉ rời nhà máy dưới dạng hơi và theo giấy, và nước mới bù vào phần ấy. Vì thế hầu như mọi thứ tan ra từ giấy cũ đều ở lại trong vòng. Vi khuẩn sống nhờ chúng, và giấy để trong kho có khi bốc mùi [@alexandersson2003].

Nhà máy không mở vòng ra. Họ đặt *vào trong* vòng một cái hộp để lấy chất hoà tan đi: trong một cái bể, vi khuẩn ăn chất ấy. Người ở đó gọi nó là quả thận. Lượng chất trong nước giảm từ khoảng 35 000 xuống khoảng 8000 mg/L, tính theo lượng oxygen cần để đốt hết chúng, và mùi cũng hết [@alexandersson2003]. Hãy nhìn @fig:rec-history-closed-loop-mill. Bạn có thấy cái hộp mới chính là lối ra thứ ba không?

## Một lối ra nhỏ {#sec:rec-small-way-out}

::: definition def:rec-purge (Dòng xả) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Dòng xả** là dòng mà người ta cố ý lấy ra khỏi vòng tuần hoàn, để thứ đang tích lại trong vòng có lối đi ra.
:::

Bạn cho một dòng nhỏ rẽ ra, ở sau chỗ lấy sản phẩm. Nó có cùng thành phần với dòng tuần hoàn. Vì thế nó mang theo cả argon lẫn khí tốt, và đó là cái giá của nó.

::: figure fig:rec-purge-opens {fig=t1-05-purge-opens width=1}
Cùng một vòng, khi không có dòng xả và khi có một dòng xả lấy đi 1 phần trong 40 ở mỗi vòng. Đường thứ hai cong đi rồi nằm ngang ở 40 mol.
:::

Vì sao đường thứ hai trong @fig:rec-purge-opens lại cong? Lúc đầu có ít argon, nên argon đi ra cũng ít, và mỗi vòng lượng argon tăng gần 1 mol. Càng có nhiều thì càng ra nhiều. Đến cuối, 1 phần trong 40 của lượng argon đúng bằng 1 mol đi vào. Lúc ấy có 40 mol, và cứ giữ như thế. *Đây* mới là thứ đẩy ngược lại.

::: theorem thm:rec-inert (Thứ không phản ứng thì ra theo dòng xả)
Một vòng tuần hoàn ở trạng thái dừng và có dòng xả lớn hơn 0. Một chất đi vào cùng nguyên liệu, không phản ứng và không có trong sản phẩm. Khi đó toàn bộ chất ấy đi ra theo dòng xả, và
$$ \text{dòng xả} = \frac{\text{lượng chất ấy trong nguyên liệu}}{\text{phần của nó trong dòng xả}} . $$ {#eq:rec-inert}
Không có dòng xả thì vòng không có trạng thái dừng đối với chất này.
:::

::: lean thm:rec-inert
**Máy tính đã kiểm tra điều này.** Lean kiểm tra thương ở @eq:rec-inert. Nó cũng theo dõi một vòng tuần hoàn từ vòng này sang vòng khác. Nếu ở mỗi vòng, một phần cố định của lượng đang có ra đi, thì vòng có đúng một lượng dừng với mỗi phần khác không, và không có lượng dừng nào khi phần ấy bằng không. Không có dòng xả thì chất ấy tăng thêm cùng một lượng ở mỗi vòng và vượt qua mọi giới hạn. Việc chất ấy không có lối ra nào khác thì đưa vào làm giả thiết.
:::

Trong vòng của ta, đó là $1{,}00/0{,}10 = 10{,}0$ mol, bước đầu tiên trong chín bước. Trong nhà máy đường, đó là hàng "chất khác": 1 t đi vào, và nó chiếm một phần tư của mật rỉ, nên có 4 t mật rỉ. Cũng phép tính ấy dùng được cho argon, cho chất bẩn và cho muối.

Hãy để ý một điều. *Chất phản ứng* thì không cần dòng xả. Chúng có lối ra: chúng phản ứng. Mỗi lượt có một phần của chúng biến mất, và càng nhiều thì càng mất nhiều. Vì thế dòng của chúng tự dừng ở một mức, ngay cả trong một vòng khép kín. Chỉ thứ không phản ứng mới cần một cánh cửa.

## Muối trong chai {#sec:rec-salt-in-a-bottle}

Trong bếp thì khó thấy argon. Muối dễ hơn, vì cái cân nhận ra nó. Trong @lab:rec-salt-and-sand, bạn rửa cát nhiều lần bằng cùng một lượng nước.

::: example ex:rec-salt-loop (Mỗi vòng mười gam)
*Câu hỏi.* Một chai nước đi vòng. Mỗi vòng có 10 g muối đi vào. Sau đó một phần năm lượng nước muối bị đổ đi, và nước mới làm đầy chai trở lại. Sau mỗi vòng, trong chai có bao nhiêu muối, và nó dừng ở đâu?

*Vòng 1.* 10 g đi vào, và một phần năm đi ra: còn lại $10 \times 0{,}80 = 8{,}0$ g.

*Vòng 2.* $(8{,}0 + 10) \times 0{,}80 = 14{,}4$ g. *Vòng 3:* 19,5 g. *Vòng 4:* 23,6 g. *Vòng 5:* 26,9 g.

*Cuối cùng.* Nó dừng khi một phần năm lượng muối trong bình đúng bằng lượng đi vào. Một phần năm của 50 g là 10 g. Vậy trong bình có 50 g, và còn 40 g sau khi một phần năm đã đi.

*Kiểm tra bằng quy tắc cho các tổng dài mãi.* Tất cả các vòng cũ cộng lại cho $8{,}0 \times (1 + 0{,}8 + 0{,}8^2 + \dots) = 8{,}0/(1 - 0{,}8) = 40$ g.

*Cái cân chỉ bao nhiêu?* Chai đầy có thêm muối thì nặng hơn, nhưng không nặng thêm đúng bằng số muối, vì muối chiếm chỗ của một ít nước. Theo các bảng khối lượng riêng của nước muối [@pitzer1984], một gam muối làm chai đầy nặng thêm khoảng 0,7 g. Vậy sau các vòng 1 đến 5, chai đã nặng thêm khoảng 5,6; 10,1; 13,7; 16,5 và 18,8 g, và cuối cùng là 28 g.
:::

Hãy so bước đầu với bước thứ năm. Lượng muối tăng 8 g ở vòng 1 và 3 g ở vòng 5. Nếu trong sổ của một nhà máy bạn thấy các bước như thế, bạn biết có thứ gì đó đang tiến dần đến giới hạn của nó. Còn nếu các bước cứ bằng nhau, hãy đi tìm cánh cửa còn thiếu.

::: figure fig:rec-check-will-it-pile-up {fig=t1-05-check-will-it-pile-up width=1}
Câu hỏi tự kiểm tra. Ba vòng tuần hoàn và những thứ đi vào cùng nguyên liệu. Thứ gì tích lại không dứt, và thứ gì sẽ dừng ở một mức?
:::

::: check chk:rec-piles-up
1. Trả lời câu hỏi của @fig:rec-check-will-it-pile-up.
2. Một vòng có một khí trơ, 0,5 mol trong 100 mol nguyên liệu. Dòng xả lớn bao nhiêu nếu trong đó được phép có 5 phần trăm khí trơ?
3. Trong @ex:rec-salt-loop, nếu mỗi vòng đổ đi một nửa lượng nước thì muối dừng ở đâu?
4. Ở nhà máy Zülpich, chính giấy cũng mang đi một phần chất hoà tan. Tuy nhà máy không có dòng xả, vì sao lượng chất hoà tan rốt cuộc vẫn dừng ở một mức?
:::
