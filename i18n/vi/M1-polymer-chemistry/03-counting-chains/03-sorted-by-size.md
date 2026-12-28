---
title: Xếp theo cỡ
source: content/M1-polymer-chemistry/03-counting-chains/03-sorted-by-size.md
source_hash: d44c3287
translator: agent:vi-2026-12
reviewed_by: ""
---

Trung bình là một con số cho cả một đám đông. Nhìn được chính đám đông thì hay hơn. Vậy hãy cho các mạch xếp hàng theo cỡ và xem ai đứng ở đâu.

## Kẻ lớn đến trước {#sec:avg-large-ones-first}

Hãy lấy một cái ống và đổ đầy những hạt gel nhỏ. Các hạt gel đầy lỗ to nhỏ khác nhau. Một chất lỏng chảy chậm qua ống, vòng quanh các hạt. Bây giờ hãy nhỏ một giọt dung dịch có các mạch lên trên. Chuyện gì xảy ra với chúng?

Trong một dung môi tốt, một mạch không phải là cái que thẳng. Nó là một cuộn lỏng, như một sợi chỉ có người đánh rơi. Mạch dài làm thành cuộn rộng, mạch ngắn làm thành cuộn nhỏ (@fig:avg-bead).

::: figure fig:avg-bead {fig=m1-03-bead-with-holes width=1}
Một hạt gel, cắt mở ra. Cuộn nhỏ tìm được nhiều lỗ mà nó vào được. Cuộn lớn không vừa lỗ nào và bị cuốn đi qua. Hình vẽ, không đúng tỉ lệ.
:::

Một cuộn đi lang thang không theo kế hoạch nào. Khi gặp một cái lỗ đủ rộng, nó có thể lạc vào. Chất lỏng trong lỗ đứng yên, nên cuộn nghỉ ở đó cho đến khi tình cờ lạc ra. Một cuộn nhỏ ghé thăm như thế rất nhiều lần, và nó ra khỏi ống muộn. Một cuộn quá lớn so với mọi lỗ thì ở lại trong dòng chảy và ra trước tiên (@fig:avg-column).

::: figure fig:avg-column {fig=m1-03-column-in-four-moments width=1}
Bốn thời điểm của một lần chạy. Hai loại cuộn cùng xuất phát. Cuộn lớn ra trước, vì chúng không có lỗ nào để nghỉ. Hình vẽ.
:::

Điều này làm phần lớn mọi người ngạc nhiên. Ở một cái rây, hạt nhỏ rơi qua còn hạt to ở lại. Trong một đám đông chen ở cửa, người gầy lách ra trước. Ở đây thì ngược lại, vì không có gì chặn những kẻ nhỏ. Chúng chỉ có nhiều nơi hơn để ghé thăm. Nếu bạn biết lớp mỏng của @sec:tlc-on-the-strip thì bạn thấy một chỗ khác nữa. Ở đó một chất đến muộn vì nó *bám* vào lớp mỏng. Ở đây không ai bám cả. Nếu một mạch bám vào gel thì phương pháp đã hỏng.

::: definition def:avg-sec (Sắc kí loại trừ theo kích thước) {lean="none: một phương pháp, không phải một phát biểu"}
**Sắc kí loại trừ theo kích thước** xếp các phân tử tan theo khoảng không mà chúng chiếm. Chúng chạy qua một cột hạt có lỗ. Phân tử càng lớn thì càng ít lỗ nhận được nó, và nó ra càng sớm. Khi các hạt là gel và dung môi là dung môi hữu cơ, phương pháp còn được gọi là *sắc kí thấm qua gel*, GPC.
:::

Hãy thử từng bước một trong @fig:avg-sort. Trước mỗi bước hãy nói màu nào sẽ dẫn đầu.

::: figure fig:avg-sort {fig=m1-03-sort-the-crowd interactive=sort-the-crowd width=1}
Các mạch có ba độ dài trên đường đi qua một cột, từng bước một. Ở mỗi bước một mạch có thể nghỉ trong một lỗ, và những mạch nhỏ nghỉ nhiều nhất. Đường đi của mỗi mạch do một chương trình bốc thăm.
:::

