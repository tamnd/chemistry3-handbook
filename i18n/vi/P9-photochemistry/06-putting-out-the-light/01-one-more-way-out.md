---
title: Thêm một lối ra
source: content/P9-photochemistry/06-putting-out-the-light/01-one-more-way-out.md
source_hash: 9a0abd3b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử quinine kích thích làm gì khi không ai quấy rầy? Bạn đã đếm điều đó rồi (@ex:jab-quinine). Nó phát sáng với $k_\mathrm{f} = 2{,}83 \times 10^{7}\ \mathrm{s^{-1}}$, và nó mất năng lượng thành nhiệt với $k_\mathrm{nr} = 2{,}35 \times 10^{7}\ \mathrm{s^{-1}}$. Tổng là $5{,}18 \times 10^{7}\ \mathrm{s^{-1}}$. Vậy trung bình nó sống 19,3 ns, và cứ một trăm phân tử thì 55 phân tử cho ánh sáng [@velapoldi1980].

Bây giờ muối vào cốc. Chuyện gì xảy ra với hai con số này?

Không có gì cả. Đó là điều đầu tiên cần hiểu. Muối không làm ánh sáng chậm đi, và không làm lối nhiệt cũ nhanh lên. Muối mở *thêm một lối ra*.

::: figure fig:qch-three-views {fig=p9-06-three-views-quenching width=1}
Một khoảnh khắc trong ba góc nhìn. Trong cốc, cứ mỗi phân tử quinine thì có nhiều ion của muối. Một ion trong số đó gặp một phân tử kích thích. Trên tấm bản đồ có một lối xuống mới, bên cạnh những lối cũ. Hình vẽ minh hoạ.
:::

## Một cánh cửa biết đi {#sec:qch-a-door-that-walks}

Hãy nghĩ lại về căn phòng có các cánh cửa (@sec:jab-three-doors). Mọi người nhắm mắt đi quanh, và ai cũng ra bằng cánh cửa mình gặp đầu tiên. Một cánh cửa trên tường có bề rộng cố định. Cánh cửa mới thuộc loại khác. Nó đi quanh trong phòng, và nó không làm gì cho đến khi có người va phải.

Với một cánh cửa như thế trong phòng, cơ hội gặp nó thì nhỏ. Với hai cánh, cơ hội lớn gấp đôi. Vậy tốc độ của lối này phụ thuộc vào *mỗi lít có bao nhiêu đối tác*. Ta viết

