---
title: Bài tập
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/exercises.md
source_hash: bb3d62bc
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy 72,7 mN/m, 998 kg/m³ và 1,00 mPa s cho nước ở 20 °C [@iapws2014; @iapws2011], và $g = \qty{9.81}{m/s^2}$. Cho mọi ống nước ngắn trong chương này, bạn có thể dùng $h\,r = \qty{14.9}{mm^2}$. Mỗi bài có lời giải đầy đủ ở phần sau.

## Những bước đầu {#sec:wtn-short-ones}

::: figure fig:wtn-problem-three-drops {fig=p8-03-problem-three-drops width=1}
Ba giọt nước trên một lưới ô 1 mm.
:::

::: exercise exr:wtn-three-drops {level=1 kind=data}
(a) Hãy đọc bề rộng của chân và chiều cao của mỗi giọt trong @fig:wtn-problem-three-drops, rồi tính ba góc tiếp xúc theo @eq:wtn-cap.

(b) Theo cách nói của @def:wtn-contact-angle, nước thấm ướt chất rắn nào trong ba chất rắn?

(c) Góc của giọt B sai bao nhiêu, nếu bạn đọc chiều cao của nó sai 0,2 mm?
:::

::: exercise exr:wtn-six-pairs {level=1 kind=estimation}
Hãy xếp sáu cặp sau từ góc nhỏ nhất đến góc lớn nhất, và nêu lí do cho mỗi vị trí bằng một câu: nước trên thuỷ tinh sạch; nước trên cây nến; dầu ăn trên chảo thép sạch; nước trên lá bắp cải; nước trên cái đĩa còn một chút mỡ; thuỷ ngân trên thuỷ tinh. Ở chỗ nào bạn không chắc về thứ tự?
:::

::: exercise exr:wtn-three-heights {level=1 kind=computation}
Ba ống thuỷ tinh sạch có *bề rộng* 0,4, 1,0 và 2,0 mm. (a) Nước leo cao bao nhiêu trong mỗi ống? (b) Ống hẹp nhất được thay bằng một ống rộng như thế, nhưng thuỷ tinh của nó đã để trong phòng và cho góc 43,7°. Bây giờ nước cao bao nhiêu? (c) Vì sao câu trả lời cho ống 2,0 mm kém chính xác nhất?
:::

::: exercise exr:wtn-one-square {level=1 kind=computation}
Một giọt nước phủ 1,0 cm² Teflon, và một giọt khác phủ 1,0 cm² thuỷ tinh của phòng thí nghiệm, với góc 43,7°. (a) Cần bao nhiêu công để nhấc thẳng mỗi giọt ra? (b) Công cho Teflon sẽ nâng một giọt 50 mm³ lên cao bao nhiêu?
:::

::: exercise exr:wtn-young-in-inches {level=1 kind=data}
Năm 1805 Young viết rằng độ cao của nước trong một ống thuỷ tinh, nhân với bề rộng của ống, bằng 0,04 inch vuông [@young1805]. Một inch là 25,4 mm. (a) Từ đó suy ra sức căng bề mặt nào? (b) Nó thấp hơn giá trị đúng bao nhiêu? (c) Hãy nêu một điều ở những cái ống của ông có thể làm cho giá trị thấp.
:::

## Hai ý cùng lúc {#sec:wtn-two-ideas}

::: figure fig:wtn-problem-sponge {fig=p8-03-problem-sponge width=0.9}
Một miếng bọt biển khô, cao 15 cm, đứng với chân ngâm trong nước. Nó có những lỗ rộng theo ba cỡ.
:::

