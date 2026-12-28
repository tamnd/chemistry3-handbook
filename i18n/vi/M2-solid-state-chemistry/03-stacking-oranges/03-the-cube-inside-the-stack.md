---
title: Khối lập phương nằm trong chồng
source: content/M2-solid-state-chemistry/03-stacking-oranges/03-the-cube-inside-the-stack.md
source_hash: 83a7098b
translator: agent:vi-2026-12
reviewed_by: ""
---

Tệp của đồng cho một khối lập phương với một nguyên tử ở mỗi đỉnh và một ở tâm mỗi mặt. Mục trước cho một chồng lớp với ba chữ cái. Làm sao cả hai lại là cùng một tinh thể?

## Dựng khối lập phương trên một đỉnh {#sec:ccp-cube-in-stack}

Hãy lấy khối lập phương của đồng và dựng nó đứng trên một đỉnh, sao cho đỉnh đối diện nằm thẳng phía trên. Bây giờ hãy đi lên và ghi lại ở độ cao nào bạn gặp những nguyên tử nào. Đầu tiên là đỉnh thấp nhất, một nguyên tử. Rồi sáu nguyên tử ở cùng một độ cao: ba đỉnh và ba tâm mặt. Rồi lại sáu. Rồi đến đỉnh trên cùng. Đó là $1+6+6+1$, đủ cả mười bốn (@fig:ccp-cube-in-the-stack).

::: figure fig:ccp-cube-in-the-stack {fig=m2-03-cube-in-the-stack width=1 interactive=cube-in-the-stack}
Khối lập phương của đồng với những quả bóng nhỏ, đứng trên một đỉnh. Các nguyên tử của nó nằm ở bốn độ cao, trong các lớp A, B, C và A. Sáu nguyên tử ở cùng độ cao làm thành một tam giác, là một mảnh của lớp khít.
:::

Hãy nhìn một nhóm sáu nguyên tử. Ba tâm mặt và ba đỉnh làm thành một tam giác có ba nguyên tử trên mỗi cạnh, và mọi hàng xóm trong đó cách đều nhau. Đây là một mảnh của lớp khít. Nhóm kế tiếp cũng là tam giác ấy, xoay đi. Và các chữ cái là A, B, C, A.

Vậy đường chéo của khối lập phương là trục của chồng. Bạn kiểm tra được điều này bằng một cái thước làm bằng con số. Đường chéo xuyên lòng khối của đồng dài $\sqrt3\times361{,}5 = 626{,}1$ pm, và trên đó có ba bậc: mỗi lớp 208,7 pm. Hàng xóm trong đồng chạm nhau dọc theo đường chéo của mặt, ở $361{,}5/\sqrt2 = 255{,}6$ pm. Theo @eq:ccp-layer-height, một lớp có chiều cao $0{,}8165\times255{,}6 = 208{,}7$ pm. Hai con số khớp nhau. Nếu chúng không khớp thì khối lập phương này đã không phải là một sự xếp chặt.

Đó là nghĩa của chữ "lập phương" trong *xếp chặt lập phương*. Một tinh thể có ô mạng này, với một nguyên tử cho mỗi điểm mạng, thì có tên là *lập phương tâm mặt*, viết tắt là fcc. Với một kim loại, hai cái tên nói cùng một điều. Một tên nhìn vào các lớp, tên kia nhìn vào cái hộp.

Khối lập phương có bốn đường chéo xuyên lòng. Vậy trong đồng, các lớp khít chạy theo *bốn* hướng, và không hướng nào đặc biệt cả. Trong chồng A B A B thì chỉ có một hướng như thế. Với một kim loại bị uốn thì đây là chỗ khác nhau lớn, vì các lớp trượt dọc theo chính chúng (@sec:met-same-push). Tập M8 đi tiếp từ đây.

::: remark rem:ccp-the-symmetry (Những cái tên của chương trước)
Hai chồng này là hai trong số 230 nhóm. Chồng lập phương là $Fm\bar3m$, chồng lục phương là $P6_3/mmc$. Hãy đọc tên thứ hai: sau nửa cạnh và một phần sáu vòng thì tinh thể lại là chính nó (@sec:rpt-screws). Đó là bước từ A đến B. Trong chồng lục phương, mạng chỉ có cứ cách một lớp, và mỗi điểm mạng ứng với hai nguyên tử. Trong chồng lập phương thì nguyên tử nào cũng là một điểm mạng.
:::

