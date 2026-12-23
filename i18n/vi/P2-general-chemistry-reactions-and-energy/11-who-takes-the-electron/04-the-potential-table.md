---
title: Một cái thang cho mọi cặp
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/04-the-potential-table.md
source_hash: a991e702
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hình dung ba pin làm từ kẽm, đồng và bạc, mỗi kim loại đi với 1 mol/L ion của chính nó. Kẽm với đồng cho 1,10 V. Đồng với bạc cho 0,46 V. Kẽm với bạc cho 1,56 V. Cộng hai số đầu lại, bạn được số thứ ba. Vậy là không cần dựng pin thứ ba bạn cũng biết số của nó.

Đó không phải là tình cờ. Sức điện động cho biết một electron rơi bao xa. Một electron rơi từ kẽm xuống đồng, rồi từ đồng xuống bạc, là đã rơi hết quãng từ kẽm xuống bạc, và nó có dừng lại giữa đường hay không thì cũng thế. Vậy mỗi nửa có độ cao riêng của mình, và một pin cho biết hiệu của hai độ cao, như @fig:ele-ladder-to-voltage vẽ. Hai mươi nửa thì cần hai mươi độ cao, chứ không cần 190 pin.

::: figure fig:ele-ladder-to-voltage {fig=p2-11-ladder-to-voltage width=0.8}
Sức điện động là khoảng cách, và khoảng cách thì cộng được. Phía âm được cố ý đặt ở trên, vì electron rơi về phía dương.
:::

## Số không ở đâu? {#sec:ele-zero}

Độ cao của núi tính từ mặt biển, và đã phải có người chọn mặt biển. Một pin bao giờ cũng cho một hiệu, nên không đồng hồ đo nào cho bạn biết độ cao của riêng một nửa. Các nhà hoá học đã thống nhất chọn một nửa và gọi độ cao của nó là không. Đó là nửa của hydrogen:

$$ \ce{2H+ + 2e- -> H2} $$

Hydrogen là chất khí, và không ai buộc được dây vào một chất khí. Mẹo ở đây là một tấm platinum. Nó đứng một nửa trong acid, một nửa trong hydrogen, như trong @fig:ele-hydrogen-electrode, và chính nó không tham gia. Nó chỉ cho electron một chỗ để đến và đi. Khi có 1 mol/L $\ce{H+}$ và hydrogen ở 1 bar, đó là [điện cực hydrogen chuẩn]{.idx}.

::: figure fig:ele-hydrogen-electrode {fig=p2-11-hydrogen-electrode width=1}
Số không của thang ở bên trái, đồng ở bên phải. Đồng hồ cho biết đồng cách hydrogen bao xa. Hydrogen cháy và nổ khi gặp không khí, nên đây là việc của một phòng thí nghiệm có tủ hút tốt.
:::

