---
title: Những cảm biến đếm bằng dòng điện
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/05-sensors-that-count-a-current.md
source_hash: 37e0e4ee
translator: agent:vi-2026-12
reviewed_by: ""
---

## Oxygen đi qua một lớp màng {#sec:sen-oxygen}

Trong một con sông có oxygen, khoảng chín miligam trong một lít khi nước cân bằng với không khí ở 20 °C (@sec:bod-two-litres). Làm sao một cái que thấy được nó? Oxygen không có điện tích. Không màng nào nhận được từ nó một điện áp theo cách của @sec:sen-two-faces.

Nhưng một điện cực có thể *dùng hết* nó. Hãy cho một sợi dây platinum một điện áp mà tại đó nó trao electron cho mọi phân tử oxygen vừa đến:

$$ \ce{O2 + 2H2O + 4e- -> 4OH-} $$ {#eq:sen-oxygen}

Mỗi phân tử lấy bốn electron. Vậy dòng điện đếm các phân tử đi đến, từng giây một. Một điện cực bạc ở bên cạnh khép kín mạch.

Một sợi dây trần sẽ làm việc được một giờ. Chất bẩn bám lên nó, và các chất khác cũng lấy electron. Năm 1956, Leland Clark kể về một cách tốt hơn [@wikipediaglucosemeter2026]: ông đặt một lớp chất dẻo mỏng ở phía trước [@wikipediaclarkelectrode2026]. Oxygen đi qua được lớp màng ấy, còn muối và protein thì không.

::: figure fig:sen-oxygen-through-a-skin {fig=a3-11-oxygen-through-a-skin width=1}
Mặt cắt của một cảm biến oxygen, vẽ dày hơn thật rất nhiều. Oxygen đi qua lớp màng, và sợi dây dùng hết nó ngay lập tức. Vậy dòng điện cho biết oxygen đi qua nhanh đến đâu, và điều này tỉ lệ với oxygen ở bên ngoài.
:::

Hãy xem lớp màng làm gì. Nó là *bộ chọn*, vì nó giữ các chất khác ở ngoài. Và nó là bước chậm nhất. Ngay sát sợi dây không còn oxygen, còn ở bên ngoài thì oxygen vẫn đủ. Vậy dòng chảy qua lớp màng tỉ lệ với lượng ở bên ngoài (@law:way-fick-one). Tăng điện áp không giúp gì, vì sợi dây đã lấy hết những gì đi đến (@def:way-limiting-current).

Bây giờ cái hộp nguồn lại có mặt. *Nguồn* là điện áp cố định mà máy đặt vào sợi dây.

::: example ex:sen-river-oxygen (Oxygen trong một con sông)
Một cảm biến cho 0,02 µA trong nước không có oxygen và 2,40 µA trong nước đã nhận đầy không khí ở 20 °C, có 9,1 mg/L. Trong sông, cũng ở 20 °C, nó cho 1,86 µA. (Các dòng điện là một mô hình.)

*Trừ mức 0 đi:* $1{,}86 - 0{,}02 = 1{,}84$ và $2{,}40 - 0{,}02 = 2{,}38$.

*Tỉ số:* $1{,}84/2{,}38 = 0{,}773$. Vậy trong sông có $0{,}773 \times 9{,}1 = 7{,}0$ mg/L.

*Hãy nhìn mức 0.* Cảm biến này có mức 0, và bạn đo được nó. Trong nước không có oxygen, dòng điện giảm gần như hết.
:::

## Cảm biến biết ăn {#sec:sen-eats}

Có một cái giá. Một que đo pH để cái cốc lại y như trước. Còn cảm biến này *dùng hết* thứ mà nó đo.

::: example ex:sen-how-much-it-eats (Nó ăn bao nhiêu?)
Một dòng điện 1,0 µA chạy trong một giờ. Bao nhiêu oxygen đã mất?

Điện tích là $1{,}0 \times 10^{-6} \times 3600 = 3{,}6 \times 10^{-3}$ C. Với bốn electron cho mỗi phân tử, đó là $3{,}6 \times 10^{-3}/(4 \times 96\,485) = 9{,}3 \times 10^{-9}$ mol, tức là 0,30 µg.

Một lít nước sông có 9100 µg. Nó không cảm thấy gì. Một giọt 0,05 mL có 0,46 µg, và cảm biến sẽ lấy hết hai phần ba của giọt ấy.
:::

Ngay cả trong một xô đầy cũng có chuyện xảy ra. Khi nước *phía trước* lớp màng đứng yên, nó cạn dần oxygen, và số đọc giảm. Vậy nước phải chuyển động. Trong sông, nước tự làm việc này. Trong chai thì có một cái khuấy. Một số đọc giảm khi bạn ngừng khuấy là dấu hiệu rõ rằng bạn có một cảm biến loại này.

## Một enzyme trên que thử {#sec:sen-enzyme}

Tự nó, đường không cho điện áp nào và cũng không cho dòng điện nào. Nhưng có một phân tử nhận ra nó: một enzyme, glucose oxidase. Enzyme này lấy hai electron từ một phân tử glucose và chuyển chúng cho oxygen, hoặc cho một chất giúp việc khác [@wikipediaglucoseoxidase2026].

Năm 1962, Leland Clark và Ann Lyons đặt một lớp enzyme này lên một cảm biến oxygen [@wikipediaclarkelectrode2026]. Ở đâu có đường, enzyme dùng oxygen, và dòng điện giảm. Từ mức giảm ấy, họ đọc ra lượng đường.

Các que thử ngày nay làm việc này trong một bước. Một phân tử giúp việc nhận electron từ enzyme, đi lang thang đến một điện cực nhỏ và trao electron ở đó [@harveyacvoltammetry2026]. Bây giờ chính đường tạo ra dòng điện.

::: figure fig:sen-strip-with-an-enzyme {fig=a3-11-strip-with-an-enzyme width=1}
Ý tưởng của một que thử. Glucose gặp enzyme và cho đi hai electron. Một chất giúp việc mang chúng đến điện cực, và máy đọc một dòng điện. Đường ăn không tìm được chỗ nào trong enzyme và đi qua.
:::

Bây giờ bộ chọn là một *hình dạng*. Enzyme có một chỗ mà glucose vào vừa (@def:enz-active-site), còn các loại đường khác thì không vào được hoặc khó vào. Không loại thuỷ tinh nào và không tinh thể nào chọn giỏi được gần như thế.

Một enzyme cũng có giới hạn. Mỗi phân tử phục vụ hết glucose này đến glucose khác. Khi có ít đường, đường nhiều gấp đôi cho dòng điện gấp đôi. Khi có nhiều đường, mọi chỗ đều đã có khách, và thêm đường không đem lại gì thêm (@sec:mmk-law).

::: figure fig:sen-current-against-sugar {fig=a3-11-current-against-sugar width=1}
Dòng điện của một que thử theo lượng đường, tính bằng định luật của enzyme. Lượng đường được đếm theo bội số của lượng mà tại đó một nửa số chỗ có khách. Chỉ đoạn đầu là gần thẳng.
:::

Vậy thang đo của một que thử như thế là một đường cong, và nó chỉ tốt ở phần thấp. Nhà sản xuất có thể nắn cho nó thẳng bằng một lớp màng thứ hai cho đường đi vào chậm. Khi ấy lớp màng quyết định nhịp độ, như trong cảm biến oxygen, và enzyme luôn còn chỗ trống.

> **Người ta dùng những que thử như thế cho sức khoẻ của mình.** Chương này chỉ giải thích cái máy đo. Nó không nêu số đo máu của bất cứ ai và không đưa ra lời khuyên nào. Những câu hỏi như thế là việc của bác sĩ.

## Vôn hay ampe {#sec:sen-volts-or-amperes}

::: figure fig:sen-volts-or-amperes {fig=a3-11-volts-or-amperes width=1}
Hai họ cảm biến đặt cạnh nhau. Việc mà họ này làm giỏi thì họ kia thấy khó.
:::

Một cảm biến đo *điện áp* thì so sánh. Nó không lấy gì từ mẫu, và một thang đo của nó bao được mười bậc luỹ thừa của mười. Cái giá của nó là logarit: một milivôn là bốn phần trăm, ở bất cứ chỗ nào. Nó không có mức 0.

Một cảm biến đo *dòng điện* thì đếm những gì đi đến. Lượng gấp đôi thì dòng điện gấp đôi. Vậy một phần trăm của dòng điện là một phần trăm của lượng chất, và đây là nửa thứ hai của câu dự đoán. Nó có một mức 0 mà bạn đo được. Cái giá của nó: nó ăn, nó cần nước chuyển động, và lớp màng của nó già đi. Một lớp màng bị phủ rêu nhớt cho ít oxygen đi qua hơn, và khi có nắng thì chính lớp rêu ấy lại tạo ra một ít oxygen.

::: figure fig:sen-river-for-a-day {fig=a3-11-river-for-a-day width=1}
Oxygen trong một con sông chảy chậm từ sáng hôm trước đến sáng hôm sau, một mô hình. Ban ngày cây xanh tạo ra oxygen, và ban đêm mọi sinh vật dùng nó. Đường nét đứt là điều mà một cảm biến có màng bẩn ghi lại. Các chấm là những mẫu mà có người đã chuẩn độ.
:::

Hãy nhìn @fig:sen-river-for-a-day. Cảm biến cho *hình dạng* đúng. Nó thiếu một phần mười của mỗi giá trị, vì lớp màng của nó đã dày lên. Không số đọc riêng lẻ nào trông có vẻ sai. Chỉ các mẫu được chuẩn độ mới cho thấy điều đó (@lab:rdx-oxygen-in-the-river kể cách làm việc này). Một cảm biến treo dưới sông cả tháng cần những lần ghé thăm như thế, và chúng tốn tiền hơn cả cảm biến.

::: check chk:sen-volts-or-amperes
@fig:sen-check-volts-or-amperes cho thấy bốn cảm biến mà bạn có thể gặp trong nhà hoặc gần nhà.

1. Những cảm biến nào đọc điện áp, và những cảm biến nào đọc dòng điện?
2. Những cảm biến nào dùng mất một phần của thứ mà chúng đo?
3. Với cảm biến nào thì nước phải chuyển động?
4. Con số của một trong các cảm biến sai một phần trăm tín hiệu của nó. Với loại nào thì đó cũng là một phần trăm của lượng chất?
:::

::: figure fig:sen-check-volts-or-amperes {fig=a3-11-check-volts-or-amperes width=1}
Dùng cho @chk:sen-volts-or-amperes. Bốn cảm biến, mỗi cái có một dòng cho biết nó làm việc thế nào.
:::
