---
title: Bài tập
source: content/T3-green-chemistry/10-life-cycle-assessment/exercises.md
source_hash: 8a3f95b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một ý trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và dữ liệu. Ở ba sao, bạn tự tìm đường, và có một gợi ý trong phần lời giải. Hãy viết ra một lời đoán trước khi tính. Mọi hãng, sản phẩm và nhà máy ở đây đều do chúng tôi đặt ra, trừ khi có một nguồn đứng bên cạnh. Các hệ số tính bằng kg CO₂e, cho Vương quốc Anh năm 2025 [@ukfactors2025]: 1 kWh điện 0,177; 1 kWh khí tự nhiên 0,183; 1 km trong một ô tô trung bình 0,167; 1 m³ nước máy 0,191 và việc xử lí nó khi thành nước thải 0,171. Một tấn đi một kilômét được tính 0,1016 bằng xe tải; 0,0161 bằng tàu chở công-ten-nơ và 0,899 bằng máy bay trên một chặng dài.

## Những bước đầu tiên

::: exercise exr:lca-write-a-unit {level=1 kind=context}
Có ba cặp cần so sánh: một cuốn tiểu thuyết in và một máy đọc có màn hình; một bãi cỏ cắt mỗi tuần và một đồng cỏ cắt hai lần một năm; một lá thư trên giấy và một thư điện tử.

- *(a)* Hãy viết một đơn vị chức năng cho mỗi cặp, với một con số, một chất lượng và một thời gian ở chỗ nào cần.
- *(b)* Với cặp nào thì bạn thấy khó nói nhất rằng *công việc* là gì? Hai thứ ấy làm được gì mà thứ kia không làm được?
- *(c)* Một hãng viết: "Đơn vị của chúng tôi là một chai nước của chính chúng tôi, đã làm lạnh, với vị của con suối nhà chúng tôi." Đơn vị này sai ở đâu?
:::

::: exercise exr:lca-one-day-at-home {level=1 kind=computation}
Vào một ngày mùa đông, một gia đình lái xe 12 km, dùng 8,0 kWh điện, đốt 15 kWh khí tự nhiên để sưởi, và lấy 0,35 m³ nước, rồi nước ấy rời nhà thành nước thải.

- *(a)* Hãy đoán thứ tự của bốn thứ. Rồi tính chúng, và tính tổng.
- *(b)* Phần nào chiếm nhiều nhất, và chiếm bao nhiêu?
- *(c)* Hãy nêu hai thứ thuộc về một ngày của gia đình này mà không có trong danh sách. Bạn có nghĩ chúng nhỏ không?
:::

::: exercise exr:lca-half-in-one-year {level=1 kind=context}
Một nhà máy vải nhuộm và may. Bản báo cáo của nó nói: "Trong một năm, chúng tôi đã giảm một nửa carbon dioxide của nhà máy cho mỗi chiếc áo." Dòng chữ nhỏ ghi: "Từ tháng 1, chúng tôi mua vải đã nhuộm sẵn." Hãy dùng ba đường của @fig:lca-cradle-gate.

- *(a)* Con số từ cổng đến cổng đã ra sao, và con số từ nôi đến cổng đã ra sao?
- *(b)* Con số thứ hai có thể đã lớn lên không? Bằng cách nào?
- *(c)* Hãy viết cho hãng một câu hỏi khiến họ phải nói rõ sự thật.
:::

::: exercise exr:lca-cell-by-cell {level=1 kind=computation}
Một viên pin dùng một lần được tính 0,10 kg CO₂e. Một viên pin sạc lại được tính 0,60 kg, bộ sạc của nó 1,40 kg, và mỗi lần sạc 0,002 kg. Cả hai chứa cùng một lượng năng lượng. (Các con số do chúng tôi đặt ra.)

