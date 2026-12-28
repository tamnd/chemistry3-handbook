---
title: Êm hay rối
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/02-smooth-or-wild.md
source_hash: 3550d420
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy mở vòi nước một chút. Một thanh nước trong veo chảy xuống, như thể bằng thuỷ tinh. Mở thêm nữa, thanh nước sần sùi và kêu to. Vẫn là nước ấy. Cái gì đã thay đổi?

## Một sợi màu {#sec:cnv-thread}

Năm 1880, Osborne Reynolds đặt một ống thuỷ tinh vào một cái bể dài có thành kính. Miệng ống loe rộng như kèn trumpet. Qua một ống mảnh, ông cho một sợi nước màu chảy vào miệng ống, rồi mở dần cái van ở đầu kia, từng nấc một [@reynolds1883].

::: figure fig:cnv-history-reynolds {fig=t2-05-history-reynolds width=1}
Cái bể của Reynolds trong bài viết năm 1883 của ông, chúng tôi vẽ theo lời ông tả. Bể dài 6 ft, ống dài 4 ft 6 in, và ống lớn nhất rộng khoảng một inch. Bể đứng cao khoảng 7 ft trên sàn, và người quan sát nhìn từ một cái sàn cao. (1 ft là khoảng 30 cm, 1 in là khoảng 2,5 cm.)
:::

Khi nước chảy chậm, sợi màu đi suốt ống thành một đường thẳng. Rồi ở một tốc độ nhất định, và luôn cách miệng ống một đoạn, sợi màu bỗng vỡ tung. Màu lan đầy ống. Dưới ánh sáng của tia lửa điện, ông thấy đám màu là vô số cuộn xoắn. Chúng ta gọi những cuộn ấy là *xoáy*.

Ông thử ba cỡ ống và nước ở nhiều nhiệt độ. Ống hẹp bằng một nửa thì sợi màu vỡ ở tốc độ gấp đôi. Nước ấm thì vỡ ở tốc độ thấp hơn nước lạnh. Chỉ một cách ghép tốc độ, bề ngang và độ nhớt đã xếp được mọi trường hợp vào đúng chỗ (@fig:cnv-dye-thread).

::: figure fig:cnv-dye-thread {fig=t2-05-dye-thread width=1 interactive=cnv-dye-thread}
Sợi màu trong ống với bốn số Reynolds. Hai ống đầu chảy êm. Ở ống thứ ba, sợi màu lúc vỡ lúc không, và ở ống thứ tư, nó tan mất sau một đoạn ngắn. Các cuộn xoắn được vẽ theo một quy tắc có yếu tố ngẫu nhiên với hạt giống cố định, chúng không phải nghiệm của các phương trình dòng chảy. Trên màn hình, một thanh trượt thay đổi tốc độ.
:::

## Con số phân loại chúng {#sec:cnv-reynolds}

Trong ống có hai thứ chống lại nhau. Dòng chảy mang động lượng của nó đi theo. Độ nhớt thì trao động lượng cho những lớp chậm ở thành ống, và cứ thế san phẳng mọi cuộn xoắn nhỏ. Hãy so hai thứ ấy như một cuộc đua giữa hai khoảng thời gian, theo cách của Chương 1.

Một cuộn xoắn theo dòng đi hết bề ngang ống trong khoảng $L/u$. Độ nhớt san phẳng nó trong khoảng $L^2/(\eta/\rho)$. Ở đây $\eta/\rho$ là độ nhớt chia cho khối lượng riêng. Nó có đơn vị m²/s, và nó làm cho động lượng điều mà $D$ làm cho phân tử. Tỉ số của hai khoảng thời gian là một con số thuần tuý.

