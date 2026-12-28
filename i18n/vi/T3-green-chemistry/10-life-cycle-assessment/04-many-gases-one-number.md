---
title: Nhiều khí, một con số
source: content/T3-green-chemistry/10-life-cycle-assessment/04-many-gases-one-number.md
source_hash: a44a626e
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái bảng đã đầy: kilôgam carbon dioxide, gam methane, mét khối nước. Làm sao nói gọn trong một từ rằng như thế là nhiều hay ít? Bạn không cộng được một gam methane với một lít nước. Nhưng bạn có thể hỏi mỗi thứ *làm gì*.

## Mỗi khí một hệ số {#sec:lca-factor-for-a-gas}

Một sản phẩm P do chúng tôi đặt ra thải ba khí vào không khí: 2,0 kg carbon dioxide, 0,100 kg methane và 0,004 kg nitrous oxide. Cái cân sẽ gọi khí thứ hai và thứ ba là chuyện vặt.

::: figure fig:lca-many-gases {fig=t3-10-many-gases width=1}
Cùng ba khí ấy, hai lần. Bên trái, những gì một cái cân sẽ chỉ. Bên phải, cùng những khối lượng ấy nhân với một hệ số cho khí hậu.
:::

Một kilôgam methane giữ lại nhiều nhiệt hơn hẳn một kilôgam carbon dioxide (@sec:ghg-others). Trong một trăm năm, tác động của nó bằng 28 kg carbon dioxide. Với nitrous oxide, con số là 265. Đó là các hệ số trong cái bảng mà chúng tôi dùng [@ukfactors2025]. Vậy 0,100 kg methane được tính là 2,8 kg, và khí nhỏ bây giờ là khí lớn nhất.

