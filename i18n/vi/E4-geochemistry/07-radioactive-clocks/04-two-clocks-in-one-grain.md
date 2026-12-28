---
title: Hai chiếc đồng hồ trong một hạt
source: content/E4-geochemistry/07-radioactive-clocks/04-two-clocks-in-one-grain.md
source_hash: "b8afa9aa"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một chỗ cho uranium {#sec:wcl-seat}

Bây giờ hãy trở lại hạt cát của trang đầu. Nó là zircon, $\ce{ZrSiO4}$, và trong đó mỗi ion zirconium nằm giữa tám ion oxide. Một chỗ như thế có kích thước và có điện tích.

::: figure fig:wcl-seat {fig=e4-07-uranium-has-a-seat width=1}
Một chỗ trong zircon và ba ion có thể muốn vào, tất cả vẽ theo cùng một tỉ lệ. Bán kính ứng với tám ion bên cạnh, lấy từ [@shannon1976].
:::

Zirconium có điện tích 4+ và bán kính 84 pm. Uranium, $\ce{U^4+}$, có cùng điện tích và bán kính 100 pm. Nó hơi to, nhưng vẫn vào được. Chì đến dưới dạng $\ce{Pb^2+}$, với 129 pm và chỉ một nửa điện tích. Nó ở lại bên ngoài.

Vì vậy trong một hạt zircon có uranium, từ mười phần trên một triệu đến một phần trên một trăm theo khối lượng [@wikipediazircon2026]. Và nó hầu như không có chì của riêng mình. Đây là trường hợp dễ dãi ở Tập P10 (@sec:old-guest-list): nửa dưới của chiếc đồng hồ cát đã rỗng. Người ta còn kiểm tra được điều đó. Chì thường luôn mang theo một ít chì-204, mà không phân rã nào sinh ra chì-204. Chỗ nào không có chì-204 thì cũng đã không có chì thường.

::: definition def:wcl-uranium-lead-dating (Định tuổi uranium-chì) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Định tuổi uranium-chì** là tìm tuổi của một khoáng vật bằng hai chiếc đồng hồ cùng lúc: uranium-238 với chì-206, và uranium-235 với chì-207. Rồi người ta so hai tuổi với nhau.
:::

## Hai nguyên tử mẹ, hai tuổi {#sec:wcl-two-mothers}

Giữa uranium và chì là một chuỗi dài những nuclit sống ngắn (@def:clk-decay-chain). Sau vài triệu năm, chúng không còn đáng kể nữa, và mỗi chiếc đồng hồ chạy theo bước đầu chậm chạp của nó:
$$ \frac{{}^{206}\mathrm{Pb}}{{}^{238}\mathrm{U}} = e^{\lambda_{238} t} - 1, \qquad \frac{{}^{207}\mathrm{Pb}}{{}^{235}\mathrm{U}} = e^{\lambda_{235} t} - 1. $$ {#eq:wcl-two-clocks}

Đây là @eq:wcl-line không có số hạng đầu. Hai chu kì bán rã là 4468 và 704 triệu năm, nên một chiếc đồng hồ chạy nhanh hơn chiếc kia sáu lần.

::: example ex:wcl-two-clocks (Một hạt, hai tuổi)
Một hạt lớn lên cách đây 2,50 Ga và từ đó vẫn kín. Nó có những tỉ số nào, và chúng nói gì nếu cách đây không lâu hạt mất 30 phần trăm chì?

*Kín.* $\lambda_{238} = \ln 2/4{,}468 = 0{,}1551$ và $\lambda_{235} = \ln 2/0{,}704 = 0{,}9846$, cả hai tính cho một tỉ năm. Các tỉ số là $e^{0{,}1551 \times 2{,}50} - 1 = 0{,}474$ và $e^{0{,}9846 \times 2{,}50} - 1 = 10{,}7$. Cả hai tuổi đều là 2,50 Ga.

*Sau khi mất chì.* Chì-206 và chì-207 là cùng một nguyên tố, và chúng ra đi theo cùng một phần. Các tỉ số là $0{,}7 \times 0{,}474 = 0{,}332$ và $0{,}7 \times 10{,}72 = 7{,}51$. Chiếc đồng hồ thứ nhất chỉ $\ln(1{,}332)/0{,}1551 = 1{,}85$ Ga. Chiếc thứ hai chỉ $\ln(8{,}51)/0{,}9846 = 2{,}17$ Ga.

*Nhìn lại.* Hai chiếc đồng hồ chênh nhau hơn 300 triệu năm. Cả hai đều chỉ quá trẻ, và chiếc chậm lệch nhiều hơn.
:::

::: figure fig:wcl-two-clocks {fig=e4-07-two-clocks-agree width=1 interactive=two-clocks-agree}
Tuổi mà hai chiếc đồng hồ chỉ, theo tuổi thật của hạt. Hạt kín: cả hai nằm trên đường chéo. Sau khi mất 30 phần trăm chì vào hôm nay: cả hai nằm thấp hơn, và chúng tách nhau ra. Trên màn hình, một con trượt đổi tuổi thật, con trượt kia đổi phần chì mất đi. Đây là một mô hình.
:::

## Khi chúng hợp nhau, và khi không {#sec:wcl-disagree}

Vì sao chiếc đồng hồ chậm chịu thiệt nhiều hơn? Tỉ số của đồng hồ chậm tăng gần như đều. Bớt đi 30 phần trăm của nó thì bạn lùi lại gần 30 phần trăm thời gian. Tỉ số của đồng hồ nhanh thì dốc đứng lên ở gần cuối, vì nguyên tử mẹ của nó gần cạn mà lại đứng ở mẫu số. Ở đó, chỉ cần lùi lại một đoạn thời gian ngắn là tỉ số đã nhỏ đi 30 phần trăm.

::: figure fig:wcl-lead-that-left {fig=e4-07-lead-that-left width=1}
Hai chiếc đồng hồ của một hạt 2,50 Ga chỉ gì khi 0, 10 hoặc 30 phần trăm chì vừa rời khỏi hạt. Tính từ @eq:wcl-two-clocks.
:::

Đó là ích lợi của hai chiếc đồng hồ trong một hạt. *Khi chúng hợp nhau, hầu như không có cách nào để cả hai cùng sai một lượng như nhau.* Chu kì bán rã của mỗi chiếc được đo riêng, không chiếc nào được suy ra từ chiếc kia. Khi chúng không hợp nhau, hạt cho bạn biết hai điều: đã có chuyện xảy ra với nó, và nó già hơn cả hai tuổi ấy.

Làm sao tìm lại tuổi thật dù đã mất chì, bạn đã thấy ở Tập P10 (@sec:old-line-of-agreement). Tập E10 đi tiếp từ đó. Ở đây, một quy tắc là đủ: *đừng tin hạt nào có hai chiếc đồng hồ không hợp nhau.*

## Một hạt cũng có vòng {#sec:wcl-rings}

Một hạt zircon không phải lúc nào cũng là một tinh thể duy nhất. Một hạt có thể rơi vào một khối nóng chảy mới và lớn tiếp ở đó. Khi ấy nó có một cái lõi già và một lớp vành trẻ, như một cái cây có hai mùa hè. Nung cả hạt rồi đo gộp một lần, bạn được một số trung bình không phải là tuổi của cái gì cả.

::: figure fig:wcl-rings {fig=e4-07-zircon-with-rings width=1}
Một hạt zircon đã cắt và đánh bóng. Một chùm tia hẹp lấy ion từ một chỗ nhỏ, nhờ thế lõi và vành có tuổi riêng. Vẽ theo một hạt có lõi 4374 Ma và vành khoảng 3400 Ma [@kusiak2023].
:::

Vì vậy các phòng thí nghiệm cắt hạt, đánh bóng nó và tìm các vòng. Rồi một chùm ion hẹp đánh bật nguyên tử ra khỏi một đốm nhỏ, và một máy khối phổ đếm chúng. Bằng cách ấy, một hạt của dãy Jack Hills cho một cái lõi 4374 Ma và một lớp vành khoảng 3400 Ma [@kusiak2023]. Hai sự kiện được ghi trong một hạt cát.

Ngay cả quy tắc hai chiếc đồng hồ cũng có kẽ hở. Chì có thể dịch chuyển bên trong một hạt mà không rời khỏi hạt. Có lần, một đốm trong một hạt của dãy Jack Hills cho 4463 Ma, và hai chiếc đồng hồ hợp nhau. Đó đã có thể là hạt già nhất. Khi xem lại, người ta thấy chì đã tụ lại dưới chùm tia, còn hạt chỉ khoảng 4300 Ma [@kusiak2023]. Vì thế người cẩn thận đo nhiều đốm trong một hạt, và nhiều hạt, rồi mới nói đến một kỉ lục.

::: figure fig:wcl-check-agree {fig=e4-07-check-do-they-agree width=1}
Dùng cho phần tự kiểm tra bên dưới. Ba hạt với hai tỉ số của mỗi hạt.
:::

::: check chk:wcl-do-they-agree
1. Tính cả hai tuổi cho mỗi hạt trong @fig:wcl-check-agree. Hạt nào vẫn kín, và hạt nào đã mất chì?
2. Một trong hai hạt kín lấy từ một hòn đá mà có người gọi là "1,5 Ga tuổi". Đó là hạt nào?
3. Với hạt đã mất chì: nó già hơn hay trẻ hơn hai tuổi của nó?
:::
