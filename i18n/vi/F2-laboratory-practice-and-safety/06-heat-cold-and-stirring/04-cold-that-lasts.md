---
title: Cái lạnh bền lâu
source: content/F2-laboratory-practice-and-safety/06-heat-cold-and-stirring/04-cold-that-lasts.md
source_hash: dc59b3e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một ca nước lấy từ tủ lạnh và một bát nước đá. Cái nào giữ lạnh được một chai nước qua một buổi chiều hè dài?

Ai cũng chọn nước đá. Phần lớn sẽ nói: "vì nó lạnh hơn". Nhưng hãy đổ nước vào bát đá, đợi một chút, và nhiệt kế chỉ 0 °C. Như thế chỉ kém ca nước có năm độ. Lí do là một chuyện khác.

## Nước đá trả bằng nhiệt, không trả bằng độ {#sec:bat-ice-pays}

Khi nhiệt vào nước lạnh, nước ấm lên. Khi nhiệt vào nước có đá, một phần đá tan ra, và nhiệt độ đứng yên tại chỗ. Đó là nồi nước sôi của mục trước lật ngược lại. Ở đó phần nhiệt thêm vào tạo ra hơi, ở đây nó tạo ra nước, và chừng nào còn cả hai thì nhiệt kế còn đứng yên.

Mà làm tan đá thì cần nhiều nhiệt, nhiều hơn phần lớn mọi người đoán.

::: example ex:bat-ice (100 g nước đá làm được gì)
Trong lúc tan, 100 g nước đá lấy đi bao nhiêu nhiệt? Chừng ấy nhiệt làm 250 g nước lạnh đi bao nhiêu độ?

Một mol nước đá cần 6007 J để tan [@feistel2006, table 19]. Một mol là 18,02 g, vậy một gam cần 333 J, và 100 g cần 33,3 kJ. Với nước,
$$ \Delta T = \frac{\qty{33300}{J}}{\qty{250}{g} \times \qty{4.18}{J/(g K)}} = \qty{32}{K}. $$
Vậy 100 g nước đá có thể đưa 250 g nước từ 32 °C xuống 0 °C.

Nếu lúc đầu nước ở 40 °C thì sao? Muốn đưa nó xuống 0 °C thì phải lấy đi $250 \times 4{,}18 \times 40 = \qty{41800}{J}$, mà đá chỉ lấy được 33 300 J. Đá tan hết, và còn lại 8500 J. Chúng làm toàn bộ 350 g nước ấm lên $8500/(350 \times 4{,}18) = \qty{5.8}{K}$. Kết thúc ở 5,8 °C, và không còn đá.
:::

Bạn có thể kiểm tra phép tính này trong bếp, với nước ấm từ vòi ở 40 °C và không nóng hơn, một cái cân và một nhiệt kế không có thuỷ ngân. Kết quả sẽ cao hơn vài độ, vì cốc và không khí cũng mang nhiệt vào. Nhiều cái cân chạy bằng pin cúc áo. Hãy để cân và pin của nó ở nơi trẻ nhỏ không với tới: một đứa trẻ nuốt phải pin cúc áo thì cần đến bệnh viện ngay lập tức [@poisoncontrolbattery2026].

Một cái bể như thế giữ được bao lâu? Hãy lấy phần nó nhận được chia cho phần nhiệt đi vào.

::: example ex:bat-how-long (Một buổi chiều với 500 g nước đá)
Một cái bát chứa 500 g nước đá và 1000 g nước ở 0 °C. Từ căn phòng và từ chiếc bình, nhiệt đi vào 20 W. Bát giữ được 0 °C trong bao lâu? Cũng chừng ấy nhiệt sẽ làm gì với 1500 g nước lạnh không có đá?

Đá nhận được $500 \times 333 = \qty{167000}{J}$. Mỗi giây 20 J thì đủ cho 8300 s, tức 2,3 giờ.

Nước không có đá thì ấm lên suốt. Cũng sau 2,3 giờ ấy, nó nhận cùng 167 000 J, và ấm hơn $167000/(1500 \times 4{,}18) = \qty{27}{K}$. Từ lâu trước đó nó đã ấm bằng căn phòng rồi.
:::

Trong @fig:bat-ice-holds-zero bạn theo dõi được cả hai cái bát suốt buổi chiều.

::: figure fig:bat-ice-holds-zero {fig=f2-06-ice-holds-zero width=1}
Hai cái bát của ví dụ, tính với 20 W đều đặn cho đến khi bát ấm bằng căn phòng. Với một cái bát thật, mấy độ cuối đến chậm hơn, vì chênh lệch nhỏ thì nhiệt vào ít hơn.
:::

Còn lại bao nhiêu thời gian thì bạn cũng nhìn ra được. Không nhiệt kế nào nói điều đó, vì nó chỉ 0 °C cho đến khi cục đá cuối cùng tan hết. Hãy nhìn vào đá.

## Đá với nước, không chỉ có đá {#sec:bat-ice-water}

Một bát đầy đá trông lạnh hơn một bát đá với nước. Với một chiếc bình thì nó kém hơn. Bình cầu chỉ chạm vào các cục đá ở vài điểm, giữa các điểm ấy là không khí, và từ chuyện ống sinh hàn bạn đã biết không khí làm được ít đến thế nào. Nước lấp đầy các khe và chạm vào thuỷ tinh ở khắp nơi [@nichols2026cold]. Chính nước làm lạnh bình, còn đá làm lạnh nước.

Vậy một bể nước đá tốt là một hỗn hợp đặc. Khi bạn khuấy thì các cục đá di chuyển, và nước dâng ngang mức chất lỏng trong bình. Vì sao trong bình cũng phải khuấy thì bạn đã biết. @fig:bat-ice-with-water cho thấy chỗ khác nhau.

