---
title: Khi chúng phải chạm vào nhau
source: content/P9-photochemistry/07-energy-that-jumps/06-when-they-must-touch.md
source_hash: 0d5366e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Không phải phân tử nào cũng đu đưa được. Một triplet nằm trên một singlet có spin không hợp cho một photon, và moment lưỡng cực chuyển mức của nó gần bằng 0. Vậy nó không có ăng-ten. Nó có phải giữ mãi năng lượng của mình không?

Không. Nó biết một cách khác, và với cách này hai phân tử phải đến gần nhau đến mức các đám mây của chúng lấn vào nhau.

## Các electron đổi chỗ {#sec:rul-exchange}

::: figure fig:rul-electrons {fig=p9-07-electrons-change-places width=1}
Một sự trao đổi. Bên cho trao electron ở trên cho bên nhận, và nhận lại một electron từ bên dưới. Cả hai phân tử có điện tích như trước, nhưng năng lượng đã sang phía bên kia. Hình vẽ phác orbital đầy cao nhất và orbital trống thấp nhất của mỗi bên.
:::

Hãy đi theo hai mũi tên. Electron ở trên của bên cho sang chỗ trên của bên nhận. Electron ở dưới của bên nhận lấp vào lỗ trống ở bên cho. Hai electron đã di chuyển, và không có điện tích nào dư ra. Sau đó bên nhận bị kích thích.

D. L. Dexter mô tả cách này năm 1953 [@dexter1953]. Một electron chỉ sang được ở nơi hai đám mây xen phủ. Một đám mây thưa đi theo cùng một *hệ số* với mỗi bước ra ngoài. Vậy tốc độ cũng giảm theo cùng một hệ số với mỗi bước.

