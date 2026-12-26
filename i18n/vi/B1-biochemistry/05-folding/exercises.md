---
title: Bài tập
source: content/B1-biochemistry/05-folding/exercises.md
source_hash: a1abcc4c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần một bảng. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính. Với một phép ước lượng, lệch ba lần về phía nào cũng vẫn là kết quả tốt. Những con số ghi "số tự đặt ra" là số đặt ra cho trang này. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:fld-what-broke {level=1 kind=context views=true}
Ba chuyện xảy ra với ba protein. *A* bị đánh thành bọt. *B* ở trong acid mạnh suốt một ngày, và sau đó chất lỏng đầy amino acid tự do. *C* bị urea mở ra, và các cầu S-S của nó đã thành SH.

Hãy vẽ mỗi protein trước và sau, theo hai cách nhìn: một lần thành một hàng chữ cái, và một lần thành hình phác trong không gian. Trong ba chuyện, những chuyện nào là sự biến tính? Cách nhìn nào cho bạn thấy một vết cắt trên chuỗi, và cách nào cho bạn thấy rằng chỉ hình dạng bị mất?
:::

::: exercise exr:fld-share-of-weak {level=1 kind=computation}
Cán cân của một protein là −25 kJ/mol ở 25 °C.

- *(a)* Bao nhiêu phần số chuỗi của nó đang mở?
- *(b)* Một protein khác cứ một nghìn chuỗi thì có một chuỗi đang mở. Cán cân của nó lớn bao nhiêu?
:::

::: exercise exr:fld-five-bridges {level=1 kind=computation}
Một protein có mười cysteine và năm cầu nối. Người ta mở các cầu nối ra, rồi chúng khép lại trong urea.

- *(a)* Có bao nhiêu cách ghép cặp?
- *(b)* Theo bạn, nó làm được bao nhiêu công việc của protein tự nhiên?
- *(c)* Bao nhiêu phần số chuỗi có đúng bạn ghép, ít nhất là cho cysteine đầu tiên?
:::

::: exercise exr:fld-read-melting {level=1 kind=data}
Có người làm ấm một protein từ từ và đo phần đang mở (tính từ số tự đặt ra).

| Nhiệt độ, °C | 44 | 46 | 48 | 50 | 54 | 56 | 58 |
| --------------- | --- | --- | --- | --- | --- | --- | --- |
| Phần đang mở | 0,06 | 0,11 | 0,20 | 0,34 | 0,66 | 0,79 | 0,88 |

- *(a)* Hãy đọc $T_\mathrm{m}$ từ bảng.
- *(b)* Ở $T_\mathrm{m}$, $\Delta G$ của sự cuộn gấp là bao nhiêu? Nó mang dấu gì ở 46 °C và ở 58 °C?
- *(c)* Ở 50 °C, nó lớn bao nhiêu? Hãy dùng ngược @eq:fld-unfolded-share.
:::

## Hai ý cùng một lúc

::: exercise exr:fld-hidden-charge {level=2 kind=context}
Trong một protein có cán cân −28 kJ/mol, một leucine đổi thành aspartate. @fig:fld-problem-charge cho thấy hai chỗ mà điều này có thể xảy ra: chỗ *a* ở giữa viên, và chỗ *b* ở phía ngoài.

- *(a)* Thay đổi nào gây hại nhiều hơn? Hãy nêu hai lí do.
- *(b)* Giả sử thay đổi ở *a* làm cán cân yếu đi 12 kJ/mol (số tự đặt ra). Ở 25 °C, phần đang mở tăng lên mấy lần?
- *(c)* Khi làm nước chua đi, tác hại ở *a* nhỏ lại. Vì sao?
- *(d)* Nếu ở gần chỗ *a* có một lysine, và đầu của nó cũng ở bên trong, thì sao?
:::

::: figure fig:fld-problem-charge {fig=b1-05-problem-hidden-charge width=0.95}
Cho @exr:fld-hidden-charge. Leucine và aspartate có cỡ gần bằng nhau. *Trái:* chỗ *a*, ở bên trong. *Phải:* chỗ *b*, ở ranh giới với nước.
:::

::: exercise exr:fld-with-a-partner {level=2 kind=data}
Một protein gắn được một phân tử nhỏ, bạn của nó. Người ta đo đường cong nóng chảy của protein hai lần, một lần khi nó ở một mình và một lần khi trong nước có nhiều phân tử bạn (tính từ số tự đặt ra, với 400 kJ/mol).

