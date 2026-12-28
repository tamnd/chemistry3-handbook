---
title: Bên trong cái tháp
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/01-inside-the-tower.md
source_hash: 170c50b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đứng trước cái tháp và muốn biết nó làm gì. Vậy hãy mở nó ra trong đầu, từ trên xuống dưới, và đi theo hai dòng đi qua nhau trên mọi tầng.

## Năm bộ phận {#sec:dst-five-parts}

::: figure fig:dst-tower-cut-open {fig=t2-09-tower-cut-open width=1}
Một cái tháp được cắt ra. Hơi (màu xanh lam) đi lên qua các lỗ của từng mâm. Chất lỏng (màu vàng đất) chảy ngang trên mâm, tràn qua một cái gờ nhỏ rồi xuống theo một cái kênh ở bên cạnh. Các gợn sóng đỏ là nhiệt: nó vào ở nồi đun và ra ở bình ngưng.
:::

Hãy bắt đầu ở đáy của @fig:dst-tower-cut-open. *Nồi đun* làm nóng chất lỏng và biến một phần thành hơi. Phần còn lại đi ra làm sản phẩm đáy. Hơi leo lên. Trên đường đi, nó gặp chất lỏng trên từng *mâm*, và sủi qua chất lỏng ấy.

Ở đỉnh, hơi gần như là A tinh khiết. Trong *bình ngưng*, nước lạnh lấy nhiệt của nó đi, và nó thành chất lỏng. Một phần của chất lỏng này là sản phẩm đỉnh. Phần kia quay về mâm trên cùng: đó là hồi lưu.

Ở đâu đó khoảng giữa tháp, hỗn hợp đi vào. Chỗ ấy là *mâm tiếp liệu*. Nó chia tháp thành hai nửa có hai việc khác nhau.

::: definition def:dst-column-parts (Các phần của một cái tháp) {lean="none: đặt tên cho các phần của một cỗ máy"}
*Phần trên* của tháp là phần ở trên chỗ vào của nguyên liệu. Nó gột B ra khỏi hơi đang đi lên. *Phần dưới* là phần ở dưới chỗ ấy. Nó đun A ra khỏi chất lỏng đang chảy xuống. Các lưu lượng mol là $\dot n_\mathrm{F}$ cho nguyên liệu, $\dot n_\mathrm{D}$ cho sản phẩm đỉnh và $\dot n_\mathrm{B}$ cho sản phẩm đáy. Phần mol của A trong chúng là $x_\mathrm{F}$, $x_\mathrm{D}$ và $x_\mathrm{B}$.
:::

A luôn là chất dễ bay hơi hơn, như ở Chương 8. Ở đây nó là benzene.

*Vì sao cần hai nửa?* Hãy bỏ phần dưới đi và cho hỗn hợp vào nồi đun. Khi ấy đỉnh có thể tinh khiết, nhưng sản phẩm đáy giàu A bằng chất lỏng trong nồi, và nhiều A mất theo nó. Hãy bỏ phần trên đi và cho hỗn hợp vào ở đỉnh. Khi ấy đáy có thể tinh khiết, nhưng hơi đi ra chỉ giàu hơn nguyên liệu một chút. Một nửa làm sạch đỉnh, nửa kia làm sạch đáy.

## Mỗi bên bao nhiêu? {#sec:dst-how-much}

Trước khi vẽ bất cứ thứ gì, hãy lập phép cân bằng quanh cả cái tháp. Nó không cần đường cong nào, cũng không cần mâm nào.

