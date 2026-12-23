---
title: Bạn muốn nói chính xác điều gì?
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/02-what-exactly-do-you-mean.md
source_hash: 6f1d23c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Giấy của một cuốn sách dày bao nhiêu? B. G. ép xấp giấy giữa ngón cái và ngón trỏ. Giả sử một học sinh khác để các trang nằm lỏng rồi đặt thước bên cạnh. Giấy vẫn là giấy ấy, số tờ vẫn bằng nhau, nhưng giữa các tờ có không khí, và xấp giấy dày hơn (@fig:val-loose-and-pressed). Ai trong hai người có bề dày đúng?

::: figure fig:val-loose-and-pressed {fig=f3-01-loose-and-pressed width=0.8}
Mười hai tờ giấy, hai lần. Các tờ giấy như nhau, nhưng bề dày của xấp chia cho mười hai thì khác. Hình vẽ, không phải số đo.
:::

Cả hai có thể đều đúng. Mỗi người đã trả lời một câu hỏi, chỉ có điều đó không phải cùng một câu hỏi. Một câu nói về những tờ giấy có không khí ở giữa, câu kia nói về những tờ giấy bị ép. Mà "bị ép" cũng chưa đủ, vì ngón tay có thể ép nhẹ hay ép mạnh. Youden kể điều này là một trong hai lí do chính khiến các kết quả như thế khác nhau. Vì vậy những người buôn bán giấy đã thoả thuận một áp suất. Họ đặt cùng một tải lên mọi xấp giấy rồi mới đo [@youden1984, pages 27 to 29].

Vậy trước lần đọc đầu tiên, ta có việc phải làm với từ ngữ.

::: definition def:val-measurand (Đại lượng đo) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
**Đại lượng đo** là đại lượng mà bạn định đo. Một mô tả tốt về nó cho biết vật nào, tính chất nào, và trong những điều kiện nào.
:::

Đây là một từ mà người làm hoá học dùng luôn. "Vitamin C" không phải là một đại lượng đo. Nó là một chất, và bạn không đo được một chất, chỉ đo được một tính chất nào đó của nó. "Khối lượng vitamin C trong 100 mL nước cam này" mới là một đại lượng đo. Từ điển quốc tế có một ghi chú về đúng lỗi này [@jcgm2012, 2.3].

## Nước nào? {#sec:val-which-water}

Khối lượng riêng của nước là bao nhiêu? Nhiều người thuộc lòng câu trả lời: 1 g/mL. Để nấu ăn thì thế là đủ. Bây giờ hãy nhìn @fig:val-density-of-which-water. Từ 4 °C trở lên, cứ nóng thêm một độ thì khối lượng riêng của nước lại nhỏ đi một chút.

::: figure fig:val-density-of-which-water {fig=f3-01-density-of-which-water width=0.8}
Khối lượng riêng của nước tinh khiết ở áp suất không khí ngang mực nước biển. Trục bắt đầu ở 0,992 g/mL, và toàn bộ mức giảm chưa đến một phần trăm. Dữ liệu: [@nistfluid2026].
:::

Chưa đến một phần trăm thì nghe không nhiều. Có thật là không nhiều không?

::: example ex:val-water (Một khối lượng nước, ba thể tích)
Một bình định mức chứa \qty{100}{mL} khi đầy đến vạch trên cổ. Ta cân \qty{100.0}{g} nước vào bình. Ở 10, 20 và 30 °C, nước đứng cao đến đâu? @fig:val-same-water-in-a-neck vẽ ba cái cổ bình.

Thể tích bằng khối lượng chia cho khối lượng riêng. Ở 10 °C, thể tích là
$$ V = \frac{\qty{100.0}{g}}{\qty{0.99970}{g/mL}} = \qty{100.03}{mL}. $$
Cũng như vậy, ta tìm được \qty{100.18}{mL} ở 20 °C và \qty{100.44}{mL} ở 30 °C. Từ lần đầu đến lần cuối, thể tích tăng \qty{0.41}{mL}.

