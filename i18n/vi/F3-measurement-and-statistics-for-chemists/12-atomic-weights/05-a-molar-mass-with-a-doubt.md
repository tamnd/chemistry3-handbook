---
title: Một khối lượng mol chưa chắc
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/05-a-molar-mass-with-a-doubt.md
source_hash: 95d091a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn tra một khối lượng mol, gõ nó vào máy tính, và không nghĩ gì thêm. Gần như mọi phép tính trong bộ sách này bắt đầu như thế. Nhưng con số ấy lấy từ bảng, mà trong bảng có những khoảng. Vậy khối lượng mol cũng có phần chưa chắc. Có khi nào điều đó đáng kể không?

Trước hết hãy lấy một phân tử nhỏ và xem phần chưa chắc lớn bao nhiêu.

## Hai nguyên tử oxygen, một điều chưa chắc {#sec:awt-carbon-dioxide}

Carbon dioxide cần một carbon và hai oxygen. Với carbon, bảng ghi [12,0096; 12,0116]. Giả sử bạn không biết gì về khí của mình. Khi ấy @eq:awt-interval cho 12,0106 với độ không đảm bảo 0,00058 (@fig:awt-flat-shape-of-carbon). Với oxygen, [15,99903; 15,99977], nó cho 15,9994 với 0,00021.

::: figure fig:awt-flat-shape-of-carbon {fig=f3-12-flat-shape-of-carbon width=0.85}
Tất cả những gì bạn biết về carbon trong một cái chai không có lí lịch. Dải đậm là một độ không đảm bảo đo chuẩn về mỗi phía của điểm giữa.
:::

Các giá trị cộng lại là 44,0094. Các độ không đảm bảo thì cộng thế nào? Carbon và oxygen của một chất khí có lịch sử riêng rẽ, nên hai số này cộng theo bình phương, như trong @eq:sca-squares-add. Nhưng hai nguyên tử oxygen đến từ cùng một cái chai. Nếu nguyên tử này nghiêng về phía nặng thì nguyên tử kia cũng vậy. Đây là cú đẩy chung của @sec:sca-shared-push, và nó tính gấp đôi.

::: example ex:awt-carbon-dioxide (Carbon dioxide từ một cái chai không rõ nguồn gốc)
Khối lượng mol của carbon dioxide là bao nhiêu, và nó chắc đến đâu?

*Giải.* Oxygen góp $2\times 0{,}00021 = 0{,}00043$, tính trước khi làm tròn. Cùng với carbon thì
$$ u = \sqrt{\qty{0.00058}{}^2 + \qty{0.00043}{}^2} = \qty{0.0007}{}. $$
Vậy khối lượng mol là 44,0094 g/mol với độ không đảm bảo 0,0007 g/mol.

*Cách khác.* Hãy quên các hình dạng đi và cộng các đầu lại. Carbon nhẹ nhất với oxygen nhẹ nhất cho 44,0077, và cặp nặng nhất cho 44,0111 (@fig:awt-carbon-dioxide-interval). Điểm giữa lại là 44,0094, và 0,0007 nằm gọn bên trong. Một báo cáo về độ không đảm bảo lấy đúng ví dụ này và được đúng hai con số ấy [@possolo2015, example E8].

*Lỗi cần tránh.* Coi hai oxygen như hai người lạ thì bạn được $\sqrt{2}\times 0{,}00021$ thay cho gấp đôi. Ở đây điều đó hầu như không thấy được. Với mười hai hydrogen của glucose, nó làm phần của hydrogen nhỏ đi ba lần rưỡi.
:::

::: figure fig:awt-carbon-dioxide-interval {fig=f3-12-carbon-dioxide-interval width=0.85}
Khoảng của một phân tử rộng bằng khoảng của các nguyên tử gộp lại.
:::

Có phải mọi chỗ giữa 44,0077 và 44,0111 đều có khả năng như nhau? Không. Muốn tới đầu mút, carbon và oxygen phải cùng ở đầu mút của mình, và như thế cần hai lần may. Ở giữa thì nhiều cặp cho cùng một tổng. @fig:awt-roof-of-carbon-dioxide cho thấy kết quả: một mái nhà. Trong cả diện tích của nó, 95 phần trăm nằm giữa 44,0080 và 44,0108.

::: figure fig:awt-roof-of-carbon-dioxide {fig=f3-12-roof-of-carbon-dioxide width=0.8}
Hai hình phẳng cộng lại. Phần tô đậm giữ 95 phần trăm [@possolo2015, example E8].
:::

Phần chưa chắc là 16 phần triệu. Như thế là nhiều hay ít? Còn tuỳ nó đứng cạnh những gì.

## Dòng mà không ai nhìn thấy {#sec:awt-molar-mass-line}

Một nhà hoá học cần tìm nồng độ của một dung dịch sodium hydroxide. Chị cân một acid rắn tinh khiết, hoà tan nó, rồi cho dung dịch base chảy vào đến khi chất chỉ thị đổi màu. Acid ấy là potassium hydrogen phthalate, C₈H₅KO₄. Mỗi đơn vị của nó nhận một ion hydroxide.

