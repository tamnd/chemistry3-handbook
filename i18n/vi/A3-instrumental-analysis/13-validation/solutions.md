---
title: Lời giải
source: content/A3-instrumental-analysis/13-validation/solutions.md
source_hash: 7f2e38ae
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các câu hỏi trong các mục

::: answer chk:vad-demand
Yêu cầu thứ nhất quá gắt. Giếng cách giới hạn 30 mg/L, nên độ không đảm bảo 10 mg/L là đủ, vậy mà có người đòi 0,1 mg/L. Yêu cầu thứ hai quá lỏng. Loại nước ấy cách giới hạn của nó 3 g/L, và độ không đảm bảo 4 g/L thì không quyết định được gì. Yêu cầu thứ ba vừa vặn: một phần ba của 6 là 2.

Quá gắt thì tốn tiền, thời gian và mẫu, và cuối cùng có thể có người vứt đi một phương pháp vốn đã đủ tốt. Yêu cầu quá lỏng được sửa thành: "Độ không đảm bảo nhiều nhất là 1 g/L, với một loại nước uống thật có khoảng 47 g/L đường."
:::

::: answer chk:vad-may-it-work
Các diện tích. Chúng nhảy lên nhảy xuống 3,8 phần trăm, mà giới hạn là 2. Thời gian, số đĩa và cái đuôi đều ổn. Một cái bọt khí trong kim hoặc một cái van rò thì hợp với điều ấy. Một cái cột cũ thì không hợp, vì nó sẽ làm thay đổi số đĩa và cái đuôi. Một dòng chảy sai cũng không hợp, vì nó sẽ dời thời gian. Một cái đèn yếu dần sẽ làm các diện tích giảm lần lượt, còn các diện tích này nhảy lên nhảy xuống.

Trước hết hãy dừng lại, và không đo mẫu nào. Rồi tráng kim, tìm chỗ rò, và làm lại sáu lần tiêm.
:::

::: answer chk:vad-read-the-chart
Cuộc thử bên trái có một đám mây tròn và rộng. Mỗi phòng thí nghiệm tự mình đã phân tán, và họ cần tập thêm. Cuộc thử bên phải có một đám mây dài và mảnh. Mỗi phòng thí nghiệm làm đều tay với một sự thật riêng, và một dung dịch chuẩn chung sẽ có ích.

Phòng thí nghiệm có vòng tròn nằm lệch xa khỏi đường chéo. Nó cao với mẫu 1 và bình thường với mẫu 2. Vậy không phải lỗi của dung dịch chuẩn. Đã có chuyện gì đó xảy ra với một cái chai.

Đo năm lần thay vì một lần có ích ở cuộc thử bên trái. Ở cuộc thử bên phải, việc ấy làm đám mây mảnh lại mảnh thêm một chút, còn chiều dài thì vẫn như cũ.
:::

::: answer chk:vad-find-the-effect
Công tắc C. Bốn kết quả của nó ở dấu cộng là 52, 51, 52 và 51, và ở dấu trừ là 48, 47, 49 và 48. Các tổng là 206 và 192, nên tác động là $14/4 = 3{,}5$ mg/L. Một tác động phân tán $1/\sqrt2 = 0{,}7$ mg/L, và ranh giới là 1,4 mg/L. Tác động lớn nhất trong những cái còn lại là 1,0 mg/L.

Có ba cặp cũng có thể đã tạo ra bức tranh này: A với E, B với F, và D với G. Hãy nhân các hàng của chúng, và lần nào bạn cũng được hàng C.
:::

::: answer chk:vad-missing-test
Điều khẳng định cuối cùng, "đúng cho mọi loại nước quả". Đường chuẩn được đo bằng dung dịch chuẩn tinh khiết trong nước, lượng nhỏ nhất bằng các mẫu trắng, và các lần đo lặp lại bằng một loại nước cam. Không phép thử nào trong đó cho biết trung bình có đúng không.

