---
title: Hai cách làm ấm nước
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/01-two-ways-to-warm-water.md
source_hash: 529b84b4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một căn hầm ở nước Anh, hai khối chì treo trên một sợi dây. Mỗi khối nặng 13 kg, bằng một xô nước lớn. Chúng hạ xuống từ từ, 160 cm trong 26 giây, và sợi dây làm quay một bộ cánh khuấy bằng đồng thau trong một thùng nước (@fig:acc-joule-apparatus). Khi chì chạm sàn, người ta tháo cánh khuấy ra khỏi dây, quấn dây kéo chì lên, rồi cho rơi lại từ đầu. Hai mươi lần. Tất cả mất 35 phút, và sau đó James Prescott Joule nhìn vào nhiệt kế. Nước đã ấm thêm khoảng một phần ba độ.

## Một lần rơi mà bạn đếm được {#sec:acc-fall}

Làm thế để làm gì? Vì trong chiếc máy này cái gì cũng đếm được. Chì có khối lượng, lần rơi có độ cao, nước có khối lượng và hai nhiệt độ. Không có gì cháy, và không có gì nóng. Nếu nước ấm lên thì nguyên nhân là khối chì đang rơi, hoặc là không khí trong hầm. Phần của không khí thì Joule đo riêng được.

::: figure fig:acc-joule-apparatus {fig=p3-02-joule-apparatus width=1}
Chiếc máy của Joule, vẽ đơn giản đi theo lời ông mô tả [@joule1850]. Các tấm chắn gắn trên thành thùng không cho nước quay theo cánh khuấy.
:::

Bạn đã biết công từ môn vật lí. Khi một vật nặng hạ xuống, trọng lực sinh công $w = mgh$. Trên đường xuống, khối chì không nhanh dần, nên nó không giữ năng lượng này dưới dạng chuyển động. Năng lượng đi theo sợi dây đến cánh khuấy, và cánh khuấy đẩy nước. Nước xoáy lên, đập vào các tấm chắn đứng yên, rồi lặng xuống.

::: example ex:acc-joule-1850 (Con số của Joule, từ bảng của chính ông)
*Hệ.* Nước trong thùng. Ta coi thùng và cánh khuấy như thêm một ít nước, đúng như Joule đã làm: 6,041 kg nước, cộng với phần kim loại đáng giá 0,275 kg nước, tổng cộng \qty{6.316}{kg}.

*Những gì đi qua ranh giới.* Công, đi dọc theo trục của cánh khuấy. Nhiệt cũng đi qua thành thùng, vì không khí trong hầm không có đúng nhiệt độ của nước. Joule đo phần này khi cánh khuấy đứng yên, rồi trừ nó đi.

*Công.* Hai khối chì cộng lại nặng \qty{26.32}{kg}. Trong hai mươi lần rơi, chúng hạ xuống tổng cộng \qty{32.0}{m}:
$$ w = \qty{26.32}{kg} \times \qty{9.81}{m/s^2} \times \qty{32.0}{m} = \qty{8262}{J}. $$
Một phần nhỏ mất đi ở các ròng rọc. Tính cả phần ấy và hai hiệu chỉnh nhỏ hơn, Joule được \qty{8226}{J}.

*Độ ấm lên.* Trung bình của bốn mươi thí nghiệm là 0,5632 °F, tức là \qty{0.313}{K}.

*Con số.* Muốn làm 1 g nước ấm thêm 1 K thì cần
$$ \frac{\qty{8226}{J}}{\qty{6316}{g} \times \qty{0.313}{K}} = \qty{4.16}{J/(g.K)}. $$

*Nhìn lại.* Với nước ở nhiệt độ này, giá trị ngày nay là 4,19. Một người chỉ có mấy quả nặng và mấy sợi dây đã lệch chưa đến một phần trăm.
:::

