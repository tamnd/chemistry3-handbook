---
title: Tấm bản đồ chất lỏng
source: content/T3-green-chemistry/04-solvents/02-a-map-of-liquids.md
source_hash: ab79435e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một thứ bột, và nó không tan trong nước. Bạn thử gì tiếp theo? Trên kệ của một kho hoá chất có hàng trăm chất lỏng. "Giống thì hoà tan giống" là một quy tắc hay, nhưng giống *đến đâu* thì là giống? Mục này biến quy tắc ấy thành một khoảng cách.

## Ba con số cho một lực kéo {#sec:svt-three-numbers}

Các phân tử của một chất lỏng giữ lấy nhau. Bạn biết ba loại lực kéo từ P1. Mọi phân tử đều kéo nhau một chút, vì các đám mây electron của chúng chuyển động. Các phân tử có một đầu dương và một đầu âm thì kéo mạnh hơn. Và một nhóm OH có thể tạo liên kết hydrogen, còn mạnh hơn nữa.

::: figure fig:svt-forces {fig=t3-04-forces-behind-the-axes width=1}
Ba cặp phân tử, mỗi cặp cho một loại lực kéo. Chất lỏng nào cũng có loại thứ nhất, một số có loại thứ hai, ít chất có nhiều loại thứ ba.
:::

Người ta có thể gắn một con số cho mỗi loại. Hãy lấy năng lượng giữ các phân tử trong một xentimét khối chất lỏng lại với nhau. Chia nó thành ba loại, rồi lấy căn bậc hai của mỗi phần. Ba căn ấy là ba con số, và các nhà hoá học gọi chúng theo tên Charles Hansen.

