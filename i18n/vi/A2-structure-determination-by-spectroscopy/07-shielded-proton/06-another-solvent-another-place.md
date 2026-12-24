---
title: Dung môi khác, chỗ khác
source: content/A2-structure-determination-by-spectroscopy/07-shielded-proton/06-another-solvent-another-place.md
source_hash: 2def97f8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một phân tử, hai căn phòng {#sec:shi-other-room}

Bây giờ hãy trở lại hai tờ phổ ở đầu chương. Cả hai ống đều chứa vanillin, vậy mà cả năm tín hiệu đứng ở những chỗ khác nhau. Trong ống thứ nhất, dung môi là dimethyl sulfoxide, DMSO. Trong ống thứ hai là nước nặng có dung dịch đệm giữ pH ở 7,4. Đây là hai danh sách đặt cạnh nhau [@bmrb2026]. OH không có trong danh sách. Trong DMSO, đường cong có nó ở 10,26, còn trong nước nặng thì nó không có tín hiệu nào:

| Hydrogen | trong DMSO | trong nước, pH 7,4 | Dời đi |
| --- | --- | --- | --- |
| CHO | 9,77 | 9,46 | −0,31 |
| vòng, giữa CHO và $\ce{OCH3}$ | 7,39 | 7,30 | −0,09 |
| vòng, phía bên kia của CHO | 7,42 | 7,41 | −0,01 |
| vòng, cạnh OH | 6,96 | 6,81 | −0,15 |
| $\ce{OCH3}$ | 3,84 | 3,83 | −0,01 |

::: figure fig:shi-vanillin-moves {fig=a2-07-vanillin-moves width=1}
Từng hydrogen của vanillin trong hai dung môi, nối với nhau bằng một đường. Hai đường hầu như không nghiêng, và hai đường nghiêng nhiều. Độ chuyển dịch của các bản ghi 597 (trong DMSO, do Francisca Jofre, Mark Anderson và John Markley làm) và 343 (trong nước, do Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson và John Markley làm) của BMRB, 500 MHz.
:::

Phân tử vẫn là một, vậy sao nó trả lời khác đi? Vì sự chắn thuộc về một phân tử *ở chỗ của nó*. Quanh nó có những phân tử khác, và chúng chạm vào đám mây của nó. DMSO níu lấy hydrogen của OH. Nước cũng làm vậy, và nước còn níu cả các nguyên tử oxygen. Những điện tích ở gần kéo đám mây hoặc đẩy nó. So với một liên kết hoá học thì mọi điều đó đều nhỏ, và chúng làm tín hiệu dời đi một phần mười hay vài phần mười ppm.

Trong một dung môi có vòng thì có thể nhiều hơn. Trong $\ce{CDCl3}$, $\ce{CH3}$ của ethanenitrile đứng ở 2,10 ppm, còn trong benzene có deuterium thì ở 0,58 [@fulmer2010]. Bạn biết vì sao: các phân tử dung môi có dòng vòng, và có vẻ như phân tử nhỏ này hay áp vào mặt phẳng của chúng. Ở đó, vòng chắn cho nó.

::: law law:shi-name-the-solvent (Độ chuyển dịch nào cũng có một căn phòng) {lean="none: một quy tắc ghi chép tốt"}
Một độ chuyển dịch thuộc về một phân tử trong một dung môi. Chỉ so hai bản ghi khi cả hai đều ghi tên dung môi, và chỉ tin một chỗ khác nhau nhỏ hơn khoảng 0,1 ppm khi dung môi là một.
:::

## Acid đã cho đi một proton {#sec:shi-acid}

Vì sao CHO và hydrogen cạnh OH dời đi nhiều nhất? Còn một lí do thứ hai, và đó là hoá học. OH của vanillin ngồi trên một vòng, như OH của phenol, và nó là một acid yếu. $\mathrm{p}K_\mathrm{a}$ của nó là 7,78 [@wikipediavanillin2026]. Dung dịch đệm giữ pH ở 7,4. Bao nhiêu phần vanillin đã mất proton của OH?

::: example ex:shi-vanillin (Hai loại vanillin trong một ống)
Tỉ số giữa ion và phân tử nguyên vẹn là $10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}} = 10^{7{,}4 - 7{,}78} = 0{,}42$ (@eq:buf-ratio). Vậy trong 1,42 phần có 0,42 phần là ion, tức là 29 phần trăm.

$\ce{O^-}$ của ion đẩy electron vào vòng nhiều hơn OH. Nhiều electron hơn nghĩa là chắn nhiều hơn, nên vòng và nhóm ở phía bên kia đi sang phải. Cả ba bước dời không gần 0 trong bảng đều đi sang phải.

Nhưng vì sao có một tín hiệu CHO mà không phải hai, một của phân tử và một của ion? Lí do giống như ở annulene nóng. Trong thời gian đo, proton đi qua đi lại nhiều lần giữa các phân tử và nước, và máy thấy giá trị trung bình. Nếu ion có chỗ riêng ở $\delta_\text{ion}$ thì tín hiệu đứng ở $0{,}71\,\delta_\text{phân tử} + 0{,}29\,\delta_\text{ion}$.

