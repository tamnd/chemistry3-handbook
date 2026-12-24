---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/12-databases/solutions.md
source_hash: 156a329d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-record-is-a-claim
1. Bản ghi về nhiệt độ nóng chảy của nước đá. Bản ghi thứ nhất thiếu đơn vị: 100 cái gì? Bản ghi thứ hai thiếu nhiệt độ, mà muối tan trong nước nóng tốt hơn một chút. Bản ghi thứ ba thiếu nguồn.
2. Không. Đó là một tấm biển chỉ đường. Hãy đi tiếp đến cơ sở dữ liệu ấy, rồi từ đó đến bài báo. Nếu con đường kết thúc mà không gặp phép đo nào, hãy nói ra như thế.
3. Với 58-08-2, tổng là $1 \times 8 + 2 \times 0 + 3 \times 8 + 4 \times 5 = 52$, và số 2 khớp. Với 58-80-2, tổng là 60, nên ở cuối phải là 0. Chỉ con số thứ nhất là có thể có. Đó là caffeine.
4. Không chuông nào của mục này reo. Cả hai đều là những con số tốt. Bạn cần một thứ gắn con số với cái lọ của nó, chẳng hạn khối lượng mol hoặc một danh sách thứ hai.
:::

::: answer chk:ask-a-small-server
1. Không. Trên máy tính nào thì 127.0.0.1 cũng chỉ chính máy tính ấy. Nếu bạn ngồi cạnh hỏi ở đó, câu hỏi đi đến máy của chính bạn ấy.
2. Chương trình đợi sau C, số 429. Danh sách của bạn được sửa sau B, số 301, vì bản ghi có địa chỉ mới. A là một trang chứ không phải bản ghi. Với D thì không có bản ghi nào như thế, và có thể địa chỉ bị sai.
3. Nó đúng, vì 0,018015 kg/mol là 18,015 g/mol. Vậy mà `Check` vẫn từ chối, và nói đáng lẽ phải là đơn vị nào. Như thế còn hơn là tính tiếp với một con số nhỏ đi một nghìn lần.
4. Một trang xin lỗi có thể về cùng với số 200, và một bản ghi có con số sai cũng vậy. Ba chữ số nói về đường đi chứ không nói về nội dung.
:::

::: answer chk:good-manners
1. B được vào. Nó có tên, nghỉ một giây, và giữ lại các câu trả lời. Với A, bạn nói: xin chậm lại, và bạn tên gì? Với C: đừng nói mình là trình duyệt. Với D: đã từ chối là từ chối, kể cả khi hỏi từ một địa chỉ khác.
2. Ngày đầu mất $200 \times (0{,}2 + 2) = 440$ s, hơn bảy phút một chút. Ngày thứ hai hầu như không mất thời gian. Cả 200 câu trả lời đã ở nhà, và không câu hỏi nào đi ra ngoài.
3. Không. Dấu sao nghĩa là mọi chương trình, và dấu `/` nghĩa là mọi trang. Bạn có thể viết thư cho những người ở đó.
4. Cái gì nằm trong kho thì được coi là câu trả lời. Chương trình của bạn sẽ không bao giờ hỏi lại, kể cả khi ngày mai đã có bản ghi ấy. Và văn bản của số 404 sẽ chui vào bảng của bạn.
:::

::: answer chk:one-crystal-from-far-away
1. Chúng tôi đã tìm trang quy định, đã đọc xem trang đầu nói gì về việc sử dụng, và đã nghĩ xem mình cần bao nhiêu câu hỏi. Chỉ cần một.
2. Nước đá cho 0,926 g/cm³ và muối cho 2,164 g/cm³, cả hai đều khớp. Thạch anh cho 5,30 g/cm³, mà cái cân nói 2,65. Đúng gấp đôi, vậy hãy nhìn vào $Z$: nó phải là 3 chứ không phải 6.
3. Cánh cửa đầu tiên của `Get` là cái kho. Trang quy định chỉ đọc đến khi có một câu hỏi phải đi ra ngoài.
4. Chẳng hạn nhiệt độ, chỗ của các nguyên tử, tên các tác giả hay năm. Khối lượng riêng không thấy được điều nào trong số đó.
:::

