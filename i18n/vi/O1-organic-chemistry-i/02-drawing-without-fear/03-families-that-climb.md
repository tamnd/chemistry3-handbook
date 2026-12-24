---
title: Những họ leo từng bước
source: content/O1-organic-chemistry-i/02-drawing-without-fear/03-families-that-climb.md
source_hash: 2fa515fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên giá trong kho hoá chất có một chai hexane, một chai heptane và một chai octane. Có người lấy chai heptane đi mà không ghi lại nhiệt độ sôi của nó. Nhãn của hai chai kia ghi 69 °C và 126 °C. Bạn sẽ viết gì lên nhãn mới của heptane?

Hẳn là bạn viết một số ở khoảng giữa, và chính giữa là 97 °C. Giá trị đo được là 98 °C [@linstrom2026]. Bạn không dùng lí thuyết nào, không dùng máy tính, mà chỉ lệch một độ. Mục này hỏi vì sao đoán như thế lại trúng, và khi nào thì trượt.

## Vẫn như cũ, thêm một cái nữa {#sec:drw-one-more}

::: definition def:drw-homologous-series (Dãy đồng đẳng) {lean="none: một từ cho một danh sách phân tử"}
**Dãy đồng đẳng** là một họ phân tử có cùng nhóm chức và chỉ khác nhau ở số $\ce{CH2}$ trong mạch.
:::

Methanol, ethanol, propan-1-ol và cứ thế tiếp tục là một họ như vậy. Trên hình vẽ, mỗi lần đường gấp khúc thêm một đỉnh, ngoài ra không có gì thay đổi. @fig:drw-ladder có nhiệt độ sôi của ba họ.

::: figure fig:drw-ladder {fig=o1-02-family-ladder width=1 interactive=family-slider}
Nhiệt độ sôi của alkane, alcohol và acid có mạch không nhánh, ở áp suất của không khí. Phần lớn các giá trị là trung bình của nhiều lần đo trong NIST WebBook [@linstrom2026].
:::

Hãy đọc đồ thị theo hai hướng. Đi *lên* ở cùng một số nguyên tử carbon thì bạn thấy nhóm: với ba carbon, propane sôi ở −42 °C, propan-1-ol ở 97 °C và propanoic acid ở 141 °C. Mạch như nhau, nên các nhóm làm nên khác biệt, và chúng làm bằng liên kết hydrogen. Đi *sang phải* dọc theo một họ thì bạn thấy thân. Mỗi $\ce{CH2}$ nâng đường cong lên một chút.

Bây giờ hãy nhìn khoảng cách giữa các đường cong. Càng sang phải nó càng hẹp. Ở một nguyên tử carbon, alcohol và alkane cách nhau 227 độ, ở mười nguyên tử thì chỉ còn 58. Nhóm vẫn giữ chặt như trước. Nhưng nó phải chia việc với một cái mạch ngày càng dài, và mạch giành lấy phần lớn công việc.

## Vì sao bước sau nhỏ hơn bước trước một chút {#sec:drw-steps}

::: figure fig:drw-step {fig=o1-02-step-of-ch2 width=1}
Hai mạch nằm cạnh nhau chạm vào nhau dọc theo một dải. Thêm một đỉnh thì dải dài thêm. Các thanh cho biết việc ấy nâng nhiệt độ sôi lên bao nhiêu.
:::

Tập P1 đã tìm ra lí do nhiệt độ sôi đi lên (@law:sti-boiling-trend): những đám mây electron cùng nghiêng. Trên hình vẽ, bạn thấy nó thành một dải tiếp xúc như trong @fig:drw-step. Hai mạch nằm cạnh nhau, và mỗi $\ce{CH2}$ nối thêm một đoạn vào dải. Vậy mỗi $\ce{CH2}$ thêm vào gần như cùng một lượng năng lượng.

Nhưng nhiệt độ sôi không leo lên bằng những bước đều nhau. Ở các alkane, tính từ ethane đến undecane, các bước là 47, 42, 36, 33, 30, 27, 25, 23 và 21 độ. Vì sao không đều? Nhiệt độ sôi so sánh hai thứ: năng lượng giữ phân tử trong chất lỏng, và sự tự do mà phân tử được hưởng khi rời đi. Mỗi $\ce{CH2}$ mới thêm một phần vào cả hai. Khi mạch 3 mắt nối thêm một mắt, dải dài thêm một phần ba, và tỉ số giữa hai thứ thay đổi nhiều. Khi mạch 10 mắt nối thêm một mắt, dải dài thêm một phần mười, và tỉ số ấy chỉ thay đổi ít.