::: exercise exr:wtn-sponge {level=2 kind=estimation}
Miếng bọt biển trong @fig:wtn-problem-sponge có những lỗ rộng 1 mm, 0,2 mm và 0,05 mm, và nước thấm ướt nó tốt. (a) Mỗi loại lỗ đầy nước đến độ cao nào? (b) Bạn lấy miếng bọt biển ướt ra và giơ nó lên. Những lỗ nào để nước chảy đi? (c) Tay bạn phải tạo áp suất bao nhiêu để làm rỗng các lỗ 0,2 mm? Hãy so sánh với áp suất dưới bàn chân một người đang đứng, khoảng 15 kPa.
:::

::: figure fig:wtn-problem-two-marks {fig=p8-03-problem-two-marks width=0.9}
Một dải giấy có một đầu nhúng trong nước trà. Có người đã đánh dấu đầu vệt nước hai lần bằng bút chì và ghi thời gian bên cạnh mỗi dấu.
:::

::: exercise exr:wtn-two-marks {level=2 kind=data views=true}
(a) Hai dấu trong @fig:wtn-problem-two-marks có khớp với định luật căn bậc hai không? (b) Đầu vệt ở 10 mm vào lúc nào, và khi nào nó sẽ ở 100 mm? (c) Hãy vẽ đồ thị biến dải giấy này thành một đường thẳng, và nói độ dốc của nó gồm những gì. (d) Đầu vệt thật sẽ đến 100 mm sớm hơn hay muộn hơn? Hãy dùng @sec:wtn-a-real-strip.
:::

::: figure fig:wtn-problem-oil-under-water {fig=p8-03-problem-oil-under-water width=1}
Cùng một chất rắn, ba lần: nước trong không khí, dầu trong không khí, và dầu dưới nước. Góc thứ ba suy ra được từ hai góc đầu.
:::

::: exercise exr:wtn-oil-under-water {level=2 kind=derivation}
Trong không khí, nước có góc $\theta_1$ trên một chất rắn, và một loại dầu có góc $\theta_2$. Các sức căng là $\gamma_\mathrm{w}$, $\gamma_\mathrm{o}$, và $\gamma_\mathrm{ow}$ cho mặt chung giữa hai chất lỏng. (a) Hãy viết sự cân bằng của Young cho mỗi hình trong ba hình của @fig:wtn-problem-oil-under-water và chứng tỏ rằng
$$ \gamma_\mathrm{ow}\cos\theta_3 = \gamma_\mathrm{o}\cos\theta_2-\gamma_\mathrm{w}\cos\theta_1, $$
trong đó $\theta_3$ đo xuyên qua dầu. (b) Một loại dầu có 29,2 mN/m với không khí và 25,4 với nước [@dziza2020]. Dưới nước, nó làm gì trên thuỷ tinh sạch, nơi cả hai chất lỏng có góc 0° trong không khí? (c) Còn trên Teflon thì sao, nếu ở đó dầu có góc 40° trong không khí?
:::

::: exercise exr:wtn-posts {level=2 kind=computation views=true}
Một loại sáp có góc 105° trên miếng nhẵn, và bạn muốn 150°. (a) Với thung lũng đầy nước, bạn cần $r_\mathrm{w}$ bao nhiêu? (b) Với nước trên các đỉnh, bạn cần $f$ bao nhiêu? (c) Hãy coi nền gồm những cây cột vuông cạnh $a$ xếp thành hàng, mỗi cột trong một ô vuông cạnh $p$. Vẽ hai cột nhìn từ bên cạnh và một ô nhìn từ trên xuống. Tìm $p$ cho $f$ của bạn, và chiều cao $H$ của các cột cho $r_\mathrm{w}$ của bạn, cả hai theo bội số của $a$. (d) Ở chiều cao này, nước ngồi theo cách nào trong hai cách?
:::

::: figure fig:wtn-problem-four-panes {fig=p8-03-problem-four-panes width=1}
Bốn giọt nước trên những tấm kính thẳng đứng, từ A đến D, nhìn từ bên cạnh. Các con số là bề rộng của chân giọt, thể tích, và hai góc.
:::