Hãy đòi phép thử thêm một lượng đã biết: cho một ít vitamin C vào một loại nước quả thật ngay từ đầu, rồi so kết quả với chính nước quả ấy khi không thêm. "Mọi loại nước quả" thì cần nhiều hơn một loại, chẳng hạn cam, cà chua và một loại quả mọng sẫm màu.

Điều khẳng định ấy không sai. Nó còn để ngỏ. Chưa có ai cho thấy điều đó.
:::

## Những bước đầu

::: solution exr:vad-three-pairs
1. $D$ là 0,4; −0,4 và 0,6, còn $T$ là 40,4; 38,6 và 42,2 mg/L. Vậy $s_D = 0{,}53$ và $s_T = 1{,}80$ mg/L.
2. Trong một phòng thí nghiệm: $0{,}53/\sqrt2 = 0{,}37$ mg/L. Giữa các phòng thí nghiệm: $\sqrt{(1{,}80^2-0{,}53^2)/4} = 0{,}86$ mg/L.
3. $\sqrt{0{,}37^2+0{,}86^2} = 0{,}94$ mg/L.

Với ba phòng thí nghiệm thì mọi con số này đều thô. Tỉ số các phương sai là 11,6, mà với 2 và 2 khoảng cách tự do thì may rủi lên đến 19 một lần trong 20 lần.
:::

::: solution exr:vad-one-effect
1. A: bốn kết quả đầu cho 40,4, bốn kết quả cuối cho 35,6. Tác động là $4{,}8/4 = 1{,}2$ mg/L. F ở dấu cộng trong các lượt 1, 4, 5 và 8, cho 38,4. Các lượt kia cho 37,6. Tác động là $0{,}8/4 = 0{,}2$ mg/L.
2. $2 \times 0{,}3/\sqrt2 = 0{,}42$ mg/L.
3. Riêng A vượt ranh giới, F thì không.
:::

::: solution exr:vad-which-demand
1. Giếng thấp hơn giới hạn 30 mg/L. Vậy độ không đảm bảo có thể đến 10 mg/L.
2. Y. X phân tán ít hơn, nhưng với nước cứng thì nó thấp hơn sự thật 30 mg/L. Một cái giếng có 70 mg/L sẽ trông như có 40. Đo lặp lại bao nhiêu lần cũng không thấy điều này. Z dẫn đến cùng một quyết định như Y và đắt gấp một trăm lần.
3. Các chấm của X nằm sát nhau ở một chỗ sai, gần −10. Các chấm của Y nằm thành một đám mây rộng quanh 20, thấp hơn 50 rất nhiều. Các chấm của Z chụm vào một điểm ở 20.
4. Bây giờ khoảng cách là 6 mg/L, và yêu cầu là 2 mg/L. Một kết quả của Y thì quá thô. Trung bình của bảy kết quả thì được, vì $5/\sqrt 7 = 1{,}9$, nếu bảy kết quả ấy độc lập. Hoặc lần này bạn trả tiền cho Z.
:::

::: solution exr:vad-four-mornings
1. Chỉ vào thứ Hai.
2. Thứ Ba: thời gian dài hơn 10 phần trăm, và mọi thứ khác đều ổn. Dòng chảy quá chậm, hoặc dung môi được pha theo cách khác. Chỗ ấy ở trước cột, trong bơm hoặc trong chai. Thứ Tư: số đĩa và cái đuôi không đạt, còn thời gian thì đúng. Trục trặc nằm trong cột, cột đã cũ hoặc bẩn. Thứ Năm: chỉ các diện tích nhảy lên nhảy xuống. Hãy xem cái kim và cái van, ở trước cột.
3. Cả hai pic đứng ở 6,0. Pic của thứ Hai hẹp, hai sườn gần đều nhau. Pic của thứ Tư rộng gấp khoảng 1,3 lần, vì $\sqrt{7400/4100} = 1{,}34$. Nó thấp hơn, và có một cái đuôi dài về bên phải.
:::