::: answer chk:when-two-disagree
1. Không. 992,2 kg/m³ là 0,9922 g/cm³, vậy hai đơn vị khác nhau. Nhiệt độ cũng khác: nước ở 40 °C có khối lượng riêng nhỏ hơn nước ở 20 °C một chút. Cả hai bản ghi đều đúng.
2. Có thể hai danh sách viết cùng một phản ứng theo hai chiều ngược nhau. Hoặc một trong hai có dấu sai. Hãy nhìn mũi tên của phản ứng trước.
3. Mỗi cơ sở dữ liệu lấy con số ở đâu. Nếu cả ba con đường đều kết thúc ở cùng một phép đo, bạn chỉ có một nguồn.
4. $80 - 75 = 5$ và $90 - 75 = 15$. Hãy viết ra tất cả những khoá ấy, và tìm xem khoá nào thật ra là một thứ mà gõ theo hai cách. Sửa chúng và ghi chú lại, ghép lần nữa, rồi nói trong báo cáo những gì vẫn chưa có bạn cặp.
:::

## Những bước đầu tiên

::: answer exr:dbs-twelve-numbers
Số thứ 3 và số thứ 6 bị gõ sai: 57-05-1 phải là 57-50-1, và 471-43-1 phải là 471-34-1.
:::

::: solution exr:dbs-twelve-numbers
(a) Các tổng của sáu số đầu là 105; 115; 46; 48; 88 và 62.

(b) Số thứ 3, 57-05-1: tổng 46 cần chữ số 6, mà ở đó có 1. Số thứ 6, 471-43-1: tổng 62 cần chữ số 2, mà ở đó có 1. Mười số còn lại đều khớp. Tổng của chúng, kể từ số thứ 7, là 55; 69; 46; 47; 52 và 107.

(c) 57-50-1 là đường, với tổng 51. Và 471-34-1 là đá phấn, với tổng 61.

(d) Tra một nguồn thứ hai. Bạn biết hai chữ số cạnh nhau đã đổi chỗ chỉ vì đề bài nói thế. Riêng cái tổng thì còn cho phép nhiều con số khác.
:::

::: answer exr:dbs-read-status
200 thì đọc, 301 thì dừng và sửa danh sách, 404 thì dừng, 429 thì đợi rồi hỏi lại, 500 thì hôm nay dừng. Với chỗ muối trên giá, số 404 không có nghĩa gì.
:::

::: solution exr:dbs-read-status
(a) Sau 200, nó xem văn bản thuộc loại nào rồi đọc. Sau 301, nó dừng và nêu địa chỉ mới. Sau 404, nó dừng. Sau 429, nó đợi, và hỏi lại nhiều nhất bốn lần. Sau 500, nó dừng cho đến hết hôm nay.

(b) Ở phía bạn: địa chỉ trong danh sách với 301 và 404, và nhịp hỏi với 429. Ở phía bên kia: chỉ có 500. Hình của bạn có thể mang một dấu hỏi ở 404, vì cũng có khi bản ghi bị mất ở bên ấy.

(c) Không có gì xảy ra. Muối vẫn đứng trên giá, và các ion của nó vẫn ở nguyên chỗ. Số 404 là một sự thật về một máy tính chứ không phải về muối. Nó còn không nói rằng chưa ai đo muối bao giờ.

(d) Sau 429, khi khoảng nghỉ đã hết. Sau 500, vào ngày mai. Sau 301 và 404 thì hỏi lại địa chỉ cũ chẳng giúp được gì.
:::

::: answer exr:dbs-read-record
Đơn vị, nguồn, giấy phép và ngày tháng bị thiếu hoặc vô dụng. Số CAS gõ đúng, và điều đó không nói gì về con số 36.0.
:::