Hình dạng của dải cũng quan trọng. Tập P1 đã làm việc này với ba phân tử có chung một công thức (@ex:sti-pentanes), và @fig:drw-pentanes đặt hình vẽ của chúng bên cạnh các con số.

::: figure fig:drw-pentanes {fig=o1-02-three-pentanes-again width=1}
Ba phân tử $\ce{C5H12}$ và nhiệt độ sôi của chúng. Phân tử càng tròn thì dải tiếp xúc với láng giềng càng nhỏ.
:::

Vậy bạn có hai quy tắc cho một hình vẽ. Mạch dài hơn thì nhiệt độ sôi lên, có chỗ chẻ nhánh thì nhiệt độ sôi xuống. Cả hai đều dùng được mà không cần bảng.

## Đoán trước từ hai láng giềng {#sec:drw-two-neighbours}

::: model mod:drw-neighbours (Điểm giữa của hai láng giềng) {lean="none: một quy tắc gần đúng, đã thử với số liệu"}
Trong một họ có mạch không nhánh, nhiệt độ sôi của một thành viên nằm gần điểm giữa của hai thành viên đứng cạnh nó. Viết bằng kí hiệu, với $n$ nguyên tử carbon:

$$
T_n \approx \frac{T_{n-1} + T_{n+1}}{2}
$$
:::

*Gần* là gần đến đâu? Hãy thử quy tắc trước khi tin nó. Pentane phải có $(-0{,}1 + 68{,}8)/2 = 34{,}4$ °C, và nó có 36,1 °C. Propan-1-ol phải có $(78{,}4 + 117{,}5)/2 = 98{,}0$ °C, và nó có 97,2 °C.

Chúng tôi đã làm như thế cho mọi thành viên có hai láng giềng trong ba họ ở @fig:drw-ladder. Với các alkane từ propane trở đi, không chỗ nào lệch quá 3 độ. Với alcohol và acid, chỗ lệch nhiều nhất cũng dưới 3 độ. Với ethane thì lệch 14 độ, và lát nữa ta sẽ trở lại chuyện này.

Với các alkane, gần như lần nào ta cũng đoán *quá thấp*. Bạn nói được vì sao không? Các bước nhỏ dần. Vậy bước đi lên tới một thành viên lớn hơn bước đi tiếp sau nó, và thành viên ấy nằm trên đoạn thẳng nối hai láng giềng.

::: check chk:drw-foretell-one
@fig:drw-foretell có các acid từ một đến sáu nguyên tử carbon, và thiếu butanoic acid. Hãy đoán trước nhiệt độ sôi của nó. Bạn nghĩ giá trị thật cao hơn hay thấp hơn điểm giữa?

::: figure fig:drw-foretell {fig=o1-02-check-foretell-one width=1}
Nhiệt độ sôi của sáu acid, bỏ trống ở chỗ thứ tư.
:::
:::

## Những bước khác: trộn với nước {#sec:drw-mixing}

Nhiệt độ sôi không phải là thứ duy nhất đi từng bước. Ba alcohol đầu tiên trộn với nước theo tỉ lệ nào cũng được. Từ butan-1-ol trở đi thì có giới hạn, và @fig:drw-head-tail cho thấy nó tụt nhanh đến đâu.

::: figure fig:drw-head-tail {fig=o1-02-head-and-tail width=1}
Một OH và một cái đuôi dài dần. Các thanh cho biết bao nhiêu gam tan được vào một lít nước ở 25 °C [@pubchem2026]. Thang đo đi theo luỹ thừa của mười.
:::

Từ 63 g của butan-1-ol, nó tụt xuống còn 0,54 g ở octan-1-ol. Hãy chia mỗi giá trị cho giá trị kế tiếp. Bạn được 2,9; 3,7; 3,5 và 3,1. Vậy mỗi $\ce{CH2}$ chia con số ấy cho khoảng ba. Đây là một kiểu bước khác. Nhiệt độ sôi đi lên bằng cách mỗi lần *cộng thêm* gần như cùng một số. Lượng tan được đi xuống bằng cách mỗi lần *chia cho* gần như cùng một số, và trên thang luỹ thừa của mười thì chia cho cùng một số là lùi cùng một quãng.

