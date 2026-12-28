---
title: Lời giải
source: content/A3-instrumental-analysis/03-the-smallest-amount/solutions.md
source_hash: 5d3b85fd
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:det-two-rules
1. Không. Cái vạch của bạn ở 43,3, và 42,9 nằm thấp hơn nó.
2. Cái vạch của chị ấy ở 42, vậy với chị ấy đó là một tín hiệu. Chị ấy cũng sẽ gọi cứ sáu mẫu trắng thì một mẫu là tín hiệu. Một câu như "chúng tôi đã tìm thấy cái gì đó" chẳng có nghĩa gì nếu thiếu quy tắc đã sinh ra nó.
:::

::: answer chk:det-four-records
1. Với C và D. Ở C, bảy trong tám số đọc vượt vạch. D là bản ghi thú vị. Chỉ có ba số vượt vạch, nhưng ba trong tám là quá nhiều so với khả năng 5 phần trăm cho mỗi số, và cả tám số đều cao hơn trung bình của các mẫu trắng. Trong D cũng có cái gì đó, chỉ là ít hơn. Ở A không số nào vượt vạch, và điều này khớp với nước thường.
2. Với B. Một trong tám số đọc của nó vượt vạch. Với tám mẫu trắng, cứ ba ngày thì một ngày có chuyện này, vì $1 - 0{,}95^8 = 0{,}34$.
:::

::: answer chk:det-four-stories
1. A là báo động giả: không có sắt, mà báo cáo nói có sắt. B là bỏ sót: trong nồi canh có muối, mà người nấu nói không có. C cũng là bỏ sót. Que thử không đổi màu, nhưng caffeine có trong cốc.
2. D. Có đồng, và phòng thí nghiệm đã tìm ra nó. Việc giá trị chưa phải là giá trị tốt nhất là một loại sai khác, và nó thuộc về đường chuẩn.
:::

::: answer chk:det-below-the-limit
Người ấy đã so số đọc với lời hứa chứ không so với quan toà. Cái vạch ở 0,82 µg/L, và 1,1 cao hơn nó. Theo quy tắc thì *có* tín hiệu, với 5 phần trăm báo động giả. Giới hạn phát hiện không phải là cái vạch cho các số đọc. Một cốc có 1,1 µg/L cho tín hiệu trong hơn một nửa số lần.
:::

::: answer chk:det-read-the-limit
1. Mẫu trắng ở 20, và dải đi từ 17 đến 23, vậy $s_\mathrm{B} = 3$.
2. Đường thẳng leo từ 20 lên 45 giữa 0 và 5 µg/L, tức là 5 đơn vị cho mỗi µg/L. Giới hạn là $3{,}29 \times 3/5 = 2{,}0$ µg/L.
:::

::: answer chk:det-seller
Không ai biết. Với bảy mẫu trắng, mỗi giới hạn rất dễ sai đến nửa độ lớn của nó, mà hai giới hạn này chỉ khác nhau một phần tư. Cùng một cái máy có thể cho 2,1 hôm nay và 1,6 ngày mai. Hãy bảo anh ấy đo năm mươi mẫu trắng trên mỗi máy.
:::

::: answer chk:det-report
1. Dòng C, "đồng: 0". Chưa có cái máy nào từng đo được 0, và người đọc sẽ coi đó là bằng chứng. Dòng B khá hơn, nhưng thiếu giới hạn. Dòng A có một con số kèm độ không đảm bảo. Dòng D nói thật rằng chưa đo gì cả.
2. Viết "đồng: không phát hiện, nhỏ hơn 5 µg/L", với giới hạn của phòng thí nghiệm ấy.
:::

::: answer chk:det-three-laboratories
1. Với B, nơi việc đếm ánh sáng là phần lớn nhất.
2. Ở A, phần lớn độ phân tán đến từ thứ nằm trong mẫu trắng, vậy hãy rửa sạch các cốc. C có một cái đèn hay trôi, và nhiều ánh sáng hơn sẽ làm cả tín hiệu lẫn sự trôi lớn lên. Phòng ấy cần một chùm sáng thứ hai, hoặc một mẫu trắng trước và sau mỗi mẫu.
:::

