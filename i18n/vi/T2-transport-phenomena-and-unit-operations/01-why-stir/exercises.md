---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/exercises.md
source_hash: 6c0075f1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Bài nào cũng hãy bắt đầu bằng câu hỏi "quãng đường nào?". Nếu bài không nói gì thêm, đường trong nước có $D = 5{,}2\times10^{-10}$ m²/s và hơi nước trong không khí có $2{,}5\times10^{-5}$ m²/s. Số nào là bịa ra thì bài nói rõ.

## Những bước đầu tiên

::: exercise exr:stw-seven-ways {level=1 kind=estimation}
Hãy cho thời gian theo một đơn vị mà ta cảm nhận được. Dùng bảng ở @sec:stw-clock và quy tắc tam suất với các bình phương.

- *(a)* đường qua một màng 0,3 mm
- *(b)* đường qua một lớp 5 mm
- *(c)* đường qua một bồn tắm có nước sâu 40 cm
- *(d)* hơi nước qua khe 1 cm giữa hai tấm kính
- *(e)* hơi nước qua một cái tủ 50 cm
- *(f)* đường ra khỏi một tế bào sống 10 µm
- *(g)* đường qua một bể bơi 25 m
:::

::: exercise exr:stw-how-far-in-a-day {level=1 kind=computation}
- *(a)* Đường đi được bao xa trong một phút, một giờ, một tuần và một năm?
- *(b)* Trong một phút, hơi nước đi được bao xa trong không khí đứng yên?
- *(c)* Quãng đường mà hơi nước đi trong một phút thì đường cần bao lâu?
:::

::: exercise exr:stw-which-crowd-is-older {level=1 kind=data views=true}
Người ta nhỏ ba mẫu của cùng một chất màu lên ba dải giấy ướt, vào ba lúc khác nhau. Trên mỗi dải, có người đo vị trí của 11 hạt màu, tính bằng milimét kể từ vạch xuất phát. Các con số là bịa ra.

| Dải | Vị trí, mm |
| --- | --- |
| K | −3; −2; −2; −1; 0; 0; 0; 1; 1; 2; 4 |
| M | −9; −6; −4; −3; −1; 0; 2; 3; 4; 6; 8 |
| P | −2; −1; −1; 0; 0; 0; 0; 0; 1; 1; 2 |

- *Kí hiệu:* tính trung bình của các bình phương cho mỗi dải. Các dải được bắt đầu theo thứ tự nào, dải cũ nhất trước?
- *Đường cong:* phác ba đống trên cùng một trục vị trí.
- *Các hạt:* dải cũ nhất đã được một giờ. Hai dải kia đã được bao lâu?
:::

::: exercise exr:stw-which-distance {level=1 kind=estimation}
Hãy gọi tên độ dài quyết định, cho nó một con số, và ước lượng thời gian trong một dòng.

- *(a)* Một túi trà treo trong cái cốc không ai động đến, và màu phải đến được thành cốc.
- *(b)* Muối phải vào đến giữa một lát dưa chuột dày 4 mm.
- *(c)* Một sợi tóc ướt khô đi trong gió, và gió mang hơi nước đi. Nước trong sợi tóc phải ra đến mặt ngoài.
- *(d)* Hương hoa phải đi qua lớp không khí đứng yên bám trên cánh hoa, dày khoảng 1 mm.
- *(e)* Đường ở đáy một cốc trà nguội, sau một nhát thìa để lại các dải 1 mm.
:::

::: exercise exr:stw-unit-of-d {level=1 kind=derivation}
- *(a)* Tìm đơn vị của $D$ từ định luật Fick, và chỉ từ đó. Mật độ dòng có đơn vị mol/(m² s).
- *(b)* Tìm lại nó từ đồng hồ khuếch tán.
- *(c)* Một người bạn viết $t = L/2D$. Khi ấy thời gian sẽ có đơn vị gì?
:::

## Hai ý cùng một lúc

