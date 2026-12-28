---
title: Vừa quay vừa leo
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/03-turn-and-climb.md
source_hash: 8fcbf562
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử có thể có một mặt gương hay một trục. Tinh thể còn có thể có nhiều hơn thế, vì nó cứ nối tiếp mãi. Đẩy nó đi trọn một bước thì không có gì thay đổi. Vậy tinh thể làm được một điều mà phân tử không bao giờ làm được: nó có thể quay *và* tiến đi một phần của bước, mà vẫn rơi trùng lên chính nó.

## Nửa vòng, nửa cạnh {#sec:rpt-screws}

Hãy lấy một tinh thể có cạnh $b$, và một trục nằm dọc theo cạnh ấy. Quay tất cả nửa vòng quanh trục. Rồi đẩy tất cả dọc theo trục một đoạn $b/2$. Nếu lúc này tinh thể trông như cũ thì nó có một trục xoắn với kí hiệu $2_1$ (@fig:rpt-screw-of-two).

::: figure fig:rpt-screw-of-two {fig=m2-02-screw-of-two width=1 interactive=screw-of-two}
Một trục $2_1$. Quay nửa vòng và leo nửa cạnh thì mỗi vật đến đúng chỗ của vật kế tiếp. Sau hai lần, nó đứng ngay trên chỗ đầu tiên của mình, cao hơn trọn một cạnh. Vật này là hình lí tưởng, một quả bóng lớn kèm một quả bóng nhỏ, để bạn thấy nó chỉ về đâu.
:::

Mỗi nửa của phép này đứng riêng thì không được việc. Nếu chỉ quay, mỗi vật treo giữa khoảng trống, ở nửa chiều cao giữa hai vật khác. Nếu chỉ đẩy mà không quay, nó đứng nhầm phía của trục. Chỉ khi làm cả hai, ta mới gặp lại tinh thể. Vì thế cả cặp được tính là *một* phép, với một kí hiệu.