$$ \text{tốc độ của lối mới} = k_\mathrm{q}[\mathrm{Q}] . $$ {#eq:qch-new-way}

Ở đây $[\mathrm{Q}]$ là nồng độ của đối tác, tính bằng mol/L. Đối tác được gọi là *chất dập tắt* (*quencher*), vì việc nó làm là sự dập tắt, tức là làm mất sự phát sáng, mà bạn đã biết từ @def:glw-quenching. Con số $k_\mathrm{q}$ là hằng số tốc độ của sự dập tắt, tính bằng L/(mol s). Nó cho biết đối tác này giỏi đến đâu với phân tử này. Nhân hai số với nhau thì lít và mol triệt tiêu. Còn lại là 1/s, như với mọi lối ra khác.

Với chloride và quinine, người ta đã đo $k_\mathrm{q}$ bằng những ánh chớp ngắn. Nó bằng $5{,}2 \times 10^{9}$ L/(mol s) [@gutow2005]. Trong cốc có nhúm muối, mỗi lít có 10 mmol chloride. Vậy lối mới có tốc độ

$$ (\qty{5.2}{} \times 10^{9}\ \mathrm{L/(mol\,s)})(\qty{0.010}{}\ \mathrm{mol/L}) = \qty{5.2}{} \times 10^{7}\ \mathrm{s^{-1}} . $$

Hãy nhìn con số này, và nhìn lại cái tổng ở trên. *Lối mới nhanh bằng hai lối cũ cộng lại.*

::: figure fig:qch-one-more-stream {fig=p9-06-one-more-stream width=1 interactive=one-more-stream}
Các lối ra của quinine kích thích, vẽ thành dòng chảy. Ở trên là khi không có muối, ở dưới là với 10 mmol/L chloride. Dòng màu xanh rộng như nhau trong cả hai hình. Nhưng ở dưới nó có nhiều bạn đồng hành hơn. Trên trang web, bạn thay đổi nồng độ và đối tác.
:::

::: example ex:qch-with-salt (Một trăm phân tử, có muối)
*Câu hỏi.* Một trăm phân tử quinine kích thích ở trong nước có 10 mmol/L chloride. Bao nhiêu phân tử phát sáng, bao nhiêu phân tử tự mất năng lượng, và bao nhiêu phân tử mất năng lượng cho một ion chloride? Chúng sống bao lâu?

*Đoán trước đã.* Dòng mới rộng bằng các dòng cũ cộng lại. Vậy nó phải lấy một nửa số phân tử, và thời gian phải giảm còn một nửa.

*Tính.* Tổng của cả ba là $(2{,}83 + 2{,}35 + 5{,}20) \times 10^{7} = 10{,}38 \times 10^{7}\ \mathrm{s^{-1}}$. Các phần là

$$ \frac{\qty{2.83}{}}{\qty{10.38}{}} = \qty{0.27}{}, \qquad \frac{\qty{2.35}{}}{\qty{10.38}{}} = \qty{0.23}{}, \qquad \frac{\qty{5.20}{}}{\qty{10.38}{}} = \qty{0.50}{}, $$

và thời gian sống là $1/(1{,}038 \times 10^{8}\ \mathrm{s^{-1}}) = 9{,}6$ ns.

*Nhìn lại.* Trước đây, trong một trăm phân tử có 55 phân tử cho ánh sáng. Bây giờ là 27, tức là một nửa. Không ai đụng đến $k_\mathrm{f}$. Ánh sáng đi ra nhanh như trước, nhưng nó có ít thời gian hơn.
:::

Vậy là ta đã có kẻ trộm. Không phân tử nào bị phá huỷ, và không phân tử nào bị giấu đi. Một nửa số phân tử đã gặp một ion chloride trước khi ánh sáng của chúng kịp rời đi.

## Đối tác làm gì {#sec:qch-what-partners-do}

Chuyện gì xảy ra vào lúc gặp nhau? Định luật tốc độ không hỏi. Nó chỉ đếm các cuộc gặp, ngoài ra không gì khác. Nhưng một nhà hoá học thì hỏi, và có nhiều hơn một câu trả lời.

::: figure fig:qch-what-partners-do {fig=p9-06-what-partners-do width=1}
Ba điều mà một đối tác có thể làm với một phân tử kích thích. Các ví dụ ở cột cuối lấy từ những nguồn được nêu trong bài.
:::

Đối tác có thể *lấy năng lượng*. Khi đó đối tác bị kích thích, và phân tử của ta trở về trạng thái cơ bản. Chương sau nói về chuyện này.

Đối tác có thể *dời một electron*. Một phân tử kích thích cho một electron dễ hơn trước, và cũng nhận một electron dễ hơn trước. Các amine thơm có vẻ dập tắt theo cách này: chúng cho một electron [@brandt2010]. Chương 8 nói về chuyện này.

Đối tác có thể *lật spin*. Người ta nghĩ rằng oxygen và iodide làm như vậy [@brandt2010]. Phân tử chuyển sang triplet của nó, và từ đó nó có một đường về dài và phần lớn là tối.

Còn chloride với quinine? Ta biết vụ trộm nhanh đến đâu. Về cách nó diễn ra, chúng tôi không tìm được bài báo nào mở ra đọc được, nên ở đây chúng tôi để ngỏ.

Sau tất cả những chuyện này, đối tác phần lớn lại tự do và đi tiếp. Nó có thể dập tắt một phân tử thứ hai, rồi thứ ba. Nhưng đây không phải là một định luật của tự nhiên. Có những đối tác phản ứng hẳn. Khi đó phân tử kích thích trở thành một chất mới, và bạn có một phản ứng quang hoá với một hiệu suất (@sec:qyd-four-yields). Với tốc độ của lối mới thì điều này không tạo ra khác biệt. Tốc độ ấy đếm ai đã ra bằng cánh cửa này, và nó không đi theo ai ra ngoài phố.

::: misconception mis:qch-used-up (Một chất dập tắt bị dùng hết khi nó dập tắt ánh sáng)
*Vì sao người ta nghĩ vậy.* Một miếng bọt biển hút nước đến một lúc nào đó thì đầy. Một kẻ trộm đang ôm đồ thì không còn tay nào rảnh.

*Sai ở đâu* (@sec:qch-what-partners-do). Một ion chloride không giữ năng lượng. Năng lượng đi vào nước thành nhiệt, và sau đó ion lại là một ion như trước.

*Một phép thử.* Nếu mỗi ion chỉ làm được việc này một lần, sự phát sáng sẽ trở lại trong khi đèn vẫn bật. Sau bao lâu? Cho đèn kích thích 1 µmol quinine trong mỗi lít và mỗi giây. Một nửa bị dập tắt, tức là 0,5 µmol. Với nhịp ấy, 10 mmol chloride sẽ hết sau 20 000 giây, nghĩa là năm tiếng rưỡi, và cốc sẽ sáng như cốc kia. Vậy hãy theo dõi cốc trong một ngày. Câu ở trên đưa ra một dự đoán, và dự đoán ấy có thể đem thử.
:::

Chúng tôi phải nói rõ rằng đây là một phép thử trong đầu. Chúng tôi không tìm thấy báo cáo nào của một người đã theo dõi một cốc như thế trong một ngày. Điều có trong sách vở là công trình của Stokes, người đã tìm lại được quinine.

::: check chk:qch-new-share
@fig:qch-check-new-share cho thấy một phân tử kích thích có một đối tác. Các dòng được vẽ đúng tỉ lệ. Khi không có đối tác, thời gian sống là 6 ns.

1. Phần nào cho ánh sáng, khi có đối tác và khi không có?
2. Thời gian sống khi có đối tác là bao nhiêu?
3. Có người cho vào lượng đối tác nhiều gấp đôi. Bây giờ phần nào cho ánh sáng?
4. $k_\mathrm{f}$ có thay đổi trong trường hợp nào ở đây không?
:::

::: figure fig:qch-check-new-share {fig=p9-06-check-new-share width=0.9}
Cho @chk:qch-new-share. Ánh sáng có 2 đơn vị, nhiệt có 1 đơn vị, và đối tác có 3 đơn vị.
:::