::: exercise exr:wtn-four-panes {level=2 kind=estimation}
Những giọt nào trong bốn giọt của @fig:wtn-problem-four-panes chảy xuống? Con số $k$ trong @eq:wtn-hold có thể nằm giữa 0,5 và 1,2. Với giọt nào thì bạn không nói được?
:::

::: figure fig:wtn-problem-mercury {fig=p8-03-problem-mercury width=0.6}
Một ống thuỷ tinh trong thuỷ ngân, là mô hình trên giấy. Không ai đụng đến thuỷ ngân để làm bài này, vì hơi của nó độc [@epamercuryhealth2026].
:::

::: exercise exr:wtn-mercury-down {level=2 kind=derivation}
Thuỷ ngân có góc 140° trên thuỷ tinh, có 485 mN/m [@jasper1972] và 13 550 kg/m³. (a) Hãy dùng áp suất phía sau mặt cong và @fig:wtn-problem-mercury để cho thấy vì sao mức chất lỏng trong ống thấp hơn bên ngoài. (b) Nó thấp hơn bao nhiêu, nếu ống có bán kính 0,5 mm? (c) Một cái khí áp kế cũ có ống rộng như thế. Nó chỉ quá cao hay quá thấp, và vì sao người ta làm khí áp kế với ống rộng?
:::

::: exercise exr:wtn-letter-in-ink {level=2 kind=context}
Bạn viết một bức thư lên khăn giấy, và mực nhoè ra. Trên giấy viết thì không (@fig:wtn-ink-on-two-papers). (a) Giả sử các khe trong hai loại giấy rộng như nhau, và mực có góc 20° ở loại này và 89° ở loại kia. Trong cùng một thời gian, mực chạy trong khăn giấy xa gấp bao nhiêu lần? (b) Có người giặt một tờ giấy viết trong nước rồi phơi khô, và sau đó nó hút mực như khăn giấy. Nước có thể đã làm gì? (c) Vì sao một lớp áo có góc 120° không phải là lựa chọn tốt cho giấy viết?
:::

## Nghĩ lâu hơn {#sec:wtn-longer-ones}

::: figure fig:wtn-problem-energy-way {fig=p8-03-problem-energy-way width=0.95}
Mép giọt nước tiến ra một bước nhỏ $\mathrm{d}x$. Ba diện tích thay đổi.
:::

::: exercise exr:wtn-energy-way {level=3 kind=derivation}
Trong @sec:wtn-the-balance chúng ta đã dùng ba lực kéo. Bây giờ chỉ dùng năng lượng. (a) Trong @fig:wtn-problem-energy-way, mép tiến ra $\mathrm{d}x$. Hãy cho biết mỗi diện tích trong ba diện tích thay đổi bao nhiêu, cho một mét mép. (b) Viết sự thay đổi của năng lượng, và cho nó bằng 0. (c) Chuyện gì xảy ra với giọt nước nếu sự thay đổi ấy âm? (d) Vì sao theo cách này, phần $\gamma\sin\theta_\mathrm{c}$ không bao giờ xuất hiện?
:::

::: figure fig:wtn-problem-two-widths {fig=p8-03-problem-two-widths width=0.8}
Hai ống thuỷ tinh, mỗi ống gồm một đoạn rộng và một đoạn hẹp. Cả hai cắm trong nước.
:::

::: exercise exr:wtn-two-widths {level=3 kind=derivation}
Các đoạn rộng trong @fig:wtn-problem-two-widths có bán kính 0,50 mm, các đoạn hẹp 0,050 mm, và nước thấm ướt cả hai hoàn toàn. (a) Ống A rộng cho đến 5 cm phía trên mặt nước và hẹp ở phía trên nữa. Trong ống khô, nước lên cao bao nhiêu? (b) Ống B hẹp cho đến 5 cm và rộng ở phía trên nữa. Bây giờ nước lên cao bao nhiêu? (c) Ống A dài 40 cm. Người ta đổ đầy nó đến miệng rồi cắm vào nước. Nước dừng ở đâu? (d) Ống A có hai câu trả lời cho cùng một thứ nước ở cùng một độ cao. Trong chương này bạn đã gặp điều gì giống thế, và nó có nghĩa gì với một cánh đồng khô đi rồi lại ướt?
:::

