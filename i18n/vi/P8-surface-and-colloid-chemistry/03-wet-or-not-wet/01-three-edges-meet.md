---
title: Ba mặt gặp nhau
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/01-three-edges-meet.md
source_hash: 89227ca2
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhỏ một giọt nước lên đĩa và nhìn nó từ bên cạnh, mắt đặt ngang mặt bàn. Đừng nhìn đỉnh giọt. Hãy nhìn chỗ nó kết thúc. Trên cái đĩa này, nước trải ra bẹt như mũi dao. Trên cái đĩa khác, nước cong ngược vào bên dưới chính mình. Tất cả phần còn lại của giọt nước đều do chuyện xảy ra ở mép này mà ra.

## Nhìn vào trong nước {#sec:wtn-look-inside-the-water}

::: figure fig:wtn-look-here-first {fig=p8-03-look-here-first width=0.95}
Góc tiếp xúc nằm bên trong chất lỏng. Bắt đầu từ mép, nhìn dọc theo nền vào trong nước, rồi quay lên cho đến khi bạn nhìn dọc theo mặt giọt.
:::

Bạn đã biết góc này từ những cái chảo của E1. Ở đó nó được gọi là $\theta$ (@def:pan-contact-angle). Trong tập này sắp cần $\theta$ cho một thứ khác, nên góc này có thêm một chữ c nhỏ.

::: definition def:wtn-contact-angle (Góc tiếp xúc và sự thấm ướt) {lean="none: một định nghĩa của một đại lượng đo được"}
Góc tiếp xúc $\theta_\mathrm{c}$ là góc ở mép một giọt, giữa chất rắn và mặt chất lỏng, đo xuyên qua chất lỏng. **Sự thấm ướt** của một chất rắn bởi một chất lỏng được gọi tên theo góc này. Ở $\theta_\mathrm{c}=0$, chất lỏng trải ra thành màng và thấm ướt chất rắn hoàn toàn. Dưới 90°, nó thấm ướt chất rắn một phần. Trên 90°, ta nói nó không thấm ướt chất rắn.
:::

Ranh giới ở 90° là một thói quen khi nói, nhưng phía sau thói quen ấy có một lí do. Bạn sẽ thấy trong @sec:wtn-a-curve-that-pulls và trong @sec:wtn-follow-the-ground rằng ở hai bên ranh giới này, nước làm hai việc ngược nhau.

::: figure fig:wtn-row-of-angles {fig=p8-03-row-of-angles width=1}
Nước trên năm chất rắn. Thuỷ tinh sạch được thấm ướt hoàn toàn. Ba góc tiếp theo là trung bình từ các ảnh chụp của một phòng thí nghiệm [@saini2026], và nền cuối cùng là một chiếc lá bắp cải [@ensikat2011]. Các giọt được vẽ như những phần của quả cầu, và tất cả có cùng một thể tích.
:::

Hãy nhìn thuỷ tinh trong @fig:wtn-row-of-angles. Năm 1805 Thomas Young viết rằng nước trên thuỷ tinh chẳng có góc nào cả, vì nó thấm ướt thuỷ tinh hoàn toàn [@young1805]. Phòng thí nghiệm kia thì đo được 44° trên thuỷ tinh của họ. Cả hai đều có thể đúng. Thuỷ tinh để trong phòng mang một lớp mỡ mỏng từ không khí và từ ngón tay. Một lớp phân tử là đủ. Hãy nhớ điều này suốt cả chương: *một góc cho bạn biết về những phân tử ngoài cùng của chất rắn, và không cho biết gì về những phân tử nằm bên dưới.*

## Sự cân bằng của ba mũi tên {#sec:wtn-the-balance}

Ba mặt gặp nhau ở mép giọt: chất lỏng với không khí, chất rắn với không khí, và chất rắn với chất lỏng. Mỗi mặt có cái giá của mình cho một mét vuông, và mỗi cái giá cũng là một lực kéo trên một mét mép. Một mặt kéo mép về phía mình, vì khi mép đi theo thì mặt ấy nhỏ lại.

::: figure fig:wtn-three-views-rim {fig=p8-03-three-views-rim width=1}
Mép một giọt trong ba cách nhìn. Bạn thấy một giọt nước đến chỗ kết thúc. Các phân tử ở cuối có ba loại láng giềng. Các kí hiệu là ba mũi tên cùng kéo một điểm.
:::

