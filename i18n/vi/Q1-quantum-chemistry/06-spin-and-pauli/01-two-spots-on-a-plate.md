---
title: Hai vệt trên một tấm kính
source: content/Q1-quantum-chemistry/06-spin-and-pauli/01-two-spots-on-a-plate.md
source_hash: c9fe0d14
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chùm nguyên tử bạc bay qua một nam châm, và ở một bên nam châm ấy mạnh hơn bên kia. Phía sau có một tấm kính lạnh. Từ P1 bạn đã biết tấm kính cho thấy gì: hai vạch, và giữa chúng không có gì (@xp:orb-stern-gerlach). Electron duy nhất của bạc không có bạn cặp là một nam châm nhỏ, và nó chỉ trả lời từ trường theo hai cách (@fig:spi-two-spots).

::: figure fig:spi-two-spots {fig=q1-06-two-spots width=1}
Thí nghiệm của Stern và Gerlach. Từ trường giữa hai cực không đều, nên một nam châm nhỏ bị kéo về một phía. Mỗi nguyên tử rơi vào một trong hai chỗ. Hình vẽ sơ lược, hai vệt vẽ xa nhau quá mức.
:::

Bạc có 47 electron, và bạn có thể nói rằng nhiều electron như thế thì che giấu điều gì đó. Vì vậy người ta làm lại thí nghiệm ấy với nguyên tử đơn giản nhất. Năm 1927, Phipps và Taylor cho các nguyên tử hydrogen ở trạng thái thấp nhất bay qua một nam châm như thế, và họ cũng thấy hai vệt [@phipps1927; @wikipediasterngerlach2026]. Hydrogen có một electron, trong một orbital có $\ell = 0$, và orbital ấy tự nó không phải là nam châm (@fig:spi-spots-of-hydrogen). Không còn gì khác có thể gây ra hai vệt.

::: figure fig:spi-spots-of-hydrogen {fig=q1-06-spots-of-hydrogen width=0.9}
Các nam châm nhỏ hướng về mọi phía sẽ cho gì trên tấm kính, và một spin cho gì. Màu xám: mọi chỗ giữa hai đầu đều được lấp đều. Có màu: hai vệt. Tính cho một tốc độ của nguyên tử và một chùm có bề rộng nào đó, không phải số đo.
:::

::: law law:spi-half (Hai câu trả lời cho mỗi hướng) {evidence=xp:orb-stern-gerlach lean="none: một định luật của tự nhiên, đã kiểm tra bằng các thí nghiệm với chùm hạt"}
Hãy đo spin của một electron theo một hướng bất kì. Bạn được $+\tfrac12\hbar$ hoặc $-\tfrac12\hbar$ theo hướng ấy, và không bao giờ được một giá trị ở giữa.
:::

"Hướng bất kì" mới là chỗ lạ. Hãy đặt cả nam châm nằm nghiêng, để nó hỏi "trái hay phải" thay cho "lên hay xuống". Bạn lại được hai vệt. Nguyên tử không có một mũi tên chỉ lên trên, chờ ta đến xem. Nếu có, nam châm nằm nghiêng sẽ thấy mũi tên ấy đứng ngang với từ trường của mình, và không kéo nó về phía nào cả.

## Ba nam châm nối tiếp nhau {#sec:spi-three-magnets}

Chỉ lấy các nguyên tử của vệt trên, và cho chúng qua một nam châm thứ hai giống nam châm đầu. Tất cả lại đi lên. Vậy nam châm đầu đã làm một việc rõ ràng: nó cho ra các nguyên tử "lên theo $z$", và chúng cứ như thế.

Bây giờ đặt vào giữa hai nam châm ấy một nam châm hỏi theo $x$, ngang với chùm. Một nửa số nguyên tử đi về một bên, một nửa về bên kia. Chỉ lấy một bên và cho nó qua nam châm cuối, là nam châm hỏi theo $z$ (@fig:spi-magnet-after-magnet). Lúc đầu bạn đã chọn "lên theo $z$". Vậy mà bây giờ một nửa số nguyên tử đi *xuống*.

