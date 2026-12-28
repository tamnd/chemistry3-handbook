---
title: Ánh sáng mặt trời làm việc đó
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/03-sunlight-does-it.md
source_hash: af34d8d9
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước và oxygen ở trong người ta. Thứ thứ ba đến từ bên ngoài, và chỉ da gặp nó. Một photon làm được gì với một chữ? Có thể bạn nghĩ rằng nó làm đứt một liên kết, như búa đập vỡ một cái cốc. Thực ra nó tạo ra hai liên kết mới.

## Một photon có đủ không? {#sec:dmg-one-photon}

Hãy bắt đầu với các năng lượng. Một photon có năng lượng $E = hc/\lambda$ (@eq:lin-photon), và cho một mol photon thì ta nhân với $N_\mathrm{A}$.

::: example ex:dmg-light-and-bond (Ánh sáng so với liên kết)
Với ánh sáng $\qty{260}{nm}$, nơi DNA hấp thụ ánh sáng tốt nhất,
$$ E = \frac{\qty{6.626e-34}{J.s} \times \qty{2.998e8}{m/s}}{\qty{260e-9}{m}} \times \qty{6.022e23}{mol^{-1}} = \qty{460}{kJ/mol} . $$
Cùng cách ấy cho 386 kJ/mol ở 310 nm và 266 kJ/mol cho ánh sáng xanh dương 450 nm. Một liên kết đơn giữa hai nguyên tử carbon giữ với khoảng 350 kJ/mol (@def:bon-bond-energy).

Vậy xét về năng lượng, một photon 310 nm có thể làm đứt một liên kết như thế, còn một photon 450 nm thì không. Ranh giới nằm ở 342 nm.
:::

::: figure fig:dmg-photon-bond {fig=b3-05-photon-against-bond width=1}
Các photon và một liên kết trên cùng một trục. Ánh sáng tím và xanh dương nằm bên trái của liên kết giữa hai nguyên tử carbon, còn ánh sáng tử ngoại nằm bên phải. Các giá trị được tính ra.
:::

Nhưng năng lượng chỉ là câu hỏi thứ nhất trong hai câu. Câu thứ hai là: *chữ có hấp thụ photon ấy không?* Một photon bay xuyên qua thì chẳng làm gì, dù nó mang theo bao nhiêu. Các chữ của DNA hấp thụ ánh sáng mạnh ở 260 nm, yếu ở 300 nm và gần như không hấp thụ ở trên 330 nm. Vậy ánh sáng xanh dương thất bại hai lần. Nó quá yếu, và không ai nhận nó.

## Hai thành một {#sec:dmg-two-become-one}

Một chữ T đã nhận một photon thì không vỡ. Một electron của nó được nâng lên, và liên kết đôi C5=C6 trong chốc lát không còn là liên kết đôi thật sự. Bên dưới nó là một chữ láng giềng. Nếu chữ này cũng là T, hoặc là C, thì liên kết đôi của nó nằm song song ở cách đó vài ångström. Hai chữ nối vào nhau. Hai liên kết đôi mất đi, và hai liên kết đơn xuất hiện.

::: figure fig:dmg-two-t {fig=b3-05-two-t-joined width=1}
Hai chữ T cạnh nhau trên một mạch, và cái khối mà ánh sáng làm ra từ chúng. Một vòng bốn nguyên tử carbon buộc chúng lại: C5 với C5 và C6 với C6.
:::

::: definition def:dmg-pyrimidine-dimer (Dimer pyrimidine) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Dimer pyrimidine** là một đôi pyrimidine cạnh nhau trên một mạch đã bị ánh sáng nối lại bằng những liên kết mới. Phần lớn đó là hai T, bị buộc bằng một vòng bốn nguyên tử carbon.
:::

Không có gì đến và không có gì rời đi. Khối có công thức của hai T. Việc này cũng nhanh: trong một mạch chỉ có T, nó mất khoảng một picôgiây [@wikipediapyrimidinedimer2026]. Trong khoảnh khắc ấy các chữ hầu như chưa kịp nhúc nhích. Vì vậy chỉ những chữ cạnh nhau nào đang nằm đúng thế khi photon đến thì mới nối. Phần lớn thời gian chúng không nằm đúng thế. Trong một mạch như vậy, cứ một trăm photon được hấp thụ thì năm photon tạo ra một khối, còn trong DNA lấy từ tế bào thì khoảng một trong một nghìn. Phần năng lượng còn lại kết thúc thành nhiệt.