Cổ bình rộng \qty{1.0}{cm} có tiết diện $\pi \times (\qty{0.50}{cm})^2 = \qty{0.785}{cm^2}$, và \qty{0.41}{mL} là \qty{0.41}{cm^3}. Vậy mực nước dâng lên
$$ \frac{\qty{0.41}{cm^3}}{\qty{0.785}{cm^2}} = \qty{0.52}{cm}. $$
Ta đã bỏ qua việc thuỷ tinh cũng nở ra một chút.
:::

::: figure fig:val-same-water-in-a-neck {fig=f3-01-same-water-in-a-neck width=0.8}
Cổ của cái bình trong @ex:val-water, vẽ đúng tỉ lệ. Từ hình này sang hình kia không ai thêm gì vào. Chỉ có nhiệt độ thay đổi.
:::

Nửa xentimét thì nhìn là thấy ngay. Một người làm hoá học đổ nước lạnh từ vòi vào bình đến vạch rồi để nó ấm lên sẽ thấy trong bình thừa nước. Vì thế, bên cạnh thể tích ghi trên bình có in một nhiệt độ.

Và nhiệt độ chưa phải là tất cả. Đường cong ấy đúng cho nước tinh khiết không có không khí hoà tan. Muối làm khối lượng riêng của nước lớn lên. Ai hỏi đến chữ số thập phân thứ ba của khối lượng riêng thì phải nói rõ đó là nước nào.

## Cho đến khi một người lạ làm được {#sec:val-until-a-stranger}

Làm thế nào để một câu hỏi trở nên rõ ràng? Hãy tưởng tượng bạn gửi nó cho một người mà bạn sẽ không bao giờ gặp, và người ấy không hỏi lại được. @fig:val-question-ladder làm như thế với một câu hỏi về quả cam.

::: figure fig:val-question-ladder {fig=f3-01-question-ladder width=1}
Một câu hỏi trên đường trở thành một đại lượng đo. Dưới mỗi câu hỏi là điều mà một người lạ sẽ phải hỏi lại.
:::

"Bổ đến mức nào" không phải là một đại lượng, nên không ai đặt được đơn vị nào bên cạnh nó. "Một quả cam có bao nhiêu vitamin C" thì gọi tên một đại lượng, nhưng có rất nhiều quả cam, và quả nào cũng có vỏ, tép và nước. Câu thứ ba nói về một quả cam và một phần của nó. Thế nhưng quả cam to cho nhiều nước hơn, nên cũng nhiều vitamin C hơn, dù mỗi ngụm có thể chứa ít hơn. Câu cuối hỏi một khối lượng trong một thể tích cố định, và nêu cả thời điểm, vì vitamin C mất dần khi nước cam để ngoài không khí.

Ta có phải đi xa đến thế không? Điều đó tuỳ vào việc bạn hỏi để làm gì. Nếu bạn hỏi mỗi ngày một quả cam có đủ không, bạn có thể dừng ở bước thứ ba. Một phòng thí nghiệm so sánh hai cách bảo quản nước cam thì cần bước thứ tư, và có lẽ cả nhiệt độ của nơi bảo quản. Mỗi chi tiết đều tốn công, và mục đích của bạn cần bao nhiêu thì bạn thêm vào bấy nhiêu.

## Một giới hạn mà không dụng cụ nào xoá được {#sec:val-a-limit-of-words}

Nếu bạn cho vào quá ít thì sao? Giả sử một cái nhãn hứa "khối lượng riêng ở nhiệt độ phòng: 998,2 kg/m³". Và giả sử nhiệt độ phòng có thể là bất cứ giá trị nào từ 18 đến 25 °C, tức dải màu trong @fig:val-room-temperature.

::: figure fig:val-room-temperature {fig=f3-01-room-temperature width=0.8}
Một khoảng nhiệt độ cho một khoảng khối lượng riêng. Mọi giá trị trong dải đều là "khối lượng riêng của nước ở nhiệt độ phòng". Dữ liệu: [@nistfluid2026].
:::

