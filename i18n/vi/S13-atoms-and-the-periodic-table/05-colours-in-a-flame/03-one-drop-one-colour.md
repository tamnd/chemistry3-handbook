---
title: Một lần rơi, một màu
source: content/S13-atoms-and-the-periodic-table/05-colours-in-a-flame/03-one-drop-one-colour.md
source_hash: 7adf6b90
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử natri có thể phát sáng ở 589 nm. Nó không thể phát sáng ở 580 nm hay 600 nm, và ngọn lửa có nóng hơn cũng không đổi được điều đó. Vì sao nó nghiêm ngặt đến thế?

## Quả bóng trên cầu thang {#sec:fla-a-ball-on-the-stairs}

Hãy so sánh hai quả bóng trong @fig:fla-ball-on-stairs. Mỗi quả có thể nằm ở đâu?

::: figure fig:fla-ball-on-stairs {fig=s13-05-ball-on-stairs width=1}
Trên dốc, bạn giữ được quả bóng ở độ cao bất kì. Trên cầu thang, nó nằm yên được ở ba độ cao, còn ở giữa thì không.
:::

Bây giờ hãy để hai quả bóng rơi. Trên dốc, quả bóng rơi được một quãng bất kì, và nó nhả ra một lượng năng lượng bất kì. Trên cầu thang chỉ có vài cách rơi, từ bậc này xuống bậc kia. Vậy chỉ có vài lượng năng lượng thoát ra được.

Ánh sáng của nguyên tử trông giống cầu thang. Chỉ có vài màu thoát ra. Vậy trong nguyên tử cũng phải có các bậc. Một electron trong nguyên tử chỉ có thể có một số năng lượng nhất định, và chúng tôi gọi đó là các *bậc* của nó. Sách hoá học gọi là *mức năng lượng*.

Hình ảnh này sai ở một điểm quan trọng. Bậc của nguyên tử là một *năng lượng*, chứ không phải một chỗ. Trong các hình vẽ của chúng tôi, vạch cao hơn nghĩa là nhiều năng lượng hơn. Nó không có nghĩa là electron ở cao hơn.

## Ánh sáng đi thành từng gói {#sec:fla-light-comes-in-packets}

Khi electron rơi, năng lượng biến thành gì? Thành ánh sáng, và lần nào cũng thành đúng một gói nguyên vẹn. @fig:fla-one-drop-one-colour vẽ electron của natri, electron làm ra màu vàng.

::: figure fig:fla-one-drop-one-colour {fig=s13-05-one-drop-one-colour width=1}
Hai bậc của một nguyên tử natri. Electron rơi, và gói ánh sáng có năng lượng bằng khoảng cách giữa hai bậc. Hình này sai về kích thước: con sóng của gói dài hơn nguyên tử hơn một nghìn lần.
:::

Một gói ánh sáng gọi là một *[photon]{.idx}*. Năng lượng của nó tuỳ theo màu và không tuỳ theo gì khác. Đèn sáng hơn thì gửi đi nhiều gói hơn, chứ không phải những gói to hơn.

Với một thứ nhỏ như vậy, chúng ta cần một đơn vị nhỏ. Một *[electronvolt]{.idx}*, 1 eV, là năng lượng mà một electron nhận từ một viên pin 1 vôn. Pin nhỏ trong đèn pin có 1,5 vôn, nên nó cho mỗi electron 1,5 eV.

Sóng ngắn có gói lớn, và sóng dài có gói nhỏ. Quy tắc là một phép chia.