Ý tưởng này đến từ một bệnh viện. Năm 1955 ở London, Grant Lathe và Colin Ruthven tách phân tử lớn và nhỏ trên những hạt tinh bột ngậm nước. Năm 1959 Jerker Porath và Per Flodin đưa vào các gel dextran, một polymer của đường. Với chất dẻo thì cần một gel chịu được dung môi hữu cơ. J. C. Moore có nó năm 1964: những hạt polystyrene được buộc thành một tấm lưới [@wikipediasec2026]. Trước đó, Ross và Frolen viết, việc phân loại một polymer là "một công việc tẻ nhạt và tốn thì giờ" [@ross1972]. Người ta chia một mẫu thành nhiều phân đoạn và đo từng phân đoạn bằng các phương pháp của @sec:avg-one-push và @sec:avg-light. Với gel thì một mẫu mất chưa đến một ngày.

## Từ đồng hồ đến khối lượng {#sec:avg-calibration}

Ở cuối cột, một đầu dò canh chừng chất lỏng. Nó thấy ở mỗi lúc có bao nhiêu polymer đi qua. Vậy tờ giấy của máy ghi hiện ra một ngọn đồi: bên trái là những mạch đầu tiên và dài nhất, bên phải là những mạch cuối cùng và ngắn nhất.

Nhưng cái trục dưới ngọn đồi là một *thể tích*. Nó nói bao nhiêu chất lỏng đã ra khỏi cột từ lúc bắt đầu. Ở đầu ra của cái máy cũ có một ống xi phông nhỏ, tự đầy rồi tự xả, mỗi lần 5 mL, và mỗi lần xả để lại một dấu trên giấy. Vì thế người của năm 1972 tính bằng *lần xả*, tiếng Anh là "count". "Lần xả 34" nghĩa là 170 mL đã đi qua.

Mạch nào ra ở lần xả 34? Không lí thuyết nào nói cho bạn điều đó một cách đủ tin. Bạn phải gửi vào những mạch mà bạn đã biết khối lượng, rồi xem khi nào chúng ra. Đó là phép hiệu chuẩn của @sec:cal-where trong một bộ áo khác (@fig:avg-calibration).

::: figure fig:avg-calibration {fig=m1-03-calibration-curve width=1}
Phép hiệu chuẩn năm 1972: đường mà Ross và Frolen đưa ra, vẽ từ ba hằng số của họ. Các dấu trên đường đứng ở khối lượng mol của mười một chất đã xác định nó. Bài báo chỉ cho các điểm đo trong một hình, nên ở đây không vẽ những khoảng lệch nhỏ của chúng so với đường.
:::

Ross và Frolen dùng mười một chất. Hai chất là hydrocarbon tinh khiết có 36 và 94 nguyên tử carbon, và ở đây khối lượng mol chỉ việc đếm ra từ công thức: 506 và 1320 g/mol. Chín chất là các phân đoạn hẹp của polyethylene. Khối lượng mol của chúng đến từ áp suất thẩm thấu và từ ánh sáng, phương pháp này bên cạnh phương pháp kia. Qua tất cả các điểm này họ vẽ đường cong