::: solution exr:dbs-read-record
(a) Ở đây có giá trị, có vật (muối trong nước), có điều kiện (25 °C) và có một số để tìm lại. Đơn vị thì vô dụng. "Cơ sở dữ liệu cũ của chúng tôi" không phải là nguồn, giấy phép để trống, còn ngày tháng thì thiếu hẳn.

(b) Số gam trong 100 g nước, hoặc số gam trong 100 g dung dịch. Thậm chí nó có thể là số gam trong một lít.

(c) Tổng của 7647-14-5 là 115, và số 5 khớp. Điều đó cho biết số CAS đã gõ đúng. Nó không nói gì về con số 36.0.

(d) Chẳng hạn: "Con số này tính cho 100 g nước hay 100 g dung dịch?" và "Con số 36.0 lấy từ bài báo nào hay cuốn sách nào, và vào năm nào?"
:::

::: answer exr:dbs-records-in-a-day
(a) 34 560 bản ghi mỗi ngày. (b) 15,5 ngày.
:::

::: solution exr:dbs-records-in-a-day
(a) Mỗi bản ghi mất 2,5 s, và một ngày có 86 400 s. $86\,400 / 2{,}5 = 34\,560$ bản ghi.

(b) $535\,110 / 34\,560 = 15{,}5$ ngày, không nghỉ lúc nào.

(c) Dịch vụ trả lời một câu hỏi thay vì nửa triệu câu. Bạn có mọi mục của cùng một ngày, và bạn nói được mình đã dùng phiên bản nào. Dọc đường cũng không mất mục nào. Nhưng chỉ tải cả bộ sưu tập khi bạn cần cả bộ sưu tập.
:::

## Thêm một ý nữa

::: answer exr:dbs-always-found
(b) Khi $(m - n)(b - a)$ là bội của 10. (c) Số 7 và số 2, với con số mới là 7237-18-5. (d) Hai.
:::

::: solution exr:dbs-always-found
(a) Trước khi đổi chỗ, hai chữ số góp $m a + n b$. Sau khi đổi, chúng góp $m b + n a$. Hiệu là $m b + n a - m a - n b = (m - n)(b - a)$. Mọi chữ số khác vẫn góp như trước.

(b) Khi $(m - n)(b - a)$ là bội của 10, vì khi ấy chữ số cuối của tổng không nhúc nhích.

(c) Số 7 ở vị trí 5 và số 2 ở vị trí 3. Khoảng cách là 2 và hiệu là 5, nên tổng thay đổi 10. Con số mới là 7237-18-5. Tổng của nó là $1 \times 8 + 2 \times 1 + 3 \times 7 + 4 \times 3 + 5 \times 2 + 6 \times 7 = 95$. Tổng ấy tận cùng bằng 5 như trước.

(d) Hai. Với hai chữ số cạnh nhau, $m - n$ bằng 1, mà hai chữ số không bao giờ chênh nhau 10. Ở khoảng cách 2 thì chênh nhau 5 là đủ.
:::

::: answer exr:dbs-salt-cell
(a) $\qty{1.966}{g/cm^3}$, thiếu 9 phần trăm. (b) $\qty{179.406}{Å^3}$. (c) Thể tích.
:::

:::: solution exr:dbs-salt-cell
(a) $M$ = 58,44 g/mol. $\rho = 4 \times 58{,}44 / (0{,}602214 \times 197{,}406) = \qty{1.966}{g/cm^3}$. Cái cân nói 2,17 g/cm³. Khoảng lệch là 9 phần trăm, quá lớn cho một tinh thể không có lỗ hổng.

(b) $5{,}640^3 = \qty{179.406}{Å^3}$.

(c) Thể tích. Số 7 và số 9 đã đổi chỗ, và bản ghi viết 197,406. @fig:dbs-answer-density đặt hai con đường đến khối lượng riêng cạnh nhau. Với 179,406 thì khối lượng riêng là 2,164 g/cm³, khớp trong khoảng 0,3 phần trăm. Hiệu 18 là bội của 9, và sau một lần đổi chỗ thì phải như thế.