## Hai ý cùng lúc

::: solution exr:vad-two-columns
1. P đi từ 9000 xuống 8160 trong 14 bước, tức là 60 đĩa một ngày. Q đi từ 12 000 xuống 7800, tức là 300 đĩa một ngày.
2. P còn 3000 đĩa để mất. Việc ấy mất 50 ngày, nên nó xuống dưới yêu cầu sau buổi sáng thứ 51. Q có 6000 đĩa để mất, mất 20 ngày, nên sau buổi sáng thứ 21.
3. P: $400/51$, khoảng 8 một ngày. Q: $500/21$, khoảng 24 một ngày. Cái cột có buổi sáng đầu tiên đẹp hơn lại đắt gấp ba lần.
4. Con số của buổi sáng cuối cùng, và mẫu đã dùng để đo nó. "Cứ tiếp tục như vậy" cũng là phỏng đoán của chúng ta. Cột cũng có thể hỏng đột ngột.
:::

::: solution exr:vad-eight-for-tea
1. Theo thứ tự từ A đến G: 1,50; −0,05; −0,10; 0,65; 0,10; 0,55 và −2,85 mg/L (@fig:vad-answer-eight).
2. Một tác động phân tán $1{,}2/\sqrt2 = 0{,}85$ mg/L, và ranh giới là 1,7 mg/L. Riêng G vượt ranh giới. A gần ranh giới và đáng nhìn thêm.
3. Tác động là vị trí thường dùng trừ vị trí đã đổi. Nó âm, vậy lắc lâu hơn cho *nhiều* hơn. Thời gian thường dùng để sót caffeine lại trong lá.
4. Chưa phải "hãy lắc lâu hơn". Lâu hơn vẫn có thể là chưa đủ lâu. Hãy thử vài khoảng thời gian tăng dần, đến khi kết quả không tăng nữa. Rồi viết khoảng thời gian ấy ra, kèm chữ "ít nhất".

::: figure fig:vad-answer-eight {fig=a3-13-answer-eight-runs width=0.9}
Bảy tác động của @exr:vad-eight-for-tea. Dải màu xám là hai lần độ phân tán của một tác động.
:::
:::

::: solution exr:vad-certificate
1. Một phần của cánh cửa thứ hai, và chỉ cho ngày viết tờ giấy. Từ đó đến nay đã có người dùng cái cân, và đã có người khiêng nó đi.
2. Chẳng hạn: đặt cùng một vật lên mười lần và nhìn độ phân tán. Rồi một khối lượng đã biết từ nơi khác, ví dụ 100 mL nước trong một bình khô bằng thuỷ tinh tốt, hoặc một bộ quả cân của trường khác. Một phép thử tốt thứ ba: đặt một vật lần lượt lên từng góc của đĩa cân.
3. Không giúp được phép nào. Nó cho bạn con số để so: nếu mười lần đo lặp lại phân tán nhiều hơn hẳn 0,01 g thì cái cân đã thay đổi.
:::

::: solution exr:vad-two-clouds
1. X: trong một phòng thí nghiệm $2{,}0/\sqrt2 = 1{,}4$, giữa các phòng thí nghiệm $\sqrt{(64-4)/4} = 3{,}9$ mg/L. Y: trong một phòng thí nghiệm $4{,}5/\sqrt2 = 3{,}2$, giữa các phòng thí nghiệm $\sqrt{(25-20{,}25)/4} = 1{,}1$ mg/L.
2. X là một đám mây dài và mảnh, chiều dài gấp bốn lần bề rộng. Y gần tròn.
3. X dùng dung dịch chuẩn riêng. Mỗi phòng thí nghiệm mang sai số riêng của mình vào cả hai mẫu. Y dùng dung dịch chuẩn chung, và bàn tay lại gặp may rủi mới ở mỗi lần tiêm.
4. X: con số, vì ở đó tín hiệu trở thành một lượng nhờ dung dịch chuẩn. Y: mẫu, vì ở đó giọt mẫu đi vào.
:::