::: figure fig:bat-ice-with-water {fig=f2-06-ice-with-water width=1}
Ở (a), bình chạm vào vài cục đá, phần thành còn lại nằm trong không khí. Ở (b), nước chạm vào bình ở khắp nơi.
:::

## Lạnh hơn nước đá {#sec:bat-colder}

Với nhà hoá học, không độ chưa phải là lạnh. Có những phản ứng chỉ chạy yên ổn ở −78 °C, và có những cái bẫy lạnh bằng thuỷ tinh treo trong một thứ ở −196 °C. Cái gì giữ được những nhiệt độ như thế?

Vẫn là mẹo ấy: một thứ đang chuyển thể. Đá khô là carbon dioxide ở thể rắn. Ở áp suất thường nó không nóng chảy mà đi thẳng sang thể khí, ở −78,5 °C. Nitrogen lỏng sôi ở −196 °C [@pubchem2026, compounds 280 and 947]. Chừng nào bể thứ nhất còn chất rắn và bể thứ hai còn chất lỏng thì nhiệt độ còn giữ nguyên. Người đã qua đào tạo cho đá khô vào một chất lỏng không đông lại, cũng vì lí do khiến bạn đổ nước vào giữa các cục đá. @fig:bat-cold-ladder đặt chúng lên cùng một thang.

::: figure fig:bat-cold-ladder {fig=f2-06-cold-ladder width=1}
Ba cái bể tự giữ nhiệt độ của mình, căn phòng, và những thứ mà người đã qua đào tạo dùng với từng bể.
:::

Hai thứ này không phải để dùng ở nhà, cũng không phải cho ngày đầu tiên trong phòng thí nghiệm. Cái lạnh loại này làm bàn tay bị thương nặng như bếp nóng, mà da thì không báo kịp. Làm việc với một cái bể như thế, người ta đeo găng khô, loại làm riêng cho đồ rất lạnh, và che kín mắt. @fig:bat-cold-burns-too cho thấy vì sao bàn tay không phân biệt được.

::: figure fig:bat-cold-burns-too {fig=f2-06-cold-burns-too width=1}
Một ngón tay trên kim loại nóng và trên kim loại lạnh như đá khô. Nhiệt đi theo chiều ngược lại, và da bị thương trong cả hai trường hợp.
:::

Cái lạnh là mối nguy hiểm mà ai cũng nghĩ tới. Mối nguy hiểm kia là chất khí. Một kilôgam đá khô cho khoảng 550 L carbon dioxide, thứ khí nặng hơn không khí và nằm ở dưới thấp. Năm 2022, một sinh viên ở California đi lấy đá khô cho cả phòng thí nghiệm. Đá để trong một cái thùng cao, dưới đáy chỉ còn một ít, nên người sinh viên cúi cả đầu và ngực vào trong, nhiều lần. Sau khối đá cuối cùng, người ấy choáng váng và ngã xuống sàn cạnh thùng. Hôm ấy là ngày nghỉ, không có ai ở đó. Mười phút sau người sinh viên tỉnh lại và gọi người giúp. Bác sĩ không tìm thấy tổn thương nào trên cơ thể, nhưng gần một năm sau nỗi sợ vẫn chưa hết [@park2023]. Áo choàng, kính bảo hộ kín và găng tay thì người ấy mặc và đeo đủ, và không thứ nào giúp được trước một chất khí. Bây giờ người ta thay thùng khi nó vơi một nửa, và lúc nào cũng có hai người. @fig:bat-gas-from-dry-ice vẽ lượng khí ấy bên cạnh một người.

::: figure fig:bat-gas-from-dry-ice {fig=f2-06-gas-from-dry-ice width=1}
Một kilôgam đá khô, và lượng khí mà nó biến thành ở 20 °C, vẽ thành một khối lập phương theo cùng tỉ lệ. Người trong hình cao 1,7 m. Khí thật thì không đứng thành khối: nó lan trên sàn và trộn chậm vào không khí.
:::

Và bể lạnh thì vẫn là một cái bể. Trong một phòng thí nghiệm ở Delaware, một chiếc bình được giữ bằng kẹp, bên trong là hai lít dung môi lạnh ở −78 °C. Cái kẹp tuột ra, một phần dung môi bắn vào tủ hút, và khoảng ba phút sau, khi mọi người đang dọn, hơi của nó bắt lửa [@udel2026]. Có thể bạn tự hỏi làm sao một chất lỏng ở −78 °C lại cháy được. Đổ ra một mặt sàn ấm thì nó không ở −78 °C được lâu. Điểm chớp cháy của dung môi ấy, acetone, là −18 °C. Không ai bị thương. Một trong những bài học ghi trên trang ấy là phải kiểm tra cả bộ dụng cụ đã được giữ chắc chưa, trước khi bắt đầu làm việc.

::: check chk:cold-that-lasts
1. Một cái bể có đá và nước, nhiệt kế chỉ 0 °C. Một giờ sau nó vẫn chỉ 0 °C. Có gì thay đổi không?
2. Cần bao nhiêu nước đá để lấy đi 10 kJ?
3. Một người bạn đổ đầy bát bằng những cục đá to lấy thẳng từ ngăn đông, đặt một chai nước ấm lên trên và ngạc nhiên vì nó nguội chậm. Bạn nói gì với bạn ấy?
4. Người ở thùng đá khô đã đeo găng, đeo kính bảo hộ kín và mặc áo choàng. Hãy kể hai điều đáng lẽ đã giúp được nhiều hơn.
:::

Vậy một bể lạnh có thể lấy nhiệt đi hàng giờ liền. Nó lấy đi có *đủ nhanh* hay không lại là một câu hỏi khác, và phần cuối nói về điều đó.
