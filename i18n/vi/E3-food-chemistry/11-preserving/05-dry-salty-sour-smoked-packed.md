---
title: Khô, mặn, chua, xông khói, đóng gói
source: content/E3-food-chemistry/11-preserving/05-dry-salty-sour-smoked-packed.md
source_hash: 391281f3
translator: agent:vi-2026-12
reviewed_by: ""
---

Người ta đã giữ thức ăn từ lâu trước khi có ai biết đến vi sinh vật. Họ phơi cá trên dây, ngâm bắp cải trong nước muối, treo giăm bông trong khói và nấu trái cây với đường. Mỗi nghề cũ ấy đặt một thứ chắn đường những vị khách. Mỗi lần, thứ ấy là gì?

## Ba cái thang {#sec:hur-ladders}

Vi sinh vật có giới hạn. Một cơ quan quản lí thực phẩm ở Hoa Kỳ đã gom các giới hạn ấy cho những vi khuẩn nguy hiểm nhất: hoạt độ nước thấp nhất, pH thấp nhất và nhiệt độ thấp nhất mà ở đó người ta đã thấy mỗi loài mọc [@fdapathogen2011].

::: figure fig:hur-ladder {fig=e3-11-ladder-of-limits width=1}
Ba cái thang cho sáu loài vi khuẩn: giá trị thấp nhất mà ở đó người ta đã thấy chúng mọc, xét từng điều kiện một [@fdapathogen2011]. Cơ quan ấy gọi chúng là các giới hạn cực trị. Chúng không thay cho quy định nào.
:::

Đây là nửa đầu của câu trả lời cho câu hỏi mở đầu. *Không có rào cản nào chặn được tất cả.* *Staphylococcus aureus* là nhà vô địch ở nơi khô. Nó đã mọc ở hoạt độ nước 0,83. *Salmonella* là nhà vô địch ở nơi chua, xuống đến pH 3,7. *Listeria* là nhà vô địch trong cái lạnh. Loài này yếu ở chỗ loài khác mạnh.

::: figure fig:hur-map {fig=e3-11-map-of-food width=1 interactive=map-of-food}
Năm thức ăn trên bản đồ của hoạt độ nước và pH, cùng các góc của năm loài vi khuẩn. Một loài vi khuẩn có thể mọc ở bên phải góc của nó và ở phía trên. Hãy kéo hoạt độ nước, pH và nhiệt độ, rồi xem ai còn trong cuộc chơi. Các thức ăn lấy từ [@marquezgonzalez2022; @buhler2026; @prisacaru2025; @wikipediahoney2026; @wikipediamilk2026] và Chương 1.
:::

Mẻ sữa đông của các mục trước nằm ở 0,98 và pH 5,7. Bốn trong năm loài vi khuẩn mọc được ở đó, nên nó cần nhiệt hoặc cái lạnh. Mứt và mật ong nằm ngoài mọi góc. Nhưng hãy coi chừng cách đọc sai của một bản đồ như thế. Thức ăn nằm ngoài một góc là nơi loài vi khuẩn ấy không *mọc*. Nó vẫn có thể ở đó và chờ. Và nấm mốc, nấm men thì hoàn toàn không có trên bản đồ này. Chúng đi tiếp ở nơi vi khuẩn dừng lại, xuống đến khoảng 0,80 và thấp hơn nữa (@sec:jam-limits).

*Sấy khô*, *ướp muối* và *đường* đều làm cùng một việc. Chúng hạ hoạt độ nước. Các con số và lí do có ở Chương 1.

## Thứ acid vào được bên trong {#sec:hur-acid}

Độ chua có hai phần, và chỉ một phần là pH. Có những acid chặn được vi sinh vật ở một pH mà tại đó acid khác chẳng làm gì. Vì sao?

Trong nước, một acid yếu có hai dạng. Một dạng còn proton của mình: HA. Nó không mang điện tích, và nó đi qua được cái vách giàu chất béo của tế bào. Dạng kia đã mất proton: $\ce{A^-}$. Nó mang điện tích, và cái vách không cho nó qua.

::: figure fig:hur-acid-wall {fig=e3-11-acid-through-the-wall width=1}
Phân tử acid nguyên vẹn đi qua vách tế bào, còn ion thì không. Bên trong ít chua hơn, nên acid tách ra ở đó và để lại proton. Hình vẽ theo ý, không phải ảnh thật.
:::

Bên trong tế bào, pH gần bằng 7. Ở đó HA tách ra, và proton ở lại bên trong. Tế bào phải bơm nó ra ngoài và phải trả giá cho từng proton. HA lại vào thêm, và tế bào kiệt sức hoặc trở nên quá chua ở bên trong. Vậy *phần chưa tách* mới làm nên việc. Ta tính nó từ hằng số acid (@eq:pro-split):