::: exercise exr:stw-who-needs-blood {level=2 kind=estimation}
Oxygen trong nước có $D = 2{,}1\times10^{-9}$ m²/s [@wikipediadiffusivity2026]. Con vật không có máu có thể dùng oxygen đi vào qua da.

- *(a)* Đường vào đến giữa mất bao lâu, trong một tế bào bán kính 5 µm, trong một con giun bán kính 0,05 mm, và trong một cơ thể to bằng quả táo, bán kính 4 cm?
- *(b)* Một tế bào dùng hết oxygen có sẵn của nó trong vài giây; hãy lấy 10 s, một số tròn của chúng tôi. Con vật không có máu có thể dày đến đâu? *Chiều dài* của con giun có quan trọng không?
- *(c)* Hãy nghĩ đến một con vật to mà không có mạch máu. Những phần sống của nó phải có hình dạng nào, và vì sao?
:::

::: exercise exr:stw-ten-boxes {level=2 kind=computation views=true}
Mười cái hộp xếp thành hàng. Hộp 5 có 256 phân tử, các hộp khác trống. Hãy dùng quy tắc ở @sec:stw-by-hand.

- *Kí hiệu:* tính bốn bước. Bước nào cũng kiểm tra tổng.
- *Đường cong:* vẽ các cột sau bước 1, 2 và 4.
- *Các hạt:* ở bước 4, có bao nhiêu phân tử cách chỗ xuất phát hơn hai hộp? Các con số sẽ thay đổi thế nào, nếu với mỗi phân tử ta tung một đồng xu thật?
- Tính trung bình của các bình phương quãng đường sau mỗi bước, theo đơn vị hộp bình phương. Bạn thấy quy tắc nào?
:::

::: exercise exr:stw-three-profiles {level=2 kind=context}
@fig:stw-problem-three-profiles có ba đường phân bố của cùng một bình kín ở ba thời điểm, và không ai đụng vào bình.

- *(a)* Hãy xếp chúng theo thứ tự.
- *(b)* Đường nào có chỗ mà mật độ dòng lớn nhất, và chỗ ấy ở đâu?
- *(c)* Một đường phân bố thứ tư có một góc nhọn ở giữa. Nó có thể đến sau một trong ba đường kia không?
- *(d)* Diện tích dưới ba đường cong có điểm gì chung, và vì sao?
:::

::: figure fig:stw-problem-three-profiles {fig=t2-01-problem-three-profiles width=1}
Ba đường phân bố của một bình kín. Chúng được ghi theo thứ tự nào? Do tính ra.
:::

::: exercise exr:stw-edge-of-a-stain {level=2 kind=data}
Người ta đọc mép của một vết màu trong một miếng gel ướt bốn lần. Các số đo là bịa ra.

| Thời gian, giờ | 1 | 4 | 9 | 16 |
| --- | --- | --- | --- | --- |
| Mép cách chỗ xuất phát, mm | 2,1 | 4,3 | 6,2 | 8,4 |

- *(a)* Vẽ vị trí của mép theo căn của thời gian. Độ dốc cho bạn biết gì?
- *(b)* Tính $D$, như thể cái mép là khoảng cách điển hình.
- *(c)* Mép mà mắt thấy ở xa hơn khoảng cách điển hình, chẳng hạn xa gấp 2 lần. Điều đó làm $D$ thay đổi thế nào?
- *(d)* Khi nào mép đến 21 mm?
:::

::: exercise exr:stw-a-gel {level=2 kind=context}
Gel là nước nằm trong một tấm lưới mịn làm bằng các phân tử dài. Mắt lưới rộng hơn phân tử đường rất nhiều.

- *(a)* Vì sao gel chặn được dòng chảy?
- *(b)* Vì sao nó hầu như không chặn được chuyến đi của đường?
- *(c)* Một học sinh làm bài thực hành của chương này trong gian bếp nóng và có gió lùa. Vì sao gel sẽ giúp được, và nó không thay đổi điều gì?
:::