$$ \dot n_\mathrm{F} = \dot n_\mathrm{D} + \dot n_\mathrm{B}, \qquad \dot n_\mathrm{F}\,x_\mathrm{F} = \dot n_\mathrm{D}\,x_\mathrm{D} + \dot n_\mathrm{B}\,x_\mathrm{B} . $$ {#eq:dst-whole}

Hai phương trình cho ra hai sản phẩm:
$$ \frac{\dot n_\mathrm{D}}{\dot n_\mathrm{F}} = \frac{x_\mathrm{F} - x_\mathrm{B}}{x_\mathrm{D} - x_\mathrm{B}} . $$ {#eq:dst-share}

**Cái tháp của chúng ta.** Suốt chương, ta dùng một trường hợp, với các số tròn của chúng tôi. Nguyên liệu là nửa benzene và nửa toluene. Sản phẩm đỉnh phải có 95 phần trăm benzene, và sản phẩm đáy có 5 phần trăm. Và $\alpha = 2{,}5$ ở mọi chỗ, đó là một mô hình cho cặp này (@sec:eqs-one-number). Khi ấy $\dot n_\mathrm{D}/\dot n_\mathrm{F} = 0{,}45/0{,}90 = 0{,}50$. Một nửa nguyên liệu ra ở đỉnh và một nửa ra ở đáy.

Có bao nhiêu mâm đi nữa thì điều này cũng không đổi. *Phép cân bằng nói bao nhiêu, còn các mâm nói tinh khiết đến đâu.*

## Đỉnh lạnh, đáy nóng {#sec:dst-cold-top}

Trên tầng nào cũng có một chất lỏng đang sôi. Nhưng chất lỏng của mỗi tầng có thành phần khác nhau, nên có điểm sôi khác nhau. Gần đỉnh, nó gần như là benzene và sôi ở gần 81 °C. Trong nồi đun, nó gần như là toluene và sôi ở gần 109 °C. Nhiệt độ giảm từ đáy lên đỉnh, dù chẳng ai làm lạnh các mâm (@fig:dst-cold-top-hot-bottom).

::: figure fig:dst-cold-top-hot-bottom {fig=t2-09-cold-top-hot-bottom width=1}
Cái tháp của chúng ta với mười hai bậc, tính cho $R = 1{,}65$. Bên trái là phần mol của benzene trong chất lỏng trên từng bậc, bên phải là nhiệt độ mà chất lỏng ấy sôi ở 1,013 bar. Bậc 12 là nồi đun, và nguyên liệu vào ở bậc 6.
:::

Hãy nhìn dáng của các đường. Ở giữa, gần chỗ vào của nguyên liệu, thành phần thay đổi chậm. Gần hai đầu, nhiệt độ thay đổi ít, vì ở đó hầu như không còn gì để thay đổi. Vì thế người vận hành một cái tháp như vậy đặt nhiệt kế ở *giữa* mỗi nửa, chứ không đặt ở đỉnh. Nhiệt kế ở đỉnh hầu như không nhúc nhích trong khi sản phẩm đang hỏng.

Một con số để so: giữa bậc 1 và bậc 2, nhiệt độ thay đổi 1,9 K, còn giữa bậc 8 và bậc 9 là 3,3 K.

## Dừng không có nghĩa là bằng nhau {#sec:dst-steady}

Khởi động xong, cái tháp yên dần. Các nhiệt kế đứng yên. Mâm nào cũng giữ nguyên thành phần của nó, hôm nay cũng như ngày mai. Đó là một *trạng thái dừng*.

Đó không phải là cân bằng. Nếu có cân bằng thì mọi tầng có cùng nhiệt độ, và không có gì chảy. Ở đây các dòng không bao giờ ngừng. Nhiệt vào ở dưới và ra ở trên, suốt cả ngày. Nếu bạn tắt nhiệt, hơi ngừng, chất lỏng rơi xuống qua các lỗ, và một thời gian sau mọi tầng giống nhau. Cái mà nhiệt đã dựng lên không còn nữa, dù không mâm nào nhúc nhích.

*Các tầng chỉ khác nhau chừng nào còn có nhiệt rơi qua tháp.* Ta sẽ trở lại chuyện này ở @sec:dst-the-bill.

::: figure fig:dst-check-label-the-tower {fig=t2-09-check-label-the-tower width=1}
Cho các câu hỏi. Một cái tháp không ghi tên. Các mũi tên là những dòng vật chất hoặc dòng nhiệt.
:::

::: check chk:inside-the-tower
1. Gọi tên các dòng 1 đến 5 trong @fig:dst-check-label-the-tower. Dòng nào chỉ mang nhiệt?
2. Mỗi phút có 200 mol nguyên liệu với 30 phần trăm A. Các sản phẩm phải có 90 và 10 phần trăm. Bao nhiêu ra ở đỉnh?
3. Nguyên liệu vào ở mâm thấp nhất của một cái tháp. Sản phẩm nào trong hai sản phẩm không thể tốt, và vì sao?
4. Hai nhiệt kế, một ở mâm trên cùng và một ở năm mâm thấp hơn. Sản phẩm đỉnh kém đi. Nhiệt kế nào báo trước?
:::
