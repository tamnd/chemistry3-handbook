---
title: Một đốm quyết định
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/03-one-spot-decides.md
source_hash: fa7ea42e
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu nghi phạm có cùng các nhóm, cùng một kiểu và những độ chuyển dịch gần như nhau. Khác nhau ở đâu? Chỉ ở chỗ ai ngồi *bên cạnh OH*. Vậy ta cần một nhân chứng nhìn thấy nguyên tử carbon mang OH, và nói được proton nào ở gần nó.

## Một câu hỏi có hoặc không {#sec:noe-yes-no}

Bạn đã biết nhân chứng này từ Chương 10. Bản đồ HMBC nối một nguyên tử hydrogen với những nguyên tử carbon cách nó hai và ba liên kết. Mà nguyên tử carbon mang OH thì dễ tìm. Oxygen kéo nó đi xa sang trái. Trong phổ của ta, đó là vạch A ở 153,6 ppm, và không vạch nào khác đến gần nó.

Bây giờ hãy đếm liên kết trong thymol và trong carvacrol, lần nào cũng từ một nguyên tử hydrogen đến nguyên tử carbon này.

::: figure fig:noe-who-sees {fig=a2-11-who-sees-the-oh width=1}
Ba liên kết đến nguyên tử carbon mang OH. Trong thymol, đường đi bắt đầu ở CH của nhóm propan-2-yl. Trong carvacrol, nó bắt đầu ở nhóm $\ce{CH3}$ trên vòng. Ở mỗi chất, nhóm còn lại cách bốn liên kết.
:::

*Thymol.* Nhóm propan-2-yl ngồi cạnh OH. CH của nó thấy nguyên tử carbon A qua ba liên kết: H đến C, C đến vòng, và một liên kết trong vòng. Nhóm $\ce{CH3}$ cách OH một chỗ. Nó cách A bốn liên kết, thừa một.

*Carvacrol.* Ở đây nhóm $\ce{CH3}$ ngồi cạnh OH, và các nguyên tử hydrogen của *nó* cách ba liên kết. Lần này thì CH của nhóm propan-2-yl cách bốn liên kết.

Vậy đây là câu hỏi của ta: *nhóm $\ce{CH3}$ có thấy A không?* Thymol nói không. Carvacrol nói có. Không một phần trăm ppm nào can dự vào đây.

## Dải dưới nhóm methyl {#sec:noe-strip}

::: figure fig:noe-hmbc {fig=a2-11-carvacrol-hmbc width=1}
Một dải của bản đồ HMBC dưới vạch f, nhóm $\ce{CH3}$ trên vòng. Ba đốm cao đứng ở A, C và D. Bên cạnh là các chiều cao. Số đo: bản ghi 1154 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ dải này từ tệp số liệu thô.
:::

Trong @fig:noe-hmbc bạn thấy cột của f. Có ba đốm cao, và đốm đầu tiên đứng ở 153,6. Nhóm $\ce{CH3}$ thấy nguyên tử carbon mang OH.

Bản ghi không có danh sách cho tấm bản đồ này, nên chúng tôi đọc các chiều cao từ tệp số liệu thô, theo đơn vị nhiễu. Đây là các proton ở ngoài vòng. Các chữ cái của những nguyên tử carbon đi từ trái sang phải: A 153,6; B 148,4; C 130,8; D 120,8; E 118,8; F 113,0; G 33,7; H 24,0; I 15,3.

| Proton | Các đốm cao, với chiều cao | Các đốm nhỏ |
| --- | --- | --- |
| d, OH | A 1059, D 1344, F 1222 | |
| e, CH | B 668, E 507, F 524, H 896 | A 9 |
| f, $\ce{CH3}$ | A 7339, C 8120, D 8130 | B 498, F 344 |
| g, 2 $\ce{CH3}$ | B 10146, G 9664, H 10348 | |

::: example ex:noe-spot (Một đốm, rồi một đốm nữa)
*Đốm thứ nhất.* f và A, chiều cao 7339. Nhóm $\ce{CH3}$ cách nguyên tử carbon mang OH hai hoặc ba liên kết. Hai thì có nghĩa là nó ngồi ngay trên nguyên tử carbon ấy, nhưng ở đó đã có OH. Vậy là ba, và nhóm $\ce{CH3}$ ngồi *bên cạnh* OH.

*Gạch bỏ.* Trong sáu nghi phạm, ai có nhóm $\ce{CH3}$ bên cạnh OH? Hãy dùng cột cuối của bảng ở @sec:noe-count-them. Thymol (5) và 7 có nhóm propan-2-yl ở đó. 9 và 10 không có ai. Cả bốn bị loại. Còn trong danh sách: 6, carvacrol, và 8, 2-methyl-4-(propan-2-yl)phenol.

*Chưa xong.* Còn hai, và ở đây lá thơm chẳng nói được gì. 6 và 8 khác nhau ở đâu? Ở cả hai, nhóm $\ce{CH3}$ có OH ở một bên và một CH của vòng ở bên kia. Trong carvacrol, CH này có một nguyên tử hydrogen sát bên. Trong 8, kế tiếp là nhóm propan-2-yl, nên nguyên tử hydrogen của CH ấy là nguyên tử đứng một mình.

