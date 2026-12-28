---
title: Bốn phẩy bốn
source: content/P7-electrochemistry/14-the-absolute-question/03-four-point-four.md
source_hash: 6cbfddf2
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguồn cẩn thận, hai con số, và một khoảng cách 0,17 V. Đó là 16 kJ/mol, và một chữ số sai không giải thích nổi. Phải chăng chúng trả lời hai câu hỏi khác nhau?

## Có da hay không có da? {#sec:abs-skin-in-or-out}

Hãy nhìn xem hai nguồn đến được với proton bằng cách nào. Qua cánh cửa thuỷ ngân, dung dịch là một chất lỏng thật có mặt thật. Electron chờ ở bên ngoài mặt ấy. Vậy đường vào hay đường ra đều đi qua lớp da, và bậc của lớp da nằm trong con số.

Một nhóm gồm một ion và vài phân tử nước thì không có một mặt như thế. Thứ bạn nhận được, sau khi giả định, là lực kéo của nhiều nước quanh ion, còn lớp da bị bỏ ra ngoài. Các tác giả của năm 2025 nói thế này: lấy phần của bề mặt ra khỏi con số thứ nhất, và bạn được loại con số thứ hai [@jinnouchi2025].

Nếu cả hai con số đều đúng thì hiệu của chúng *chính là* lớp da:
$$ \alpha - \Delta_\mathrm{hyd}G(\ce{H+}) = -\qty{1088.4}{} + \qty{1104.5}{} = \qty{+16.1}{kJ/mol}, \quad\text{hay}\quad \qty{+0.17}{eV}. $$ {#eq:abs-skin-of-water}
Proton trả 0,17 eV để đi qua lớp da. Vậy bên trong nước nằm cao hơn khoảng trống ngay bên ngoài 0,17 V. Hãy cho con số này sai số của nó ngay: 8 kJ/mol là 0,08 V, nên nó là $0{,}17 \pm 0{,}08$ V. Chúng tôi đã dùng đúng giá trị này trong @fig:abs-inside-outside-skin.

Đừng tin chắc vào nó quá. Cách cắt lớp da ra khỏi phần còn lại đã là "một đề tài tranh luận trong nhiều năm" [@jinnouchi2025]. Các giá trị đo được mà người ta đã công bố nằm giữa 4,28 và 4,80 V, còn các kết quả tính cũ hơn nằm giữa 4,18 và 4,56 V [@jinnouchi2025].

::: figure fig:abs-why-they-differ {fig=p7-14-why-they-differ width=1}
Ba nguồn, và những gì nằm bên trong mỗi nguồn. Trước khi so sánh hai con số tuyệt đối, hãy điền một bảng như thế.
:::

Bạn nên lấy con số nào? Tuỳ bạn dùng nó làm gì. Khi một electron rời nước để ra khoảng trống không, hoặc sang một chất rắn mà bạn biết các mức của nó so với khoảng trống không, nó phải đi qua lớp da. Khi đó hãy lấy 4,44 V. Khi bạn so sánh các ion nằm sâu trong hai chất lỏng, hãy lấy giá trị không có da, và nói rõ như vậy.

Từ đây trở đi chúng ta dùng 4,44 V.

## Hai thang, một thang lộn ngược {#sec:abs-two-scales}

Bây giờ con số ấy mới có ích. Nó nối hai thế giới đã lớn lên riêng rẽ. Các nhà hoá học có những bảng tính bằng vôn so với hydrogen. Các nhà vật lí nghiên cứu chất rắn có những mức tính bằng electronvolt nằm dưới khoảng trống không.

::: derivation der:abs-level-of-a-couple (Mức của một cặp) {lean="none: hai lần dùng một định nghĩa"}
*Bắt đầu.* Một cặp có thế $E$ so với điện cực hydrogen chuẩn. Theo @eq:sit-meter, các electron của nó khi đó nằm thấp hơn các electron của điện cực hydrogen một khoảng $eE$.

*Điện cực hydrogen.* Theo @def:abs-absolute-potential, các electron của nó nằm thấp hơn một electron đứng yên ở bên ngoài một khoảng $eE_\mathrm{abs}$.

*Cộng lại.* Hãy đặt năng lượng của một electron đứng yên ở bên ngoài bằng không. Khi đó các electron của cặp có năng lượng
$$ \varepsilon = -e\left(E + E_\mathrm{abs}\right). $$ {#eq:abs-level}

*Đọc dấu.* Một cặp có thế cao thì có mức thấp. Fluorine kéo electron xuống, còn natri mời electron đi từ trên cao.
:::

::: example ex:abs-levels (Bảy cặp trên thang mới)
Cộng 4,44 vào mỗi thế, rồi đặt một dấu trừ ở phía trước. Với các thế lấy từ [@wagman1968; @wagman1969]:

| Cặp | $E^\circ$, V | mức, eV |
| --- | --- | --- |
| $\ce{Na+}$, Na | −2,71 | −1,73 |
| $\ce{Zn^2+}$, Zn | −0,76 | −3,68 |
| $\ce{H+}$, $\ce{H2}$ | 0 | −4,44 |
| $\ce{Cu^2+}$, Cu | +0,34 | −4,78 |
| $\ce{Ag+}$, Ag | +0,80 | −5,24 |
| $\ce{O2}$, $\ce{H2O}$ | +1,23 | −5,67 |
| $\ce{F2}$, $\ce{F-}$ | +2,89 | −7,33 |

*Thử lại.* Kẽm và đồng cách nhau 1,10 eV, ở cả hai cột.
:::

::: figure fig:abs-two-scales {fig=p7-14-two-scales width=1}
Vẫn những cặp ấy trên hai thang. Bên trái, số vôn so với hydrogen, với các số lớn nằm ở dưới. Bên phải, năng lượng của electron nằm dưới khoảng trống không. Hai cây thước có cùng vạch chia, và chỉ khác nhau ở mốc 0. Tính với 4,44 V từ [@wagman1968; @wagman1969].
:::

Hãy so bạc với bạc. *Cặp* bạc có mức −5,24 eV. *Kim loại* bạc có công thoát nằm giữa 4,26 và 4,74 eV. Có mâu thuẫn không? Không. Cặp ấy là bạc cùng với các ion của nó ở 1 mol/L trong nước, và các ion này cũng góp tay vào. Một mẩu kim loại trong khoảng trống không thì không có ion nào ở gần.

Điều gì xảy ra khi kim loại đi vào dung dịch của nó? Electron và ion đi qua cho đến khi kim loại có mức của cặp. Muốn vậy, điện thế của cả khối kim loại dịch đi, nhờ vài electron cho mỗi trăm nguyên tử trên mặt của nó (@sec:sit-few-electrons). Vậy *ở trong* một dung dịch, kim loại không còn mức của riêng nó nữa. Cặp chất đặt ra mức ấy.

::: figure fig:abs-metal-and-couple-level {fig=p7-14-metal-and-couple-level width=1}
Một kim loại và một cặp chất. Bên trái: khi còn rời nhau, mỗi bên có mức riêng. Bên phải: sau khi chạm nhau. Một ít electron đã đi xuống phía cặp chất, kim loại thành dương, và mọi mức của nó cùng dịch chuyển cho đến khi hai bên bằng nhau. Một cặp do chúng tôi đặt ra.
:::

## Một chất rắn bên cạnh một cặp {#sec:abs-a-solid-beside}

Trong kim loại, các mức được lấp đầy đến một cái mép, và ngay trên mép ấy là các mức trống. Trong một [chất bán dẫn]{.idx} như silicon thì có một khe giữa các mức đầy và các mức trống. Đỉnh của các mức đầy và đáy của các mức trống là hai mép của khe. Tập P19 sẽ nói cho bạn vì sao. Ở đây ta lấy hai con số từ một bảng: trong silicon, các mức trống bắt đầu ở 4,05 eV dưới khoảng trống không [@wikipediaworkfunction2026], và khe rộng 1,12 eV [@wikipediasilicon2026].

Ánh sáng nâng một electron qua khe. Khi đó chất rắn có một electron ở trên cao để cho đi, và một lỗ trống ở dưới thấp để nhận một electron. Silicon dưới nắng có tách được nước không? Bây giờ bạn đọc được một câu trả lời đầu tiên trên cây thước.

::: figure fig:abs-slide-the-solid {fig=p7-14-slide-the-solid width=1}
Silicon bên cạnh hai cặp của nước, trong axit 1 mol/L. Bên trái: với các mức mà silicon có trong khoảng trống không. Electron của nó đi xuống $\ce{H+}$ được, còn các lỗ trống của nó nằm cao hơn mức của nước. Ở giữa và bên phải: vẫn chất rắn ấy khi mặt của nó có thêm một bậc 0,6 V, theo cả hai chiều. Tính từ [@wikipediaworkfunction2026; @wikipediasilicon2026; @wagman1968].
:::

::: example ex:abs-silicon-and-water (Silicon dưới nắng)
*Electron.* Nó chờ ở −4,05 eV. Cặp $\ce{H+}$, $\ce{H2}$ có −4,44 eV. Mức này thấp hơn 0,39 eV, nên electron đi đến đó được. Silicon tạo ra được hydrogen, nếu không có gì khác cản đường.

*Lỗ trống.* Nó nằm ở $-4{,}05 - 1{,}12 = \qty{-5.17}{eV}$. Các electron của nước, với oxygen ở 1 bar, nằm ở −5,67 eV. Để lấp lỗ trống, một trong số chúng phải *leo lên* 0,50 eV. Việc ấy không tự xảy ra.

*Câu trả lời.* Một mình silicon không tách được nước. Khe 1,12 eV của nó còn nhỏ hơn cả khoảng cách 1,23 eV giữa hai cặp. Không sự dịch chuyển nào chữa được điều đó.
:::

Bây giờ đến phần trung thực. Chúng tôi đã đặt các mức mà silicon có trong khoảng trống không bên cạnh một cặp ở trong nước. Nhưng silicon trong nước có một cái mặt khác. Các phân tử nước quay về phía nó, còn $\ce{H+}$ và $\ce{OH-}$ thì đậu xuống trên nó. Những thứ ấy thêm vào một bậc, và bậc này dời cả hai mép cùng một lúc. Trong @fig:abs-slide-the-solid bạn thấy 0,6 V sẽ làm gì. Đi xuống, nó biến câu "có" cho hydrogen thành "không", và câu "không" cho oxygen thành "có". Nó không bao giờ cho cả hai. Bậc ấy lớn bao nhiêu thì chỉ một phép đo ở trong nước mới nói được. Vậy một cây thước với 4,44 V cho bạn biết những chất rắn nào đáng đem thử. Nó không thay thế phép thử. Và một mức vừa khớp chỉ nói rằng một điều *có thể* xảy ra, chứ không bao giờ nói nhanh bao nhiêu (Chương 7).

## Một electron trong nước, không có nguyên tử nào {#sec:abs-electron-in-water}

Có một cặp chạm thẳng vào câu hỏi của chúng ta: một electron ngồi trong nước mà chẳng có nguyên tử nào. Bạn đã gặp nó, vị khách màu xanh lam của Tập I1 (@sec:alm-in-water). Trong nước nó sống chưa đến một phần nghìn giây. Thế của nó là −2,88 V [@wikipediasolvatedelectron2026]. Vậy mức của nó là
$$ -(-\qty{2.88}{} + \qty{4.44}{}) = \qty{-1.56}{eV}. $$
Mức ấy không sâu. Electron trong nước nằm cao hơn các electron của natri một chút.

Rồi hãy lấy ánh sáng mà kéo nó ra. Người ta đã làm việc đó với một tia nước mảnh trong một buồng trống không. Cái giá không phải 1,56 mà là $3{,}7 \pm 0{,}1$ eV [@luckhaus2017]. Hơn gấp đôi! Ai sai?

::: figure fig:abs-electron-in-water {fig=p7-14-electron-in-water width=1}
Hai đường ra khỏi nước. Bên trái: electron ngồi trong một cái hốc, và các phân tử chỉ hydrogen của chúng vào nó. Ở giữa: ánh sáng lấy nó ra tức thì, và các phân tử vẫn đứng như trước. Bên phải: một đường chậm, trên đó nước kịp quay trở lại. Chỉ con đường chậm mới thuộc về một điện thế.
:::

Không ai sai cả. Các phân tử nước quanh electron đã quay hydrogen của chúng về phía nó. Ánh sáng lấy electron đi nhanh đến mức chúng không kịp quay lại. Để lại phía sau là một cái hốc giữa đám nước đã quay hướng, và ánh sáng đã trả tiền cho cả thứ này: chừng 2,1 eV. Sau đó nước giãn về và ấm lên một chút.

Điện thế thuộc về con đường chậm, trên đó lúc nào mọi thứ cũng đang nghỉ. Ánh sáng đo con đường nhanh. Với một kim loại, hai con đường như nhau, vì các nguyên tử bạc hầu như không để ý khi thiếu một electron. Với bất cứ thứ gì ở trong nước thì chúng không như nhau. Vậy trước khi đặt một con số do ánh sáng đo lên cây thước của @fig:abs-two-scales, hãy hỏi: nước có kịp không?

::: figure fig:abs-check-can-it-reduce {fig=p7-14-check-can-it-reduce width=1}
Cho câu 2 và 3. Ba chất rắn do chúng tôi đặt ra bên cạnh các cặp của hydrogen và đồng. Các thanh cho thấy các mức đầy ở dưới và các mức trống ở trên, giữa chúng là khe.
:::

::: check chk:four-point-four
1. Một bài báo cho một mức −4,9 eV dưới khoảng trống không. Đó là bao nhiêu vôn so với hydrogen?
2. Trong @fig:abs-check-can-it-reduce, ánh sáng nâng electron qua khe. Những chất rắn nào cho được electron cho $\ce{H+}$, và những chất nào chỉ cho được cho $\ce{Cu^2+}$?
3. Chất nào trong ba chất lấy được electron của khí hydrogen trong bóng tối?
4. Con số 4,44 V có lớp da ở bên trong. Hai thứ nào nằm ở hai bên lớp da ấy?
:::