::: definition def:rul-exchange (Sự trao đổi Dexter)
Trong một **sự trao đổi Dexter**, hai phân tử có các đám mây electron xen phủ đổi cho nhau hai electron, và cùng với chúng là năng lượng của phân tử bị kích thích. Hằng số tốc độ của nó giảm theo khoảng cách $r$ như
$$ k_\mathrm{X} = A\,\mathrm{e}^{-\beta r} , $$ {#eq:rul-exchange-rate}
với một con số $\beta$ khoảng bằng một cho mỗi phần mười nanômét.
:::

Như thế là nhanh đến đâu? Năm 2025, S. Häcker và đồng nghiệp đo nó trên DNA [@hacker2025]. Họ buộc vào sợi một bên cho mau chuyển thành triplet, và đặt một bên nhận cạnh nó. (Bên cho là thioxanthone, và bên nhận là naphthalene.) Rồi họ dời bên nhận ra xa, từng cặp base một.

| Khoảng cách, nm | Giữa hai bên | $k_\mathrm{X}$, 1/s | Thời gian trung bình đến cú nhảy |
| ---: | --- | ---: | ---: |
| 0,34 | không có gì | $(58{,}8 \pm 11{,}7) \times 10^{6}$ | 17 ns |
| 1,02 | hai cặp base | $(22{,}7 \pm 4{,}0) \times 10^{3}$ | 44 µs |
| 1,70 | bốn cặp base | $100 \pm 400$ | không thấy |

Table: Một triplet được trao tiếp dọc theo một sợi DNA [@hacker2025].

::: example ex:rul-beta (Dốc đến đâu?)
*Câu hỏi.* $\beta$ lớn bao nhiêu? Tốc độ giảm theo hệ số nào với mỗi cặp base?

*Cách làm.* Từ 0,34 đến 1,02 nm, tốc độ giảm theo hệ số $58{,}8 \times 10^6/(22{,}7 \times 10^3) = 2590$. Logarit là $\ln 2590 = 7{,}86$, và khoảng cách là 0,68 nm. Vậy $\beta = 7{,}86/0{,}68 = 11{,}6\ \mathrm{nm^{-1}}$, tức 1,16 cho mỗi phần mười nanômét. Các tác giả tìm được 1,15 theo cùng đơn vị ấy.

Với một cặp base, 0,34 nm, hệ số là $\mathrm{e}^{11{,}6 \times 0{,}34} = 51$.

*Kiểm tra.* Hai cặp base tiếp theo phải mang đến thêm một hệ số 2590, và tốc độ phải vào khoảng 9 trong một giây. Giá trị đo được là $100 \pm 400$. Nó không mâu thuẫn với điều này. Nó chỉ nói rằng tốc độ quá nhỏ để nhìn thấy.

*Nhìn lại.* Chậm gấp năm mươi lần với mỗi bước một phần ba nanômét. Một lưỡng cực sẽ mất ít hơn nhiều. Từ 1,02 đến 1,70 nm, luỹ thừa sáu giảm theo hệ số 21, còn sự trao đổi giảm theo hệ số 2590.
:::

## Hai tầm với {#sec:rul-two-reaches}

::: figure fig:rul-two-reaches {fig=p9-07-two-reaches width=1}
Hai tốc độ theo khoảng cách, trên một thang luỹ thừa. Hai đường đi xuống là cú nhảy Förster cho một cặp có $R_0$ = 5,85 nm và sự trao đổi trên DNA. Hai đường nằm ngang là đồng hồ của hai bên cho. Ở chỗ một đường cong cắt đồng hồ của chính nó, một nửa sang được bên kia. Các chấm: đo được [@hacker2025]. Các đường cong là mô hình.
:::

Hình này cần được nhìn chậm. Một tốc độ tự nó không quyết định gì. Nó phải thắng đồng hồ của bên cho, tức tổng của mọi lối ra khác. Với protein phát sáng, đồng hồ là $1/(4{,}0\ \mathrm{ns})$, và cú nhảy Förster thắng nó cho đến 5,85 nm.

Triplet của thioxanthone sống 63 µs trên sợi này. Đồng hồ của nó chậm gấp mười sáu nghìn lần. Sự trao đổi có chừng ấy thời gian, vậy mà nó chỉ thắng đến khoảng 1,05 nm. Vậy một triplet có thể chờ đối tác rất lâu, nhưng đối tác phải *đến tận nơi*. Trong một chất lỏng thì đối tác đến thật. Các phân tử va vào nhau, và một triplet sống hàng micrô giây có thời gian cho nhiều cuộc gặp.

| | Cú nhảy Förster | Sự trao đổi Dexter |
| --- | --- | --- |
| cái gì nối hai bên | trường giữa hai lưỡng cực | những đám mây xen phủ |
| giảm như thế nào | $1/r^6$ | cùng một hệ số cho mỗi bước |
| xa đến đâu | 2 đến 10 nm | khoảng 1 nm |
| bên nhận cần gì | một dải mạnh ở nơi bên cho phát sáng | một trạng thái không cao hơn trạng thái của bên cho |
| trao tiếp được một triplet | hầu như không | được |

Table: Hai cách để năng lượng đổi chỗ.

## Vì sao spin quyết định {#sec:rul-spins}

::: figure fig:rul-triplets {fig=p9-07-triplets-need-a-touch width=1}
Vì sao một triplet cần chạm. Trong sự trao đổi, mỗi electron giữ spin của mình trên đường đi. Hãy đếm các spin trước và sau: triplet đã sang phân tử kia. Trường của một lưỡng cực không lật được một spin, nên theo cách của Förster cả hai phân tử sẽ phải làm một điều bị cấm.
:::

Hãy nhìn một bên cho triplet và một bên nhận singlet. Sau đó bên cho là singlet và bên nhận là triplet. Với mỗi phân tử, đó là một sự đổi spin. Một lưỡng cực không làm được điều ấy, vì một trường lắc các điện tích thì không lật được spin. Vậy luỹ thừa sáu gần như không có gì để làm việc.

Trong sự trao đổi, không ai lật spin nào. Các electron mang spin của mình sang. Tất cả các spin cộng lại vẫn như nhau trước và sau, và chỉ chỗ đứng là khác. Đó là lí do một bên nhận có thể trở thành một triplet mà không ngọn đèn nào làm ra trực tiếp được. Ngọn đèn sẽ phải lật một spin, và điều đó bị cấm. Phân tử bên cạnh thì trao sang một triplet làm sẵn.

Còn một điều kiện nữa, và nó nói về năng lượng. Triplet của bên nhận không được nằm cao hơn triplet của bên cho. Nếu không thì bước ấy đi lên dốc và chỉ một ít làm được. Trong thí nghiệm ở trên, các tác giả đặt bên cho trên sợi ở 2,63 eV và bên nhận ở 2,61 eV [@hacker2025]. Hai mức gần như ngang nhau. Vậy khi không có gì đứng giữa hai bên, năng lượng cũng quay lại, và cuối cùng mỗi bên giữ một phần.

## Một phân tử cho mượn ánh sáng của mình {#sec:rul-photosensitizer}

Bây giờ ta hãy cho điều này làm việc. Nhiều phân tử hoàn toàn không nhận ánh sáng nhìn thấy, hoặc có nhận mà không bao giờ thành triplet. Hãy cho chúng một kẻ giúp việc. Kẻ giúp việc nhận photon, chuyển thành triplet rồi trao nó đi.

::: definition def:rul-photosensitizer (Chất nhạy quang)
Một **chất nhạy quang** là một chất nhận ánh sáng và gây ra một thay đổi trong một phân tử *khác*, còn chính nó đi ra mà không đổi. Nó thường làm việc này qua triplet của mình [@wikipediaphotosensitizer2026].
:::

Đó là một chất xúc tác ăn ánh sáng. Sau sự trao đổi, nó trở về trạng thái thấp nhất và có thể nhận photon tiếp theo. Trong một hiệu suất, nó đứng dưới vạch cùng với các photon của mình, còn sự kiện ở trên vạch thuộc về đối tác.

Đối tác được biết nhiều nhất là oxygen. Oxygen của không khí khi nằm yên là một triplet, và điều đó hiếm. Nó nhận năng lượng của một triplet bên cạnh, và cặp spin khép lại. Thứ đi ra là *oxygen đơn bội* (*singlet oxygen*). Nó chỉ nằm cao hơn oxygen thường 94,3 kJ/mol [@wikipediasingletoxygen2026]. Đó là năng lượng của ánh sáng có bước sóng khoảng 1270 nm. Vậy gần như chất màu nào có triplet cũng có đủ để cho. Oxygen đơn bội phản ứng dễ dàng hơn oxygen thường rất nhiều. Chương 13 kể điều này có nghĩa gì với các sinh vật. Một chất màu cũng có thể bắt đầu bằng cách lấy một electron hay một nguyên tử hydrogen của đối tác. Đó là một con đường khác, và Chương 8 kể về nó.

Các nhà hoá học dùng một chất nhạy quang khi họ muốn có một triplet chứ không phải một singlet. Hai thứ ấy có thể phản ứng theo những cách khác nhau, và vì thế kẻ giúp việc có tiếng nói trong việc cái gì sẽ đi ra.

Còn một chiếc lá là nơi của trao đổi hay của những cú nhảy? Các sắc tố trong ăng-ten của lá đứng gần nhau. Trong quang hệ I của một cái cây, các phân tử chlorophyll ở chỗ giáp giữa hai protein cách nhau 1,25 đến 1,76 nm, tính từ tâm đến tâm [@mazor2015]. Như vậy là nằm sâu bên trong 8 nm mà Förster đưa ra cho chlorophyll. Năng lượng của một singlet kích thích chạy qua chúng bằng những cú nhảy và không gặp trở ngại ở chỗ giáp nào. Ở những khoảng cách ngắn như thế, công thức đơn giản không còn chính xác, vì hai phân tử đối với nhau không phải là những điểm nhỏ. Chương 14 sẽ quay lại chuyện này.

::: check chk:rul-which-way
Với mỗi cặp, hãy nói cách nào là có thể: cú nhảy Förster, sự trao đổi, cả hai hay không cách nào.

1. Một singlet kích thích phát sáng ở 480 nm. Bên nhận có một dải mạnh ở 500 nm và ngồi cách 4 nm trên một khung cứng.
2. Một triplet trên cùng khung cứng ấy, cách một bên nhận 4 nm.
3. Một triplet trong một chất lỏng loãng. Bên nhận bơi quanh đó và có một triplet thấp hơn.
4. Một triplet trong cùng chất lỏng ấy. Triplet của bên nhận nằm cao hơn 80 kJ/mol.
:::