## Những bước đầu tiên

::: answer exr:det-ten-blanks
1. 13,0 và 1,63 đơn vị. 2. Ở 15,7 đơn vị. 3. 2,7 µg/L. 4. Mẫu có số 16, và nó ở lại. 5. Cái vạch lên 16,0 đơn vị và giới hạn lên 3,0 µg/L.
:::

::: solution exr:det-ten-blanks
1. Tổng là 130, vậy trung bình là 13,0. Bình phương các khoảng cách cộng lại được 24, và $\sqrt{24/9} = 1{,}63$.
2. $13{,}0 + 1{,}645 \times 1{,}63 = 15{,}7$ đơn vị.
3. $3{,}29 \times 1{,}63/2{,}0 = 2{,}7$ µg/L.
4. Mẫu thứ bảy, với 16 đơn vị. Nó ở lại. Báo động giả trong mười mẫu trắng xảy ra trong 40 trên 100 trường hợp, vì $1 - 0{,}95^{10} = 0{,}40$. Nếu lần nào bạn cũng vứt mẫu trắng cao nhất, độ phân tán của bạn sẽ quá nhỏ và cái vạch của bạn quá thấp.
5. Cái vạch lên $13{,}0 + 1{,}83 \times 1{,}63 = 16{,}0$ đơn vị. Giới hạn là $2 \times 1{,}83 \times 1{,}63/2{,}0 = 3{,}0$ µg/L. Với mười mẫu trắng, bạn trả thêm khoảng một phần mười cho điều bạn chưa biết về độ phân tán.
:::

::: answer exr:det-hundred-alarms
1. 5. 2. 99,4 phần trăm. 3. 0,135, và 13 phần trăm. 4. Ở khoảng 3,3.
:::

::: solution exr:det-hundred-alarms
1. $100 \times 0{,}05 = 5$.
2. $1 - 0{,}95^{100} = 0{,}994$. Một ngày không có báo động nào mới là ngày lạ.
3. Ta nghĩ sẽ có $100 \times 0{,}00135 = 0{,}135$ báo động, và $1 - 0{,}99865^{100} = 0{,}126$ là khả năng có ít nhất một.
4. Ở ba độ lệch chuẩn, khả năng ấy vẫn còn 13 phần trăm, vậy cái vạch nên cao hơn một chút, còn ở 5 thì nó quá cao. Lời đáp chính xác là 3,28. *Ai hỏi một trăm câu thì cần một cái vạch cao gấp đôi so với khi hỏi một câu.*
:::

::: solution exr:det-which-mistake
1. Bỏ sót. Có cháy, mà không có tiếng báo nào.
2. Báo động giả. Không có muối.
3. Bỏ sót, nhưng là một lần bỏ sót thật thà. Có sắt, và số đọc nằm thấp hơn vạch. Câu viết vẫn đúng, vì 2 nhỏ hơn 6. Chữ "nhỏ hơn" có ích chính là ở chỗ này.
4. Câu trả lời đúng cho câu hỏi của cái cổng, vì nó được làm ra để tìm kim loại. Nó là báo động giả cho câu hỏi của những người gác cổng, vì họ tìm vũ khí. Một điều có phải là sai hay không còn tuỳ vào câu hỏi.
5. Ở cái cổng, một báo động giả tốn một phút, còn một lần bỏ sót có thể mất nhiều mạng người. Vì thế cái vạch thấp, và cổng hay kêu. Với thư thì ngược lại. Một bức thư bạn không muốn nhận tốn một giây, còn mất một bức thư của bạn bè có thể tốn hơn nhiều. Đây là chuyện lựa chọn, và bạn có thể có những lí do khác.
:::

