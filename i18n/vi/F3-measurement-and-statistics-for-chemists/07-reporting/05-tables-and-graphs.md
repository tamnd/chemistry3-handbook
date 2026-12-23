---
title: Bảng và đồ thị
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/05-tables-and-graphs.md
source_hash: 1a7d199a
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:rep-bad-table là một bảng trong một báo cáo. Chúng tôi nghĩ ra nó, nhưng rồi bạn sẽ gặp những bảng như thế.

::: figure fig:rep-bad-table {fig=f3-07-bad-table width=0.85}
Bốn loại giấm trong một bảng bị coi là xong quá sớm. Hãy tìm sáu điều bạn sẽ phải hỏi tác giả. Bảng này do chúng tôi nghĩ ra.
:::

Trước khi đọc tiếp, hãy viết các câu hỏi của bạn ra. Hãy hình dung tác giả đã chuyển sang nước khác và không trả lời thư.

## Một bảng không cần viết thư hỏi {#sec:rep-table}

Đây là câu hỏi của chúng tôi. Rốt cuộc đã đo gì, và bằng phương pháp nào? Các thể tích tính bằng đơn vị nào, và "acid" tính bằng đơn vị nào? Nên tin bao nhiêu chữ số của 62,662175? Có phải 20,9 được đọc kém mịn hơn 18,32, hay một số không đã bị mất? "Sai số" là độ phân tán của các lần chuẩn độ, hay là thứ gì lớn hơn, và đã chuẩn độ mấy lần? Còn giấm D không có acid nào chăng?

Câu cuối có thể gây hại thật. Tác giả viết 0 vì không có kết quả. Bình đã vỡ. Nhưng một máy đọc bảng này sẽ coi số 0 là con số như mọi con số, và trung bình của bốn loại giấm sẽ thấp đi một phần tư.

::: figure fig:rep-good-table {fig=f3-07-good-table width=1}
Vẫn bốn loại giấm ấy. Mọi câu hỏi ở trên đều có lời đáp trong bảng hay ở các dòng quanh bảng, và một lời đáp nằm ở đây: độ không đảm bảo đo chuẩn gồm phần của pipette, của dung dịch sodium hydroxide và độ phân tán của các lần chuẩn độ.
:::

Hãy so nó với @fig:rep-good-table, từng dòng một. Đầu đề của bảng cho biết phương pháp. Số lần chuẩn độ có cột riêng. Với cái bình vỡ, bảng ghi "k. đ.", và một ghi chú nói chữ ấy nghĩa là gì. Mỗi cột có cùng số chữ số thập phân, nên các dấu phẩy thẳng hàng và mắt nhận ra số lớn hơn nhờ độ dài của nó. Quy tắc của Chương 1 sẽ cho giấm A và C một chữ số của độ không đảm bảo, còn giấm B hai. Trong một cột thì bạn dùng hai cho tất cả.

Đơn vị nằm ở đầu cột, sau dấu gạch chéo: "$V$ / mL". Hãy đọc nó như một phép chia (@sec:uni-head-equation). Thể tích là 20,87 mL. Chia nó cho một mililít thì còn lại con số thuần tuý 20,87. Con số ấy đứng trong cột. Vậy đầu cột nói đúng việc đã làm, và cách viết ấy cũng dùng được ở trục của một đồ thị.

Còn cái tên cột "acid"? Nó có thể là acetic acid hay là tất cả các acid, trong mỗi lít hay trong mỗi 100 g. Bảng tốt có một kí hiệu, một đơn vị, và một đầu đề giải thích kí hiệu ấy.

## Một danh sách do người khác dựng {#sec:rep-list-of-constants}

Bảng số được làm cẩn thận nhất trong khoa học là danh sách các hằng số cơ bản. Cứ vài năm, một nhóm tên là CODATA so sánh mọi phép đo tốt rồi công bố một giá trị tốt nhất cho mỗi hằng số, kèm độ không đảm bảo đo chuẩn của nó [@codata2022]. Danh sách dùng dấu ngoặc của Chương 1, và nhờ đó bạn so sánh được những hằng số không có gì chung.

