---
title: Electron chuyển đi
source: content/M1-polymer-chemistry/07-joining-by-chains/05-the-electron-moves-on.md
source_hash: 7615c283
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch đang lớn còn làm được một việc nữa. Nó có thể giật một nguyên tử hydrogen, hoặc một nguyên tử khác được giữ lỏng lẻo, của một phân tử trên đường đi. Khi ấy mạch chết. Nhưng electron thì không. Bây giờ nó ở trên phân tử kia, và nếu phân tử ấy đủ hoạt động thì một mạch mới bắt đầu từ đó.

## Một thiol cho đi một nguyên tử hydrogen {#sec:rdc-thiol}

::: figure fig:rdc-moves-on {fig=m1-07-electron-moves-on width=1}
Sự chuyển mạch. Mạch đang lớn lấy nguyên tử hydrogen của một thiol R$-$S$-$H và chết. Bây giờ nguyên tử lưu huỳnh có electron, và nó bắt đầu mạch tiếp theo.
:::

::: definition def:rdc-transfer (Sự chuyển mạch) {lean="none: một định nghĩa"}
Trong một **sự chuyển mạch**, một mạch đang lớn lấy một nguyên tử của một phân tử khác rồi dừng lại, và gốc tự do còn lại ở đó bắt đầu một mạch mới. Một mạch kết thúc và một mạch bắt đầu, nên số mạch đang sống vẫn như cũ.
:::

Hãy xem điều này làm gì với hai con số của chúng ta. Mực của các mạch đang sống vẫn như trước, nên *tốc độ* vẫn như trước. Nhưng trong cùng một thời gian có nhiều lần kết thúc hơn, nên các mạch *ngắn* hơn. Trong mọi mục cho đến giờ, nhiều mạch hơn có nghĩa là nhanh hơn. Ở đây hai điều ấy tách khỏi nhau.

Vậy sự chuyển mạch là một dụng cụ. Có nồi phản ứng cho ra mạch dài quá, dài đến nỗi không ai ép được khối chất vào khuôn. Người ta cho vào nồi ấy một nhúm thiol. Trong thập niên 1940, các nhà máy cao su của Hoa Kỳ làm điều này trên quy mô lớn, và những người làm cao su đến nay vẫn gọi nó là "chất điều chỉnh" (modifier) [@wikipediachaintransfer2026]. (Nhiều thiol nhỏ là chất độc, và tất cả đều rất hôi.)

## Một đường thẳng của Mayo {#sec:rdc-mayo}

Ngắn hơn bao nhiêu? Đừng hỏi độ dài. Hãy hỏi số mạch cho mỗi đơn vị, $1/X_\mathrm{n}$. Các mạch thì cộng được với nhau, các độ dài thì không.

