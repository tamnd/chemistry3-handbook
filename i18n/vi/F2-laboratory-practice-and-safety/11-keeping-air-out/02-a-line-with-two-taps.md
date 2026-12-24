---
title: Một đường ống có hai lối
source: content/F2-laboratory-practice-and-safety/11-keeping-air-out/02-a-line-with-two-taps.md
source_hash: e2b5d063
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhóm khách đến thăm một phòng thí nghiệm nghiên cứu. Sau tấm cửa kính có hai ống dài treo ngang, ống này trên ống kia, với một dãy khoá. Một cái bơm kêu ro ro. Chị hướng dẫn nói: "Trong một ống hầu như không có gì. Trong ống kia có một thứ không làm gì cả. Công việc ở đây cần cả hai." Chị ấy muốn nói gì? @fig:air-double-line cho thấy một bộ khung như thế. Tất cả những việc này là của người đã qua đào tạo. Khách chỉ nhìn, và mục này giải thích những gì có thể thấy ở đó.

## Lần theo dòng khí {#sec:air-double-line}

::: figure fig:air-double-line {fig=f2-11-double-line width=1}
Một đường ống đôi, vẽ để lấy ý. 1 bình nitơ, 2 ống khí, 3 ống chân không, 4 khoá, 5 bình phản ứng, 6 bẫy lạnh, 7 bơm, 8 bình sủi bọt.
:::

Dụng cụ này gọi là đường ống đôi. Trong @fig:air-double-line, hãy bắt đầu ở bình khí (1). Nitơ hoặc argon từ đó chảy vào ống dưới (2). Ống trên (3) dẫn đến một cái bơm (7), và bơm hút hết những gì có trong ống. Giữa hai ống và mỗi chiếc bình (5) có một cái khoá (4). Một đường ống có nhiều khoá, nên nhiều bình có thể treo vào đó cùng một lúc.

Mọi chuyện đều tuỳ ở các khoá. @fig:air-valve cho thấy một cái khoá ở ba vị trí của nó.

::: figure fig:air-valve {fig=f2-11-valve-two-ways width=1 interactive=tap-with-two-ways}
Một cái khoá, ba vị trí. Lối tô màu là lối đang mở. Không vị trí nào nối hai ống với nhau.
:::

Hãy nhìn hình bên phải trước. Bình được nối với ống khí. Ở hình bên trái, bình được nối với bơm. Ở giữa thì khoá đóng, và cái gì đang ở trong bình thì ở lại đó. Vậy người đứng ở đường ống không bao giờ mở bình ra với căn phòng. Không khí đi ra qua một ống, và nitơ đi vào qua ống kia.

## Một phần trăm, ba lần {#sec:air-three-times}

Bơm không lấy ra được hết. Cứ cho là nó để lại một phần trăm. Rồi nitơ làm đầy bình. Bây giờ bình lại đầy, nhưng chỉ một phần trăm khí trong đó là không khí cũ, và chỗ ấy đã trộn với nitơ. Khi bơm làm việc lần thứ hai, nó lấy đi 99 phần trong 100 phần của hỗn hợp này. Cái còn lại là một phần trăm của một phần trăm.

