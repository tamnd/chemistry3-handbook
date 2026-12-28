---
title: Một phần lớn hay ba phần nhỏ
source: content/A3-instrumental-analysis/12-sample-preparation/03-one-large-or-three-small.md
source_hash: dbc2b206
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai chất lỏng và một vị khách {#sec:pre-two-liquids}

Bột trà đã ở trong nước, và mọi thứ khác mà nước lấy được ra khỏi lá cũng vậy: chất màu, đường, acid. Với hỗn hợp ấy, máy đo sẽ tắc nghẽn, hoặc sẽ thấy mười thứ cùng một lúc. Ta chỉ muốn một thứ. Một cách cũ để lấy nó là dùng một chất lỏng thứ hai không trộn lẫn với nước. Hai chất lỏng nằm trong bình, lớp này trên lớp kia, và chất ấy tự quyết định nó thích ở đâu.

Bạn đã biết việc này từ F2: lắc, chờ, rồi lấy một lớp đi, tức là [[extraction|chiết]]. Ở đó, hai lớp là cách để lấy được một sản phẩm. Ở đây chúng là cách để có được một con số, vậy ta hỏi còn bao nhiêu ở lại. Trong chương này, chất ấy tên là X và chất lỏng thứ hai tên là B. Cả hai đều do chúng tôi đặt ra, các con số của chúng cũng vậy.

::: definition def:pre-liquid-extraction (Chiết lỏng-lỏng) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
Trong phép **chiết lỏng-lỏng**, một chất đi từ một chất lỏng sang một chất lỏng thứ hai không trộn lẫn với chất lỏng thứ nhất. Người ta lắc hai chất lỏng cho đến khi không có gì thay đổi nữa, rồi tách chúng ra.
:::

::: figure fig:pre-two-layers {fig=a3-12-two-layers-one-guest width=1}
X thích B gấp năm lần nước. Trong những ô vuông bằng nhau, số hạt ở phía trên ranh giới gấp năm lần số hạt ở phía dưới. X vẫn tiếp tục đi qua ranh giới theo cả hai chiều, còn các con số thì giữ nguyên. Một mô hình.
:::

Trong E2, tỉ số của hai nồng độ được đặt tên là hệ số phân bố $K$ (@def:mvl-partition-coefficient). Nó nói về *một* loại hạt. Nhưng người phân tích có một vấn đề mà $K$ không giải quyết được. Trong nước, X có thể không còn là X.

## Một cánh cửa mà bạn mở và đóng được {#sec:pre-door}

Giả sử X là một acid yếu. Trong nước, một phần của nó đã cho đi proton và mang điện tích. Một hạt mang điện thấy dễ chịu trong nước và hầu như không sang B. Vậy trong nước có hai dạng của X, và chỉ một dạng đi qua được ranh giới. Máy đo thì sẽ đếm cả hai. Cái ta cần là một tỉ số cho toàn bộ X gộp lại.

::: definition def:pre-distribution-ratio (Tỉ số phân bố) {lean="none: định nghĩa của một tỉ số, không có gì để chứng minh"}
**Tỉ số phân bố** $D$ của một chất là nồng độ của nó trong chất lỏng thứ hai chia cho nồng độ của nó trong chất lỏng thứ nhất, khi *mọi dạng của nó* được tính gộp lại:
$$ D = \frac{c_\mathrm{B}(\text{mọi dạng})}{c_\mathrm{water}(\text{mọi dạng})} . $$ {#eq:pre-ratio}
Chỉ số "water" là nước.
:::

Nếu chỉ có một dạng thì $D$ và $K$ như nhau. Nếu có một dạng thứ hai ở lại trong nước thì $D$ nhỏ hơn $K$. Nhỏ hơn bao nhiêu? Trong nước có dạng đi qua được, với nồng độ $c$, và dạng mang điện. Theo định luật của acid yếu, dạng mang điện có nồng độ $c \cdot K_\mathrm{a}/[\mathrm{H^+}]$ (@def:pro-ka). Vậy toàn bộ X trong nước là $c\,(1 + K_\mathrm{a}/[\mathrm{H^+}])$, còn trong B là $K c$. Chia hai cái cho nhau:

$$ D = \frac{K}{1 + K_\mathrm{a}/[\mathrm{H^+}]} = \frac{K}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} . $$ {#eq:pre-d-ph}

::: example ex:pre-door (Cùng một vị khách ở ba giá trị pH)
X có $K = 5{,}0$ và $\mathrm{p}K_\mathrm{a} = 4{,}0$. $D$ là bao nhiêu ở pH 2, ở pH 4 và ở pH 6?

- Ở pH 2: $5{,}0/(1 + 0{,}01) = 4{,}95$. Gần như toàn bộ X còn giữ proton và đi qua được.
- Ở pH 4: $5{,}0/(1 + 1) = 2{,}5$. Một nửa X mang điện.
- Ở pH 6: $5{,}0/(1 + 100) = 0{,}050$. Hầu như không X nào đi qua được.

*Có hợp lí không?* $D$ không bao giờ lớn hơn $K$. Còn chính chất ấy thì không thay đổi. Cái ta thay đổi là nước.
:::

Vậy pH là một cánh cửa. Trong nước chua, X chuyển sang B, và mọi thứ thích nước thì ở lại. Bây giờ hãy lấy lớp B và lắc nó với một ít nước mới *không* chua. X trở về nước này, và mọi thứ thích B thì ở lại trong B. X đã đi qua cánh cửa hai lần, và mỗi lần lại bỏ lại sau lưng những kẻ đi cùng khác nhau. Nhà hoá học làm sạch một mẫu như thế mà không hề nhìn thấy nó.

## Cái gì ở lại {#sec:pre-left}

Bây giờ đến các con số. Nước có thể tích $V_1$ chứa X. Bạn có thể tích $V_2$ chất lỏng B, và chia nó thành $n$ phần bằng nhau. Sau mỗi lần lắc, bạn lấy B đi rồi rót phần tiếp theo vào. F2 đã tìm ra định luật cho việc này (@law:dis-many-portions). Ta viết nó với $D$, vì bây giờ mọi dạng đều được tính.

::: law law:pre-left-behind (Chiết nhiều phần thì cái gì ở lại) {evidence=xp:dis-partage lean="none: đây là định luật của F2 với D ở chỗ của K"}
Nếu $D$ như nhau ở mọi bước thì sau $n$ phần có thể tích tổng cộng $V_2$, trong chất lỏng thứ nhất vẫn còn
$$ \left( \frac{V_1}{V_1 + D V_2/n} \right)^{n} $$ {#eq:pre-left-behind}
lượng chất ban đầu.
:::

::: example ex:pre-three-portions (15 mL, chia một, ba hoặc năm phần)
50 mL nước chứa X, và $D = 5$. Ta có 15 mL B. Trong nước còn lại bao nhiêu?

- *Một phần:* $50/(50 + 75) = 0{,}40$, tức là 40 phần trăm.
- *Ba phần, mỗi phần 5 mL:* $(50/75)^3 = 0{,}296$, tức là 29,6 phần trăm.
- *Năm phần, mỗi phần 3 mL:* $(50/65)^5 = 0{,}269$, tức là 26,9 phần trăm.

*Có hợp lí không?* Một phần nhỏ lấy được ít hơn một phần lớn. Nhưng phần thứ hai đi vào với hai bàn tay trắng, và X sang một lớp còn trống cũng hăng hái như lần đầu.
:::

::: figure fig:pre-one-three {fig=a3-12-one-large-three-small width=1}
Cùng 15 mL B, dùng một lần và chia ba lần. Con số bên cạnh lớp nước cho biết trong đó còn lại bao nhiêu X. Một mô hình.
:::

@fig:pre-portions để bạn tự thử. Hãy chọn X thích B đến mức nào, và chọn chia bao nhiêu phần.

::: figure fig:pre-portions {fig=a3-12-portions interactive=portions width=1}
Lượng còn lại trong 50 mL nước sau khi dùng 15 mL B, theo số phần. Trong bản in bạn thấy ba giá trị của $D$. Trên trang web, bạn chọn $D$ và số phần. Số liệu do tính toán.
:::

## Mặt sàn {#sec:pre-floor}

Từ một phần lên ba phần, ta được thêm 10 phần trăm, còn từ ba lên năm thì chưa đến 3. Nếu có người kiên nhẫn vô tận và dùng một nghìn phần tí xíu thì sao?

::: derivation der:pre-limit-of-portions (Kiên nhẫn vô tận) {lean="none: giới hạn được tính ngay trong bài, và hàm mũ không được định nghĩa ở đây"}
Lấy một chia cho phần còn lại ở @eq:pre-left-behind, và viết $x = D V_2/V_1$ cho con số duy nhất có tác dụng:
$$ \frac{1}{\text{phần còn lại}} = \left( 1 + \frac{x}{n} \right)^{n} . $$
Cái ngoặc là một bước lớn lên nhỏ, làm $n$ lần. Đó là tiền lãi của một ngân hàng trả lãi cả năm $x$ thành $n$ đợt. Chia càng nhiều đợt thì nó càng lớn, nhưng không lớn mãi, mà tiến gần đến $e^{x}$. Vậy phần còn lại tiến gần đến
$$ e^{-x} = e^{-D V_2/V_1} $$ {#eq:pre-floor}
và không bao giờ xuống thấp hơn.
:::

Trong ví dụ của ta, $x = 5 \times 15/50 = 1{,}5$ và $e^{-1{,}5} = 0{,}223$. *Dù kiên nhẫn đến đâu, không ai lấy được quá 77,7 phần trăm X ra khỏi chỗ nước này với 15 mL B.* @fig:pre-floor vẽ mặt sàn ấy thành một đường.

::: figure fig:pre-floor {fig=a3-12-never-below-this-line width=1}
Lượng còn lại khi chia tổng cộng 15 mL thành một đến mười phần. Các điểm càng lúc càng gần mặt sàn và không bao giờ chạm vào nó. Số liệu do tính toán cho $D = 5$.
:::

Còn chiều ngược lại? Giả sử ta muốn lấy 99,9 phần trăm X, tức là chỉ để lại một phần nghìn.

::: example ex:pre-all-at-once (Mười lít, hay tám phần nhỏ)
Làm một lần thì cần bao nhiêu B, và nếu mỗi phần 15 mL thì cần bao nhiêu phần?

Làm một lần thì cái ngoặc $1 + D V_2/V_1$ phải bằng 1000. Vậy $V_2 = 999 \times 50/5 = 9990$ mL, tức là 10 lít.

Với các phần 15 mL, sau mỗi phần còn lại 0,40. Vậy $0{,}40^n = 0{,}001$, và $n = \log 1000/\log 2{,}5 = 7{,}5$. Tám phần là đủ, tức là 120 mL.

*Có hợp lí không?* Lấy hệ số $0{,}40$ tám lần thì được $0{,}40^8 = 0{,}00066$. Đúng, con số ấy nhỏ hơn một phần nghìn. Và 120 mL ít hơn 10 lít 83 lần.
:::

## Cái cốc hồng cũng là phép tính ấy {#sec:pre-rinse}

Trở lại với cái cốc. Bây giờ trong đó không có hai chất lỏng, chỉ có nước với nước. Nhưng hãy nhìn việc bạn làm. Một ít nước đỏ ở lại. Bạn rót nước sạch vào, mọi thứ trộn lẫn, rồi bạn đổ đi. Lại có một ít ở lại, và nó đậm đúng bằng chỗ nước bạn vừa đổ. Màng nước trong cốc là chất lỏng thứ nhất, nước tráng là chất lỏng thứ hai, và chất màu thích hai bên như nhau. Vậy $D = 1$, và màng nước giữ vai của $V_1$. F2 gọi đó là định luật tráng (@law:mak-rinse).

::: example ex:pre-rinse (Câu dự đoán)
Mỗi lần có 2 mL ở lại. Màu đỏ còn bao nhiêu sau một lần tráng với 30 mL, và sau ba lần với 10 mL?

- Một lần tráng: $2/(2 + 30) = 0{,}0625$, tức là 6,3 phần trăm.
- Ba lần tráng: $\left(2/(2 + 10)\right)^3 = (1/6)^3 = 0{,}0046$, tức là 0,46 phần trăm.

Cách thứ hai tốt hơn, gấp $0{,}0625/0{,}0046 = 13{,}5$ lần.
:::

::: figure fig:pre-rinse {fig=a3-12-rinse-is-the-same width=1}
Một cốc được tráng một lần với 30 mL, cốc kia ba lần với 10 mL. Màu đỏ là phần đã ở lại. Một mô hình.
:::

Bạn đoán gần đến đâu? Phần lớn mọi người nói gấp 3 lần, vì tráng ba lần. Nhưng các phần còn lại *nhân với nhau*. Vì sao ở đây lợi hơn nhiều đến thế so với X và B? Ở đó $x$ là 1,5, còn ở đây là $30/2 = 15$. Khi một lần tráng lấy đi được nhiều thì đáng công làm lại.

*Vậy khi nào cái cốc sạch?* Không bao giờ sạch hoàn toàn. Sau mỗi lần tráng còn một phần sáu của lần trước. Câu hỏi hay hơn là: *sạch để làm gì?* Để uống thì rửa một lần là quá đủ. Với một cây kim vừa chạm vào mẫu đặc và sắp chạm vào mẫu loãng thì chưa đủ (@sec:pre-last-sample).

Phép tính này có một điều kiện, nằm ở chữ "trộn lẫn". Nếu nước sạch chảy xuống ở giữa cốc và không chạm đến màng nước trên thành thì trong công thức không còn gì đúng nữa. Vậy một phút dưới vòi nước chảy là một lần tráng, và là một lần tráng tồi, nếu nước không trộn với màng nước.

::: check chk:pre-left-behind
1. @fig:pre-check-left vẽ ba đường cong cho 50 mL nước và các phần 10 mL. Đường nào ứng với $D = 5$?
2. Một chất có $D = 5$ còn lại bao nhiêu sau hai phần 10 mL?
3. Một người bạn nói: "Tớ lắc phần thứ nhất một giờ thay vì một phút, thế là khỏi cần phần thứ hai." Bạn nói gì với bạn ấy?
:::

::: figure fig:pre-check-left {fig=a3-12-check-left-behind width=0.9}
Dùng cho @chk:pre-left-behind. Lượng còn lại trong 50 mL nước sau mỗi phần 10 mL B tiếp theo, cho ba chất. Số liệu do tính toán.
:::
