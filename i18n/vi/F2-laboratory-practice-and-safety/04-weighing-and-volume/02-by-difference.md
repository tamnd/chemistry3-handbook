---
title: Cân lấy hiệu
source: content/F2-laboratory-practice-and-safety/04-weighing-and-volume/02-by-difference.md
source_hash: f97e99c4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc bánh cần 20 g mật ong. Bạn có thể cân mật ong trong một cái thìa rồi trút thìa vào tô. Nhưng khá nhiều mật ong sẽ không bao giờ rời cái thìa, và không ai biết là bao nhiêu.

Người làm bánh biết một cách hay hơn. Hãy đặt cả lọ mật ong đã mở, với cái thìa ở trong, lên cân rồi bấm nút về không. Múc mật ong ra, để nó chảy xuống tô cho đến khi bạn hết kiên nhẫn, rồi đặt thìa trở lại vào lọ. Trong @fig:wei-honey, bây giờ cân hiện −19 g. Vậy trong tô có 19 g. Múc thêm một chút nữa là xong.

::: figure fig:wei-honey {fig=f2-04-honey-by-difference width=1}
Mật ong, cân ngay trong lọ của nó. Lớp mật ong bám trên thìa ở bức cuối không gây hại gì: nó đã trở lại trên cân.
:::

Thế còn mật ong dính ở thìa thì sao? Đến cuối, nó ở trên cân hoặc ở trong tô. Không có chỗ thứ ba. Cả cái mẹo chỉ có thế, và nó đúng trong phòng thí nghiệm cũng như trong bếp.

## Phần ở lại trong thuyền cân {#sec:wei-left-over}

Bột không đến nỗi như mật ong, nhưng cũng đủ phiền. Bạn cân 5,02 g vào thuyền cân rồi trút vào bình. Vài hạt còn vướng ở các góc, như trong @fig:wei-boat-left-over. Nếu ghi 5,02 g vào sổ thì bạn đã ghi cả những hạt chưa bao giờ đến nơi.

::: figure fig:wei-boat-left-over {fig=f2-04-boat-left-over width=1}
Một thuyền cân với 5,02 g bột, lúc trút, và thuyền cân trở lại trên cân. Từ đầu đến cuối không ai bấm lại nút trừ bì.
:::

Bạn có thể tráng thuyền cân, nếu đằng nào trong bình cũng sẽ có nước. Hoặc bạn đặt thuyền trở lại lên cân. Cân hiện 0,06 g. Vậy 5,02 − 0,06 = 4,96 g đã vào bình, và bạn biết điều đó mà không phải nhặt lấy một hạt nào.