*Đốm thứ hai.* Cùng cột ấy có câu trả lời. f thấy ba nguyên tử carbon: A mang OH, D là nơi chính nó ngồi, và C ở 130,8, hẳn là CH ở bên kia. Nguyên tử hydrogen nào ngồi trên C? Danh sách HSQC của bản ghi có một đốm ở 130,8 và 7,03 ppm. Đó là a, và a là một vạch đôi với 7,7 Hz. Nó có một láng giềng sát bên.

*Gạch bỏ.* Trong 8 thì đó phải là c, nguyên tử đứng một mình, có nguyên tử carbon đứng ở 113,0. Đốm không ở đó: nó ở 130,8. Vậy 8 bị loại, và trong mười nghi phạm của ta chỉ còn một người trong danh sách, carvacrol.
:::

::: figure fig:noe-decision {fig=a2-11-decision-tree width=1}
Đường đi qua vụ án. Ba câu hỏi, và mỗi câu trả lời lấy bớt tên khỏi danh sách. Các con số là của @fig:noe-ten-ways.
:::

Cái lọ đã có câu trả lời. Chất trong lọ là carvacrol, trong phạm vi mười nghi phạm của ta. Ta hãy xem câu trả lời này tốt đến đâu.

## Hỏi cả những nhân chứng khác {#sec:noe-second-opinion}

Một thám tử giỏi không dừng lại ở lời thú nhận đầu tiên. Đốm của f và A cao 7339, và nó không đến từ nhiễu. Nhưng một chữ cái có thể sai. Lỡ A không phải là nguyên tử carbon mang OH thì sao? Ta hãy hỏi thêm hai nhân chứng.

*Chính OH.* Proton d của nó có ba đốm: ở A, ở D và ở F. Với carvacrol, đó là điều bạn dự đoán. Từ nguyên tử hydrogen của OH đến A là hai liên kết, và đến hai láng giềng trên vòng là ba. Hai láng giềng ấy là D, nơi nhóm $\ce{CH3}$ ngồi, và F, một CH. Vậy láng giềng của OH là *một nguyên tử carbon mang nhóm $\ce{CH3}$ và một nguyên tử carbon mang hydrogen*. Điều này khớp, và nó không cần đến f, cũng không cần độ chuyển dịch của A. (Vậy làm sao ta biết D mang nhóm $\ce{CH3}$? B mang nhóm propan-2-yl, như e và g cho thấy. Vậy A và D để lại cho OH và nhóm $\ce{CH3}$, và d thấy cả hai.)

(Không phải lúc nào bạn cũng may như thế. Trong phần lớn các ống, proton của OH nhảy từ phân tử này sang phân tử khác, và các đốm của nó biến mất. Chương 9 kể vì sao.)

*Nhóm propan-2-yl.* CH của nó, vạch e, ngồi trên B. Nó thấy B và hai láng giềng của B, là E và F. Cả hai đều là CH. Vậy không ai ngồi bên cạnh nhóm propan-2-yl. Ở A nó có 9, và chừng ấy thì cũng như không có gì.

Cái không có gì này có phải là manh mối không? Hãy cẩn thận. Một đốm vắng mặt là manh mối yếu, như Chương 10 đã cho thấy, vì một tương tác có thể tình cờ nhỏ. Nếu f và A không có đốm, ta đã không gạch bỏ được carvacrol dễ dàng như vậy. Phần mạnh trong câu trả lời của ta là những đốm *có mặt*. Đốm vắng mặt chỉ không làm rối nó mà thôi.

::: remark rem:noe-weak-spots (Những đốm qua bốn liên kết trở lên)
f còn hai đốm nữa, ở B với 498 và ở F với 344. Trong carvacrol, F cách các nguyên tử hydrogen này bốn liên kết, còn B cách đến năm. Trong một vòng phẳng, những đốm như thế vẫn xảy ra. Chúng thấp hơn ba đốm cao từ 15 đến 24 lần. Nếu bạn coi đốm ở B là đốm qua ba liên kết, bạn sẽ đặt nhóm $\ce{CH3}$ bên cạnh nhóm propan-2-yl. Vậy hãy so các chiều cao trong *một* cột. Đừng so chiều cao của hai cột, vì một vạch hẹp của ba nguyên tử hydrogen có đốm cao ở mọi nơi.
:::

::: check chk:noe-other-suspect
Giả sử trong lọ là thymol (số 5 trong @fig:noe-ten-ways).

1. Vạch nào trong các vạch e, f và g sẽ có một đốm với nguyên tử carbon mang OH?
2. Proton của OH sẽ có đốm với những nguyên tử carbon nào?
3. Nhóm $\ce{CH3}$ của thymol thấy ba nguyên tử carbon qua hai và ba liên kết. Bao nhiêu nguyên tử trong số đó mang một nguyên tử hydrogen?
4. Trong ba câu trả lời của mình, bạn chọn câu nào làm manh mối duy nhất để đưa cho quan toà?
:::