*Cẩn thận.* Chúng tôi không nói được trong 0,31 ppm có bao nhiêu là do dung môi và bao nhiêu là do ion. Muốn biết thì phải có người đo trong nước ở pH 4, khi gần như mọi phân tử vanillin còn giữ proton. Không bản ghi nào của bộ sưu tập làm điều đó.
:::

Vậy cùng một thứ bột cho một tờ phổ khác trong một ống khác, và cả trong cùng thứ nước nhưng ở pH khác. Thế thì độ chuyển dịch là một manh mối tồi chăng? Không. Nó là một manh mối có nhãn. Trên nhãn ghi "trong dung môi này, ở pH này", và mất nhãn thì manh mối mất giá trị.

Ở đây có một chuyện trinh thám nhỏ. Bản ghi 343 có *hai* danh sách độ chuyển dịch cho vanillin trong nước. Trong một danh sách, cả năm tín hiệu đứng xa hơn về bên phải đúng 0,120 ppm so với danh sách kia. Không dung môi nào dời mọi tín hiệu đi cùng một đoạn. Một cây thước thì có. Vì thế chúng tôi xem đường cong đã đo: chất chuẩn đứng ở 0,00, và các tín hiệu đứng ở chỗ mà danh sách thứ nhất ghi. Trong danh sách thứ hai, có vẻ ai đó đã quên đặt số 0. Nếu có lúc bạn thấy *mọi thứ* dời đi cùng một con số, hãy xem số 0 trước rồi mới xem đến hoá học.

## Những vạch chẳng của ai {#sec:shi-solvent-lines}

Hãy nhìn tờ phổ của 1,4-dimethylbenzene đúng như máy đưa ra. Phân tử có hai loại hydrogen. Hãy đếm tín hiệu.

::: figure fig:shi-solvent-lines {fig=a2-07-solvent-lines width=1}
Năm tín hiệu cho một phân tử có hai loại hydrogen. Những tín hiệu có dấu thuộc về các phân tử khác. Số đo: bản ghi 834 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm, 500 MHz, trong $\ce{CDCl3}$ [@bmrb2026]; chúng tôi lấy trung bình trên từng 0,002 ppm và cắt ngọn các tín hiệu cao.
:::

Có năm. Hai tín hiệu là của phân tử. Tín hiệu ở 0,00 là chất chuẩn, do người ta cho vào. Và hai tín hiệu đi theo dung môi. Deuterium trong $\ce{CDCl3}$ không trả lời ở tần số của proton, và người ta dùng những dung môi như vậy chính vì điều đó. Nhưng trong một nghìn phân tử vẫn còn hai phân tử, hoặc ít hơn, là $\ce{CHCl3}$ [@wikipediadeuteratedchloroform2026], và chúng cho tín hiệu ở 7,24. Tín hiệu cuối cùng, ở 1,55, là nước từ không khí. Gần như ống nào cũng có nó.

Người ta đã đo cẩn thận những vị khách không mời này, vì phòng thí nghiệm nào cũng gặp chúng [@fulmer2010]:

| Dung môi | Tín hiệu còn sót của chính nó | Nước trong đó |
| --- | --- | --- |
| $\ce{CDCl3}$ | 7,26 | 1,56 |
| benzene có deuterium | 7,16 | 0,40 |
| propanone (acetone) có deuterium | 2,05 | 2,84 |
| DMSO có deuterium | 2,50 | 3,33 |
| $\ce{D2O}$ | 4,79 | cùng tín hiệu ấy |

Hãy đọc cột cuối. Cũng là nước, mà nó đứng ở 0,40 trong benzene và ở 4,79 trong nước. Trong chương này, bước dời lớn nhất do dung môi gây ra thuộc về phân tử nhỏ nhất. Hydrogen của nước níu lấy một nguyên tử oxygen ở gần mỗi khi có thể, và việc ấy làm đám mây của chúng mỏng đi. Trong benzene không có nguyên tử oxygen nào để níu, và mỗi phân tử nước đứng một mình.

Bảng này là số liệu, không phải là lí do để mua một dung môi. Chloroform độc khi hít phải, và nó bị nghi là gây ung thư. Dạng có deuterium mang những cảnh báo như vậy [@pubchem2026]. Benzene gây ung thư máu [@ncibenzene2024]. Trong phòng thí nghiệm, những người đã được huấn luyện làm việc với các chất lỏng này trong tủ hút.

::: check chk:shi-uninvited
1. Một chất được đo trong DMSO có deuterium. Tờ phổ có tín hiệu ở 7,1; 3,33; 2,50 và 2,3 ppm. Bạn đem hai tín hiệu nào so với bảng trước tiên?
2. Có người đo cùng chất ấy trong $\ce{CDCl3}$ và thấy tín hiệu ở 7,1 và 2,3, cùng một tín hiệu nữa ở 1,56. Tín hiệu ở 3,33 đã biến mất. Bạn kết luận gì?
3. Một tín hiệu của chất bạn đo đứng đúng ở 7,26 trong $\ce{CDCl3}$. Bạn làm được gì mà không cần máy mới?
:::