::: definition def:lca-characterisation-factor (Hệ số đặc trưng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **hệ số đặc trưng** nói rằng một đơn vị của một dòng gây ra bao nhiêu *một loại* tác hại, so với một đơn vị của một chất đã chọn cố định. Với khí hậu, chất ấy là carbon dioxide, và hệ số có tên là tiềm năng làm nóng toàn cầu. Khối lượng nhân hệ số được viết bằng kilôgam carbon dioxide tương đương, kg CO₂e.
:::

::: figure fig:lca-grams-factor {fig=t3-10-grams-times-factor width=1}
Hai sản phẩm, ba khí, một hàng hệ số. Tổng ở bên phải là tất cả những gì một cái nhãn sẽ in.
:::

Chữ *e* ở cuối CO₂e là một chữ nhỏ với một ý nghĩa lớn. "5,86 kg CO₂e" *không* có nghĩa là 5,86 kg của một thứ gì đó đã đi vào không khí. Nó nói rằng: trong một trăm năm, hỗn hợp này có tác động chừng bằng 5,86 kg carbon dioxide. Hệ số là kết quả của một mô hình về khí quyển. Nó không phải là một tính chất mà bạn cân được.

Vì sao là một trăm năm? Có người đã chọn, và nhiều bảng đã làm theo. Methane biến mất sau vài chục năm, nên trong một khoảng ngắn nó trông tệ hơn nhiều. Trong hai mươi năm, một kilôgam được tính bằng 81 đến 83 kg carbon dioxide [@epagwp2026]. Với 82 thay cho 28, sản phẩm P nhảy từ 5,86 lên 11,26 kg, và trong nhà máy chẳng có gì thay đổi. Với một trăm năm, chính trang ấy in 27 đến 30, còn bảng của chúng tôi in 28, vì các mô hình không giống nhau. Vậy hãy viết ra số năm *và* cái bảng.

## Dấu chân {#sec:lca-footprint}

::: definition def:lca-carbon-footprint (Dấu chân carbon) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Dấu chân carbon** của một công việc là tổng của tất cả các khí nhà kính đi qua ranh giới hệ thống cho một đơn vị chức năng, mỗi khí nhân với hệ số khí hậu của nó:
$$ I = \sum_i m_i\, F_i. $$ {#eq:lca-footprint}
Ở đây $m_i$ là khối lượng của khí $i$ và $F_i$ là hệ số đặc trưng của nó. Đơn vị là kg CO₂e.
:::

Trong công việc hằng ngày, người ta không bắt đầu từ các khí. Đã có người làm xong phép tính cho một kilôoát giờ, cho một kilôgam thuỷ tinh hay cho một tấn đi một kilômét, rồi đặt vào một cái bảng. Một hệ số như thế chứa cả một bảng cân đối nhỏ, có đường ranh giới và có năm. Công thức vẫn thế: lượng nhân hệ số, rồi cộng.

::: example ex:lca-shirt (Năm cái ô của chiếc áo)
Một chiếc áo bông 0,15 kg được mặc trong 100 ngày. Cứ hai ngày lại giặt một lần, vậy là 50 lần, và lần nào nó cũng vào máy sấy. Cuối cùng nó nằm trong một bãi chôn lấp. Các hệ số là của chính phủ Vương quốc Anh cho năm 2025 [@ukfactors2025]. Cho một kilôgam quần áo, một lần giặt dùng 0,12 kWh và máy sấy dùng 0,50 kWh. Hai con số này là số tròn của chúng tôi. Hãy điền năm cái ô.

*Trước hết hãy đoán.* Bạn đã đoán ở trang đầu. Hãy nhìn lại lời đoán của mình.

*Vải.* Quần áo mới được tính 22,31 kg cho một kilôgam, từ nguyên liệu thô đến cửa hàng: $0{,}15 \times 22{,}31 = 3{,}35$ kg.

*Các lần giặt.* 50 lần 0,15 kg là 7,5 kg quần áo. $7{,}5 \times 0{,}12 = 0{,}90$ kWh, và $0{,}90 \times 0{,}177 = 0{,}16$ kg.

*Máy sấy.* $7{,}5 \times 0{,}50 = 3{,}75$ kWh, và $3{,}75 \times 0{,}177 = 0{,}66$ kg.

*Quãng đường.* Từ kho đến cửa nhà là 1000 km bằng xe tải. Như vậy là $0{,}00015\ \text{t} \times 1000\ \text{km} \times 0{,}1016 = 0{,}015$ kg.

*Kết thúc.* Bãi chôn lấp được tính 0,497 kg cho một kilôgam: 0,07 kg.

*Cộng lại* $3{,}35 + 0{,}16 + 0{,}66 + 0{,}015 + 0{,}07 = 4{,}26$ kg CO₂e, hay 0,043 kg cho mỗi ngày.

*Nhìn lại.* Vải chiếm gần bốn phần năm của tất cả. Máy sấy đứng thứ hai, cách rất xa. Quãng đường, thứ mà hai anh em cãi nhau, thì mỏng đến mức không vẽ ra được.
:::

Hệ số của vải đã chứa sẵn con tàu, vì nó đi từ cánh đồng đến cửa hàng. Phải chăng con tàu là một phần lớn trong đó? Với 20 000 km trên một tàu chở công-ten-nơ, cùng cái bảng ấy cho $0{,}00015 \times 20\,000 \times 0{,}0161 = 0{,}05$ kg. Không. Người thứ hai đúng khi nói năm mươi lượt máy sấy không phải là chuyện chính, và anh ta sai về lí do.

::: figure fig:lca-by-parts {fig=t3-10-shirt-by-parts width=1}
Một chiếc áo trên hai lưới điện. Vải vẫn thế. Cái thay đổi là điện của ngôi nhà nơi nó được giặt và sấy.
:::

Bây giờ hãy chuyển gia đình ấy đến Puerto Rico. Ở đó, một kilôoát giờ năm 2023 được tính 0,702 kg, gấp bốn lần [@egrid2023]. Máy sấy nhảy lên 2,63 kg và tổng lên 6,70. Ở vùng bắc bang New York, với 0,110 kg, chính cái máy sấy ấy chỉ còn 0,41 kg. Cái máy vẫn thế, thói quen vẫn thế, còn câu trả lời cho "Máy sấy có tệ không?" thì khác. (Hai cái bảng không do cùng một cơ quan làm ra, và một bảng là cho năm 2023, bảng kia cho năm 2025. Khi khác nhau đến bốn lần thì điều này không quan trọng.)

Còn các *ngày* thì sao? Một chiếc áo mặc mười lần rồi đem cho thì hầu như chưa được giặt. Nhưng toàn bộ vải của nó đè lên mười ngày.

::: figure fig:lca-per-day {fig=t3-10-per-day-of-wearing width=1}
Cũng bảng cân đối ấy, cho một ngày mặc. Hai đường cong cho máy sấy và cho dây phơi nằm sát nhau. Đường đến một con số nhỏ chạy từ trái sang phải.
:::

Sau 10 ngày là 0,35 kg cho mỗi ngày, sau 50 ngày là 0,077 và sau 100 ngày là 0,043. Máy sấy làm con số này nhích một chút. Thêm chín mươi ngày thì làm nó giảm nhiều. Nếu bạn muốn làm gì đó cho chiếc áo của mình, hãy mặc nó.

## Khí hậu là một cột trong nhiều cột {#sec:lca-other-columns}

Một bảng cân đối chỉ tính các khí của khí hậu thì thành thật, nếu nó nói ra điều đó. Nó không phải là bảng cân đối của "môi trường". Nước, đất, chất độc và lớp mù trên một thành phố có những hệ số riêng và những tổng riêng [@finnveden2009].

::: figure fig:lca-another-sum {fig=t3-10-another-sum-another-winner width=1}
Hai chiếc áo do chúng tôi đặt ra cho cùng 100 ngày. Một chiếc làm từ một cánh đồng, chiếc kia làm từ dầu mỏ. Chiếc nào thắng là tuỳ vào cột.
:::

Theo khí hậu, chiếc áo từ dầu mỏ thua, 5,0 so với 3,0 kg. Theo đất và theo nước, chiếc áo từ cánh đồng thua, lần nào cũng gấp mười lần trở lên. Giờ thì sao? Có người muốn một con số cho tất cả, và nhân mỗi cột với một trọng số. Trọng số nói rằng bao nhiêu lít nước thì tệ bằng một kilôgam carbon dioxide. Không dụng cụ nào chỉ ra một trọng số như thế. Đó là một điều ước về thế giới, viết thành một con số. Được phép làm vậy, khi trọng số đứng ngay cạnh cái tổng. Nhưng một cái tổng giấu nó đi thì đã chọn thay cho bạn.

## Hệ số nào cũng có ngày sinh {#sec:lca-birthday}

::: figure fig:lca-factor-year {fig=t3-10-factor-with-a-year width=1}
Hai hệ số trong bốn lần in của một cái bảng. Điện giảm dần qua từng lần in. Thuỷ tinh nhảy một lần.
:::

Trong cái bảng này, một kilôoát giờ được tính 0,233 kg ở bản năm 2020, 0,177 ở bản năm 2025 và 0,131 ở bản năm 2026 [@ukfactors2025; @ukfactors2026]. Cơ quan ấy nói phần lớn bước cuối là có thật, vì các nhà máy điện đốt ít nhiên liệu hơn cho một kilôoát giờ. Một phần là chuyện ghi sổ: số liệu bây giờ cũ một năm chứ không phải hai năm. Thuỷ tinh mới đi từ 0,84 lên 1,40 kg giữa hai bản. Khó tin rằng các lò nung lại thay đổi nhiều đến thế trong bốn năm. Có lẽ nghiên cứu đứng sau con số đã là một nghiên cứu khác, nhưng chúng tôi chưa tìm ra nghiên cứu nào.

Còn hệ số cho quần áo mới là 22,31 trong cả bốn bản. Trông nó vững như đá. Thật ra nó bắt nguồn từ một nghiên cứu năm 2009, và chưa ai cập nhật nó trong cái bảng [@ukmethod2025]. Một con số không bao giờ đổi thì không phải lúc nào cũng chắc. Có thể nó chỉ cũ thôi. Con số này gánh gần bốn phần năm chiếc áo của chúng ta.

::: figure fig:lca-check-factor {fig=t3-10-check-which-factor width=1}
Năm dòng ở bên trái, bốn hệ số ở bên phải. Thiếu một hệ số.
:::

::: check chk:lca-factor (Tự kiểm tra)
1. Hãy ghép mỗi dòng trong @fig:lca-check-factor với hệ số của nó, và tính số kilôgam. Dòng nào không ghép được với hệ số nào? Bạn đã gặp hệ số còn thiếu ấy trong mục này.
2. Một cái bảng ghi "2,0 cho 1 kg" và không ghi gì thêm. Bạn muốn biết bốn điều nào?
3. Trong @fig:lca-grams-factor, sản phẩm P có 5,86 kg và sản phẩm R có 5,31 kg. Tính trên hai mươi năm thì cái nào tệ hơn, với 82 cho methane và 265 cho nitrous oxide?
:::