::: definition def:svt-hansen (Tham số Hansen) {lean="none: một định nghĩa, không có gì để chứng minh"}
Ba **tham số Hansen** của một chất cho biết các phân tử của nó giữ nhau mạnh đến đâu: $\delta_\mathrm{D}$ bằng lực kéo của các đám mây electron chuyển động, $\delta_\mathrm{P}$ bằng lực kéo của các đầu mang điện, và $\delta_\mathrm{H}$ bằng liên kết hydrogen. Bình phương của chúng là năng lượng cho mỗi đơn vị thể tích, nên đơn vị của chúng là $\sqrt{\mathrm{MPa}}$. Khoảng cách giữa hai chất A và B là
$$ R_\mathrm{a} = \sqrt{4\,(\delta_\mathrm{D,A} - \delta_\mathrm{D,B})^2 + (\delta_\mathrm{P,A} - \delta_\mathrm{P,B})^2 + (\delta_\mathrm{H,A} - \delta_\mathrm{H,B})^2}. $$ {#eq:svt-hansen}
:::

Công thức là định lí Pythagoras trong một căn phòng, với một điều lạ: thừa số bốn trước hiệu thứ nhất. Nó đến từ kinh nghiệm. Có nó, các chất lỏng hoà tan một chất cho trước nằm trong một thứ gần như quả cầu; không có nó, chúng nằm trong một quả trứng dẹt. Chúng tôi dùng các giá trị của một bảng gồm 132 chất lỏng mà ai cũng có thể xoay trên màn hình [@larsen2021].

Có thể tin những con số như thế không? Đây là một phép thử. Ba phần phải cộng lại thành *toàn bộ* lực kéo, và chúng ta biết toàn bộ lực kéo từ một phía khác: đó là lượng nhiệt cần để làm chất lỏng bay hơi hết.

::: example ex:svt-heat-and-place (Ba chất lỏng nhìn từ hai phía)
Ethanol (dễ cháy) có ba con số 15,8; 8,8 và 19,4. Một mol cần 42,3 kJ để thành hơi ở 25 °C, nặng 46,07 g, và chất lỏng có khối lượng riêng 0,789 g/cm³. Hai phía có khớp nhau không?

*Từ tấm bản đồ.* Cộng các bình phương: $\delta^2 = 15{,}8^2 + 8{,}8^2 + 19{,}4^2 = 703$ MPa. Căn của nó là 26,5.

*Từ nhiệt.* Hơi còn phải đẩy không khí ra, và việc này tốn $RT = 2{,}5$ kJ trong 42,3 kJ. Vậy 39,8 kJ giữ một mol lại với nhau. Một mol chiếm $46{,}07/0{,}789 = 58{,}4$ cm³. Khi đó
$$ \delta^2 = \frac{39\,800\ \mathrm{J}}{\qty{58.4}{}\ \mathrm{cm^3}} = 682\ \mathrm{J/cm^3} = 682\ \mathrm{MPa}, $$
và căn của nó là 26,1.

*Nhìn lại.* 26,5 và 26,1, từ hai bảng không biết gì về nhau. Cũng bằng cách ấy, nước cho 47,8 và 47,9, còn hexane (dễ cháy, và gây hại cho thần kinh) cho 14,9 và 14,9. Vậy một vị trí trên bản đồ là một nhiệt hoá hơi được chia thành ba phần.
:::

## Hàng xóm {#sec:svt-neighbours}

Bây giờ mỗi chất lỏng là một chấm trong căn phòng. Hexane và heptane ngồi ở góc nơi hai trong ba con số bằng 0. Nước ngồi xa tất cả. Nó tự giữ mình chặt đến mức không có hàng xóm nào.

::: figure fig:svt-room {fig=t3-04-svt-room-of-liquids width=1 interactive=svt-room-of-liquids}
Mười hai chất lỏng và một chất rắn đặt ra trong căn phòng của ba con số. Trên màn hình, bạn có thể xoay căn phòng và hỏi khoảng cách của từng chất lỏng.
:::

Đây là mười hai chất. Bên cạnh mỗi tên là mối nguy hiểm chính ghi trên nhãn chính thức của nó, vì một chấm trên bản đồ trông thì vô hại, còn chất lỏng thì chưa chắc. Mỗi hàng mang số của chấm ấy.

| Số | Chất lỏng và mối nguy hiểm | $\delta_\mathrm{D}$ | $\delta_\mathrm{P}$ | $\delta_\mathrm{H}$ |
| --: | ------------------------------------------------ | ---: | ---: | ---: |
| 1 | nước, không thuộc loại nguy hại nào | 15,5 | 16,0 | 42,3 |
| 2 | ethanol, dễ cháy | 15,8 | 8,8 | 19,4 |
| 3 | 2-propanol, dễ cháy, gây kích ứng mắt | 15,8 | 6,1 | 16,4 |
| 4 | 1-butanol, cháy được, gây tổn thương mắt | 16,0 | 5,7 | 15,8 |
| 5 | acetone, dễ cháy, gây kích ứng mắt | 15,5 | 10,4 | 7,0 |
| 6 | ethyl acetate, dễ cháy, gây kích ứng mắt | 15,8 | 5,3 | 7,2 |
| 7 | butyl acetate, cháy được, gây buồn ngủ | 15,8 | 3,7 | 6,3 |
| 8 | toluene, dễ cháy, có thể gây hại cho thai nhi | 18,0 | 1,4 | 2,0 |
| 9 | heptane, dễ cháy, độc với sinh vật trong nước | 15,3 | 0,0 | 0,0 |
| 10 | hexane, dễ cháy, gây hại cho thần kinh | 14,9 | 0,0 | 0,0 |
| 11 | limonene, cháy được, gây dị ứng da, độc với sinh vật trong nước | 17,2 | 1,8 | 4,3 |
| 12 | dichloromethane, có thể gây ung thư | 17,0 | 7,3 | 7,1 |

::: remark rem:svt-near-dissolves-near (Gần thì hoà tan gần) {lean="none: một quy tắc kinh nghiệm"}
Một chất lỏng có nhiều khả năng hoà tan một chất nếu chấm của nó nằm gần chấm của chất ấy. Gần đến đâu? Với mỗi chất, người ta thử rồi tìm ra một bán kính. Bên trong bán kính ấy phần lớn chất lỏng dùng được, bên ngoài phần lớn thì không. Đây là một quy tắc kinh nghiệm. Nó nói nên tìm ở đâu trước, chứ không nói điều gì sẽ xảy ra.
:::

Một *chất rắn* nhận vị trí từ các dung môi của nó. Có người thử ba mươi chất lỏng và ghi có hoặc không bên cạnh mỗi chất. Rồi người ta tìm một quả cầu có các chữ "có" ở trong và các chữ "không" ở ngoài. Tâm của quả cầu là vị trí của chất rắn.

::: figure fig:svt-sphere {fig=t3-04-sphere-of-a-solid width=1}
Một lát cắt qua căn phòng, ở độ cao của chất rắn chúng tôi đặt ra. Hai trong mười hai chất lỏng nằm trong quả cầu bán kính 5 của nó. Con số thứ nhất gần như bằng nhau với mọi chất vẽ ở đây.
:::

## Hai hàng xóm kém làm thành một hàng xóm tốt {#sec:svt-blend}

Nếu không có chất lỏng nào đủ gần thì sao? Khi đó hãy trộn hai chất. Vị trí của một hỗn hợp nằm trên đoạn thẳng nối hai phần của nó, và tỉ lệ thể tích cho biết nó nằm ở quãng nào.

::: example ex:svt-blend (Một chỗ giữa hai chất lỏng)
Chất rắn chúng tôi đặt ra ngồi ở (16; 8; 12). Ethyl acetate và ethanol cách nó bao xa? Và một hỗn hợp gồm 60 phần ethyl acetate và 40 phần ethanol theo thể tích thì cách bao xa? Đây là một phép tính trên giấy. Không ai phải trộn gì cả.

*Ethyl acetate.* Các hiệu là 0,2; 2,7 và 4,8:
$$ R_\mathrm{a} = \sqrt{4 \times \qty{0.2}{}^2 + \qty{2.7}{}^2 + \qty{4.8}{}^2} = \qty{5.5}{}. $$

*Ethanol.* Các hiệu là 0,2; 0,8 và 7,4, và $R_\mathrm{a} = 7{,}5$.

*Hỗn hợp.* Vị trí của nó là $0{,}6 \times (15{,}8;\ 5{,}3;\ 7{,}2) + 0{,}4 \times (15{,}8;\ 8{,}8;\ 19{,}4) = (15{,}8;\ 6{,}7;\ 12{,}1)$. Các hiệu là 0,2; 1,3 và 0,1, và $R_\mathrm{a} = 1{,}4$.

*Nhìn lại.* Với bán kính 5 thì cả hai chất lỏng đều trượt, còn hỗn hợp nằm sâu bên trong. Nó gần hơn bất cứ chất nào trong mười hai chất lỏng đơn lẻ. Người chỉ thử các chất lỏng tinh khiết không bao giờ tìm ra điều này. Nhưng hãy nhìn cả cái giá: muốn dùng lại các phần của một hỗn hợp thì trước hết phải tách nó ra. Chúng ta trở lại chuyện này ở @sec:svt-where-lost.
:::

::: figure fig:svt-blend {fig=t3-04-blend-between-two width=1}
Mọi hỗn hợp của hai chất lỏng nằm trên đoạn thẳng. Hỗn hợp gần nhất có 58 phần ethyl acetate và 42 phần ethanol.
:::

## Chỗ tấm bản đồ không giúp được {#sec:svt-map-fails}

Năm 2021 một nhóm ở Thuỵ Điển muốn thay một chất lỏng. Họ in những lớp mỏng phát sáng, và mực của họ trước đó pha bằng chlorobenzene (có hại khi hít phải, độc với sinh vật trong nước). Họ lấy tấm bản đồ, tìm những chất lỏng có điểm số tốt hơn về sức khoẻ và môi trường, và thử bảy chất gần nhất theo thứ tự khoảng cách [@larsen2021].

::: figure fig:svt-map-fails {fig=t3-04-where-the-map-fails width=1}
Bảy chất lỏng xếp theo khoảng cách tới chất cũ, và điều đã xảy ra. Ba chất đầu hoà tan được các chất rắn, bốn chất sau thì không.
:::

Thứ tự thì đúng: các chất gần dùng được, các chất xa thì không. Tấm bản đồ đã đỡ được nhiều công. Nhưng hãy nhìn hai con số 5,7 và 6,2. Ranh giới nằm giữa chúng, và *không bảng nào nói cho ai biết nó ở đâu*. Người tin rằng 6 là gần thì dừng quá muộn, còn người tin rằng 5 là xa thì dừng quá sớm.

Còn nhiều điều nữa mà tấm bản đồ không thấy.

- *Nó không có nhiệt độ.* Bảng là cho 25 °C. Nhiều chất rắn tan tốt hơn hẳn trong chất lỏng ấm.
- *Nó không có tốc độ.* Một thứ nhựa có thể nằm trong quả cầu mà vẫn cần một ngày để trương lên.
- *Nó không biết phản ứng.* Một acid gỡ được đá phấn ra, dù không bản đồ nào đặt hai chất ấy cạnh nhau, vì chúng phản ứng. Khi đó chất lỏng khô đi thì không có gì trở lại.
- *Nó không có nhãn.* Hai chấm có thể ngồi cạnh nhau, và một trong hai chất cháy được hoặc gây hại cho thần kinh.

Vậy tấm bản đồ trả lời một câu hỏi trong bốn chiếc mũ, câu thứ nhất. Một chất lỏng có mang nhiệt giỏi không, có dễ rời sản phẩm không, có thể thở bên cạnh nó không: những điều ấy đứng ở các trang khác.

::: figure fig:svt-check-neighbour {fig=t3-04-check-nearest-neighbour width=1}
Một chất rắn X mới, cũng đặt ra, ở (16; 4; 9), và sáu chất lỏng. Con số thứ nhất của cả sáu chất đều gần 16, nên tờ giấy cho thấy gần như toàn bộ khoảng cách.
:::

::: check chk:svt-neighbour (Tự kiểm tra)
1. Bạn sẽ thử chất lỏng nào của @fig:svt-check-neighbour trước, và chất nào thứ hai? Hãy tính cả hai khoảng cách.
2. Trên tờ giấy này dichloromethane cách X 3,8. Trong căn phòng nó cách 4,3. Phần 0,5 còn thiếu từ đâu ra?
3. Chất gần nhất dễ cháy, và chất thứ hai cũng cháy được. Bây giờ bạn làm gì: lấy chất thứ ba, hay hỏi một câu khác trước?
:::