::: definition def:cnv-reynolds (Số Reynolds) {lean="none: một định nghĩa"}
**Số Reynolds** của một dòng chảy có tốc độ $u$ và độ dài $L$ là
$$ \mathrm{Re} = \frac{\rho u L}{\eta} . $$ {#eq:cnv-reynolds}
Với ống, $u$ là tốc độ trung bình $\bar u$ và $L$ là đường kính trong $d$.
:::

Nói bằng một câu: $\mathrm{Re}$ cho biết độ nhớt chậm hơn dòng chảy bao nhiêu lần. Khi nó nhỏ, cuộn xoắn nào cũng tắt trước khi kịp đi tiếp. Khi nó lớn, các cuộn xoắn sống lâu, bị kéo dài và vỡ thành những cuộn mới. Khi ấy ta có **dòng chảy rối**. Loại kia, trong đó lớp này trượt trên lớp kia, là dòng chảy êm hay *chảy tầng* của Chương 2.

Với ống tròn, các ranh giới là như sau:

| $\mathrm{Re}$ trong ống | Dòng chảy |
| --- | --- |
| dưới khoảng 2100 | êm, nhiễu nào rồi cũng tắt |
| 2100 đến 4000 | lúc thế này, lúc thế kia |
| trên khoảng 4000 | rối, trong mọi ống thông thường |

Các ranh giới này do đo mà có. Ranh giới dưới thì chắc chắn. Ranh giới trên phụ thuộc vào sự cẩn thận. Năm 1914, Stanton và Pannell cho không khí và nước chạy qua một cái ống 3,6 mm. Với miệng ống thông thường, dòng có thể giữ êm đến khoảng 3000. Với miệng loe như cái chuông, nó giữ êm đến 16 000 [@stantonpannell1914]. Vậy ở trên 2100, dòng chảy êm giống như cây bút chì đứng trên đầu nhọn. Nó có thể đứng, nhưng chạm nhẹ là đổ.

::: example ex:cnv-tap (Nước trong vòi)
Nước lạnh chảy 0,50 m/s qua một cái ống 15 mm. Dòng này có êm không?
$$ \mathrm{Re} = \frac{\qty{998}{kg/m^3}\times\qty{0.50}{m/s}\times\qty{0.015}{m}}{\qty{1.00e-3}{Pa.s}} = \qty{7500}{} . $$
Nó rối. Dòng trở nên êm khi tốc độ xuống dưới 0,14 m/s. Đó là một cái vòi cho 1,5 L trong một phút.

*Nhìn lại.* Với nước 20 °C, con số này gần bằng "tốc độ tính bằng m/s nhân đường kính tính bằng mm nhân 1000". Nhờ quy tắc ấy bạn tính nhẩm được: 0,5 nhân 15 là 7,5.
:::

::: figure fig:cnv-re-from-body-to-ship {fig=t2-05-re-from-body-to-ship width=1}
Số Reynolds từ con vi khuẩn đến con tàu, trên một trục chia theo luỹ thừa của mười. Vòi nước là ví dụ của chúng tôi, các giá trị khác là giá trị điển hình lấy từ một danh sách [@wikipediareynoldsnumber2026]. Với một vật ở trong chất lưu, $L$ là chiều dài của vật, nên các ranh giới của ống không áp dụng ở đó.
:::

## Hai đường phân bố {#sec:cnv-profiles}

Trong dòng chảy êm, tốc độ trên mặt cắt của ống là một parabol, và ở chính giữa nhanh gấp đôi trung bình (Chương 2). Trong dòng chảy rối, các xoáy mang nước nhanh ra thành ống và mang nước chậm vào giữa. Vì thế đường phân bố bẹt ra, và gần như toàn bộ sự thay đổi dồn vào một lớp mỏng ở sát thành (@fig:cnv-two-profiles).

::: figure fig:cnv-two-profiles {fig=t2-05-two-profiles width=1}
Tốc độ trên mặt cắt của ống, hai trường hợp có cùng tốc độ trung bình. Do tính ra. Dòng chảy êm là một parabol. Dòng chảy rối ứng với số Reynolds 20 000, theo cùng mô hình như ở @fig:cnv-film-as-if.
:::

Các phép đo năm 1914 cho thấy điều đó bằng một con số, là tốc độ trung bình chia cho tốc độ ở chính giữa. Ở $\mathrm{Re}$ = 2500, nó là 0,5, đúng như parabol nói. Ở 70 000, nó là 0,81 [@stantonpannell1914]. Trung bình đã lại gần giá trị ở giữa, vì đường phân bố bẹt hơn.

## Lớp yên tĩnh {#sec:cnv-quiet-layer}

Xoáy không thể đi xuyên qua vách. Với cỡ nguyên vẹn của mình, nó còn không đến gần vách được, vì nó cần chỗ để quay. Vì thế sát vách luôn có một lớp mà ở đó độ nhớt thắng, kể cả trong dòng chảy rối nhất (@fig:cnv-quiet-layer).

::: figure fig:cnv-quiet-layer {fig=t2-05-quiet-layer width=1}
Các xoáy ở gần vách. Càng gần vách, xoáy càng nhỏ, và trong một phần mười milimét dưới cùng thì gần như không có xoáy nào. Nhiệt phải đi qua lớp này từ phân tử sang phân tử. Hình vẽ bằng tay, theo tỉ lệ của cái ống trong chương này.
:::

Với cái ống 25 mm của chúng ta và $\mathrm{Re}$ = 20 000, lớp này dày 0,1 mm đến 0,15 mm. Đó là bề dày của một tờ giấy, hay hai tờ. Với nhiệt, đó là cái cửa hẹp mà thứ gì cũng phải đi qua. Ở giữa ống, một cái xoáy mang nhiệt qua một milimét trong vài phần trăm giây. Qua nước đứng yên, đồng hồ của Chương 1, với nhiệt thay cho đường, cần 3,5 s cho cùng quãng đường.

Giờ thì bạn nói được một dòng nhanh hơn làm gì. Nó không làm cho nước dẫn nhiệt tốt hơn. Các xoáy của nó đến gần vách hơn, và lớp yên tĩnh mỏng đi.

::: figure fig:cnv-thinner-with-speed {fig=t2-05-thinner-with-speed width=1}
Màng đối với nhiệt trong ống 25 mm với nước 20 °C, tính bằng @eq:cnv-pipe của mục sau. Tốc độ gấp đôi làm màng mỏng đi 1,7 lần.
:::

Tốc độ gấp đôi chỉ cho gấp 1,7 lần nhiệt, mà bơm thì phải đẩy mạnh hơn nhiều (Chương 6). Vì thế chẳng ai cho dòng chảy nhanh hết mức có thể.

::: check chk:smooth-or-wild
1. Dầu có $\rho$ = 900 kg/m³ và $\eta$ = 0,090 Pa s chảy 1,0 m/s trong ống 50 mm. Đó là dòng chảy nào?
2. Nước trong ống ấm lên, và độ nhớt của nó giảm còn một nửa. Tốc độ giữ nguyên. $\mathrm{Re}$ thay đổi thế nào?
3. Trong một cái ống, tốc độ ở giữa gấp 1,9 lần trung bình. Êm hay rối?
4. Vì sao nước ở sát vách không chuyển động, dù dòng chảy rối?
:::
