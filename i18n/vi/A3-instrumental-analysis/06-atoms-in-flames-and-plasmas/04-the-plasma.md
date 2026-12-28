---
title: "title: Plasma"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/04-the-plasma.md
source_hash: 44a0bd0f
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người mang đến một chai nước máy và hỏi về tám kim loại. Mỗi kim loại một ngọn đèn thì phải chạy tám lượt. Liệu cả tám có thể cùng phát sáng một lúc không? Khi ấy nhìn một lần là đủ. Muốn thế thì chỗ nóng phải nóng hơn ngọn lửa nhiều, để ngay cả kẽm cũng leo được lên bậc của nó.

## Một chất khí được cuộn dây nung nóng {#sec:flm-torch}

Không ngọn lửa nào làm được. Nhiệt của ngọn lửa đến từ các liên kết hình thành, rồi chính nhiệt ấy bẻ gãy các liên kết khác trong khí, nên ngọn lửa tự làm nguội mình. Ngọn lửa nóng nhất trong @fig:flm-hot-places vẫn ở dưới 3100 K. Vậy hãy bỏ hẳn sự cháy và nung nóng một chất khí từ bên ngoài.

Hãy lấy argon. Đó là chất khí gồm từng nguyên tử riêng lẻ, không có liên kết nào để bẻ gãy. Một cuộn dây quấn quanh đầu một cái ống, và dòng điện trong đó dao động qua lại chừng 30 triệu lần trong một giây [@wikipediaicp2026]. Một từ trường dao động theo nó. Các nguyên tử argon không cảm thấy từ trường này. Nhưng một tia lửa điện làm vài electron được tự do, và electron thì cảm thấy. Chúng bị lùa chạy vòng tròn, đập vào các nguyên tử argon và đánh bật thêm electron. Chỉ trong chốc lát, khí đầy electron và ion, và nó sáng như một mặt trời nhỏ.

::: definition def:flm-plasma (Plasma) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Plasma* là chất khí trong đó nhiều nguyên tử đã mất một electron, nên có các ion và các electron tự do bay khắp nơi. Nó dẫn điện. **Plasma cặp cảm ứng** lấy năng lượng từ một cuộn dây nằm bên ngoài nó.
:::

::: figure fig:flm-torch-fig {fig=a3-06-plasma-torch width=0.9}
Một cái đuốc plasma, vẽ cắt dọc, không theo tỉ lệ. Ba ống thạch anh lồng vào nhau. Sương của mẫu đi lên ở chính giữa, còn một dòng argon chảy dọc thành ngoài giữ cho thạch anh khỏi nóng chảy.
:::

Không ai nhìn thẳng vào plasma. Tia tử ngoại của nó làm hại mắt, và phương pháp của cơ quan nhà nước Hoa Kỳ đòi hỏi mọi người nhìn nó phải đeo đồ bảo vệ mắt [@epametals2001]. Cuộn dây có điện áp cao. Trong máy, cái đuốc đứng sau một cánh cửa, và chỉ phòng thí nghiệm có người được đào tạo mới làm việc với nó.

Sương đi qua đúng năm bước như trong ngọn lửa, chỉ là nhanh hơn. Ở chân đuốc, khí nóng chừng 10 000 K. Máy nhìn vào chỗ cao hơn cuộn dây từ 15 đến 20 mm, nơi nhiệt độ từ 6000 đến 8000 K [@harveyac21emission]. Một nguồn khác cho từ 5500 đến 6500 K [@wikipediaicp2026]. Hai nguồn đồng ý với nhau về độ lớn, và "7000 K" trên trang này nghĩa là một chỗ nào đó trong khoảng ấy.

::: figure fig:flm-height {fig=a3-06-plasma-by-height width=0.95}
Nhiệt độ trên đường đi lên. Hai chỗ có con số lấy từ một nguồn [@harveyac21emission]. Phần đường cong ở giữa và ở ngoài hai chỗ ấy là hình phác.
:::