Hai liên kết đôi như thế không tạo thành vòng này nếu bạn chỉ làm ấm chúng. Có ánh sáng thì chúng tạo được. Vì sao như vậy là một câu hỏi về các orbital, và tập P9 trả lời nó.

::: figure fig:dmg-turn-kink {fig=b3-05-turn-the-kink width=1 interactive=turn-the-kink}
Chuỗi xoắn của bản ghi 1TTD với một khối hai T màu đỏ. Mặt phẳng của hai T lệch nhau 28°. Hai T cạnh nhau trên mạch kia lệch nhau 10°. Tính từ bản ghi [@pdb1ttd].
:::

Hãy xoay nó trong @fig:dmg-turn-kink. Trong một chuỗi xoắn lành, các chữ nằm lên nhau như những đồng xu trong một cuộn. Hai chữ của khối thì không thể. Một vòng bốn nguyên tử carbon không nằm phẳng được để chiều lòng hai vòng sáu cạnh, và chữ này nghiêng tựa vào chữ kia. Cả hai vẫn đứng đối diện A của mình, hơi lệch lạc. Khi một cỗ máy sao chép đến chỗ cái khối, nó gặp rắc rối. Cái lỗ của nó làm cho mỗi lần một chữ, còn ở đây có hai chữ đến cùng nhau mà không rời được. Nó dừng lại, hoặc một cỗ máy thô hơn làm thay và đoán mò.

## Ánh sáng gặp gì dọc đường {#sec:dmg-light-on-its-way}

Mặt trời gửi đi ánh sáng tử ngoại đủ mọi bước sóng. Phần nào trong đó đến được một chữ?

::: figure fig:dmg-air-and-skin {fig=b3-05-light-through-air-and-skin width=1}
Ánh sáng của ba bước sóng đi được bao xa trên đường từ mặt trời đến da. Các thanh là một hình vẽ chứ không phải một phép đo.
:::

*260 nm.* Ánh sáng này sẽ gây tổn thương nhiều nhất, và không chút nào của nó đến được mặt đất. Oxygen và ozone ở trên cao trong không khí giữ lại tất cả [@wikipediaultraviolet2026]. Ở tập E2, bạn đã gặp tầng khí làm việc ấy (@sec:ozn-hill).

*310 nm.* Ozone giữ lại phần lớn nhưng không giữ hết. Đây là khung cửa hẹp nơi ánh sáng mặt trời và DNA chồng lên nhau. Ánh sáng này dừng ở lớp ngoài của da.

*340 nm và dài hơn.* Nó xuyên qua không khí gần như nguyên vẹn và đi sâu hơn vào da. DNA hầu như không hấp thụ nó. Nó cũng làm ra một số khối, nhưng với hiệu suất nhỏ hơn nhiều [@wikipediapyrimidinedimer2026].

Vậy mùa hè thì nên làm gì? Đó là câu hỏi dành cho bác sĩ và cho cơ quan y tế của nước bạn, và họ trả lời nó. Cuốn sách này thì không.

::: check chk:dmg-window-glass
::: figure fig:dmg-check-window {fig=b3-05-check-window-glass width=1}
Ba đường cong, mỗi đường có thang riêng: thứ mà DNA hấp thụ, thứ mà ánh sáng mặt trời mang đến mặt đất, và thứ mà kính cửa sổ cho đi qua. Hình dạng các đường đã được đơn giản hoá.
:::

1. Trong @fig:dmg-check-window, đường nào thuộc về DNA, đường nào thuộc về ánh sáng mặt trời và đường nào thuộc về kính?
2. Ở phần nào của trục thì ánh sáng mặt trời mới có thể làm ra một khối?
3. Có người nói: "Sau cửa sổ thì không có ánh sáng tử ngoại nào đến được bạn." Đường cong nói gì?
:::
