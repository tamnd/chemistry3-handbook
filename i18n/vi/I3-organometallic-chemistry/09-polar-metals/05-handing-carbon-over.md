---
title: Trao carbon sang tay khác
source: content/I3-organometallic-chemistry/09-polar-metals/05-handing-carbon-over.md
source_hash: e22ca513
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai kim loại, một nhóm carbon, một chloride. Lúc đầu magnesium có nhóm carbon và kẽm có chloride. Đó là dự đoán thứ ba của bạn: cuối cùng ai được cái gì?

::: figure fig:slk-moves {fig=i3-09-carbon-group-moves width=1}
Một nhóm carbon đi từ magnesium sang kẽm, và một chloride đi theo chiều ngược lại. Ở giữa là hình vẽ cho thấy cả hai có thể đổi chỗ cùng một lúc như thế nào, với hai cây cầu. Dung môi không được vẽ.
:::

## Quy tắc {#sec:slk-rule}

::: definition def:slk-transmetalation (Chuyển kim loại) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một phản ứng **chuyển kim loại**, một nhóm carbon đi từ kim loại này sang kim loại khác. Trong phần lớn các trường hợp, kim loại thứ hai đưa lại một halogen để đổi lấy nó:
$$\mathrm{M{-}R + M'{-}X \longrightarrow M{-}X + M'{-}R}.$$
:::

Cái tên thì dài, sự việc thì ngắn. Nguyên tử carbon đi *cùng với* cặp electron của nó. Vì vậy trong phép đếm không kim loại nào mất hay được một electron, và cả hai giữ nguyên trạng thái oxi hoá (@sec:ctn-assigned). Chúng đổi bạn ghép, như hai đôi trên sàn nhảy.

::: law law:slk-to-the-less-polar (Nhóm carbon đi về kim loại kém phân cực hơn) {lean="none: một quy tắc kinh nghiệm"}
Trong một cuộc trao đổi với một halide, nhóm carbon cuối cùng nằm ở kim loại có độ âm điện *lớn hơn*, còn halogen nằm ở kim loại có độ âm điện nhỏ hơn.
:::

::: example ex:slk-which-way (Magnesium hay kẽm?)
*Câu hỏi.* $\ce{RMgCl + ZnCl2}$ đi theo chiều nào?

*Các con số.* Magnesium có 1,31 và kẽm có 1,65.

*Quy tắc.* Kẽm có con số lớn hơn, nên nhóm carbon đi về kẽm và chloride đi về magnesium: $\ce{RMgCl + ZnCl2 -> RZnCl + MgCl2}$.

*Nhìn lại.* Nếu ngược lại, kẽm có nhóm carbon và magnesium có chloride, thì quy tắc nói: không có gì xảy ra. Quy tắc có một chiều, như một dòng sông.
:::

Mới nghe thì quy tắc này lạ. Nhóm carbon rời bỏ chính kim loại mà với nó, liên kết *phân cực hơn*. Chẳng phải P1 đã nói rằng liên kết phân cực là liên kết mạnh đó sao?

## Hãy nhìn cả hai đôi {#sec:slk-downhill}

P1 có nói thế, và đó chính là lời giải. Mỗi bên có *hai* liên kết, và bạn phải tính cả hai.

::: figure fig:slk-downhill {fig=i3-09-downhill-by-partners width=1}
Bốn liên kết của @ex:slk-which-way, mỗi liên kết với phần được lợi mà công thức thô của Pauling gán cho độ phân cực của nó. Magnesium với chloride và kẽm với carbon cộng lại nằm thấp hơn hai liên kết kia. Các con số là tính ra.
:::

Công thức của Pauling cho biết một liên kết được lợi bao nhiêu nhờ độ phân cực: khoảng 96,5 kJ/mol nhân với bình phương của hiệu (@eq:pul-pauling). Carbon được lợi một chút khi chuyển từ kẽm sang magnesium. Nhưng chlorine, với 3,16, được lợi nhiều hơn, vì hiệu của nó ngay từ đầu đã lớn hơn, và bình phương tăng nhanh hơn ở chỗ nó vốn đã lớn.

Hãy làm một lần bằng chữ. Gọi độ âm điện của kim loại thứ nhất là $a$ và của kim loại thứ hai là $b$. Trên đường từ trái sang phải, phần được lợi là
$$ (3.16-a)^2 + (2.55-b)^2 - (2.55-a)^2 - (3.16-b)^2 = 2\,(3.16-2.55)\,(b-a). $$