- *(a)* Tìm hai tổng cho 10 lần nạp đầy, và cho 100 lần.
- *(b)* Từ lần nạp đầy thứ mấy trở đi thì pin sạc có tổng nhỏ hơn? Còn nếu ở nhà đã có sẵn một bộ sạc?
- *(c)* Có người sạc viên pin năm lần rồi để lạc nó trong ngăn kéo. Với mỗi loại, một lần nạp đầy được tính bao nhiêu?
- *(d)* Hai viên pin "chứa cùng một lượng năng lượng". Vì sao đơn vị cần điều này?
:::

## Thêm một chút

::: exercise exr:lca-mine-and-station {level=2 kind=computation}
Với mỗi kilôoát giờ làm ra, một nhà máy điện dùng 0,06 kWh điện của chính nó và đốt 0,40 kg than. Một mỏ than cần 20 kWh cho mỗi tấn than. Một ngôi làng lấy 5000 kWh và 1,0 t than cho các bếp lò của mình. Bức hình giống @fig:lca-check-loop, thêm một mũi tên.

- *(a)* Hãy đi ba vòng. Sau mỗi vòng, đã cần đến tất cả bao nhiêu điện và bao nhiêu than?
- *(b)* Viết hai hàng, và tìm các con số chính xác.
- *(c)* Than nằm sâu hơn qua từng năm. Điều gì xảy ra khi mỏ cần 2600 kWh cho một tấn? Phương trình của bạn nói gì, và người trong làng sẽ thấy gì?
:::

::: exercise exr:lca-three-firms-one-jar {level=2 kind=data views=true}
**Ai đã vẽ đường nào?** Ba hãng in dấu chân của cùng một lọ mứt. @fig:lca-three-accounts cho thấy các phần của đời nó, và ba con số.

- *(a)* Mỗi hãng đã tính những ô nào? Các ô của một hãng đứng cạnh nhau trong chuỗi. Với một trong ba hãng, vẫn còn hai câu trả lời. Bạn sẽ tin câu nào, và vì sao?
- *(b)* Vẽ cái chuỗi, và vẽ ba đường quanh nó.
- *(c)* Chọn ô "tủ lạnh". Ở đó bạn *thấy* được gì? Các *hạt* trong mứt làm gì chậm hơn? Và ô này đi vào bảng cân đối bằng những *kí hiệu* nào?
- *(d)* Hãng A nói: "Chúng tôi tốt hơn hãng B." Hãy viết câu đáp của hãng B bằng một câu.
:::

::: figure fig:lca-three-accounts {fig=t3-10-problem-three-accounts width=1}
Một cái lọ, sáu phần của đời nó, ba hãng.
:::

::: exercise exr:lca-apple-from-far-away {level=2 kind=estimation}
Một cửa hàng bán táo đã đi 12 000 km bằng tàu và 300 km bằng xe tải. Một nông trại nằm cách nhà bạn 5 km. Bạn lái một chiếc ô tô trung bình đến đó, mua 2 kg táo, rồi lái về.

- *(a)* Trước hết hãy đoán. Rồi tìm số kg CO₂e của quãng đường cho 1 kg táo, cho cửa hàng và cho nông trại.
- *(b)* Bạn phải mang về từ nông trại bao nhiêu kilôgam để hai quãng đường bằng nhau?
- *(c)* Còn nếu táo của cửa hàng đến bằng máy bay?
- *(d)* Đường ranh giới của bạn chỉ đi quanh quãng đường. Hãy nêu hai ô vẫn có thể lật ngược câu trả lời.
:::

::: exercise exr:lca-size-or-doubt {level=2 kind=computation}
Một bảng cân đối có bốn con số đầu vào, tính bằng kg CO₂e: nhiệt 4,0, sai số 5 phần trăm; điện 2,0, sai số 20 phần trăm; bao bì 1,5, sai số 10 phần trăm; một khí làm lạnh rò ra 0,8, và con số này có thể lớn gấp bốn lần hoặc chỉ bằng một phần tư.

