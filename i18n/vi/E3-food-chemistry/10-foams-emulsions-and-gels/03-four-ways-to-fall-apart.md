---
title: Bốn cách tan rã
source: content/E3-food-chemistry/10-foams-emulsions-and-gels/03-four-ways-to-fall-apart.md
source_hash: 62f8b004
translator: agent:vi-2026-12
reviewed_by: ""
---

Sữa vừa vắt để qua đêm thì có một lớp váng kem. Nước xốt dầu giấm tách lớp sau một phút. Mayonnaise mà có người khuấy lâu quá thì loãng ra, và dầu đọng ở trên. Trường hợp nào người ta cũng nói là nhũ tương "bị vỡ". Nhưng chuyện xảy ra không phải là một, và cách chữa cũng không giống nhau.

::: figure fig:yol-four-ways {fig=e3-10-four-ways-to-fall-apart width=1}
Bốn cách kết thúc của một nhũ tương. Nổi lên: các giọt đi lên, giọt nào đi giọt ấy. Dính: chúng bám vào nhau thành chùm, vỏ vẫn nguyên. Nhập lại: hai giọt thành một. Nuôi: giọt nhỏ co lại và giọt lớn to ra, mà không giọt nào chạm giọt nào.
:::

Đây là bốn cách, kèm tên gọi mà bạn gặp trong những cuốn sách khác: *sự nổi váng*, *sự tạo bông*, *sự hợp nhất giọt* và *sự chín Ostwald* [@wikipediaemulsion2026].

## Nổi lên {#sec:yol-rise}

Chất béo nhẹ hơn nước, nên giọt chất béo đi lên. Nhanh đến đâu? Với một quả cầu đi chậm trong chất lỏng, bạn đã biết lực cản theo Stokes (@law:vsc-stokes). Lực nâng đẩy lên, lực cản giữ lại, và chẳng mấy chốc hai lực bằng nhau. Tập T2 dùng nó cho những hạt chìm xuống. Giọt nổi lên thì vẫn là phép tính ấy, chỉ đổi dấu.

