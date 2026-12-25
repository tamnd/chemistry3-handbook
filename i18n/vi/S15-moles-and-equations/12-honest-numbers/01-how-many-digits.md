---
title: Bạn được giữ bao nhiêu chữ số?
source: content/S15-moles-and-equations/12-honest-numbers/01-how-many-digits.md
source_hash: 2e2f90e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy tính không biết gam là gì. Nó nhận hai hay ba con số rồi lấp đầy màn hình. Dù các con số ấy đến từ một cái cân cẩn thận hay từ một lần đoán, lần nào nó cũng hiện mười chữ số.

Vì thế bước cuối cùng bạn phải tự làm. Bạn cắt cái đuôi đi.

## Cắt cái đuôi {#sec:sig-cut-the-tail}

Màn hình hiện 5,0 g không có nghĩa là khối lượng bằng đúng 5 g, không hơn không kém. Cái cân có độ chia 0,1 g. Nó hiện 5,0 cho mọi khối lượng nằm giữa 4,95 g và 5,05 g. Hãy làm phép tính với cả hai đầu. Khối lượng nhỏ hơn cho 2,59 g CO₂, khối lượng lớn hơn cho 2,65 g.

Bây giờ bạn đi qua mười chữ số từ bên phải sang, và hỏi từng chữ số cùng một câu: cái cân có biết bạn không?

::: figure fig:sig-cut-the-tail {fig=s15-12-cut-the-tail width=1 interactive=cut-the-tail}
Cùng một kết quả với mười chữ số, với ba và với hai. Thanh màu cam là điều cái cân cho phép, từ 2,59 g đến 2,65 g. Thanh màu xanh lam là điều con số viết ra khẳng định.
:::

Hãy nhìn hai thanh trong @fig:sig-cut-the-tail. Ai viết 2,62 g là khẳng định rằng lượng khí nằm giữa 2,615 g và 2,625 g. Cái cân không bảo vệ nổi lời ấy. Ai viết 2,6 g là khẳng định một khối lượng giữa 2,55 g và 2,65 g, và đó đúng là điều cái cân biết. Ai viết 3 g cũng đúng, nhưng bỏ phí một thứ đã phải trả tiền mới có.

Vậy câu trả lời là 2,6 g. Nó có hai chữ số, giống như số 5,0 g.

## Chữ số nào được tính? {#sec:sig-which-digits-count}

Khó nhất là các số 0. Có những số 0 do đo mà có. Những số 0 khác chỉ giữ chỗ cho dấu phẩy.

::: informal (Trong sách này ta nói)
*Chữ số có nghĩa* của một con số là những chữ số mà phép đo cho bạn. Bạn bắt đầu đếm từ chữ số khác 0 đầu tiên, và đếm đến chữ số cuối cùng được viết ra. Tập F3 nói thêm về chúng ở Chương 7.
:::

::: figure fig:sig-which-digits-count {fig=s15-12-which-digits-count width=1}
Bốn con số và các chữ số của chúng. Những chữ số được tính nằm trong ô.
:::

Các số 0 đứng đầu trong 0,0050 chỉ cho biết con số nhỏ đến đâu. Viết 5,0 mg thay cho 0,0050 g thì chúng biến mất. Số 0 ở cuối là chuyện khác. Nó nói rằng có người đã nhìn vào hàng ấy và thấy ở đó là số 0. Vì thế 5,00 g là một câu mạnh hơn 5,0 g.

Còn 500 g thì sao? Ta không nhìn ra được hai số 0 ấy có được đo hay không. Luỹ thừa của mười làm rõ điều đó: 5 × 10² g có một chữ số, còn 5,00 × 10² g có ba.

## Con số yếu nhất quyết định {#sec:sig-weakest-link}

