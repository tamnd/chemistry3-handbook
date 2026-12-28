---
title: Bề rộng, hỗn hợp, thuỷ tinh
source: content/M2-solid-state-chemistry/05-reading-a-structure/05-width-mixture-glass.md
source_hash: 1d2c1edf
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, một vạch có chỗ đứng và có cường độ. Nó còn có bề rộng. Và một thứ bột thật có thể chứa hai chất rắn, hoặc chứa một chất rắn chẳng có vạch nào.

## Ít mặt phẳng, vạch rộng {#sec:pdr-few-planes}

Vì sao một vạch lại hẹp? Hãy nghĩ đến một hạt có một nghìn mặt phẳng. Xoay nó lệch khỏi góc đúng một chút xíu. Mỗi mặt phẳng bây giờ lệch nhịp một chút xíu với mặt phẳng kế tiếp, và dường như chẳng mất gì. Nhưng các sai lệch cộng dồn lại. Đâu đó sâu trong hạt có một mặt phẳng trễ nửa sóng, và nó triệt tiêu mặt phẳng đầu tiên. Hạt càng nhiều mặt phẳng thì chuyện này đến càng sớm. Vậy hạt to cho vạch hẹp, còn hạt nhỏ cho vạch rộng.

::: derivation der:pdr-width (Vạch của một hạt nhỏ rộng bao nhiêu?) {lean="none: một ước lượng; hằng số 0,9 là con số từ một tổng tính bằng máy"}
Cho hạt có bề dày $L$ theo hướng vuông góc với các mặt phẳng. Ở góc đúng, phần đường dài thêm qua cả hạt là $2L\sin\theta$, một số nguyên sóng. Xoay hạt cho đến khi đoạn này thay đổi một sóng. Khi ấy, mỗi mặt phẳng ở nửa trên có một mặt phẳng ở nửa dưới trễ thêm nửa sóng, và tất cả bị triệt tiêu:
$$ 2L\cos\theta\,\Delta\theta = \lambda \qquad\text{vậy}\qquad 2\Delta\theta = \frac{\lambda}{L\cos\theta}. $$
Đó là góc từ đỉnh cao nhất của pic đến chỗ đầu tiên bằng 0, trên thang $2\theta$. Bề rộng ở nửa độ cao nhỏ hơn góc này một chút, theo thừa số 0,89 với một hạt có các mặt phẳng phiu.
:::