*Vì sao nhìn lên cao như thế, nơi nguội hơn?* Ở gần cuộn dây, chính argon và các electron tự do phát ra ánh sáng mạnh đủ mọi màu. Lên cao hơn thì nền ấy yếu, mà kim loại vẫn sáng.

## 7000 K làm được gì {#sec:flm-seven-thousand}

Hãy quay lại bảng của @sec:flm-zinc. Từ 2500 K đến 7000 K, phần nguyên tử bị kích thích tăng

- với natri (sodium), từ $1{,}7 \times 10^{-4}$ lên 0,09, tức 530 lần;
- với calcium (canxi), từ $3{,}7 \times 10^{-6}$ lên 0,023, tức 6300 lần;
- với kẽm, từ $6 \times 10^{-12}$ lên $2 \times 10^{-4}$, tức 33 triệu lần.

Bậc càng cao thì càng được lợi nhiều. Trong plasma, những khác biệt lớn giữa các nguyên tố thu hẹp lại. Vì thế một chỗ nóng duy nhất dùng tốt cho gần như tất cả.

Và còn món quà thứ hai. Nhiều nguyên tử mất một electron. Với chừng sáu mươi nguyên tố, hơn chín phần mười số nguyên tử là ion [@wikipediaicp2026]. Ion cũng có những vạch sắc nét. Nó là nguyên tử bớt đi một electron, và nó có cái thang riêng của mình. Trong ngọn lửa, ion là phần mất mát. Trong plasma, ion làm việc: trong tám vạch của bảng tiếp theo, năm vạch là của ion [@kramida2024].

## Một bảng các vạch {#sec:flm-lines}

Ánh sáng của plasma đi đến một cách tử, và cách tử trải tất cả các vạch ra cạnh nhau. Máy có một đầu dò thì đi từ vạch này sang vạch khác. Máy có nhiều đầu dò thì đọc chúng cùng một lúc.

::: figure fig:flm-all-at-once {fig=a3-06-all-elements-at-once width=1}
Tám vạch trên một trục, mỗi kim loại một vạch [@epametals2001]. Hình cho thấy vị trí chứ không cho thấy lượng: các độ cao khác nhau chỉ để có chỗ viết tên.
:::

Bảng này lấy từ một phương pháp của Cơ quan Bảo vệ Môi trường Hoa Kỳ dùng cho kim loại trong nước [@epametals2001]. Cột thứ ba cho biết vạch là của ai, theo cơ sở dữ liệu về các vạch nguyên tử [@kramida2024].

| Kim loại | Vạch, nm | Của | Giới hạn, µg/L | Giá trị hướng dẫn về mùi vị và màu, µg/L |
| --- | --- | --- | --- | --- |
| manganese (mangan) | 257,610 | ion | 1,4 | 50 |
| kẽm | 213,856 | nguyên tử | 1,8 | 5000 |
| đồng | 324,754 | nguyên tử | 5,4 | 1000 |
| sắt | 259,940 | ion | 6,2 | 300 |
| nickel (niken) | 231,604 | ion | 15 | |
| natri | 588,995 | nguyên tử | 29 | |
| calcium | 315,887 | ion | 30 | |
| magnesium (magie) | 279,079 | ion | 30 | |

Giới hạn bằng ba lần độ phân tán của mẫu trắng, như trong Chương 3. Phương pháp gọi những con số này là để tham khảo, và nói rằng mỗi phòng thí nghiệm phải tự tìm ra con số của mình. Cột cuối là các giá trị của chính cơ quan ấy về mùi vị, màu và vết ố. Chúng là lời khuyên chứ không phải luật [@epasecondary2026]. Chỗ nào trang ấy không có giá trị thì chúng tôi để trống.

