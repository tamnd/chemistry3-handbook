---
title: Dấu phẩy nghĩa là gì
source: content/B2-metabolism-and-bioenergetics/02-free-energy-in-a-cell/02-what-the-prime-means.md
source_hash: efcf203a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một nét nhỏ mang nghĩa lớn {#sec:fre-prime}

Hãy nhìn kí hiệu ấy lần nữa: $\Delta G^{\circ\prime}$. Cái vòng thì bạn đã biết. Nó nói rằng mỗi chất tan đứng ở 1 mol/L và mỗi chất khí ở 1 bar. Với một nhà hoá học làm việc cùng acid mạnh, đó là lựa chọn hợp lí. Với tế bào thì lạ, vì cái vòng cũng đặt *ion hydrogen* ở 1 mol/L. Như vậy là pH 0, và không tế bào nào sống nổi ở đó.

Vì thế những người nghiên cứu tế bào đã thống nhất một vạch xuất phát khác, và dấu phẩy là dấu hiệu của nó.

::: definition def:fre-biochemical-standard-state (Trạng thái chuẩn sinh hoá) {lean="none: một định nghĩa, không có gì để chứng minh"}
Ở **trạng thái chuẩn sinh hoá**, pH được giữ ở 7, hoặc ở một giá trị khác mà bảng ghi rõ. Nước có hoạt độ 1. Mọi chất khác đứng ở 1 mol/L, và một cái tên thay cho tất cả các dạng mang điện của cùng một chất. Giá trị chuẩn ở các điều kiện này có dấu phẩy: $\Delta G^{\circ\prime}$ và $K'$.
:::

Trong tập này ta gọi nó là "giá trị chuẩn ở pH 7". Còn $\Delta G$ của @eq:fre-real-gibbs thì ta gọi là "giá trị thực", và nói thêm là của tế bào nào. Những chữ này dài hơn "delta G", và chúng tránh cho bạn cái sai hay gặp nhất của chương.

*Vì sao nước và ion hydrogen được đứng ngoài $Q$?* Vì trong tế bào chúng không thay đổi. Một lít nước có 55 mol nước, và một phản ứng dùng một phần nghìn mol chẳng làm con số ấy suy suyển. Ion hydrogen thì hiếm, nhưng tế bào có các hệ đệm giữ cho pH đứng yên. Vì thế cả hai được đưa vào hằng số, một lần là xong. Một chất có lượng không đổi thì không cần đếm đi đếm lại.

Một cái tên cho mọi dạng mang điện cũng là một món quà cùng loại. ATP trong nước ở pH 7 là cả một đám đông hạt, hạt thì có bốn điện tích âm, hạt thì có ba, và nhiều hạt đang giữ một ion magnesium (magie). Không ai muốn viết cho mỗi loại một phương trình. Dấu phẩy cho phép ta viết "ATP" mà hiểu là cả đám đông ấy.

## Bảng số giữ cố định những gì {#sec:fre-held-fixed}

Món quà nào cũng có giá. Giá trị ấy đúng với các điều kiện của bảng, và khi điều kiện đổi thì nó đổi theo (@fig:fre-stands-still).

::: figure fig:fre-stands-still {fig=b2-02-what-stands-still width=1}
Những gì bảng số giữ cố định, và những gì bạn vẫn phải tự mang đến. Hàng trên thuộc về giá trị chuẩn. Hàng dưới thuộc về tế bào.
:::

*pH.* Giả sử một bước nhả ra một ion hydrogen. Bảng không cho thấy ion ấy, nhưng nó có ở đó. Nếu pH tăng 1 thì ion ấy hiếm đi mười lần, và bước ấy dễ hơn 5,71 kJ/mol ở 25 °C. Một trong các bước của Chương 5 thuộc loại này, và trong bảng nó lên 6,30 kJ/mol. @fig:fre-ph-tips cho thấy pH lật nó như thế nào. Với một bước không nhận cũng không nhả ion hydrogen, đường biểu diễn nằm ngang.

::: figure fig:fre-ph-tips {fig=b2-02-ph-tips-it width=1}
Giá trị chuẩn của một bước nhả ra một ion hydrogen, theo pH, ở 25 °C. Ở pH 7, đó là 6,30 kJ/mol của bảng, và trên pH 8,1 thì nó âm. Tính ra; ở đây bỏ qua việc phosphate cũng đổi điện tích theo pH.
:::

*Magnesium và muối.* Ion magnesium có hai điện tích dương, và nó ngồi trên các nhóm phosphate của ATP. Nó giữ ATP chặt hơn giữ ADP, nên nó đỡ cho phía ATP. Những người phụ trách một bảng lớn và miễn phí về các giá trị này, eQuilibrator, cho biết điều đó thay đổi bao nhiêu. Với ATP và nước ở pH 7, họ ghi khoảng −28 kJ/mol khi có lượng magnesium của một tế bào bình thường, và khoảng −31 khi không có chút nào [@equilibratorfaq2026]. Mọi muối khác cũng làm giá trị ấy đổi đi một chút, vì các hạt mang điện cảm thấy những hạt bên cạnh. Bảng số trên bàn bạn có *một* lựa chọn cho tất cả những điều này.

*Nhiệt độ.* Hầu hết các bảng đều cho 25 °C, còn bạn thì ở 37 °C. Với phần lớn các bước, điều này chỉ dời giá trị chuẩn nhiều nhất là vài kilôjun. Nhưng thừa số $RT$ đứng trước logarit thì ta biết chính xác, nên với một tế bào ấm ta luôn dùng $RT$ của 37 °C.

Bây giờ hãy so các cuốn sách. Một cuốn ghi −30,5 kJ/mol cho ATP, một cuốn khác ghi −28, và cuốn thứ ba ghi −36. *Cuốn nào sai?* Có lẽ không cuốn nào. Chúng đã giữ cố định những thứ khác nhau. Chính bảng miễn phí kia cũng từng có −36, ở phiên bản đầu, khi chưa có magnesium [@equilibratorfaq2026]. Một giá trị chuẩn không kèm pH, magnesium và nhiệt độ thì giống như một độ cao thiếu mấy chữ "so với mực nước biển". Trong cả tập này ta lấy −30,5 kJ/mol, để mọi phép tính khớp với nhau.

## Dấu phẩy không giữ những gì {#sec:fre-not-held}

Đây là dòng quan trọng nhất trong @fig:fre-stands-still. Bảng số giữ pH, nước, muối và độ ấm. Nó *không* giữ các nồng độ của tế bào. Nó đặt vào đó 1 mol/L, mà trong tế bào hầu như thứ gì cũng loãng hơn thế hàng trăm hay hàng nghìn lần.

Điều này thay đổi bao nhiêu? Với một bước mà mỗi bên có một chất, 1 mol/L ở cả hai bên hay 1 mmol/L ở cả hai bên đều cho cùng một $Q$, nên chẳng có gì xảy ra. Với một bước biến một phân tử thành *hai* thì khác hẳn. Ở 1 mol/L, thương số bằng 1. Ở 1 mmol/L, nó bằng $10^{-3} \times 10^{-3}/10^{-3} = 10^{-3}$, và chừng ấy đáng giá ba lần 5,94, tức 17,8 kJ/mol. Dung dịch loãng giúp những ai muốn tách ra. Ở Chương 5, một bước có +23,9 kJ/mol trong bảng lại nằm nghỉ gần như đúng chỗ tế bào đang đứng, và đây là lí do.

Vậy có một quy tắc phải giữ khi bạn đưa số vào $Q$. Hãy dùng mol/L, đừng dùng mmol/L. Nếu hai bên có cùng số chất thì cái sai tự triệt tiêu. Nếu không, bạn sai 17,8 kJ/mol, và sẽ chẳng ai nhắc bạn.

::: check chk:fre-prime
@fig:fre-check-prime có bốn tấm thẻ. Mỗi thẻ nêu một điều kiện mà ai đó đã thay đổi.

1. Những thẻ nào làm đổi giá trị chuẩn ở pH 7, như bảng ghi?
2. Những thẻ nào làm đổi giá trị thực trong tế bào?
3. Một bước nhả ra một ion hydrogen và có +3 kJ/mol ở pH 7 và 25 °C. Ở pH 8, nó lớn bao nhiêu?
:::

::: figure fig:fre-check-prime {fig=b2-02-check-the-prime width=1}
Cho @chk:fre-prime. Bốn thay đổi, mỗi thẻ một thay đổi.
:::