(d) Bạn vẫn nói được rằng bản ghi không khớp với cái cân. Bạn không nói được con số nào trong đó sai. $Z$ thì khó mà nghi, vì nó là số nguyên, mà 9 phần trăm không phải một bước nguyên nào cả. Giữa thể tích và cái cân, chỉ một nguồn khác mới phân xử được.

::: figure fig:dbs-answer-density {fig=f5-12-answer-density width=0.8}
Dùng cho @exr:dbs-salt-cell. Thể tích trong bản ghi và thể tích tính từ cạnh, kèm khối lượng riêng mà mỗi thể tích cho ra. Chỉ một trong hai khớp với cái cân.
:::
::::

::: answer exr:dbs-two-meanings
A bán muối nở (baking soda), 84,006 g/mol. B bán soda giặt, 105,988 g/mol. Đó là hai thứ khác nhau.
:::

::: solution exr:dbs-two-meanings
(a) 144-55-8 có tổng 48, và 497-19-8 có tổng 88. Cả hai đều khớp. $\ce{NaHCO3}$: $22{,}990 + 1{,}008 + 12{,}011 + 3 \times 15{,}999 = 84{,}006$. $\ce{Na2CO3}$: $2 \times 22{,}990 + 12{,}011 + 3 \times 15{,}999 = 105{,}988$. Cửa hàng A bán muối nở, và cửa hàng B bán soda giặt.

(b) Trên nhãn của soda giặt có con số 84,006 g/mol. Khối lượng nào tính từ đó cũng sai mất một phần năm. Nhưng tệ hơn cả là cái tên. Một trong hai chất dùng để làm bánh, còn chất kia làm hại mắt và da. Một danh sách gộp chúng thành một dòng là nguy hiểm, dù các khối lượng có nói gì đi nữa.

(c) Không làm gì, cho đến khi có người nói cho bạn biết đó là chất nào. Bạn hỏi cửa hàng con số. Bạn không tự chọn chất thường gặp hơn.
:::

::: answer exr:dbs-million-records
(a) Khoảng 200 MB. (b) 4,1 GB. (c) 12,7 ngày. (d) Lí do nằm ở thời gian.
:::

::: solution exr:dbs-million-records
(a) Bản ghi của nước có khoảng 180 kí tự, vậy hãy lấy 200 byte. Một triệu bản ghi là $2 \times 10^8$ byte, tức 200 MB. Điện thoại nào cũng chứa nổi.

(b) $10^6 \times 4096 = 4{,}1 \times 10^9$ byte, tức 4,1 GB. Thế là gấp hai mươi lần, và gần như toàn là chỗ trống.

(c) $10^6 \times 1{,}1$ s = $1{,}1 \times 10^6$ s, tức 12,7 ngày.

(d) Con số cuối. Đĩa thì chứa được, nhưng suốt gần hai tuần bạn sẽ hỏi một người lạ mà không cho họ kịp thở. Hãy hỏi xin cả bộ sưu tập thành một tệp, hoặc nghĩ lại xem bạn cần một trăm bản ghi nào.
:::

::: answer exr:dbs-missing-row
(a) Bốn cặp, và mỗi bên có hai hàng không có bạn cặp. (c) 56-81-5 và 56-81-05. (d) 10 chai chứ không phải 7.
:::

::: solution exr:dbs-missing-row
(a) Các cặp là 7647-14-5 (3; A), 144-55-8 (2; A), 57-50-1 (1; B) và 77-92-9 (1; B). Bên trái còn thừa 56-81-5 và 57-13-6. Bên phải còn thừa 471-34-1 và 56-81-05.

(b) $4 + 2 = 6$ ở cả hai bên. Kết quả khớp với độ dài của hai danh sách.