::: example ex:rep-codata (Hai dấu ngoặc)
Trong danh sách năm 2022, hằng số hấp dẫn là $6{,}67430(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. Hằng số khối lượng nguyên tử là $1{,}66053906892(52) \times 10^{-27}$ kg. Mỗi hằng số được biết rõ đến đâu?

1. Dấu ngoặc đếm theo các chữ số cuối. Với hấp dẫn, đó là $0{,}00015$ trong $6{,}67430$, vậy $0{,}00015/6{,}67430 = 2{,}2 \times 10^{-5}$, tức 22 phần triệu.
2. Với hằng số khối lượng, đó là $0{,}00000000052/1{,}66053906892 = 3{,}1 \times 10^{-10}$, tức 3 phần mười tỉ.

Hằng số thứ hai được biết rõ hơn 70 000 lần. Cả hai lần, luỹ thừa của mười và đơn vị đều đã biến mất, nên độ không đảm bảo tương đối cho phép bạn so lực hấp dẫn với khối lượng của một nguyên tử.
:::

::: figure fig:rep-constants-by-digits {fig=f3-07-constants-by-digits width=1}
Bảy hằng số của thiên nhiên xếp theo độ không đảm bảo tương đối, trên một trục logarit. Mỗi bước sang phải là tốt hơn mười lần. Dữ liệu: [@codata2022].
:::

Trong @fig:rep-constants-by-digits, hấp dẫn đứng sau xa các hằng số khác. Hằng số Rydberg, tìm được từ ánh sáng của hydrogen, được biết đến một phần triệu triệu. Vài hằng số của danh sách vắng mặt trong hình, vì chúng không có độ không đảm bảo nào. Hằng số Avogadro là một trong số đó, và Chương 2 kể vì sao: con số của nó được ấn định bằng một quyết định.

## Những thanh không nói gì {#sec:rep-bars}

Đồ thị có dấu riêng thay cho ±, là [thanh sai số]{.idx}. Nó mắc cùng một bệnh, như bạn thấy ở @fig:rep-bars-that-say-nothing.

::: figure fig:rep-bars-that-say-nothing {fig=f3-07-bars-that-say-nothing width=1}
Hai trung bình, mỗi cái có thanh ± 1. Bên trái là thứ được in ra. Bên phải là hiệu của hai trung bình, 1,5, với khoảng hai độ không đảm bảo đo chuẩn suy từ mỗi nghĩa của thanh, nếu mỗi trung bình có 9 số đọc.
:::

Hai mẫu có khác nhau không? Nếu thanh là độ lệch chuẩn từ 9 số đọc thì mỗi trung bình có $u = 1/\sqrt{9} = 0{,}33$. Khi đó hiệu 1,5 có $u = 0{,}33\,\sqrt{2} = 0{,}47$, và nó lớn hơn ba lần độ không đảm bảo của mình. Nếu thanh chính là độ không đảm bảo đo chuẩn thì hiệu có $u = 1{,}41$, và rất có thể chẳng có hiệu nào. Trong cả hai trường hợp, hình vẽ giống hệt nhau. Nó không chứa thông tin gì cho đến khi có người nói các thanh là gì.

Ba tác giả đã viết một danh sách quy tắc cho loại thanh này, dành cho bạn đọc một tạp chí sinh học tế bào. Quy tắc đầu tiên đòi bạn nói trong chú thích rằng các thanh cho thấy điều gì, vì thiếu lời ấy thì chúng "vô nghĩa, hoặc gây hiểu lầm" [@cumming2007]. Một quy tắc khác nói về những bộ số nhỏ. Nếu chỉ có ba số đọc, đừng vẽ thanh nào cả. Hãy vẽ ba điểm. Ở đầu chương chúng tôi đã làm thế với bốn lần cân của Rayleigh, và không ai có thể đọc sai các chấm.

Vài thói quen khác cũng giúp người đọc đồ thị. Trục mang tên và đơn vị, như đầu cột của bảng. Giá trị đo được là các điểm, còn một đường đi qua chúng là một lời khẳng định cần có lí do, chẳng hạn một định luật đã được khớp với số liệu. Khi bạn dùng cột thay cho điểm, trục của chúng phải bắt đầu từ không, vì mắt lấy chiều dài của cột làm con số (@fig:rep-columns-from-zero).

::: figure fig:rep-columns-from-zero {fig=f3-07-columns-from-zero width=1}
Cùng hai hiệu suất, 71 và 74 phần trăm, vẽ ba lần. (a) Trục bắt đầu từ 70, và cột thứ hai cao gấp bốn lần. (b) Trục bắt đầu từ không. (c) Điểm có thanh thì được dùng trục ngắn, vì không ai đọc chúng theo chiều dài. Thanh là một độ không đảm bảo đo chuẩn, 1 phần trăm.
:::

## Khi các thanh chồng lên nhau {#sec:rep-overlap}

Giả sử chú thích đã viết đúng như phải viết. Khi đó nhiều người dùng một quy tắc: nếu các thanh chồng lên nhau thì không có khác biệt, còn nếu không chồng thì có. Quy tắc ấy có thể đúng cho mọi loại thanh không?

::: derivation der:rep-overlap (Thanh rời nhau ở đâu và khác biệt rõ ràng ở đâu) {lean="none: quy tắc cộng bình phương được suy ra ở Chương 3, phần còn lại là so sánh ba con số"}
Hai trung bình cách nhau $D$. Mỗi cái có cùng độ không đảm bảo đo chuẩn $u$, biết rõ, và sai số của chúng không biết gì về nhau.

1. Vẽ các thanh hẹp $\pm u$. Chúng chạm nhau khi $D = 2u$. Quá mức ấy, giữa chúng có khe hở.
2. Vẽ các thanh rộng $\pm 2u$. Chúng chạm nhau khi $D = 4u$.
3. Hiệu có độ không đảm bảo của riêng nó. Các bình phương cộng lại (@eq:sca-squares-add), nên
$$ u(D) = \sqrt{u^2 + u^2} = \qty{1.41}{}\,u. $$
4. Ta gọi khác biệt là rõ ràng khi khoảng $D \pm 2\,u(D)$ không chứa số không. Điều đó xảy ra khi
$$ D > 2\,\sqrt{2}\,u = \qty{2.83}{}\,u. $$ {#eq:rep-clear}
:::

Không loại thanh nào rời nhau ở đúng chỗ. Giữa $2u$ và $2{,}83u$, các thanh hẹp đã rời nhau mà khác biệt vẫn chưa rõ. Giữa $2{,}83u$ và $4u$, các thanh rộng còn chồng lên nhau mà khác biệt đã rõ. Chỉ ở ngoài hai vùng này, cả hai quy tắc mới cho câu trả lời đúng. @fig:rep-bars-overlap có ba cặp trung bình: một cặp ở vùng thứ nhất, một cặp ở vùng thứ hai và một cặp ở phía trên cả hai vùng.

::: figure fig:rep-bars-overlap {fig=f3-07-bars-overlap interactive=bars-overlap width=1}
Ba cặp trung bình, cách nhau 2,4; 3,4 và 4,4 độ không đảm bảo đo chuẩn. Phần dày của thanh là ± $u$ và phần mảnh là ± $2u$. Dòng chữ bên dưới cho biết khác biệt có rõ ràng hay không.
:::

Lỗi này phổ biến, và một bài viết chỉ ra những cách dùng sai thống kê có một trường hợp với con số cụ thể [@greenland2016, misinterpretation 21]. Một khoảng đi từ 1,04 đến 4,96 và khoảng kia từ 4,16 đến 19,84. Chúng chồng lên nhau. Nhưng hai trung bình là 3 và 12, độ không đảm bảo đo chuẩn là 1 và 4, nên hiệu là 9 với $u = \sqrt{1^2 + 4^2} = 4{,}1$. Như thế là hơn hai lần độ không đảm bảo của nó.

Vậy đừng xét một khác biệt bằng cách nhìn các thanh. Hãy tính nó, và cho nó một thanh của riêng nó. Chương 8 làm việc này cho đúng cách, cả với ít số đọc.

::: check chk:tables-and-graphs
1. Một cột có đầu cột "$m$ / mg" và ô ghi 48,2. Cột khác có đầu cột "$10^3\,c$ / (mol/L)" và ô ghi 1,75. Đó là những đại lượng nào?
2. Khối lượng của proton là $1{,}67262192595(52) \times 10^{-27}$ kg. Nó được biết đến mấy phần trong $10^{10}$?
3. Hai trung bình là 14,1 và 15,0, mỗi cái có $u = 0{,}3$. Các thanh ± $u$ có chồng lên nhau không? Các thanh ± $2u$ thì sao? Khác biệt có rõ ràng không?
4. Một tờ báo có đồ thị với hai cột, 96 và 98 phần trăm. Cột thứ hai cao gấp ba lần cột thứ nhất. Người ta đã vẽ nó thế nào?
:::

Mọi con số cho đến đây đều ở xa số không. Con số tiếp theo thì không, và ở đó những nhà hoá học giỏi bắt đầu viết ra những điều kì lạ.
