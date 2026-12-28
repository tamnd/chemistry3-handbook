---
title: Quả nặng trên lò xo
source: content/M3-materials-chemistry/07-materials-that-answer-to-a-field/01-a-weight-on-a-spring.md
source_hash: 97429322
translator: agent:vi-2026-12
reviewed_by: ""
---
Hãy nhắm mắt lại và nghiêng đầu. Bạn biết ngay là đầu mình đang nghiêng. Ở tai trong, những tinh thể nhỏ calcium carbonate nằm trên một lớp lông mảnh. Khi đầu nghiêng, các tinh thể kéo lông về một phía, và dây thần kinh báo lại điều đó [@wikipediaaccelerometer2026]. Điện thoại cũng làm thế. Nó có một quả nặng nhỏ, một lò xo, và một thứ nhận ra lò xo nhường đi bao nhiêu.

## Điều mà điện thoại phải biết {#sec:fie-what-to-know}

Hãy treo một hòn đá vào sợi dây chun. Sợi dây dài ra, và nó thõng *xuống*. Cứ xoay cả căn phòng quanh hòn đá, sợi dây vẫn chỉ phía dưới ở đâu. Để xoay hình, điện thoại chỉ cần có thế. Nó không phải biết mình ở đâu, hay đi nhanh đến mức nào.

Chi tiết làm việc này được gọi là cảm biến gia tốc. Cái tên nói nhiều hơn điều chúng ta cần. Khi nằm trên bàn, nó chỉ 9,81 m/s², tức là sức hút của Trái Đất lên mỗi kilôgam. Khi rơi tự do, nó chỉ 0, vì quả nặng và cái khung cùng rơi, và lò xo không phải giữ gì cả [@wikipediaaccelerometer2026]. Nhiều thiết bị dùng nó để chọn giữa hình đứng và hình ngang. Một trong những thiết bị đầu tiên làm thế là Simputer, một máy tính nhỏ của Ấn Độ, năm 2004 [@wikipediaaccelerometer2026].

*Một quả nặng như thế lớn bao nhiêu?* Những cỗ máy loại này có các chi tiết từ một đến một trăm phần nghìn milimét, và phần lớn được làm từ silicon [@wikipediamems2026]. Quả nặng và lò xo của nó là một khối liền. Chúng tôi chưa tìm được nguồn nào cho kích thước của cảm biến trong điện thoại. Vì vậy chúng tôi chọn những con số tròn, nói rõ rằng đó là số tự chọn, rồi xem chúng có dùng được không.

## Nó dịch đi bao xa? {#sec:fie-how-far}

::: figure fig:fie-mass-between-plates {fig=m3-07-mass-between-plates width=1 interactive=mass-between-plates}
Một quả nặng trên lò xo giữa hai tấm đứng yên. Trong hình động, bạn nghiêng cái khung. Quả nặng đến gần tấm này và rời xa tấm kia. Độ dịch được vẽ lớn hơn 20 lần.
:::

Để tính độ dịch, bạn cần khối lượng và độ cứng vững của lò xo. Không ai đặt được một thứ như thế lên cân. Nhưng có một đường tắt. Gõ vào quả nặng trên lò xo thì nó rung, với số lần dao động riêng của nó trong một giây. Con số ấy chứa mọi điều chúng ta cần.

::: derivation der:fie-shift (Độ dịch từ tiếng rung) {lean="none: hai định luật cơ học ghép lại bằng một phép chia"}
*Chúng ta cần:* một lò xo kéo về với lực $Kx$ khi nó lệch đi $x$, và không có gì cọ xát.

