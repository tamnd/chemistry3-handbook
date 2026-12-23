---
title: Dụng cụ nào cho việc nào
source: content/F2-laboratory-practice-and-safety/04-weighing-and-volume/04-the-tool-for-the-job.md
source_hash: 20a7e2f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tìm một cái ca đong trong bếp và nhìn vào một vạch của nó. Riêng cái vạch đã dày khoảng một milimét. Có bao nhiêu nước nấp dưới nó?

Một cái ca rộng khoảng 100 mm. Một lớp nước cao 1 mm trong ca là một cái đĩa, và cái đĩa ấy chứa 7,85 mL. Như thế là nhiều hơn một thìa cà phê, ngay dưới một cái vạch in. Chưa ai đọc sai gì cả, mà cái ca đã không biết thể tích của chính nó chính xác hơn một thìa cà phê.

Bây giờ hãy rót 25 mL vào ca. Đó là một vũng nước sâu 3 mm. Rót cũng 25 mL ấy vào những thứ khác, như trong @fig:wei-five-tools. Trong ống đong, nước đứng cao 14 cm. Trong burette, nước chiếm 24 cm. Vẫn là nước ấy, được kéo dài ra cho đến khi bạn thấy được từng phần nhỏ của nó.

::: figure fig:wei-five-tools {fig=f2-04-five-tools width=1}
25 mL nước trong năm dụng cụ, vẽ cùng một tỉ lệ. Burette vẽ bớt đi một đoạn ở nửa dưới.
:::

## Một milimét đáng giá bao nhiêu {#sec:wei-one-millimetre}

Kéo dài nước ra thì được lợi bao nhiêu? Đây là toàn bộ bí mật của đồ thuỷ tinh dùng để đong, và chỉ cần hai dòng.