::: definition def:ele-standard-potential (Thế điện cực chuẩn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thế điện cực** của một nửa là sức điện động của pin có điện cực hydrogen ở bên trái và nửa này ở bên phải. Khi mỗi ion có 1 mol/L và mỗi khí có 1 bar, đó là thế điện cực chuẩn $E^\circ$.
:::

Đồng có $E^\circ = +0{,}339$ V. Kẽm có $-0{,}762$ V, mang dấu trừ, vì trong pin ấy electron đi từ kẽm sang hydrogen. Nói "1 mol/L" là chúng tôi có nói dối một chút. Ở nồng độ này các ion tác dụng lên nhau, và định nghĩa chính xác có hiệu chỉnh cho điều đó. @lab:ele-bates-bower cho thấy cách làm.

@fig:ele-potential-ladder có hai mươi nửa. Những bậc gần đỉnh sẵn electron để nhường, còn những bậc gần đáy thì kéo rất mạnh. Kim loại sodium nhường dữ dội, và fluorine lấy electron của gần như mọi thứ. Chúng tôi không chép những con số này từ một bảng sức điện động. Chúng tôi tính chúng từ các năng lượng Gibbs của Cục Tiêu chuẩn Quốc gia Mỹ [@wagman1968], và mục sau cho thấy cách tính.

::: figure fig:ele-potential-ladder {fig=p2-11-potential-ladder width=1 interactive=potential-ladder}
Hai mươi nửa, mỗi nửa ở thế điện cực chuẩn của nó tại 25 °C. Vế trái của một bậc nhận electron và thành vế phải. Các đường mảnh dẫn đến tên, vì có nhiều bậc sát nhau. Trên trang web, bạn chọn hai bậc và đọc sức điện động.
:::

## Đọc cái thang {#sec:ele-reading}

Theo @def:ele-cell-voltage, sức điện động của pin là phải trừ trái, vậy

$$ E^\circ = E^\circ_\mathrm{right} - E^\circ_\mathrm{left}. $$ {#eq:ele-right-minus-left}

::: example ex:ele-zinc-copper (Pin nổi tiếng nhất)
Kẽm ở bên trái, đồng ở bên phải:
$$ E^\circ = \qty{0.339}{V} - (\qty{-0.762}{V}) = \qty{1.101}{V}. $$
Kết quả dương, nên electron tự đi từ kẽm sang đồng. Xoay pin lại thì bạn được \qty{-1.101}{V}. Electron vẫn đi từ kẽm sang đồng. Chỉ có cách nhìn của ta thay đổi.
:::

Dấu này trả lời câu hỏi trong tên của chương, và @fig:ele-sign-of-the-sum có đủ ba trường hợp.

::: figure fig:ele-sign-of-the-sum {fig=p2-11-sign-of-the-sum width=1}
Ba cặp, lúc đầu electron ở bên trái. Nó tự rơi xuống bậc thấp hơn. Giữa hai bậc ngang nhau thì không có gì xảy ra. Lên bậc cao hơn thì nó chỉ đi khi có thứ gì đẩy, và Chương 12 làm việc đó.
:::

Bạn dùng được cái thang này mà không cần pin nào. Hãy nghĩ đến một lá kim loại nhúng trong dung dịch có ion của một kim loại khác. Nếu trên thang các ion đứng thấp hơn lá kim loại thì chúng lấy electron của lá và đọng lên nó thành một lớp phủ. Trong mười sáu cốc của @fig:ele-metal-displaces, sáu cốc có lớp phủ. Một chiếc đinh sắt mà thầy giáo nhúng vào copper(II) sulfate thì khi lấy ra có màu nâu.

::: figure fig:ele-metal-displaces {fig=p2-11-metal-displaces width=0.8}
Bốn kim loại, mỗi kim loại trong bốn dung dịch. Lớp phủ mọc lên ở chỗ các ion đứng thấp hơn lá kim loại trên thang. Trong bảng ô này, lớp phủ chỉ có ở một phía của đường chéo. Hình vẽ theo các thế điện cực.
:::

::: pitfall pit:ele-do-not-double (Hai electron không rơi xa gấp đôi)
Trong $\ce{Cu + 2Ag+ -> Cu^2+ + 2Ag}$, nửa của bạc được lấy hai lần. Có phải nhân đôi thế điện cực của nó không? Khi đó sức điện động sẽ là $2 \times 0{,}799 - 0{,}339 = 1{,}259$ V. Đồng hồ lại chỉ $0{,}799 - 0{,}339 = 0{,}460$ V. Thế điện cực là một độ cao. Khi hai người nhảy từ một bức tường cao một mét, bức tường không vì thế mà cao hai mét. Cái tăng gấp đôi là năng lượng, và mục sau sẽ nói đến nó.
:::

## Một phân tử trên hai bậc {#sec:ele-two-rungs}

Hydrogen peroxide có mặt trên thang hai lần. Trong một nửa nó nhận electron, trong nửa kia nó nhường electron:

$$ \ce{H2O2 + 2H+ + 2e- -> 2H2O} \qquad E^\circ = \qty{1.76}{V} $$
$$ \ce{O2 + 2H+ + 2e- -> H2O2} \qquad E^\circ = \qty{0.69}{V} $$

::: example ex:ele-peroxide (Peroxide với peroxide)
Hãy để nửa thứ nhất nhận electron, và cho nửa thứ hai đi ngược lại để nhường electron. Tổng là
$$ \ce{2H2O2 -> 2H2O + O2} \qquad E^\circ = \qty{1.76}{V} - \qty{0.69}{V} = \qty{1.07}{V}. $$
Kết quả dương. Một phân tử peroxide lấy được electron của phân tử bên cạnh, và cuối cùng cả hai thành nước và oxygen.
:::

Vậy mọi lọ oxy già ở mọi hiệu thuốc đều đang trên đường biến thành nước. Thế mà bạn vẫn mua được một lọ và một năm sau còn dùng được. Cái thang cho biết phía nào là phía dưới. Nó không cho biết mọi thứ rơi nhanh đến đâu. Nhanh hay chậm là chuyện của Chương 6, và Chương 7 cho thấy một giọt máu làm gì với chính lọ ấy.

Giờ ta xét được những đồng xu ở đầu chương. Nếu $\ce{H+}$ của giấm lấy electron của kẽm thì khoảng cách là từ $-0{,}76$ V đến 0, và một lớp cho nhiều nhất khoảng 0,76 V. Bảo tàng tìm thấy hơn 0,6 V một chút. Nếu oxygen lấy chúng thì quãng rơi sẽ gần 2 V. Vậy cái thang chỉ về phía $\ce{H+}$, nhưng nó không kết luận được, vì giấm còn xa mới có 1 mol/L $\ce{H+}$, và oxygen thì chậm. @sec:while-it-runs sẽ trở lại chuyện này.

::: check chk:the-potential-table
1. Một pin có magnesium ở bên trái và bạc ở bên phải, cả hai đều ở điều kiện chuẩn. $E^\circ$ bằng bao nhiêu, và kim loại nào mỏng đi?
2. Trong các kim loại kẽm, sắt, đồng và bạc, kim loại nào phải tan được trong acid và giải phóng hydrogen?
3. Người ta sục chlorine vào dung dịch potassium bromide. Theo cái thang thì bromine có sinh ra được không? Hãy viết phương trình và sức điện động.
4. Có người chọn nửa của đồng làm số không mới của thang. Thế điện cực của kẽm thay đổi thế nào, và sức điện động của pin kẽm với bạc thay đổi thế nào?
:::

Electron rơi xa thì đẩy mạnh. Bạn đã gặp một thước đo khác của sức đẩy trong Chương 4, là năng lượng Gibbs, và nó chẳng dính dáng gì đến dây dẫn. Có phải chúng là cùng một thứ viết bằng hai đơn vị không?