::: law law:fla-packet (Năng lượng của một gói) {lean="none: một định luật rút ra từ thí nghiệm"}
Lấy số 1240 chia cho bước sóng tính bằng nanômét. Bạn được năng lượng của một gói tính bằng electronvolt:
$$ E = \frac{1240}{\lambda}. $$ {#eq:fla-packet}
Ở đây $E$ tính bằng eV và $\lambda$ tính bằng nm.
:::

Làm sao chúng ta biết? Ánh sáng có thể đánh bật electron ra khỏi kim loại. Robert Millikan chiếu ánh sáng từng màu một vào một miếng kim loại natri và đo năng lượng của các electron bay ra. Mỗi electron có năng lượng của một gói, bớt đi một lượng cố định: cái giá để rời kim loại. Sóng càng ngắn thì phần còn lại càng nhiều, và nó tăng đúng như quy tắc này nói [@millikan1917, pp. 221 to 228].

::: example ex:fla-sodium-packet (Một gói ánh sáng natri)
Vạch của natri ở 589 nm. Một gói có bao nhiêu năng lượng?
$$ E = \frac{1240}{589} = \qty{2.11}{}\ \mathrm{eV}. $$
Như thế nhiều hơn một chút so với phần mà một electron nhận từ một viên pin đèn pin. Vậy hai bậc trong @fig:fla-one-drop-one-colour cách nhau 2,11 eV.
:::

::: example ex:fla-two-colours (Đỏ và xanh lam)
Lithium có một vạch đỏ ở 671 nm, và thuỷ ngân có một vạch xanh lam ở 436 nm. Gói nào lớn hơn?

Với lithium, $E = 1240/671 = 1{,}85$ eV. Với thuỷ ngân, $E = 1240/436 = 2{,}84$ eV. Gói xanh lam lớn gấp rưỡi gói đỏ. Đèn đỏ vẫn có thể phát ra nhiều năng lượng trong một giây hơn đèn xanh lam. Khi đó nó gửi đi nhiều gói hơn.
:::

@fig:fla-packet-calculator vẽ quy tắc này cho mọi màu mà bạn thấy.

::: figure fig:fla-packet-calculator {fig=s13-05-packet-calculator width=1 interactive=packet-calculator}
Năng lượng của một gói ở mỗi bước sóng. Năm điểm là những vạch trong @sec:light-on-a-ruler. Hai điểm nào trong đó thuộc về thuỷ ngân? Trên trang web, bạn di chuyển được điểm.
:::

::: check chk:fla-larger-packet
Hydrogen có một vạch đỏ ở 656 nm và một vạch xanh lam lục ở 486 nm. Lần rơi nào lớn hơn? Trước hết hãy trả lời mà không dùng quy tắc, rồi tính cả hai.
:::

## Lên trước, xuống sau {#sec:fla-up-first-then-down}

Electron chỉ rơi được khi trước đó có gì nâng nó lên. Trong muối nguội không có gì làm việc ấy, nên muối trên đĩa màu trắng. @fig:fla-up-first-then-down cho thấy ngọn lửa nóng làm gì.

::: figure fig:fla-up-first-then-down {fig=s13-05-up-first-then-down width=1}
Một phân tử nhanh của khí nóng va vào một nguyên tử natri. Nó bay tiếp chậm hơn, và phần năng lượng nó mất nằm trong nguyên tử. Rồi electron rơi, và ánh sáng mang năng lượng đi.
:::

Trong ống thuỷ tinh có dòng điện thì không có lửa. Ở đó, các electron nhanh của dòng điện làm việc va đập. Cách đi lên thì khác, còn cách đi xuống thì như nhau, vì vậy màu cũng như nhau.

::: model mod:fla-steps (Các bậc của nguyên tử) {lean="none: một mô hình với các giả thiết, không phải mệnh đề để chứng minh"}
1. Electron trong nguyên tử chỉ có thể có một số năng lượng nhất định, gọi là các bậc. Mỗi nguyên tố có những bậc riêng.
2. Khi electron rơi từ một bậc xuống bậc thấp hơn và phát ra ánh sáng, nó phát ra một gói. Năng lượng của gói là hiệu của hai bậc.
3. Muốn đi lên, electron phải nhận đủ cả hiệu ấy, từ một cú va hoặc từ một gói ánh sáng.

Hình ảnh này sai về lần rơi: đó không phải là rơi trong không gian. Hình vẽ chỉ cho biết năng lượng trước và năng lượng sau.
:::

Trong một chất khí đông đúc, một cú va cũng có thể lấy năng lượng lại, và khi đó không có ánh sáng.

Các quy tắc này dành cho những nguyên tử riêng lẻ, như nguyên tử natri trong ngọn lửa hay nguyên tử neon trong ống. Các dải của $\ce{SrOH}$ trong ngọn lửa đỏ của strontium đến từ phân tử. Phân tử cũng có các bậc, nhưng nhiều và sát nhau đến mức các vạch của chúng nhoà vào nhau.

## Vạch không phải là bậc {#sec:fla-a-line-is-not-a-step}

Ở đây có một cái bẫy. Quang phổ có các vạch, và nguyên tử có các bậc. Người ta dễ nghĩ rằng mỗi vạch là một bậc. Hãy đếm trong @fig:fla-line-is-not-a-level.

::: figure fig:fla-line-is-not-a-level {fig=s13-05-line-is-not-a-level width=1}
Hai nguyên tử do người ta bịa ra, để các con số được dễ. Mỗi mũi tên là một lần rơi, và mỗi lần rơi tạo ra một vạch. Vì sao không có vạch nào ở 0?
:::

Nguyên tử bên trái có hai bậc, mà chỉ có một vạch. Nguyên tử bên phải có các bậc ở 0, 2 và 3 eV. Các vạch của nó ở 1, 2 và 3 eV, mà không có bậc nào ở 1 eV. Vậy một vạch cho bạn biết hai bậc *cách nhau* bao xa. Nó không cho biết hai bậc ấy ở đâu.

Với quả bóng cũng vậy. Khi nghe nó chạm đất, bạn phân biệt được rơi từ cao với rơi từ thấp. Bạn không biết được nó rơi từ tầng nào.

::: check chk:fla-colours-of-three-steps
Hãy tính bước sóng của ba vạch của nguyên tử bên phải. Bạn thấy được những vạch nào?
:::

Bây giờ hãy xếp tất cả những gì đã học trong chương vào một hàng. @fig:fla-three-views-yellow-flame vẽ ngọn lửa vàng ba lần.

::: figure fig:fla-three-views-yellow-flame {fig=s13-05-three-views-yellow-flame width=1}
Ngọn lửa vàng, như mắt bạn thấy, như những nguyên tử, và như những con số. Các nguyên tử được vẽ to quá mức. Hai vạch trong nguyên tử lớn là năng lượng chứ không phải là chỗ trong nguyên tử.
:::
