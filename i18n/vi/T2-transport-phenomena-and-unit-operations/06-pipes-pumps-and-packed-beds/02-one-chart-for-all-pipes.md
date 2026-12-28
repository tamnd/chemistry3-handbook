---
title: Một giản đồ cho mọi cái ống
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/02-one-chart-for-all-pipes.md
source_hash: 658bfc68
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái ống có bao nhiêu ma sát? Ta có thể đo từng ống với từng chất lỏng ở từng tốc độ mà chẳng bao giờ xong. Người ta đã đo thật, suốt một trăm năm. Rồi có người vẽ tất cả vào một hình.

## Một con số cho ma sát {#sec:pum-friction-factor}

Hãy nghĩ xem ma sát của một dòng chảy rối phải phụ thuộc vào những gì. Ống dài hơn thì có nhiều thành ống hơn, nên ma sát tỉ lệ với $L$. Ống rộng thì ứng với mỗi mét thành ống có nhiều nước hơn, nên ma sát tỉ lệ với $1/d$. Và những khối nước va vào thành ống rồi lại phải được đẩy cho nhanh trở lại. Mỗi mét khối có động năng $\rho\bar u^2/2$, và cứ mỗi lần như vậy lại mất đi một phần. Vậy hãy chia cho tất cả những thứ ấy và xem còn lại gì.

