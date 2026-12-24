---
title: Xuyên qua tường
source: content/Q1-quantum-chemistry/02-waves-in-boxes/05-through-the-wall.md
source_hash: a8d75269
translator: agent:vi-2026-12
reviewed_by: ""
---

Đường cong ở mục trước đã làm một điều mà không quả bóng nào làm. Nó đi vào trong tường. Nó vào được bao xa, và chuyện gì xảy ra khi tường mỏng hơn cái đuôi?

## Cái đuôi {#sec:box-tail}

Trong tường, $V$ lớn hơn $E$, và nếu tường phẳng thì cả hai là những con số cố định. Vậy độ cong bằng độ cao nhân với một số dương. Hàm nào có đạo hàm cấp hai bằng chính nó nhân với một số dương? Bạn biết một hàm từ F1: $\mathrm{e}^{-\kappa x}$. Đạo hàm cấp một của nó là $-\kappa\mathrm{e}^{-\kappa x}$, và đạo hàm cấp hai là $\kappa^2\mathrm{e}^{-\kappa x}$. Đặt nó vào @eq:box-wave-equation thì tìm được $\kappa$.

::: law law:box-decay (Cái đuôi trong tường) {evidence=xp:box-march-night lean="none: một hàm mũ đặt vào phương trình sóng"}
Nơi nào thế năng $V$ phẳng và cao hơn năng lượng $E$, hàm sóng giảm theo
$$ \psi(x) = \psi(0)\,\mathrm{e}^{-\kappa x}, \qquad \kappa = \frac{\sqrt{2m_\mathrm{e}(V - E)}}{\hbar}. $$ {#eq:box-decay}
Với năng lượng tính bằng eV, $\kappa = 5{,}12\sqrt{V - E}$ cho mỗi nanômét.
:::

Chữ Hi Lạp $\kappa$ đọc là "kappa". Một chia cho $\kappa$ là một chiều dài. Qua chiều dài ấy, hàm sóng giảm còn 37 % độ cao của nó. Các chiều dài này nhỏ:

| $V - E$, eV | 1 | 2 | 4 | 5 | 8 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/\kappa$, pm | 195 | 138 | 97,6 | 87,3 | 69,0 | 61,7 |

::: figure fig:box-tail-in-the-wall {fig=q1-02-tail-in-the-wall width=0.9}
Cái đuôi trong tường, với ba độ cao của tường so với năng lượng. Các chấm đánh dấu chỗ hàm sóng còn 37 % độ cao lúc đầu. Hình tính ra.
:::

Vậy đuôi của electron dài chừng một nguyên tử (@fig:box-tail-in-the-wall). Đó là cỡ độ dài của hoá học, và không phải do tình cờ. Vì thế mà nguyên tử cảm thấy hàng xóm ở khoảng cách một liên kết, còn xa gấp ba thì hầu như không.

Trong $\kappa$ có một căn bậc hai. Tường cao hơn năng lượng gấp bốn thì đuôi chỉ ngắn đi một nửa. Khối lượng cũng nằm dưới dấu căn. Proton có khối lượng gấp 1836 lần electron, nên đuôi của nó ngắn hơn 43 lần. Thế mà trong một số phản ứng, proton vẫn đi xuyên qua được một ngọn đồi mỏng (@sec:pas-tunnel trong P4).

## Bức tường có mặt bên kia {#sec:box-far-side}

Bây giờ cho tường kết thúc. Ở mặt bên kia, sàn lại thấp, và $E$ ở trên $V$. Hàm sóng đến đó với một độ cao nhỏ, nhưng không bằng không. Phương trình tiếp tục từ đấy: đường cong lại quay về phía trục, và nó là một sóng (@fig:box-thicker-wall). Vậy có một xác suất tìm thấy electron ở sau tường, nơi một quả bóng có cùng năng lượng không bao giờ đến được. Đó là **sự xuyên hầm**.

::: figure fig:box-thicker-wall {fig=q1-02-thicker-wall width=0.97 interactive=thicker-wall}
Một electron 1 eV đi từ bên trái tới bức tường 5 eV. Sau tường, sóng thấp hơn và có bước sóng như trước. Trên trang web, bạn làm cho tường dày thêm. Hình tính ra.
:::

Hãy nhìn kĩ cái sóng ở sau tường. Nó thấp hơn, và *bước sóng của nó vẫn bằng* bước sóng ở phía trước. Sàn vẫn thế, độ cong chia cho độ cao vẫn thế, vậy năng lượng chuyển động vẫn thế. Electron không mất gì trong tường cả. Chỉ có xác suất là nhỏ đi.

Nhỏ đi bao nhiêu? Xác suất tỉ lệ với bình phương của độ cao, nên khi bề dày là $d$, nó giảm theo $\mathrm{e}^{-2\kappa d}$. Với $V - E = 4$ eV, cứ 0,1 nm tường làm nó giảm 7,8 lần. Phép tính trọn vẹn cho sóng cho biết những tỉ lệ electron đi qua được sau đây:

| Bề dày, nm | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tỉ lệ ở sau tường | 0,30 | 0,042 | 0,0055 | 0,00071 | 0,000091 |

Từ bước thứ hai trở đi, mỗi bước giảm 7,7 đến 7,8 lần. Đứng trước hàm mũ còn có một con số phụ thuộc hai mép của tường. Muốn ước lượng nhanh thì riêng hàm mũ là đủ.

## Hai cái giếng {#sec:box-two-wells}

Hãy đặt cái giếng thứ hai gần cái thứ nhất, rộng bằng và sâu bằng nó. Nếu chúng ở xa nhau, mức thấp nhất có hai lần: một lần cho electron ở bên trái, một lần cho electron ở bên phải. Bây giờ đẩy chúng lại gần, cho đến khi đuôi bên này với sang được giếng bên kia.

Lấy hai cái giếng 0,5 nm có tường 5 eV. Nếu chỉ có một cái giếng như thế, mức thấp nhất của nó ở 0,814 eV. Với hai cái giếng, bút chì cho hai hàm sóng (@fig:box-two-wells-share). Một hàm cùng dấu ở cả hai giếng, còn một hàm đổi dấu ở giữa.

| Tường giữa hai giếng, nm | Cùng dấu, eV | Trái dấu, eV |
| ---: | ---: | ---: |
| 0,5 | 0,812 | 0,816 |
| 0,3 | 0,798 | 0,830 |
| 0,2 | 0,766 | 0,859 |
| 0,1 | 0,666 | 0,931 |

::: figure fig:box-two-wells-share {fig=q1-02-two-wells-share width=0.97}
Hai cái giếng 0,5 nm, ở giữa là bức tường 0,2 nm. Ở trạng thái thấp, hàm sóng đi từ bên này sang bên kia mà không có nút, còn ở trạng thái cao, nó có một nút ở giữa. Đường nét đứt là mức khi chỉ có một cái giếng. Hình tính ra.
:::

Hãy nhìn hàm thấp hơn. Ở khoảng giữa hai giếng, nó không phải hạ xuống không, nên ở mọi nơi nó thoải hơn được. Cong ít hơn thì ít năng lượng hơn. Electron có hai cái giếng có năng lượng thấp hơn electron có một cái, mặc dù không cái giếng nào sâu thêm. Nó có nhiều chỗ hơn.

Còn hàm kia phải qua số không ở giữa. Nó cong hơn và tốn hơn. Khi hai giếng lại gần nhau thì hai mức tách xa nhau, và cuối cùng, khi không còn tường nào, chúng là mức 1 và mức 2 của một cái giếng 1 nm.

Bạn có thấy đó là gì không? Hai cái giếng dùng chung một electron, một mức đi xuống và một mức đi lên. Đó là một nửa câu chuyện của liên kết hoá học, và nó không cần định luật mới nào. Nửa kia là các hạt nhân đẩy nhau, và kéo đám mây về phía mình. Chương 10 ghép hai nửa ấy lại cho phân tử nhỏ nhất có trên đời.

## Cây kim trên mặt kim loại {#sec:box-needle}

Trong P1, bạn đã thấy các nguyên tử của than chì (graphite) là những đốm sáng (@fig:ato-graphite). Ngón tay khi ấy là một cây kim không chạm vào mẫu. Giữa kim và bề mặt có một khe hẹp, và đối với electron, khe ấy là một bức tường (@fig:box-needle-over-metal).

::: figure fig:box-needle-over-metal {fig=q1-02-needle-over-metal width=0.97}
Cây kim của kính hiển vi quét xuyên hầm ở phía trên một hàng nguyên tử. Đuôi của hai đám mây chồng lên nhau trong khe, và một điện áp nhỏ làm electron đi theo một chiều.
:::

::: example ex:box-needle (Ngón tay nhọn đến đâu?)
Muốn rời khỏi kim loại, electron cần chừng 4 đến 5 eV. Hãy lấy 4,5 eV làm độ cao của tường so với năng lượng của nó. Khi đó, theo @eq:box-decay,
$$ \kappa = \sqrt{\qty{26.25}{1/(eV.nm^2)} \times \qty{4.5}{eV}} = \qty{10.87}{nm^{-1}}, \qquad \frac1\kappa = 92\ \mathrm{pm}. $$
Cây kim nâng lên 0,1 nm. Dòng điện tỉ lệ với bình phương của hàm sóng, nên nó giảm còn
$$ \mathrm{e}^{-2 \times \qty{10.87}{} \times \qty{0.1}{}} = \qty{0.114}{} $$
lần giá trị cũ. Bậc của một lớp nguyên tử kim loại cao chừng 0,2 nm. Qua bậc ấy, dòng điện thay đổi 77 lần.
:::

::: experiment xp:box-march-night (Dòng điện qua một khe hẹp)
Ở Zürich, Gerd Binnig và Heinrich Rohrer đưa một cây kim kim loại lại gần một bề mặt kim loại và đo dòng điện. Đêm 16 tháng 3 năm 1981, lần đầu tiên họ có một đường cong hàm mũ rõ ràng của dòng điện theo khoảng cách. Họ làm việc ban đêm, vì rung động làm kim xê dịch. Họ nêu quy tắc: khe rộng thêm 0,1 nm thì dòng điện giảm mười lần [@binnig1986].
:::

Trong @fig:box-current-falls-by-ten, quy tắc này là một đường thẳng, và độ dốc của nó cho biết độ cao của tường: giảm mười lần nghĩa là 5,05 eV. Độ lớn này hợp với một kim loại.

::: figure fig:box-current-falls-by-ten {fig=q1-02-current-falls-by-ten width=0.85}
Dòng điện theo độ thay đổi của khe, trên một thang mà mỗi vạch là mười lần. Tính cho ba độ cao của tường. Đường nét đứt là quy tắc của Binnig và Rohrer.
:::

Vì thế một nguyên tử ở đầu kim làm gần hết công việc, và kính hiển vi thấy được các nguyên tử bằng một cây kim chẳng nhọn chút nào.

::: check chk:box-wall
1. Một bức tường được nâng cao gấp đôi so với năng lượng. Một bức tường khác được làm dày gấp đôi. Bức nào chặn sóng tốt hơn (@fig:box-check-wall)?
2. Một electron 1 eV đi ra ở sau bức tường 5 eV. Ở đó năng lượng chuyển động của nó là bao nhiêu?
3. Hai cái giếng được đẩy lại gần nhau. Trong hai hàm sóng, hàm nào giữ electron tránh khỏi khoảng giữa?
4. Dòng điện của cây kim giảm còn một nửa. Khe đã rộng thêm bao nhiêu, nếu tường là 4,5 eV?
:::

::: figure fig:box-check-wall {fig=q1-02-check-wall width=0.95}
Dùng cho câu hỏi thứ nhất. Một bức tường, một bức cao gấp đôi, và một bức dày gấp đôi. Ở mặt bên kia, sóng thấp đến đâu?
:::
