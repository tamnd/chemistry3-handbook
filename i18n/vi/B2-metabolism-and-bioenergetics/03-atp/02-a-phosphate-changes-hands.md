---
title: Một nhóm phosphate đổi chủ
source: content/B2-metabolism-and-bioenergetics/03-atp/02-a-phosphate-changes-hands.md
source_hash: ab87fddc
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đưa cho nước thì phí {#sec:adp-water-wastes}

Ta vừa giải thích @eq:adp-hydrolysis khá kĩ. Câu sau đây có thể làm bạn bực: chính phản ứng ấy, ATP với nước, là thứ mà tế bào gần như luôn tránh.

Hãy nghĩ xem nó làm gì. ATP và nước thành ADP, phosphate và H⁺, và 30 hay 50 kJ/mol mất đi. Đi đâu? Thành nhiệt. Nước ấm lên một chút, và mọi thứ trong đó cùng ấm lên như nhau. Không phân tử đường nào nhờ đó mà nhận được phosphate, và không protein nào đổi hình. Muốn quay cối xay thì đổ cả ao nước ra đồng cỏ chẳng ích gì.

Tế bào làm khác. Một enzyme giữ ATP ở một bên và bạn ghép ở bên kia. Nhóm phosphate cuối rời chỗ này và đến chỗ kia. Không lúc nào nó tự do trong nước ở giữa (@fig:adp-not-to-water). Bạn đã thấy điều này ở @sec:cou-handed-over, trong bước đầu tiên của đường. Đó là quy tắc, không phải ngoại lệ.

::: figure fig:adp-not-to-water {fig=b2-03-not-to-water width=1}
Hai lối đi cho nhóm phosphate cuối của ATP. Ở trên: nó sang nước, và cú rơi thành nhiệt. Ở dưới: nó sang bạn ghép, và một phần của cú rơi được giữ lại trong phân tử mới.
:::

::: definition def:adp-phosphoryl-transfer (Sự chuyển nhóm phosphoryl) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
Nhóm $\ce{PO3}$ ở cuối một phosphate là *nhóm phosphoryl*. Trong **sự chuyển nhóm phosphoryl**, nhóm này đi từ nguyên tử oxygen của một phân tử sang một nguyên tử của phân tử khác, mà không có lúc nào tự do ở giữa. Nguyên tử nhận phần nhiều là oxygen, và cũng có thể là nitơ.
:::

Với glucose, cả bước là

$$ \text{glucose} + \text{ATP} \to \text{glucose 6-phosphate} + \text{ADP}, \qquad \Delta G^{\circ\prime} = \qty{-16.7}{kJ/mol}. $$ {#eq:adp-glucose}

Bạn có thể tính con số này từ hai con số khác. ATP với nước có −30,5 kJ/mol. Glucose 6-phosphate với nước có −13,8 kJ/mol, nên làm ra nó từ glucose và phosphate thì có +13,8 [@bettendorff2026]. Tổng là −16,7. *Nhưng tế bào không làm phản ứng nào trong hai phản ứng ấy!* Ở đây không có nước nào tách ATP, và không có phosphate tự do nào gặp glucose. Hai dòng ấy là việc sổ sách. Hàm trạng thái không hỏi con đường, nên bạn được phép tính theo một con đường không ai đi (@sec:hea-adding-equations).

Vậy trong số 30,5, phân tử mới giữ 13,8, và 16,7 được trả để bước ấy chắc chắn chạy theo chiều thuận.

## Đi theo các mũi tên {#sec:adp-arrows}

Nhóm ấy sang bên kia bằng cách nào? Bạn ghép mang đến một nguyên tử oxygen có cặp electron tự do, với glucose thì đó là oxygen ở carbon số 6. Oxygen này đến với phosphorus cuối của ATP từ một phía. Ở phía đối diện là oxygen nối phosphorus với ADP. Liên kết mới lớn dần trong khi liên kết cũ dài ra (@fig:adp-in-line). Ba thứ nằm trên một đường thẳng: oxygen đang đến, phosphorus, và oxygen đang đi. Người ta gọi như thế là *thẳng hàng*.

::: figure fig:adp-in-line {fig=b2-03-in-line-transfer width=1}
Một lần chuyển nhóm phosphoryl. Một mũi tên cong bắt đầu ở cặp electron tự do của oxygen đang đến và kết thúc ở phosphorus. Mũi tên thứ hai bắt đầu ở liên kết với ADP và kết thúc ở oxygen đang đi. Ở giữa, phosphorus có năm láng giềng. Một ion magnesium giữ chuỗi. Base B nhận H⁺, còn cặp electron của liên kết O−H ở lại với oxygen. Ở hình giữa, các điện tích được bỏ đi.
:::

Bạn đã biết điệu nhảy này từ O1. Khi một nhóm đẩy một nhóm khác khỏi nguyên tử carbon, nó cũng đến từ phía sau (@sec:sub-from-behind). Chỉ khác một điều. Carbon có năm láng giềng thì chỉ là đỉnh của một ngọn đồi. Phosphorus lớn hơn, và chịu được năm láng giềng dễ hơn.

Trên sân khấu có ba người giúp:

- **Magnesium.** Hai nguyên tử oxygen của nhóm phosphate cuối chĩa dấu trừ về phía bạn ghép, mà oxygen của bạn ghép có cặp electron tự do, cũng mang tính âm. Chúng đẩy nhau. Hai dấu cộng của ion kim loại lấy đi một phần lực đẩy ấy. Ion này còn làm cho ADP dễ rời đi hơn, vì nó giữ phần điện tích mà ADP mang theo.
- **Một base** của enzyme nhận H⁺ của bạn ghép trong lúc oxygen của bạn ghép đến gần.
- **Cái túi** đưa tất cả vào đúng chỗ, và giữ nước ở ngoài.

Người giúp thứ ba đáng được nhìn kĩ hơn.

## Cái túi khép lại {#sec:adp-pocket}

Mỗi lít nước có 55 mol phân tử, và phân tử nào cũng có một oxygen với hai cặp electron tự do. Glucose trong hồng cầu thì có 5 mmol/L. Nếu enzyme chỉ là một chỗ ấm áp cho ATP, thì gần như lần nào nước cũng đến trước. *Enzyme chọn bằng cách nào?*

Hexokinase, enzyme dành cho glucose, có hai nửa với một khe ở giữa. Khi chưa có đường, khe để ngỏ và các bộ phận của nó không đứng đúng chỗ. Khi glucose gắn vào, hai nửa khép lại trên nó, và nước bị đẩy ra khỏi chỗ phản ứng [@bettendorff2026]. Chỉ lúc ấy nhóm phosphate mới chuyển (@fig:adp-pocket).

::: figure fig:adp-pocket {fig=b2-03-pocket-shuts-out-water width=1}
Một enzyme khép lại trên bạn ghép. Bên trái: khe để ngỏ, nước ra vào, và các bộ phận chưa khớp. Bên phải: bạn ghép đã đến, khe khép lại, và nước ở bên ngoài. Hình vẽ.
:::

Vậy enzyme làm hai việc. Nó hạ thấp ngọn đồi trên một con đường, con đường sang bạn ghép. Và nó cẩn thận để không hạ ngọn đồi trên con đường kia. Việc thứ hai quan trọng không kém việc thứ nhất. Một enzyme mở cả hai con đường thì chỉ là một cái bếp nhỏ.

## Khi nhóm phosphate lại rời đi {#sec:adp-off-again}

Trong nhiều phản ứng, sản phẩm không còn mang phosphate. Glutamine là ví dụ trong @ex:fre-partner: nó được làm ra từ glutamate và ammonium, ATP bị dùng, và cuối cùng có một P$_\mathrm{i}$ tự do. Trên giấy, trông như thể nước đã tách ATP và năng lượng bay sang bên kia.

Nó không bay. Nhóm phosphate trước hết sang glutamate. Bây giờ đầu này của phân tử có một nhóm dễ rời đi, và ammonia đẩy nhóm ấy ra. Vậy phosphate tự do đến từ *bạn ghép* chứ không phải từ ATP. Suốt cả chặng đường, năng lượng đi bên trong một phân tử mà hai bước có chung.

Các nhà nghiên cứu đã hỏi 15 người dạy hoá học, sinh học hoặc hoá sinh ở đại học xem ATP hoạt động thế nào. Họ thấy có hai kiểu trả lời. Theo kiểu thứ nhất, ATP toả năng lượng khi phản ứng với nước. Theo kiểu thứ hai, một nhóm phosphate sang bạn ghép, và hai phản ứng có chung một phân tử [@franovic2023]. Kiểu thứ nhất không nói dối về các con số. Nhưng chỗ đáng lẽ phải có chữ "bằng cách nào" thì nó để trống. Cũng các tác giả ấy viết rằng nhiệt của một mình phản ứng với nước chỉ làm nhiệt độ tăng lên.

Khi đọc thấy "chạy nhờ sự thuỷ phân ATP", hãy hỏi lại câu ấy: *trong lúc đó nhóm phosphate ở đâu?*

::: check chk:adp-arrows
@fig:adp-check-arrows cho thấy bốn hình vẽ của một lần chuyển nhóm phosphoryl.

1. Hình nào đúng?
2. Mỗi hình còn lại sai ở đâu? Mỗi hình một câu.
:::

::: figure fig:adp-check-arrows {fig=b2-03-check-the-arrows width=1}
Cho @chk:adp-arrows. Bốn hình vẽ của cùng một bước. ADP là nhóm ở đầu bên phải, và $\ce{RO-H}$ là bạn ghép.
:::