::: example ex:awt-titration (Bốn điều chưa chắc trong một phép chuẩn độ)
Chị đã cân 408,4 mg acid. Nhãn hứa độ tinh khiết 0,9995. Buret đã cho chảy 20,00 mL. Nồng độ là bao nhiêu, và điều chưa chắc nào lớn nhất?

*Giá trị.* Khối lượng mol là 204,2206 g/mol, nên
$$ c = \frac{\qty{0.9995}{}\times\qty{408.4}{mg}}{\qty{204.2206}{mg/mmol}\times\qty{20.00}{mL}} = \qty{0.09994}{mmol/mL}, $$
tức là 0,09994 mol/L.

*Những điều chưa chắc.* Ở đây mọi thứ đều nhân hoặc chia. Khi ấy một phần trăm chưa chắc ở thừa số nào cũng cho một phần trăm ở kết quả, nên ta so sánh các độ không đảm bảo đã chia cho giá trị. Ba dòng đầu là giả định của chúng tôi, với độ lớn thường gặp trong việc này.

| Đại lượng | Giá trị | Độ không đảm bảo | Chia cho giá trị | Phần đóng góp |
| ------ | ---- | ----- | ----- | ---- |
| buret | 20,00 mL | 0,02 mL | 0,0010 | 67 % |
| độ tinh khiết | 0,9995 | 0,0005 | 0,0005 | 17 % |
| phép cân | 408,4 mg | 0,2 mg | 0,0005 | 16 % |
| khối lượng mol | 204,2206 g/mol | 0,0047 g/mol | 0,00002 | 0,04 % |

Căn bậc hai của tổng các bình phương là 0,0012. Vậy nồng độ là 0,09994 mol/L với độ không đảm bảo 0,00012 mol/L.

*Nhìn lại.* Hãy bỏ dòng cuối đi, và không chữ số nào thay đổi. Trong @fig:awt-molar-mass-in-a-budget bạn phải tìm mới thấy nó.
:::

::: figure fig:awt-molar-mass-in-a-budget {fig=f3-12-molar-mass-in-a-budget width=0.85}
Ai gây ra độ không đảm bảo của nồng độ? Khối lượng mol có một dòng, và dòng ấy mảnh quá nên không thấy được.
:::

Như vậy bạn có thể viết 204 cho xong không? Khi ấy bạn lệch 0,22 trên 204, tức 1,1 phần nghìn. Nó bằng cả phần chưa chắc của buret, và chính bạn gây ra nó, chẳng để làm gì. Ở đây bảng tốt đến năm chữ số. Hãy dùng chúng.

## Khi nào thì đáng kể? {#sec:awt-when-it-matters}

Vậy khối lượng mol là thành viên lặng lẽ của nhóm. Trong những công việc nào thì không? Có hai điều đẩy nó lên phía trước: một nguyên tố có khoảng rộng, hoặc một phép đo tốt hơn thường lệ.

@fig:awt-when-it-matters so mười một chất với hai dụng cụ. Đường của buret là 0,02 mL trên 20 mL ở trên. Đường của cân là một phép cân tốt, 0,1 mg trên 1 g. Chấm ở bên trái một đường thì khuất sau dụng cụ ấy. Chấm ở bên phải thì lộ ra.

::: figure fig:awt-when-it-matters {fig=f3-12-when-it-matters width=0.8}
Phần chưa chắc của mười một khối lượng mol, với một cái chai không có lí lịch. Với một khoảng, chúng tôi lấy hình phẳng của nó. Với một giá trị kèm dấu ±, chúng tôi coi số sau dấu ± là một độ không đảm bảo đo chuẩn, và đó là lựa chọn thận trọng.
:::

Chì và argon lộ ra ngay cả sau buret. Lithium và kẽm lộ ra sau cân. Những chất còn lại bị khuất, trong đó có glucose, nước và muối ăn.

Bạn có thể lật ngược câu hỏi: phải cân bao nhiêu?

