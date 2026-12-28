---
title: Những lớp có lỗ hổng
source: content/T4-industrial-chemistry/14-living-beside-a-plant/02-layers-with-holes.md
source_hash: 7734616c
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu tai nạn nào cũng cần vài lỗi cùng một lúc, thì nhà máy có thể lợi dụng điều này. Nhà máy có thể đặt vài thứ chắn đường của tác hại, thứ này sau thứ kia. Làm thế giúp được đến đâu? Và khi nào thì nó chỉ trông như có ích?

## Năm lớp {#sec:rtk-five-layers}

::: figure fig:rtk-layers-with-holes {fig=t4-14-layers-with-holes width=1}
Năm lớp giữa một mối nguy hiểm và một ngôi nhà. Lớp nào cũng có lỗ. Tác hại lọt qua khi một đường thẳng tìm được lỗ ở mọi lớp. Hình này bắt nguồn từ James Reason [@reason2000].
:::

Bạn đã biết những lớp như thế ở bàn thí nghiệm (@def:rsk-layers). Quanh một nhà máy, chúng có năm cái tên (@fig:rtk-layers-with-holes).

1. *Chứa ít hơn.* Cái gì không có ở đó thì không thể thoát ra.
2. *Tường và ống.* Cái bình, các van, bức tường quanh bể.
3. *Chuông báo và đồng hồ đo.* Ai đó hoặc thứ gì đó thấy một con số không đúng.
4. *Con người và quy định.* Một ca trực được đào tạo, được nghỉ đủ và đủ người, cùng một quy định bắt phải hỏi trước khi thay đổi.
5. *Một kế hoạch cho thị trấn.* Một còi báo động, một tờ hướng dẫn, một đội cứu hoả biết rõ nơi này.

Hãy trở lại bốn nơi kia. Ở Bhopal, lớp thứ ba không đáng tin, còn tường và ống của lớp thứ hai đã mất những thứ hỗ trợ chúng. Ở Flixborough, lỗ hổng nằm ở lớp thứ tư: một thay đổi không được kiểm tra. Ở Seveso và West thì thiếu lớp cuối cùng, và đó là lớp mà người ở ngoài hàng rào nhìn thấy được.

Không lớp nào hoàn hảo. Đồng hồ đo thì chạy lệch dần, con người thì mệt, còi báo động lúc ba giờ sáng thì chẳng ai nghe. Vì thế mới có nhiều lớp.

## Bốn lớp giúp được bao nhiêu? {#sec:rtk-four-layers}

::: example ex:rtk-layers (Bốn lớp, mười lần hỏng một)
*Câu hỏi.* Một nhà máy có bốn lớp. Cứ mười lần cần đến thì mỗi lớp hỏng một lần. Một mối nguy lọt qua cả bốn lớp thường xuyên đến mức nào?

*Kế hoạch.* Nếu các lớp hỏng độc lập với nhau, ta nhân các xác suất (@sec:cha-chance).

