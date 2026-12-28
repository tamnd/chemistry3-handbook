---
title: Đường thẳng Brønsted
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/03-bronsteds-line.md
source_hash: e7055d21
translator: agent:vi-2026-12
reviewed_by: ""
---

Acid mạnh hơn thì nhường proton dễ hơn. Vậy nó cũng phải là chất giúp sức tốt hơn. Nhưng tốt hơn bao nhiêu? Nếu một acid mạnh gấp nghìn lần acid khác, nó có làm việc nhanh gấp nghìn lần không?

Hầu như không bao giờ. Nó làm nhanh gấp ba mươi lần, hoặc gấp trăm lần. Trong mục này bạn học cách đọc từ con số ấy một vị trí trên ngọn đèo, rồi học bốn lí do để nghi ngờ nó.

## Năm acid trên một đường thẳng {#sec:nbr-five-acids}

Hãy lấy phản ứng ở dưới của @fig:nbr-two-mechanisms, nơi proton đi đến carbon trong giai đoạn chậm. Làm phép thử dung dịch đệm với một acid, bạn có một hằng số $k_\mathrm{HA}$. Làm với năm acid, bạn có thể vẽ các hằng số theo độ mạnh của acid.

::: figure fig:nbr-bronsted-line {fig=o3-12-bronsted-line width=1}
Ba hợp chất và năm acid trong nước ở 25 °C. Trục đứng: logarit của hằng số $k_\mathrm{HA}$. Trục ngang: p$K_\mathrm{a}$ của acid, nên acid mạnh nằm bên trái. Các hợp chất là α-methoxystyrene và hai chất họ hàng có một vị khách trên vòng, đối diện với liên kết đôi. Điểm rỗng: $\ce{H3O+}$, chất mà các đường thẳng bỏ ra ngoài. Dữ liệu: Bảng 1 của [@richard2007].
:::

Năm acid của @fig:nbr-bronsted-line, từ phải sang trái, là ethanoic acid và bốn chất họ hàng có một hoặc hai vị khách nghèo electron. Mỗi chất có lời cảnh báo riêng. Chloroethanoic acid độc khi nuốt phải, khi hít vào hoặc khi dính vào da, và nó gây bỏng. Dichloroethanoic acid cũng gây bỏng và độc khi thấm qua da, còn cyanoethanoic acid gây bỏng. Chất thứ năm, methoxyethanoic acid, gây bỏng và có thể làm hại khả năng sinh sản hoặc thai nhi [@pubchem2026]. Ta không cần gì ở chúng ngoài mười con số trong một cái bảng.