## Mỗi bài một buổi tối

::: hint exr:vad-derive-pairs
Viết hai số đọc của một mẫu thành $\mu + e_1$ và $\mu + e_2$. Trên rất nhiều mẫu, trung bình của $D^2$ là bao nhiêu?
:::

::: solution exr:vad-derive-pairs
1. $D = e_1 - e_2$, vì lượng thật $\mu$ mất đi. Trung bình của nó trên nhiều mẫu là 0, và phương sai của nó là $s^2 + s^2 = 2s^2$. Vậy trung bình của $D^2$ là $2s^2$. Từ $n$ mẫu, ta ước đoán nó bằng $\sum D^2/n$, và $s^2 = \sum D^2/(2n)$.
2. Ở đây cả hai số đọc thuộc về cùng một mẫu. Ta *biết* hiệu thật là 0, nên không phải trừ đi gì cả. Với hai chai, hiệu thật $\mu_A - \mu_B$ chưa biết. Nó sẽ nằm trong mỗi $D^2$ và trông như độ phân tán. Vậy trước hết ta trừ đi trung bình của $D$, và việc này tốn một khoảng cách tự do.
3. Các bình phương cộng lại được 0,55. Vậy $s = \sqrt{0{,}55/10} = 0{,}23$ mg/L.
4. Nếu buổi chiều thấp hơn một lượng $\delta$ thì trung bình của $D^2$ là $2s^2 + \delta^2$. Công thức gộp cả sự yếu đi của cái đèn vào độ phân tán. Bạn thấy điều ấy ở các dấu: gần như mọi $D$ đều cùng một phía. Tốt hơn là tung đồng xu để chọn thứ tự đo.
:::

::: hint exr:vad-derive-effect
Phương sai của trung bình bốn số là $s^2/4$. Trong cách đơn giản, tác động là hiệu của hai trung bình, mỗi trung bình lấy từ $m$ lượt. Với câu 4, tác động là trung bình của $N/2$ kết quả trừ trung bình của $N/2$ kết quả còn lại.
:::

::: solution exr:vad-derive-effect
1. Trung bình của bốn kết quả độc lập có phương sai $s^2/4$. Tác động là hiệu của hai trung bình như thế, nên phương sai của nó là $s^2/4 + s^2/4 = s^2/2$, và độ phân tán của nó là $s/\sqrt2$.
2. Mỗi thứ một lượt: $\sqrt2\,s$. Mỗi thứ $m$ lượt: $s\sqrt{2/m}$.
3. $2/m = 1/2$ cho $m = 4$. Với một lượt như thường và bảy công tắc, đó là $8 \times 4 = 32$ lượt.
4. Phương sai là $2 \times s^2/(N/2) = 4s^2/N$, nên độ phân tán là $2s/\sqrt N$. Cách đơn giản cần $m = N/2$, và với $N$ loại lượt thì thành $N^2/2$.

| $N$ | Số công tắc | Độ phân tán của một tác động | Số lượt theo cách đơn giản |
| --: | --: | --: | --: |
| 4 | 3 | $1{,}00\,s$ | 8 |
| 8 | 7 | $0{,}71\,s$ | 32 |
| 12 | 11 | $0{,}58\,s$ | 72 |
| 16 | 15 | $0{,}50\,s$ | 128 |

Bạn có càng nhiều công tắc thì kế hoạch càng tiết kiệm. Cái giá của nó cũng tăng, vì đằng sau mỗi tác động có nhiều cặp nấp hơn.
:::

::: hint exr:vad-alarms-a-year
Dùng hai xác suất ở @ex:vad-false-alarm. Với câu 3, hãy vẽ đường cong đã dời đi và hai giới hạn. Mỗi giới hạn cách chỗ giữa của đường cong đã dời bao xa?
:::