Số chia ấy từ đâu ra? OH giữ được nước, còn $\ce{CH2}$ thì không. Quanh mỗi đoạn mạch, các phân tử nước phải tự xếp lại chỗ, và việc ấy có giá. Giá gần như bằng nhau cho mỗi $\ce{CH2}$, và Tập P2 đã cho thấy những bước năng lượng bằng nhau thì cho những lần gấp bằng nhau ở cân bằng.

Khi nhìn vào tờ hướng dẫn, nhà hoá học có một quy tắc gần đúng cho chuyện này: một nhóm giữ nước kéo theo được khoảng ba hay bốn nguyên tử carbon. Nhiều hơn thế thì thân thắng.

## Khi quy tắc hỏng {#sec:drw-breaks}

Quy tắc mà ta quá tin thì còn tệ hơn là không có quy tắc. Vậy ta hãy thử làm hỏng quy tắc này. Ta đoán trước methane từ ethane và propane. Bước giữa hai chất ấy là 46,5 độ, vậy methane phải sôi ở $-88{,}5 - 46{,}5 = -135$ °C. Nó sôi ở −162 °C, thấp hơn 27 độ.

Tệ hơn nữa, ta còn đi xuống dưới cả alcohol đầu tiên được. Alcohol trong họ của ta là một cái mạch có OH ở một đầu và H ở đầu kia. Bỏ hết các nguyên tử carbon đi thì còn lại H−OH, và đó là nước. Từ methanol và ethanol, ta đoán trước $64{,}7 - 13{,}7 = 51$ °C. Nước sôi ở 100 °C.

::: figure fig:drw-breaks {fig=o1-02-when-the-rule-breaks width=1}
Hai cách trượt. Bên trái, những thành viên đầu tiên đứng xa chỗ mà ta đoán, là các vòng tròn rỗng. Bên phải, nhiệt độ nóng chảy của các alkane leo lên theo hình răng cưa.
:::

Lí do nằm trong từ *họ*. Các thành viên giống nhau vì mạch chiếm phần lớn phân tử, còn hai đầu thì nhỏ. Ở methane thì không có mạch. Ở ethanol, cứ hai đỉnh thì có một đỉnh mang OH. Khi gần như chỉ có nhóm mà không có thân, một $\ce{CH2}$ không còn là "thêm một chút của cùng một thứ" nữa. Và nước có hai O−H, cho đi hai liên kết hydrogen. Không alcohol nào có một OH làm được như vậy.

::: law law:drw-first-member (Thành viên đầu tiên đứng riêng) {lean="none: một điều quan sát được ở nhiều họ"}
Trong một họ, một hai thành viên đầu tiên thường nằm xa giá trị mà các thành viên khác cho ta đoán. Đừng bao giờ kéo một họ ngược xuống tới thành viên đầu tiên của nó.
:::

Phía bên phải của @fig:drw-breaks là cách trượt thứ hai. Nhiệt độ *nóng chảy* của các alkane cũng leo lên, nhưng cứ một bước nhỏ rồi lại một bước lớn. Điểm giữa của hexane và octane là −76 °C. Heptane nóng chảy ở −91 °C, thấp hơn 15 độ. Sôi là tháo rời một chất lỏng, mà chất lỏng thì không mấy bận tâm đầu các mạch của nó nằm ra sao. Nóng chảy là tháo rời một *tinh thể*. Trong tinh thể, các mạch nằm thành lớp, và đầu mạch của lớp này phải khớp với lớp kế tiếp. Nếu số nguyên tử carbon là chẵn, hai đầu của đường gấp khúc chỉ về hai phía ngược nhau, còn nếu là lẻ thì chỉ về cùng một phía. Một trong hai kiểu ấy khớp tốt hơn kiểu kia.

Vậy hãy giữ câu này cho mục sau: **sôi hỏi mạch dài bao nhiêu, còn nóng chảy hỏi thêm nó khớp tốt đến đâu.** Một mạch không khớp chút nào thì sẽ ra sao?