(c) 56-81-5 và 56-81-05. Số thứ hai sai hình thức, vì phần cuối phải là một chữ số. Phép thử của @alg:dbs-check-digit dừng ngay ở bước 1. Muốn chứng minh, phải có người đi đến ngăn D và đọc nhãn chai.

(d) $3 + 2 + 1 + 1 + 1 + 2 = 10$. Ba chai đã biến mất mà không ai nói lời nào.
:::

::: answer exr:dbs-two-rules
Quy định chặt hơn thì có hiệu lực: đừng hỏi bằng chương trình khi những người ở đó chưa nói đồng ý.
:::

::: solution exr:dbs-two-rules
(a) Nó thấy không có chỗ nào đóng cửa, và nó sẽ bắt đầu hỏi.

(b) Trang chặt hơn. Trang dành cho chương trình chỉ là một cách để nói điều mình muốn, và những người ở đó đã nói điều ấy bằng lời trên trang kia. Chương trình không đọc hiểu những lời ấy, nhưng bạn thì hiểu. Vì vậy phải có người xem trước.

(c) Chẳng hạn: "Kính chào quý vị. Cho một bài làm ở trường, chúng tôi so sánh nhiệt độ sôi của 300 chất. Chúng tôi có thể dùng chương trình để lấy các bản ghi ấy từ bộ sưu tập của quý vị không, cứ năm giây một bản ghi, trong một buổi chiều? Hay quý vị có sẵn một tệp để chúng tôi dùng? Chúng tôi sẽ ghi tên quý vị làm nguồn." Hãy bỏ ra ngoài tuổi, địa chỉ, tên trường của bạn, và mọi điều khác mà họ không cần để trả lời. Nếu bạn chưa phải người lớn, hãy để một người lớn gửi thư.
:::

## Xa hơn một bước

::: answer exr:dbs-two-solubilities
(a) A tính bằng g cho 1 L nước, B tính bằng phần trăm khối lượng của dung dịch, C tính bằng kg cho 1 L nước. (b) Không. Một nhiệt độ khác hay một phép đo khác có thể giải thích được.
:::

::: hint exr:dbs-two-solubilities
Một lít nước nặng khoảng 1000 g. Trong một danh sách, đường được tính ở cả trên lẫn dưới của phép chia.
:::

::: solution exr:dbs-two-solubilities
(a) A là số gam trong một lít nước. C là số kilôgam trong một lít nước, hay số gam trong một mililít: $2120 / 1000 = 2{,}12$. Với B, hãy lấy 2120 g cùng với nước, khoảng 1000 g: $2120 / (2120 + 1000) = 0{,}679$. Vậy B là phần trăm khối lượng của dung dịch, và nếu lấy 997 g cho một lít nước ở 25 °C, bạn được 68,0.

(b) Có thể nó dành cho một nhiệt độ khác, thấp hơn 25 °C một chút. Hoặc một người khác đã đo, mà các phép đo với loại si-rô đặc như thế thường lệch nhau. Hai con số chỉ cách nhau 1,3 phần trăm. Nếu không tìm thấy nhiệt độ lẫn nguồn, bạn không nói thêm được gì.

(c) Chẳng hạn: "Độ tan của sucrose, 57-50-1, trong nước ở 25 °C: 2120 g trong 1 L nước. PubChem, đọc vào tháng 12 năm 2026."
:::

::: answer exr:dbs-own-check-digit
(a) Số 6. Với 10 thì cần một kí tự mới. (b), (c) 11 là số nguyên tố, và lớn hơn mọi vị trí và mọi hiệu. (d) 5 và 2 là các thừa số của 10. (e) Thêm một kí tự.
:::

::: hint exr:dbs-own-check-digit
11 là số nguyên tố. Nếu nó chia hết một tích, nó chia hết một trong hai thừa số.
:::