Viết bằng số thì ngắn. Cho trục đi qua gốc toạ độ, dọc theo $b$. Phép quay nửa vòng quanh $b$ đổi dấu $x$ và $z$, còn phép đẩy cộng thêm một nửa vào $y$:
$$ (x, y, z) \to (-x,\ y+\tfrac12,\ -z) . $$ {#eq:rpt-two-one}

::: example ex:rpt-screw (Một nguyên tử leo cầu thang)
*Câu hỏi.* Một nguyên tử nằm ở $(0{,}2;\ 0{,}1;\ 0{,}3)$, và một trục $2_1$ chạy dọc theo $b$ qua gốc toạ độ. Các nguyên tử kia ở đâu?

*Một lần.* @eq:rpt-two-one cho $(-0{,}2;\ 0{,}6;\ -0{,}3)$. Điểm này nằm ngoài ô đầu tiên. Cộng 1 vào số đầu và số cuối: $(0{,}8;\ 0{,}6;\ 0{,}7)$. Đó vẫn là chỗ ấy, trong ô mà ta đang nhìn.

*Hai lần.* Áp dụng quy tắc cho $(-0{,}2;\ 0{,}6;\ -0{,}3)$. Bạn được $(0{,}2;\ 1{,}1;\ 0{,}3)$. Đó là nguyên tử đầu tiên, cao hơn một ô.

*Nhìn lại.* Vậy trong ô có hai nguyên tử loại này, không hơn, dù bạn có thể leo mãi. Lần nào cũng hãy thử xem phép cuối cùng có kết thúc ở một bước của mạng không. Nếu không thì ở đâu đó có chỗ sai.
:::

Với các trục khác ta cũng làm được như thế. Được leo bao xa?

::: derivation der:rpt-how-far (Trục xoắn leo được bao xa)
Cho một trục bậc $n$, và cho mạng có bước ngắn nhất $c$ dọc theo trục. Phép xoắn quay đi $360°/n$ và leo lên một đoạn $s$ chưa biết.

Hãy làm phép ấy $n$ lần. Các phép quay cộng lại thành trọn một vòng, tức là không quay gì cả. Còn lại một phép đẩy $n\,s$ dọc theo trục. Tinh thể trông như cũ, nên phép đẩy này là một bước của mạng: $n\,s = m\,c$ với một số nguyên $m$. Vậy
$$ s = \frac{m}{n}\,c . $$ {#eq:rpt-climb}

Với $m = 0$ thì đó là một phép quay không leo. Với $m = n$ thì nó leo trọn một bước, và đó lại là phép quay, rồi thêm một bước của mạng. Vậy chỉ $m = 1, 2, \ldots, n-1$ là mới.
:::

::: definition def:rpt-screw (Trục xoắn) {lean="none: định nghĩa của một từ"}
**Trục xoắn** $n_m$ là một đường thẳng trong tinh thể, đi cùng một phép: quay $360°/n$ quanh đường ấy và đẩy dọc theo nó một đoạn bằng $m/n$ bước ngắn nhất của mạng theo hướng đó. Phép quay đi ngược chiều kim đồng hồ, đối với người nhìn thấy phép đẩy tiến về phía mình. Một [[screw-axis|trục xoắn]] có $m$ từ 1 đến $n-1$.
:::

Hãy đếm: một trục cho $n = 2$, hai cho 3, ba cho 4, năm cho 6. Tất cả là mười một loại cầu thang, và tự nhiên dùng đủ cả.

::: figure fig:rpt-screws-of-three {fig=m2-02-screws-of-three width=1}
Trục $3_1$ và trục $3_2$. Cả hai đều quay một phần ba vòng. Mỗi lần quay, trục thứ nhất leo một phần ba, trục thứ hai leo hai phần ba. Hãy đi theo đường ngắn nhất từ quả bóng này đến quả bóng kia: ở hình bên trái, bạn leo một cầu thang xoắn phải, còn ở hình bên phải là một cầu thang xoắn trái.
:::

Hãy nhìn $3_1$ và $3_2$ trong @fig:rpt-screws-of-three. Quy tắc của $3_2$ nói: quay 120° và leo hai phần ba. Sau hai lần, bạn đã quay 240° và leo bốn phần ba, mà như thế cũng là một phần ba. Vậy có một quả bóng ở 240° và một phần ba. Bây giờ hãy đi từ quả bóng này đến quả bóng kia theo đường ngắn nhất. Trong $3_1$, bạn vừa leo vừa đi vòng ngược chiều kim đồng hồ. Trong $3_2$ thì bạn đi cùng chiều kim đồng hồ. Hai trục là ảnh trong gương của nhau, như hai chiếc găng của một đôi.

Các cặp khác thuộc loại này là $4_1$ với $4_3$, $6_1$ với $6_5$, và $6_2$ với $6_4$. Ba trục còn lại, $2_1$, $4_2$ và $6_3$, là ảnh trong gương của chính mình. Quay nửa vòng sang trái cũng là quay nửa vòng sang phải, nên $2_1$ không có tay.

Điều này đáng để ý trong hoá học. Nếu bạn đặt những vật nhỏ không có tay, chẳng hạn các nguyên tử riêng lẻ, quanh một trục $3_1$, thì chính *cái cầu thang* có tay. Thạch anh làm như thế, và ta trở lại với nó ở @sec:rpt-quartz.

## Dấu chân {#sec:rpt-glide}

Phép mới thứ hai là một chỗ quen cũ từ bức tường. Hãy đi dọc bãi biển rồi ngoái nhìn lại (@fig:rpt-glide-like-footprints). Phép gương đổi bàn chân trái thành bàn chân phải. Phép đẩy dài bằng một bước chân đưa nó đến đúng chỗ. Lần này bạn cũng cần cả hai.

::: figure fig:rpt-glide-like-footprints {fig=m2-02-glide-like-footprints width=1}
Một phép trượt gương. Mặt gương đứng thẳng trên đường gạch đứt. Hình mẫu lặp lại sau hai bước chân, nên phép đẩy bằng một nửa đoạn lặp lại.
:::

Trong không gian, gương là một mặt phẳng, và có nhiều cách để đẩy dọc theo một mặt phẳng. Chữ cái của mặt trượt cho biết đẩy theo cách nào. Các chữ $a$, $b$ và $c$ chỉ một nửa cạnh ấy. Chữ $n$ chỉ một nửa đường chéo nằm trong mặt phẳng, còn $d$ là một phần tư đường chéo, như trong kim cương. Với mặt phẳng vuông góc với $b$ và phép đẩy dọc theo $c$ thì quy tắc là
$$ (x, y, z) \to (x,\ -y,\ z+\tfrac12) . $$ {#eq:rpt-c-glide}

Hãy làm hai lần: $(x, y, z+1)$, một bước của mạng. Phép thử vẫn như với trục xoắn.

::: definition def:rpt-glide (Mặt trượt) {lean="none: định nghĩa của một từ"}
**Mặt trượt** là một mặt phẳng trong tinh thể, đi cùng một phép: soi gương qua mặt phẳng ấy và đẩy song song với nó. Làm phép ấy hai lần thì được một bước của mạng. Chữ cái của một [[glide-plane|mặt trượt]] cho biết phép đẩy đi theo hướng nào.
:::

Hai phép này làm gì với một bàn tay? Phép xoắn gồm một phép quay và một phép đẩy, và cả hai đều để bàn tay trái vẫn là bàn tay trái. Trong phép trượt gương có một phép gương, nên dọc theo nó cứ cách một bàn tay lại là một bàn tay phải. Hãy nhớ chỗ khác nhau này. Cả @sec:rpt-hand dựa vào nó.

## Vì sao tinh thể lại làm như thế? {#sec:rpt-why-stairs}

Hãy xếp chuối vào một cái thùng, quả nào cũng quay về một hướng. Chúng chạm nhau ở bụng, và ở hai đầu còn lại không khí. Bây giờ cứ cách một hàng, bạn quay ngược một hàng lại. Chỗ lồi của hàng này gặp chỗ lõm của hàng kia.

::: remark rem:rpt-bumps (Chỗ lồi và chỗ lõm)
Nhiều phân tử có hình dạng không chút đối xứng. Nếu một mặt gương đặt phân tử ấy đối diện với bản sao của nó thì chỗ lồi gặp chỗ lồi, và chỗ lõm gặp chỗ lõm. Trục xoắn hay mặt trượt đẩy bản sao đi nửa bước, và một chỗ lồi có thể lọt vào một chỗ lõm. Đây là một hình ảnh, không phải một chứng minh. Nhưng nó khớp với điều cơ sở dữ liệu cho biết: @sec:rpt-most-used cho thấy những nhóm có trục xoắn hay mặt trượt rất phổ biến. Nhóm $Pm$, có mặt gương mà không có mặt trượt, chỉ có 65 mục trong nửa triệu mục.
:::

Chúng tôi chưa mở bài báo nào đo xem lí do này quyết định bao nhiêu phần của việc chọn nhóm. Hãy coi nó là một lí do ban đầu tốt, và giữ lại câu hỏi.

::: figure fig:rpt-check-follow-the-atom {fig=m2-02-check-follow-the-atom width=1}
Một ô mạng, bên trái nhìn dọc theo $b$, bên phải nhìn dọc theo $a$. Nguyên tử A nằm ở $(0{,}15;\ 0{,}20;\ 0{,}10)$. Có ba chỗ để bạn chọn.
:::

::: check chk:turn-and-climb
1. Trong @fig:rpt-check-follow-the-atom, một trục $2_1$ chạy dọc theo $b$ qua gốc toạ độ. Nguyên tử A đi đến chỗ nào trong ba chỗ?
2. Cũng trong hình ấy, một mặt trượt $c$ vuông góc với $b$ ở $y = 0$. Theo nó, A đi đến chỗ nào?
3. Làm bốn lần phép của trục $4_1$ thì bạn đến đâu? Còn bốn lần phép của trục $4_2$?
4. Có người nói: "$2_1$ chỉ là phép quay bậc 2 bị xê dịch đi thôi." Sai ở chỗ nào?
:::
