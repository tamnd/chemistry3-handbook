---
title: Một con số cho một vết
source: content/A3-instrumental-analysis/08-paper-and-thin-layers/02-one-number-for-each-spot.md
source_hash: 84066c2f
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần thời gian là một ý hay, nhưng thứ bạn cầm trên tay là một dải giấy ướt. Làm sao lấy được một con số từ đó, và con số ấy đáng tin đến đâu?

## Ba vạch bút chì và một cái thước {#sec:ppr-ruler}

::: figure fig:ppr-ruler {fig=a3-08-measure-a-strip width=1}
Ba quãng đường cần đo: từ vạch xuất phát đến chỗ giữa của mỗi vết, và từ vạch xuất phát đến mép trước.
:::

Bạn cần vạch xuất phát, mép trước và chỗ giữa của vết. Khi ấy $R_\mathrm{f} = d_\mathrm{s}/d_\mathrm{f}$ (@eq:tlc-retention-factor). Vạch xuất phát thì dễ, vì chính bạn kẻ nó. Mép trước là một rìa ướt đang khô dần. Còn chỗ giữa của một vết thì mỗi người thấy một khác.

Cứ cho mỗi độ dài một sai số 1 mm. Hôm nào khéo tay thì bạn làm tốt hơn, và với một vết dài thì bạn sẽ làm kém hơn. Điều đó ảnh hưởng đến kết quả ra sao? Với một thương, các sai số *tương đối* cộng theo bình phương (@sec:sca-squares-add), nên
$$ u(R_\mathrm{f}) = R_\mathrm{f}\,\sqrt{\left(\frac{u}{d_\mathrm{s}}\right)^{2} + \left(\frac{u}{d_\mathrm{f}}\right)^{2}} . $$ {#eq:ppr-rf-error}

::: example ex:ppr-two-spots (Hai vết và sai số của chúng)
*Hai vết đứng ở 24 mm và 48 mm, mép trước ở 60 mm. Mỗi độ dài đúng đến 1 mm. Hai giá trị $R_\mathrm{f}$ là bao nhiêu?*

*Lời giải.* Giá trị thứ nhất là $24/60 = 0{,}400$. Sai số của nó là $0{,}400\sqrt{(1/24)^2 + (1/60)^2} = 0{,}018$. Giá trị thứ hai là 0,800, với sai số $0{,}800\sqrt{(1/48)^2 + (1/60)^2} = 0{,}021$. Vậy ta viết $0{,}400 \pm 0{,}018$ và $0{,}800 \pm 0{,}021$.

*Kiểm tra.* Nếu chỉ tính sai số của vết thì cả hai trường hợp đều ra $1/60 = 0{,}017$. Mép trước thêm vào một ít, và nó thêm nhiều hơn cho vết nào đứng gần nó.
:::

Viết thêm chữ số sau những chữ số ấy là vô nghĩa. Ngay chữ số thập phân thứ hai cũng đã là phỏng đoán.

Dùng dải giấy dài hơn có ích không? Có. Với mép trước ở 120 mm, vẫn cái thước ấy cho sai số nhỏ đi một nửa. Nhưng mép trước càng leo càng chậm, và quãng đường gấp đôi mất thời gian lâu gấp bốn (@exr:ppr-slow-front). Một con số tốt phải trả bằng cả buổi chiều.

## Ba dải giấy thay cho một {#sec:ppr-three-strips}

Cái thước chẳng biết gì về giấy. Vì thế ta làm điều bạn đã học ở Chương 2, và đo ba dải giấy thay cho một.

::: figure fig:ppr-bars {fig=a3-08-rf-with-error width=1}
Hai vết, mỗi vết từ ba dải giấy, một mô hình. Các thanh mảnh là sai số của thước, còn các dải xám cho thấy độ phân tán của ba dải giấy.
:::

Ba giá trị của vết dưới trong @fig:ppr-bars là 0,41; 0,38 và 0,43. Trung bình của chúng là 0,41 và độ lệch chuẩn là 0,025. Cái thước chỉ hứa 0,018. Vậy còn điều gì khác làm vết xê dịch, và nó lớn cỡ bằng sai số của thước. Đó có thể là gì?

::: figure fig:ppr-late {fig=a3-08-front-too-high width=1}
Cùng một dải giấy với hai dấu cho mép trước. Dấu nét đứt được vạch quá muộn.
:::

*Dấu vạch muộn.* Dải giấy đã ra khỏi nước, bạn đi tìm bút chì, và trong lúc ấy rìa ướt vẫn bò lên (@fig:ppr-late).

::: example ex:ppr-front-counts (Mép trước bị đọc quá cao)
*Mép trước ở 60 mm, nhưng dấu lại ở 63 mm. Một giá trị 0,400 sẽ thành ra sao?*

*Lời giải.* Vết thì gần như đã dừng lại, nên bạn tính ra $24/63 = 0{,}381$.

*Kiểm tra.* Mọi giá trị của dải này đều nhỏ đi theo cùng một hệ số, $60/63 = 0{,}952$. Vậy 0,800 thành 0,762. *Tỉ số* của hai vết trước và sau đều là 2. Sai số của mép trước đánh vào mọi vết trên dải cùng một lúc, và bạn thấy được điều đó nếu trên dải nào cũng có một màu đã biết.
:::

::: figure fig:ppr-lid {fig=a3-08-lid-on-lid-off width=1}
Hai dải giấy trong cốc của chúng. Không có nắp thì nước rời khỏi giấy ở dọc đường.
:::

*Cái nắp bị quên.* Trong cái cốc hở ở @fig:ppr-lid, nước bay hơi khỏi dải giấy suốt cả lượt chạy. Nước mới phải leo qua các vết để bù vào. Thế là các vết được mang đi xa thêm, trong khi mép trước hầu như không lợi gì. Chúng tôi đã đưa điều này vào một mô hình nhỏ: mép trước cần 15 phút cho 60 mm, và mỗi phút dải giấy mất 3 phần trăm lượng nước của nó. Trong mô hình ấy, hai giá trị 0,40 và 0,80 trở thành 0,49 và 0,86, và lượt chạy mất 20 phút. Một cái nắp bằng bìa thì chẳng tốn gì.

*Những thứ còn lại.* Giấy không phải chỗ nào cũng như nhau, giọt màu hôm ấy to hơn, căn phòng ấm hơn. Bạn đã gặp một danh sách như thế ở F2, cùng với cách chữa: thứ gì muốn so sánh thì đặt trên *cùng một* dải giấy (@law:tlc-same-day).

## Khi nào thì hai vết khác nhau? {#sec:ppr-different}

Bạn của bạn đo chính những dải giấy ấy và được 0,44, còn bạn được 0,40. Có ai sai không?

::: example ex:ppr-friend (Hai người, hai giá trị)
*Bạn và một người bạn đều đo với độ lệch chuẩn 0,02. Hai giá trị của hai người có thể cách nhau bao xa mà chưa cần lo?*

*Lời giải.* Sai số của một hiệu cộng theo bình phương, nên hiệu có độ lệch chuẩn $\sqrt{2} \times 0{,}02 = 0{,}028$. Trong 95 trên 100 trường hợp, nó nhỏ hơn 1,96 lần con số ấy, tức là 0,055. Hai giá trị 0,40 và 0,44 cách nhau 0,04. Điều đó chẳng nói lên gì.

*Kiểm tra.* Nếu mỗi người có 0,01 thì ranh giới là 0,028, còn nếu có 0,03 thì là 0,083. Bạn đo càng tốt thì càng có quyền tin vào những khác biệt nhỏ.
:::

::: figure fig:ppr-same {fig=a3-08-same-or-not width=1}
Hai người trung thực hay lệch nhau đến mức nào, khi mỗi người có độ lệch chuẩn 0,02. Một khác biệt nằm trong phần xám của ngọn đồi thì không nói lên gì.
:::

Bây giờ hãy hỏi câu thú vị hơn. Hai vết trên một bản mỏng đứng ở hai độ cao khác nhau, cách nhau xa hơn mức @fig:ppr-same cho phép. Vậy chúng là hai chất. Còn hai vết ở cùng một độ cao? Khi ấy bạn *chưa tìm ra khác biệt nào*. Hai người ngồi nghỉ trên ghế lâu như nhau đâu nhất thiết là anh em sinh đôi.

Vậy một phép tách có thể yên tâm nói "hai thứ này khác nhau". Nó không bao giờ tự mình nói được "hai thứ này là một". Muốn nói thế phải có trợ giúp: từ một chất lỏng thứ hai, như bạn sẽ thấy ở Mục 8.4, hoặc từ một máy đo biết hỏi câu khác, như cái máy ở Chương 10.

::: figure fig:ppr-check-same {fig=a3-08-check-same-spot width=1}
Ba cặp giá trị, dùng cho @chk:ppr-same.
:::

::: check chk:ppr-same
1. Với mỗi cặp trong @fig:ppr-check-same, hãy tính ranh giới như ở @ex:ppr-friend. Cặp nào có khác biệt thật?
2. Một vết đứng ở 6 mm và mép trước ở 60 mm. Cho biết $R_\mathrm{f}$ và sai số của nó. Sai số ấy bằng bao nhiêu phần trăm của giá trị?
3. Những vết nào có sai số tương đối lớn nhất, vết thấp hay vết cao?
4. Một người bạn đọc mép trước thấp đi 3 mm trên *mọi* dải giấy. Đo lặp lại có phát hiện được lỗi này không? Cái gì phát hiện được?
:::
