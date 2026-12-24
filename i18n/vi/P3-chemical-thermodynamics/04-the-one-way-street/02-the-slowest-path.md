---
title: Đường chậm nhất
source: content/P3-chemical-thermodynamics/04-the-one-way-street/02-the-slowest-path.md
source_hash: ddbc86ae
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cát trên pit-tông {#sec:one-sand}

Có sự việc nào chạy ngược lại được không? Hãy tìm một sự việc mà ở mỗi lúc hầu như chẳng có gì xảy ra.

Một mol khí loãng đứng trong xi lanh ở 25 °C, và một bể nước lớn quanh nó giữ nó ở nhiệt độ này. Phía trên pit-tông không có không khí, nên chỉ có vật nặng đặt trên pit-tông ép xuống. Vật nặng ấy là cát. Lúc đầu khí có áp suất 2 bar và thể tích 12,4 L. Bây giờ có người bốc đi một nửa số cát trong một lần. Pit-tông nhảy lên, khí chiếm 24,8 L và ép với 1 bar. Suốt quãng đường, khí đẩy chống lại 1 bar, nên công mà nó sinh ra là
$$ \qty{1}{bar}\times(\qty{24.79}{L}-\qty{12.39}{L}) = \qty{1240}{J}. $$

Muốn đưa khí trở về, người ấy đặt lại toàn bộ số cát. Pit-tông tụt xuống, và lần này là 2 bar ép trên cùng quãng đường ấy. Việc này tốn 2479 J. Khí đã về chỗ cũ, còn người ấy trả nhiều hơn phần khí cho là 1240 J. Tiền cho đường về không có trong két.

Bây giờ bốc cát ra làm hai lần. Trước tiên khí đẩy chống lại 1,5 bar, rồi chống lại 1 bar, và nó sinh công 1446 J. Đường về tốn 2066 J. Khoảng chênh chỉ còn một nửa. Mỗi lần một hạt cát, như ở @fig:one-sand-on-a-piston, thì hầu như không mất gì.

::: figure fig:one-sand-on-a-piston {fig=p3-04-sand-on-a-piston width=1}
Vẫn chất khí ấy, vẫn hai trạng thái ấy. (a) Một nửa vật nặng đi trong một lần, và pit-tông nhảy lên. (b) Cát đi từng hạt một. Lúc nào cát cũng ép gần mạnh bằng khí, và chỉ cần thêm một hạt là pit-tông quay đầu.
:::

Mất bao nhiêu? Với những bước áp suất bằng nhau từ $p_1$ xuống $p_2$, bạn có thể cộng các hình chữ nhật, hoặc nhìn ra ngay trong một bước. Ở lượt đi, trong mỗi bước khí đẩy chống lại áp suất ở *cuối* bước. Ở lượt về, cũng trong bước ấy, cát ép với áp suất ở *đầu kia*. Hai hình chữ nhật của một bước hơn kém nhau một bước áp suất, $(p_1-p_2)/N$, nhân với bề rộng của hình chữ nhật. Mọi bề rộng cộng lại là $V_2-V_1$. Vậy sau $N$ bước đi và $N$ bước về, khoảng chênh là
$$ \frac{(p_1-p_2)(V_2-V_1)}{N} = \frac{\qty{1240}{J}}{N}. $$ {#eq:one-gap}

Các con số nằm ở @fig:one-steps-get-finer. Cả hai tổng chạy về cùng một giới hạn, một từ dưới lên và một từ trên xuống. Giới hạn ấy là diện tích dưới đường cong của khí (Chương 2),
$$ RT\ln\frac{V_2}{V_1} = \const[4]{R}\times\qty{298.15}{K}\times\ln 2 = \qty{1718}{J/mol}. $$

Với một nghìn bước, khí cho 1717,7 J, còn đường về tốn 1718,9 J. Không ai kiên nhẫn đến thế, và điều đó không quan trọng. Điều đáng kể là có một giới hạn, và cả hai chiều có chung giới hạn ấy.

::: definition def:one-reversible-path (Đường thuận nghịch) {lean="none: một định nghĩa bằng lời"}
Một đường là thuận nghịch khi ở mỗi lúc hệ đều cân bằng, chỉ sai khác một chút nhỏ tuỳ ý: về áp suất với bên đẩy nó, về nhiệt độ với bên cho hay nhận nhiệt. Khi ấy, môi trường chỉ cần thay đổi một chút xíu là quá trình quay đầu, và trên đường về, mọi thứ bên trong lẫn bên ngoài đi qua đúng những trạng thái cũ. Một biến đổi như thế là một **quá trình thuận nghịch**.
:::

Đường thuận nghịch là một giới hạn, như hình tròn là giới hạn của những đa giác có ngày càng nhiều cạnh. Không sự việc có thật nào chạy trên đường ấy. Nhưng bạn tính được dọc theo nó, vì ở mỗi lúc khí có *một* áp suất và *một* nhiệt độ. Khi pit-tông nhảy thì khí không có cả hai: ngay dưới pit-tông, khí loãng hơn ở đáy, và trong một khoảnh khắc không áp kế nào biết phải chỉ số nào.

::: figure fig:one-steps-get-finer {fig=p3-04-steps-get-finer width=1 interactive=steps-get-finer}
Công ở lượt đi và công ở lượt về, cho một mol ở 25 °C giữa 2 bar và 1 bar. (a) Bốn bước: các hình chữ nhật nhạt là công ở lượt đi, còn các viền đậm phía trên là phần đường về tốn thêm. (b) Hai tổng theo số bước. Khoảng chênh là 1240 J chia cho số bước.
:::

Từ "thuận nghịch" có những nghĩa khác, và chúng có trước nghĩa này. Ở tập S4, biến đổi thuận nghịch của một chất là biến đổi có thể làm ngược lại bằng cách nào đó, chẳng hạn sự nóng chảy. Ở đây từ này ngặt hơn. Nước đá tan trong bàn tay ấm thì có thể đông lại, nhưng không phải trên một đường không để lại dấu vết.

## Nhiệt qua một khoảng chênh nhỏ {#sec:one-small-gap}

Pit-tông mất công vì hai áp suất không bằng nhau. Nhiệt cũng gặp rắc rối ấy với hai nhiệt độ.

Cho 1000 J chảy từ một tấm kim loại sang căn phòng ở 20 °C, tức là 293,15 K. Nếu tấm kim loại ấm hơn căn phòng 20 K, entropy thay đổi một lượng
$$ \frac{\qty{1000}{J}}{\qty{293.15}{K}}-\frac{\qty{1000}{J}}{\qty{313.15}{K}} = \qty{3.411}{J/K}-\qty{3.193}{J/K} = \qty{0.218}{J/K}. $$

Khi chênh 2 K, tổng là 0,0231 J/K, và khi chênh 0,2 K thì là 0,00233 J/K. Khoảng chênh nhỏ đi mười lần thì entropy sinh ra cũng ít đi khoảng mười lần. Nhưng nhiệt cũng đi chậm hơn mười lần, vì qua cùng một bức vách, dòng nhiệt gần như tỉ lệ với khoảng chênh. @fig:one-nearly-balanced vẽ cả hai điều. Vậy có hai cái giá, một tính bằng entropy và một tính bằng thời gian, và bạn được chọn trả giá nào.

Với đường thuận nghịch, khoảng chênh phải nhỏ tuỳ ý, và thời gian thì không có điểm cuối. Vì thế không ai có một động cơ hoàn hảo, và cũng vì thế một động cơ hoàn hảo sẽ vô dụng: nó làm việc mà chẳng bao giờ xong.

::: figure fig:one-nearly-balanced {fig=p3-04-nearly-balanced width=1}
1000 J nhiệt đi vào căn phòng ở 20 °C. Mỗi bước sang phải, khoảng chênh nhỏ đi mười lần. Entropy mới sinh nhỏ đi mười lần, còn thời gian dài gấp mười. Thời gian được ghi là gấp bao nhiêu lần thời gian khi chênh 20 K.
:::

## Cách đường chậm nhất bao xa? {#sec:one-scale}

@fig:one-the-lost-area đặt lượt đi nhanh bên cạnh lượt đi chậm. Phần diện tích bị thiếu là công mà không ai nhận được. Trong sổ thì nó không thiếu. Khí sinh ít công hơn, nên nó nhận từ bể ít nhiệt hơn, và năng lượng ở lại ngoài ấy. Không jun nào biến mất. Cái biến mất là một cơ hội. Năng lượng này bây giờ là nhiệt trong một bể lớn có một nhiệt độ, và câu của Kelvin nói rằng không động cơ nào chạy theo chu trình mà lấy được công từ đó.

::: figure fig:one-the-lost-area {fig=p3-04-the-lost-area width=1}
Một mol ở 25 °C đi từ 2 bar xuống 1 bar. Diện tích đậm là công của cú nhảy, 1240 J. Diện tích nhạt ở trên, 478 J, là phần còn thiếu so với 1718 J của đường chậm.
:::

Ta có thể đặt những sự việc có thật lên một cái thang. Cho khí đi rồi về giữa cùng hai trạng thái, và hỏi: trong số công phải trả cho lượt về, bao nhiêu phần đã nhận được ở lượt đi? Với đường chậm nhất thì là tất cả. @fig:one-real-events-on-a-scale có thêm vài trường hợp khác.

::: figure fig:one-real-events-on-a-scale {fig=p3-04-real-events-on-a-scale width=1}
Bao nhiêu phần công của lượt về đã nhận được ở lượt đi? Khí đi giữa 2 bar và 1 bar ở 25 °C. Chỗ nào hình ghi số bước thì các bước bằng nhau. Ở đầu bên trái, khí tràn vào một bình rỗng và không sinh chút công nào.
:::

Ở đầu bên trái là một chất khí tràn vào bình rỗng. Không có gì đẩy lại nó, nên công của nó bằng không, và toàn bộ công cho đường về phải do ai đó bỏ ra. Một chiếc lốp nổ, một que diêm và một cái cốc rơi nằm gần đầu này. Ở đầu bên phải, trên thang có một vạch mà không có sự việc nào. Một pit-tông tốt trong một động cơ chạy chậm thì đến gần vạch ấy, và một viên pin cho dòng điện rất nhỏ cũng thế. Chương 6 sẽ dùng điều này.

Giữa hai đầu là mọi thứ xảy ra trên đời. Với mỗi sự việc, bạn có thể nói nó cách đầu bên phải bao xa, và các mục sau biến điều này thành một con số đúng cho mọi sự việc, có pit-tông hay không.

::: check chk:one-slow-path
1. Một chất khí đi từ 2 bar xuống 1 bar trong 20 bước bằng nhau rồi về trong 20 bước. Mất bao nhiêu công?
2. @fig:one-check-can-it-turn có năm biến đổi. Những biến đổi nào ở gần một đường thuận nghịch? Với mỗi biến đổi còn lại, hãy nói hai thứ nào không cân bằng với nhau.
3. Nước đá có thể tan theo một đường thuận nghịch không? Căn phòng phải ấm đến đâu?
4. Vì sao không ai muốn lắp một động cơ hoàn hảo vào ô tô?
:::

::: figure fig:one-check-can-it-turn {fig=p3-04-check-can-it-turn width=1}
Năm biến đổi cho phần kiểm tra ở trên. Các ô trống dành cho câu trả lời của bạn.
:::