::: figure fig:spi-magnet-after-magnet {fig=q1-06-magnet-after-magnet width=1}
Ba nam châm nối tiếp nhau. Mỗi hộp hỏi theo hướng ghi trên nó, và một trong hai chùm đi ra bị chặn lại. Câu hỏi theo $x$ đã xoá mất câu trả lời theo $z$.
:::

"Lên theo $z$" và "lên theo $x$" là hai điều mà một electron không thể có cùng một lúc. Bạn đã gặp chuyện này với vị trí và tốc độ (Chương 3).

## Hai con số cho một spin {#sec:spi-two-numbers}

Trong Chương 3, một trạng thái là tổng của các trạng thái khác, và bình phương của các phần góp là các xác suất. Với spin, chỉ có hai câu trả lời theo $z$. Vậy hai phần góp là đủ:
$$ \text{spin} = a\,{\uparrow} + b\,{\downarrow}, \qquad a^2 + b^2 = 1 . $$ {#eq:spi-two-shares}
Ở đây $\uparrow$ là trạng thái "lên theo $z$", và $\downarrow$ là "xuống theo $z$". Xác suất tìm thấy "lên" là $a^2$. Hãy vẽ $a$ sang phải và $b$ lên trên. Khi đó trạng thái là một mũi tên có độ dài 1 trên tờ giấy của bạn. "Lên" là mũi tên $(1, 0)$, và "xuống" là $(0, 1)$.

Hãy nhìn hai mũi tên ấy. Trong phòng, lên và xuống cách nhau nửa vòng. Trên giấy, chúng tạo với nhau một *góc vuông*. Các trạng thái loại nhau luôn như thế (Chương 3). Chỗ lệch nhỏ này giữa 180° và 90° cho ra mọi cách cư xử của spin.

::: derivation der:spi-half-angle (Xác suất sau khi xoay)
**Điều ta muốn.** Một nguyên tử đang lên theo $z$. Nam châm kế tiếp hỏi theo một hướng xoay đi một góc $\theta$ so với $z$. Xác suất để được "lên theo hướng này" là bao nhiêu?

**Bước 1.** Trạng thái "lên theo hướng đã xoay" cũng là một mũi tên trên giấy. Gọi góc của nó trên giấy là $\alpha(\theta)$.

**Bước 2.** Trong không gian không có hướng nào đặc biệt. Vậy một lần xoay 20° phải xoay mũi tên một góc như nhau, dù bạn bắt đầu ở đâu, và hai lần xoay 20° phải bằng một lần xoay 40°. Khi đó $\alpha$ tăng đều theo $\theta$.

**Bước 3.** Xoay $\theta$ = 180° thì từ lên thành xuống, nên ở đó $\alpha$ = 90°. Từ đó $\alpha = \theta/2$, và
$$ \text{lên theo } \theta \;=\; \cos\tfrac{\theta}{2}\,{\uparrow} + \sin\tfrac{\theta}{2}\,{\downarrow} . $$ {#eq:spi-half-angle}

**Bước 4.** Xác suất là bình phương của phần chung của hai mũi tên $(1,0)$ và $(\cos\frac\theta2, \sin\frac\theta2)$:
$$ P_\uparrow = \cos^2\tfrac{\theta}{2} . $$ {#eq:spi-chance}

**Kiểm tra.** Hãy lấy trung bình của nhiều nguyên tử, tính $+1$ cho lên và $-1$ cho xuống. Trung bình ấy là $\cos^2\frac\theta2 - \sin^2\frac\theta2 = \cos\theta$. Nó đúng bằng cái bóng mà một kim la bàn dài 1 đổ lên hướng đã xoay. Một nguyên tử riêng lẻ chỉ cho $+1$ hoặc $-1$, nhưng một chùm có nhiều nguyên tử thì cư xử đúng như một nam châm.
:::

::: example ex:spi-turned-magnet (Một nam châm ở 60 độ)
Tám trăm nguyên tử đang lên theo $z$. Nam châm thứ hai xoay đi 60°. Bao nhiêu nguyên tử đi lên theo hướng của nó?

Xác suất là $\cos^2 30° = 3/4$. Vậy chừng 600 nguyên tử đi lên và 200 đi xuống. Trung bình là $(600 - 200)/800 = 0{,}5$, và $\cos 60°$ cũng bằng 0,5. Ở 90° thì mỗi bên một nửa, như trong dãy ba nam châm. Ở 180° không nguyên tử nào đi lên.
:::

Trong @fig:spi-turn-the-magnet, bạn có thể tự xoay nam châm. Hãy theo dõi hai mũi tên. Mũi tên trong phòng đi nhanh gấp đôi mũi tên trên giấy.

::: figure fig:spi-turn-the-magnet {fig=q1-06-turn-the-magnet width=1 interactive=turn-the-magnet}
Bên trái: hướng của nam châm thứ hai trong phòng. Ở giữa: trạng thái trên giấy, với một nửa góc ấy. Bên phải: tỉ lệ của lên và xuống. Trang in cho thấy 60°.
:::

::: remark
**Xoay trọn một vòng.** Hãy xoay nam châm một vòng, 360°. Bạn trở về chỗ cũ, và mọi thí nghiệm cho kết quả như trước. Nhưng mũi tên trên giấy mới đi được nửa vòng. Nó là $(-1, 0)$, vẫn trạng thái ấy với một dấu trừ. Không xác suất nào nhận ra dấu này, vì xác suất là một bình phương. Dù vậy, một vật cần *hai* vòng mới trở lại như cũ thì không phải là một quả bóng nhỏ. Dấu ấy sẽ trở lại trong mục sau, và ở đó nó có hệ quả.
:::

Vậy cái gì quay? Không có gì mà bạn vẽ được. Trong P1 bạn đã tính một quả bóng cỡ proton phải quay nhanh đến đâu, và kết quả là hơn 500 lần tốc độ ánh sáng (@ex:orb-spinning-ball, @fig:spi-is-no-ball). Từ "spin" trong tiếng Anh nghĩa là quay. Người ta vẫn giữ từ ấy vì electron quả thật mang moment động lượng, $\tfrac12\hbar$ theo mỗi hướng mà bạn hỏi. Không có bức tranh nào cho thấy nó làm điều đó ra sao, và để tính toán thì không ai cần bức tranh ấy. Hai con số là đủ.

::: figure fig:spi-is-no-ball {fig=q1-06-spin-is-no-ball width=0.85}
Một bức tranh không dùng được, và những gì còn lại của spin khi bỏ bức tranh ấy đi: hai phần góp và hai xác suất.
:::

::: remark
**Phần góp có phần ảo.** Ta mới chỉ xoay nam châm trong một mặt phẳng, từ $z$ về phía $x$. Với các hướng ra khỏi mặt phẳng ấy, các phần góp $a$ và $b$ có thêm phần ảo, giống các sóng chạy của Chương 3. Khi đó các xác suất là $|a|^2$ và $|b|^2$. Chương này không cần đến chúng.
:::

::: check chk:spi-magnets
1. Các nguyên tử đang lên theo $z$. Nam châm kế tiếp xoay đi 120°. Trong 1000 nguyên tử, bao nhiêu nguyên tử đi lên theo nó?
2. Các nguyên tử ra khỏi nam châm đầu của @fig:spi-check-magnets và lên theo $z$. Nam châm thứ hai xoay 60°, nam châm thứ ba xoay 120°, và ở mỗi nam châm ta giữ chùm trên. Trong 1600 nguyên tử, cuối cùng còn lại bao nhiêu?
3. Bây giờ bỏ nam châm thứ hai đi. Còn lại bao nhiêu? Điều gì lạ ở đây?
4. Một người bạn nói: "Một nửa số nguyên tử từ lò ra là lên, một nửa là xuống, và nam châm chỉ phân loại chúng thôi." Thí nghiệm nào trong mục này nói ngược lại?
:::

::: figure fig:spi-check-magnets {fig=q1-06-check-magnets width=1}
Cho câu 2 và câu 3. Ba nam châm, xoay 0°, 60° và 120°. Chùm dưới của mỗi nam châm bị chặn lại.
:::
