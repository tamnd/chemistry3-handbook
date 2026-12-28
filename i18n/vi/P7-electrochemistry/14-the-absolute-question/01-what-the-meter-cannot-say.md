---
title: Điều đồng hồ không nói được
source: content/P7-electrochemistry/14-the-absolute-question/01-what-the-meter-cannot-say.md
source_hash: 880dde7a
translator: agent:vi-2026-12
reviewed_by: ""
---

Vôn kế cần hai sợi dây, vì thế nó không bao giờ nói được về một điện cực. Nhưng vôn kế không phải là dụng cụ duy nhất trên đời.

## Ánh sáng không cần dây thứ hai {#sec:abs-light-needs-no-wire}

Bạn đã thấy một kim loại mất electron mà chẳng có dây nào. Trong Tập P1, ánh sáng chiếu lên natri, và electron bay ra (@sec:lin-weak-lamp-wins). Mỗi kim loại có giá của nó. Khi các gói nhỏ hơn một cỡ nào đó thì không electron nào ra, còn khi chúng lớn hơn thì electron ra ngay.

::: figure fig:abs-light-pulls-an-electron {fig=p7-14-light-pulls-an-electron width=1}
Ánh sáng 250 nm gặp bạc. Mỗi gói mang đến 4,96 eV. Electron trả 4,26 eV để rời đi, và nhiều nhất còn 0,70 eV cho chuyến bay. Cái giá ấy là công thoát. Hình vẽ một chiếc thang năng lượng, không vẽ một nơi chốn. Giá trị lấy từ [@wikipediaworkfunction2026].
:::

::: definition def:abs-work-function (Công thoát) {lean="none: một định nghĩa"}
[Công thoát]{.idx} $W$ của một kim loại là công cần để đưa một electron từ bên trong một mẩu không tích điện ra đứng yên ngay bên ngoài mặt của nó. *Ngay bên ngoài* nghĩa là cách mặt ấy nhiều nguyên tử, để kim loại đã buông electron ra, mà vẫn còn gần nếu so với kích thước của mẩu kim loại.
:::

Vậy đây là một con số thuộc về một mẩu kim loại. Không có điện cực thứ hai, không có nước, cũng không có thoả thuận nào về hydrogen. Kali có 2,29 eV, natri 2,74 eV, thuỷ ngân 4,475 eV, còn platinum hơn 5 eV [@wikipediaworkfunction2026; @haridy2026].

::: example ex:abs-fastest-electron (Ánh sáng nào, và nhanh bao nhiêu?)
Bạc gồm nhiều tinh thể nhỏ có $W = \qty{4.26}{eV}$ [@wikipediaworkfunction2026]. Ánh sáng nào giải phóng được electron của nó?

*Giới hạn.* $1239{,}84/4{,}26 = \qty{291}{nm}$. Ánh sáng có bước sóng dài hơn thì không giải phóng electron nào, dù sáng đến đâu.

*Ánh sáng 250 nm.* Một gói có $1239{,}84/250 = \qty{4.96}{eV}$. Những electron nhanh nhất giữ lại $4{,}96 - 4{,}26 = \qty{0.70}{eV}$.

*Với một mol.* $4{,}26\times96{,}485 = \qty{411}{kJ}$. Con số này bằng giá của một liên kết mạnh.
:::

## Ba mặt của một tinh thể {#sec:abs-three-faces}

Bây giờ đến một điều lạ. Cắt một tinh thể bạc theo ba hướng. Đo giá ở mỗi mặt. Bạn được 4,52, 4,64 và 4,74 eV [@wikipediaworkfunction2026].

Đó là một tinh thể duy nhất. Ở bên trong, mọi electron nằm trên đỉnh các mức đã đầy đều có cùng năng lượng, nếu không thì chúng đã di chuyển cho đến khi bằng nhau. Vậy lí do không thể nằm ở bên trong. Khoảng trống không bên ngoài cũng như nhau. Cái khác nhau phải nằm ở giữa: ở những lớp cuối cùng của chính cái mặt.