Hãy để ý xem hiệu ứng này nhỏ đến mức nào. Khối chì rơi một quãng bằng từ tầng mười của một toà nhà, vậy mà nước trong thùng chỉ ấm thêm một phần ba độ. Chưa người nấu bếp nào nhận thấy rằng khuấy súp thì súp ấm lên. Bây giờ bạn biết vì sao. Một lần rơi 1,60 m làm nước ấm thêm 0,016 K (@fig:acc-paddle).

::: figure fig:acc-paddle {fig=p3-02-paddle-in-water width=0.98 interactive=paddle-in-water}
Sổ của một lần rơi. Chì mất 413 J, và nước được thêm đúng chừng ấy. Ở đây ta bỏ qua phần mất ở các ròng rọc.
:::

Joule đọc được nhiệt kế của mình đến 1/200 độ Fahrenheit, bằng mắt thường. Chỉ nhờ thế ông mới làm được thí nghiệm này. Dù vậy, một thí nghiệm đơn lẻ vẫn là thứ lung lay. Trong @fig:acc-forty bạn thấy cả bốn mươi lần. Thấp nhất là 0,543 °F, cao nhất là 0,591 °F. Nếu chỉ xem ba lần đầu, bạn có tin ông không?

::: figure fig:acc-forty {fig=p3-02-forty-experiments width=0.98}
Bốn mươi độ tăng nhiệt độ sau khi hiệu chỉnh phần của không khí trong phòng, lấy từ bảng năm 1850 [@joule1850]. Đường kẻ là giá trị trung bình, 0,563 °F. Dải màu rộng một độ lệch chuẩn về mỗi phía, tức là 0,009 °F.
:::

Sau bốn mươi thí nghiệm, độ phân tán gần như đã tự triệt tiêu. Giá trị trung bình có độ không đảm bảo 0,0014 °F, tức là 0,3 phần trăm. Nhưng lấy trung bình thì không chống được một sai lầm có mặt trong cả bốn mươi lần. Một nhiệt kế chia vạch sai là một sai lầm như thế. Joule còn biết một sai lầm khác: chiếc máy rung và kêu, và cả tiếng kêu lẫn sự rung đều mang đi một ít năng lượng.

## Một con số cho mọi cách {#sec:acc-one-number}

Có thể đây chỉ là tính chất riêng của nước và đồng thau. Vì vậy Joule thay đổi mọi thứ ông thay đổi được. Ông khuấy thuỷ ngân bằng cánh khuấy sắt. Ông cọ hai miếng gang vào nhau. Ông đổi các khối nặng. Lần nào ông cũng hỏi cùng một câu: với lượng nhiệt này thì cần bao nhiêu công để làm một gam *nước* ấm thêm một độ?

Năm con số nằm cách nhau không quá nửa phần trăm (@fig:acc-five-numbers). Cọ hay khuấy cái gì cũng thế. Chì rơi nhanh hay chậm cũng thế. Một lượng công nhất định luôn làm ấm lên bằng nhau. Những thí nghiệm cũ hơn đã cho thấy rằng công làm vật nóng lên. Cái mới là: nóng lên *bao nhiêu* thì đã được định sẵn.

::: figure fig:acc-five-numbers {fig=p3-02-five-numbers-of-joule width=0.96}
Năm kết quả năm 1850, đổi ra jun cho một gam nước và một kelvin [@joule1850]. Đường gạch đứt là giá trị ngày nay cho nước ở 14 °C, 4,19.
:::

Bạn đã dùng con số này nhiều năm rồi. Số 4,18 J trong mọi phép tính nhiệt chính là con số của Joule, và đơn vị năng lượng mang tên ông. Trước ông, nhiệt có đơn vị riêng và công có đơn vị khác. Khi tỉ giá giữa hai đồng tiền không bao giờ đổi thì chẳng có lí do gì để giữ cả hai.

::: example ex:acc-falling-sand (Một trăm lần rơi trong một chiếc ống)
*Hệ.* Cát trong chiếc ống ở câu hỏi của mục "Dự đoán". Có người cầm ống trong tay và lật nó 100 lần.