::: law law:air-fill-and-empty (Hút ra và làm đầy) {lean="none: tích của những thừa số bằng nhau"}
Người ta hút một chiếc bình cho đến khi còn lại phần $f$ của khí, rồi làm đầy nó bằng một khí sạch. Sau $n$ bước như thế, phần của khí ban đầu còn ở trong bình là
$$ f^{\,n}. $$ {#eq:air-fill-and-empty}
:::

::: example ex:air-three-times (Câu trả lời cho phần Dự đoán)
Mỗi lần còn lại một phần trăm, và người ta làm ba lần:
$$ \qty{0.01}{} \times \qty{0.01}{} \times \qty{0.01}{} = \qty{0.000001}{} . $$
Đó là một phần triệu. Lít không khí trong @ex:air-litre mang tới 8,4 mmol oxygen. Sau ba bước còn lại 8,4 nmol, tức là 8,4 phần triệu của một milimol. Với mẻ 1 mmol thì lượng ấy không còn đáng kể.
:::

Ở phần Dự đoán, bạn có nói một phần ba trăm không? Nếu có thì bạn đã cộng ở chỗ phải nhân. Mỗi bước lấy phần của nó từ cái mà bước trước để lại. Những lần tráng cốc ở Chương 5 cũng theo quy tắc ấy. @fig:air-fill-and-empty cho thấy đường đi xuống với ba cái bơm.

::: figure fig:air-fill-and-empty {fig=f2-11-fill-and-empty width=0.8 interactive=empty-and-fill}
Phần còn lại của lượng oxygen ban đầu. Từ vạch lưới này đến vạch lưới kế tiếp là ít đi một trăm lần.
:::

Hãy so các đường với nhau. Một cái bơm kém để lại 20 phần trăm, và cần chín bước mới tới một phần triệu. Một cái bơm tốt hơn để lại 1 phần trăm, và cần ba bước. Thêm bước thì bù được cho bơm kém.

Định luật nói về trường hợp tốt nhất. Nó chỉ tính không khí nằm trong khoảng trống của bình. Nó không biết gì về màng nước trên mặt thuỷ tinh, về không khí hoà tan trong chất lỏng, hay về một chỗ nối bị rò. Bạn đã gặp ba thứ ấy ở @fig:air-comes-in, và không có số bước nào chặn được một chỗ rò.

## Cánh cửa chỉ mở một chiều {#sec:air-bubbler}

Bây giờ bình đã đóng và đầy nitơ. Trông thật hoàn hảo. Thật ra thì nó nguy hiểm. Cứ cho là bình ấm lên, hoặc phản ứng sinh ra một khí. Áp suất tăng, mà khí không có chỗ nào để đi. Rồi mảnh yếu nhất sẽ vỡ, và không ai biết đó là mảnh nào.

Vậy một bộ dụng cụ giữ không khí ở ngoài thì vẫn phải cho khí ở trong thoát ra. Làm sao một cái lỗ cho khí ra mà không cho không khí vào? @fig:air-bubbler có câu trả lời.

::: figure fig:air-bubbler {fig=f2-11-bubbler width=0.8}
Một bình sủi bọt. (a) Khí từ đường ống đẩy qua lớp dầu và đi ra thành từng bọt. (b) Nếu không có khí chảy, dầu đóng lối đi lại.
:::

Một ống nhỏ có đầu nằm dưới mặt dầu. Khí chỉ phải đẩy xuống một xentimét dầu. Muốn thế, nó chỉ cần áp suất cao hơn áp suất trong phòng chưa đến 100 Pa, tức là một phần nghìn áp suất của không khí. Lối quay về thì đóng, vì dầu nằm giữa căn phòng và đường ống. Phòng an toàn của một trường đại học đòi mỗi đường ống loại này phải có một bình sủi bọt, để áp suất không thể tăng lên [@pennvacuum2026].

Những cái bọt còn nói cho cả nhóm biết một điều. Còn bọt thì khí đang chảy ra chứ không chảy vào.

## Cái bẫy lạnh hơn cả không khí {#sec:air-cold-trap}

Hãy nhìn số 6 trong @fig:air-double-line, ở giữa đường ống và bơm. Hơi của dung môi không được vào bơm. Chúng sẽ làm hỏng dầu của bơm, hoặc ra khỏi đầu kia của bơm mà vào căn phòng.

::: definition def:air-cold-trap (Bẫy lạnh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bẫy lạnh** là một bình lạnh đặt trên đường đi của khí. Hơi nào đông đặc hoặc hoá lỏng ở nhiệt độ của nó thì ở lại trong đó, phần còn lại đi tiếp.
:::

Nhiều cái bẫy đứng trong nitơ lỏng, thứ sôi ở −196 °C. Ở nhiệt độ này, hơi của mọi dung môi thường dùng đều đông lại trên thành bình. Nhưng ở đó còn một thứ khác cũng hoá lỏng. Hãy nhìn cái thang trong @fig:air-trap.

::: figure fig:air-trap {fig=f2-11-cold-trap width=1}
(a) Một bẫy lạnh, cắt dọc. Hơi gặp thành lạnh và ở lại. (b) Oxygen hoá lỏng ở −183 °C, mà nitơ lỏng còn lạnh hơn thế 13 độ [@nistfluids2026].
:::

Nếu không khí lọt vào đường ống, oxygen của nó hoá lỏng trong bẫy. Không ai định làm thế, và đó là một trong những chuyện tệ nhất có thể xảy ra ở đây. Oxygen lỏng có lẫn một chút dung môi có thể phản ứng hết trong một tiếng nổ. Ngay cả khi không có dung môi, nó cũng nguy hiểm, vì khi bẫy ấm lên thì nó lại thành khí. Một thìa cà phê oxygen lỏng, 5 mL, cho hơn 4 L khí. Năm 2021, một cái bẫy bằng thuỷ tinh trong phòng thí nghiệm của một trường đại học đã nổ như thế, vào cuối buổi làm việc, khi người ta bỏ nguồn lạnh ra khỏi nó [@northwesterntrap2021]. Cái gì đã có thể báo trước cho nhóm ấy? @fig:air-blue cho thấy.

::: figure fig:air-blue {fig=f2-11-blue-in-the-trap width=0.8}
Một dấu hiệu mà ai làm việc ở đường ống cũng phải biết. Chất lỏng màu xanh dương nhạt trong bẫy có thể là oxygen. Lớp tuyết trên mặt kính có thể che nó đi.
:::

Oxygen lỏng có màu xanh dương nhạt. Vậy đây là dấu hiệu: có thứ gì màu xanh dương trong bẫy lạnh. Không ai chạm vào nó và không ai lại gần để nhìn cho kĩ. Mọi người báo cho nhau, ra khỏi phòng và gọi người có trách nhiệm. Nhưng phòng an toàn đã điều tra tai nạn ấy còn dặn thêm một điều: lớp tuyết trên mặt kính, hoặc dung môi đã đông lại, có thể che mất màu [@northwesterntrap2021]. "Tôi không thấy gì màu xanh" không chứng minh rằng ở đó an toàn. Tiếng động cũng là một dấu hiệu: năm 2024, một người đi ngang qua nghe thấy một cái bẫy không kín [@ucitrap2024].

Trên cái thang, cái gì đứng cao hơn một con mắt tinh? Một cái bẫy khác. Cũng phòng an toàn ấy khuyên làm lạnh bằng đá khô ở mọi chỗ mà như thế là đủ lạnh. Ở −78 °C, oxygen không thể hoá lỏng.

## Thuỷ tinh phải đỡ cả không khí {#sec:air-thick-glass}

Khi trong bình không còn gì, không khí ép lên nó từ bên ngoài. Trên mỗi xentimét vuông, không khí ép 10 N, như thể có một chai một lít đứng ở đó. Một chiếc bình cầu rộng 10 cm có diện tích mặt cắt ngang là 79 cm². Như thế là gần 800 N, bằng trọng lượng của một người lớn. Trong ba chiếc bình ở @fig:air-thick-glass, chiếc nào đỡ được?

::: figure fig:air-thick-glass {fig=f2-11-thick-glass width=1}
(a) Thành cong truyền lực ép đi dọc theo thuỷ tinh. (b) Đáy phẳng và mỏng thì cong đi, mà thuỷ tinh bị cong thì có thể vỡ. (c) Vết nứt hình sao là chỗ mọi chuyện bắt đầu.
:::

Chỉ chiếc thứ nhất. Chiếc bình mỏng đáy phẳng không đỡ được, và chiếc bình cầu có vết nứt hình sao cũng không. Nếu bình vỡ, các mảnh trước hết bay vào trong rồi văng khắp phòng. Vì thế người ta chỉ dùng loại thuỷ tinh làm riêng cho chân không, lần nào cũng có người soi nó trước ánh sáng, và có một cái lưới, một lớp băng dính hay một lớp nhựa bọc ngoài giữ các mảnh lại với nhau. Một tấm chắn hoặc cửa kính của tủ hút luôn đứng trước mặt người làm trong suốt thời gian ấy [@pennvacuum2026].

## Cái hộp có hai chiếc găng {#sec:air-glove-box}

Có những việc không làm qua một cái khoá được: cân một thứ bột, hay đặt một tinh thể dưới kính. Khi ấy cả công việc đi vào trong khí, và chỉ đôi tay đi theo, như ở @fig:air-glove-box.

::: figure fig:air-glove-box {fig=f2-11-glove-box width=1}
Một hộp găng. 1 cửa kính, 2 găng, 3 khoang chuyển có hai cửa, 4 khí đi vòng qua một bộ lọc, 5 đồng hồ đo oxygen, nước và áp suất.
:::

Hộp đầy nitơ hoặc argon. Khí đi vòng qua một bộ lọc, và bộ lọc lấy đi những vết oxygen và nước cuối cùng. Găng thì dày và gắn liền vào cửa kính. Vì thế đôi tay ở trong hộp, mà không ở trong khí của hộp.

Làm sao đưa một chiếc bình vào mà không khí không vào theo? Qua một căn phòng nhỏ có hai cửa, gọi là khoang chuyển. @fig:air-lock cho thấy nó bốn lần.

::: figure fig:air-lock {fig=f2-11-through-the-lock width=1}
Đường đi qua khoang chuyển. Trong hai cửa, luôn có một cửa đóng, và ở giữa hai cửa người ta hút không khí ra rồi cho nitơ vào, vài lần như thế.
:::

Bạn biết chuyện gì xảy ra giữa hai cửa. Đó lại là việc hút ra và làm đầy của @sec:air-three-times, chỉ khác là một căn phòng nhỏ đứng ở chỗ của chiếc bình. Chiếc bình trong hình đang mở, và có lí do. Một chiếc bình đậy chặt sẽ mang theo không khí của chính nó. Và khi trong bình có không khí mà ngoài bình không có gì, thuỷ tinh có thể vỡ tung.

Điểm yếu thì dễ đoán. Bản hướng dẫn của một trường đại học gọi đôi găng là phần yếu nhất của hộp, và nói rằng những lỗ nhỏ trên găng là lối hay gặp nhất cho không khí lọt vào [@mitglovebox2023]. Một chiếc nhẫn hay một cạnh sắc là đủ. Cái lỗ có tác dụng theo cả hai chiều, nên thứ ở trong hộp cũng có thể ra đến bàn tay.

## Ba cách làm người ta bị thương {#sec:air-three-ways}

Tất cả những dụng cụ này bảo vệ một chất khỏi không khí. Chúng có bảo vệ cả con người không? Chỉ một phần, và cái nào cũng mang đến một mối nguy hiểm của riêng nó. @fig:air-three-ways đặt những mối nguy hiểm ấy cạnh nhau.

::: figure fig:air-three-ways {fig=f2-11-three-ways-to-injure width=1}
Ba cách mà các dụng cụ chống không khí có thể làm người ta bị thương, và cái gì đứng ra chống lại mỗi cách.
:::

Cách thứ nhất là lửa, khi rốt cuộc không khí vẫn đến được với chất ấy. Mục sau kể về một ngày như thế. Cách thứ hai là áp suất. Áp suất có thể quá thấp, như trong chiếc bình đã hút hết khí, hoặc quá cao, như trong cái bẫy đang ấm lên. Và nó cao nhất trong bình khí của @fig:air-gas-bottle.

::: figure fig:air-gas-bottle {fig=f2-11-gas-bottle width=0.6}
Một bình khí. (a) Khi dùng, có dây xích và van giảm áp. (b) Khi đem đi, có mũ chụp trên van và nằm trên xe đẩy.
:::

Một bình đầy có thể có áp suất gấp hơn 130 lần áp suất của không khí [@ucrgas2026]. Nếu bình đổ và van gãy, khí phụt ra ở một phía và đẩy cái bình đi như một quả tên lửa. Vì thế bình đứng trong dây xích. Khi đem bình đi, van giảm áp đã tháo ra, một cái mũ chụp che cho van, và bình đi trên xe đẩy.

Cách thứ ba không gây tiếng động nào. Nitơ không phải là chất độc, và bốn phần năm mỗi hơi thở là nitơ. Nhưng nó có thể chiếm chỗ của oxygen.

::: example ex:air-nitrogen-in-a-room (Mười lít trên sàn nhà)
Một bình chứa 10 L nitơ lỏng bị vỡ trong một căn phòng kín 20 m³. Trong không khí còn lại bao nhiêu oxygen?

Một lít nitơ lỏng có khối lượng 806 g [@nistfluids2026], và với 28,0 g/mol thì đó là 28,8 mol. Ở 20 °C, một mol khí chiếm 24,1 L. Vậy một lít chất lỏng thành ra
$$ \qty{28.8}{} \times \qty{24.1}{L} \approx \qty{690}{L} $$
khí, và mười lít thành ra 6,9 m³.

Chỗ khí ấy cần chỗ. Ta hãy cẩn thận và nói rằng trước hết nó đẩy không khí sạch ra ngoài, rồi mới trộn với phần còn lại. Khi ấy còn 13,1 m³ không khí, và phần của oxygen là
$$ \frac{\qty{13.1}{m^3}}{\qty{20}{m^3}} \times \qty{0.209}{} = \qty{0.137}{} , $$
tức là 13,7 phần trăm. Nếu nitơ trộn đều ngay thì một phần của nó đi ra cùng không khí, và câu trả lời là 14,8 phần trăm. Cả hai con số đều là trung bình của cả căn phòng. Khí lạnh nặng hơn không khí và lúc đầu nằm gần sàn, nên ở gần bình có thể còn ít oxygen hơn thế nhiều.
:::

Những con số ấy có nghĩa gì với một con người? Một uỷ ban an toàn của Hoa Kỳ có một cái bảng. Ngay ở 16 phần trăm, người ta đã nghĩ và cử động kém đi. Ở 14 phần trăm, người ta mau mệt, cử động vụng về và phán đoán sai. Dưới 10 phần trăm, người ta không cử động được, ngất đi và chết [@csbnitrogen2003]. Điều tệ nhất là không ai nhận ra. Nitơ không có mùi, và cơ thể không báo gì khi thiếu oxygen. @fig:air-room cho thấy kích thước của căn phòng quyết định nhiều đến đâu.

::: figure fig:air-room {fig=f2-11-nitrogen-in-a-room width=1 interactive=nitrogen-in-a-room}
Oxygen trong bốn căn phòng kín sau khi nitơ lỏng đã thành khí, tính theo cách cẩn thận của @ex:air-nitrogen-in-a-room.
:::

Căn phòng nhỏ nhất to bằng một thang máy. Ở đó vài lít đã gây ra điều mà trong phòng thí nghiệm phải cả một bình mới gây ra. Vì thế một nhóm đã qua đào tạo không bao giờ đi thang máy cùng cái bình [@unmcnitrogen2026]. @fig:air-lift cho thấy họ làm gì.

::: figure fig:air-lift {fig=f2-11-dewar-and-lift width=0.8}
Nitơ lỏng trong thang máy. Một người gửi nó đi, một người khác đợi ở tầng trên, và không ai đi cùng nó.
:::

Thang máy có thể dừng giữa hai tầng, và khi ấy không ai mở cửa được. Cũng vì thế, ở mỗi đầu có một người trông để không ai lạ bước vào.

Đây không phải là những tai nạn hiếm. Uỷ ban an toàn ấy đếm được 85 tai nạn vì nitơ ở nơi làm việc tại Hoa Kỳ từ năm 1992 đến năm 2002. Trong đó 80 người chết, và cứ mười người chết thì có khoảng một người đã đi vào để giúp người khác [@csbnitrogen2003]. Vậy ở chỗ có người nằm trên sàn của một căn phòng như thế, những người khác không chạy vào. Họ gọi người đến giúp, và một đội có mang theo không khí để thở sẽ vào.

::: misconception mis:air-only-nitrogen (Chỉ là nitơ thôi, mà nitơ đâu có độc)
Nửa sau thì đúng. Nitơ không làm gì cơ thể, và ta hít thở nó cả ngày. Nhưng một mối nguy hiểm không cần đến chất độc. Trong @sec:air-three-ways, không có gì hại được thêm vào. Có thứ bị lấy đi. Để chống lại điều đó, phòng thí nghiệm cần không khí lưu thông, một cái máy đo kêu lên khi oxygen giảm, và ít lít nitơ lỏng trong một phòng.
:::

::: check chk:air-line
1. Trong @fig:air-double-line có một chiếc bình không nối với ống nào. Đó là chiếc nào, và trong nó có gì nếu trước đó người ta đã làm đầy nó bằng nitơ?
2. Một cái bơm mỗi lần để lại 5 phần trăm. Cần bao nhiêu bước để còn lại ít hơn một phần nghìn?
3. Vì sao không được đóng kín mọi phía một chiếc bình đầy nitơ trong khi có thứ gì trong đó sinh ra khí?
4. Bẫy phủ một lớp tuyết, và không ai thấy màu xanh dương. Như thế đã đủ để nói rằng trong đó không có oxygen chưa?
5. Một căn phòng có 40 m³, và 5 L nitơ lỏng thành khí trong đó. Tính theo cách cẩn thận, bạn tìm được phần oxygen là bao nhiêu?
:::

Bây giờ bạn đọc được bộ khung sau cửa kính. Một ống lấy đi, ống kia cho vào, còn bình sủi bọt, cái lưới, dây xích và thang máy không người là để cho con người. Tất cả những điều này đã được biết từ trước năm 2008. Mục sau kể về một ngày mà chỉ biết thôi thì không đủ.