::: solution exr:det-word-for-report
1. Rằng phòng thí nghiệm không biết đếm. Chẳng có thứ nước nào chứa ít hơn 0. Nhưng con số ấy không phải là lỗi. Các mẫu trắng phân tán quanh 0, và một nửa trong số đó thấp hơn 0.
2. "Trong giếng nhà tôi có 0,3 µg/L." Với độ phân tán 0,5, một cái giếng sạch cho 0,3 hoặc hơn trong khoảng 27 trên 100 trường hợp. Con số ấy không phân biệt được giếng thứ nhất với một cái giếng sạch.
3. Cái vạch là $1{,}645 \times 0{,}5 = 0{,}82$ µg/L và giới hạn là $3{,}29 \times 0{,}5 = 1{,}6$ µg/L. Giếng thứ nhất và thứ hai: "manganese không phát hiện, nhỏ hơn 1,6 µg/L". Giếng thứ ba: "manganese $7{,}3 \pm 0{,}5$ µg/L". Độ không đảm bảo là một độ lệch chuẩn của một số đọc.
4. Nếu nhiều giếng trong cùng một thung lũng cho 0,3; 0,5; 0,2 và 0,6, thì *trung bình* của chúng có thể cho thấy giếng nào cũng có một ít. Bốn lần "không phát hiện" thì không cho thấy điều đó.
:::

## Hai ý cùng lúc

::: answer exr:det-two-methods
1. Khung bên trái là phương pháp nhanh. 2. 59,9 đơn vị và 4,9 µg/L; 22,5 đơn vị và 2,5 µg/L. 3. Trong một nửa số lần; trong 5 phần trăm. 4. 2,5 µg/L. 5. Phương pháp nhanh, nếu ít trôi: 1,2 µg/L.
:::

::: solution exr:det-two-methods
1. Mẫu trắng của khung bên trái ở 50 đơn vị, và ngọn đồi của nó rộng. Đó là phương pháp nhanh.
2. Nhanh: cái vạch ở $50 + 1{,}645 \times 6 = 59{,}9$ đơn vị, và giới hạn là $3{,}29 \times 6/4 = 4{,}9$ µg/L. Chậm: cái vạch ở $20 + 1{,}645 \times 1{,}5 = 22{,}5$ đơn vị, và giới hạn là $3{,}29 \times 1{,}5/2 = 2{,}5$ µg/L.
3. Ở khung bên trái, chỗ giữa của ngọn đồi thứ hai ở 60 đơn vị, ngay tại vạch. Vậy một nửa ngọn đồi bị bỏ sót. Ở khung bên phải chỉ có một cái đuôi nhỏ nằm thấp hơn vạch, 5 phần trăm. Thứ nước ấy ở đúng giới hạn của phương pháp này.
4. Trung bình của bốn số phân tán $6/\sqrt 4 = 3$ đơn vị, vậy giới hạn là $3{,}29 \times 3/4 = 2{,}5$ µg/L. Việc này mất bốn phút và tốt ngang phương pháp chậm trong mười sáu phút.
5. Với 16 lần đọc nhanh, độ phân tán là $6/\sqrt{16} = 1{,}5$ đơn vị và giới hạn là 1,2 µg/L. Chừng này bằng nửa giới hạn của phương pháp chậm. Nhưng định luật căn bậc hai chỉ đúng chừng nào các số đọc không biết gì về nhau. Nếu máy trôi trong 16 phút, bạn phải đọc mẫu trắng xen vào giữa, và một phần lợi ích mất đi (@sec:noi-when-to-stop).
:::

::: solution exr:det-water-report
@fig:det-water-report-answer là bản báo cáo như nó phải thế.

::: figure fig:det-water-report-answer {fig=a3-03-answer-water-report width=0.9}
Dùng cho @exr:det-water-report. Bản báo cáo như nó phải thế. Một mô hình.
:::

1. *Calcium:* quá nhiều chữ số, và không có độ không đảm bảo. *Sắt* là dòng tốt. *Đồng:* một số 0. *Manganese:* thiếu giới hạn. *Kẽm:* một lượng âm chẳng nói gì với người đọc. Nó thuộc về quyển sổ. *Nickel:* "không phát hiện" là không đúng, vì chưa ai đo nó.
2. Dòng nickel. Ai hỏi lại thì sửa được mọi dòng khác. Còn ở đây người đọc tin rằng đã có một phép thử và kết quả là tốt. Số 0 của đồng đứng thứ hai.
3. Xem hình.
4. "Nhỏ hơn" và "không phát hiện". Một câu là đủ: "Nếu có nhiều chừng này, gần như chắc chắn chúng tôi đã thấy nó. Có thể có ít hơn, hoặc không có gì." Có lẽ thêm cả dấu ± và độ không đảm bảo chuẩn là gì.
:::