Một sợi xích chắc bằng cái mắt yếu nhất của nó. Phép tính cũng thế. Trong phép tính cho cái cốc có hai mắt xích chắc. Hai khối lượng mol đều có bốn chữ số. Mắt xích thứ ba là 5,0 g với hai chữ số, và sợi xích sẽ đứt ở đó.

::: figure fig:sig-weakest-link {fig=s15-12-weakest-link width=1}
Phép tính vẽ thành một sợi xích. Mắt xích mảnh là con số có ít chữ số nhất.
:::

::: law law:sig-weakest (Con số yếu nhất quyết định) {lean="none: một quy tắc tiện dùng để viết số, không có gì để chứng minh"}
1. *Nhân hay chia:* kết quả có số chữ số bằng số chữ số của con số có ít chữ số nhất.
2. *Cộng hay trừ:* hãy nhìn các hàng, không nhìn số chữ số. Kết quả dừng ở hàng cuối cùng mà mọi con số đều có.
3. Những con số do đếm hoặc do quy định thì không giới hạn kết quả.
:::

Đây là một quy tắc nhanh. Nó có thể lệch khoảng một chữ số, và @sec:how-the-width-travels có một cách tinh hơn. Với các phép tính của tập này, nó đủ tốt.

::: example ex:sig-milestone (Phép tính cho cái cốc, hai lần)
**Bằng lời.** Chia số gam baking soda cho khối lượng mol của nó. Một mol baking soda cho một mol CO₂. Nhân với khối lượng mol của CO₂.

**Trước bài thực hành.** Tờ hướng dẫn ghi 5,0 g. Có hai chữ số đi vào.
$$ \frac{\qty{5.0}{g}}{\qty{84.01}{g/mol}} \times \qty{44.01}{g/mol} = \qty{2.6}{g}. $$

**Sau khi cân.** Cái cân bỏ túi có độ chia 0,01 g, và nó hiện 4,97 g. Có ba chữ số đi vào.
$$ \frac{\qty{4.97}{g}}{\qty{84.01}{g/mol}} \times \qty{44.01}{g/mol} = \qty{2.60}{g}. $$

**Kiểm tra bằng ước lượng.** Khí chiếm 44 trong 84 phần của baking soda, hơn một nửa một chút. Một nửa của 5 g là 2,5 g.
:::

Bạn có thấy số 0 trong 2,60 g không? Máy tính hiện 2,603615046, và nhiều người viết 2,6 vì "số 0 thì có là gì". Ở đây số 0 là chữ số thứ ba, và bạn đã trả tiền cho nó bằng một cái cân tốt hơn.

::: example ex:sig-density (Một mẩu kim loại)
Một mẩu kim loại có khối lượng 24,0 g. Trong ống đong, nó đẩy mặt nước dâng thêm 8,9 mL. Khối lượng riêng của nó là bao nhiêu?

**Bằng lời.** Chia khối lượng cho thể tích.
$$ \frac{\qty{24.0}{g}}{\qty{8.9}{mL}} = \qty{2.7}{g/mL}. $$

**Các chữ số.** Máy tính hiện 2,696629213. Khối lượng có ba chữ số và thể tích có hai, nên kết quả có hai.

**Kiểm tra bằng ước lượng.** 27 chia cho 9 là 3. Vậy đáp số nhỏ hơn 3 một chút.

Mỗi cm³ nhôm có 2,70 g, nên kim loại này có thể là nhôm. Sắt, với 7,87, bị gạch đi.
:::

## Những con số không có gì phải nghi ngờ {#sec:sig-counted}

Đặt 20 đồng xu lên bàn rồi đếm. Con số ấy không phải là 20,0 và cũng không phải "khoảng 20". Nó là 20, và sau dấu phẩy bạn muốn viết bao nhiêu số 0 cũng được. Số 2 nhỏ trong H₂O và số 2 lớn trong 2 H₂ cũng như vậy. Không ai đo chúng cả.