- *(a)* Vẽ bốn thanh như ở @fig:lca-tornado, mỗi thanh với khoảng *riêng* của nó.
- *(b)* Bạn sẽ *đo* con số nào trước?
- *(c)* Có người cắt được một con số đầu vào đi một nửa. Với các con số hôm nay, đó nên là con số nào? Có trùng với câu (b) không?
- *(d)* Tổng có thể lớn nhất là bao nhiêu?
:::

::: exercise exr:lca-gas-or-wire {level=2 kind=computation}
**Lật ngược lại.** Một căn phòng cần 1,0 kWh nhiệt. Một lò hơi đốt khí đưa vào phòng chín phần mười nhiệt của khí. Một máy sưởi dây đốt đưa vào phòng toàn bộ điện của nó. (Chín phần mười là số tròn của chúng tôi.) Một kilôoát giờ điện được tính 0,233 kg ở bản năm 2020 và 0,177 ở bản năm 2025. Hệ số của khí thì vẫn là 0,183.

- *(a)* Trong mỗi năm ấy, máy sưởi nào có con số nhỏ hơn?
- *(b)* Một máy bơm nhiệt lấy 1 kWh điện và cho 3 kWh nhiệt. Hãy tìm con số của nó cho năm 2025. Đến hệ số lưới điện nào thì nó vẫn ở dưới lò hơi đốt khí?
- *(c)* Ở Puerto Rico, với 0,702 kg cho một kilôoát giờ [@egrid2023], nó có làm được như vậy không?
- *(d)* Mọi hệ số này chỉ tính việc đốt. Phải thêm gì vào *cả hai* bên trước khi bạn in câu trả lời?
:::

::: exercise exr:lca-bread-in-a-table {level=2 kind=computation views=true}
**Nhìn, vẽ, viết.** Một ổ bánh mì cần 0,50 kg bột và 1,2 kWh ở lò bánh. Một nhà máy xay làm ra 1 kg bột từ 1,25 kg lúa mì với 0,10 kWh. Một kilôoát giờ được tính 0,177 kg CO₂e, và một kilôgam lúa mì 0,40 kg. (Tất cả, trừ 0,177, do chúng tôi đặt ra.)

- *(a)* Vẽ cái cây, như @fig:lca-tree. Rồi viết cái bảng với một cột cho nhà máy điện, một cho nhà máy xay và một cho lò bánh, như @fig:lca-machine.
- *(b)* Mỗi quá trình chạy bao nhiêu lần cho một ổ bánh? Vì sao ở đây bạn không cần đi vòng quanh?
- *(c)* Tìm dấu chân của ổ bánh. Phần lớn hơn của nó là gì?
- *(d)* Ở lò bánh, người ta *thấy* được gì của dấu chân này? Các *hạt* mà nó nói đến ở đâu? *Kí hiệu* nào của bạn nói có bao nhiêu hạt?
:::

::: exercise exr:lca-tomato-two-columns {level=2 kind=context}
Một kilôgam cà chua đến từ một nhà kính có sưởi ở phương bắc, với 2,0 kg CO₂e và 10 L nước. Một kilôgam khác đến từ một cánh đồng ở một vùng khô hạn, với 0,40 kg CO₂e và 80 L nước. (Các con số do chúng tôi đặt ra.)

- *(a)* Ở mỗi cột, bên nào thắng?
- *(b)* Có người muốn một con số duy nhất và cho mỗi lít nước một trọng số, tính bằng kg CO₂e. Ở trọng số nào thì hai bên hoà nhau?
- *(c)* Một lít nước ở phương bắc nhiều mưa có gây cùng tác hại như một lít ở vùng khô hạn không? Một hệ số tốt cho nước phải biết điều gì?
- *(d)* Với nhiều nhất 20 từ, hãy viết một cái nhãn cho một trong hai loại, không nói dối và không giấu gì.
:::

## Những bài dài hơn

