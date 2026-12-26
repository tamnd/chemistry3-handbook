---
title: Leo thang
source: content/O1-organic-chemistry-i/13-alcohols-ethers-and-epoxides/03-up-the-ladder.md
source_hash: f0562dc0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chai rượu vang mở nắp nằm vài tuần trên một cái kệ ấm. Sau đó nó không còn là rượu vang nữa. Vi khuẩn từ không khí đã biến ethanol trong đó thành ethanoic acid, và từ mấy nghìn năm nay người ta gọi thứ thu được là giấm. Những vi khuẩn này cần không khí, và chúng không đốt ethanol đến cùng [@glodo2026]. Chúng leo hai nấc rồi dừng (@fig:oxy-vinegar).

::: figure fig:oxy-vinegar {fig=o1-13-vinegar-from-wine width=1}
Từ rượu vang đến giấm. Nguyên tử carbon có nhóm OH đã leo hai nấc, còn nguyên tử carbon kia vẫn như trước.
:::

Một nấc là gì? Trong mục này bạn tìm ra bằng cách đếm.

## Đếm trên carbon {#sec:oxy-count}

Số oxi hoá giao mỗi cặp chung cho nguyên tử giàu hơn (@def:ele-oxidation-number). Với carbon trong một phân tử hữu cơ, điều này cho một cách làm ngắn. Mỗi liên kết với hydrogen tính là −1, mỗi liên kết với một nguyên tử carbon khác tính là 0, và mỗi liên kết với oxygen tính là +1. Liên kết đôi với oxygen thì tính hai lần.

::: derivation der:oxy-electrons-of-a-step (Mỗi nấc hai electron) {lean="none: một phép đếm theo các quy tắc của số oxi hoá"}
Hãy lấy nguyên tử carbon mang oxygen trong ba phân tử.

- Trong ethanol, $\ce{CH3CH2OH}$, nó có hai liên kết với hydrogen và một với oxygen: $-2 + 1 = -1$.
- Trong ethanal, $\ce{CH3CHO}$, nó có một liên kết với hydrogen và hai với oxygen: $-1 + 2 = +1$.
- Trong ethanoic acid, $\ce{CH3COOH}$, nó không có hydrogen và có ba liên kết với oxygen: $+3$.