::: definition def:wei-by-difference (Cân lấy hiệu) {lean="none: một định nghĩa, không có gì để chứng minh"}
Khi **cân lấy hiệu**, bạn cân vật đựng cùng với mẫu trước khi lấy một phần ra, rồi cân lại sau đó. Khối lượng của phần đã lấy là
$$ m = m_\mathrm{before} - m_\mathrm{after}. $$ {#eq:wei-by-difference}
Bạn cân nơi mà mẫu rời đi, chứ không cân nơi mà mẫu đến.
:::

Với cân phân tích, người ta làm việc này bằng một [lọ cân]{.idx}, tức là một lọ thuỷ tinh nhỏ có nắp. @fig:wei-bottle-twice có ba bước.

::: figure fig:wei-bottle-twice {fig=f2-04-bottle-twice width=1}
Lấy một phần bột bằng cách cân lấy hiệu. Lọ luôn đậy nắp khi đứng trên đĩa cân. Các con số là một ví dụ.
:::

::: example ex:wei-bottle-twice (Một phần bột từ một chiếc lọ)
Lọ đậy nắp nặng 24,8613 g. Người ta gõ cho bột rơi vào một chiếc cốc, và bây giờ lọ đậy nắp nặng 22,7245 g. Trong cốc có bao nhiêu bột?
$$ m = \qty{24.8613}{g} - \qty{22.7245}{g} = \qty{2.1368}{g}. $$
Không ai cân chiếc lọ trống, và cũng không ai cần cân. Muốn lấy phần thứ hai, bạn lại gõ rồi cân thêm một lần: số đọc cuối của phần thứ nhất là số đọc đầu của phần thứ hai. Ba phần thì cần bốn lần cân, chứ không phải sáu.
:::

Bây giờ hãy hỏi xem phép lấy hiệu bỏ qua được những gì. Giả sử số nào cái cân hiện ra cũng cao hơn 0,0020 g. Cả hai số đọc đều cao quá chừng ấy, và hiệu của chúng không hề hay biết. Một dấu vân tay đã có trên lọ trước lần cân thứ nhất thì đến lần thứ hai vẫn còn đó, nên cũng tự triệt tiêu.

Phép lấy hiệu không bỏ qua điều gì xảy ra giữa hai lần đọc. Một dấu vân tay mới bị tính là bột chưa rời lọ. Những hạt rơi ra ngoài cốc bị tính là bột đã đến nơi, và đó là trường hợp tệ nhất, vì sẽ không có con số nào báo cho bạn biết. Vì thế, nhà hoá học cầm lọ bằng một dải giấy, nghiêng lọ ngay trên miệng cốc, và sau đó nhìn lại mặt bàn.

## Khối lượng nhỏ trên một cái cân thô {#sec:wei-share-of-the-step}

Phép lấy hiệu có cái giá của nó. Có hai số đọc, và mỗi số có bước số của riêng nó.

Một số hiện có bước $d$ giấu đi chỗ của bạn ở giữa hai bước. Chương 1 của Tập F3 đổi điều này thành một độ không đảm bảo đo chuẩn: $d/\sqrt{12}$, chưa đến một phần ba của một bước. Với một hiệu thì hai bình phương như thế cộng lại, nên
$$ u = \sqrt{\frac{d^2}{12} + \frac{d^2}{12}} = \frac{d}{\sqrt{6}} = \qty{0.41}{}\,d. $$ {#eq:wei-two-steps}

Dù bạn cân một thìa muối hay một túi bột mì thì vẫn là chừng ấy gam. Nhưng nếu tính theo phần của khối lượng thì khác hẳn.

::: example ex:wei-kitchen-scale (Ba thìa trên cân nhà bếp)
Một cái cân nhà bếp có bước số 1 g. Bước ấy giấu đi bao nhiêu phần trăm của khối lượng, khi bạn cân lấy hiệu 5 g, 50 g và 250 g?
$$ u = \frac{\qty{1.0}{g}}{\sqrt{6}} = \qty{0.41}{g}. $$
Với 5 g thì đó là $0{,}408/5 = 8{,}2$ phần trăm. Với 50 g là 0,82 phần trăm, và với 250 g là 0,16 phần trăm. Một cái cân bỏ túi có bước số 0,01 g giấu đi ít hơn một trăm lần: ở 5 g là 0,08 phần trăm.
:::

@fig:wei-share-of-the-step vẽ điều này cho mọi khối lượng. Đường nào cũng đi xuống theo cùng một kiểu: khối lượng gấp mười thì phần bị giấu còn một phần mười. Mỗi đường cắt đường đứt nét ở chỗ bằng 41 bước của chính cái cân ấy. Điều này đáng nhớ. *Một khối lượng cân lấy hiệu cần ít nhất 41 bước, nếu muốn số hiện giấu đi không quá một phần trăm.* Mọi cái sai khác của cân còn cộng thêm vào nữa.

::: figure fig:wei-share-of-the-step {fig=f2-04-share-of-the-step width=0.8 interactive=step-and-mass}
Bước số giấu đi bao nhiêu phần của một khối lượng, tính bằng một độ không đảm bảo đo chuẩn, theo phần trăm, cho ba cái cân. Khối lượng ở đây là cân lấy hiệu. Mỗi vạch trên trục gấp mười lần vạch trước. Dấu chấm là 5 g trên cân nhà bếp.
:::

Khi khối lượng quá nhỏ thì có hai lối ra. Dùng một cái cân mịn hơn, hoặc lấy nhiều mẫu hơn. Nhà hoá học nào được chọn thì chọn cách thứ hai trước, vì cách ấy không tốn gì.

Một cái cân bỏ túi có bước số 0,01 g không đắt, và nó đủ tốt cho mọi bài thực hành ở nhà trong tập này. Nhiều cái cân như thế chạy bằng pin cúc áo. Hãy để cân và pin của nó xa tầm tay trẻ nhỏ: trẻ nuốt phải pin cúc áo thì phải đến bệnh viện ngay lập tức.

## Một chất rắn uống nước từ không khí {#sec:wei-drinks-air}

Muối trong lọ rắc vón lại vào ngày ẩm trời. Các hạt đã lấy nước từ không khí. Với muối ăn thì chỉ phiền một chút, nhưng có vài chất rắn làm việc ấy nhanh đến mức bạn xem được ngay trên số hiện. Bạn đặt chất rắn xuống, và con số cứ leo lên, như đường cong phía trên trong @fig:wei-drinks-air. Natri hydroxide là một chất như thế, một chất rắn màu trắng gây bỏng da và mắt, và chỉ người đã qua huấn luyện mới lấy nó ra khỏi lọ.

::: figure fig:wei-drinks-air {fig=f2-04-solid-that-drinks-air width=0.8}
Một chất rắn hút nước, trong thuyền cân để hở và trong lọ đậy kín. Đây là hình phác dạng của hai đường cong. Đường phía trên leo nhanh đến đâu thì tuỳ chất rắn, tuỳ cỡ hạt và tuỳ không khí, nên các trục không ghi số.
:::

Trong những con số đang leo lên ấy, số nào đúng? Không số nào cả. Khi bạn đọc xong thì nó đã là chuyện cũ. Đừng chờ số hiện đứng yên, như bạn đã làm với chiếc bình ấm. Nó sẽ không đứng yên đâu.

Chiếc lọ đậy kín chấm dứt cuộc chạy đua. Nước trong không khí của phòng ở lại bên ngoài, và cả hai số đọc đều đứng yên. Chất rắn chỉ gặp không khí trong lúc rơi. Phần nước nó đã hút từ trước thì vẫn còn trong đó, và không cách cân nào lấy ra được. Vì vậy, nắp của lọ hoá chất phải đậy lại ngay, chứ không đợi đến lúc xong việc.

## Những hạt cuối cùng {#sec:wei-last-grains}

Bản hướng dẫn ghi 5 g. Trong thuyền cân của bạn có 4,93 g. Làm sao cho thêm phần còn thiếu vào mà không bị đổ ập xuống?

Hãy cầm thìa lấy hoá chất có một ít bột ở ngay trên thuyền cân, gần như nằm ngang, rồi lấy một ngón tay gõ vào cán, như trong @fig:wei-spoon-and-tap. Gõ một cái thì vài hạt rơi. Xoay cổ tay một cái thì cả đống rơi.

::: figure fig:wei-spoon-and-tap {fig=f2-04-spoon-and-tap width=1}
(a) Từng hạt một, nhờ một ngón tay gõ vào thìa. (b) Trong thuyền cân có quá nhiều: phần dư đi vào chỗ chất thải của chất này, và không bao giờ trở lại lọ.
:::

Còn nếu quá nhiều thì sao? Hãy lấy bớt ra bằng một cái thìa sạch, và đừng đổ trở lại vào lọ. Những hạt ấy đã nằm trên thìa, trong thuyền cân và ngoài không khí. Nếu chúng mang theo thứ gì thì một gam tiết kiệm được sẽ làm hỏng cả lọ, và những người dùng lọ sau bạn sẽ không ai biết. Vậy hãy lấy từng chút một, thì sẽ chẳng phải bỏ đi bao nhiêu.

Nhưng có cần phải đúng 5,00 g không? Gần như không bao giờ. Người mới học mất mười phút cho phần trăm gam cuối cùng. Người quen việc dừng ở 4,97 g, ghi 4,97 g, và tính với con số ấy. Khối lượng thì phải biết. Nó không cần phải tròn.

::: pitfall pit:wei-target-and-reading (Con số mà người ta muốn có)
"Hãy cân khoảng 5 g, thật chính xác" nghe như một câu đùa, nhưng đó là một yêu cầu rõ ràng. "Khoảng 5 g" nói phải lấy bao nhiêu. "Thật chính xác" nói phải biết rõ đến đâu lượng mình đã lấy. Con số trong sổ là con số cân đã hiện, và không bao giờ là con số trong bản hướng dẫn.
:::

::: check chk:by-difference
1. Một chiếc lọ nặng 31,4163 g trước khi gõ ra một phần bột, và 30,9021 g sau đó. Phần bột ấy là bao nhiêu?
2. Trong lúc gõ, vài hạt rơi ra bàn. So với lượng bột ở trong cốc, khối lượng ở câu 1 là quá lớn hay quá nhỏ?
3. Bạn cần 2 g men nở, chênh không quá 5 phần trăm. Một cái cân nhà bếp có bước số 1 g có đủ tốt không? Còn cái có bước số 0,1 g?
4. Một viên của một chất rắn hút nước nằm trên cái cân để hở. Bạn cùng nhóm nói: "Chờ cho số đứng yên đã." Bạn trả lời thế nào?
:::

Bây giờ bạn đã đưa được một khối lượng đã biết của một chất rắn đến nơi bạn muốn. Với chất lỏng thì phần lớn mọi người không cân. Họ nhìn vào một vạch trên thuỷ tinh, và ở đó mặt nước không nằm phẳng.