::: solution exr:dbs-own-check-digit
(a) Tổng vẫn là 105. $105 = 9 \times 11 + 6$, vậy ở cuối là số 6. Các số dư đi từ 0 đến 10, mà không có chữ số nào cho 10. Bạn cần một kí tự thứ mười một, chẳng hạn chữ X.

(b) Một chữ số ở vị trí $m$ sai đi $d$. Tổng thay đổi $m d$. Ở đây $m$ từ 1 đến 6 và $d$ từ 1 đến 9, tăng hay giảm. 11 là số nguyên tố. Nó chỉ chia hết một tích khi chia hết một trong các thừa số, mà ở đây nó không chia hết thừa số nào. Vậy số dư thay đổi.

(c) Một lần đổi chỗ làm tổng thay đổi $(m - n)(b - a)$. Khoảng cách từ 1 đến 5 và hiệu từ 1 đến 9. Số 11 vẫn không chia hết thừa số nào. Điều này đúng ở mọi khoảng cách.

(d) Trên bánh xe mười vạch, vị trí 5 đi những bước $5 \times 2 = 10$; 20; 30 và 40. Lần nào bạn cũng về đúng chỗ xuất phát, và chuông im lặng. Trên bánh xe mười một vạch, bạn dừng ở 10; 9; 8 và 7. Bánh xe thứ nhất quay về vì 5 và 2 là các thừa số của 10. Số 11 không có thừa số nào như thế.

(e) Nó tốn một kí tự không phải chữ số. Vì sao CAS không đi theo cách này thì chúng tôi không biết. Có thể đoán rằng một kí tự cuối thỉnh thoảng là X gây phiền cho các biểu mẫu và những cái máy chỉ quen với chữ số. Sách thì đã trả cái giá này trong nhiều năm: các số sách cũ, có mười kí tự, có thể tận cùng bằng X.
:::

::: answer exr:dbs-alcohols
(a) Giá trị cho sáu nguyên tử carbon. (b) 429,5 K. (c) 430 thành 403. (d) Không tìm ra được từ danh sách này.
:::

::: hint exr:dbs-alcohols
Hai chữ số cạnh nhau đổi chỗ thì con số thay đổi một bội của 9.
:::

::: solution exr:dbs-alcohols
(a) 13,7; 18,8; 20,3; 20,4; −8; 45; 20; 17; 20. Giá trị cho sáu nguyên tử carbon đứng lạc ra ngoài. Nó tạo ra một bước đi xuống, rồi một bước lớn gấp đôi mức bình thường.

(b) $(411 + 448) / 2 = 429{,}5$ K.

(c) Hai chữ số cạnh nhau đã đổi chỗ: 430 thành 403. Hiệu là 27, một bội của 9. Dấu vết khớp, và giá trị ước lượng cũng khớp.

(d) Không tìm ra được từ danh sách này. Điểm đầu tiên chỉ có láng giềng ở một phía. Bạn có thể xem nguồn, xem một nguồn thứ hai, hoặc xem các họ chất khác: chúng có bắt đầu bằng một bước nhỏ hơn không? Dữ liệu đằng sau các giá trị trung bình này có 154 và 138 giá trị đơn lẻ cho hai chất đầu, nên khó mà là một lần trượt tay.

(e) Chẳng hạn: "Sáu nguyên tử carbon: đổi 403 K thành 430 K ngày 24 tháng 12 năm 2026. Lí do: bước không khớp, hai chữ số đã đổi chỗ. Đã kiểm tra trong nguồn." Câu cuối chỉ viết khi bạn đã làm việc ấy.
:::

::: answer exr:dbs-many-programs
(a) 10 s. (b) 6000 câu hỏi. (c) Một phần sáu. (d) Một nghìn câu hỏi cùng một lúc. Thêm một khoảng nhỏ ngẫu nhiên vào mỗi lần nghỉ thì đỡ hơn.
:::

::: hint exr:dbs-many-programs
Hãy so số câu hỏi đến trong một giây với số câu trả lời đi ra trong một giây.
:::