Một mặt không bao giờ chỉ là chỗ hết. Các nguyên tử ở đó chỉ có láng giềng ở một phía, và các electron của chúng trải ra ngoài xa hơn các hạt nhân một chút. Vì thế có một lớp mỏng với ít điện tích âm hơn ở phía trong và nhiều hơn ở phía ngoài. Electron nào rời đi cũng phải đi qua lớp ấy. Lớp dày bao nhiêu thì tuỳ các nguyên tử trong mặt này đứng sát nhau đến mức nào. Bạn đã biết một thứ như thế từ Chương 4: hai tấm điện tích nằm sát nhau tạo ra một bậc điện thế.

Vậy ngay cả một kim loại trần cũng có da, và lớp da ấy có điện áp.

## Bên trong, bên ngoài và lớp da {#sec:abs-inside-outside-skin}

Từ đó ta có ba từ. Điện thế trong $\varphi$ là điện thế của @def:sit-inner-potential.

::: definition def:abs-outer-potential (Điện thế ngoài và bậc bề mặt) {lean="none: một định nghĩa"}
*Điện thế ngoài* $\psi$ của một vật là điện thế ở ngay bên ngoài mặt của nó. *Bậc bề mặt* $\chi$ là phần của điện thế trong đến từ cái mặt:
$$ \varphi = \psi + \chi. $$ {#eq:abs-skin}
:::

::: figure fig:abs-inside-outside-skin {fig=p7-14-inside-outside-skin width=1}
Điện thế trên đường đi từ giữa một khối nước ra khoảng trống không phía trên. Ở trong nước nó bằng phẳng, và ngay bên ngoài nó cũng bằng phẳng. Sự thay đổi nằm ở lớp da. Độ cao của bậc được vẽ là 0,17 V, giá trị mà @sec:abs-skin-in-or-out sẽ tìm ra. Bề dày của lớp da là hình phác.
:::

Nước cũng có một lớp da như thế. Một phân tử ở giữa có láng giềng ở khắp xung quanh, lúc này nó quay hướng này, lúc sau quay hướng khác. Ở bề mặt thì thiếu mất một nửa số láng giềng. Ở đó các phân tử không quay về mọi hướng đều như nhau. Nhiều lưỡng cực nhỏ cùng nghiêng đi một chút là đủ để có một bậc.

::: figure fig:abs-water-turns-at-its-skin {fig=p7-14-water-turns-at-its-skin width=1}
Nước ở dưới và khoảng trống không ở trên. Trong lớp da, hydrogen chỉ vào trong nước nhiều hơn chỉ ra ngoài một chút, và khi đó chất lỏng dương so với khoảng trống bên ngoài. Độ nghiêng được vẽ mạnh hơn thật rất nhiều. Hình phác, không phải kết quả tính toán.
:::

## Dụng cụ đo với tới đâu {#sec:abs-what-an-instrument-reaches}

Trong các hiệu này, người ta đo được những hiệu nào? Hãy xét từng cái một.

*Hai dây cùng một kim loại.* Kim loại ở hai đầu như nhau, nên chỉ có điện thế là có thể khác. Đó là vôn kế.

*Hai chỗ ở bên ngoài.* Một electron đứng yên trong khoảng trống không thì không có láng giềng và không có hoá học. Vì vậy hiệu của hai điện thế *ngoài* là một câu hỏi rành mạch, và có một dụng cụ cho nó. Bạn đặt hai tấm sát nhau và cho một tấm dao động. Nếu giữa chúng có một điện trường, điện tích chạy qua chạy lại trong sợi dây nối hai tấm. Rồi bạn đặt một điện áp vào sợi dây ấy cho đến khi điện tích đứng yên, và đọc điện áp đó. Phương pháp này mang tên Kelvin [@wikipediaworkfunction2026]. Một trong hai tấm có thể là mặt của một chất lỏng.

*Bên trong kim loại so với bên trong nước.* Ở đây đường đi bị chặn. Bạn chỉ hỏi được bằng một vật tích điện, mà vật tích điện thì cảm thấy cả vật chất quanh nó lẫn điện thế. Chương 2 đã cho thấy không thí nghiệm nào tách được hai phần này (@sec:sit-two-parts).

*Bên trong nước so với bên ngoài.* Đường này bị chặn vì cùng lí do ấy. Một ion rời khỏi nước thì mất láng giềng *và* đi qua lớp da. Bạn đo được tổng của hai thứ.

::: figure fig:abs-what-an-instrument-reaches {fig=p7-14-what-an-instrument-reaches width=1}
Bốn hiệu điện thế. Hai hiệu đo được, hai hiệu không đo được. Quy tắc nằm phía sau: ở cả hai đầu, hạt dùng để thử phải có cùng những thứ vây quanh.
:::

::: derivation der:abs-two-metals (Hai kim loại chạm nhau) {lean="none: một phép trừ, từ định luật về các giá trị bằng nhau khi nghỉ"}
*Câu hỏi.* Hai kim loại có công thoát $W_1$ và $W_2$ được nối bằng một sợi dây. Điện thế ngay bên ngoài hai kim loại chênh nhau bao nhiêu?

*Bên trong.* Electron đi qua được, nên $\tilde\mu_\mathrm{e}$ như nhau trong cả hai (@law:sit-equal-at-rest). Hãy tính nó cho một electron.

*Bên ngoài.* Một electron đứng yên ở điện thế $\psi$ có năng lượng $-e\psi$. Theo @def:abs-work-function, năng lượng ấy nằm cao hơn các electron ở bên trong một khoảng $W$:
$$ -e\psi_1 = \tilde\mu_\mathrm{e} + W_1, \qquad -e\psi_2 = \tilde\mu_\mathrm{e} + W_2. $$

*Trừ đi.*
$$ \psi_1 - \psi_2 = \frac{W_2 - W_1}{e}. $$ {#eq:abs-two-metals}
Kim loại giữ electron chặt hơn có điện thế ngoài thấp hơn. Nó đã lấy một ít electron của kim loại kia.
:::

Hãy đặt các mặt của tinh thể bạc vào @eq:abs-two-metals. Bên ngoài mặt có 4,52 eV, điện thế cao hơn 0,22 V so với bên ngoài mặt có 4,74 eV. Vậy một mẩu bạc duy nhất, đang nghỉ và không có điện tích tổng, vẫn có một điện trường quanh nó. Hai mặt của nó giống như hai cực của một viên pin tí hon. Nhưng không bao giờ có dòng điện nào từ đó ra, vì ở bên trong mọi electron đều ngang mức nhau.

::: figure fig:abs-check-which-difference {fig=p7-14-check-which-difference width=1}
Cho câu 1. Hai kim loại đứng trong cùng một khối nước và không nối với nhau. Các chữ cái đánh dấu những chỗ ở bên trong hai kim loại, bên trong nước, ngay bên ngoài mỗi thứ trong ba thứ ấy, và trong hai dây đồng.
:::

::: check chk:what-the-meter-cannot-say
1. Trong @fig:abs-check-which-difference, hiệu nào đo được: điện thế của P so với Q, của A so với B, của A so với W, của D so với E, của W so với S?
2. Bạn đánh bóng một kim loại, và một màng dầu còn bám trên đó. Màng ấy có thể làm đổi công thoát không? Nó có thể làm đổi năng lượng của các electron nằm sâu bên trong không?
3. Nhôm có 4,06 eV và thuỷ ngân có 4,475 eV. Chúng được nối bằng một sợi dây. Kim loại nào có điện thế cao hơn ở ngay bên ngoài, và cao hơn bao nhiêu?
4. Có người nói: "Công thoát được đo mà không cần điện cực thứ hai, vậy nó không có đầu thứ hai." Đầu thứ hai là gì?
:::