Khi đó khối lượng riêng nằm đâu đó giữa 997,05 và 998,60 kg/m³. Dải này rộng 1,55 kg/m³. Bây giờ hãy mua máy đo khối lượng riêng tốt nhất thế giới, đọc được đến 0,01 kg/m³. Nó cho bạn 997,81 ở chỗ này và 998,40 ở chỗ khác, cả hai đều đúng, và câu hỏi trên nhãn vẫn chẳng được trả lời tốt hơn trước. Dải ấy không đến từ dụng cụ. Nó đến từ lời văn.

Từ điển quốc tế gọi đó là [độ không đảm bảo do định nghĩa]{.idx}. Đó là độ không đảm bảo nhỏ nhất mà một phép đo có thể có, chừng nào chưa ai viết mô tả cho rõ hơn [@jcgm2012, 2.27].

::: example ex:val-how-sharp (Cần biết nhiệt độ rõ đến đâu?)
Ta muốn biết khối lượng riêng của nước tinh khiết ở gần 20 °C, và chỉ cho phép một độ không đảm bảo \qty{0.05}{kg/m^3}. Ta phải biết nhiệt độ rõ đến đâu?

Từ 19 đến 21 °C, khối lượng riêng giảm từ 998,41 xuống \qty{998.00}{kg/m^3}. Như thế là \qty{0.41}{kg/m^3} cho hai độ, hay \qty{0.21}{kg/m^3} cho một độ. Vậy độ không đảm bảo \qty{0.05}{kg/m^3} cho phép nhiệt độ lệch
$$ \frac{\qty{0.05}{kg/m^3}}{\qty{0.21}{kg/m^3}} = \qty{0.24}{} $$
độ. Vậy ghi "ở 20 °C" chỉ đủ khi nhiệt kế và nước khớp nhau đến khoảng một phần tư độ. Trong @fig:val-how-sharp, bạn đọc được đúng điều ấy từ đường biểu diễn.
:::

::: figure fig:val-how-sharp {fig=f3-01-how-sharp width=0.8}
Đọc khối lượng riêng theo chiều ngược lại. Độ không đảm bảo \qty{0.05}{kg/m^3} trên trục đứng đi ngang đến đường biểu diễn, rồi xuống trục ngang thành một dải rộng 0,24 độ. Dữ liệu: [@nistfluid2026].
:::

Đây là cách dùng ngược lại của ý tưởng ấy. Trước hết hãy quyết định kết quả phải chắc đến đâu. Rồi bạn tính được mỗi điều kiện trong mô tả phải rõ đến mức nào, và những điều kiện nào có thể bỏ qua. Vẫn trong ví dụ này, áp suất không khí thay đổi theo thời tiết thì có quan trọng không? Hầu như không: áp suất đổi một phần hai mươi atmosphere thì khối lượng riêng của nước chỉ đổi khoảng \qty{0.002}{kg/m^3}.

Một mô tả tốt còn cần một điều nữa, và điều này dễ bị bỏ sót. Với một số đại lượng, cách đo là một phần của câu hỏi. "Khối lượng khô của loại đất này" là một trường hợp như thế. Nếu bạn sấy đất ở nhiệt độ cao hơn hoặc trong thời gian dài hơn, sẽ có nhiều thứ thoát ra khỏi đất hơn. Vì vậy người làm hoá học ghi nhiệt độ và thời gian sấy vào ngay tên của kết quả. Hai phòng thí nghiệm sấy theo hai cách khác nhau thì cả hai đều đúng, và họ đã đo hai thứ khác nhau.

::: check chk:what-do-you-mean
1. Cái nào sau đây là một đại lượng đo, và những cái còn lại thiếu gì: caffeine; thể tích của cái chai này; khối lượng caffeine trong cốc cà phê này; độ cứng của nước?
2. Một cái bể chứa 50,0 L nước ở 10 °C. Ở 30 °C, chỗ nước này có thể tích bao nhiêu? Hãy dùng các khối lượng riêng trong @fig:val-density-of-which-water.
3. Hai học sinh đo chiều cao của một người bạn và được 171,0 và 172,5 cm. Một người đo khi bạn ấy còn đi giày. Có phép đo nào trong hai phép đo ấy có sai số không?
4. Một cái nhãn ghi "khối lượng riêng ở (20,0 ± 0,1) °C". Với nước, mô tả này còn để lại một dải rộng bao nhiêu?
:::