::: answer exr:det-dirty-blank
1. Đi thẳng: 0,0 và 0,37 µg/L. Trọn con đường: 4,0 và 2,43 µg/L. 2. 1,4 và 9,2 µg/L. 3. Không. 4. Không, nếu bạn không nêu được lí do. 5. Xem lời giải.
:::

::: solution exr:det-dirty-blank
1. Hàng thứ nhất cộng lại được 0,0, còn các bình phương được 0,96, vậy $s = \sqrt{0{,}96/7} = 0{,}37$. Hàng thứ hai cộng lại được 32,0, vậy trung bình là 4,0. Bình phương các khoảng cách cộng lại được 41,42, và $s = \sqrt{41{,}42/7} = 2{,}43$.
2. $2 \times 1{,}89 \times 0{,}37 = 1{,}4$ µg/L và $2 \times 1{,}89 \times 2{,}43 = 9{,}2$ µg/L. Con đường qua phòng thí nghiệm làm giới hạn tệ đi hơn sáu lần.
3. Không. Nó lấy đi 4,0 là phần chung cho mọi cốc. Độ phân tán từ cốc này sang cốc khác vẫn còn, mà giới hạn được làm ra từ độ phân tán.
4. Chỉ khi bạn biết chuyện gì đã xảy ra với cốc ấy, chẳng hạn có người thấy một vảy gỉ rơi vào. Nếu bạn không biết, thì mẫu tiếp theo cũng có thể nhận một hạt như thế. Bỏ con số ấy đi sẽ cho một giới hạn đẹp trên giấy và một báo động giả vào tuần sau.
5. Đi tìm hạt gỉ. Đặt các cốc không ở nhiều chỗ trong tủ hút, rửa một nửa số cốc hai lần, đậy vài cốc lại, rồi đọc tất cả. Và hãy xem lại chừng 3 µg/L chung cho bảy mẫu kia: nó đến từ một thứ có mặt trong mọi cốc, có lẽ là từ acid.
:::

::: answer exr:det-seven-or-twenty
1. 1,94 và 1,73 µg/L. 2. Từ 0,9 đến 3,0 µg/L, và từ 1,2 đến 2,3 µg/L. 3. 1,4 µg/L. 4. Với quan toà thì mẫu trắng, còn muốn giới hạn thấp hơn thì đọc mẫu lần thứ hai.
:::

::: solution exr:det-seven-or-twenty
1. $2 \times 1{,}94 \times 2{,}0/4{,}0 = 1{,}94$ µg/L và $2 \times 1{,}73 \times 2{,}0/4{,}0 = 1{,}73$ µg/L.
2. Từ $0{,}45 \times 1{,}94 = 0{,}9$ đến $1{,}55 \times 1{,}94 = 3{,}0$ µg/L với bảy mẫu trắng. Từ $0{,}68 \times 1{,}73 = 1{,}2$ đến $1{,}31 \times 1{,}73 = 2{,}3$ µg/L với hai mươi mẫu.
3. Trung bình của hai số phân tán $2{,}0/\sqrt 2 = 1{,}41$ đơn vị. Giới hạn là $1{,}94/\sqrt 2 = 1{,}4$ µg/L.
4. 13 mẫu trắng hạ giới hạn xuống một phần mười, nhưng chúng cho bạn biết rõ hơn nhiều nó lớn bao nhiêu. Những lần đọc thứ hai hạ nó xuống ba phần mười, nhưng bạn vẫn không biết rõ nó. Quan toà muốn một giới hạn tin được. Với chính 13 thứ nước kia thì những lần đọc thứ hai đem lại nhiều hơn. *Nhiều phòng thí nghiệm không cần phải chọn:* họ giữ lại các mẫu trắng của mọi ngày khác.
:::

::: answer exr:det-mean-of-ten
1. 2,5 đơn vị và 2,1 µg/L. 2. 1,63 đơn vị và 1,3 µg/L. 3. 0,79 đơn vị và 0,65 µg/L. 4. Khi các cốc sạch, hoặc khi mỗi lần đọc có một cốc riêng.
:::

