---
title: Từng nguyên tử một
source: content/P10-nuclear-and-radiochemistry/12-the-edge-of-the-table/02-one-atom-at-a-time.md
source_hash: e2b5f699
translator: agent:vi-2026-12
reviewed_by: ""
---

"Flerovium dính vào vàng." Khi bạn nói thế về chì, bạn nghĩ đến một đám đông: phần lớn các nguyên tử ngồi trên vàng, vài nguyên tử ở trong khí, và hai con số ấy hầu như không đổi. Bạn muốn nói gì khi chỉ có một nguyên tử?

## Một tỉ lệ hoá thành một xác suất {#sec:edg-chance}

Hãy lấy trường hợp đơn giản nhất, một chất ở giữa hai chất lỏng không trộn vào nhau. Chương 8 của tập này có một kí hiệu cho nó, $D_\mathrm{r}$: lượng chất ở trong chất lỏng trên chia cho lượng ở trong chất lỏng dưới. Cho hai lớp có thể tích bằng nhau, và cho $D_\mathrm{r}$ bằng 4.

Với một tỉ phân tử, đây là một câu nói về tỉ lệ. Cứ năm phân tử thì bốn ở trên, một ở dưới. Một phút sau hãy nhìn lại, tỉ lệ vẫn thế, dù từng phân tử vẫn lên xuống suốt.

Với một phân tử thì không có tỉ lệ. Ở mỗi lúc nó ở trên *hoặc* ở dưới. Nếu bạn hỏi nó ở đâu, câu trả lời không bao giờ là "0,8 ở trên". Nhưng câu nói ấy vẫn có nghĩa, và thậm chí có hai nghĩa. Nếu bạn theo dõi phân tử ấy trong một thời gian dài, nó ở trên trong 80 phần trăm thời gian. Nếu bạn nhìn một lần, bạn thấy nó ở trên với xác suất 80 phần trăm.

