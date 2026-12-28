---
title: Hai chiếc đồng hồ trong một tinh thể
source: content/P10-nuclear-and-radiochemistry/07-reading-old-things/05-two-clocks-in-one-crystal.md
source_hash: 6ce6a8fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau 50 000 năm, carbon phóng xạ im lặng. Một khối granite có thể già gấp mười nghìn lần. Ở đó bạn dùng được gì? Bạn cần một hạt nhân mẹ phân rã đủ chậm. Bạn cần một thứ bắt đầu giữ nó từ một thời điểm rõ ràng. Và bạn cần một cách để biết thứ ấy có đánh mất gì không. Một tinh thể nhỏ và cứng cho cả ba.

## Danh sách khách mời chỉ có một cái tên {#sec:old-guest-list}

Zircon là zirconium silicate, $\ce{ZrSiO4}$. Nó mọc trong những khối đá nóng chảy đang nguội, thường thành các hạt không dài hơn bề ngang của một sợi tóc. Một ion zirconium trong đó có điện tích 4+ và một kích thước nhất định. Một ion uranium (urani), cũng 4+, lớn hơn một chút, nhưng vẫn vừa. Một ion chì có điện tích 2+ và lớn hơn nhiều. Nó không vào được (@fig:old-zircon-takes-uranium).

::: figure fig:old-zircon-takes-uranium {fig=p10-07-zircon-takes-uranium width=1}
Một tinh thể zircon đang lớn. Đây đó uranium chiếm một chỗ của zirconium. Chì ở lại trong khối nóng chảy. Vậy mọi nguyên tử chì về sau tìm thấy bên trong đều được tạo ra bên trong.
:::

Vậy tinh thể bắt đầu với một ít uranium và không có chì [@wikipediauraniumlead2026]. Uranium phân rã qua một chuỗi dài nhiều bước, và ở cuối chuỗi là chì, vốn bền. Các bước ở giữa đều ngắn so với bước đầu. Sau vài triệu năm, ở mỗi bước ra bao nhiêu thì vào bấy nhiêu, và ta có thể viết gọn là "uranium biến thành chì". @sec:clk-staircase đi xuống chuỗi này từng bước một.

*Tìm thấy chì trong một hạt zircon là chuyện lạ, như thấy một người tuyết trong nhà kính khoá cửa.* Nó không thể đã vào đó dưới dạng chì.

## Tuổi từ con và mẹ {#sec:old-daughter-and-mother}

Carbon phóng xạ cần biết lượng lúc đầu. Ở đây không ai biết lúc đầu có bao nhiêu uranium. Chúng ta có cần biết không?