::: exercise exr:wtn-corner {level=3 kind=derivation}
Hai tấm kính đứng thẳng trong nước. Chúng chạm nhau dọc theo một cạnh thẳng đứng và mở ra như một quyển sách, với một góc nhỏ $\beta$. (a) Hãy chứng tỏ rằng nước giữa hai tấm song song có khe hở $d$ leo đến $h = 2\gamma/(\rho g d)$. (b) Bây giờ hãy cho biết độ cao ở khoảng cách $x$ từ cạnh khép kín. Đó là đường cong nào? (c) Góc là 1,0°. Cách cạnh ấy 1,0 cm, nước cao bao nhiêu? (d) Công thức của bạn nói gì khi $x\to0$, và vì sao điều đó sai với những tấm kính thật?
:::

::: exercise exr:wtn-for-ever {level=3 kind=context}
Một quảng cáo viết: "Lớp phủ nano của chúng tôi giữ cửa sổ nhà bạn sạch mãi mãi. Nước không thể dính vào nó. Góc tiếp xúc là 110°." (a) Một cửa sổ có góc 110° có tự làm sạch được như lá sen không? Hãy dùng cả hai giới hạn của @def:wtn-superhydrophobic. (b) Bạn sẽ hỏi người bán con số nào, và vì sao nó có ích hơn 110°? (c) "Không thể dính" sai ở đâu? Hãy đưa ra một con số. (d) Người ta biết gì về cụm từ "mãi mãi"? (e) Nước trên thuỷ tinh vừa rửa sạch có góc gần 0°. Vì sao sau mưa, một cửa sổ như thế cũng có thể trông sạch?
:::

::: exercise exr:wtn-beetle {level=3 kind=context}
Trong sa mạc Namibia, sương mù từ biển kéo vào. Sách kể rằng một loài bọ cánh cứng thu sương bằng cái lưng có những bướu ưa nước trên một cái nền kị nước. Một nhóm nghiên cứu so sánh bốn loài bọ, hai loài có bướu và hai loài nhẵn [@norgaard2010]. Nước không thấm ướt lưng của loài nào cả. Chỉ một loài, là loài nhẵn, đứng chúc đầu xuống khi sương mù đến. Tính trên diện tích bằng nhau, các cái lưng khác nhau rất ít, và hai cái tốt nhất là của một loài có bướu và của loài nhẵn biết chúc đầu. (a) Những kết quả này không ủng hộ phần nào của câu chuyện trong sách? (b) Vì sao nước phải rời cái lưng sớm, nếu con bọ muốn thu được nhiều? Hãy dùng hai góc của một cái mép. (c) Vì sao độ nghiêng của thân quan trọng hơn hoa văn trên lưng? (d) Hãy lập kế hoạch cho một phép so sánh với bốn miếng chất dẻo để kiểm tra câu chuyện. Bạn giữ những gì như nhau?
:::

::: exercise exr:wtn-soil {level=3 kind=estimation}
Mưa đã làm đất đầy nước. Sau hai ngày, các khe rộng đã chảy hết nước, và cây sống bằng phần còn lại. Hãy lấy bán kính của một khe bằng một phần mười kích thước của hạt đất. (a) Mực nước ngầm nằm 1 m dưới rễ cây. Những khe nào vẫn còn đầy? (b) Rễ có thể kéo bằng khoảng 1,5 MPa. Nó lấy được nước từ những khe nào? (c) Hãy cho biết kích thước của những hạt đất giữ nước cho rễ. (d) Bạn dự đoán gì về cát có hạt 0,5 mm, về đất bột có hạt 20 µm, và về đất sét có hạt 1 µm?
:::