$$ \log M = \qty{7.4}{} + \qty{0.106}{}\,v - \qty{0.0051}{}\,v^2 , $$ {#eq:avg-calibration}

với $v$ tính bằng lần xả và $M$ tính bằng g/mol [@ross1972].

::: example ex:avg-count-to-mass (Hai lần xả)
*Lần xả 34.* $\log M = 7{,}4 + 3{,}604 - 5{,}896 = 5{,}108$, vậy $M$ là $10^{5{,}108}$, khoảng 128 000 g/mol.

*Lần xả 40.* $\log M = 7{,}4 + 4{,}24 - 8{,}16 = 3{,}48$, vậy $M$ khoảng 3020 g/mol.

Sáu lần xả, 30 mL chất lỏng, và khối lượng mol đã giảm 42 lần.
:::

Đường cong thì dốc, và điều đó có cái giá của nó. Gần lần xả 36, thêm một lần xả nữa chia khối lượng mol cho 1,85. Vậy một sai số một phần mười lần xả, nửa mililit, làm khối lượng mol đổi 6 phần trăm. Mọi cái khéo của phương pháp nằm ở một cái bơm chạy đều và ở một cái cột không thay đổi. Ross và Frolen báo cáo rằng đường cong của họ giữ nguyên trong khoảng một năm chạy máy. Chỉ có điều sau mỗi lần khởi động, các cột cần hai ngày để ổn định.

Còn một mạch ra ở lần xả 28, trước mọi chất đã biết thì sao? Bạn có thể đặt 28 vào @eq:avg-calibration, và một con số sẽ hiện ra. Nhưng chưa ai thử đường cong ở đó. Những mạch đã biết đầu tiên, có 688 000 g/mol, ra gần lần xả 31. Bên trái chúng, đường cong là một niềm hi vọng chứ không phải một phép đo (@fig:avg-outside). Ở bên phải lần xả 42 cũng vậy.

::: figure fig:avg-outside {fig=m1-03-outside-the-calibration width=1}
Giữa các chất đã biết, đường cong là một cây cầu. Ở ngoài chúng, nó treo trong không khí. Tính từ vẫn ba hằng số ấy.
:::

## Cỡ không phải là khối lượng {#sec:avg-size-not-mass}

Có một cái bẫy trong tên của phương pháp. Nó xếp theo *cỡ*. Ta thì muốn *khối lượng*. Với các mạch cùng một loại, hai thứ đi với nhau, vì sợi chỉ dài hơn làm thành cuộn rộng hơn. Nhưng hãy lấy hai mạch có cùng khối lượng, một mạch thẳng và một mạch nhiều nhánh (@fig:avg-size-not-mass). Mạch có nhánh gọn hơn, như một bụi cây bên cạnh một dây leo. Nó tìm được nhiều lỗ hơn, nó ra muộn hơn, và phép hiệu chuẩn bằng mạch thẳng đọc nó *nhẹ hơn* sự thật.

::: figure fig:avg-size-not-mass {fig=m1-03-size-not-mass width=1}
Hai mạch có cùng số mắt xích. Mạch có nhánh chiếm ít chỗ hơn, và vì thế nó ra khỏi cột muộn hơn. Hình vẽ.
:::

Vẫn cái bẫy ấy chờ bạn nếu bạn hiệu chuẩn bằng polystyrene rồi gửi polyethylene vào. Khối lượng bằng nhau không có nghĩa là cuộn bằng nhau. Vì thế Ross và Frolen đã chịu khó làm ra các phân đoạn của polyethylene. Và vì thế một báo cáo tốt luôn nói cột đã được hiệu chuẩn bằng gì. Nếu một bài báo cho bạn một khối lượng mol đo bằng gel mà không nói điều này, bạn có quyền hỏi.

Bản thân ngọn đồi có thật thà không? Không hoàn toàn. Nếu bạn gửi vào những mạch giống hệt nhau, chúng không ra trong cùng một giọt. Có mạch ghé thăm nhiều hơn mạch khác vài lần, nên ngay cả chúng cũng cho một ngọn đồi hẹp. Vì vậy mỗi ngọn đồi đo được rộng hơn đám đông thật một chút. Ross và Frolen cũng đã xem điều này. Các phân đoạn của họ hẹp hơn mẫu nhiều, và họ cho rằng có thể bỏ qua nó.

Vì sao các cuộn lớn lên theo độ dài như chúng vẫn làm, và người ta tính các lỗ ra sao, thì thuộc về Tập M4.

::: check chk:avg-who-comes-first
@fig:avg-check-first cho thấy một đường ghi có hai đỉnh.

1. Đỉnh nào thuộc về các mạch dài hơn?
2. Chúng nặng gấp mấy lần các mạch kia? Hãy dùng @eq:avg-calibration.
3. Đỉnh thứ nhất thấp hơn. Điều đó có nghĩa là có ít mạch dài hơn mạch ngắn, hay có ít khối lượng trong chúng hơn, hay cả hai?
:::

::: figure fig:avg-check-first {fig=m1-03-check-who-comes-first width=1}
Những gì đầu dò đã vẽ. Mẫu do chúng tôi đặt ra, còn trục là trục của cái máy cũ.
:::