::: law law:pdr-width (Quy tắc Scherrer) {evidence=lab:pdr-salt-and-potash lean="none: một ước lượng; cách suy ra nằm trong khung phía trước"}
Những hạt nhỏ có bề dày $L$ cho các vạch mà toàn bộ bề rộng ở nửa độ cao, trên thang $2\theta$ và tính bằng radian, vào khoảng
$$ \beta \approx \frac{\qty{0.9}{}\,\lambda}{L\cos\theta}. $$ {#eq:pdr-width}
Quy tắc này là một *ước lượng*. Con số 0,9 tuỳ thuộc hình dạng của các hạt.
:::

::: figure fig:pdr-width-and-grain {fig=m2-05-width-and-grain width=1}
Vạch 200 của muối với các hạt có ba cỡ, theo @law:pdr-width. Cả ba được vẽ cao bằng nhau. Mũi tên là toàn bộ bề rộng ở nửa độ cao với hạt 20 nm.
:::

::: example ex:pdr-width (Những hạt 20 nm)
Vạch của muối ở 31,7° rộng bao nhiêu khi các hạt dày 20 nm? Ở đây $\theta = 15{,}85^\circ$ và $\cos\theta = 0{,}962$.
$$ \beta = \frac{\qty{0.9}{} \times \qty{0.15406}{}}{20 \times \qty{0.962}{}} = \qty{0.00721}{}\ \text{rad} = \qty{0.41}{}^\circ. $$
Với 10 nm là 0,83°, và với 100 nm là 0,08°.
:::

Đi cùng quy tắc này có ba lời cảnh báo. Dụng cụ nào cũng có bề rộng của riêng nó. Nếu của bạn là 0,1° thì mọi hạt trên 100 nm đều trông như nhau. Sự biến dạng trong các hạt cũng làm vạch rộng ra, vì có hạt có cạnh lớn hơn hạt khác một chút. Và kết quả là bề dày của một mảnh tán xạ cùng nhịp. Một hạt bạn thấy trong kính hiển vi có thể gồm nhiều mảnh như thế.

## Hai chất trong một thứ bột {#sec:pdr-two-in-one}

Hãy trộn muối với potassium chloride. Giản đồ sẽ ra sao? Hạt nào trả lời cho hạt ấy, nên hai giản đồ nằm chồng lên nhau. Không có vạch mới nào hiện ra, và không vạch nào dời đi.

::: figure fig:pdr-two-in-one-powder {fig=m2-05-two-in-one-powder width=1}
Một hỗn hợp và hai phiếu. Mỗi vạch của hỗn hợp thuộc về một trong hai phiếu. Đường cong là tổng của hai bảng đo được, vậy hỗn hợp này được pha trên giấy.
:::

Phần lớn các giản đồ được dùng như thế trong công việc hằng ngày. Phòng thí nghiệm có một bộ phiếu, mỗi chất rắn một phiếu, ngày nay nằm trong máy tính. Người ta so giản đồ với các phiếu. Một chất rắn *có* trong thứ bột khi mọi vạch mạnh của nó có mặt, ở đúng chỗ. Khi còn thừa vạch thì cần thêm một phiếu nữa.

Có đọc được từ đó mỗi chất có bao nhiêu không? Không đọc thẳng từ độ cao được. Với khối lượng bằng nhau trong tia, vạch mạnh nhất của $\ce{CsI}$ mạnh gấp khoảng năm lần vạch của $\ce{NaCl}$, vì caesium và iodine có rất nhiều electron. Chúng tôi tính điều này từ các thừa số cấu trúc, và bỏ qua việc mỗi chất rắn nuốt mất bao nhiêu tia. Vậy một vạch cao gấp đôi không có nghĩa là nhiều gấp đôi. Người ta đo trước những hỗn hợp có lượng đã biết, rồi so sánh.

Và một phiếu có thể sai. Một phiếu cũ của bạc có ba vạch mà không thứ bạc nào có. Có lẽ chúng đến từ một hợp chất của bạc với bismuth. Lúc đầu trên phiếu có ghi "giàu bismuth". Khi in lại năm 1950, người ta ghi thêm cạnh của bạc tinh khiết, và thế là nó trông như phiếu của kim loại tinh khiết [@swanson1953a]. Với @sec:pdr-squares-that-add, bạn tự tìm ra được những vạch như thế: chúng không khớp vào dãy 3, 4, 8, 11, 12.

## Một cái bướu và không có vạch {#sec:pdr-a-hump}

Thạch anh và kính cửa sổ đều làm chủ yếu từ silicon (silic) và oxygen (oxi). Trong cả hai, quanh mỗi silicon có bốn oxygen. Hãy so giản đồ của thạch anh với giản đồ của thuỷ tinh silica nguyên chất.

::: figure fig:pdr-glass-has-a-hump {fig=m2-05-glass-has-a-hump width=1}
Ở trên, giản đồ của thạch anh, do chúng tôi tính từ một tệp mở [@cod9013321]. Ở dưới, hình phác giản đồ của thuỷ tinh silica. Chỉ chỗ cao nhất của nó là từ một phép đo, 411 pm, mà chúng tôi đổi ra góc [@benmore2021].
:::

Thuỷ tinh không có vạch. Nó có một cái bướu. Trong thuỷ tinh, các hàng xóm gần thì có trật tự, còn các hàng xóm xa thì không. Không có mặt phẳng nào đi suốt qua cả hạt, nên không có gì triệt tiêu được các sóng ở cạnh góc đúng. Bạn nói điều này bằng quy tắc Scherrer cũng được: một vạch rộng khoảng 8° ứng với những mảnh 1 nm. Với ít nguyên tử như thế, từ "mặt phẳng" đã mất nghĩa.

Một cái bướu nói hai điều. Có một khoảng cách hay gặp nhất, và không có gì lặp lại. Nó *không* nói rằng ở đó không có gì.

## Những gì một giản đồ không nói được {#sec:pdr-cannot-say}

::: figure fig:pdr-what-a-pattern-cannot-say {fig=m2-05-what-a-pattern-cannot-say width=1}
Bốn thứ biết trốn. Một phần nhỏ chìm trong nhiễu. Trái hay phải. Nguyên tử nhẹ bên cạnh nguyên tử nặng; ở đây diện tích của đĩa đi theo bình phương số electron. Một thứ thuỷ tinh nằm dưới các vạch của một tinh thể. Cả bốn hình đều là hình phác.
:::

- *Một lượng rất nhỏ.* Số đếm không bao giờ trơn tru. Một chất rắn chỉ chiếm một phần mười của một phần trăm thì có những vạch chìm trong nhiễu.
- *Tay trái hay tay phải.* Trong kiểu đo này, một tinh thể và ảnh gương của nó có cùng khoảng cách và cùng cường độ.
- *Nguyên tử nhẹ.* Hydrogen có một electron và iodine có 53. Trong tổng, hydrogen hầu như không làm thay đổi gì.
- *Thuỷ tinh bên cạnh tinh thể.* Những vạch hẹp thu hút mắt, còn cái bướu trông như một đường nền xấu.

Vì vậy "tôi không thấy vạch nào" là một câu yếu. Nó chỉ nói rằng ở đó không có tinh thể nào của chất rắn này với một lượng mà phép đo này thấy được.

::: check chk:width-mixture-glass
Có người cho bạn xem một giản đồ với những vạch hẹp. Tất cả đều có trên phiếu của muối. Câu bên dưới viết: "Mẫu là muối tinh khiết." Hãy nêu ba thứ mà dù vậy vẫn có thể có trong thứ bột.
:::