Từ phân tử này sang phân tử sau, con số tăng thêm 2. Tăng thêm 2 nghĩa là hai electron đã rời đi. Nấc thứ nhất lấy đi hai nguyên tử hydrogen, tức là hai proton và hai electron:
$$ \ce{CH3CH2OH -> CH3CHO + 2H+ + 2e-} $$ {#eq:oxy-first-step}
Nấc thứ hai nhận vào nước và cho ra cũng những thứ ấy:
$$ \ce{CH3CHO + H2O -> CH3COOH + 2H+ + 2e-} $$ {#eq:oxy-second-step}
**Hãy thử làm nó đổ.** Có phải lúc nào cũng là số 2 không? Một liên kết C−H (−1) được đổi lấy một liên kết C−O (+1), và lần nào con số cũng thay đổi 2. Chỉ khi một liên kết giữa hai nguyên tử *carbon* thay đổi thì mới có thể ra con số khác.
:::

Các electron không trôi đi trong chất lỏng. Phải có ai nhận lấy chúng: đó là chất oxi hoá. Mỗi nấc nó nhận hai electron. @fig:oxy-count cho thấy ba nấc với các con số của chúng.

::: figure fig:oxy-count {fig=o1-13-count-the-electrons width=1}
Nguyên tử carbon trên ba nấc. Mỗi liên kết nhận con số của mình, và tổng đứng bên dưới.
:::

::: example ex:oxy-two-electrons (Một ly rượu vang cần bao nhiêu oxygen?)
*Một ly rượu vang chứa 9,5 g ethanol (46,07 g/mol). Cần bao nhiêu khí oxygen để biến tất cả thành ethanoic acid? Một mol khí chiếm 24 L. Đó là bao nhiêu không khí, nếu một phần năm của không khí (0,21) là oxygen?*

*Lời giải.* Lượng ethanol là $\qty{9.5}{g}/(\qty{46.07}{g/mol}) = \qty{0.206}{mol}$. Hai nấc tốn bốn electron cho mỗi phân tử. Một phân tử $\ce{O2}$ nhận bốn electron và thành hai phân tử nước. Vậy một $\ce{O2}$ trả đủ cho một phân tử ethanol:
$$ \ce{CH3CH2OH + O2 -> CH3COOH + H2O} $$
Cần \qty{0.206}{mol} oxygen, tức $\qty{0.206}{mol} \times \qty{24}{L/mol} = \qty{4.94}{L}$. Lượng ấy có trong $\qty{4.94}{L}/0{,}21 = \qty{23.5}{L}$ không khí.

*Kiểm tra.* Hai vế của phương trình có cùng số nguyên tử: hai C, sáu H và ba O. Và kết quả giải thích cái nút chai. Trong một chai đậy kín không có nhiều không khí đến thế.
:::

## Các hydrogen đi đâu? {#sec:oxy-hydrogens}

Bây giờ hãy nhìn các mũi tên của nấc thứ nhất. Một nguyên tử hydrogen rời khỏi oxygen, và một nguyên tử rời khỏi carbon. Mỗi nguyên tử hoặc để lại cặp electron của mình, hoặc mang nó theo, và bạn phải biết là trường hợp nào.

Mọi chất oxi hoá trong mục này đều làm theo cùng một kế hoạch. Trước hết, nguyên tử hydrogen của OH đi dưới dạng một proton. Sau đó nguyên tử oxygen giữ lấy chất oxi hoá, và trong chất oxi hoá có một nguyên tử nhận được một cặp electron. Bây giờ một base lấy proton của nguyên tử *carbon*. Cặp electron của liên kết C−H không còn hydrogen nữa. Nó dời vào giữa carbon và oxygen và thành liên kết thứ hai của C=O. Còn cặp giữa oxygen và chất oxi hoá thì đi sang chất oxi hoá. @fig:oxy-hydrogens có các mũi tên.

::: figure fig:oxy-hydrogens {fig=o1-13-where-the-hydrogens-go width=1}
Bước mà liên kết đôi hình thành. Cặp electron của C−H dời vào, và cặp giữa oxygen và kim loại đi ra. Cuối cùng nguyên tử kim loại có thêm hai electron.
:::

Vậy một alcohol chỉ leo lên được nếu nguyên tử carbon mang OH *cũng có một nguyên tử hydrogen*. Điều này quyết định mỗi alcohol dừng ở đâu, và @fig:oxy-ladder cho thấy chuyện ấy với ba alcohol.

::: model mod:oxy-ladder (Chiếc thang) {lean="none: một quy tắc tóm lại nhiều phản ứng"}
Mỗi nấc đi lên lấy đi hai electron và thay một liên kết C−H của nguyên tử carbon mang oxygen bằng một liên kết C−O.

- **Alcohol bậc một:** hai nguyên tử hydrogen trên nguyên tử carbon này, vậy có hai nấc: aldehyde, rồi acid.
- **Alcohol bậc hai:** một nguyên tử hydrogen, vậy có một nấc: ketone. Đến đây thì dừng.
- **Alcohol bậc ba:** không có nguyên tử hydrogen và không có nấc nào.

*Chỗ cần cẩn thận:* một chất oxi hoá mạnh, khi nóng, còn có thể làm đứt các liên kết giữa những nguyên tử carbon, và khi ấy chiếc thang có nhiều đầu hơn. Lửa thì đi thẳng đến $\ce{CO2}$.
:::

::: figure fig:oxy-ladder {fig=o1-13-ladder-of-oxidation width=1}
Ba alcohol và chiếc thang của mỗi chất. Những nguyên tử hydrogen có thể đem đổi được đánh dấu.
:::

Aldehyde là một nấc mà nhiều phản ứng không dừng lại. Vì sao? Khi xung quanh có nước, một aldehyde nhận vào một phân tử nước. Khi ấy nguyên tử carbon của nó lại có một nhóm OH *và* một nguyên tử hydrogen, như một alcohol, và nó leo thêm một lần nữa. Vì thế ai muốn có aldehyde thì không cho nước vào. Người ta dùng một chất oxi hoá nhẹ trong một dung môi khô, ví dụ periodinane của Dess và Martin từ năm 1983 [@libretextsalcoholoxidation2026]. Với nước và một chất oxi hoá mạnh thì được acid. Trong @fig:oxy-slider bạn chọn một alcohol và leo lên.

::: figure fig:oxy-slider {fig=o1-13-oxidation-slider width=1 interactive=oxidation-slider}
Leo thang với bốn alcohol. Methanol có ba nguyên tử hydrogen trên nguyên tử carbon của mình, nên có nhiều hơn ethanol một nấc. Bộ đếm cho thấy số electron đã sang chất oxi hoá.
:::

::: misconception mis:oxy-needs-oxygen (Muốn oxi hoá thì phải có oxygen)
*"Không có khí oxygen nào đi vào, vậy đây không phải là sự oxi hoá."* Cái tên này đến từ oxygen, và ý nghĩ này đến từ cái tên. Chúng tôi chưa tìm được nghiên cứu nào đếm nó với các alcohol. Hãy quay lại phép đếm (@sec:oxy-count) và nhìn @eq:oxy-first-step: ethanal *không có nhiều* oxygen hơn ethanol. Nó có ít hơn hai nguyên tử hydrogen. Đó là sự oxi hoá vì con số trên carbon tăng lên, và các electron đi sang một chất khác. Chất ấy có thể là khí oxygen, một kim loại có số oxi hoá cao, hay một phân tử lớn trong gan bạn.
:::

## Một màu sắc bên lề phố {#sec:oxy-breath}

Trong phần lớn thế kỉ trước, chất oxi hoá thường dùng cho alcohol là một muối của chromium với số oxi hoá +6. Nó màu cam. Khi nhận electron, nó xuống +3, và ion này màu xanh lục. Robert Borkenstein làm từ màu ấy một dụng cụ tên là Breathalyzer (bên trái trong @fig:oxy-breath). Người lái xe thổi qua một cái ống, hơi thở đi vào một dung dịch acid của muối màu cam, và một ngọn đèn cùng một máy đo ánh sáng xem màu cam đã mất đi bao nhiêu [@paprocki2022].

::: figure fig:oxy-breath {fig=o1-13-breath-colour width=1}
Kiểm tra hơi thở ngày trước và bây giờ. Dụng cụ cũ đếm electron bằng một màu. Pin nhiên liệu đếm chúng bằng một dòng điện.
:::

Các dụng cụ ngày nay làm việc ấy bằng những cách khác. Một số tìm các liên kết của ethanol bằng ánh sáng hồng ngoại. Những dụng cụ nhỏ mà cảnh sát mang theo thì có một pin nhiên liệu. Ở đó ethanol giao electron của mình cho một sợi dây, và dòng điện cho biết có bao nhiêu. Đó là chiếc thang trong một cái hộp, và chất oxi hoá là oxygen của không khí.

Còn muối màu cam? Nó đã rời khỏi phần lớn các phòng thí nghiệm, vì chromium với số +6 gây ung thư ở những người hít phải bụi hoặc sương của nó khi làm việc [@spinazze2026]. Phản ứng thì tốt. Nhưng một chất oxi hoá tốt cho alcohol cũng lấy electron của các phân tử khác, và một số phân tử ấy ở trong chúng ta.

## Cũng hai nấc ấy trong người bạn {#sec:oxy-liver}

Gan bạn leo đúng chiếc thang ấy. Một enzyme giữ ethanol, lấy proton của nhóm OH, rồi chuyển nguyên tử hydrogen của carbon *cùng với cặp electron* sang một chất mang, một phân tử lớn tên là $\ce{NAD+}$ [@plapp2024]. Một nguyên tử hydrogen có cả cặp là một hydride, $\ce{H-}$: một proton và hai electron. Vậy chất mang nhận đúng hai electron của một nấc (@fig:oxy-liver). Một enzyme thứ hai làm nấc tiếp theo, từ ethanal đến ethanoic acid.

::: figure fig:oxy-liver {fig=o1-13-liver-does-it-too width=1}
Hai nấc trong cơ thể. Mỗi lần, một chất mang nhận hai electron. Nấc giữa là nấc độc.
:::

Enzyme thứ hai quan trọng, vì ethanal là một chất độc. Khoảng 8 % số người trên thế giới, và từ 30 đến 50 % số người ở Đông Á, có một dạng làm việc kém của enzyme này [@zhang2026aldh]. Ở họ, sau khi uống rượu bia, ethanal dồn lại giữa hai nấc. Mặt đỏ lên, và đó là dấu hiệu để uống ít hơn hoặc không uống nữa [@ding2018]. Đây là một trường hợp mà dừng ở giữa thang thì nguy hiểm.

Với hai alcohol khác, tác hại xảy ra ở các nấc phía trên điểm bắt đầu, và cả hai đều có trong nhiều nhà. Methanol có trong một số nhiên liệu cho bếp và trong một số loại nước rửa kính xe. Nước làm mát của ô tô phần lớn là ethane-1,2-diol và nước. Trong cơ thể, cũng enzyme ấy bắt đầu cuộc leo. Methanol kết thúc ở methanoic acid, chất làm hại dây thần kinh của mắt. Một phần diol kết thúc ở ethanedioic acid, và muối của acid này với calcium tạo thành tinh thể trong thận [@pubchem2026].

Chỉ một ngụm nhỏ cũng nguy hiểm. Methanol có thể làm mù mắt, và cả hai chất đều có thể làm chết người. Trong những giờ đầu người ấy có thể thấy khoẻ, vì cuộc leo cần thời gian. Vì thế ai đã uống phải, hoặc có thể đã uống phải, thì gọi số cấp cứu hoặc trung tâm chống độc ngay lập tức và không chờ có dấu hiệu.

::: check chk:oxy-where-it-stops
@fig:oxy-check-stops có bốn alcohol và một chất oxi hoá mạnh trong nước. Mỗi chất dừng ở đâu? Đến lúc ấy mỗi phân tử đã cho đi bao nhiêu electron?
:::

::: figure fig:oxy-check-stops {fig=o1-13-check-where-it-stops width=1}
Bốn alcohol. Hãy đếm các nguyên tử hydrogen trên nguyên tử carbon mang OH.
:::