::: derivation der:awt-crossover (Từ khối lượng nào thì bảng là phần yếu hơn) {lean="none: một phép chia; nội dung là ý nghĩa của hai độ không đảm bảo"}
Một phép cân có độ không đảm bảo $u_m$, dù khối lượng $m$ là bao nhiêu. Chia cho giá trị thì được $u_m/m$, và nó nhỏ dần khi bạn lấy nhiều hơn. Khối lượng mol có phần cố định $u(M)/M$. Hai số này bằng nhau khi
$$ m = u_m\,\frac{M}{u(M)}. $$ {#eq:awt-crossover}
Dưới khối lượng này, cân là phần yếu hơn. Trên khối lượng này, bảng là phần yếu hơn, và mẫu lớn hơn không giúp gì thêm.
:::

Với $u_m = 0{,}1$ mg và carbon tinh khiết, bạn được 2,1 g. Ít ai cân nhiều carbon như thế mà chính xác đến một phần mười miligam. Với lithium carbonate, Li₂CO₃, con số là 0,22 g, và với lead(II) oxide là 43 mg. Đó là những lượng thường gặp. @fig:awt-when-the-table-takes-over cho thấy ba chỗ cắt nhau. Vậy đây là ba công việc mà nguyên tử khối có thể là dòng lớn nhất:

- đếm số mol trong một phần đã cân của muối lithium hoặc muối chì;
- tìm lượng argon từ khối lượng của nó;
- so sánh các đồng vị, khi chính sự thay đổi của nguyên tử khối là kết quả.

Trong hai việc đầu, bạn không phải bó tay. Hãy hỏi nhà sản xuất về các đồng vị trong lô hàng này, hoặc nhờ người đo. Một dòng hiểu biết về cái chai thắng cả cái bảng, như cái mỏ đã thắng trong @ex:awt-lead-oxide.

::: figure fig:awt-when-the-table-takes-over {fig=f3-12-when-the-table-takes-over width=0.8}
Phần chưa chắc của phép cân giảm theo khối lượng trên cân, còn phần chưa chắc của khối lượng mol đứng yên. Bên trái chấm, đường nằm ngang là đường đứt, vì ở đó cân là phần yếu hơn. Bên phải chấm thì bảng yếu hơn.
:::

## Bạn có cần đến mol không? {#sec:awt-what-cancels}

Có một lối ra rẻ hơn, và người ta dễ bỏ qua nó. Có người hỏi: trong 100 g lead(II) oxide có bao nhiêu gam chì? Chì đứng trong câu trả lời hai lần, ở tử số và ở mẫu số: $M(\ce{Pb})/M(\ce{PbO})$. Nếu chì của bạn nặng hơn bạn nghĩ, cả hai cùng tăng. Còn lại bao nhiêu phần chưa chắc?

::: derivation der:awt-what-cancels (Một điều chưa chắc ở cả tử số và mẫu số) {lean="none: đại số với hai phân số; nội dung là cách đọc thừa số cuối"}
Cho chì có nguyên tử khối $A$, hoặc $B$ lớn hơn một chút, và gọi $A_\mathrm{O}$ là nguyên tử khối của oxygen. Phần khối lượng của chì là $A/(A + A_\mathrm{O})$ trong trường hợp thứ nhất và $B/(B + A_\mathrm{O})$ trong trường hợp thứ hai. Lấy số thứ hai chia cho số thứ nhất rồi bớt đi một, ta được độ thay đổi:
$$ \frac{B\,(A + A_\mathrm{O})}{A\,(B + A_\mathrm{O})} - 1 = \frac{(B - A)\,A_\mathrm{O}}{A\,(B + A_\mathrm{O})} = \frac{B - A}{A}\times\frac{A_\mathrm{O}}{B + A_\mathrm{O}}. $$ {#eq:awt-what-cancels}
Thừa số thứ nhất là độ thay đổi của chì. Thừa số thứ hai là phần khối lượng của *oxygen* trong oxide, và nó nhỏ.
:::

Với hai đầu, 206,14 và 207,94, thừa số thứ nhất là 0,87 phần trăm. Thừa số thứ hai là 0,071. Nhân lại được 0,06 phần trăm, và @fig:awt-what-cancels cho thấy cùng điều ấy từ hai khối lượng.

::: figure fig:awt-what-cancels {fig=f3-12-what-cancels width=0.9}
Lead(II) oxide với thứ chì nhẹ nhất và nặng nhất của khoảng. Khối lượng của một mol thay đổi nhiều hơn hẳn phần chì trong đó.
:::

Vậy số gam chì trong một muối chì hầu như không cảm thấy nguyên tử khối, còn số mol của muối thì cảm thấy gần như trọn vẹn. Nếu không ai cần số mol, hãy cứ dùng gam.

Nhưng hãy nhìn thừa số thứ hai trước khi tin điều này. Nó nhỏ vì chì chiếm gần hết khối lượng của oxide. Trong lithium carbonate, lithium nhẹ là phần nhỏ, còn carbon và oxygen chiếm 81 phần trăm khối lượng. Ở đó thừa số thứ hai là 0,81, và hầu như không có gì triệt tiêu. Khoảng của lithium làm khối lượng mol thay đổi 0,16 phần trăm, còn phần lithium trong đó thay đổi 0,69 phần trăm. Cách nào tốt hơn thì tuỳ xem ai chiếm phần lớn khối lượng.

::: check chk:a-molar-mass-with-a-doubt
1. Glucose có mười hai nguyên tử hydrogen, và một hydrogen có độ không đảm bảo 0,00008. Mười hai nguyên tử cùng góp bao nhiêu?
2. Một người bạn làm lại phép chuẩn độ mười lần và lấy trung bình. Dòng nào của bảng nhỏ đi, và dòng nào giữ nguyên?
3. Bạn có 1 g zinc oxide và một cái cân tốt đến 0,1 mg. Phần nào yếu hơn, cân hay bảng?
4. Boron có khoảng [10,806; 10,821]. Đại lượng nào cảm thấy khoảng này nhiều hơn: khối lượng mol của boric acid, H₃BO₃, hay phần boron trong khối lượng của nó?
:::