| Nhiệt độ, °C | 50 | 54 | 58 | 62 | 66 | 70 |
| -------------------------- | ----- | ----- | ----- | ----- | ----- | ----- |
| Phần đang mở, một mình | 0,03 | 0,15 | 0,50 | 0,85 | 0,97 | 0,99 |
| Phần đang mở, có bạn | 0,001 | 0,005 | 0,031 | 0,16 | 0,50 | 0,84 |

- *(a)* Phân tử bạn dời $T_\mathrm{m}$ đi bao nhiêu?
- *(b)* Phân tử bạn chỉ gắn vào chuỗi cuộn gấp. Hãy dùng một câu về cân bằng để giải thích sự dời chỗ này.
- *(c)* Ở 58 °C, khi có bạn, $\Delta G$ của sự cuộn gấp lớn bao nhiêu? Hãy tính từ phần đang mở, rồi tính lại bằng @eq:fld-stability.
- *(d)* Một phòng thí nghiệm tìm những phân tử gắn được vào một protein. Họ có thể dùng bảng này thế nào?
:::

::: exercise exr:fld-one-milligram {level=2 kind=estimation}
**Bao nhiêu?** Bạn có 1 mg một protein 14 300 g/mol trong nước ở 25 °C. Cán cân của nó là −40 kJ/mol.

- *(a)* Đó là bao nhiêu phân tử?
- *(b)* Bao nhiêu phân tử trong đó đang mở ngay lúc này?
- *(c)* Mọi phân tử đều như nhau, nên phân tử nào cũng mở trong cùng một phần thời gian. Trong một ngày, một phân tử mở bao lâu?
- *(d)* Một người bạn nói: "Vậy có thể nói protein cuộn gấp, chấm hết." Bạn trả lời thế nào?
:::

::: exercise exr:fld-charge-in-acid {level=2 kind=computation}
Ribonuclease có 5 aspartate, 5 glutamate, 10 lysine, 4 arginine và 4 histidine, và chuỗi của nó có hai đầu.

- *(a)* Hãy ước lượng điện tích của nó ở pH 7 và ở pH 2. Coi histidine là trung hoà ở pH 7 và mang dấu cộng ở pH 2.
- *(b)* Vì sao điện tích ở pH 2 giúp viên mở ra?
- *(c)* Vì sao nó cũng ngăn các chuỗi đã mở dính vào nhau?
- *(d)* Người ta thêm nhiều muối ăn ở pH 2 rồi đun nóng dung dịch. Khi dung dịch nguội, trong hai điều *(b)* và *(c)*, bạn sẽ lo cho điều nào trước?
:::

::: exercise exr:fld-two-each {level=2 kind=computation}
Một chuỗi có 50 gốc, và mỗi gốc chỉ có hai hình. Mỗi giây chuỗi thử $10^{13}$ hình.

- *(a)* Thử hết mọi hình thì mất bao lâu?
- *(b)* Bây giờ hãy lấy 100 gốc. Đoán trước đã: lâu gấp đôi, gấp một nghìn, hay hơn nữa?
- *(c)* Một protein thật có 100 gốc cuộn gấp trong vài phần nghìn giây. Nhiều nhất là nó đã thử được bao nhiêu hình?
- *(d)* Đó là bao nhiêu phần trong mọi hình của nó?
:::

::: exercise exr:fld-sulfur-to-oxygen {level=2 kind=context views=true}
**Đổi một nguyên tử.** Trong ribonuclease, nguyên tử lưu huỳnh của cysteine 72 được thay bằng một nguyên tử oxygen. Gốc này giờ là một serine. Hãy xem thay đổi ấy theo hai cách nhìn.

- *(a)* *Liên kết.* Cầu nối 65-72 ra sao? Trên gốc 65 còn lại gì?
- *(b)* *Cả chuỗi.* Điều gì thay đổi ở trạng thái cuộn gấp, và điều gì ở trạng thái mở? Cán cân nghiêng về phía nào?
- *(c)* Hãy dùng bảng của @lab:fld-ribonuclease. Theo bạn, nhiệt độ nóng chảy vào khoảng bao nhiêu?
- *(d)* Klink và các cộng sự thay *cả hai* cysteine của một cặp chứ không chỉ một. Họ đã tránh được rắc rối nào?
:::

## Những câu hỏi dài hơn

::: exercise exr:fld-one-second {level=3 kind=estimation}
Hãy tạm coi rằng chuỗi có thử hết mọi hình, mỗi gốc ba hình và mỗi giây $10^{13}$ lần thử.