::: exercise exr:lca-when-does-it-end {level=3 kind=derivation}
Trong @ex:lca-loop, một kilôoát giờ cần $a = 0{,}10$ kWh và $c = 0{,}010$ kg thép. Một kilôgam thép cần $b = 2{,}0$ kWh. Gọi $e_n$ là phần điện mà vòng thứ $n$ thêm vào.

- *(a)* Hãy chứng tỏ rằng $e_{n+1} = a\,e_n + bc\,e_{n-1}$ từ vòng thứ hai trở đi.
- *(b)* Hãy chứng tỏ rằng các vòng tắt dần khi $a + bc < 1$, và không tắt khi $a + bc \geq 1$.
- *(c)* Sau vài vòng, mỗi vòng bằng $r$ lần vòng trước. Tìm $r$ cho các con số của ví dụ.
- *(d)* Hãy nói bằng một câu, không dùng kí hiệu, rằng $a + bc < 1$ có nghĩa gì với một nhà máy điện.
:::

::: exercise exr:lca-loop-in-letters {level=3 kind=derivation}
Hai quá trình nuôi lẫn nhau. Một đơn vị của quá trình thứ nhất cần $q$ đơn vị của quá trình thứ hai, và một đơn vị của quá trình thứ hai cần $p$ đơn vị của quá trình thứ nhất. Có người muốn $D$ đơn vị của quá trình thứ nhất.

- *(a)* Tìm xem phải làm ra bao nhiêu của quá trình thứ nhất.
- *(b)* Hãy chứng tỏ rằng ai quên vòng kín thì thiếu đúng phần $pq$ của con số đúng.
- *(c)* Có người đi hết $k$ vòng trọn rồi dừng. Còn thiếu phần nào? Với vòng kín của @fig:lca-check-loop, phải đi quanh bao nhiêu lần để phần thiếu nhỏ hơn một phần nghìn?
- *(d)* Các công thức của bạn nói gì khi $pq = 1$?
:::

::: exercise exr:lca-what-did-they-count {level=3 kind=data}
Hệ số của chúng tôi cho 3,35 kg cho một chiếc áo 150 g từ cánh đồng đến cửa hàng, tức 22,31 kg cho mỗi kilôgam quần áo [@ukfactors2025]. Một nghiên cứu năm 2026 cho 5,5 đến 7,1 kg cho việc làm ra một chiếc áo ở các nhà máy thông thường, và 1,5 đến 3,8 kg cho những nhà máy hầu như không còn việc làm bằng tay [@feichtinger2026]. Trong nghiên cứu này, chúng tôi chỉ biết phần tóm tắt.

- *(a)* Chiếc áo phải nặng bao nhiêu để hệ số của chúng tôi cho 5,5 và 7,1 kg? Có những chiếc áo như thế không?
- *(b)* Giả sử việc làm ra một chiếc áo dùng 4 kWh. (Đây là số tròn của chúng tôi.) Dấu chân tăng bao nhiêu nếu các nhà máy chạy trên một lưới điện với 0,80 kg cho một kilôoát giờ thay cho 0,35? Điều đó có lấp được khoảng cách không?
- *(c)* Hai khoảng của nghiên cứu ấy khác nhau nhiều hơn khoảng cách giữa chúng tôi và họ. Điều này nói gì về câu hỏi "Một chiếc áo được tính bao nhiêu?"?
- *(d)* Bạn được viết *một* thư điện tử cho các tác giả. Hãy đặt vào đó bốn câu hỏi, xếp theo mức quan trọng.
:::

::: exercise exr:lca-ninety-five-and-thirty-three {level=3 kind=computation}
Hãy trở lại với hai con đường của @lab:lca-two-routes và với @fig:lca-turns.