::: solution exr:det-mean-of-ten
1. Các bình phương cộng với nhau: $\sqrt{2{,}0^2 + 1{,}5^2} = 2{,}5$ đơn vị, và $3{,}29 \times 2{,}5/4{,}0 = 2{,}1$ µg/L.
2. Chỉ độ phân tán của máy co lại: $\sqrt{2{,}0^2/10 + 1{,}5^2} = 1{,}63$ đơn vị, và giới hạn là 1,3 µg/L. Bụi bẩn trong một cái cốc thì như nhau ở cả mười lần đọc.
3. Giờ cả hai phần đều co lại: $2{,}5/\sqrt{10} = 0{,}79$ đơn vị, và giới hạn là 0,65 µg/L.
4. Khi cả mười lần đọc đều lặp lại *trọn* con đường. Ở câu 2, anh ấy hứa 0,65 mà được 1,3.
:::

::: answer exr:det-many-less-than
1. Giữa 5,7 và 8,2 µg/L. 2. 6,75 µg/L. 3. Năm. Từ sáu tháng trở lên, bạn chỉ còn nói được "nhỏ hơn" một số nào đó. 4. Giữa 6,7 và 7,0 µg/L. 5. Người ta đã đặt số 0 vào danh sách thứ nhất.
:::

::: solution exr:det-many-less-than
1. Bảy con số cộng lại được 68,0. Với số 0, trung bình là $68{,}0/12 = 5{,}7$ µg/L. Với giới hạn, nó là $(68{,}0 + 5 \times 6{,}0)/12 = 8{,}2$ µg/L.
2. Với mười hai tháng, trung vị nằm giữa tháng thứ sáu và tháng thứ bảy. Năm tháng chưa biết là những tháng thấp nhất, vậy tháng thứ sáu là 6,4 và tháng thứ bảy là 7,1. Trung vị là 6,75 µg/L. Các tháng chưa biết chỉ cần thấp hơn 6,4, và đúng là chúng thấp hơn.
3. Năm. Với sáu tháng, trung vị nằm giữa một giá trị chưa biết và giá trị thấp nhất đã biết. Khi ấy bạn vẫn nói được rằng ít nhất một nửa số tháng thấp hơn 6,0, hoặc cho biết giá trị mà chỉ một phần tư số tháng vượt qua.
4. Giờ tổng là 80,5. Với số 0 cho hai tháng cuối, trung bình là 6,7, và với giới hạn thì $(80{,}5 + 2 \times 2{,}0)/12 = 7{,}0$ µg/L. Hai bức tường đã đến gần nhau.
5. Các chai vẫn là những chai ấy, và sắt trong đó cũng vậy. Trung bình thứ nhất được tính với các số 0, và khi giới hạn tốt hơn thì số 0 ít đi. Chỉ có phép tính là đã tăng. Một bản báo cáo trung thực nêu cả hai bức tường.
:::

## Cho một buổi tối

::: hint exr:det-derive-329
Vẽ hai ngọn đồi và cái vạch. Từ chỗ giữa của ngọn đồi bên trái đến cái vạch là bao xa, và từ cái vạch đến chỗ giữa của ngọn đồi bên phải là bao xa?
:::

::: answer exr:det-derive-329
2. 3,29; 4,65 và 3,0. 4. 4,1. 5. Nó giảm theo $1/\sqrt n$.
:::

::: solution exr:det-derive-329
1. Cái vạch đứng cao hơn chỗ giữa của các mẫu trắng $z_\alpha s$. Chỗ giữa của mẫu đứng cao hơn cái vạch $z_\beta s$. Cộng lại là $(z_\alpha + z_\beta)\,s$.
2. $1{,}645 + 1{,}645 = 3{,}29$. $2{,}326 + 2{,}326 = 4{,}65$. $3{,}000 + 0 = 3{,}0$.
3. Hệ số thứ ba. Nó hứa là hầu như không có báo động giả, chỉ 0,135 phần trăm. Một mẫu ở giới hạn này bị bỏ sót trong một nửa số lần, vì nó nằm đúng trên vạch.
4. Hai đoạn đường có bề rộng khác nhau: $1{,}645\,s_\mathrm{B} + 1{,}645 \times 1{,}5\,s_\mathrm{B} = 4{,}1\,s_\mathrm{B}$. Cái vạch không hề dời chỗ, vì nó chỉ biết các mẫu trắng. Chỉ có lời hứa trở nên đắt hơn.
5. Trung bình của $n$ số đọc phân tán $s/\sqrt n$. Vậy giới hạn là $(z_\alpha + z_\beta)\,s/(b_1\sqrt n)$. Điều này đúng chừng nào không có phần phân tán nào chung cho cả $n$ số đọc.
:::