Mọi bình phương đã biến mất. Còn lại là tích của hai hiệu: halogen trừ carbon, và kim loại thứ hai trừ kim loại thứ nhất. Đặt $96{,}5$ ở phía trước, ta được
$$ \text{phần được lợi} \approx 118\ \text{kJ/mol} \times (b-a). $$ {#eq:slk-gain}

Với magnesium và kẽm, đó là $118 \times 0{,}34 = 40$ kJ/mol. Với lithium và magnesium là 39, với lithium và kẽm là 79, với kẽm và thiếc là 36. Điều này cho bạn biết *vì sao* quy tắc dùng được: nó là quy tắc về halogen cũng nhiều như về carbon. Halogen lấy kim loại nghèo nhất, và nhóm carbon nhận kim loại còn lại.

Đừng đem công thức này đi quá xa. Nó thô, P1 đã cảnh báo bạn về những lập luận treo trên một phần mười, và nó không biết gì về cầu nối, về dung môi và về những muối tách ra thành chất rắn. Giữa nhôm (1,61) và kẽm (1,65) nó cho 5 kJ/mol, và con số ấy chẳng quyết định được gì.

*Hãy để ý cả hàng.* Một nhóm carbon cũng có thể đi về một kim loại của các chương sau. Nickel và palladium có độ âm điện lớn hơn kẽm, nên dòng sông cũng chảy về phía ấy. Đó là khởi đầu của một phần lớn ngành tổng hợp hiện đại: magnesium, kẽm, thiếc hoặc boron giữ sẵn nhóm carbon, và palladium nhận lấy [@wikipediatransmetalation2026]. Sau đó palladium nối hai nhóm như thế nào là chuyện của Chương 13.

## Đầu yên lặng của cái thang {#sec:slk-quiet}

Hãy đi theo dòng sông đến tận cùng. Ở đó là thiếc, thuỷ ngân và chì.

::: figure fig:slk-quiet {fig=i3-09-lead-tin-mercury width=1}
Các liên kết ít phân cực nhất từ kim loại đến carbon trong chương này: không tự bốc cháy, không phản ứng với nước, và là chất độc đi xuyên qua da [@pubchem2026].
:::

Chúng chẳng bận tâm đến không khí hay nước, và nghe thì đó là một láng giềng tốt. Sự thật ngược lại. Một chất bị nước phá huỷ thì không đi xa được trong cơ thể. Một chất mà nước không đụng đến thì vào nguyên vẹn. Các phân tử này không có điện tích và nhìn từ ngoài thì giống dầu, nên chúng đi xuyên qua da và tích lại trong mỡ và trong hệ thần kinh. Kim loại đi vào cùng với chúng.

Thế giới đã trả giá cho bài học này. Tetraethyl chì (tetraethyllead) có trong xăng suốt hàng chục năm, và chì theo ống xả đi ra không khí của các thành phố (E2 kể chuyện này). Chì có thể làm hại gần như mọi cơ quan, và nó làm hại trẻ em nhiều nhất [@atsdrlead2020]. Methyl thuỷ ngân, do vi khuẩn làm ra từ thuỷ ngân trong nước, đến với con người qua cá [@atsdrmercury2024].

::: remark rem:slk-wetterhahn (Karen Wetterhahn)
Karen Wetterhahn là giáo sư hoá học ở Dartmouth College và là chuyên gia về việc các kim loại như chromium làm hại tế bào ra sao. Bà là người phụ nữ đầu tiên trong hàng giáo sư của khoa mình, và bà đã góp công lập ra một chương trình đưa các bạn nữ trẻ đến với khoa học [@dujswetterhahn2008].

Tháng 8 năm 1996, vài giọt dimethyl thuỷ ngân rơi xuống găng tay của bà. Bà đang làm việc đúng như các quy tắc an toàn thời ấy yêu cầu. Găng tay làm bằng cao su latex. Năm tháng sau, bà bắt đầu mất thăng bằng và khó nói, và các xét nghiệm tìm thấy thuỷ ngân trong máu bà ở mức gấp 80 lần mức được coi là ngộ độc. Các bác sĩ làm gì cũng không ngăn được. Bà mất ngày 8 tháng 6 năm 1997, ở tuổi 48 [@dujswetterhahn2008; @uclagloves1997].

Sau đó người ta mới thử loại găng tay này. Chất ấy đi xuyên qua latex trong chưa đầy 15 giây [@uclagloves1997]. Không ai đeo một chiếc găng như thế có thể nhìn thấy hay cảm thấy điều đó.

Trưởng khoa của bà nói: "Bà ấy không có lỗi. Đó không phải là điều mà bà ấy đáng lẽ phải làm khác đi, với những gì mọi người biết vào lúc ấy" [@dujswetterhahn2008]. Sau cái chết của bà, các quy tắc đã được thay đổi, và quy tắc đầu tiên là đừng dùng đến chất này. Với mỗi chiếc găng, không chỉ ở đây, hãy hỏi: chống được *cái gì*, và trong *bao lâu*?
:::

::: figure fig:slk-warning {fig=i3-09-story-of-a-warning width=1}
Người ta đã tin điều gì, điều gì đã xảy ra, và phép thử cho thấy gì [@dujswetterhahn2008; @uclagloves1997].
:::

Bạn sẽ không gặp chất này. Dù vậy bài học vẫn đáng giữ lấy, vì nó đúng cho mọi chiếc găng và mọi quy tắc: một thứ bảo vệ chỉ tốt bằng phép thử đã làm với *đúng chất này*. Và một cái thang cho lửa không phải là một cái thang cho nguy hiểm.