$$ P = \qty{0.1}{}\times\qty{0.1}{}\times\qty{0.1}{}\times\qty{0.1}{} = \qty{0.0001}{} . $$ {#eq:rtk-independent}

Trong mười nghìn mối nguy có một mối lọt qua. Bốn lớp kém làm thành một bức tường tốt.

Bây giờ hãy cho thêm một nguyên nhân chung. Cứ 100 trường hợp thì có 1 trường hợp mà chỉ một sự việc đã lấy đi cả bốn lớp, chẳng hạn một lần cắt ngân sách hay một đêm mất điện. 99 trường hợp còn lại vẫn như trước.

$$ P = \qty{0.01}{} + \qty{0.99}{}\times\qty{0.0001}{} = \qty{0.0101}{} . $$ {#eq:rtk-common}

*Nhìn lại.* Trong một trăm mối nguy có một mối lọt qua, chứ không phải trong mười nghìn. Nguyên nhân chung hiếm khi xảy ra, thế mà gần như cả kết quả là do nó. Lớp thứ năm cùng loại gần như không thay đổi được gì. *Các lớp khác nhau đến đâu thì giúp được đến đấy.*
:::

Trong các nhà máy thật, các lớp thường không độc lập với nhau. Ở Bhopal, trong cùng một đêm, năm thứ bị tắt, quá nhỏ hoặc hỏng (@sec:rtk-five-off). Khó tin rằng năm lớp lại tình cờ hỏng cùng lúc như thế, mỗi lớp vì một lẽ riêng. Một hãng tiết kiệm tiền, hay một ca trực quá ít người, thì đụng đến mọi lớp cùng một lúc. @fig:rtk-turn-the-layers cho bạn thử điều này bằng các con số.

::: figure fig:rtk-turn-the-layers {fig=t4-14-turn-the-layers width=1 interactive=rtk-turn-the-layers}
Chỉ một lỗ được bịt là đủ để chặn đường thẳng. Trong hình động, 10 000 mối nguy gặp các lớp. Hãy chọn có bao nhiêu lớp, mỗi lớp để lọt bao nhiêu, và bao nhiêu mối nguy có một nguyên nhân chung.
:::

Hãy đặt nguyên nhân chung bằng không rồi thêm từng lớp một. Mỗi lần thêm, con số lọt đến cuối lại giảm cùng một số lần. Sau đó hãy cho nguyên nhân chung 1 phần trăm. Từ lúc này, thêm lớp gần như không giúp gì. Cái giúp được là một lớp thuộc *loại* khác: loại không cần điện, không cần tiền mỗi tháng, hoặc không cần ai phải thức.

## Lớp đầu tiên là ít hơn {#sec:rtk-less}

Bốn trong năm lớp phải làm việc vào đúng ngày xảy ra chuyện. Lớp thứ nhất thì không. Chất nào không có ở đó thì không cần chuông báo. Vì vậy trong mọi kế hoạch tốt, lớp này đứng đầu (@fig:rtk-less-is-the-first-layer).

::: figure fig:rtk-less-is-the-first-layer {fig=t4-14-less-is-the-first-layer width=1}
Ba cách để ngay từ đầu đã bớt nguy hiểm: chứa ít hơn, chứa ở xa hơn, hoặc dùng thứ khác.
:::

Cách thứ ba cần suy nghĩ nhiều nhất. Chlorine (clo) làm sạch nước uống, và ở dạng khí thì nó làm bỏng phổi [@njchlorine2015]. Thay cho chất khí ấy, một nhà máy nước có thể dùng dung dịch của một muối chứa chlorine. Khi đó giữa thị trấn không còn bể khí nào. Cách thứ nhất thì có cái giá của nó. Nhà máy chứa ít hơn thì cần nhiều chuyến xe tải hơn, mà xe tải thì chạy qua thị trấn. Một bài tập ở cuối chương đặt con số vào chuyện này.

Lớp nào ít tốn tiền nhất? Một tờ hướng dẫn và một còi báo động được thử thường xuyên thì rẻ hơn bất kì bức tường nào. Đó không phải là lí do để *chỉ* làm chừng ấy. Lớp cuối cùng không chặn được chỗ rò. Nó chỉ giữ cho người ta đừng đi vào đó.

## Mười năm yên tĩnh {#sec:rtk-ten-quiet}

Một người quản lí nói: "Mười năm nay ở đây chẳng xảy ra chuyện gì. Các lớp của chúng tôi giữ được." Nói thế có đúng không? Với một nhà máy mà tai nạn hiếm khi xảy ra, mười năm chẳng cho bạn nói được bao nhiêu. Với cả một ngành công nghiệp, ít ra bạn có thể tính.

::: proposition prop:rtk-rare-events (Những năm yên tĩnh) {lean="none: đây là định luật cho các sự kiện hiếm với số đếm bằng không, đã được chứng minh trong Tập F1"}
Giả sử tai nạn đến một cách ngẫu nhiên, trung bình $\lambda$ vụ một năm. Không vụ nào biết đến vụ trước, và trung bình không thay đổi. Khi đó xác suất để $t$ năm trôi qua mà không có vụ nào là

$$ P(\text{không vụ nào trong } t \text{ năm}) = \mathrm{e}^{-\lambda t} . $$ {#eq:rtk-none}
:::

Đây là định luật cho các sự kiện hiếm với số đếm bằng không (@eq:cha-poisson). Trong $t$ năm, bạn chờ đợi $\lambda t$ tai nạn, và cột đầu tiên của định luật có chiều cao $\mathrm{e}^{-\lambda t}$. Một bài tập ở cuối chương cho bạn tìm ra điều này mà không cần định luật ấy.

::: example ex:rtk-ten-quiet-years (Ngành này có an toàn hơn không?)
*Câu hỏi.* Một nghiên cứu đã đếm các tai nạn lớn với ammonium nitrate từ năm 1916 đến năm 2022. Trong 25 vụ có người chết. Trung bình là khoảng 0,23 vụ một năm, tức cứ 4,4 năm một vụ [@sin2026]. Nếu chẳng có gì thay đổi, thì mười năm không có vụ nào có khả năng xảy ra bao nhiêu?

*Kế hoạch.* Đặt các con số vào @eq:rtk-none.

$$ \mathrm{e}^{-\qty{0.23}{}\times10} = \mathrm{e}^{-\qty{2.3}{}} = \qty{0.10}{} . $$

Vậy là 1 phần 10. Đó là lời giải cho câu hỏi ở đầu chương. Với hai mươi năm, kết quả là $\mathrm{e}^{-4{,}6} = 0{,}01$, tức 1 phần 100.

*Một danh sách khác.* Cũng nghiên cứu ấy có 39 tai nạn nếu đếm cả những vụ không có người chết. Như vậy là 0,36 vụ một năm, và mười năm yên tĩnh có xác suất 2,6 phần trăm.

*Nhìn lại.* Mười năm yên tĩnh thì cứ khoảng mười lần thử lại có một lần do may. Quãng ấy không chứng minh là an toàn, và cũng không chứng minh là không an toàn. Hai mươi năm yên tĩnh thì bắt đầu nói lên điều gì đó. Và câu trả lời tuỳ vào việc bạn đếm những gì, nên ai nói về những năm yên tĩnh thì phải nói mình dùng danh sách nào.
:::

Chính nghiên cứu ấy đã tìm xem trong hơn một trăm năm có gì thay đổi không, và không thấy dấu hiệu nào [@sin2026]. Với ít tai nạn như vậy, một thay đổi nhỏ có thể ẩn trong độ xê dịch.

::: example ex:rtk-years-with-none (Mười thập kỉ)
*Câu hỏi.* Với 0,23 tai nạn chết người một năm, trong mười thập kỉ thì có bao nhiêu thập kỉ không có vụ nào, có một, hai hay ba vụ?

*Kế hoạch.* Trung bình cho một thập kỉ là 2,3. Cột đầu tiên của định luật là $P(0) = \mathrm{e}^{-2{,}3} = 0{,}100$. Mỗi cột sau bằng cột trước nhân với $2{,}3/k$ (@der:cha-rare).

| Số tai nạn trong một thập kỉ | 0 | 1 | 2 | 3 | từ 4 trở lên |
| :------------------ | --: | --: | --: | --: | --: |
| xác suất | 0,100 | 0,231 | 0,265 | 0,203 | 0,201 |
| trong mười thập kỉ | 1,0 | 2,3 | 2,7 | 2,0 | 2,0 |

*Nhìn lại.* Trong một thế kỉ có một thập kỉ yên tĩnh, đó là điều sự ngẫu nhiên đem lại. Thập kỉ có bốn vụ trở lên cũng thế, và loại này bạn còn chờ đợi đến hai. Một thập kỉ xấu không cần câu chuyện đặc biệt nào, một thập kỉ tốt cũng vậy. @lab:rtk-quiet-years đặt một danh sách thật bên cạnh một bảng như thế này.
:::

> **Định luật nhỏ này bỏ qua điều gì.** Định luật nói "ngẫu nhiên", mà tai nạn thì có nguyên nhân. Hai điều ấy đi với nhau thế nào? Nguyên nhân thì nhiều, nằm rải rác ở hàng trăm nhà máy, và không biết đến nhau. Tổng của nhiều câu chuyện như thế trông giống như ngẫu nhiên. Với *một* nhà máy có đồng hồ đo bị hỏng, định luật không nói được gì. Ở đó bạn phải nhìn vào cái đồng hồ.

Vậy một quãng yên tĩnh không thể cho bạn biết các lớp có giữ được hay không. Cái gì cho biết được? Hãy nhìn vào chính các lớp. Tháng trước có bao nhiêu chuông báo bị tắt? Ống mềm cũ nhất đã bao nhiêu tuổi? Ai đã làm lần thử, và tờ ghi kết quả ở đâu? Những chuyện này tuần nào cũng có, và người ta đếm được chúng từ lâu trước khi có tai nạn.

::: figure fig:rtk-check-which-layer {fig=t4-14-check-which-layer width=1}
Cho phần kiểm tra: năm biện pháp của một nhà máy tự nghĩ ra.
:::

::: check chk:layers-with-holes
1. Hãy dùng @fig:rtk-check-which-layer. Mỗi biện pháp thuộc về lớp nào trong năm lớp?
2. Ba lớp, mỗi lớp cứ hai mươi lần thì hỏng một lần, độc lập với nhau. Một mối nguy lọt qua thường xuyên đến mức nào?
3. Máy bơm làm mát và còi báo động cùng chạy bằng một đường điện. Vì sao đó là một lỗ hổng trong cách đếm số lớp?
4. Trước đây một hãng cứ mười năm có một tai nạn. Bây giờ đã mười năm không có vụ nào. Điều này có khả năng do may là bao nhiêu?
:::