::: solution exr:vad-alarms-a-year
1. Ở hai độ lệch chuẩn: 17,0 phần trăm của 250 buổi sáng, khoảng 42. Ở ba: 1,08 phần trăm, khoảng 3.
2. Khoảng 85 giờ và khoảng 5 giờ.
3. Đường cong đã dời có chỗ giữa ở 3. Giới hạn ở 3 cắt đôi nó, nên lỗi được thấy với xác suất 50 phần trăm. Giới hạn ở 2 thấp hơn chỗ giữa một độ lệch chuẩn, nên lỗi được thấy với xác suất 84 phần trăm.
4. Giới hạn ở hai: 16 phần trăm của sáu lỗi bị bỏ sót, khoảng một lỗi mỗi năm, và tốn $0{,}16 \times 6 \times 40 = 38$ giờ. Cộng với các báo động giả là 123 giờ. Giới hạn ở ba: ba lỗi bị bỏ sót, 120 giờ, và cộng với các báo động là 125 giờ. *Khoảng chênh ấy nhỏ đến mức không tin được.* Cái quyết định là giá của một lỗi bị bỏ sót. Nếu một kết quả sai có thể làm hại ai đó thì hãy lấy giới hạn hẹp và sống chung với các báo động giả.
:::

::: hint exr:vad-what-to-pay
Trong kế hoạch sâu, một tác động là trung bình của hai số trừ trung bình của hai số. Với câu 3, có bốn cách đặt hai công tắc, và bạn làm được mỗi cách hai lần.
:::

::: solution exr:vad-what-to-pay
1. Rộng: $s/\sqrt2 = 0{,}71\,s$. Sâu: $\sqrt{s^2/2+s^2/2} = s$.
2. Kế hoạch sâu tự tìm ra $s$, vì mỗi lượt được làm hai lần, và bốn cặp cho bốn khoảng cách tự do. Và nó gạt từng công tắc một, nên không cặp nào nấp được sau một tác động. Khi nó nói "cái lọc" thì đúng là cái lọc.
3. Bốn cách là: cả hai như thường, chỉ ấm hơn, chỉ đổi dung môi, và đổi cả hai. Mỗi cách làm hai lần. Bạn được tác động của hơi ấm, tác động của dung môi và điều mà *hai thứ cùng nhau* gây ra, mỗi cái có độ phân tán $0{,}71\,s$, và cả $s$ từ bốn cặp. Bạn không biết gì về năm công tắc còn lại.
4. Với hai mươi trường học thì lấy kế hoạch rộng. Bạn không biết các trường sẽ thay đổi điều gì, và bạn phải lo cả bảy. Nếu chỉ mình bạn dùng công thức thì bạn tự giữ yên được phần lớn công tắc, và kế hoạch sâu cho ba công tắc mà bạn không giữ được thì tốt hơn. Đây là một sự đánh giá, và người khác có thể đánh giá khác.
:::

::: hint exr:vad-sixth-group
Các giá trị mới là $T = 161$ và $D = 1{,}0$ mg/L. Với câu 3, hãy tính tỉ số một lần với sáu nhóm và một lần với năm nhóm.
:::

::: solution exr:vad-sixth-group
1. Chấm nằm gần như ngay trên đường chéo, xa về phía trên bên phải. Hai chai khớp nhau, vậy công việc làm đều tay. Có thứ gì đó chung cho cả hai chai đã lệch khoảng 16 mg/L, chẳng hạn một dung dịch chuẩn loãng hơn con số ghi trên nhãn.
2. $s_T = 14{,}0$ và $s_D = 2{,}8$ mg/L. Trong một nhóm: 2,0 mg/L. Giữa các nhóm: 6,8 mg/L.
3. Không. Tỉ số là 24,5, và một chấm duy nhất tạo ra nó. Với năm nhóm đầu, tỉ số vẫn là 3,2. Phép thử nói: "Sáu nhóm này không khớp nhau." Nó không nói nhóm nào.
4. Trung bình của A là 67,3 mg/L khi có nhóm thứ sáu và 64,6 khi không có. Hãy in cả hai, và nói vì sao. Giá trị đứng giữa của sáu số, 66,1 mg/L, hầu như không chịu ảnh hưởng của nhóm thứ sáu, và nó là một con số tốt cho trường hợp này (@sec:tru-known-addition có những cách khác để tìm một sai số ẩn).
5. Hãy hỏi xem sổ ghi chép: khối lượng trên cân, các bình, tuổi của dung dịch chuẩn. Và đề nghị họ đo một dung dịch chuẩn của nhóm khác. Nếu họ thấy nó cao hơn một phần tư thì câu đố đã được giải.
:::

