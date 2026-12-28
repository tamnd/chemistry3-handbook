---
title: Một con kênh có vàng và có lạnh
source: content/P10-nuclear-and-radiochemistry/12-the-edge-of-the-table/04-a-channel-with-gold-and-cold.md
source_hash: b147c47f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta có một lời khẳng định: nguyên tố 114 là một thứ chì cư xử như khí hiếm. Ta có vài nguyên tử, mỗi nguyên tử còn hai giây để sống. Đặt câu hỏi thế nào để một nguyên tử trả lời được?

## Ấm ở đầu, lạnh ở cuối {#sec:edg-channel}

Bạn để nguyên tử tự chọn chỗ của mình. Con kênh là một khe dẹt, rộng khoảng 1 cm và sâu chưa đến 1 mm, được phủ vàng. Mỗi nửa dài khoảng 32 cm [@yakushev2026]. Nửa đầu có nhiệt độ phòng. Ở nửa sau, càng đi càng lạnh, xuống đến dưới −100 °C rất nhiều. Một dòng khí chậm đẩy mọi thứ từ đầu ấm sang đầu lạnh.

Nguyên tử nào bám vàng mạnh thì dừng ngay, ở lối vào. Nguyên tử nào bám yếu thì chạm vào vàng rồi rời ra, hết lần này đến lần khác, và đi tiếp cùng dòng khí. Nhưng nó đi càng xa, thành càng lạnh. Trên một bức thành lạnh, sức bám yếu cũng đủ. Vì vậy mỗi loại nguyên tử có chỗ dừng của riêng mình, và chỗ ấy cho biết sức bám mạnh đến đâu.

::: figure fig:edg-channel {fig=p10-12-channel-warm-to-cold width=1}
Con kênh nhìn từ bên cạnh. Ở nửa đầu là vàng ở nhiệt độ phòng, ở nửa sau vàng lạnh dần, lạnh dần. Dưới khoảng −80 °C, một lớp băng mỏng phủ lên vàng. Thành kênh làm bằng những máy đếm nhỏ cảm thấy một phân rã, cái này nối tiếp cái kia.
:::

Ba người bạn cũ đã được gửi qua cùng loại kênh ấy để cho ta thang đo. *Chì* dừng ở lối vào. Nó dừng cả khi lối vào làm bằng thuỷ tinh thạch anh. *Thuỷ ngân* chạy qua thạch anh không dừng, rồi ngồi xuống trên vàng, ở nhiệt độ phòng. *Radon* (rađon), khí hiếm, chẳng để ý gì đến vàng ấm. Nó đi đến đầu lạnh, và chỉ ở đó mới có một phần ở lại [@yakushev2022].

Vậy là trước khi nguyên tử flerovium đầu tiên đến, ta đã biết đọc câu trả lời thế nào. Ở lối vào, và cả trên thạch anh: giống chì. Ở lối vào, chỉ trên vàng: giống thuỷ ngân. Ở đầu lạnh: giống radon.

## Nó ngồi bao lâu? {#sec:edg-on-the-wall}

Sức bám phải mạnh đến đâu mới giữ được một nguyên tử ở một chỗ cho đến khi nó phân rã? P8 có định luật cho điều này (@eq:sts-stay). Một nguyên tử trên thành rung qua rung lại. Ở mỗi lần rung, nó có một xác suất nhỏ để thoát ra, và xác suất này tuỳ vào sức bám và nhiệt độ. Theo kí hiệu của chương này, với thời gian trên thành $\tau_\mathrm{w}$ và thời gian của một lần rung $\tau_0$:

$$ \tau_\mathrm{w} = \tau_0\, \mathrm{e}^{-\Delta_\mathrm{ads}H/RT} $$ {#eq:edg-time-on-a-wall}

Nhiệt hấp phụ $\Delta_\mathrm{ads}H$ là số âm, vì nhiệt toả ra khi nguyên tử ngồi xuống. Vậy số mũ là dương, và sức bám là $-\Delta_\mathrm{ads}H$.

::: example ex:edg-on-the-wall (Ba miligiây hay mười giây)
*Câu hỏi.* Ở 25 °C, một nguyên tử ngồi ở một chỗ bao lâu, với sức bám 60 và 80 kJ/mol?

*Giả định của chúng tôi.* Một lần rung mất $10^{-13}$ s.

*Cách làm.* $RT = 0{,}008314 \times 298 = 2{,}479$ kJ/mol. Với 60, số mũ là $60/2{,}479 = 24{,}2$, và $\tau_\mathrm{w} = 10^{-13} \times \mathrm{e}^{24{,}2} = 3{,}2 \times 10^{-3}$ s. Với 80, nó là $32{,}3$, và $\tau_\mathrm{w} = 10$ s.

*Điều đó nghĩa là gì.* Với 80 kJ/mol, nguyên tử ngồi xuống một lần, và phân rã ở đó. Với 60, nó rời đi sau 3 ms rồi lại ngồi xuống, xa hơn một bước.

*Chắc đến đâu?* Nếu một lần rung mất $10^{-12}$ s, cả hai thời gian đều dài gấp mười. Vậy hãy tin vào cỡ của các thời gian này, đừng tin vào các chữ số của chúng.
:::

::: figure fig:edg-time-on-wall {fig=p10-12-time-on-a-wall width=1}
Một nguyên tử ngồi ở một chỗ bao lâu, theo sức bám của nó, ở 21 °C và ở −100 °C (@eq:edg-time-on-a-wall, với $10^{-13}$ s cho một lần rung). Dải màu đánh dấu chu kì bán rã của hai đồng vị flerovium đã dùng. Một mô hình.
:::

## Cái phanh {#sec:edg-brake}

Một chỗ chưa phải là toàn bộ câu chuyện. Một nguyên tử mỗi lần ngồi 3 ms có thể đi được xa trong hai giây, hoặc có thể ở lại gần lối vào. Điều đó tuỳ vào phần thời gian nó ở trên thành.

Giữa hai lần chạm, nó bay trong khí mất $\tau_\mathrm{g}$, khoảng 14 phần triệu giây trong con kênh của chúng ta (@ex:edg-how-many-touches). Ở mỗi lần chạm, nó ngồi mất $\tau_\mathrm{w}$. Chỉ khi nó bay thì khí mới mang nó đi. Vì vậy nó đi chậm hơn khí, theo hệ số

$$ 1 + \frac{\tau_\mathrm{w}}{\tau_\mathrm{g}} . $$ {#eq:edg-brake}

Chúng tôi gọi hệ số này là *cái phanh*. Nếu $\tau_\mathrm{w}$ ngắn hơn $\tau_\mathrm{g}$ nhiều, phanh bằng 1, và nguyên tử không cảm thấy bức thành. Nếu hai thời gian bằng nhau, phanh bằng 2. Với 60 kJ/mol ở 21 °C, nó vào khoảng 330. Thế thì chẳng khác gì đứng yên.

Hãy đặt các con số vào, và bạn sẽ thấy ranh giới này sắc đến đâu. Ở 21 °C, sức bám 40 kJ/mol cho phanh 1,1, sức bám 50 cho 6,6, sức bám 60 cho 330. Giữa "chạy thẳng qua" và "dừng lại" chỉ có 20 kJ/mol, và con số ấy là ít so với 200 hay 300 của một liên kết hoá học thật sự.

::: figure fig:edg-where-they-stop {fig=p10-12-where-they-stop width=1 interactive=where-they-stop}
Các nguyên tử có cùng một sức bám phân rã ở đâu dọc con kênh, theo @eq:edg-brake. Các cột được tính cho chu kì bán rã 2,4 s và một dòng khí cần 0,4 s cho mỗi nửa kênh, cả hai do chúng tôi chọn. Phía trên là chỗ của chì, thuỷ ngân và radon như thí nghiệm đã tìm thấy [@yakushev2022]. Trong bản đọc trên máy, bạn đổi sức bám.
:::

## Từ một chỗ đến một năng lượng {#sec:edg-place-to-energy}

Bây giờ hãy đi ngược lại. Bạn thấy các nguyên tử ở một chỗ. Sức bám mạnh bao nhiêu?

Hãy lấy nửa lạnh trước. Khi nguyên tử đến chỗ vàng lạnh hơn, phanh của nó tăng nhanh. Cứ cho là nó dừng ở chỗ phanh vào khoảng 10. Với @eq:edg-brake và @eq:edg-time-on-a-wall, sức bám là

$$ -\Delta_\mathrm{ads}H \approx RT \ln\frac{10\,\tau_\mathrm{g}}{\tau_0} . $$ {#eq:edg-place-energy}

Lôgarit hầu như không đổi dọc theo kênh: ở đâu nó cũng vào khoảng 21. Vậy có một quy tắc viết vừa trên móng tay: *cứ mỗi kelvin của chỗ dừng là một sức bám khoảng 0,18 kJ/mol.* Nguyên tử dừng ở −50 °C (223 K) có 39 kJ/mol, nguyên tử dừng ở −100 °C có 31.

Ở nửa ấm, nhiệt độ không đổi, và khoảng cách lên tiếng thay.

::: example ex:edg-place-to-energy (Năm nguyên tử gần lối vào)
*Câu hỏi.* Năm nguyên tử flerovium đã phân rã ở nửa ấm, trung bình ở máy đếm thứ 8 trong 32 máy. Sức bám mạnh bao nhiêu?

*Điều chúng tôi giả định.* Khí cần 0,4 s để đi qua 32 máy đếm. Đó là 80 máy trong một giây. Thời gian sống trung bình của năm nguyên tử là khoảng 2 s. (Ba nguyên tử có chu kì bán rã 0,64 s, hai nguyên tử có 2,4 s, và thời gian sống trung bình bằng 1,44 lần chu kì bán rã.)

*Cách làm.* Các nguyên tử đi được 8 máy đếm trong 2 s, tức 4 máy trong một giây. Khí nhanh gấp 20 lần. Phanh là 20, và $\tau_\mathrm{w} = 19\,\tau_\mathrm{g} = 19 \times 1{,}4 \times 10^{-5} = 2{,}7 \times 10^{-4}$ s. Khi đó

$$ -\Delta_\mathrm{ads}H = RT \ln\frac{\tau_\mathrm{w}}{\tau_0} = \qty{2.446}{} \times \ln\frac{\qty{2.7}{} \times 10^{-4}}{10^{-13}} = \qty{2.446}{} \times \qty{21.7}{} = 53\ \mathrm{kJ/mol}. $$

*Chắc đến đâu?* Nếu thời gian của khí mà chúng tôi lấy sai 3 lần, sức bám chỉ xê dịch $2{,}446 \times \ln 3 = 2{,}7$ kJ/mol. Đó là lòng tốt của lôgarit. Một thời gian thô cho ra một năng lượng khá tốt.

*Còn với kích thước thật?* Một con kênh loại này dài 32 cm, rộng 1 cm và sâu 0,6 mm [@yakushev2026], và mỗi giây có 33 cm³ khí đi qua [@yakushev2022]. Vậy khí thật chỉ cần khoảng 0,06 s, ít hơn của chúng tôi bảy lần. Với thời gian ấy và khe hở ấy, cũng các bước này cho 57 kJ/mol. Chúng tôi giữ 0,4 s và 53 cho mô hình của mình, vì chúng dễ tính tay.

*So sánh.* Hai nguyên tử đầu tiên được công bố năm 2014, với sức bám hơn 48 kJ/mol [@yakushev2014]. Con số tính tay của chúng ta khớp.
:::

Còn theo chiều ngược lại thì đây là một lời cảnh báo. Nếu bạn biết năng lượng đến 3 kJ/mol, bạn chỉ biết thời gian trong phạm vi ba lần.

## Ai nói rằng đó là flerovium? {#sec:edg-decay-tells}

Một máy đếm kêu lách tách. Có thể là bụi, hay một tia lạc, hay phần còn lại của một nguyên tử nào khác. Làm sao bạn biết nguyên tử nào đã ngồi ở đó?

::: figure fig:edg-decay-tells {fig=p10-12-decay-tells-the-place width=1}
Hai lá thư từ con kênh [@yakushev2022]. Phía trên, sự kiện 1: một hạt alpha của flerovium, và 0,65 s sau, ở cùng máy đếm, nuclit con vỡ làm hai. Phía dưới, sự kiện 2: nuclit con sống 11,6 s, và trong thời gian ấy nó đi tiếp đến chỗ vàng lạnh hơn.
:::

Nguyên tử viết một lá thư ngắn khi nó chết. Đầu tiên là một hạt alpha của flerovium, với khoảng 9,5 đến 10,3 MeV. Hạt nhân giờ là một hạt nhân copernicium. Hạt nhân này cũng phân rã, hoặc vỡ đôi, sau một thời gian khớp với chu kì bán rã của chính nó. Việc ấy có thể xảy ra ở cùng máy đếm. Nhưng hạt alpha làm nuclit con giật lùi và văng khỏi thành, và nếu nó sống đủ lâu, khí mang nó đi tiếp. Ba điều phải khớp: năng lượng, thời gian và chỗ.

Có một điều lá thư không kể. Nguyên tử đến nơi lúc nào? Không có cái chuông nào reo ở lối vào. Vì vậy thời gian giữa hai tiếng lách tách là đời sống của *nuclit con*. Còn chính nguyên tử flerovium đã ngồi ở đó bao lâu thì không ai biết.

::: check chk:edg-channel
1. Hãy đọc từ đường cong trong @fig:edg-check-place sức bám của một nguyên tử dừng ở −75 °C. Với một nguyên tử dừng ở −125 °C, bạn được bao nhiêu?
2. Một nguyên tử có 60 kJ/mol ngồi ở một chỗ bao lâu ở 100 °C? Một con kênh nóng có giúp phân biệt các nguyên tử bám mạnh không?
3. Chì ở lại trên thuỷ tinh thạch anh còn thuỷ ngân thì không. Bạn đặt một đoạn kênh thạch anh phía trước đoạn vàng. Nó trả lời câu hỏi nào?
4. Ở 21 °C, một nguyên tử ngồi $1{,}4 \times 10^{-5}$ s ở mỗi lần chạm. Phanh lớn bao nhiêu? Trong một giây nó đi được bao xa, nếu khí đi qua 80 máy đếm?
:::

::: figure fig:edg-check-place {fig=p10-12-check-place-to-energy width=1}
Dùng cho câu 1. Chỗ dừng của một nguyên tử, ghi bằng nhiệt độ, theo sức bám của nó, tính bằng @eq:edg-place-energy. Một mô hình.
:::