::: figure fig:sig-counted-not-measured {fig=s15-12-counted-not-measured width=1}
Bên trái là đếm, bên phải là đo. Con số do đếm không tham gia vào cuộc tìm mắt xích yếu nhất.
:::

Còn một loại nữa. Số hạt trong một mol, 6,02214076 × 10²³, là do con người quy định, như @sec:how-the-number-was-fixed đã kể. Nó cũng không có gì phải nghi ngờ. Nhưng khi bạn viết 6,02 × 10²³ thì chính bạn đã cắt nó còn ba chữ số.

Từ đó có một chuyện nhỏ. Có những bảng ghi 28,01 g/mol cho N₂, còn bảng của tập này dẫn đến 28,02. Các bảng kia cộng những khối lượng dài hơn và làm tròn một lần ở cuối. Ta làm tròn từng nguyên tử trước. Không cách nào là lỗi, và với ba chữ số thì cả hai đều là 28,0.

## Làm tròn ở dòng cuối {#sec:sig-round-at-the-end}

Khi nào thì cắt? Một lần, ở dòng cuối.

::: figure fig:sig-round-at-the-end {fig=s15-12-round-at-the-end width=1}
Cùng một phép tính trên hai tờ giấy. Bên trái, mọi chữ số nằm lại trong máy tính cho đến dòng cuối. Bên phải, dòng nào cũng bị cắt sớm mất một chữ số.
:::

Mỗi lần cắt, con số xê dịch một chút. Ở nửa bên phải của @fig:sig-round-at-the-end, số mol đi từ 0,05916 đến 0,06, và bước nhỏ ấy cuối cùng thành 0,04 g khí. Vậy hãy để các chữ số nằm lại trong máy tính. Khi viết ra giấy một dòng ở giữa, bạn viết dư một hay hai chữ số so với số cần.

::: misconception mis:sig-more-digits (Càng nhiều chữ số thì càng chính xác)
*"2,619331032 g tốt hơn 2,6 g, vì nó chính xác hơn."* Các chữ số sau 2,6 là của máy tính, và nó không biết gì về cái cốc của bạn: @sec:sig-weakest-link cho biết các chữ số của bạn dừng ở đâu. @fig:sig-misconception-more-digits cho thấy cùng cái bẫy ấy với hai cái thước. Trong một nghiên cứu, 153 học sinh của một trường ở Đức so sánh thời gian rơi của hai quả bóng [@kok2019]. Ai cũng thấy bằng ấy số đọc, với hai, ba hoặc bốn chữ số sau dấu phẩy. Trong nhóm có hai chữ số, không ai bỏ một câu trả lời đúng sau khi xem các số đọc. Trong hai nhóm kia, khoảng một phần mười đã bỏ. Trong một nghiên cứu sau đó với sinh viên một trường cao đẳng ở Hoa Kỳ, số chữ số dường như không gây khác biệt nào [@wan2021]. Trong cả hai nghiên cứu, thêm chữ số đều không giúp gì.
:::

::: figure fig:sig-misconception-more-digits {fig=s15-12-misconception-more-digits width=1}
Hai cái thước đo một cây bút chì. Cái ở trên rẻ tiền và đúng. Cái ở dưới in ra bị ngắn, và có vạch chia nhỏ hơn.
:::

::: check chk:how-many-digits
1. @fig:sig-check-digits có bốn phép tính cùng với màn hình máy tính. Hãy viết mỗi kết quả với các chữ số trung thực của nó.
2. 0,0600 mol có bao nhiêu chữ số có nghĩa? Hãy nói những số 0 nào được tính.
3. Một người bạn đếm được 24 quả trứng có khối lượng 1,44 kg. Bạn ấy nói: "24 có hai chữ số, nên một quả trứng có 60 g, và mình không được nói nhiều hơn." Bạn ấy đã quên điều gì?
:::

::: figure fig:sig-check-digits {fig=s15-12-check-digits width=0.95}
Bốn phép tính cho câu hỏi thứ nhất.
:::