::: law law:yol-creaming (Một giọt nổi lên nhanh đến đâu) {lean="none: suy ra từ định luật Stokes, mà định luật ấy lấy từ một nguồn"}
Một giọt riêng lẻ có bán kính $r$ nổi lên trong chất lỏng đứng yên với tốc độ
$$ v = \frac{2 r^2\,\Delta\varrho\,g}{9\eta} , $$ {#eq:yol-creaming}
trong đó $\Delta\varrho$ là hiệu của hai khối lượng riêng và $\eta$ là độ nhớt của chất lỏng ở ngoài. Viết theo đường kính thì $v = d^2\Delta\varrho\,g/(18\eta)$. Định luật đúng cho một giọt ở xa mọi giọt khác.
:::

Hãy nhìn vào số mũ hai. *Cỡ bằng một nửa, tốc độ bằng một phần tư.* Cỡ bằng một phần mười, tốc độ bằng một phần trăm.

::: example ex:yol-rise (Một giờ trong nước đứng yên)
Dầu nhẹ hơn nước 80 kg/m³, và nước có $\eta = 1{,}0$ mPa s. Các giọt 1, 3 và 10 µm nổi lên được bao xa trong một giờ?

Với 3 µm:
$$ v = \frac{(3\times10^{-6})^2 \times 80 \times \qty{9.81}{}}{18\times \qty{1.0e-3}{}}\ \text{m/s} = \qty{3.9e-7}{}\ \text{m/s} . $$
Nhân với 3600 s thì được 1,4 mm, tức 0,14 cm.

| Đường kính | Quãng đường trong một giờ | Quãng đường trong một ngày |
| --- | --- | --- |
| 1 µm | 0,016 cm | 0,38 cm |
| 3 µm | 0,14 cm | 3,4 cm |
| 10 µm | 1,6 cm | 38 cm |

*Điều này nghĩa là gì.* Trong một chiếc cốc cao 8 cm, các giọt 10 µm lên đến mặt sau 5 giờ. Các giọt 1 µm cần ba tuần. Những giọt 1 mm mà cái nĩa tạo ra thì chỉ vài giây là lên đến nơi, và với chúng định luật Stokes không còn đúng nữa.
:::

::: figure fig:yol-rise-size {fig=e3-10-rise-against-size width=1}
Quãng đường một giọt dầu nổi lên trong một giờ trong nước đứng yên, tính bằng @eq:yol-creaming. Cả hai thang đều đi từng bước mười lần. Đường này dốc gấp đôi đường trong @fig:yol-area-size: to hơn mười lần thì nhanh hơn một trăm lần.
:::

::: figure fig:yol-drop-rises {fig=e3-10-drop-that-rises width=1 interactive=drop-that-rises}
Độ cao của một giọt trong chiếc cốc 8 cm theo thời gian, cho ba cỡ, là kết quả tính. Trong hình động, bạn đặt cỡ giọt và độ sánh của chất lỏng. Trước khi kéo con trượt, hãy nói xem giọt to gấp đôi lên đến mặt sớm hơn bao nhiêu lần.
:::

Công thức cho thấy ba việc có thể làm. Làm các giọt nhỏ đi. Làm chất lỏng bên ngoài sánh hơn, chẳng hạn bằng tinh bột hoặc một loại gôm. Hoặc đưa hai khối lượng riêng lại gần nhau hơn. Cách thứ nhất giúp nhiều nhất, vì nó được tính hai lần.

Nổi lên thì không làm hại các giọt. Lật chai vài lần là lớp váng kem lại phân tán đều.

## Dính {#sec:yol-stick}

Các giọt chạm nhau có thể bám vào nhau mà vỏ vẫn nguyên, như một chùm nho. Điện tích giữ chúng xa nhau có thể đã mất, vì có người cho thêm acid hoặc muối, hoặc vì một phân tử dài buộc hai giọt lại với nhau.

Một chùm không phải là một giọt lớn. Khuấy lên thì nó thường rời ra. Nhưng nó *nổi lên* như một vật lớn. Sữa tươi chưa xử lí cho thấy điều này. Theo @eq:yol-creaming, một giọt chất béo 3 đến 4 µm phải mất nhiều ngày mới đi hết chiều cao cái chai. Thật ra lớp váng kem đã ở trên sau 12 đến 24 giờ. Chất béo trong sữa bò tươi tụ lại thành chùm, và các chùm nổi lên nhanh hơn nhiều so với từng giọt [@wikipediamilk2026].

Vậy nếu một nhũ tương tách lớp nhanh hơn phép tính của bạn, hãy tìm các chùm.

## Nhập lại {#sec:yol-join}

::: definition def:yol-coalescence (Sự hợp nhất giọt) {lean="none: một định nghĩa"}
**Sự hợp nhất giọt** là điều xảy ra khi màng nước giữa hai giọt rách và phần bên trong của chúng chảy vào nhau thành một giọt.
:::

Trong bốn cách, chỉ ở cách này lớp vỏ mới vỡ. Và nó không tự quay ngược lại. Muốn có lại các giọt nhỏ, phải có người làm lại công việc của cái phới một lần nữa, và phải có đủ vỏ.

Các giọt nhập lại khi chúng bị ép vào nhau lâu, khi bị khuấy, khi vỏ mỏng, hoặc khi có tinh thể nước đá hay chất béo đâm qua vỏ. Ảnh bên phải của @fig:yol-micrograph cho thấy kết quả. Sau năm giờ khuấy chậm, giọt trung bình đã to từ 3,4 lên 7,9 µm [@serial2022]. Tính theo thể tích, đó là $(7{,}9/3{,}4)^3 \approx 13$ lần. Vậy trung bình cứ mười ba giọt thành một.

## Nuôi {#sec:yol-feed}

Cách cuối cùng lạ nhất, vì chẳng có gì chạm vào gì.

Một ranh giới cong ép lên phần bên trong nó, như lớp cao su của quả bóng bay ép lên không khí ở trong. Quả cầu càng nhỏ thì áp suất càng lớn.

::: law law:yol-pressure (Áp suất trong một giọt nhỏ) {lean="none: sự cân bằng lực trên nửa quả cầu, giải thích bằng lời ở dưới"}
Trong một giọt có bán kính $r$ và sức căng bề mặt $\gamma$ ở ranh giới, áp suất cao hơn bên ngoài một lượng
$$ \Delta p = \frac{2\gamma}{r} . $$ {#eq:yol-pressure}
Một bọt khí trong chất lỏng cũng như vậy.
:::

Bạn có thể thấy công thức từ đâu ra. Hãy cắt đôi giọt trong đầu. Dọc theo vành cắt dài $2\pi r$, ranh giới kéo với lực $2\pi r\gamma$ và giữ hai nửa lại với nhau. Áp suất đẩy chúng ra trên diện tích $\pi r^2$. Hai lực bằng nhau, nên $\Delta p = 2\gamma/r$.

::: example ex:yol-pressure (Căng như lốp xe?)
Một giọt dầu có đường kính 1 µm có lớp vỏ với $\gamma = 10$ mN/m, một con số tròn của chúng tôi. Áp suất bên trong là bao nhiêu?
$$ \Delta p = \frac{2\times\qty{0.010}{}\ \text{N/m}}{\qty{0.5e-6}{}\ \text{m}} = \qty{4.0e4}{}\ \text{Pa} = 40\ \text{kPa} . $$
Đó là hai phần năm áp suất không khí. Giọt 10 µm có một phần mười mức ấy, 4 kPa.

*Nhìn lại.* Kết quả còn cho biết vì sao khó dùng cái phới mà làm ra những giọt 1 µm đến thế. Một giọt chống lại việc bị kéo rời ra với một áp suất cỡ chừng ấy.
:::

Phân tử nào bị ép thì bỏ đi dễ hơn. Vậy dầu từ giọt nhỏ tan vào nước tốt hơn dầu từ giọt lớn một chút. Nó đi lang thang trong nước rồi vào ở trong một giọt lớn, nơi áp suất thấp hơn. Các giọt nhỏ co lại rồi mất hẳn, còn các giọt lớn thì to ra (@fig:yol-feeds). Wilhelm Ostwald mô tả điều này năm 1896 cho các tinh thể nhỏ và lớn [@wikipediaostwaldripening2026], và bạn đã gặp nó ở nước đá trong Chương 1 (@sec:jam-crystals).

::: figure fig:yol-feeds {fig=e3-10-small-feeds-large width=1}
Một giọt nhỏ nuôi một giọt lớn. Áp suất trong giọt nhỏ cao hơn, nên các phân tử của nó rời đi dễ hơn. Chúng đi qua nước, từng phân tử một. Không lớp vỏ nào bị rách.
:::

Trong mayonnaise, cách này không đáng kể lắm, vì chất béo của thức ăn hầu như không tan trong nước. Trong bọt thì nó đáng kể. Không khí tan được trong nước, nên các bọt khí nhỏ nuôi các bọt lớn chỉ trong vài phút đến vài giờ.

## Sữa trước và sau {#sec:yol-milk}

Sữa ở cửa hàng không có lớp váng kem, kể cả sau một tuần. Người ta đã làm gì với nó?

Người ta ép nó qua một khe hẹp dưới áp suất cao. Việc này gọi là *sự đồng nhất hoá*, và Auguste Gaulin đã trình bày một cái máy làm việc ấy ở Paris năm 1900. Nó xé các giọt chất béo. Từ cỡ trung bình 2 đến 4 µm, chúng xuống còn khoảng 0,4 µm [@wikipediamilk2026].

::: figure fig:yol-milk {fig=e3-10-milk-before-and-after width=1}
Chất béo trong sữa trước và sau khi ép, vẽ ở cùng một tỉ lệ. Lượng chất béo trong hai hình bằng nhau. Lớp vỏ cũ không đủ cho diện tích mới, và protein của sữa lấp vào chỗ trống. Trong không gian thật còn có nhiều giọt nhỏ hơn trên giấy: khoảng 420 giọt cho mỗi giọt lớn.
:::

Bây giờ hãy tính. Lấy chất béo nhẹ hơn phần sữa quanh nó 110 kg/m³, và độ nhớt 1,5 mPa s. Một giọt 3 µm nổi lên 3,1 cm trong một ngày. Một giọt 0,4 µm nổi lên nửa milimét. Và cũng chỗ chất béo ấy có diện tích gấp $3/0{,}4 = 7{,}5$ lần. Lớp vỏ cũ không phủ hết được. Casein và các protein khác của sữa đi vào những chỗ trần, và lớp vỏ mới không gom các giọt lại thành chùm. Vậy cả hai điều khiến kem nổi lên đều đã mất.

::: figure fig:yol-check-jar {fig=e3-10-check-which-jar width=1}
Dùng cho phần tự kiểm tra ở dưới. Bên trái là nhũ tương lúc đầu, rồi đến ba lọ của chính nhũ tương ấy, một thời gian sau khi có người đặt chúng xuống.
:::

::: check chk:yol-which-way
Hãy nhìn ba cái lọ của @fig:yol-check-jar. Lúc đầu cả ba đều là cùng một nhũ tương trắng.

1. Cách nào trong bốn cách đã xảy ra ở lọ A, ở lọ B và ở lọ C?
2. Với những lọ nào thì lật lọ vài lần sẽ có ích?
3. Trong lọ C, vài giọt *nhỏ hơn* so với lúc đầu, mà không giọt nào bị xé. Sao lại thế được?
:::

**Nhìn lại.** Nổi lên, dính, nhập lại, nuôi. Chỉ một trong bốn cách làm vỡ vỏ, và chỉ hai cách làm các giọt to ra. Trong sữa, phần lớn các giọt ở xa nhau. Trong mayonnaise thì không. Chuyện gì xảy ra khi không còn đường nào để nổi lên nữa?