::: hint exr:det-chance-of-miss
Hãy đo mỗi độ cao từ chỗ giữa của *mẫu*, và lấy độ lệch chuẩn của mẫu làm đơn vị. Khi ấy cái vạch cao bao nhiêu?
:::

::: answer exr:det-chance-of-miss
2. 5; 26; 64; 91,2 và 99,1 phần trăm. 3. Ở 0,82 µg/L, ngay tại vạch. 4. Trong một nửa số lần.
:::

::: solution exr:det-chance-of-miss
1. Chỗ giữa của mẫu đứng cao hơn mẫu trắng $b_1 x$, và cái vạch đứng cao hơn mẫu trắng $1{,}645\,s_\mathrm{B}$. Từ chỗ giữa của mẫu đến cái vạch là $1{,}645\,s_\mathrm{B} - b_1 x$. Chia cho bề rộng $s_\mathrm{B}$. Một số đọc bị bỏ sót nếu nó nằm thấp hơn độ cao này.
2. Với mỗi µg/L, độ cao giảm $4/2 = 2$. Vậy năm độ cao là 1,645; 0,645; −0,355; −1,355 và −2,355. Khả năng được thấy là $100 - 95 = 5$; 26; 64; 91,2 và 99,1 phần trăm.
3. Nó dốc nhất ở chỗ độ cao bằng 0, vì ở đó đường cong hình chuông cao nhất. Đó là $x = 1{,}645 \times 2/4 = 0{,}82$ µg/L, lượng ứng với cái vạch, với 50 phần trăm. Hãy so đường cong của bạn với @fig:det-wall.
4. Giới hạn là $x_\mathrm{LOD} = 3{,}29\,s_\mathrm{B}/b_1$. Đặt $x = u\,x_\mathrm{LOD}$ vào độ cao: nó thành $1{,}645 - 3{,}29\,u$. Độ phân tán và độ dốc đã biến mất. Với $u = \frac12$, độ cao bằng 0, vậy một nửa số mẫu như thế được tìm ra, với mọi cái máy.
5. Nó sẽ bằng 0 cho đến giới hạn rồi nhảy vọt lên 100 phần trăm. Không cái máy nào có nhiễu mà lại có một đường cong như thế.
:::

::: hint exr:det-blanks-in-a-year
Cho $1/\sqrt{2(n-1)}$ bằng 0,10 rồi bình phương hai vế.
:::

::: answer exr:det-blanks-in-a-year
1. 51 và 201. 2. Chẳng hạn 2200. 3. Đến khoảng 1,5 phần trăm, nếu không có gì thay đổi.
:::

::: solution exr:det-blanks-in-a-year
1. Từ $2(n-1) = 1/0{,}10^2 = 100$ suy ra $n = 51$. Với 5 phần trăm thì $2(n-1) = 400$ và $n = 201$. Muốn độ không đảm bảo còn một nửa thì phải trả gấp bốn số mẫu trắng.
2. Ta lấy 5 loạt đo trong một ngày, mỗi loạt 2 mẫu trắng, và 220 ngày làm việc: $5 \times 2 \times 220 = 2200$ mẫu trắng. Với một loạt đo trong một ngày thì vẫn còn 440. Con số của bạn có thể là một số khác.
3. $1/\sqrt{2 \times 2199} = 0{,}015$. Vậy phòng thí nghiệm có đủ 51 mẫu trắng sau khoảng một tuần, và sau một năm nó biết độ phân tán rõ hơn mức nó cần.
4. Vì độ phân tán của một buổi chiều không phải là độ phân tán của cả năm. Đèn già đi, acid lấy từ một chai mới, một người khác rửa các cốc. Một mẫu được đo vào *một* ngày nào đó, và giới hạn phải đúng cho ngày ấy.
5. Một cái đèn mới, một đầu dò mới, một cách rửa khác, một căn phòng mới. Sau một ngày như thế, phòng thí nghiệm bắt đầu một danh sách mới.
:::