::: exercise exr:stw-folds-for-a-bath {level=2 kind=estimation}
Một bồn tắm rộng 0,60 m. Một bên là nước ngọt vì có đường, bên kia thì không. Bạn đưa cánh tay qua nước, và mỗi lần quạt là gấp nước một lần.

- *(a)* Các lớp phải mỏng đến đâu để sự khuếch tán làm xong phần còn lại trong một phút?
- *(b)* Cần bao nhiêu lần gấp?
- *(c)* Với một cái hồ rộng 600 m thì cần thêm bao nhiêu lần? Đáp số nói gì về kích thước?
:::

::: exercise exr:stw-can-it-be-true {level=2 kind=context}
*Điều này có đúng được không?* Chúng tôi viết câu này cho cuốn sách: "Viên đá thơm của chúng tôi nằm trên kệ, và chỉ bằng khuếch tán, hương thơm của nó toả khắp phòng khách 5 m của bạn trong một phút."

- *(a)* Hãy kiểm tra bằng đồng hồ khuếch tán. Các phân tử hương nặng hơn phân tử nước, nên $D$ của chúng trong không khí nhỏ hơn của hơi nước.
- *(b)* Bằng khuếch tán, hương đi được bao xa trong một phút?
- *(c)* Thế mà sau một phút bạn ngửi thấy nó thật. Điều đó nói gì về căn phòng?
- *(d)* Hãy viết một câu đúng mà người bán có thể dùng.
:::

::: exercise exr:stw-ink-in-a-river {level=2 kind=context}
Một con sông rộng 50 m chảy với 1 m/s (@fig:stw-problem-ink-in-a-river). Mực chảy vào ở một bờ. Hãy lấy $D$ như của đường.

- *(a)* Mực cần bao lâu để trôi xuôi dòng 1 km?
- *(b)* Bằng khuếch tán, nó cần bao lâu để sang bờ bên kia?
- *(c)* Trong thực tế, sau vài kilômét mực đã sang đến bờ kia. Ai đã mang nó đi?
- *(d)* Ở đây sự khuếch tán vẫn còn làm việc ở cỡ độ dài nào?
:::

::: figure fig:stw-problem-ink-in-a-river {fig=t2-01-problem-ink-in-a-river width=1}
Mực chảy vào từ một bờ, nhìn từ trên xuống. Dọc theo sông có dòng chảy. Còn cái gì đưa mực sang ngang? Hình vẽ.
:::

## Cho một buổi tối dài

::: exercise exr:stw-a-coin-that-is-not-fair {level=3 kind=derivation}
Một người đi sang phải với xác suất 0,6 và sang trái với xác suất 0,4. Mỗi bước dài 1.

- *(a)* Sau $N$ bước, vị trí trung bình ở đâu?
- *(b)* Hãy chứng minh rằng trung bình của các bình phương khoảng cách đến vị trí trung bình ấy là $0{,}96\,N$.
- *(c)* Cho cả hai con số với 100 và với 10 000 bước. Khi nào thì cái đích thắng?
- *(d)* Con số nào của chương này chơi cùng trò ấy với một dòng chảy?
:::

::: exercise exr:stw-four-steps-and-the-bell {level=3 kind=derivation}
- *(a)* Hãy ghi ra có bao nhiêu cách để một người đến được từng chỗ sau bốn bước. Đổi số cách ra xác suất.
- *(b)* Từ bảng của bạn, tính trung bình của các bình phương và so với định lí.
- *(c)* Đường cong hình chuông có cùng trung bình của các bình phương thì cao $\frac{1}{\sqrt{2\pi N}}\,\mathrm e^{-x^2/2N}$, mà người đi chỉ có thể ở cách một chỗ mới đến một chỗ. Quả chuông nói trước điều gì cho $x = 0$, 2 và 4?
- *(d)* So sánh, và cho biết quả chuông kém nhất ở đâu.
:::