Chất rắn khô kéo mép ra ngoài, dọc theo nền, bằng $\gamma_\mathrm{sg}$. Các chữ s, l và g là chữ đầu của solid (rắn), liquid (lỏng) và gas (khí). Chất rắn bị phủ kéo mép vào trong bằng $\gamma_\mathrm{sl}$. Mặt nước kéo bằng $\gamma$ theo hướng của chính nó, lên trên và vào trong, nghiêng một góc $\theta_\mathrm{c}$. Mép chỉ có thể đi dọc theo nền. Vậy chỉ những phần dọc theo nền có tác dụng, và với mũi tên thứ ba phần ấy là $\gamma\cos\theta_\mathrm{c}$. Khi mép nằm yên, lực kéo sang trái lớn bằng lực kéo sang phải.

::: law law:wtn-young (Young) {lean="none: sự cân bằng của những sức căng đo được, đúng cho một chất rắn nhẵn và cứng"}
Ở mép một chất lỏng nằm yên trên một chất rắn nhẵn, cứng và sạch, ta có **phương trình Young**:
$$ \gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}. $$ {#eq:wtn-young}
:::

::: figure fig:wtn-three-arrows {fig=p8-03-three-arrows width=1 interactive=wtn-three-arrows}
Ba lực kéo ở mép giọt, vẽ đúng tỉ lệ cho nước trên thuỷ tinh hữu cơ. Chỉ biết được hiệu của hai mũi tên trên nền, nên độ dài của chúng là một thí dụ. Kéo một thanh trượt, và giọt nước tìm ra góc mới của nó.
:::

Hãy chơi với @fig:wtn-three-arrows một phút, và ba quy tắc sẽ hiện ra.

- *Chất rắn có mặt khô đắt giá thì bị ướt.* Giọt nước loang ra, vì như thế nó đỡ cho chất rắn một mặt đắt tiền. Thuỷ tinh sạch, kim loại sạch và các muối thuộc loại này.
- *Chất rắn có mặt khô rẻ thì vẫn khô.* Sáp và Teflon có bề mặt rẻ. Nước chẳng đỡ được cho chúng bao nhiêu.
- *Chất lỏng có sức căng thấp thì thấm ướt nhiều hơn.* Vẫn chất rắn giữ nước thành quả bóng ấy lại để dầu loang bẹt ra.

Chuyện gì xảy ra nếu $\gamma_\mathrm{sg}$ lớn hơn $\gamma_\mathrm{sl}+\gamma$? Khi đó sự cân bằng cần một cosin lớn hơn một, mà không có góc nào như thế. Mép không bao giờ nằm yên. Chất lỏng cứ loang ra cho đến khi thành một lớp màng. Đây là sự loang của Chương 1, bây giờ trên một chất rắn.

::: example ex:wtn-difference (Một góc cho biết gì về chất rắn)
Nước có góc 77,6° trên thuỷ tinh hữu cơ và 107,2° trên Teflon [@saini2026]. Ở 22 °C của phòng thí nghiệm ấy, nước có 72,5 mN/m. Bạn biết được gì về hai chất rắn này?

*Chuyển vế.* $\gamma_\mathrm{sg}-\gamma_\mathrm{sl} = \gamma\cos\theta_\mathrm{c}$.

*Thuỷ tinh hữu cơ.* $72{,}5\times\cos 77{,}6° = \qty{+15.6}{mN/m}$. Chất rắn bị phủ rẻ hơn chất rắn khô. Chất rắn có lợi khi bị ướt.

*Teflon.* $72{,}5\times\cos 107{,}2° = \qty{-21.4}{mN/m}$. Chất rắn bị phủ đắt hơn chất rắn khô.

*Nhìn lại.* Chúng ta có hai hiệu số và không có một giá trị riêng nào. Vậy mà nước vẫn chạm vào Teflon. Vì sao nó không nhảy ra? Câu trả lời nằm trong @sec:wtn-one-edge-becomes-two: nó sẽ phải trả tiền cho một mặt mới của chính mình.
:::

## Hai sức căng mà không ai cân được {#sec:wtn-nobody-can-weigh}

Bạn có thể kéo một cái màng nước và đọc lực kéo. Không ai làm được như vậy với bề mặt của một tấm kính. Kéo giãn tấm kính là kéo giãn mọi liên kết của nó, chứ không riêng mặt ngoài. Có những lối đi vòng. Người ta có thể tách đôi một tinh thể và đo công, hoặc theo dõi một sợi dây kim loại rão ra ở gần điểm nóng chảy. Với phần lớn chất rắn ở nhiệt độ phòng, những con số như thế rất hiếm, và chúng phụ thuộc vào bụi bẩn, nước và thời gian.

Vì thế, nói cho thật thà thì như sau. Trong @eq:wtn-young, bạn đo được $\gamma$ và $\theta_\mathrm{c}$. Về hai số còn lại, bạn chỉ có được hiệu của chúng. Sách có in các giá trị $\gamma_\mathrm{sg}$ của chất dẻo. Các giá trị ấy lấy từ góc của nhiều chất lỏng và từ một quy tắc về việc những lực nào tác dụng qua một mặt chung. Một giá trị như thế chỉ đáng tin bằng quy tắc sinh ra nó.

::: remark
**Làm sao chúng ta biết?** @eq:wtn-young có phải là một định luật không, nếu hai trong bốn con số của nó không đo được? Phương trình này đưa ra những điều có thể kiểm tra. Hiệu $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$ là của một cặp chất rắn và chất lỏng. Vậy góc không được phụ thuộc vào kích thước của giọt, miễn là giọt không quá nhỏ. Góc phải như nhau cho một bọt khí trong nước và cho một giọt nước trong không khí. Và nếu một chất lưu thứ ba thay chỗ không khí thì ba cặp phải khớp với nhau. Trên những chất rắn nhẵn và sạch, các phép kiểm tra này cho kết quả tốt. Trên chất rắn thật, góc không có một giá trị mà có cả một khoảng, và @sec:wtn-front-and-back nói vì sao.
:::

## Mũi tên hướng lên {#sec:wtn-the-arrow-that-points-up}

Sự cân bằng của chúng ta còn thiếu một thứ. Chúng ta đã bỏ phần $\gamma\sin\theta_\mathrm{c}$ đi, vì mép không thể đi lên. Vậy cái gì giữ phần ấy?

::: figure fig:wtn-up-arrow-too {fig=p8-03-up-arrow-too width=0.95}
Mép giọt nhấc chất rắn lên một chút xíu, còn trọng lượng và áp suất của giọt thì ấn nó xuống ở bên trong. Trên một miếng thạch mềm, có thể thấy cái gờ này dưới kính hiển vi. Trên thuỷ tinh, gờ nhỏ hơn một nguyên tử. Các độ cao không vẽ theo tỉ lệ.
:::

Chất rắn giữ phần ấy. Ở mép, nó bị kéo lên thành một cái gờ nhỏ, như da tay bạn bị miếng băng dính kéo lên. Cái gờ cao bao nhiêu? Khoảng bằng sức căng chia cho độ cứng của chất rắn. Với thuỷ tinh, độ cứng gần $7\times10^{10}$ Pa, ta có $0{,}072/(7\times10^{10}) = \qty{1e-12}{m}$. Đó là một phần trăm của một nguyên tử, và ta có thể quên nó. Với một miếng thạch mềm $10^4$ Pa thì là 7 µm. Khi ấy nền không còn phẳng nữa, và @eq:wtn-young không còn đủ. Từ "cứng" đứng trong định luật vì lí do này.

::: remark
**Một bài viết không có công thức.** Thomas Young là một bác sĩ ở London, và ông đọc bài luận của mình trước Royal Society (Hội Hoàng gia) vào tháng 12 năm 1804. Ông nói rằng "với mỗi cặp một chất rắn và một chất lưu, có một góc tiếp xúc thích hợp". Ông cũng nói về ba lực ở mép giọt. Nhưng ông viết tất cả bằng lời, không có một công thức nào [@young1805]. Phương trình mang tên ông đến sau này mới có.
:::

::: figure fig:wtn-history-young {fig=p8-03-history-young width=0.9}
Ba câu của năm 1805 và ngày nay chúng thành gì. Young cho thuỷ ngân trên thuỷ tinh một góc khoảng 140°, và đó vẫn là con số trong các bảng của chúng ta.
:::

::: figure fig:wtn-check-oil-under-water {fig=p8-03-check-oil-under-water width=0.8}
Một giọt dầu nằm trên một tấm phẳng ở đáy một khay nước.
:::

::: check chk:three-edges-meet
1. Trong @fig:wtn-check-oil-under-water, góc nào trong hai góc được đánh dấu là góc tiếp xúc của dầu, và góc nào là của nước? Tổng của chúng bằng bao nhiêu?
2. Nước có góc 60° trên một tấm nào đó. $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$ lớn bao nhiêu? Lấy 72 mN/m cho nước.
3. Bạn hà hơi lên một tấm gương lạnh, và gương mờ đi. Ở một chỗ mà ngón tay đã chạm vào, gương vẫn trong, hoặc mờ đi theo một kiểu khác. Ngón tay đã làm thay đổi điều gì?
4. Một người bạn nói: "Giọt nước được giữ lại thành giọt nhờ $\gamma$, nên chất lỏng có $\gamma$ lớn thì tạo góc lớn trên mọi thứ." Hãy nêu một chất rắn mà ở đó câu này sai.
:::

Góc cho biết chất rắn nghiêng về bên nào. Góc chưa cho biết nước bám chặt bao nhiêu. Teflon không bị ướt, vậy mà một giọt nước vẫn treo được dưới một tấm Teflon mà bạn lật úp lại. Gỡ giọt nước ấy ra thì tốn bao nhiêu?
