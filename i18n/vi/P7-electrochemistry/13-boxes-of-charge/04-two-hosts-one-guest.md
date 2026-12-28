---
title: Hai chất chủ, một vị khách
source: content/P7-electrochemistry/13-boxes-of-charge/04-two-hosts-one-guest.md
source_hash: 0f1ed9ac
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong ắc quy chì, cả hai phía biến thành thứ mới. Trong pin lithium-ion thì không có gì biến thành gì cả. Một lithium rời chất rắn này và dọn sang chất rắn kia, còn electron đi vòng bên ngoài. Tập E1 đi theo hai kẻ lữ hành ấy bằng một thanh trượt (@fig:led-commuting-ions). Ở đây chúng ta hỏi một câu mới: điều gì quyết định *điện áp* của một pin như thế, và vì sao có pin giữ nguyên được nó, còn có pin để nó giảm dần?

## Điện áp của một ngôi nhà đầy khách {#sec:pwr-host-voltage}

Chất rắn nhận khách vào là một [chất chủ]{.idx}. Than chì là một chất như vậy: giữa hai tấm carbon có chỗ cho lithium (@fig:pwr-lithium-between-sheets).

::: figure fig:pwr-lithium-between-sheets {fig=p7-13-lithium-between-sheets width=1 interactive=lithium-between-sheets}
Lithium giữa hai tấm than chì, lúc đầy: cứ sáu nguyên tử carbon có một lithium. Trái: nhìn từ bên cạnh. Phải: nhìn từ trên xuống. Lithium nằm trên tâm của các vòng, và mỗi lithium tránh xa những lithium bên cạnh.
:::

Hãy lấy một mẩu kim loại lithium làm điện cực kia. Khi ấy pin so sánh hai chỗ ở của cùng một nguyên tử, kim loại và chất chủ. Giả sử trong chất chủ, một phần $x$ số phòng đã có khách.