::: law law:rdc-mayo (Phương trình Mayo) {lean="none: một phép đếm các mạch và tỉ số của hai tốc độ"}
Nếu một chất T nhận electron với hằng số $k_\mathrm{tr}$ thì
$$ \frac{1}{X_\mathrm{n}} = \frac{1}{X_{\mathrm{n},0}} + C\,\frac{[\mathrm{T}]}{[\mathrm{M}]}, \qquad C = \frac{k_\mathrm{tr}}{k_\mathrm{p}} . $$ {#eq:rdc-mayo}
Ở đây $X_{\mathrm{n},0}$ là độ dài trung bình khi không có T.
:::

*Vì sao như vậy.* Mỗi đơn vị nối vào ứng với một số mạch chết nào đó. Khi không có T, các mạch ấy đến từ những cái chết từng đôi, và số mạch cho mỗi đơn vị là $1/X_{\mathrm{n},0}$. Khi có T thì thêm những mạch khác, mỗi lần chuyển một mạch. Các lần chuyển diễn ra với $k_\mathrm{tr}[\mathrm{T}][\mathrm{M}\bullet]$, còn các đơn vị với $k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$. Tỉ số của chúng là số hạng cuối. Các mạch đang sống triệt tiêu.

::: figure fig:rdc-mayo-line {fig=m1-07-transfer-cuts-the-length width=1}
Đường thẳng Mayo cho ba giá trị của $C$. Độ cao ở 0 là mạch khi không có T, và độ dốc là $C$. Vẽ từ định luật với các con số do chúng tôi đặt ra, vì chúng tôi chưa mở bài báo nào có số đo.
:::

::: example ex:rdc-mayo (Ngắn bằng một nửa)
Một cái bình cho những mạch có 500 đơn vị. Chất T có $C = 2$. Cần bao nhiêu T cho mỗi mol monomer để mạch ngắn còn một nửa?

$1/250 - 1/500 = 0{,}002$. Vậy $[\mathrm{T}]/[\mathrm{M}] = 0{,}002/2 = 0{,}001$.

*Nhìn lại.* Một phân tử T cho một nghìn monomer là đủ. Các con số do chúng tôi đặt ra, nhưng độ lớn thì tiêu biểu cho cả ý này: một nhúm nhỏ cắt đôi một mạch, vì nó đua với một cái chết trong 500 đơn vị chứ không đua với các đơn vị.
:::

Dung môi cũng có thể làm như vậy, chỉ yếu hơn, và chính monomer cũng thế. Vì lẽ đó các mạch không thể dài quá một giới hạn nào đó, ngay cả khi gần như không có chất khơi mào.

## Cắn vào lưng mình {#sec:rdc-bite}

::: figure fig:rdc-bite {fig=m1-07-branch-by-a-bite width=1}
Đầu của một mạch polyethylene uốn vòng lại và lấy một nguyên tử hydrogen trên chính lưng mình, ở nguyên tử carbon thứ năm nếu tính đầu mạch là thứ nhất. Mạch lớn tiếp từ đó, và đầu cũ ở lại thành một nhánh ngắn có bốn nguyên tử carbon.
:::

Trong chất dẻo của các túi mỏng, đầu đang lớn đôi khi cắn vào lưng của chính mình (@fig:rdc-bite). Electron chuyển vài nguyên tử carbon xuống dọc theo mạch, và sự lớn lên tiếp tục từ đó. Cái từng là đầu mạch bây giờ là một nhánh nhỏ. Nếu đầu ấy lấy nguyên tử hydrogen của một mạch *khác* thì một nhánh dài mọc ra. Đầu thập niên 1950, các nhà hoá học ở DuPont nhận ra rằng nhánh ngắn và nhánh dài đến từ hai kiểu chuyển mạch này [@wikipediachaintransfer2026].

Các nhánh không cho các mạch nằm sát cạnh nhau. Vì thế loại polyethylene này nhẹ hơn và mềm hơn loại không có nhánh, và nó có con số riêng trong hình tam giác trên cái túi, số 4 (Chương 1). Một thói quen nhỏ của một electron, và bạn cảm thấy nó giữa các ngón tay.

## Electron đi ngủ {#sec:rdc-sleep}

Nếu gốc mới *không* đủ hoạt động thì sao? Khi ấy không có mạch mới nào bắt đầu, và với sự lớn lên thì electron này coi như mất. Một chất làm điều đó là một chất ức chế (@def:whl-inhibitor).

Chất phổ biến nhất ở ngay trong không khí. Oxygen có hai electron đơn lẻ (@fig:rad-oxygen-singles), và nó bắt ngay một mạch đang lớn. Gốc mới có electron ở trên một nguyên tử oxygen, và nó chỉ cộng vào monomer tiếp theo một cách chậm chạp [@wikipediaradicalpolymerization2026]. Những chất ức chế khác được nhà sản xuất cho vào monomer, để nó không tự bắt đầu trên đường vận chuyển.

::: figure fig:rdc-pause {fig=m1-07-inhibitor-waits width=1}
Độ chuyển hoá theo thời gian trong ba bình: không thêm gì, một chất ức chế tốt, và một chất làm chậm, là chất chỉ bắt một phần các gốc tự do. Tính với các con số do chúng tôi đặt ra.
:::

Với một chất ức chế tốt, lúc đầu *không có gì* xảy ra. Mỗi gốc tự do vừa ra đời đã bị bắt. Khi chất ức chế đã hết, phản ứng bắt đầu như thể chưa từng có chuyện gì. Càng nhiều chất ức chế thì khoảng lặng càng dài, và nó cho bạn biết có bao nhiêu gốc đã ra đời trong lúc ấy (@eq:whl-wait).

Có một lời cảnh báo đi cùng bức hình này. Khoảng lặng trông như bình yên. Nếu có người sốt ruột mà làm ấm bình lên hoặc cho thêm chất khơi mào thì khi khoảng lặng hết, tất cả ập đến cùng một lúc. Đó là thêm một lí do để những phản ứng như thế thuộc về những người đã tính trước cho nhiệt.

::: figure fig:rdc-slower-or-shorter {fig=m1-07-slower-or-shorter width=1}
Bốn chất, và điều chúng làm với tốc độ và với độ dài.
:::

Vậy với mỗi chất cho thêm có hai câu hỏi. *Nó có làm thay đổi số mạch đang sống không?* Nếu có, nó thay đổi tốc độ. *Nó có làm các mạch kết thúc không?* Nếu có, nó thay đổi độ dài. @fig:rdc-slower-or-shorter xếp bốn chất theo hai câu hỏi ấy.

::: check chk:rdc-slower-or-shorter (Chậm hơn, hay ngắn hơn?)
::: figure fig:rdc-check-slower {fig=m1-07-check-slower-or-shorter width=1}
Độ chuyển hoá theo thời gian ở bên trái, đường cong của các độ dài ở bên phải. Đường xám là bình không thêm gì. Các đường cong do chúng tôi đặt ra.
:::

1. Trong bình P, đường cong thứ nhất trùng với đường xám, còn các độ dài đã dời sang trái. Người ta đã thêm gì?
2. Trong bình Q, đường cong thứ nhất bắt đầu muộn rồi chạy với độ dốc cũ. Người ta đã thêm gì?
3. Trong một bình thứ ba, phản ứng nhanh gấp đôi và mạch dài bằng một nửa. Không có chất mới nào được thêm vào. Cái gì đã được thay đổi?
:::