::: law law:nbr-bronsted (Hệ thức Brønsted) {lean="none: một quy luật của các phép đo, không phải một định lí"}
Với một phản ứng và một họ acid giống nhau, ở một nhiệt độ, các điểm nằm gần một đường thẳng, gọi là **hệ thức Brønsted**:
$$ \lg k_\mathrm{HA} = -\alpha\,\mathrm{p}K_\mathrm{a} + C. $$ {#eq:nbr-bronsted}
Với các base nhận proton, đường thẳng đi lên theo p$K_\mathrm{a}$ của acid mà chúng trở thành: $\lg k_\mathrm{B} = \beta\,\mathrm{p}K_\mathrm{a} + C'$.
:::

Bạn đã biết loại định luật này. Đó là phương trình Hammett với một cái thước khác (@law:ham-equation). Cả hai so sánh một tốc độ với một *cân bằng*. Ở đây, cân bằng là việc nhường proton cho nước.

Với hợp chất không có khách, độ dốc là $\alpha = 0{,}74 \pm 0{,}03$ từ năm điểm. Với khách methoxy nó là $0{,}67 \pm 0{,}04$, và với khách nitro là $0{,}78 \pm 0{,}03$.

::: example ex:nbr-alpha (Một độ dốc đáng giá bao nhiêu)
*Từ độ mạnh đến tốc độ.* Một acid có p$K_\mathrm{a}$ thấp hơn 3 đơn vị, và $\alpha$ bằng 0,5. Khi đó $\lg k$ tăng $0{,}5 \times 3 = 1{,}5$, và hằng số tốc độ tăng $10^{1{,}5} = 32$ lần. Acid ấy mạnh gấp nghìn lần và giúp tốt gấp 32 lần.

*Một dự đoán.* Một acid chưa ai thử có p$K_\mathrm{a}$ 3,0. Nó sẽ làm gì với α-methoxystyrene không có khách? Đường thẳng có $\alpha = 0{,}739$ và $C = 2{,}488$. Vậy $\lg k_\mathrm{HA} = 2{,}488 - 0{,}739 \times 3{,}0 = 0{,}271$, và $k_\mathrm{HA}$ khoảng 1,9 L/(mol s).

*Dự đoán ấy tốt đến đâu?* Năm điểm nằm cách đường thẳng của chúng trong vòng khoảng 25 phần trăm. Vậy hãy nói "từ 1,4 đến 2,4", và đừng viết 1,87.
:::

## Một vị trí trên đường đi {#sec:nbr-alpha-place}

Vì sao $\alpha$ nằm giữa 0 và 1? Hãy nghĩ đến năng lượng. Lấy một acid mạnh hơn, và *cuối* con đường, nơi proton đã sang bên kia, hạ xuống một lượng nào đó. Điểm đầu vẫn ở chỗ cũ. Ngọn đèo nằm ở đâu đó giữa hai nơi, và nó cảm thấy một phần của sự thay đổi. Nếu ở ngọn đèo proton mới vừa lên đường, ngọn đèo hầu như không cảm thấy gì. Nếu proton gần như đã sang tới nơi, ngọn đèo cảm thấy gần như toàn bộ. Phần ấy là $\alpha$.

::: figure fig:nbr-alpha-place {fig=o3-12-alpha-as-a-place width=1}
Ba ngọn đèo mô hình. Cuối con đường hạ xuống 10 kJ/mol, còn ngọn đèo hạ xuống một phần ba, một nửa và hai phần ba của số ấy. Phía trên mỗi ngọn đồi, bạn thấy proton đứng ở đâu trên đường từ acid A đến nguyên tử carbon.
:::

Vì vậy độ dốc 0,74 được đọc là "ở ngọn đèo, proton đã đi khoảng ba phần tư đường". Trong @fig:nbr-alpha-place bạn thấy điều đó nghĩa là gì, và chỗ nào chỉ là một bức tranh. Các số 1/3, 1/2 và 2/3 là các phần của một *năng lượng*. Nói rằng chúng cũng là các phần của một *khoảng cách* là một niềm tin. Richard và Williams viết điều này rõ ràng: người ta chưa biết hai thứ ấy gắn với nhau thế nào, và người ta giả định rằng chúng tăng nhịp nhàng với nhau.

::: figure fig:nbr-alpha-three {fig=o3-12-alpha-zero-half-one width=1}
Ba đường thẳng mô hình với độ dốc 0; 0,5 và 1. Dưới mỗi đường có ghi tốc độ thay đổi thế nào khi acid mạnh lên một trăm lần.
:::

Hai đầu của @fig:nbr-alpha-three thật lạ. Với $\alpha = 0$, acid nào cũng tốt như acid nào. Với $\alpha = 1$ thì một chuyện khác xảy ra. Acid mạnh nhất có thể tồn tại trong nước là $\ce{H3O+}$. Khi các hằng số tăng nhanh bằng độ mạnh, $\ce{H3O+}$ thắng tất cả những acid khác cộng lại, dù nó có ít đến thế. Khi ấy bốn cái bình của bạn cho một đường nằm ngang. Bạn sẽ tự tìm ra điều này ở @exr:nbr-slope-one. Vậy một xúc tác *tổng quát* có độ dốc gần 1 trông như *đặc trưng*. Phép thử dung dịch đệm không thấy được chỗ khác nhau.

Bây giờ hãy nhìn lại ba độ dốc của dữ liệu. Hợp chất có khách nitro chậm nhất, và nó có độ dốc lớn nhất. Hợp chất có khách methoxy nhanh nhất, với độ dốc nhỏ nhất. Bạn đã gặp quy tắc này ở Chương 6: khi giai đoạn khó hơn, ngọn đèo dời về phía cuối đường (@law:tsx-along-and-across). Ba độ dốc phù hợp với nó. Nhưng hãy nhìn các sai số, $\pm 0{,}03$ và $\pm 0{,}04$. Hai độ dốc ngoài cùng khác nhau hơn hai lần sai số một chút, và như thế thì chưa nhiều cho một câu nói lớn.

## Hai việc cùng lúc {#sec:nbr-map}

Thường thì một proton đến trong khi một liên kết khác đứt. Khi đó một con số là không đủ, và bạn cần tấm bản đồ có hai hướng (@def:tsx-more-o-ferrall-jencks).

::: figure fig:nbr-proton-map {fig=o3-12-proton-on-the-map width=1}
Một tấm bản đồ mô hình. Sang phải, proton đi từ acid đến một nguyên tử oxygen. Lên trên, liên kết giữa nguyên tử oxygen này và carbon đứt ra. Con đường đi từ góc dưới bên trái đến góc trên bên phải. Một acid mạnh hơn kéo cả phía bên phải xuống, và ngọn đèo dời từ điểm đặc sang điểm rỗng.
:::

Trong @fig:nbr-proton-map, ngọn đèo dời theo hai kiểu cùng lúc. *Dọc* con đường, nó lùi về phía điểm đầu, vì cả giai đoạn đã dễ hơn. *Ngang* qua đường, nó trượt xuống về phía góc dưới bên phải, nơi proton đã sang và liên kết còn nguyên. Theo hướng lên trên, hai độ dời cộng lại. Vì vậy với acid mạnh hơn, liên kết ở ngọn đèo đứt ít hơn. Theo hướng của proton, chúng chống lại nhau, và có thể xảy ra chuyện $\alpha$ hầu như không nhúc nhích.

::: figure fig:nbr-move-acid {fig=o3-12-move-the-acid width=1 interactive=move-the-acid}
Tấm bản đồ với ba acid: yếu, vừa và mạnh. Trên màn hình, bạn tự đổi acid và đọc cả hai vị trí ở ngọn đèo. Bản đồ là một mô hình với ngọn đèo tròn trịa, và không có gì trong đó được đo.
:::

## Hãy đếm các proton {#sec:nbr-count}

Trước hết là một chuyện nhỏ, rồi đến ba chuyện lớn. Có những acid có hai proton giống nhau để cho. Một acid như thế bị đụng trúng thường xuyên gấp đôi, và chẳng ai vì vậy mà khen nó giỏi hơn. Mặt khác, base của nó có thể có nhiều chỗ để nhận proton trở lại. Trước khi so sánh, bạn chia cho các số này.

::: figure fig:nbr-count-protons {fig=o3-12-count-the-protons width=1}
Bốn acid với số proton giống nhau, $p$, và số chỗ giống nhau của base, $q$. Hai cột cuối nói vẽ cái gì thay cho $\lg k_\mathrm{HA}$ và thay cho p$K_\mathrm{a}$. R là một đoạn mạch không làm gì cả.
:::

Năm acid của @fig:nbr-bronsted-line đều có một proton để cho và hai nguyên tử oxygen trong base. Phần hiệu chỉnh như nhau cho cả năm. Nó dời đường thẳng và giữ nguyên độ dốc. Đó là một lí do để chọn chúng. $\ce{H3O+}$ có ba proton và chỉ một chỗ. Nó còn mang một điện tích mà các acid kia không có, và trong nước nó có những bạn đồng hành khác. Với p$K_\mathrm{a}$ bằng −1,74, nó nằm thấp hơn ba đường thẳng từ 40 đến 70 lần. Vì vậy đừng ai đưa nó vào phép khớp để cho dãy dài thêm.

## Ba lời cảnh báo {#sec:nbr-alpha-warnings}

*Đường thẳng có thể cong.* Khi một proton đi từ nguyên tử oxygen này sang nguyên tử oxygen khác, bước nhảy thường nhanh, và phần chậm là cuộc gặp gỡ. Không gì nhanh hơn việc gặp nhau (@def:cro-diffusion-limit).

::: figure fig:nbr-bend-at-limit {fig=o3-12-line-that-bends-at-the-limit width=1}
Một đường mô hình chạm đến tốc độ gặp nhau. Với các acid yếu, độ dốc là 0,7. Với các acid mạnh, lần gặp nào cũng thành công, và độ dốc đi về 0. Ở đây độ dốc không cho biết gì về vị trí của proton.
:::

Vậy một độ dốc gần 0 trong @fig:nbr-bend-at-limit không có nghĩa là "ngọn đèo nằm ngay ở điểm đầu". Nó có thể có nghĩa là "chẳng có ngọn đèo nào cho proton cả". Bạn biết câu hỏi này từ Chương 7: khi một đường thẳng bị cong, hãy hỏi xem có phải một *giai đoạn* khác đã trở thành giai đoạn chậm hay không (@law:ham-bends).

*Độ dốc có thể nằm ngoài khoảng.* Có một họ acid carbon mang nhóm nitro mà độ dốc với ion hydroxide là *âm*: trong hai acid như thế, acid mạnh hơn lại mất proton chậm hơn [@kresge1974]. Không có vị trí nào trên một con đường nhỏ hơn 0. Trong những phân tử này, các electron dời đến chỗ mới rất muộn, lâu sau khi proton đã đi. Vì vậy ngọn đèo không cảm thấy điều mà điểm cuối cảm thấy. Cái mà $\alpha$ đo là một phần của năng lượng. Vị trí là cách đọc của ta.

*Họ có thể bị trộn lẫn.* Hãy gộp nhiều loại acid khác nhau, có loại mang điện, có loại không, và bạn được một đám mây điểm. Gặp may thì đám mây có một độ dốc, và độ dốc ấy chẳng có nghĩa gì.

Sau tất cả những điều này, bạn có thể hỏi $\alpha$ còn dùng để làm gì. Nó dùng để dự đoán trong phạm vi một họ. Nó dùng để so sánh, vì một sự thay đổi của $\alpha$ nói được nhiều hơn chính giá trị của nó. Và nó loại bỏ được một điều: độ dốc 0,74 với một đường thẳng rõ ràng loại bỏ ý nghĩ rằng proton chỉ là một vị khách ngồi sẵn ở đó trước giai đoạn chậm và không có gì khác giúp sức. Người anh em sinh đôi ở Mục 2, với một proton đến trước và một base trong giai đoạn chậm, cũng cho một độ dốc giữa 0 và 1.

## Trước khi bạn đi tiếp {#sec:nbr-check-three}

::: figure fig:nbr-check-bronsted {fig=o3-12-check-slope-of-bronsted width=1}
Hai phản ứng mô hình, mỗi phản ứng với sáu acid.
:::

::: check chk:nbr-bronsted
1. Hãy đọc hai độ dốc của @fig:nbr-check-bronsted. Nếu bạn tin cách đọc thông thường, ở phản ứng nào proton đã đi xa hơn khi đến ngọn đèo?
2. Ở một trong hai phản ứng, có một điểm nằm thấp hơn đường thẳng nhiều. Câu hỏi đầu tiên bạn hỏi về acid này là gì?
3. Một acid mới có p$K_\mathrm{a}$ 12. Cả sáu acid đều nằm giữa 2 và 7. Bạn có đưa ra một con số cho nó không?
4. Một người bạn tìm được $\alpha = 0{,}02$ và nói: "Proton chưa bắt đầu dời chỗ." Hãy cho bạn ấy một cách giải thích thứ hai.
:::