1. Lúc nằm yên, sức hút của Trái Đất và lực của lò xo bằng nhau: $mg = Kx$. Vậy $x = g\,(m/K)$.
2. Quả nặng trên lò xo dao động với tần số $f_0 = \frac{1}{2\pi}\sqrt{K/m}$. Vậy $K/m = (2\pi f_0)^2$.
3. Thay bước hai vào bước một. Khối lượng và lò xo biến mất, chỉ còn tần số rung của chúng:
$$ x = \frac{g}{(2\pi f_0)^2} . $$ {#eq:fie-shift}

*Công thức nói gì.* Quả nặng rung chậm thì dịch xa, quả nặng rung nhanh thì hầu như không dịch. Tần số cao gấp mười thì độ dịch nhỏ đi một trăm lần.
:::

Hãy thử với một vật lớn: một quả nặng dao động mỗi giây một lần thì làm lò xo dài thêm 25 cm. Điều đó hợp với một hòn đá treo trên sợi dây chun dài.

::: figure fig:fie-shift-against-ring {fig=m3-07-shift-against-ring width=1}
Độ dịch do sức hút của Trái Đất theo tần số rung riêng của quả nặng, tính bằng @eq:fie-shift. Cả hai trục đi theo luỹ thừa của mười.
:::

## Từ độ dịch đến điện tích {#sec:fie-shift-to-charge}

Làm sao một mạch điện thấy được một độ dịch mà mắt không thấy? Nó dùng chính quả nặng làm một tấm kim loại. Hai tấm có diện tích $A$, cách nhau $d$ trong không khí hoặc trong chân không, có điện dung
$$ C = \frac{\varepsilon_0 A}{d} , \qquad \varepsilon_0 = \qty{8.854e-12}{F/m} . $$ {#eq:fie-plates}
Hằng số $\varepsilon_0$ là hằng số điện của khoảng không. Công thức này tốt khi khoảng cách nhỏ hơn nhiều so với bề rộng của hai tấm. Tấm lớn thì có chỗ cho nhiều điện tích hơn. Khoảng cách nhỏ thì một điện áp nhỏ đã tạo ra điện trường lớn, và chính điện trường giữ điện tích.

::: example ex:fie-up (Phía nào là phía trên?)
*Câu hỏi.* Một quả nặng có tần số rung 3 kHz. Nó đứng cạnh một tấm cố định rộng 0,2 mm², cách 2 µm. Khi điện thoại từ nằm ngang chuyển sang dựng đứng, điện dung thay đổi bao nhiêu? Các kích thước do chúng tôi tự chọn.

*Độ dịch.* Theo @eq:fie-shift, $x = 9{,}81/(2\pi \times 3000)^2 = \qty{27.6e-9}{m}$, tức là 27,6 nm. Đó là một trăm nguyên tử xếp cạnh nhau.

*Điện dung lúc trước.* $C = 8{,}854 \times 10^{-12} \times 0{,}2 \times 10^{-6}/(2 \times 10^{-6}) = \qty{8.85e-13}{F}$, tức là 0,885 pF.

*Độ thay đổi.* Khoảng cách giảm từ 2000 xuống 1972,4 nm, nên $C$ tăng 1,4 phần trăm. Đó là 12,4 fF.

*Nhìn lại.* Thế có nhiều không? Ở 1 V, điều đó nghĩa là $1{,}24 \times 10^{-14}$ C, tức là 77 000 electron. Một electron riêng lẻ thì khó đếm. Bảy mươi bảy nghìn thì dễ. Khi bạn lật điện thoại từ dựng đứng sang chúc ngược, quả nặng đi từ phía này sang phía kia, và độ thay đổi lớn gấp đôi.
:::

Vậy phương án thứ ba trong phần "Dự đoán" là đúng. Từ vị trí nằm ngang, nghiêng một độ làm quả nặng dịch nửa nanômét, và độ thay đổi là 0,2 fF. Cả chừng ấy cũng đã hơn một nghìn electron ở một vôn.

## Hai tấm tốt hơn một {#sec:fie-two-plates}

Có một cái bẫy. Điện dung cũng thay đổi khi điện thoại ấm lên trong túi bạn, vì các tấm và lò xo nở ra một chút. Một chiếc điện thoại xoay hình chỉ vì nắng chiếu vào thì chẳng ai muốn dùng.

Hãy nhìn lại @fig:fie-mass-between-plates. Quả nặng đứng giữa *hai* tấm. Khi nó dịch đi, một khoảng cách giảm và khoảng cách kia tăng. Khi mọi thứ ấm lên, cả hai thay đổi như nhau. Vì thế mạch điện lấy hiệu của hai điện dung. Độ nghiêng được tính hai lần trong hiệu ấy, 24,5 fF thay cho 12,4, còn phần lớn ảnh hưởng của nhiệt thì mất đi. Bạn sẽ gặp mẹo này ở mọi nơi phải đo một điều nhỏ bên cạnh một điều lớn hay trôi đi.

Một cặp tấm vẫn chưa biết đủ. Nó chỉ nhận ra phần sức hút dọc theo trục của chính nó. Ở gần vị trí nằm ngang, một độ làm quả nặng dịch 0,48 nm. Ở gần vị trí dựng đứng, độ cuối cùng chỉ làm nó dịch 0,004 nm, ít hơn một trăm lần. Điện thoại có ba quả nặng, hoặc một quả nặng với ba cặp tấm, cho trái và phải, cho trên và dưới, cho trước và sau. Chỗ nào cặp này mù thì cặp khác lại thấy rõ nhất.

## Sao không dùng lò xo mềm hơn? {#sec:fie-soft-spring}

Một quả nặng rung ở 300 Hz sẽ dịch đi 2,8 µm. Đó là tín hiệu lớn gấp một trăm lần mà chẳng tốn gì. Vì sao không ai làm thế?

Nó sẽ va vào tấm, vì tấm chỉ cách 2 µm. Một bước chân trên cầu thang cũng làm nó rung rất lâu. Và khi điện thoại rơi xuống sàn, lò xo phải chịu lực lớn hơn nhiều lần sức hút của Trái Đất. Lò xo cứng vững thì nhanh và khoẻ, nhưng đáp lại ít. Lò xo mềm đáp lại nhiều, nhưng chậm và dễ gãy. *Công việc là gì?* Để xoay một hình, sai vài độ cũng chẳng sao, và lò xo cứng vững là đủ. Để nhận ra một trận động đất ở xa, người ta dùng một quả nặng lớn và chậm, rồi đặt nó trong tầng hầm.

Còn vật liệu thì sao? Bạn đã biết lí do chọn silicon từ Chương 4. Lò xo silicon hoặc trở về chiều dài cũ, hoặc gãy. Lò xo bằng đồng mềm còn làm được điều thứ ba: nó có thể cong luôn. Khi ấy điện thoại sẽ tưởng rằng sàn nhà đã dời chỗ.

::: figure fig:fie-check-up {fig=m3-07-check-which-way-is-up width=1}
Dành cho phần tự kiểm tra. Quả nặng và hai tấm của một cảm biến, ở ba vị trí của điện thoại. Các độ dịch được vẽ lớn hơn thật rất nhiều.
:::

::: check chk:fie-a-weight-on-a-spring
1. Ở vị trí nào trong ba vị trí của @fig:fie-check-up thì trục của cảm biến nằm ngang? Ở vị trí nào thì đầu trên của hình vẽ hướng lên trên?
2. Một quả nặng thứ hai rung ở 6 kHz. Nó dịch đi bao nhiêu, và quả nào tốt hơn khi cả thiết bị bị lắc mạnh?
3. Điện thoại rơi khỏi bàn. Trong lúc rơi, quả nặng đứng ở đâu giữa hai tấm?
4. Có người nói "cảm biến đo xem tôi đi nhanh thế nào". Câu ấy sai ở đâu?
:::