$$ \frac{[\ce{HA}]}{[\ce{HA}] + [\ce{A^-}]} = \frac{1}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} $$ {#eq:hur-share}

::: example ex:hur-acid (Benzoic acid có tác dụng ở đâu)
**Benzoic acid (axit benzoic) giúp được trong những thức ăn nào?** *Nó có $\mathrm{p}K_\mathrm{a} = 4{,}20$. Phần chưa tách là bao nhiêu ở pH 3, 4, 5 và 6?*

*Lời giải.* Ở pH 3 phần ấy là $1/(1 + 10^{-1{,}2}) = 0{,}94$. Ở pH 4 là $1/(1 + 10^{-0{,}2}) = 0{,}61$, ở pH 5 là $1/(1 + 10^{0{,}8}) = 0{,}14$ và ở pH 6 là $1/(1 + 10^{1{,}8}) = 0{,}016$.

*Kiểm tra.* Ở pH 4,2 phải được một nửa, và 0,61 ở pH 4 nằm trên đó một chút. Vậy trong nước ngọt ở pH 3, gần như toàn bộ acid vào được. Trong sữa ở pH 6,8 chỉ một phần trong 400 phần vào được, và ở đó nó chẳng mấy ích gì. *Các phần này nói một acid có thể có tác dụng ở đâu. Chúng không cho lượng nào cho một thức ăn.*
:::

::: figure fig:hur-share {fig=e3-11-share-not-split width=1}
Phần chưa tách theo pH. Sorbic acid (axit sorbic) và acetic acid có cùng $\mathrm{p}K_\mathrm{a}$ là 4,76, nên chúng chung một đường cong [@wikipediasorbicacid2026]. Của benzoic acid là 4,20 [@wikipediabenzoicacid2026]. Tính theo @eq:hur-share.
:::

Sorbic acid giữ được proton đến một pH cao hơn benzoic acid, nên nó vẫn còn cơ hội trong những thức ăn chỉ hơi chua. Acetic acid là acid của giấm. Nó có cùng đường cong với sorbic acid, nhưng phải cần nhiều hơn hẳn. Đường cong cho bạn biết bao nhiêu acid *có thể* vào được. Nó không cho biết acid ấy làm gì ở bên trong. Muốn biết thì phải thử.

Các acid này cũng có trên nhãn, với số E. Chương 13 nói về chúng.

## Khói, gói kín và nitrite {#sec:hur-smoke}

Trên nhãn còn ba thứ nữa. Ở đây chúng là những điều cần biết về sản phẩm của nhà máy, và chỉ thế thôi. Sách này không đưa ra cách nào để làm thứ nào trong số đó ở nhà.

*Khói* để lại trên bề mặt những lượng nhỏ của nhiều chất: các phenol, các acid và formaldehyde. Vài chất trong đó kìm giữ vi sinh vật, và các phenol còn làm chậm việc của oxygen trên chất béo [@wikipediasmoking2026]. Nhưng khói ở lại trên bề mặt. Một con cá xông khói được bảo vệ nhờ muối, nhờ được làm khô và nhờ cái lạnh theo sau, còn khói thì giúp ở lớp da.

*Gói kín* làm hai việc. Nó không cho khách mới vào, và nó có thể lấy không khí đi. Không có oxygen thì nấm mốc và nhiều loài làm hỏng thức ăn không sống được, và chất béo giữ được lâu hơn. Nhưng một gói không có không khí là nhà của những vi khuẩn ghét không khí. *Clostridium botulinum* là một trong số đó. Vậy nên một thức ăn gói không có không khí cần một rào cản thứ hai, và trong cửa hàng thì phần lớn đó là cái lạnh.

*Nitrite* là một loại muối mà các nhà máy dùng trong nhiều sản phẩm thịt, trong giới hạn luật đặt ra. Nó làm hai việc. Nó cho màu hồng, vì NO từ nó gắn vào sắt của protein màu đỏ trong thịt, và nó làm *Clostridium botulinum* mọc chậm lại [@wikipediacuring2026]. Người ta biết gì về nitrite và con người là câu hỏi dành cho Chương 14.

Vậy mỗi nghề cũ có một mẹo của mình, và mẹo nào cũng có chỗ hở. Thế thì làm sao một cây salami treo được trong cửa hàng nhiều tháng, khi không có rào cản nào tự nó là đủ?

::: check chk:dry-salty-sour-smoked-packed
1. Hãy dùng @fig:hur-ladder. Một thức ăn có hoạt độ nước 0,90 và pH 6. Nếu nó ấm thì loài nào trong sáu loài vi khuẩn vẫn mọc được trong đó?
2. Ở pH nào thì 90 phần trăm sorbic acid chưa tách?
3. Một người nấu bếp nói "cá xông khói để được lâu, vì khói đã ngấm vào tận trong". Sai ở chỗ nào?
4. Vì sao gói không có không khí là ý hay với các loại hạt mà lại chưa đủ với xúc xích sống?
:::