::: hint exr:vad-kitchen-scale
Với hai mươi đồng xu, các khối lượng cộng lại, và các phương sai cũng cộng lại. Với đường thẳng, hãy đặt các đồng xu lên theo từng nhóm năm đồng.
:::

::: solution exr:vad-kitchen-scale
1. Bánh: được phép sai 5 g, nên $u \le 1{,}7$ g. Phẩm màu: được phép sai 0,1 g, nên $u \le 0{,}03$ g.
2. Tổng là $20 \times 7{,}52 = 150{,}4$ g. Nếu các đồng xu phân tán độc lập thì $u = \sqrt{20} \times 0{,}034 = 0{,}15$ g. Ở F3 bạn đã thấy các đồng xu trong cùng một gói giống nhau, nên có thể là vài phần mười gam. So với các bước 1 g thì như thế là đủ tốt.
3. *Độ chệch:* cả hai mươi đồng xu phải cho 150 g. *Độ lặp lại:* nhấc chúng ra rồi đặt lại mười lần. *Đường thẳng:* 5, 10, 15 và 20 đồng xu phải cho 38, 75, 113 và 150 g. Một cái cân có thể đúng ở 150 g và sai ở 38 g.
4. Gần 0, cái cân không theo kịp những lượng nhỏ được đặt lên nhẹ nhàng. Một phép thử ở 150 g không bao giờ cho thấy điều này. *Hãy thử ở đúng lượng mà bạn muốn cân.*
5. Với chiếc bánh thì nó tốt, nếu các phép thử của bạn cho kết quả tốt. Với phẩm màu thì nó vô dụng. Bước 1 g lớn gấp ba mươi lần độ không đảm bảo được phép, và đo lặp lại không giúp gì khi lần nào nó cũng hiện 0.
:::

::: hint exr:vad-ninety-nine
Đừng tính bằng phần trăm. Hãy lấy 1000 giếng và đếm riêng từng loại trong hai loại.
:::

::: solution exr:vad-ninety-nine
1. Trong 10 giếng vượt giới hạn, que thử tìm ra gần hết, trung bình 9,9, tức là 10. Trong 990 giếng tốt, nó gọi 1 phần trăm là xấu, 9,9, tức lại là 10. Khoảng 20 que thử báo "vượt".
2. Khoảng 10 trong 20. *Cứ hai báo động thì có một là giả, mà que thử vẫn đúng trong 99 phần trăm mọi trường hợp.* Các giếng tốt nhiều đến nỗi số ít sai sót ở đó nặng bằng tất cả các giếng xấu.
3. Chẳng hạn: Các giếng dùng để thử que cách giới hạn bao xa? Một que phân biệt được 10 với 100 vẫn có thể lẫn giữa 48 và 52. Que đã được thử trên loại nước nào, cứng hay mềm, trong hay nâu? Có muối nào khác cũng làm nó đổi màu không? Trong cùng một cốc nước, hai que phân tán bao xa?
4. Một *phương pháp* khác, trong một phòng thí nghiệm chuyên thử nước. Nếu que thử sai vì một thứ gì đó trong nước này thì que thứ hai từ cùng hộp sẽ lại sai. Hai que không độc lập với nhau. Trong lúc chờ câu trả lời, cơ quan phụ trách nước uống ở nơi bạn sống có thể nói phải làm gì.
:::