- *(a)* Tìm tổng của cả hai con đường khi 95 phần trăm dung môi quay lại, và tổng của con đường mới ở 33 phần trăm.
- *(b)* Gọi $u$ là phần quay lại trên con đường cũ và $w$ là phần quay lại trên con đường mới. Tìm đường thẳng theo $u$ và $w$ mà trên đó hai con đường hoà nhau. Nó nằm ở đâu khi $u = 95$ và khi $u = 100$ phần trăm?
- *(c)* Đưa trở lại thêm một kilôgam dung môi thì tốn 3 MJ nhiệt. (Đây là số tròn của chúng tôi.) Trên con đường cũ, phần này ăn mất bao nhiêu của mức lợi từ 80 lên 95 phần trăm?
- *(d)* Ở bao nhiêu megajun cho một kilôgam thì việc ấy không còn đáng làm cho khí hậu nữa? Dù thế, vì sao không ai đạt đến 100 phần trăm?
:::

::: exercise exr:lca-carbon-neutral-shirt {level=3 kind=context}
**Cái gì đã không được tính?** Một chiếc áo có cái nhãn: "Trung hoà carbon. Chúng tôi đã trồng cây cho cả 3,0 kg CO₂." Một trang trên mạng nói thêm rằng 3,0 kg ấy đi từ cánh đồng đến cửa hàng.

- *(a)* Hãy đi qua bốn cánh cửa của @fig:lca-four-choices, và viết ra một câu hỏi cho mỗi cánh cửa.
- *(b)* Lấy 50 lần giặt và 50 lượt máy sấy, tất cả 4,65 kWh, trên một lưới điện với 0,350 kg cho một kilôoát giờ. Cái nhãn bỏ ra ngoài phần nào của cả cuộc đời, nếu không tính lúc kết thúc?
- *(c)* Khí ấy đã rời ống khói từ năm ngoái. Cây thì cần hàng chục năm. Với những cái cây ấy, điều gì phải đúng để một ngày kia phép tính là đúng? Hãy nêu ba điều.
- *(d)* Viết một cái nhãn nói đúng sự thật.
:::

::: exercise exr:lca-sixty-percent-less {level=3 kind=context}
**Đọc lời quảng cáo.** Trên một chai nước có ghi: "Ít hơn 60 phần trăm CO₂!"

- *(a)* Cả đời của cái chai cũ được tính 0,50 kg: 0,10 cho cái chai, 0,15 cho xe tải và 0,25 cho việc làm lạnh trong cửa hàng. Chỉ chính cái chai đã tốt hơn, 60 phần trăm. Mức lợi cho cả cuộc đời là bao nhiêu?
- *(b)* Cái chai mới chỉ chứa bằng một nửa cái chai cũ. Lời quảng cáo ấy ra sao nếu tính cho một lít? (Hãy giữ xe tải và việc làm lạnh cho mỗi lít như cũ.)
- *(c)* Tìm thêm hai cách nữa mà những chữ trên chai có thể đúng, còn khí hậu gần như chẳng được lợi gì.
- *(d)* Bạn sẽ thêm ba cụm từ nào vào lời ấy để người ta thử được nó?
:::

::: exercise exr:lca-your-own-page {level=3 kind=context}
Hãy chọn một công việc trong ngày của chính bạn: một bữa trưa nóng, đường đến trường, một buổi tối với một bộ phim, hay mái tóc sạch. Có hai cách dẫn đến nó. Hãy viết một trang, không hơn.

- *(a)* Đơn vị, đường ranh giới với ba thứ ở bên ngoài, một cái bảng có nhiều nhất sáu dòng, và các hệ số kèm nguồn và năm.
- *(b)* Kết quả với một chữ số tin được, và đòn bẩy.
- *(c)* Câu mà cái bảng của bạn cho phép. Rồi giá trị của một con số đầu vào mà ở đó câu trả lời lật ngược.
- *(d)* Đưa trang ấy cho một người vốn sẽ chọn cách kia. Người ấy muốn mở lại cánh cửa nào trong bốn cánh cửa của bạn?
:::