- *(a)* Nếu phải xong trong một giây thì chuỗi có được bao nhiêu gốc?
- *(b)* Nếu có cả tuổi của vũ trụ, $1{,}4 \times 10^{10}$ năm, thì bao nhiêu gốc?
- *(c)* Hãy so sánh hai câu trả lời. Có nên hi vọng vào một cuộc tìm kiếm nhanh hơn không?
- *(d)* Ribonuclease có 124 gốc. Bây giờ hãy để chuỗi giữ lại mỗi lựa chọn đúng, như ổ khoá có tiếng tách. Nó cần nhiều nhất bao nhiêu lần thử, và mất bao lâu? Vì sao thời gian thật lại dài hơn?
:::

::: exercise exr:fld-slope-at-middle {level=3 kind=derivation}
Đường cong nóng chảy là $f(T) = 1/(1 + e^{-\Delta G/RT})$, với @eq:fld-stability. Viết $\Delta H_\mathrm{u} = -\Delta H$ cho lượng nhiệt mà sự mở ra thu vào.

- *(a)* Chứng tỏ rằng $-\Delta G/RT = \dfrac{\Delta H_\mathrm{u}}{R}\left(\dfrac{1}{T} - \dfrac{1}{T_\mathrm{m}}\right)$.
- *(b)* Suy ra rằng độ dốc ở $T_\mathrm{m}$ là $\dfrac{\Delta H_\mathrm{u}}{4RT_\mathrm{m}^2}$.
- *(c)* Tính độ dốc ấy cho ribonuclease, với 476 kJ/mol và 335 K. Ở đó, mỗi độ làm phần đang mở tăng thêm bao nhiêu phần trăm?
- *(d)* Có người đo được một đường cong chỉ tăng 3 phần trăm mỗi độ ở 335 K. Suy ra $\Delta H_\mathrm{u}$ là bao nhiêu? Hãy nêu hai cách khiến một protein cho đường cong thoải như thế.
:::

::: exercise exr:fld-two-degrees {level=3 kind=estimation}
Một người bị sốt, và cơ thể ở 39 °C thay vì 37 °C.

- *(a)* Dùng @eq:fld-stability tính phần đang mở của ribonuclease ở cả hai nhiệt độ (476 kJ/mol, 335 K).
- *(b)* Làm như vậy với một protein yếu có 300 kJ/mol và $T_\mathrm{m} = 45$ °C (số tự đặt ra).
- *(c)* Mỗi phần tăng lên mấy lần? Tế bào sẽ nhận ra protein nào trước?
- *(d)* Vậy người bị sốt có bị "nấu chín một chút" không? Hãy trả lời bằng các con số của bạn.
:::

::: exercise exr:fld-low-score {level=3 kind=context}
Một chương trình đoán trước cấu trúc của một protein có 260 gốc. Điểm của nó (số tự đặt ra) là: gốc 1 đến 110, trên 90; gốc 111 đến 150, gần 35; gốc 151 đến 260, trên 85. Trong hình, hai phần tốt chạm nhau, còn phần giữa quấn quanh chúng như một chiếc khăn quàng.

- *(a)* Bạn lấy được gì từ hình này, và không lấy gì?
- *(b)* Hãy nêu hai lí do khác nhau cho điểm thấp của phần giữa.
- *(c)* Chương trình chắc chắn về từng nửa. Có suy ra được rằng trong protein, hai nửa chạm nhau như trong hình không?
- *(d)* Bạn sẽ hỏi gì tiếp, và thí nghiệm nào có thể trả lời? Hãy dùng những gì bạn biết từ chương này và Chương 4.
:::

::: exercise exr:fld-cold-side {level=3 kind=data}
@fig:fld-problem-cold cho thấy $\Delta G$ của sự cuộn gấp của một protein theo nhiệt độ (tính từ số tự đặt ra).

- *(a)* Hãy đọc hai nhiệt độ mà ở đó một nửa số chuỗi đang mở. Protein chắc nhất ở đâu, và cán cân ở đó lớn bao nhiêu?
- *(b)* @eq:fld-stability cho một đường thẳng. Giả định nào làm nó thẳng, và phải có điều gì thì đường cong này mới uốn?
- *(c)* Ở phía lạnh, $\Delta H$ của sự cuộn gấp mang dấu gì? Hãy dùng quy tắc ở câu đầu tiên của phần chuẩn bị.
- *(d)* Trong cái lạnh, bề mặt như dầu ra sao? Đường cong cho bạn biết gì về điều này?
- *(e)* Nhiều phòng thí nghiệm giữ protein trong tủ lạnh ở 4 °C. Với protein này, chỗ lạnh có phải là chỗ tốt không, và còn điều gì khác ủng hộ cái lạnh?
:::

::: figure fig:fld-problem-cold {fig=b1-05-problem-cold width=0.97}
Cho @exr:fld-cold-side. Cán cân của một protein mở ra cả khi nóng lẫn khi lạnh. Bên dưới đường số không, hình cuộn gấp có lợi hơn.
:::