::: definition def:pum-friction-factor (Hệ số ma sát) {lean="none: một định nghĩa"}
**Hệ số ma sát** $f$ của một ống có chiều dài $L$ và bề ngang bên trong $d$ là con số trong
$$ \Delta p = f\,\frac{L}{d}\,\frac{\rho\bar u^2}{2},\qquad H_\mathrm{f} = f\,\frac{L}{d}\,\frac{\bar u^2}{2g} . $$ {#eq:pum-friction}
$\Delta p$ là áp suất mà ma sát lấy đi. Con số $f$ không có đơn vị.
:::

Có thể đọc $f$ như một tỉ lệ. Qua một đoạn ống có chiều dài bằng bề ngang, dòng chảy mất đi $f$ lần động năng của nó. Giá trị thường gặp là 0,02. Vậy sau quãng đường bằng năm mươi lần bề ngang, toàn bộ động năng đã được trả một lần.

Hãy cẩn thận khi mở một cuốn sách khác. Nhiều sách dùng một hệ số ma sát *nhỏ hơn bốn lần*, cũng với chữ ấy. Hệ số của chúng tôi là hệ số bằng $64/\mathrm{Re}$ khi chảy êm.

Số 64 ấy từ đâu ra? Đó không phải một định luật mới. Hãy đặt $\Delta p = 32\,\eta L\bar u/d^2$, tức là định luật Hagen-Poiseuille viết với tốc độ trung bình, vào định nghĩa:
$$ f = \frac{32\,\eta L\bar u}{d^2}\times\frac{2d}{L\rho\bar u^2} = \frac{64\,\eta}{\rho\bar ud} = \frac{64}{\mathrm{Re}} . $$ {#eq:pum-laminar}

Còn dòng chảy rối? Hệ số ma sát chỉ có thể phụ thuộc vào những con số thuần tuý. Với ống có thành nhẵn bóng thì chỉ có một con số như thế, là số Reynolds. Vậy mọi ống nhẵn, hẹp hay rộng, dẫn nước, không khí hay dầu, đều phải nằm trên *một đường cong*. Có đúng thế không?

## Giản đồ {#sec:pum-chart}

::: figure fig:pum-friction-chart {fig=t2-06-friction-chart width=1}
Hệ số ma sát của các ống nhẵn, số liệu đo được [@josephyang2008]. Vòng rỗng là của một ống ở Oregon, chấm đặc là của một cỗ máy lớn ở Princeton. Đường thẳng là $64/\mathrm{Re}$, còn đường cong là @eq:pum-smooth. Cả hai trục đều đi theo luỹ thừa của mười.
:::

Đúng thế (@fig:pum-friction-chart). Trong hình có 85 điểm đo của hai nhóm nghiên cứu. Khó có hai cỗ máy nào khác nhau hơn. Ở Princeton, không khí nén đi qua một cỗ máy nặng khoảng 25 tấn. Ở Oregon, các chất khí và helium lỏng đi qua một cái ống nặng khoảng 30 gam [@josephyang2008]. Ở chỗ hai bộ điểm chồng lên nhau, chúng khớp nhau trong vòng vài phần trăm.

Hãy đi dọc hình từ trái sang phải.

- *Đến khoảng 2300*, các điểm đi theo $64/\mathrm{Re}$. Chúng tôi đếm được 29 điểm ở dưới 2000, và chúng nằm từ thấp hơn đường 3 % đến cao hơn đường 16 %. Đây là một định luật, và không có con số nào phải chỉnh cho khớp.
- *Từ 2300 đến khoảng 4000*, các điểm nhảy lung tung. Lúc này dòng chảy êm, lúc khác lại rối. Đừng tin con số nào ở đây, dù đọc trên giản đồ hay tính bằng công thức.
- *Trên 4000*, các điểm giảm chậm, theo một đường cong càng lúc càng thoải.

Phần cuối này có một công thức, tìm ra bằng cách khớp với các số đo:
$$ \frac{1}{\sqrt f} = 2\log_{10}\!\left(\frac{\mathrm{Re}\,\sqrt f}{\qty{2.51}{}}\right) . $$ {#eq:pum-smooth}
Đó là một *công thức thực nghiệm*. Nó dùng cho ống nhẵn khi chảy rối, từ 4000 đến hết hình ở 35 triệu, và cả 44 điểm ở đó cách nó không quá 5 %. Ẩn $f$ đứng ở cả hai vế. Trông đáng sợ hơn thực tế. Đặt 0,02 vào vế phải, bạn được một $f$ tốt hơn, rồi lại đặt nó vào. Sau ba vòng thì nó đứng yên.

::: figure fig:pum-walk-through-the-chart {fig=t2-06-walk-through-the-chart width=1 interactive=pum-walk-through-the-chart}
Bốn bước đến cái giá của một ống: tốc độ, số Reynolds, hệ số ma sát đọc trên giản đồ, áp suất. Ống này là ống trong ngôi nhà. Trên màn hình, bạn đi từng bước một.
:::

::: example ex:pum-four-steps (Ống trong nhà, qua bốn bước)
Nước đi 0,30 L/s qua một ống nhẵn 15 mm, dài 30 m (@fig:pum-walk-through-the-chart).

1. *Tốc độ.* $\bar u = \dot V/(\pi d^2/4) = 3{,}0\times10^{-4}/1{,}77\times10^{-4} = 1{,}70$ m/s.
2. *Số Reynolds.* $\mathrm{Re} = 998\times1{,}70\times0{,}015/0{,}0010 = 25\,000$.
3. *Hệ số ma sát.* Từ 25 000 đi lên đến đường cong rồi sang trái: $f = 0{,}024$.
4. *Áp suất.* $\Delta p = 0{,}024\times\dfrac{30}{0{,}015}\times\dfrac{998\times1{,}70^2}{2} = 7{,}0\times10^4$ Pa, hay 0,70 bar.

*Nhìn lại.* Sai ở bước 1 là đắt nhất. Ở bước 4, tốc độ quay lại dưới dạng bình phương.
:::

## Thành ống không nhẵn bóng {#sec:pum-rough-wall}

::: figure fig:pum-roughness-under-a-lens {fig=t2-06-roughness-under-a-lens width=1}
Ba thành ống mới dưới kính lúp, cùng một tỉ lệ. Chiều cao của các gờ là con số mà một sổ tay cho nhựa, thép và bê tông [@epanet2020]. Hình dạng các gờ do chúng tôi tự vẽ.
:::

Ống thép có những gờ nhỏ, ống bê tông có những gờ lớn (@fig:pum-roughness-under-a-lens). Điều đó có quan trọng không? Johann Nikuradse đã thử ở Göttingen và công bố năm 1933. Ông sàng cát xây dựng cho đến khi mọi hạt đều cùng cỡ. Rồi ông đổ sơn loãng đầy ống, cho sơn chảy ra, đợi thành ống dính tay, đổ cát đầy ống và cho cát chảy ra. Để khô mất hàng tuần. Như thế ông có những thành ống mà ông biết rõ độ nhám, và ông đo sáu loại, từ mịn đến thô [@nikuradse1950].

::: figure fig:pum-rough-pipes {fig=t2-06-rough-pipes width=1}
Những ống có cát trên thành, do Nikuradse đo [@nikuradse1950]. Con số ở mỗi hàng nói bao nhiêu hạt cát xếp vừa bề ngang của ống. Các đường là định luật của ông cho phần nằm ngang. Hình có 273 điểm mà chúng tôi đọc được và kiểm tra được.
:::

Hãy nhìn một hàng điểm trong @fig:pum-rough-pipes. Lúc đầu nó đi xuống cùng với ống nhẵn, như thể chẳng có cát. Rồi nó rời đường cong, lên một chút, và đi *ngang*. Ở phần nằm ngang, $f$ không còn phụ thuộc vào số Reynolds nữa. Độ nhớt hết tiếng nói. Những khối nước đập vào các hạt cát, và mỗi cú đập phải trả bằng động năng.

Vì sao lúc đầu cát không có tác dụng? Sát thành ống có một lớp mỏng, ở đó nước đi chậm và có trật tự. Khi các hạt cát còn nằm trong lớp này thì các xoáy không cảm thấy chúng. Dòng chảy nhanh hơn làm lớp này mỏng đi. Khi ấy các hạt cát ló ra.

Hãy viết $k_\mathrm{s}$ cho chiều cao của các hạt. Colebrook và White tìm ra một công thức nối thành ống nhẵn với phần nằm ngang [@wikipediafrictionformulae2026]:
$$ \frac{1}{\sqrt f} = -2\log_{10}\!\left(\frac{k_\mathrm{s}}{\qty{3.7}{}\,d} + \frac{\qty{2.51}{}}{\mathrm{Re}\,\sqrt f}\right) . $$ {#eq:pum-rough}
Đây cũng là một công thức thực nghiệm. Nó dùng được trên 4000. Bỏ phần thứ nhất trong ngoặc, nó là @eq:pum-smooth. Bỏ phần thứ hai, nó là định luật của phần nằm ngang,
$$ f = \frac{1}{\left(2\log_{10}(\qty{3.7}{}\,d/k_\mathrm{s})\right)^2} . $$ {#eq:pum-flat}
Trong ngoặc là $k_\mathrm{s}/d$, và đó mới là điều quan trọng: chiều cao của các gờ *so với bề ngang của ống*.

| Ống mới bằng | $k_\mathrm{s}$, mm | $f$ ít nhất trong ống 100 mm |
| --- | ---: | ---: |
| nhựa, ống kéo | 0,0015 | 0,009 |
| thép | 0,046 | 0,016 |
| sắt mạ kẽm | 0,15 | 0,022 |
| gang | 0,26 | 0,025 |
| bê tông | 0,3 đến 3 | 0,026 đến 0,057 |

Các chiều cao lấy từ một sổ tay cho mạng cấp nước [@epanet2020], cột cuối là @eq:pum-flat. Gỉ sắt, cặn vôi và tuổi tác làm chúng lớn thêm.

Năm 1944, Lewis Moody, giáo sư thuỷ lực ở Princeton, vẽ các đường cong cho nhiều giá trị $k_\mathrm{s}/d$ vào một giản đồ [@wikipediamoodychart2026]. Đến nay nó vẫn được gọi là *giản đồ Moody*. Ông cũng nói nó tốt đến đâu: khoảng 5 % với ống nhẵn và 10 % với ống nhám [@wikipediafrictionformulae2026]. Vậy một hệ số ma sát có bốn chữ số là chuyện đùa. Chúng ta chỉ có hai chữ số.

::: check chk:one-chart-one
1. Dầu và nước chảy qua hai ống và có cùng số Reynolds. Cả hai ống đều nhẵn. Bạn biết gì về hệ số ma sát của chúng?
2. Lưu lượng qua một ống có thành nhám tăng gấp đôi, ở rất xa về bên phải giản đồ, và $f$ giữ nguyên. Áp suất tăng bao nhiêu lần?
3. Hai ống cùng loại thép có bề ngang 20 mm và 200 mm. Ở phần nằm ngang, ống nào có hệ số ma sát lớn hơn?
:::

## Rộng gấp đôi {#sec:pum-twice-the-width}

Bây giờ đến câu hỏi lúc đầu. Lưu lượng $\dot V$ đã cho, và ống rộng gấp đôi. Tốc độ tỉ lệ với $1/d^2$, nên nó giảm còn một phần tư. Đặt $\bar u = 4\dot V/(\pi d^2)$ vào @eq:pum-friction:
$$ \Delta p = \frac{8}{\pi^2}\,f\,\frac{\rho L\dot V^2}{d^5} . $$ {#eq:pum-fifth}
Ở đó có luỹ thừa *năm*. Bốn bậc là do tốc độ, vì tốc độ có mặt hai lần, và một bậc là do $1/d$. Với cùng $f$, ma sát giảm còn $1/32$. Hệ số ma sát có thay đổi chút ít, nên trong ống thật thì còn khoảng một phần ba mươi.

::: figure fig:pum-width-and-loss {fig=t2-06-width-and-loss width=1}
Ma sát của 10 m³/h nước dọc 1 km ống thép theo bề ngang, tính bằng @eq:pum-rough. Bốn chấm là bốn ống của ví dụ. Từ 50 lên 100 mm, tổn thất giảm còn một phần ba mươi.
:::

Hãy so với Chương 2. Khi chảy êm và $\dot V$ như nhau, đó là luỹ thừa bốn. Khi chảy rối, bề ngang còn quan trọng hơn nữa.

::: example ex:pum-four-pipes (Bốn cái ống cho một dòng)
Một trang trại cần mỗi giờ 10 m³ nước, ngày và đêm, qua 1 km ống thép mới có $k_\mathrm{s} = 0{,}046$ mm. Đất bằng phẳng. Bơm cùng động cơ của nó biến 65 % điện năng thành áp suất. Công suất là $P = \dot V\,\Delta p/0{,}65$.

| $d$, mm | $\bar u$, m/s | Re | $f$ | $\Delta p$, bar | $P$, W | kWh trong một năm |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | 1,41 | 70 000 | 0,0228 | 4,5 | 1940 | 17 000 |
| 63 | 0,89 | 56 000 | 0,0229 | 1,4 | 610 | 5400 |
| 80 | 0,55 | 44 000 | 0,0233 | 0,44 | 190 | 1700 |
| 100 | 0,35 | 35 000 | 0,0239 | 0,15 | 64 | 560 |

*Nhìn lại.* Hệ số ma sát gần như nhau ở cả bốn hàng. Luỹ thừa năm làm hết mọi việc. Vậy 17 000 kWh kia đi đâu? Một phần ba mất trong bơm và động cơ. Ma sát trong ống biến 11 000 kWh còn lại thành nhiệt, và nhiệt ấy làm nước ấm lên một phần mười độ.
:::

::: figure fig:pum-price-of-a-pipe {fig=t2-06-price-of-a-pipe width=1}
Bốn cái ống tốn bao nhiêu trong một năm. Tiền mua ống trải ra nhiều năm, và ống rộng đắt hơn. Ma sát thì phải trả từng giờ, và ống hẹp tốn hơn. Tổng thấp nhất nằm ở giữa. Giá cả là bịa ra.
:::

Vậy sao không lấy luôn ống rộng nhất? Vì bản thân ống cũng tốn tiền: thép và công đào đất. Ống rộng trả một lần, ống hẹp trả từng giờ (@fig:pum-price-of-a-pipe). Gần điểm thấp nhất, tổng khá bằng phẳng, nên 80 hay 90 mm ở đây không khác nhau mấy. Nhưng hãy xem phía bên trái dốc đến đâu. *Nếu không chắc, hãy lấy ống rộng hơn.*

## Khuỷu ống và van {#sec:pum-bends}

::: figure fig:pum-bends-and-valves {fig=t2-06-bends-and-valves width=1}
Mỗi chi tiết lấy đi áp suất bằng một đoạn ống thẳng. Các chiều dài tính bằng số lần bề ngang của ống, từ các con số của một sổ tay với $f = 0{,}02$.
:::

Khuỷu ống, van và chỗ cuối ống cũng có giá của chúng. Dòng chảy rời thành ống, quay lại trong một xoáy, rồi phải sắp lại cho có trật tự. Với mỗi chi tiết, sổ tay cho một con số $K$, và tổn thất là $K\bar u^2/2g$. Khuỷu gấp có 0,9; van cửa mở hết có 0,2; van cầu mở hết có 10; và chỗ đổ ra bể có 1 [@epanet2020]. Nghĩ bằng mét ống thì dễ hơn. Với $f = 0{,}02$, tổn thất $K$ bằng một đoạn ống dài $K/0{,}02$ lần bề ngang. Khuỷu gấp là 45 lần bề ngang, van cầu là 500 (@fig:pum-bends-and-valves). Trong ống 25 mm, một van như thế dài bằng 12 m ống.

Với một ống dài đi qua đồng, bạn có thể quên các khuỷu. Trong một cỗ máy nhỏ đầy khuỷu, chúng gần như là tất cả.

::: check chk:one-chart-two
1. Một ống 100 mm được thay bằng ống 80 mm cho cùng lưu lượng, với cùng $f$. Ma sát tăng bao nhiêu lần?
2. Một ống nằm ngang lúc đầu có dầu chảy êm, về sau có nước chảy rối. Trong trường hợp nào thì lưu lượng gấp đôi cần áp suất gấp bốn?
3. Một ống 20 mm có 6 m ống thẳng, bốn khuỷu gấp và một van cầu mở hết. Trong ba thứ ấy, thứ nào lấy đi nhiều nhất? Lấy $f = 0{,}02$.
:::