::: derivation der:old-daughter-to-mother (Tuổi từ một tỉ số) {lean="none: đại số với một mô hình phân rã"}
Gọi $M$ là số hạt nhân mẹ hiện nay và $D$ là số hạt nhân con hiện nay. Mỗi hạt con trước kia là một hạt mẹ. Nếu không có gì thoát ra, thì số lúc đầu là
$$ N_0 = M + D . $$
Theo định luật phân rã, $M = N_0\,\mathrm e^{-\lambda t}$. Vậy
$$ \frac{M+D}{M} = \mathrm e^{\lambda t}, \qquad\text{và từ đó}\qquad 1+\frac DM = \mathrm e^{\lambda t} . $$
Hãy lấy lôgarit:
$$ t = \frac1\lambda\,\ln\!\left(1+\frac DM\right) . $$ {#eq:old-daughter-to-mother}
Lượng lúc đầu không biết đã biến mất. Cả hai con số đều đếm được ngày nay, trong cùng một tinh thể.
:::

Hãy kiểm tra bằng một trường hợp đơn giản. Khi số con bằng số mẹ thì $D/M = 1$, và $t = \ln 2/\lambda$. Đó là một chu kì bán rã, đúng như phải thế. *Con nhớ điều mà mẹ đã quên.*

## Hai chiếc đồng hồ chung một cánh cửa {#sec:old-two-clocks-one-door}

Uranium có hai loại, và mỗi loại có chuỗi riêng.

| Mẹ | Con cuối cùng | Chu kì bán rã |
| :--- | :--- | ---: |
| uranium-238 | chì-206 | 4468 triệu năm |
| uranium-235 | chì-207 | 704 triệu năm |

Hạt zircon nào cũng có cả hai loại, vì tinh thể không phân biệt được chúng. Vậy có hai chiếc đồng hồ cát đứng cạnh nhau, một chiếc chậm và một chiếc nhanh. Chúng được lật ngược vào cùng một lúc.

::: figure fig:old-two-hourglasses {fig=p10-07-two-hourglasses width=1}
Số hạt nhân con ứng với mỗi hạt nhân mẹ, cho cả hai đồng hồ, theo thời gian kể từ khi tinh thể mọc. Trục trái dành cho đồng hồ chậm, trục phải cho đồng hồ nhanh. Mô hình.
:::

::: example ex:old-zircon (Một tinh thể, hai tuổi)
*Câu hỏi.* Trong một hạt zircon tự nghĩ ra, ứng với mỗi nguyên tử uranium-238 có 0,500 nguyên tử chì-206, và ứng với mỗi nguyên tử uranium-235 có 12,11 nguyên tử chì-207. Nó bao nhiêu tuổi?

*Đồng hồ chậm.* $\tau = 4468/\ln 2 = 6446$ triệu năm, vậy $t = 6446\ln 1{,}500 = 2614$ triệu năm.

*Đồng hồ nhanh.* $\tau = 704/\ln 2 = 1015{,}7$ triệu năm, vậy $t = 1015{,}7\ln 13{,}11 = 2614$ triệu năm.

*Nhìn lại.* Hai tỉ số ấy chẳng có gì chung. Một số là một nửa, số kia là mười hai. Hai chu kì bán rã được đo trong phòng thí nghiệm, riêng từng cái. Vậy mà cùng một tuổi hiện ra hai lần. *Một tinh thể đã đánh mất thứ gì thì khó mà tình cờ làm được điều này.*
:::

Còn nếu nó đã đánh mất gì đó? Uranium phóng ra các hạt alpha, và mỗi hạt làm hỏng mạng tinh thể một chút. Sau một thời gian dài, một hạt zircon già đầy những vết thương nhỏ, và chì nằm trong đó không vững. Nhiệt, nước hay một vết nứt có thể để một phần chì thoát ra. Giả sử hôm nay một phần mười của toàn bộ chì ra đi. Đó là một phần mười của cả hai loại, vì hoá học hầu như không thấy sự khác nhau giữa chì-206 và chì-207. Khi ấy các tỉ số là 0,450 và 10,90, và hai đồng hồ nói 2395 và 2515 triệu năm.

*Chúng không khớp nhau, và đó là tin tốt.* Một chiếc đồng hồ thủng thì nói dối, mà bạn không nhận ra. Hai chiếc đồng hồ có tốc độ khác nhau và cùng một lỗ thủng thì nói hai lời dối khác nhau. Bạn thấy ngay là có gì đó không ổn.

## Đường của sự đồng thuận {#sec:old-line-of-agreement}

Vẽ cả hai tỉ số trong cùng một hình thì rất đáng công. Hãy lấy tỉ số của đồng hồ nhanh theo chiều sang phải và tỉ số của đồng hồ chậm theo chiều lên trên. Mỗi tuổi ứng với một điểm, và tất cả các điểm hợp thành một đường cong. Nó tên là *concordia*, từ tiếng Latinh nghĩa là sự đồng thuận.

::: figure fig:old-line-of-agreement {fig=p10-07-line-of-agreement width=1 interactive=old-line-of-agreement}
Cả hai tỉ số trong cùng một hình. Một tinh thể không mất gì nằm trên đường cong, ở đúng tuổi của nó, tính bằng tỉ năm. Một tinh thể đã mất chì nằm dưới đường ấy. Trên màn hình, một thanh trượt cho chì thoát ra. Mô hình.
:::

Bây giờ chì bị mất. Nếu một phần ba thoát ra, cả hai tỉ số đều giảm một phần ba. Điểm ấy đi thẳng về phía góc, nơi cả hai bằng không. Nó rời đường cong và nằm xuống phía dưới.

Điều này tặng bạn một món quà. *Hướng của đường thẳng không đổi khi mất chì.* Vậy hãy kẻ một đường từ góc qua điểm hỏng của bạn, và đi tiếp cho đến khi nó gặp đường cong. Tuổi thật đứng ở đó, bất chấp phần đã mất. Cách này đúng nếu chì thoát ra cách đây không lâu, và ra cùng một lượt. Sau một lần mất từ thời xa xưa, các đồng hồ vẫn chạy tiếp, và đường thẳng xuất phát từ một điểm khác của đường cong, ở thời điểm mất. Nhiều tinh thể của cùng một khối đá, mỗi hạt mất một phần khác nhau, sẽ nằm trên một đường thẳng. Đầu trên của nó là lúc các tinh thể ra đời [@wikipediauraniumlead2026]. Người ta làm việc với nó ra sao thì Tập E10 sẽ kể.

Người làm hoá học cũng có thể giúp tinh thể từ trước. Những phần đã hỏng dễ tan hơn những phần còn lành. Vì vậy phòng thí nghiệm lấy bỏ lớp vỏ xấu và chỉ đo phần còn lại. Một mẩu đã giữ được chì của mình cho hai chiếc đồng hồ khớp nhau.

::: check chk:clocks-in-a-crystal
1. Bốn tinh thể được vẽ trong @fig:old-check-agree-or-not. Bạn tin được tinh thể nào, và chúng bao nhiêu tuổi? Tinh thể nào đã mất chì? Có một tinh thể làm một điều mà sự mất chì không giải thích được. Đó là tinh thể nào, và có thể đã xảy ra chuyện gì?
2. Trong một hạt zircon, tỉ số của chì-206 với uranium-238 là 1. Theo đồng hồ này nó bao nhiêu tuổi? Vì sao bạn biết ngay là có gì đó không ổn?
3. Vì sao hai chiếc đồng hồ có hai cánh cửa *khác nhau*, chẳng hạn uranium trong một hạt zircon và kali trong một miếng mica của cùng khối granite, lại kể được còn nhiều hơn hai chiếc trong một tinh thể?
:::

::: figure fig:old-check-agree-or-not {fig=p10-07-check-agree-or-not width=1}
Bốn tinh thể tự nghĩ ra W, X, Y và Z, cùng đường của sự đồng thuận.
:::
