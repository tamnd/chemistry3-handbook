---
title: Những giây đầu tiên
source: content/B2-metabolism-and-bioenergetics/03-atp/04-the-first-seconds.md
source_hash: 7e8abe2b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba giây là hết? {#sec:adp-three-seconds}

Bạn đang ngồi, rồi bật dậy và chạy lên cầu thang nhanh hết sức. Trong khoảnh khắc đầu, chưa có gì trong chân bạn kịp thay đổi. Tim vẫn đập như trước, và máu mang đến đúng những gì nó mang đến một giây trước. Nhưng cơ thì bây giờ đã dùng ATP, và dùng nhiều. Khi làm việc nặng nhất, mức dùng có thể gấp hơn 100 lần lúc nghỉ [@calbet2020].

Lúc nghỉ, cơ có khoảng 8,2 mmol ATP trong mỗi lít nước của tế bào [@valkovic2017]. Giả sử một cơ đang làm việc nặng dùng 3 mmol/L trong mỗi giây. Con số này là tự đặt ra, và độ lớn của nó là có thể đạt tới. Khi ấy ATP hết sau $8{,}2/3 = 2{,}7$ giây. *Bạn có ngã ở bậc thứ ba không?*

Không. Và nếu nhìn được vào trong cơ, bạn sẽ thấy một điều còn lạ hơn. Sau năm giây làm việc nặng, ATP gần như vẫn ở mức cũ. Có một kho thứ hai làm đầy nó lại, nhanh bằng đúng mức dùng.

## Phân tử thứ hai có nhóm phosphate {#sec:adp-second-store}

::: definition def:adp-phosphocreatine (Phosphocreatine) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Phosphocreatine**, còn gọi là creatine phosphate, là creatine có một nhóm phosphoryl trên một nguyên tử nitơ của nó. Trong cơ, một enzyme tên là creatine kinase chuyển nhóm này sang ADP và chuyển ngược lại:

$$ \text{phosphocreatine} + \text{ADP} + \ce{H+} \rightleftharpoons \text{creatine} + \text{ATP}. $$ {#eq:adp-creatine-kinase}
:::

Chỉ có một bước duy nhất (@fig:adp-store-and-coin). Không có con đường dài nào phải thức dậy, không cần oxygen, và hai bạn ghép đã bơi sẵn cạnh nhau. Vì thế nó nhanh đến vậy. Một cơ thể 70 kg có khoảng 120 g creatine, và trong cơ lúc nghỉ, phần lớn số đó mang một nhóm phosphate [@wikipediaphosphocreatine2026].

::: figure fig:adp-store-and-coin {fig=b2-03-store-and-coin width=1}
Kho và đồng tiền. Phosphocreatine trao nhóm phosphate cho ADP, và lại có ATP. Lúc yên tĩnh, phản ứng chạy ngược và làm đầy kho.
:::

Vì sao phosphocreatine nằm cao đến thế? Hãy hỏi lại bốn lí do. Ở đây nhóm phosphate ngồi trên nitơ. Chừng nào nó còn ngồi đó, nguyên tử nitơ này phải chia electron với phosphorus. Khi nhóm phosphate rời đi, creatine có ba nguyên tử nitơ quanh một nguyên tử carbon, và một điện tích dương trải ra trên cả ba. Lí do thứ hai của @sec:adp-places-to-share làm phần lớn công việc.

::: example ex:adp-store (Kho làm đầy đồng tiền tốt đến đâu?)
Phosphocreatine với nước có −43,1 kJ/mol, và ATP với nước có −30,5 [@bettendorff2026]. Hãy tính $\Delta G^{\circ\prime}$ và $K'$ của việc chuyển sang ADP ở 25 °C.

*Ước lượng.* Cú rơi thứ nhất sâu hơn cú rơi thứ hai khoảng 13 kJ/mol. Như thế là hơn hai luỹ thừa của mười một chút.

<!-- chb:allow N007 the two energies are given in the example, from the table that it cites; the volume names no table of its own -->
*Lời giải.* $\Delta G^{\circ\prime} = -43{,}1 + 30{,}5 = -12{,}6$ kJ/mol, và $K' = e^{12{,}6/2{,}479} = 161$.

*Kiểm tra.* Có một đường thứ hai đi đến con số này. Những người nghiên cứu cơ dùng $1{,}66 \times 10^9$ L/mol cho phản ứng có viết cả H⁺ [@valkovic2017]. Ở pH 7, đó là $1{,}66 \times 10^9 \times 10^{-7} = 166$. Hai giá trị đến từ hai bảng khác nhau và chênh nhau 3 phần trăm. Ta đi tiếp với 166.

*Nếu như* tế bào trở nên acid hơn thì sao? H⁺ đứng ở bên trái của @eq:adp-creatine-kinase, nên nó đẩy về bên phải. Ở pH 6,5, hằng số là $1{,}66 \times 10^9 \times 10^{-6{,}5} = 520$. Thêm một chút acid thì kho trả ra dễ hơn.
:::

## Mười giây trên giấy {#sec:adp-ten-seconds}

Giờ ta tính được những giây đầu tiên. Với cơ lúc nghỉ, bài tổng quan cho 42 mmol/L creatine tất cả, và 85 phần trăm số đó mang một nhóm phosphate [@valkovic2017]. Vậy ta bắt đầu với 35,7 mmol/L phosphocreatine, 6,3 mmol/L creatine và 8,2 mmol/L ATP. Có bao nhiêu ADP? Nếu phản ứng của creatine kinase đang nằm nghỉ thì

$$ [\text{ADP}] = \frac{[\text{ATP}]\,[\text{creatine}]}{K'\,[\text{phosphocreatine}]} = \frac{\qty{8.2}{} \times \qty{6.3}{}}{166 \times \qty{35.7}{}} = \qty{0.0087}{mmol/L}. $$ {#eq:adp-free-adp}

Khoảng 9 µmol/L! Cứ mỗi ADP bơi tự do thì có hơn 900 ATP. Ít như thế thì không nhìn thấy trực tiếp được, và người ta tìm ra nó bằng chính phép tính này. Một bộ sưu tập mở các con số về tế bào cũng ghi 9 µmol/L cho cơ người lúc nghỉ [@bionumbersatp2026].

Mô hình có ba quy tắc. Công việc lấy 3 mmol/L nhóm phosphate trong mỗi giây. Creatine kinase nhanh đến mức phản ứng của nó lúc nào cũng nằm nghỉ. Và trong mười giây không có gì khác làm ra ATP.

::: figure fig:adp-ten-seconds {fig=b2-03-first-ten-seconds interactive=first-ten-seconds width=1}
Mười giây làm việc nặng trong một cơ tự đặt ra. Các đường được tính theo ba quy tắc trong bài, không phải số đo. Phosphocreatine giảm, còn ATP đứng yên. Đường nét đứt là ATP khi không có kho.
:::

Hãy đọc @fig:adp-ten-seconds từ trái sang phải:

| Thời gian | Phosphocreatine | ATP | ADP tự do |
| -----: | -----: | -----: | -----: |
| 0 s | 35,7 mmol/L | 8,20 | 0,009 |
| 5 s | 20,7 mmol/L | 8,16 | 0,05 |
| 10 s | 6,0 mmol/L | 7,9 | 0,29 |

Kho đã mất năm phần sáu số nhóm phosphate, còn ATP mất 3 phần trăm. *Tính theo hệ số thì chất nào thay đổi nhiều nhất?* Đó là ADP. Nó gấp 33 lần lúc đầu. Một con số nhỏ mà lớn lên với hệ số lớn thì làm chuông báo động rất tốt. Chính ATP thì làm chuông rất tồi, vì nó hầu như không nhúc nhích cho đến khi đã quá muộn. Ở Chương 13, bạn sẽ thấy tế bào đọc những chuông báo ấy thế nào.

Còn ở giây thứ 12? Kho gần cạn, và bây giờ ATP bắt đầu giảm, mà giảm nhanh. Cơ thật không đi đến đó theo cách này. Con đường của Chương 6 khởi động ngay trong những giây đầu, và cơ chậm lại. Trong một cuộc chạy nước rút thật, kho cũng dùng hết chỉ vài giây sau khi xuất phát [@calbet2020].

Bạn không cần tin suông vào hình này. Trong một nam châm mạnh, nguyên tử phosphorus phát ra tín hiệu, và mỗi loại phosphate có vạch riêng. Khi một cơ làm việc trong nam châm như thế, vạch của phosphocreatine nhỏ dần, vạch của phosphate tự do lớn lên đúng chừng ấy, còn ATP giữ nguyên [@valkovic2017]. Không ai phải lấy thứ gì ra khỏi chân.

Hai nhóm tìm ra phosphocreatine năm 1927, một nhóm ở Cambridge bên Anh và một nhóm ở Harvard bên Hoa Kỳ. Nó làm gì trong tế bào thì phải đến những năm sau mới rõ [@wikipediaphosphocreatine2026].

## Một hệ đệm {#sec:adp-buffer}

Bạn đã biết kiểu ứng xử này ở một chỗ khác. Dung dịch đệm giữ pH gần như không đổi khi bạn thêm acid, vì một kho ở cả hai bên của phản ứng đỡ lấy cú va (@def:buf-buffer). Phosphocreatine và creatine làm đúng như vậy cho thương số của ATP và ADP. Và cũng như hệ đệm, cặp này chỉ có giá trị khi cả hai chất còn đó.

Thêm một câu về điều *không* được nói ở đây. Mục này nói về một phân tử trong cơ. Nó không nói gì về việc ai nên ăn gì hay nên tập luyện thế nào.

::: check chk:adp-store
@fig:adp-check-store cho thấy hai cơ mô hình làm cùng một việc nặng. Một cơ có kho phosphocreatine, cơ kia không có.

1. Cặp đường nào là của cơ nào?
2. Ở cơ có kho, ATP bắt đầu giảm nhanh vào giây thứ mấy? Vì sao đúng lúc ấy?
3. Đoạn thẳng của phosphocreatine có độ dốc bao nhiêu, và độ dốc ấy cho bạn biết điều gì?
:::

::: figure fig:adp-check-store {fig=b2-03-check-the-store width=1}
Cho @chk:adp-store. ATP và phosphocreatine trong hai cơ tự đặt ra, tính theo ba quy tắc của @sec:adp-ten-seconds với mức dùng 4 mmol/L trong mỗi giây.
:::