::: derivation der:wei-one-millimetre (Một milimét đáng giá bao nhiêu) {lean="none: thể tích hình trụ, như trong hình học ở trường"}
Lấy một ống tròn có bề rộng bên trong là $D$, và để chất lỏng đứng cao quá một đoạn $\Delta h$. Phần chất lỏng thừa là một cái đĩa. Đáy của nó là một hình tròn có diện tích $\pi D^2/4$, và chiều cao của nó là $\Delta h$. Vậy sai số của thể tích là
$$ \Delta V = \frac{\pi D^2}{4}\,\Delta h. $$ {#eq:wei-one-millimetre}
:::

Bề rộng đi vào công thức dưới dạng bình phương. Làm ống hẹp đi một nửa thì cũng cái lỡ mắt ấy chỉ còn tốn một phần tư.

::: example ex:wei-one-millimetre (Một milimét trong bốn dụng cụ)
Sai 1 mm thì mất bao nhiêu trong một cái ca, hai ống đong và một burette? Với ống đong 25 mL, rộng 15 mm:
$$ \Delta V = \frac{\pi \times (\qty{15}{mm})^2}{4} \times \qty{1}{mm} = \qty{177}{mm^3} = \qty{0.18}{mL}. $$
Cũng tính như thế, cái ca rộng 100 mm cho 7,85 mL, ống đong rộng 28 mm cho 0,62 mL, và burette rộng 11,5 mm cho 0,10 mL. Từ cái ca đến burette, cái giá giảm đi 76 lần. @fig:wei-one-millimetre cho thấy bốn cái đĩa.
:::

::: figure fig:wei-one-millimetre {fig=f2-04-one-millimetre width=1}
Cũng một milimét trong bốn dụng cụ, và phía trên mỗi cái là phần nước của đĩa ấy, vẽ thành khối lập phương. Tất cả cùng một tỉ lệ.
:::

Các bề rộng ở đây là của đồ thuỷ tinh thông thường, nên hãy đo cái của bạn. Bạn có thể so quy tắc này với một danh sách. Phòng thí nghiệm quốc gia của Hoa Kỳ cho biết sai 1 mm ở cổ bình thì mất bao nhiêu: 0,078 mL khi cổ rộng 10 mm, và 0,314 mL khi cổ rộng 20 mm [@lembeck1974]. @eq:wei-one-millimetre cho ra đúng như vậy.

Vậy vì sao bình định mức thì phía dưới to mà phía trên lại thon? Phần bụng chứa thể tích, và không ai đọc ở đó. Cái vạch nằm ở cổ, nơi một milimét chẳng đáng bao nhiêu. Pipette một vạch cũng làm theo cách ấy, với phần bụng ở giữa. Một dụng cụ như thế biết đúng một thể tích và không biết thể tích nào khác. Đó là cái giá phải trả.

## Nhà sản xuất cho phép sai bao nhiêu {#sec:wei-maker-allows}

Mắt có cẩn thận đến đâu cũng vô ích nếu chính cái vạch nằm sai chỗ. Không nhà sản xuất nào đặt vạch đúng tuyệt đối. Vì vậy họ hứa rằng vạch không sai quá một lượng nào đó, gọi là [dung sai]{.idx} của dụng cụ. Với 25 mL, một danh sách năm 1959 cho phép ống đong sai 0,14 mL [@hughes1959]. Bình định mức, pipette hay burette thì được 0,03 mL. @fig:wei-tool-and-share có các cỡ khác. Con số ấy thường in ngay trên thuỷ tinh, sau dấu ±. Phải làm gì với nó thì Chương 5 của Tập F3 sẽ cho bạn biết.

::: figure fig:wei-tool-and-share {fig=f2-04-tool-and-share width=0.8 interactive=cylinder-too-large}
Mức sai mà danh sách năm 1959 cho phép, tính theo phần của thể tích [@hughes1959]. Mỗi vạch trên trục gấp mười lần vạch trước. Chấm đặc là ống đong và bình định mức, vòng tròn là pipette. Từ 10 mL trở lên, bình định mức và pipette có cùng giới hạn.
:::

@fig:wei-tool-and-share nói ba điều. Ống đong đúng đến khoảng nửa phần trăm, còn bình định mức hay pipette thì đến khoảng một phần mười phần trăm. Loại dụng cụ nào cũng tốt hơn khi nó lớn hơn. Và vì thế, đong một thể tích nhỏ bằng một dụng cụ lớn là một ý dở. Một ống đong 100 mL có thể sai 0,35 mL. Nếu bạn dùng nó để đong 10 mL thì đó là 3,5 phần trăm.

Vậy phải chọn thế nào? Trước hết hãy hỏi thể tích được phép sai bao nhiêu.

- Để rửa đồ thuỷ tinh, hoặc để đổ nước ngập một chất rắn, thì một chiếc cốc là đủ. Các vạch của cốc chỉ để ước chừng.
- Để hoà tan một thứ mà sau đó sẽ thêm nước cho đến vạch, hoặc để đong dung môi, hãy lấy ống đong.
- Để có một thể tích đã biết của một dung dịch mà kết quả phụ thuộc vào, hãy lấy pipette.
- Để pha một dung dịch cho đủ một thể tích đã biết, hãy lấy bình định mức.
- Với một thể tích mà bạn chưa biết trước, hãy lấy burette.

Việc gì cũng dùng dụng cụ tốt nhất thì không phải là làm giỏi. Lấy pipette để đong nước rửa thì mất của bạn mười phút mà chẳng được gì.

## Vào trong, hay ra ngoài {#sec:wei-in-and-out}

Hãy đổ nước ra khỏi một chiếc cốc rồi nhìn chiếc cốc ấy. Nó vẫn còn ướt. Với một cốc nước uống thì chẳng sao. Với một dụng cụ để đong thì bạn phải hỏi: cái vạch tính phần nước ở bên trong, hay phần nước chảy ra? @fig:wei-in-and-out cho thấy có cả hai loại.

::: definition def:wei-to-contain (Dụng cụ để chứa) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một dụng cụ làm **để chứa** thì có đúng thể tích ghi ở vạch, chừng nào chất lỏng còn ở bên trong. Trên thuỷ tinh có ghi "In" hoặc "TC". Bình định mức thuộc loại này.
:::

::: definition def:wei-to-deliver (Dụng cụ để xả ra) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một dụng cụ làm **để xả ra** thì cho chảy ra đúng thể tích ghi ở vạch. Lớp nước còn bám trên thành đã tính sẵn rồi. Trên thuỷ tinh có ghi "Ex" hoặc "TD". Pipette và burette thuộc loại này.
:::

::: figure fig:wei-in-and-out {fig=f2-04-in-and-out width=1}
Hai lời hứa. Bình định mức hứa về phần ở bên trong, và phần bạn rót ra thì ít hơn một chút. Pipette hứa về phần chảy ra, và bên trong đã có nhiều hơn một chút.
:::

Từ đó có hai điều mà người mới học hay làm sai. Nếu bạn pha dung dịch trong bình định mức cho đủ 100 mL rồi rót sang cốc thì trong cốc có ít hơn 100 mL. Và nếu bạn lấy nước tráng pipette rồi cho cả vào cốc, cho gọn gàng, thì trong cốc có nhiều hơn con số ở vạch. Lớp nước bám thành đã tính sẵn rồi.

## Pipette và giọt cuối cùng của nó {#sec:wei-pipette}

Pipette lấy chất lỏng từ phía dưới, nhờ một lực hút từ phía trên. Ngày trước người ta hút bằng miệng. Nhưng ngay khi đầu pipette không còn nằm trong chất lỏng nữa, không khí ùa vào, và thứ đang ở trong pipette phóng thẳng lên miệng. Không cần phải cẩu thả, chỉ một khoảnh khắc là đủ. Vì vậy, người ta hút pipette bằng một [quả bóp]{.idx}, và không bao giờ bằng miệng, kể cả với nước [@lembeck1974]. Thói quen thì không hỏi trong cốc có gì. @fig:wei-filler cho thấy loại quả bóp đơn giản nhất.

::: figure fig:wei-filler {fig=f2-04-filler-never-the-mouth width=1}
Một quả bóp bằng cao su hút thay cho miệng. Người ta bóp nó trước khi chạm vào pipette, để không thổi không khí vào dung dịch.
:::

Hãy xem một người làm việc này hằng ngày. @fig:wei-pipette-in-five có năm bước.

::: figure fig:wei-pipette-in-five {fig=f2-04-pipette-in-five width=1}
Pipette trong một bàn tay đã quen việc. Ở (b), quả bóp đang gắn. Từ (c) đến (e), một ngón tay đậy đầu trên, và hình không vẽ ngón tay ấy.
:::

1. Một ít dung dịch chạy một vòng bên trong rồi đi vào chất thải. Bây giờ thứ còn lại trên thành là dung dịch, chứ không còn là nước làm loãng nó nữa.
2. Đầu pipette nằm sâu dưới mặt dung dịch, và quả bóp hút chất lỏng lên quá vạch một chút.
3. Quả bóp rời ra, và một ngón tay khô đậy đầu trên lại. Một tờ khăn giấy thấm hết giọt ở mặt ngoài.
4. Đầu pipette chạm vào thành của cốc chất thải, với cái vạch ngang tầm mắt. Ngón tay cho vào một ít không khí, cho đến khi điểm thấp nhất nằm đúng vạch.
5. Đầu pipette chạm vào thành chiếc bình sạch, pipette đứng thẳng, và ngón tay buông ra. @fig:wei-last-drop cho thấy đầu pipette.

::: figure fig:wei-last-drop {fig=f2-04-last-drop width=1}
Đầu pipette, vẽ phóng to. Trong không khí, một giọt treo ở đó. Trên thành ướt, giọt ấy chảy đi. Đằng nào cũng còn một chút ở bên trong, và phần đó đã tính sẵn.
:::

Vì sao đầu pipette phải chạm vào thành? Trong không khí, một giọt cuối cùng bám ở đầu pipette, lúc to lúc nhỏ. Thành bình kéo nó đi, và lần nào cũng kéo như nhau, như trong @fig:wei-last-drop. Đó vẫn là thứ nước leo thành ở mục trước, và ở đây nó làm việc cho bạn.

Còn chút nước ở lại trong đầu pipette lúc cuối? Cứ để nó ở đó. Khi đặt vạch, nhà sản xuất đã để nó ở lại. Ngoại lệ duy nhất là loại pipette có một dải riêng ở gần đầu trên, làm ra để dùng quả bóp thổi cho hết [@hughes1959].

Dùng như thế thì pipette lặp lại giỏi đến kinh ngạc. Khi người đã qua huấn luyện thử một pipette 25 mL hai lần, hai thể tích khác nhau nhiều nhất là 0,005 mL [@lembeck1974]. Đó là một phần mười của một giọt.

## Một mililít ở nhà {#sec:wei-syringe}

Ở nhà bạn sẽ không có pipette. Với thể tích nhỏ, một ống tiêm nhựa mua ở hiệu thuốc là một dụng cụ tốt, loại không có kim, và chỉ dùng cho nước và cho các dung dịch vô hại của những bài thực hành ở nhà. Ống tiêm hẹp nên một milimét chẳng đáng bao nhiêu. Loại 1 mL có bề rộng bên trong chưa đến 5 mm. Trong ống ấy, một milimét là bao nhiêu? Chưa đến 0,02 mL. Chỗ để đọc có đánh dấu trong @fig:wei-syringe.

::: figure fig:wei-syringe {fig=f2-04-syringe-for-a-millilitre width=0.8}
Hãy đọc ở mép pít-tông chạm vào nước. Ở đây mép ấy đứng ở 3,0 mL.
:::

Với ống tiêm, có hai chuyện hay sai. Người ta đọc ở mép sau của pít-tông, hoặc ở giữa. Mép được tính là mép chạm vào nước. Và một bọt không khí thì chiếm chỗ của nước. Hãy chĩa đầu ống lên trên, gõ cho đến khi bọt nổi lên, rồi đẩy nó ra.

::: check chk:the-tool-for-the-job
1. Cổ một chiếc bình có bề rộng bên trong là 12 mm. Trong 1 mm chiều cao của cổ có bao nhiêu nước?
2. Bạn cần 50 mL nước để hoà tan một ít muối, rồi sau đó thêm nước cho đủ 250,0 mL dung dịch. Bạn lấy dụng cụ nào cho 50 mL, và dụng cụ nào cho 250,0 mL?
3. Bạn cùng nhóm cho 25 mL chảy ra khỏi pipette, rồi thổi nốt chút cuối cùng vào bình, "để không mất gì cả". Bây giờ trong bình có quá nhiều hay quá ít?
4. Bạn có một ống đong 25 mL và một ống đong 100 mL. Danh sách cho phép chúng sai 0,14 mL và 0,35 mL. Nếu bạn đong 20 mL bằng mỗi ống thì đó là bao nhiêu phần trăm?
:::

Bình định mức biết một thể tích, và pipette cũng vậy. Nhưng nếu bạn không biết trước mình cần bao nhiêu thì sao? Trong một phép chuẩn độ, đó chính là câu hỏi, và nó cần một cái ống có khoá.