::: hint exr:det-traces-found
Những con sông nào sẽ cho ra bản báo cáo cũ? Một con sông có 8 ng/L có cho ra nó không?
:::

::: answer exr:det-traces-found
2. Không ai nói được. 3. Mười triệu lít.
:::

::: solution exr:det-traces-found
1. Các dấu nằm ở 1, 8 và 100. Vùng của giá trị cũ đi từ mép trái của trục đến 100. Nó không có đầu bên trái, vì trên một trục đi theo luỹ thừa của mười thì không có số 0.
2. Bản báo cáo cũ khớp với một con sông có 8 ng/L, và cũng khớp với một con sông có 80 hay không có gì. Vậy caffeine có thể đã tăng, đã giảm, hoặc vẫn thế. Hai bản báo cáo chỉ nói rằng khi ấy nó nhỏ hơn 100 và bây giờ nó là 8. Điều chắc chắn đã thay đổi là cái máy.
3. 80 mg là 80 triệu ng, và $80\,000\,000/8 = 10\,000\,000$ lít. Đó là một cái hồ 100 nhân 50 nhân 2 mét.
4. Chẳng hạn: "Phòng thí nghiệm nay thấy được một cốc cà phê trong mười triệu lít nước. Trong sông có 8 ng/L caffeine; cái máy cũ không thể thấy một lượng ít như thế."
5. Trung bình của 200 số đọc phân tán ít hơn một số đọc mười bốn lần. Nếu các con số gốc còn được giữ, cả dấu của chúng, thì trung bình của chúng có thể cho thấy thời ấy có nhiều hơn hay ít hơn 8 ng/L. Từ 200 lần "không phát hiện" thì chẳng ai tìm ra được. Trung bình của các mẫu trắng cũ cũng phải được biết rõ ngang như thế.
:::

::: hint exr:det-two-laboratories
Đọc hàng có các hệ số trước. Hệ số nào thuộc về @eq:det-critical-level?
:::

::: answer exr:det-two-laboratories
1. 0,82 và 2,45 µg/L. 2. A cho một cái vạch và B cho một lời hứa. 3. 1,6 và 1,9 µg/L.
:::

::: solution exr:det-two-laboratories
1. A: $1{,}645 \times 2{,}0/4{,}0 = 0{,}82$ µg/L. B: $2 \times 2{,}13 \times 2{,}3/4{,}0 = 2{,}45$ µg/L. Hai số khác nhau 3 lần.
2. A so các số đọc với con số của mình, vậy đó là một cái vạch. Ở đó, một mẫu có 0,8 µg/L bị bỏ sót trong một nửa số lần. B cho biết lượng hiếm khi bị bỏ sót, và trả bằng hệ số của mình cho việc chỉ có năm mẫu trắng.
3. A: $3{,}29 \times 2{,}0/4{,}0 = 1{,}6$ µg/L. B: $3{,}29 \times 2{,}3/4{,}0 = 1{,}9$ µg/L. Từ chỗ khác nhau 3 lần chỉ còn 1,15 lần, và với năm mẫu trắng thì không ai nói được chỗ khác nhau này có thật hay không.
4. B đọc các mẫu trắng trong năm ngày, vậy những gì thay đổi từ ngày này sang ngày khác đều nằm trong độ phân tán của phòng ấy. Lí do thứ hai là ngẫu nhiên. Một độ phân tán tính từ năm mẫu trắng rất dễ sai một phần ba.
5. Hệ số cùng với loại của nó (vạch hay lời hứa), số mẫu trắng, và các mẫu trắng đã được làm thế nào: vào những ngày nào, và đi trọn con đường hay đi thẳng vào máy.
:::