::: exercise exr:stw-two-layers {level=3 kind=derivation}
Một miếng gel phẳng dày $L_1$, có hệ số $D_1$, nằm trên một miếng khác có $L_2$ và $D_2$. Một bên nồng độ luôn là $c$, bên kia luôn là không. Đã đến trạng thái dừng, và đường ưa hai miếng gel như nhau.

- *(a)* Vì sao mật độ dòng trong hai lớp bằng nhau?
- *(b)* Hãy chứng minh $J = \dfrac{c}{L_1/D_1 + L_2/D_2}$.
- *(c)* Vẽ đường phân bố cho $L_1 = L_2$ và $D_1 = 3D_2$.
- *(d)* Lớp thứ hai chậm hơn lớp thứ nhất một trăm lần và mỏng hơn mười lần. Muốn dòng đi qua nhiều hơn, bạn nên thay đổi lớp nào?
:::

::: exercise exr:stw-how-thin-is-a-leaf {level=3 kind=estimation}
Chiếc lá lấy carbon dioxide từ không khí. Khí này vào qua những lỗ nhỏ, đi qua không khí bên trong lá, rồi phải tan vào nước của một tế bào. Ở 25 °C, hệ số khuếch tán là $1{,}6\times10^{-5}$ m²/s trong không khí và $1{,}9\times10^{-9}$ m²/s trong nước [@wikipediadiffusivity2026].

- *(a)* Giả sử quãng đường bên trong lá là 0,2 mm, một số tròn của chúng tôi. Đi qua không khí thì mất bao lâu, và đi qua nước thì mất bao lâu?
- *(b)* Thành tế bào và nước trong đó dày khoảng 1 µm, cũng là số tròn của chúng tôi. Đoạn cuối cùng này mất bao lâu?
- *(c)* Theo định luật Fick, mật độ dòng đi theo $D/L$. Với cùng quãng đường và cùng độ dốc, không khí hơn nước bao nhiêu lần?
- *(d)* Nếu các khoảng không khí trong lá đầy nước thì chuyện gì xảy ra? Và vì sao lá thì mỏng, không tròn như quả táo?
:::

::: exercise exr:stw-two-and-three-dimensions {level=3 kind=derivation}
- *(a)* Một người đi trên mặt phẳng tung hai đồng xu ở mỗi bước. Đồng xu thứ nhất đưa người ấy đi $a$ sang trái hoặc sang phải, đồng xu thứ hai đưa đi $a$ về trước hoặc về sau. Hãy chứng minh rằng trung bình của các bình phương khoảng cách đến chỗ xuất phát là $4Dt$, khi mỗi hướng riêng có $2Dt$.
- *(b)* Trong không gian, với ba đồng xu, thì được bao nhiêu?
- *(c)* Trong không gian, mỗi bước của người ấy dài $\ell = \sqrt3\,a$. Hãy chứng minh $D = \ell^2/6t_1$.
- *(d)* Một giọt mực trên tờ giấy ướt và một giọt mực trong một khối thạch cùng loang trong một giờ. Ở đâu khoảng cách điển hình đến chỗ xuất phát lớn hơn, và lớn hơn bao nhiêu?
:::

::: exercise exr:stw-break-the-law {level=3 kind=context}
Một người bạn không thích định luật Fick. Người ấy viết: "Hễ hai hộp cạnh nhau không bằng nhau, thì mỗi bước có 10 phân tử đi từ hộp đầy hơn sang hộp vơi hơn."

- *(a)* Hãy thử với các hộp 40, 40, 12, 0, 0. Sau một, hai và ba bước thì ra sao?
- *(b)* Tìm một hàng hộp mà định luật của người ấy làm cho nồng độ xuống dưới không.
- *(c)* Trong hàng hộp của bạn, quy tắc đồng xu làm gì, và vì sao nó không bao giờ cho một số nhỏ hơn không?
- *(d)* Hãy nói trong một câu: một định luật về sự toả ra phải có điều gì, để một chỗ trống không thể gửi đi thứ gì?
:::