::: derivation der:pwr-host-voltage (Điện áp của một chất chủ) {lean="none: các thế bằng nhau lúc nghỉ, cùng với mô hình dung dịch chính quy của Tập P3"}
*Một lithium dọn nhà* từ kim loại vào chất chủ, và một electron đi vòng. Lúc nghỉ, chênh lệch giá của nguyên tử ở hai chỗ được số vôn cân lại:
$$ FE = \mu_\mathrm{metal} - \mu_\mathrm{host}(x). $$ {#eq:pwr-host-price}

*Mỗi phòng có khách hoặc trống.* Vậy ta có một hỗn hợp gồm khách và phòng trống, và ta dùng được mô hình ở @sec:mix-regular. Độ dốc của $G$ trong mô hình ấy là giá của một vị khách thêm vào @eq:mix-first-slope:
$$ \mu_\mathrm{host} = \mu^* + RT\ln\frac{x}{1-x} + \Omega\,(1 - 2x). $$

*Thay vào,* và gọi phần không đổi là $E^*$:
$$ E = E^* - \frac{RT}{F}\ln\frac{x}{1-x} - \frac{\Omega}{F}\,(1 - 2x). $$ {#eq:pwr-host-voltage}
:::

Bạn đã biết phần đầu của @eq:pwr-host-voltage. Đó là một phương trình Nernst cho các phòng, và nhà càng đầy thì điện áp càng thấp. Phần thứ hai mang sở thích của các vị khách, và dấu của nó quyết định tất cả (@fig:pwr-guests-that-meet):

- $\Omega = 0$: khách không để ý đến nhau. Từ lúc đầy 20 đến 80 phần trăm, điện áp giảm 71 mV.
- $\Omega < 0$: khách tránh nhau. Mỗi vị khách mới lại kém được chào đón hơn, và điện áp giảm nhanh hơn.
- $\Omega > 2RT$, tức 5,0 kJ/mol ở 25 °C: khách thích ngồi gần nhau. Khi ấy đường cong có một cái bướu, và ngôi nhà tách thành khu phòng đầy và khu phòng trống (@der:mix-parting).

::: figure fig:pwr-guests-that-meet {fig=p7-13-guests-that-meet width=1}
Vẫn một chất chủ, với ba kiểu khách. Trên: họ ngồi thế nào khi nhà đầy một nửa. Dưới: điện áp theo @eq:pwr-host-voltage. Ở hình thứ ba, ta không thấy cái bướu vẽ nét đứt: ngôi nhà tách thành hai khu, và đường nằm ngang. Hình tính ra.
:::

## Phẳng hay dốc {#sec:pwr-flat-or-sloping}

Hãy nghĩ về trường hợp thứ ba. Một phần của mỗi hạt đã đầy, một phần còn trống. Khi thêm lithium đến, phần đầy lớn lên. Nhưng *bản thân* hai phần không thay đổi, nên giá của một vị khách cũng không thay đổi. Đây lại là chuyện nước đá trong nước: chừng nào cả hai còn đó thì nhiệt độ đứng yên (@der:ice-equal-potential). Hai chất rắn nằm cạnh nhau cho một điện áp phẳng.

Một phòng thí nghiệm ở Na Uy đã đo ba chất chủ so với kim loại lithium, chậm đến mức mỗi lần làm đầy mất khoảng hai ngày [@flores2026]. @fig:pwr-flat-or-sloping có ba đường cong ấy.

::: figure fig:pwr-flat-or-sloping {fig=p7-13-flat-or-sloping width=1}
Ba chất chủ, được làm đầy chậm ở nhiệt độ phòng. Trên: iron phosphate (sắt phosphate), $\ce{LiFePO4}$, phẳng. Một oxide của nickel, manganese và cobalt (NMC), dốc. Dưới: than chì, có những bậc nhỏ, ở gần kim loại lithium. Phần đã đầy được đếm từ điện tích của lượt đo, không phải từ tổng số phòng. Số liệu: Flores và những người khác, 2026, CC BY 4.0 [@flores2026]; chu kì thứ ba, chúng tôi đã bớt điểm cho thưa.
:::

*Iron phosphate* chỉ đổi 14 mV từ 5 đến 90 phần trăm. Trong nó có hai chất rắn nằm cạnh nhau, một chất có lithium và một chất không có.

*Oxide* giảm 0,33 V từ 20 đến 80 phần trăm. Như thế gần gấp năm lần mức giảm với những vị khách không để ý đến nhau. Trong mô hình của chúng ta, $\Omega$ sẽ vào khoảng −21 kJ/mol. Hãy coi con số này chỉ là một hình ảnh. Trong lúc đầy lên, oxide còn thay đổi các electron của chính nó, mà mô hình không biết gì về chuyện ấy.

*Than chì* làm cả hai. Nó có những đoạn phẳng, và giữa chúng là các bậc nhỏ. Ở mỗi bậc, nó đổi từ cách xếp này của tấm đầy và tấm trống sang cách xếp tiếp theo.

Phẳng có tốt hơn không? Bóng đèn hay động cơ thì thích điện áp phẳng. Nhưng hãy thử tìm xem pin còn đầy bao nhiêu. Từ 20 đến 80 phần trăm, vôn kế không thấy gì, và mạch điện tử phải đếm điện tích [@wikipedialfp2026]. Pin có đường dốc thì tự nói cho bạn biết tình trạng của nó.

## Một pin, hai đường cong {#sec:pwr-two-curves}

Không pin nào trong điện thoại có kim loại lithium ở trong. Nó có hai chất chủ, và điện áp của nó là hiệu của hai đường cong. Khi chất chủ này đầy lên thì chất chủ kia vơi đi.

::: example ex:pwr-two-hosts (Điện áp của một pin từ hai nửa pin)
Oxide và than chì của @fig:pwr-flat-or-sloping cùng nhau cho điện áp bao nhiêu?

*Đầy một nửa.* So với lithium, oxide có 3,805 V và than chì có 0,100 V. Lithium của cái thước được rút gọn: $3{,}805 - 0{,}100 = \qty{3.70}{V}$.

*Sạc gần đầy.* Than chì đầy 90 phần trăm với 0,061 V, còn oxide chỉ đầy 10 phần trăm với 4,149 V: cùng nhau là 4,09 V.

*Gần cạn.* Bây giờ than chì có 0,190 V và oxide 3,649 V: cùng nhau là 3,46 V.

*Với iron phosphate* lúc một nửa: $3{,}40 - 0{,}10 = \qty{3.3}{V}$, gần như ở mọi chỗ.
:::

Đó là những con số bạn thấy ghi trên pin: 3,7 V trên loại này và 3,2 hoặc 3,3 V trên loại kia.

::: figure fig:pwr-one-cell-two-curves {fig=p7-13-one-cell-two-curves width=1}
Điện áp của một pin là khoảng cách giữa hai đường cong. Trên: oxide, đọc từ phải sang trái, vì nó vơi đi trong lúc than chì đầy lên. Dưới: than chì. Các mũi tên là những điện áp của @ex:pwr-two-hosts. Số liệu như ở @fig:pwr-flat-or-sloping.
:::

Nhà sản xuất còn phải quyết định cho vào bao nhiêu mỗi chất chủ. @fig:pwr-one-cell-two-curves giả sử rằng cả hai đầy vừa khớp với nhau. Nếu than chì có quá ít phòng, những lithium cuối cùng không tìm được phòng nào. Nếu nó có quá nhiều, bạn mang theo carbon mà chẳng được gì.

## Sao không dùng kim loại? {#sec:pwr-no-metal}

Bây giờ đến câu hỏi về khách sạn. Tính trên mỗi gam, kim loại lithium giữ được điện tích gấp mười lần than chì. Nó còn cho thêm 0,1 V. Vậy mang carbon theo làm gì?

Chất chủ có những phòng cố định. Kim loại thì không, nên mỗi nguyên tử mới đậu xuống nơi dòng điện đưa nó đến. Một mỏm nhỏ ở gần phía bên kia hơn, và nó nhận được nhiều hơn các chỗ bên cạnh (@fig:pwr-why-no-lithium-metal). Vậy là nó mọc lên, và rồi nhận được nhiều hơn nữa. Sau nhiều lần sạc có những cái kim, và một cái kim có thể xuyên qua bức tường. Khi ấy hai phía chạm nhau, và toàn bộ năng lượng thành nhiệt ở một chỗ. Đó là đoản mạch ngay bên trong pin, và chất chủ bằng carbon chính là lối thoát [@nobelchemistry2019background].

::: figure fig:pwr-why-no-lithium-metal {fig=p7-13-why-no-lithium-metal width=1}
Trái: lithium đậu xuống thành kim loại. Một mỏm nhận được nhiều hơn chỗ phẳng, và nó mọc về phía bức tường. Phải: một chất chủ. Mỗi vị khách có một phòng, và mặt ngoài vẫn như cũ. Hình phác.
:::

Vậy than chì lấy khối lượng để mua sự an toàn. Nhưng hãy xem tấm đệm mỏng đến đâu. Than chì đầy chỉ nằm cao hơn kim loại lithium khoảng 0,1 V. Hãy sạc nhanh, và các phần mất của @law:pwr-three-losses chen vào: riêng việc bước qua vào than chì đã có thể ăn hết 0,1 V. Khi ấy kim loại là chỗ ở dễ hơn, và nó hình thành ngay trên mặt carbon. Trời lạnh thì mọi bước đều chậm hơn, và tấm đệm hết sớm hơn, ở dòng điện nhỏ hơn. Vì thế không được sạc điện thoại giữa trời băng giá [@usfabattery2026], và vì thế ô tô sạc chậm lại khi bộ pin gần đầy.

Mạch điện tử của bộ pin biết các con số ấy. Đó là thêm một lí do để giao pin cho nó: ở nhà không ai sạc một viên pin lithium trần, và không ai mở pin ra (@pit:led-never-open).

::: check chk:two-hosts-one-guest
1. Một chất chủ có những vị khách thích ngồi gần nhau. Điện áp của nó phẳng hay dốc? Hãy nêu lí do trong một câu.
2. Một pin iron phosphate chỉ 3,3 V. Nó còn đầy bao nhiêu?
3. Hãy dùng các con số của @ex:pwr-two-hosts. Một pin gồm NMC và iron phosphate, cả hai đầy một nửa, có điện áp bao nhiêu? Bạn có mua nó không?
4. Vì sao điện áp của oxide giảm khi lithium đi *vào*, còn điện áp của pin giảm khi lithium đi *ra* khỏi than chì?
:::