$$ p = \frac{D_\mathrm{r}}{1 + D_\mathrm{r}} $$ {#eq:edg-chance}

::: figure fig:edg-chance-share {fig=p10-12-chance-in-place-of-share width=1}
Hai con đường đến cùng một con số. Bên trái, nhiều phân tử và một lần nhìn: 80 trên 100 ở phía trên. Bên phải, một phân tử và 100 lần nhìn: trong 80 lần nó ở trên. Cả hai hình đều tự nghĩ ra, với tỉ số bằng 4.
:::

::: model mod:edg-one-atom (Một hằng số có nghĩa gì với một nguyên tử) {lean="none: một quy tắc về cách đọc, kèm các điều kiện của nó"}
Một hằng số cho biết một đám đông chia nhau giữa hai chỗ ra sao thì với một nguyên tử cho biết xác suất của mỗi chỗ. Điều này đúng khi có đủ hai điều: nguyên tử đổi chỗ *nhiều lần* trước khi ta nhìn, và trên đường đi không có gì khác xảy ra với nó.
:::

Nhìn quy tắc lần thứ hai thì thấy chỗ yếu của nó. *Nhiều lần.* Một đám đông thì có thời gian, vì nếu một phân tử chậm, các phân tử khác lại nhanh. Một nguyên tử đời ngắn thì không có thời gian. Nếu nó chỉ đổi chỗ một, hai lần trước khi phân rã, thì chỗ bạn tìm thấy nó cho biết nó từ đâu đến, và chẳng nói gì về hằng số.

::: example ex:edg-ten-tries (Mười nguyên tử, lần lượt từng nguyên tử)
*Câu hỏi.* Với $D_\mathrm{r} = 4$, mười nguyên tử đến lần lượt. Mỗi nguyên tử được thấy ở trên hoặc ở dưới. Bạn chờ bao nhiêu nguyên tử ở trên, và số đếm có thể lệch bao xa?

*Hãy đoán trước.* Tám. Lúc nào cũng tám?

*Cách làm.* Xác suất để một nguyên tử ở trên là $4/5 = 0{,}8$. Xác suất để có đúng 8 trên 10 lấy từ @eq:cha-binomial, và là $45 \times 0{,}8^8 \times 0{,}2^2 = 0{,}30$. Với 7, 8 hoặc 9 gộp lại, đó là $0{,}20 + 0{,}30 + 0{,}27 = 0{,}77$.

*Đọc ngược lại.* Bạn không biết $D_\mathrm{r}$, và bạn thấy 7 trên 10. Khi đó giá trị tốt nhất của bạn là $7/3 = 2{,}3$, chứ không phải 4. Với 9 trên 10, nó là 9. Vậy mười nguyên tử chỉ xác định được một hằng số trong phạm vi hai, ba lần, và không hơn.

*Nhìn lại.* Với một nhà hoá học quen bốn chữ số thì điều này thật đau. Với người hỏi "giống chì hơn hay giống radon (rađon) hơn?" thì có thể đã đủ, vì hai thứ ấy khác nhau hơn ba lần rất nhiều.
:::

## Nó thử được bao nhiêu lần? {#sec:edg-many-tries}

Một nguyên tử flerovium sống hai giây. Nghe như chẳng đủ thời gian cho việc gì. Với một nguyên tử, đó là cả một thời đại. Hãy đếm xem nó chạm vào thành được bao nhiêu lần.

::: example ex:edg-how-many-touches (Số lần chạm trong một giây)
*Câu hỏi.* Một nguyên tử flerovium-289 bay trong một con kênh dẹt ở 21 °C. Hai thành cách nhau 1 mm. Nó chạm vào một trong hai thành bao nhiêu lần?

*Khe hở là giả định của chúng tôi.* Cỡ của nó thì đúng, và chúng tôi dùng nó cho mọi phép tính của chương này.

*Tốc độ.* Tốc độ trung bình là $\bar v = \sqrt{8RT/(\pi M)}$, lần này $M$ là khối lượng mol, 0,289 kg/mol (@sec:one-molecule-on-its-way). Vậy $\bar v = \sqrt{8 \times 8{,}314 \times 294 / (3{,}142 \times 0{,}289)} = 147$ m/s. Nguyên tử nặng là nguyên tử chậm, thế mà nó vẫn nhanh hơn một chiếc xe đua.

*Quãng đường.* Giữa hai thành phẳng, từ lần chạm này đến lần chạm sau, một nguyên tử trung bình đi hai lần khe hở, vì nó bay xiên. Đó là 2 mm.

*Thời gian giữa hai lần chạm.* Chúng tôi gọi nó là $\tau_\mathrm{g}$, thời gian ở trong khí: $\tau_\mathrm{g} = 0{,}002/147 = 1{,}4 \times 10^{-5}$ s. Vậy nó chạm thành 73 000 lần trong một giây, và khoảng 150 000 lần trong hai giây.

*Nhìn lại.* Trong kênh còn có các nguyên tử khí khác, và chúng xô nó qua lại. Đường đi trở nên ngoằn ngoèo, nhưng tính trung bình thì số lần chạm vẫn thế.
:::

Mỗi lần chạm là một lần thử. Bức thành hỏi 150 000 lần: có muốn ở lại không? Một câu trả lời thì là tình cờ. Tổng của 150 000 câu trả lời là một tính chất.

::: figure fig:edg-many-tries {fig=p10-12-one-atom-many-tries width=1 interactive=one-atom-many-tries}
Một nguyên tử trong kênh, vẽ từng bước nhờ các con số ngẫu nhiên. Nó chạm vào thành, ngồi một lúc, rời ra và được khí mang đi tiếp. Trong bản đọc trên máy, bạn đi từ lần chạm này sang lần chạm khác. Sau nhiều lần chạm, phần thời gian ở trên thành ổn định gần một giá trị. Một mô hình với các con số tự nghĩ ra.
:::

Đây là lời đáp cho một mối ngờ mà nhiều người có, và ngờ như thế là chính đáng. Một nguyên tử không có màu, không có độ cứng và không có điểm nóng chảy. Những thứ ấy thuộc về một đám đông. Nhưng nó có liên kết, hoặc từ chối liên kết. Nó có sức bám trên một bức thành, và có một năng lượng cần để kéo nó ra. Hoá học đã có mặt ngay từ nguyên tử đầu tiên. Thứ cần đến đám đông là con mắt của ta.

## Một danh sách ngắn cho một đời ngắn {#sec:edg-short-list}

Có thể làm gì với một nguyên tử sống hai giây và không có nguyên tử nào khác bên cạnh? Một câu hỏi thì hợp nếu nó cần ít thời gian và nhận được câu trả lời từ riêng từng nguyên tử.

::: figure fig:edg-short-list {fig=p10-12-short-life-short-list width=1}
Sáu câu hỏi mà các nhà hoá học đặt cho một nguyên tố mới. Ba câu có lời đáp với những nguyên tử đơn lẻ đời ngắn, còn ba câu cần cả một mẩu.
:::

*Nó dính ở đâu?* Đây là câu hỏi lâu đời nhất thuộc loại này, và là câu thành công nhất. Phần lớn hoá học đã biết về các nguyên tố siêu nặng đến từ những chỗ dừng trong một con kênh hay một cái cột.

*Nó đi vào chất lỏng này hay chất lỏng kia?* Người ta đã làm điều này với rutherfordium, dubnium và seaborgium [@steinegger2021]. Nó cần những đồng vị sống được vài giây và một cỗ máy lặp đi lặp lại cùng một bước nhỏ.

*Nó là phân tử nào?* Cho đến gần đây, không ai trả lời được câu này. Người ta thấy một nguyên tử đến nơi, còn thứ gì bám trên nó thì phải đoán. Năm 2025, một nhóm công bố những phân tử của nobelium, nguyên tố 102, mà họ đã cân từng cái một [@pore2025]. Khối lượng cho biết trên nguyên tử có gì.

Thế còn ai bảo ta rằng nguyên tử đã ở đó? Chính nguyên tử, khi nó chết. Phân rã của nó phóng ra một hạt alpha với một năng lượng mà ít hạt nhân khác có, và những gì theo sau cũng khớp (@sec:edg-decay-tells). Đó là việc cuối cùng nguyên tử làm, và là điều duy nhất ta thấy.

::: check chk:edg-one-atom
1. @fig:edg-check-one liệt kê sáu từ. Từ nào có nghĩa với một nguyên tử đơn lẻ?
2. Với $D_\mathrm{r} = 9$, bạn nhìn một nguyên tử một lần và thấy nó ở chất lỏng dưới. Hằng số có sai không?
3. Một nguyên tử chạm thành 73 000 lần trong một giây. Một đồng vị của một nguyên tố có chu kì bán rã 2,5 ms. Trong một chu kì bán rã, một nguyên tử của nó chạm được khoảng bao nhiêu lần?
4. Vì sao bạn không thể tìm ra điểm nóng chảy của flerovium bằng cách theo dõi thêm nhiều nguyên tử đơn lẻ?
:::

::: figure fig:edg-check-one {fig=p10-12-check-one-or-many width=1}
Dùng cho câu 1. Từ nào thuộc về một nguyên tử, và từ nào cần một đám đông?
:::