::: figure fig:flm-limits {fig=a3-06-limits-of-eight-metals width=1}
Các giới hạn trong bảng vẽ thành điểm, và các giá trị hướng dẫn vẽ thành vạch, ở những kim loại có giá trị ấy. Thang đo đi theo luỹ thừa của mười.
:::

::: example ex:flm-iron-in-tap-water (Sáu micrôgam sắt)
Quay lại câu hỏi mở đầu. Một lít nước máy có 6 µg sắt. Plasma này có tìm ra không?

*So sánh:* giới hạn của sắt là 6,2 µg/L. Mẫu nước nằm ngay ở giới hạn, thấp hơn một chút.

*Phòng thí nghiệm viết gì?* Không viết "0", và cũng không viết "6". Họ viết "không phát hiện, nhỏ hơn 6,2 µg/L".

*Như thế có đủ tốt không?* Tuỳ câu hỏi. Nếu có người muốn biết vì sao nước để lại vết ố nâu, thì giá trị hướng dẫn là 300 µg/L, gấp 48 lần giới hạn. Câu trả lời chắc chắn: không phải do sắt trong chai này. Nếu có người muốn so sánh hai con suối trong, người ấy cần một giới hạn tốt hơn, chẳng hạn giới hạn của lò graphite.
:::

Natri là một bất ngờ nhỏ. Trong ngọn lửa, nó là một trong những nguyên tố sáng nhất, vậy mà trong plasma giới hạn của nó thuộc loại kém. Một lí do nằm ngay trong bảng. Vạch này là của nguyên tử, mà trong plasma phần lớn nguyên tử natri đã thành ion.

## Một ngọn đèn hay tất cả các vạch {#sec:flm-which-one}

::: figure fig:flm-which {fig=a3-06-one-lamp-or-all-lines width=1}
Ngọn lửa, lò graphite và plasma đặt cạnh nhau: chúng cần gì, cho gì, và nhanh đến đâu [@harveyac21atoms; @harveyac21emission].
:::

Plasma còn một điểm mạnh nữa. Lượng kim loại tăng gấp đôi thì ánh sáng tăng gấp đôi, và điều này đúng suốt bốn đến năm luỹ thừa của mười. Trong ngọn lửa, nó chỉ đúng suốt hai hoặc ba [@harveyac21emission]. Vậy trong cùng một lượt chạy, máy đọc được 20 µg/L manganese và 50 mg/L calcium, mà không ai phải pha loãng nước ở giữa chừng.

Vậy plasma có phải là máy tốt nhất không? Câu hỏi này không có câu trả lời. Một phòng thí nghiệm cần đo đồng trong năm mẫu mỗi tuần thì không cần một plasma chạy cả ngày. Một phòng chỉ có một giọt mẫu duy nhất thì cần lò graphite, vì bộ phun ngốn hàng mililít. Một phòng có hai trăm mẫu nước và tám kim loại sẽ phải chạy 1600 lượt nếu dùng đèn. Hãy hỏi trước: bao nhiêu mẫu, bao nhiêu nguyên tố, và lượng nhỏ đến đâu. Rồi hãy chọn.

::: figure fig:flm-check-list {fig=a3-06-check-read-line-list width=0.9}
Dùng cho phần tự kiểm tra: một danh sách ngắn các vạch. Cái khe cho qua một dải 0,035 nm, như trong máy của phương pháp nói trên.
:::

::: check chk:flm-plasma
1. Hai vạch nào trong @fig:flm-check-list có thể gây rối cho nhau?
2. Một báo cáo viết "nickel: 0 µg/L". Phòng thí nghiệm đã dùng máy của bảng trên. Hãy viết lại dòng này.
3. Vì sao plasma không làm nóng chảy chính cái ống của nó?
4. Nhìn @fig:flm-limits. Trong những kim loại có giá trị hướng dẫn, kim loại nào có khoảng cách giữa giới hạn và giá trị hướng dẫn nhỏ nhất?
:::