::: solution exr:dbs-many-programs
(a) $1000 / p = 100$ cho $p$ = 10 s.

(b) Với 5 s thì có 200 câu hỏi mỗi giây, và 100 câu ở lại. Sau một phút có 6000 câu đang đợi. Câu cuối cùng phải đợi một phút.

(c) Một nghìn chương trình gửi $1000 / 20 = 50$ câu mỗi giây, còn chương trình kia gửi 10. Thế là 10 trên 60, một phần sáu của toàn bộ công việc, cho một chương trình trong số 1001.

(d) Một nghìn câu hỏi vào cùng một lúc, và 8 s sau lại một nghìn câu nữa. Dịch vụ vừa đứng dậy đã bị xô ngã lần nữa. Nếu mỗi chương trình thêm vào khoảng nghỉ của mình một khoảng nhỏ ngẫu nhiên, các câu hỏi sẽ tản ra.
:::

::: answer exr:dbs-sign
(b) Lệch 221,0 kJ/mol. (c) Dòng thứ ba: đáng lẽ phải là $-110{,}5$ kJ/mol. (d) Là lí do tốt, không phải chứng minh.
:::

::: hint exr:dbs-sign
Ở phần (c), hãy viết $h + k$ cho tổng đúng, rồi đặt $-h$ vào chỗ của $h$.
:::

::: solution exr:dbs-sign
(a) Trước hết là phản ứng thứ ba, rồi phản ứng thứ hai. Carbon thành $\ce{CO}$, và $\ce{CO}$ thành $\ce{CO2}$. Đó chính là phản ứng thứ nhất. Nhiệt cũng phải cộng lại với nhau như thế.

(b) $+110{,}5 - 283{,}0 = -172{,}5$, mà bảng nói −393,5. Lệch 221,0 kJ/mol.

(c) Nếu một bước có nhiệt $h$ mà bảng viết $-h$, tổng đổi từ $h + k$ thành $-h + k$. Khoảng lệch là $2h$. Ở đây $221{,}0 / 2 = 110{,}5$, và đó là giá trị của dòng thứ ba. Với −110,5 thì tổng là $-110{,}5 - 283{,}0 = -393{,}5$. Nó khớp đến chữ số cuối cùng.

(d) Đó là lí do tốt để xem chỗ ấy trước. Còn chứng minh thì không phải, vì câu ấy là một quy tắc rút ra từ kinh nghiệm. Tổng ở phần (c) mạnh hơn. Nó chỉ dùng một điều: năng lượng không mất đi trên đường.
:::

::: answer exr:dbs-letter
Kiểm tra xem hôm nay bản ghi có còn nói thế không, phép cộng của bạn có đúng không, và nguồn thứ hai nói gì. Sau khi họ sửa, hãy xoá câu trả lời cũ trong kho rồi hỏi lại một lần.
:::

::: hint exr:dbs-letter
Trong kho của bạn là một câu trả lời cũ. Hôm nay dịch vụ nói gì?
:::

::: solution exr:dbs-letter
(a) Hôm nay bản ghi có còn nói thế không, hay chỉ câu trả lời cũ trong kho của bạn nói thế. Phép cộng của chính bạn có đúng không. Và một nguồn thứ hai nói gì.

(b) Chẳng hạn: "Kính chào quý vị. Bản ghi về đường, 57-50-1, của quý vị ghi khối lượng mol 324,297 g/mol. Từ công thức C12H22O11, tôi tính được 342,297 g/mol. Tôi nghĩ hai chữ số đã đổi chỗ. Phần còn lại của bản ghi theo tôi là đúng. Cảm ơn quý vị về công việc của mình."

(c) Xoá riêng câu trả lời này, hỏi lại một lần, rồi kiểm tra câu trả lời mới. Kho là một trí nhớ, và ở đây bạn biết nó đang nhớ sai. Nếu khối lượng sai đã đi vào những bảng khác của bạn, hãy sửa cả ở đó và ghi chú lại.
:::
