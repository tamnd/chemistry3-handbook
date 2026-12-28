---
title: Vết cắn
source: content/P5-molecular-spectroscopy/13-air-and-stars/03-the-bite.md
source_hash: 7256441e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba màu, ba độ cao {#sec:sky-three-heights}

Hãy nghĩ đến sương mù dày. Trong đó bạn thấy người bạn ở bên cạnh, nhưng không thấy ngôi nhà bên kia đường. Ở chỗ ngôi nhà bạn thấy gì? Sương mù, và đó là lớp sương ở trước mặt bạn vài bước. Sương ở phía sau cũng có đó, nhưng ánh sáng của nó không đến được bạn.

Một vệ tinh nhìn xuống ở 667 cm⁻¹ là nhìn vào sương mù. Ở 900 nó nhìn qua không khí trong (@fig:sky-where-from).

::: figure fig:sky-where-from {fig=p5-13-where-does-this-light-come-from width=1}
Ba chỗ của phổ, và ba độ cao. Trái, ánh sáng nhiệt phía trên một ngày trung bình, tính ra bằng mô hình nhỏ của chúng tôi. Giữa, cột không khí, với độ cao mà từ đó mỗi màu thoát ra. Phải, các phân tử làm gì ở đó. Những phân tử ở cao hơn nằm trong không khí lạnh hơn.
:::

Ở 900 cm⁻¹ ánh sáng của mặt đất thoát ra được, và vệ tinh thấy 288 K. Ở 727, trên sườn của dải, mặt đất bị che. Ánh sáng đến từ không khí ở khoảng 7 km, nơi có 243 K. Ở 667 sương mù dày đến mức bạn chỉ thấy mép trên cùng của nó, ở độ cao hơn 20 km, với 220 K. Đó là một phổ, nhưng mỗi mẩu của nó đến từ một tầng khác của ngôi nhà. *Phổ là một nhiệt kế có nhiều độ cao.*

## Nhận, chia, phát {#sec:sky-taken-shared-sent}

Chuyện gì xảy ra với một gói 667 cm⁻¹ rời mặt đất? Nó không đi được xa. Trong mô hình của chúng tôi, sau bốn mét thì một nửa số gói như thế đã gặp một phân tử carbon dioxide. Phân tử nhận lấy gói và uốn.

Bây giờ đến bước quyết định mọi thứ. Phân tử có thể phát gói ấy đi trở lại. Nhưng nó có láng giềng. Từ lâu trước đó một láng giềng đã va vào nó, rồi một láng giềng nữa, hàng tỉ lần trong một giây. Một trong những cú va ấy lấy mất cái gói và biến nó thành chuyển động. Dao động uốn chấm dứt, và không khí ấm lên một chút xíu (@fig:sky-steps).

Còn chiều ngược lại? Trong không khí 250 K lúc nào cũng có một số phân tử carbon dioxide đang uốn, vì một cú va mạnh đã làm chúng uốn. Có bao nhiêu thì chỉ thừa số Boltzmann cho biết: *nhiệt độ của không khí*. Một ít trong số đó mất gói dưới dạng ánh sáng trước khi một cú va lấy lại. Ánh sáng này đi về mọi hướng, và nó không biết gì về ánh sáng đã đi vào.

::: figure fig:sky-steps {fig=p5-13-photon-goes-up-in-steps width=1}
Một gói trên đường đi. Phân tử nhận nó, một láng giềng được nó dưới dạng chuyển động, và ở đâu đó một phân tử khác được một cú va nâng lên rồi phát ra một gói mới, lên trên, xuống dưới hay sang bên.
:::

Vậy không có gì bị ném trở lại. Mỗi lớp nhận những gì đến, và mỗi lớp phát ra những gì hợp với nhiệt độ của chính nó. Lớp ấm phát nhiều hơn, lớp lạnh phát ít hơn. Đó lại là định luật của mục đầu tiên, thêm một điều: chất khí chỉ làm thế ở những chỗ mà nó cũng nhận.

## Sương mù sâu bao nhiêu? {#sec:sky-depth}

"Mép trên cùng của sương mù" là một câu hay, nhưng mép ấy ở đâu? Bạn cần một con số cho biết còn bao nhiêu chất khí chắn đường. Chương 1 đã cho mỗi phân tử một cái bóng $\sigma$ cho mỗi màu, và ánh sáng đi qua một ống có $n$ phân tử trong mỗi đơn vị thể tích thì giảm theo $\mathrm{e}^{-n\sigma l}$. Trong không khí $n$ thay đổi theo độ cao, nên bạn cộng từng mẩu một.

::: definition def:sky-optical-depth (Độ sâu quang học) {lean="none: một định nghĩa"}
**Độ sâu quang học** $\tau$ của một chỗ trong không khí, cho một màu, là tổng của mọi cái bóng trên đường từ đó thẳng lên vũ trụ:
$$ \tau(z) = \int_z^\infty n\,\sigma\,\mathrm{d}z' . $$ {#eq:sky-optical-depth}
Trong số ánh sáng bắt đầu từ đó đi lên, phần $\mathrm{e}^{-\tau}$ đến được vũ trụ.
:::

Ở trên cùng của không khí, $\tau$ bằng 0. Nó lớn lên khi bạn đi xuống. Ở chỗ nó bằng 1, cứ 100 gói thì 37 gói thoát ra. Ở chỗ nó bằng 3 thì chỉ còn 5.

::: law law:sky-light-leaves-from-depth-one (Ánh sáng rời đi từ độ sâu bằng một) {evidence=lab:sky-bite-from-space lean="none: phần dẫn ra nằm trong bài"}
Nhìn từ vũ trụ, ở mỗi màu một chất khí phát sáng chủ yếu từ quanh độ cao mà ở đó độ sâu quang học của nó bằng một. Nhiệt độ sáng vào khoảng nhiệt độ của không khí ở đó. Nếu độ sâu quang học nhỏ hơn một cho đến tận dưới cùng, ta nhìn thấy mặt đất.
:::

::: derivation der:sky-depth-one (Vì sao là một?) {lean="none: giá trị lớn nhất của một hàm đơn giản"}
Một lớp mỏng gửi bao nhiêu ánh sáng ra vũ trụ? Cần hai thứ: những phân tử phát ra ánh sáng, và một con đường thông.

*Những phân tử phát ra.* Một lớp dày $\mathrm{d}z$ có cái bóng $n\sigma\,\mathrm{d}z$. Nó nhận thế nào thì phát thế ấy.

*Một con đường thông.* Từ đó phần $\mathrm{e}^{-\tau}$ thoát ra ngoài.

*Cả hai cùng lúc.* Lớp này góp $n\sigma\,\mathrm{e}^{-\tau}\,\mathrm{d}z$. Ở trên cao, con đường thông thoáng, nhưng gần như không có ai ở đó. Ở dưới sâu có nhiều phân tử phát ra, nhưng không gì thoát được. Ở giữa phải có một độ cao tốt nhất.

*Ở đâu?* Trong không khí, chất khí loãng dần theo những thừa số đều nhau, $n = n_0\,\mathrm{e}^{-z/H}$. Khi đó $\tau = n\sigma H$: thứ nằm trên đầu bạn bằng thứ có quanh bạn, nhân với $H$. Vậy $n\sigma = \tau/H$, và lớp này góp
$$ \frac{1}{H}\;\tau\,\mathrm{e}^{-\tau}\,\mathrm{d}z . $$ {#eq:sky-best-height}
Hàm $\tau\mathrm{e}^{-\tau}$ bằng 0 ở $\tau = 0$, gần bằng 0 khi $\tau$ lớn, và độ dốc $(1-\tau)\,\mathrm{e}^{-\tau}$ của nó bằng 0 ở $\tau = 1$. Độ cao tốt nhất nằm ở đó. $H$ chỉ là một thừa số đứng trước, và độ mạnh của dải cũng như lượng chất khí cũng thế. Chúng dời độ cao, nhưng không dời số một.

*Còn trong không khí thật?* Ở đó, trên sườn của các vạch, $\sigma$ lớn theo áp suất, vì các cuộc gặp làm vạch rộng ra (Chương 10). Khi đó $\tau$ giảm theo độ cao nhanh gấp đôi. Phép tính chạy y như vậy, với $H/2$ thay cho $H$, và độ cao tốt nhất lại ở $\tau = 1$.
:::

::: figure fig:sky-last-stop {fig=p5-13-last-stop width=1}
Ánh sáng đến từ độ cao nào? Đường cong cho thấy mỗi lớp góp bao nhiêu ở 727 cm⁻¹, tính ra bằng mô hình nhỏ của chúng tôi. Giá trị lớn nhất ở 7,3 km. Chỗ có $\tau = 1$ nằm gần đó, ở 6,9 km. Hai chỗ không trùng nhau, vì càng lên cao không khí càng lạnh và nó không loãng dần theo những thừa số đều nhau. Ở phía trên, ít phân tử phát ra, còn từ phía dưới thì ít ánh sáng thoát ra. Phần đáng kể dày khoảng 9 km, nên "độ cao" là một từ nói tròn.
:::

Chúng ta sẽ gọi độ cao này là *trạm cuối*. Hãy nghĩ đến một gói được chuyền từ tầng này sang tầng khác. Ở trạm cuối nó xuống xe và không bị bắt lại nữa. Hình ảnh này có một giới hạn, và @fig:sky-last-stop cho thấy điều đó: trạm cuối là một khoảng độ cao rộng chứ không phải một đường kẻ. Một cột cũng có nhiều màu, và mỗi màu có trạm cuối của riêng nó. Vậy con số 227 K của cột chúng ta là trung bình của những độ cao ấm và lạnh, và không một nhiệt kế ở một độ cao nào phải chỉ đúng con số ấy.

## Vì sao trên cao lại lạnh? {#sec:sky-cold-up-there}

Còn thiếu một mẩu. Trạm cuối cao hơn chỉ có nghĩa là ít ánh sáng hơn nếu trên đó lạnh hơn. Đúng là lạnh hơn, và lí do không phải là carbon dioxide. Không khí bay lên thì nở ra, đẩy các láng giềng ra xa và trả giá bằng nhiệt của chính nó. Tính trung bình ở phần thấp của không khí, nó mất 6,5 độ cho mỗi kilômét [@noaa1976]. Điều này kéo dài đến khoảng 11 km. Sau đó nhiệt độ đứng ở 217 K, và cao hơn 20 km thì nó lại tăng, vì ở đó ozone bắt lấy ánh sáng của Mặt Trời (@fig:sky-height-cold).

::: figure fig:sky-height-cold {fig=p5-13-height-sets-the-cold width=1}
Nhiệt độ của một ngày trung bình theo độ cao [@noaa1976], với ba trạm cuối của mô hình chúng tôi cho 420 ppm: 900, 727 và 667 cm⁻¹.
:::

Vậy đây là toàn bộ câu chuyện của vết cắn trong một hơi. Ở 667 cm⁻¹ carbon dioxide bắt lấy ánh sáng của mặt đất. Thứ thoát ra được thì đến từ trên cao. Trên cao thì lạnh. Không khí lạnh phát ra ít ánh sáng.

Nếu không khí có cùng một nhiệt độ ở mọi độ cao, thì sẽ không có vết cắn, dù bạn cho vào bao nhiêu chất khí. Trên Trái Đất có một nơi mà bạn gần như nhìn thấy điều đó.

## Nơi vết cắn biến mất {#sec:sky-bite-is-gone}

Vùng băng cao của Nam Cực vào đầu tháng 9: Mặt Trời đã đi vắng nhiều tháng và mới trở lại chừng hai tuần, thấp sát mặt băng. Mặt đất vẫn lạnh như không khí ở tít trên cao. Vệ tinh thứ hai của cặp bay qua đó, và AIRS cũng vậy (@fig:sky-bite-gone).

::: figure fig:sky-bite-gone {fig=p5-13-where-the-bite-turns-round width=1}
Ba nơi, mỗi nơi mười ba cột, đổi thành nhiệt độ. Trên nước Nga vết cắn sâu 56 độ, trên tuyết của Canada 38 độ. Trên băng Nam Cực (79,9° N, 125,6° Đ) thì không có. Chấm rỗng: điền vào bằng một phép tính. Các cột của nơi thứ ba có mép hơi khác [@chen2026prefire].
:::

Cả mười ba con số nằm giữa 205 và 211 K. Ở đó cũng có carbon dioxide, nhiều như ở mọi nơi. Nó bắt lấy ánh sáng của mặt đất ở 667 như ở mọi nơi. Nhưng thứ mà nó phát ra thay vào cũng mạnh đúng như thế. Nếu chỉ có phổ này, bạn không thể nói rằng không khí có carbon dioxide. *Vết cắn không cho thấy chất khí. Nó cho thấy chất khí cùng với một hiệu nhiệt độ.* Đó là bằng chứng tốt nhất rằng không ai giữ một cái nắp trên đó.

## Không có nắp, không có lọ {#sec:sky-no-lid}

"Khí nhà kính ném nhiệt trở lại." Bạn đọc câu ấy trên báo và thấy nó trong các hình vẽ: một lớp, và những mũi tên bật ra khỏi đó. Sau mục này bạn nói được nó sai ở đâu. Không có gì bật lại, và không có lớp nào cả. Chất khí có trong toàn bộ không khí, và tầng nào cũng nhận và phát (@fig:sky-not-a-lid).

::: figure fig:sky-not-a-lid {fig=p5-13-not-a-lid width=1}
Trái, đã gạch bỏ: một cái nắp ném nhiệt trở lại. Phải: các tầng không khí. Tầng nào cũng nhận từ các láng giềng và phát về cả hai phía, và chỉ tầng cuối cùng là nhìn thấy được từ vũ trụ.
:::

*Còn màn trình diễn với hai cái lọ?* Trong phim bạn thấy hai cái lọ dưới một ngọn đèn, một lọ có nhiều carbon dioxide, và hai nhiệt kế. Một lọ ấm hơn. Cuốn sách này không bảo bạn đi làm việc đó. Ánh sáng của ngọn đèn không phải là ánh sáng của Trái Đất. Tự thuỷ tinh đã chặn ánh sáng nhiệt. Và carbon dioxide nặng hơn không khí và chuyển nhiệt theo một cách khác. Paul Wagoner và hai đồng nghiệp đã xem xét loại trình diễn này và đặt cho bài báo của mình cái tên "Climate change in a shoebox: Right result, wrong physics" (Biến đổi khí hậu trong hộp giày: kết quả đúng, vật lí sai) [@wagoner2010]. Một cái lọ không có tầng lạnh nào ở trên cao. Vì thế nó không cho thấy được điều mà mục này nói đến.

::: check chk:sky-explain-the-bite
@fig:sky-check-sentences có bốn câu về vết cắn.

1. Những câu nào đúng?
2. Mỗi câu còn lại sai ở đâu? Hãy nói trong một dòng.
3. Có một câu đúng trên nước Nga và sai trên Nam Cực. Đó là câu nào?
:::

::: figure fig:sky-check-sentences {fig=p5-13-check-explain-the-bite width=1}
Cho @chk:sky-explain-the-bite. Bốn người giải thích vết cắn.
:::