*Những gì đi qua ranh giới.* Mỗi lần lật, tay nâng cát lên nửa mét. Đó là công. Rồi cát rơi, đập xuống đáy, và năng lượng toả ra giữa các hạt cát. Nhiệt thì ta tạm bỏ qua.

*Công cho mỗi kilôgam.* $100 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m} = \qty{490}{J/kg}$.

*Độ ấm lên.* Cát là thạch anh. Một gam thạch anh cần \qty{0.742}{J} cho một kelvin [@robie1995]. Vậy
$$ \Delta T = \frac{\qty{490}{J/kg}}{\qty{742}{J/(kg.K)}} = \qty{0.66}{K}. $$

*Nhìn lại.* Khối lượng đã bị triệt tiêu: nhiều cát hơn thì tốn nhiều công hơn, nhưng cũng cần nhiều hơn để ấm lên. Nhiệt kế nhà bếp có bước 0,1 °C, nên nó thấy được chuyện này. Nước thì chỉ ấm thêm 0,12 K, vì mỗi gam nước cần nhiều gấp 5,6 lần.
:::

## Khuấy hay đun? {#sec:acc-stir-or-heat}

Bây giờ đến câu hỏi của chương. Hai chiếc cốc đứng trên bàn. Mỗi cốc có 250 g nước ở 21 °C. Một giờ trước, cả hai đều ở 20 °C. Một cốc đã được khuấy rất lâu bằng cánh khuấy, cốc kia được đặt vài giây trên một tấm đế ấm. Có người làm lẫn mất nhãn (@fig:acc-stir-or-heat). Bạn có tìm ra được cốc nào là cốc nào không?

::: figure fig:acc-stir-or-heat {fig=p3-02-stir-or-heat width=0.98}
Hai đường đến một trạng thái. Trên cả hai đường, 1045 J đã đi qua ranh giới của nước. Sau đó, trong cốc không còn gì kể lại rằng đường nào đã được đi.
:::

Bạn không tìm được đâu. Hai cốc có cùng khối lượng, cùng áp suất và cùng nhiệt độ, nên chúng ở cùng một trạng thái (@sec:a-state-in-few-numbers). Chúng sôi ở cùng một điểm, uống vào thấy như nhau, và khi nguội trở lại thì cho cùng 1045 J. Nước không nhớ rằng cánh khuấy hay tấm đế đã làm nó ấm.

Vậy trong nước có một thứ đã tăng thêm như nhau ở cả hai cốc. Đó không phải là nhiệt, vì cốc được khuấy chưa hề tiếp xúc với thứ gì ấm hơn. Đó cũng không phải là công, vì không ai đẩy cốc kia. Nó cần một cái tên riêng, và mục sau sẽ đặt tên cho nó.

::: check chk:two-ways-to-warm-water
1. Joule cho chì hạ xuống từ từ. Vì sao rơi tự do thì sẽ làm hỏng thí nghiệm?
2. Một thác nước cao 50 m (@fig:acc-check-fall). Ở chân thác nước ấm hơn bao nhiêu, nếu không có nhiệt đi sang không khí và nước không bay hơi?
3. Câu trả lời có thay đổi không nếu mỗi giây nước đổ xuống nhiều gấp đôi?
4. Bạn khuấy một chén trà cho nguội, và nó nguội thật. Điều này có chống lại Joule không?
5. Có người nói: "Trong cốc được khuấy có công, còn trong cốc kia có nhiệt." Bạn sẽ hỏi lại điều gì?
:::

::: figure fig:acc-check-fall {fig=p3-02-check-fall-of-water width=0.86}
Dùng cho câu 2. Hai nhiệt độ chênh nhau bao nhiêu?
:::

Khối chì trên sợi dây, một bộ cánh khuấy và một nhiệt kế đã dẫn ta đến một đại lượng thuộc về nước chứ không thuộc về đường đi. Bây giờ ta viết được cuốn sổ.