## Bảy mươi bốn phần trăm {#sec:ccp-seventy-four}

Bây giờ hãy dùng quy tắc ba bước cho khối lập phương.

::: derivation der:ccp-seventy-four (Phần được lấp của một sự xếp chặt)
*Các quả bóng.* Khối lập phương tâm mặt có $8\cdot\frac18+6\cdot\frac12 = 4$ quả.

*Chỗ chạm nhau.* Các đỉnh ở quá xa nhau, không chạm được. Dọc theo đường chéo của một mặt có một đỉnh, điểm giữa và một đỉnh. Đó là một bán kính, hai bán kính và một bán kính (@fig:ccp-why-seventy-four):
$$ 4r = \sqrt2\,a, \qquad r = \frac{a}{2\sqrt2} . $$ {#eq:ccp-touch-face}

*Phần được lấp.*
$$ \varphi = \frac{4\cdot\frac43\pi r^3}{a^3} = \frac{16\pi}{3}\cdot\frac{1}{(2\sqrt2)^3} = \frac{\pi}{3\sqrt2} = \frac{\pi}{\sqrt{18}} = \qty{0.7405}{} . $$ {#eq:ccp-seventy-four}
Cạnh đã biến mất, đúng như phải thế. Và vì mọi sự xếp chặt đều chặt như nhau (@sec:ccp-equally-dense), đây là phần được lấp của tất cả chúng.
:::

::: figure fig:ccp-why-seventy-four {fig=m2-03-why-seventy-four width=1}
Một mặt của khối lập phương với các quả bóng chạm nhau. Đường chéo dài bốn bán kính. Bên phải là phép tính trong bốn dòng.
:::

Một phần tư của đống tốt nhất vẫn là không khí. Khéo léo đến đâu cũng không bỏ nó đi được. Muốn có ít không khí hơn, bạn cần thứ khác chứ không phải những quả bóng bằng nhau: những quả bóng nhỏ cho các khe hở, là chuyện của chương sau, hoặc những vật không tròn.

::: example ex:ccp-copper (Đồng từ một độ dài)
Ô mạng của đồng là khối lập phương 361,5 pm [@cod5000216], và khối lượng mol là 63,55 g/mol. Hãy tìm bán kính, khối lượng riêng và phần trống.

*Bán kính.* $r = 361{,}5/(2\sqrt2) = 127{,}8$ pm.

*Khối lượng riêng.* Bốn nguyên tử trong $361{,}5^3 = 4{,}724\times10^7$ pm³:
$$ \varrho = \frac{4\times\qty{63.55}{}}{\qty{4.724e7}{}\times\qty{6.022e-7}{}} = \qty{8.94}{g/cm^3} . $$

*Có khớp không?* Một bảng khối lượng riêng ghi 8,96 cho đồng [@hubbell2004]. Chỗ chênh lệch là 0,3 phần trăm. Một mẩu đồng mua ở cửa hàng được dựng đúng như thế này, và không có phần nào của nó rỗng đến mức cái cân thấy được.

*Phần trống.* $1-0{,}7405 = 0{,}26$. Trong một đồng xu bằng đồng, một phần tư không gian nằm ngoài mọi quả bóng.
:::

## Khối lập phương không phải là xếp chặt {#sec:ccp-body-centred}

Sắt trên bàn của bạn có một khối lập phương khác: nguyên tử ở các đỉnh và một nguyên tử ở giữa. Đó là *lập phương tâm khối*, viết tắt là bcc. Tên này nghe giống tên kia, và trong chương này không có hai thứ nào bị lẫn với nhau nhiều hơn.

Các quả bóng chạm nhau ở đâu? Quả ở giữa nằm lọt giữa cả tám đỉnh. Chúng chạm nhau dọc theo đường chéo xuyên lòng khối (@fig:ccp-body-centred-touch):
$$ 4r = \sqrt3\,a, \qquad \varphi = \frac{2\cdot\frac43\pi r^3}{a^3} = \frac{\sqrt3\,\pi}{8} = \qty{0.680}{} . $$ {#eq:ccp-body-centred}

::: figure fig:ccp-body-centred-touch {fig=m2-03-body-centred-touch width=1}
Ô tâm khối với các quả bóng chạm nhau, và mặt cắt đi qua hai cạnh đối nhau. Các quả bóng chạm nhau dọc theo đường chéo dài. Dọc theo cạnh có một khe bằng 13 phần trăm của cạnh.
:::

Vậy sắt trống hơn đồng một chút. Mỗi nguyên tử chỉ có tám hàng xóm chạm vào nó. Nhưng hãy nhìn xa hơn một chút. Có thêm sáu nguyên tử nằm cách $a$, mà khoảng ấy chỉ hơn $\frac{\sqrt3}{2}a$ có 15 phần trăm. Trong đồng, những hàng xóm kế tiếp xa hơn những hàng xóm đầu tiên 41 phần trăm. Vậy với một nguyên tử sắt, có thể nói tám hàng xóm, cũng có thể nói mười bốn, và cả hai đều có lí. Số hàng xóm ở trên hình vẽ thì rõ ràng hơn là ở trong kim loại.

::: figure fig:ccp-four-fractions {fig=m2-03-four-fractions width=1}
Phần được lấp của bốn hình mẫu gồm những quả bóng bằng nhau chạm vào nhau. Ở đây kim cương là hình mẫu trống nhất: mỗi nguyên tử chỉ có bốn hàng xóm.
:::

@fig:ccp-four-fractions đặt các hình mẫu cạnh nhau. Kim cương có mặt ở đó để giữ bạn khỏi một kết luận sai. Trong các chất rắn này, nó là chất *cứng nhất* và cũng là chất trống nhất. Một tinh thể đầy đến đâu không nói gì về chuyện nó giữ nhau chặt đến đâu. Trong kim cương, carbon có bốn hàng xóm vì nó có bốn liên kết, và liên kết thì có hướng. Quả bóng thì không có hướng nào.

::: example ex:ccp-same-atoms-other-stack (Nếu xếp chặt thì sắt có nặng hơn không?)
Sắt là lập phương tâm khối với $a = 286{,}6$ pm. Giả sử ta đem chính những quả bóng ấy xếp chặt. Khối lượng riêng sẽ là bao nhiêu?

*Với cùng bán kính.* Phần được lấp tăng từ 0,680 lên 0,7405, tức là 1,089 lần. Khối lượng riêng đi từ 7,88 lên 8,58 g/cm³.

*Nhưng bán kính có như cũ không?* Nguyên tử không phải là viên bi thép. Khi xếp chặt, mỗi nguyên tử có mười hai hàng xóm gần nhất thay vì tám, mà vẫn chỉ có bấy nhiêu electron cho tất cả. Mỗi liên kết yếu đi một chút và dài ra một chút. Giả sử *thể tích* cho mỗi nguyên tử giữ nguyên. Khi ấy khoảng cách giữa hai hàng xóm phải tăng từ 248,2 lên 255,3 pm, tức là 2,9 phần trăm, và khối lượng riêng không đổi chút nào.

*Đúng ra thì sao?* Chính sắt trả lời được. Trên 912 °C nó thành lập phương tâm mặt, và dưới áp suất chừng 10 GPa nó thành xếp chặt lục phương [@wikipediaironallotropes2026]. Áp suất bao giờ cũng giúp dạng cần ít chỗ hơn. Vậy dạng xếp chặt của sắt đúng là dạng nặng hơn, mà các quả bóng của nó vẫn to hơn trước. Sự thật nằm giữa hai phép tính.

Bài học: "vẫn những quả bóng ấy, chỉ xếp theo cách khác" là câu nói về những quả cam. Với nguyên tử, cách xếp làm quả bóng thay đổi.
:::

::: check chk:the-cube-inside-the-stack
1. Đường chéo xuyên lòng khối lập phương của bạc dài 707,8 pm. Các lớp khít cách nhau bao nhiêu? Hai hàng xóm cách nhau bao nhiêu?
2. Xếp theo thứ tự từ đầy nhất đến trống nhất: bcc, A B A C, lập phương đơn giản, A B C, kim cương.
3. Một hình vẽ cho thấy một khối lập phương có bóng ở các đỉnh và ở giữa, và các quả bóng ở đỉnh chạm nhau. Đây có thể là một hình mẫu gồm những quả bóng bằng nhau không?
:::
