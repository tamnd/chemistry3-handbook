---
title: Những ô có một trục
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/02-boxes-with-one-axis.md
source_hash: 23ac6ffa
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn trong bốn mươi phân tử ở ngăn kéo không phải là đường thẳng, cũng không phải là hình lập phương. Có phân tử có trục chính, có phân tử chẳng có trục nào. Chúng ta bắt đầu với những phân tử có ít nhất.

## Ba ô nghèo nàn {#sec:knd-poor}

Một phân tử rời lối đi ở câu 3 nếu nó không có trục nào. Khi đó chỉ còn ba khả năng.

- *Chẳng có gì ngoài "không làm gì".* Trong $\ce{CHBrClF}$, bốn nguyên tử khác nhau đứng quanh nguyên tử carbon. Không nguyên tử nào đổi chỗ được với nguyên tử nào. Ô này là $\mathrm{C_1}$, có 1 phép.
- *Một gương.* Methanol có một gương đi qua carbon, oxygen, nguyên tử hydrogen gắn với oxygen và một nguyên tử hydrogen của nhóm $\ce{CH3}$. Hai nguyên tử hydrogen còn lại đổi chỗ cho nhau. Ô này là $\mathrm{C_s}$, có 2 phép. Chữ s lấy từ "Spiegel", tiếng Đức nghĩa là tấm gương.
- *Một tâm.* Hãy lấy một mạch hai nguyên tử carbon, mỗi nguyên tử gắn với một hydrogen, một fluorine và một chlorine, xoay sao cho các nguyên tử giống nhau nằm đối nhau. Phép nghịch đảo là một phép của phân tử, và ngoài ra không còn phép nào. Ô này là $\mathrm{C_i}$, có 2 phép.

::: figure fig:knd-poor {fig=f7-02-box-poor width=1 interactive=box-poor}
Ba phân tử không có trục: một phân tử không có gì, một phân tử có gương và một phân tử có tâm. Phân tử thứ ba được vẽ theo độ dài liên kết trong những phân tử nhỏ hơn.
:::

Nghèo không có nghĩa là hiếm. Phần lớn phân tử lớn không có phép nào ngoài $E$. Những phân tử nhỏ trong các cuốn sách đầu tiên thì giàu, vì các nhà hoá học đã chọn chúng vì lẽ đó, và vì những nguyên tử như nhau quanh một nguyên tử giữa thường toả ra đều đặn.

## Một trục và không gì khác {#sec:knd-c-n}

Hydrogen peroxide, $\ce{H2O2}$, là một mạch H-O-O-H không phẳng. Hãy nhìn dọc theo liên kết O-O: một liên kết O-H chỉ lên phía trái, liên kết O-H kia chỉ lên phía phải. Ở giữa hai liên kết ấy, cắt ngang điểm giữa của liên kết O-O, có một trục bậc hai. Phép quay nửa vòng quanh trục này đổi chỗ hai nguyên tử oxygen cho nhau và hai nguyên tử hydrogen cho nhau. Phân tử không có gương, dù nhiều bạn đọc thoạt nhìn đã thấy một cái.

::: figure fig:knd-c-n {fig=f7-02-box-c-n width=1 interactive=box-c-n}
Hydrogen peroxide với trục duy nhất của nó. Phép quay nửa vòng đổi chỗ hai nửa phân tử. Bên phải là cũng phân tử ấy, nhìn dọc theo liên kết O-O.
:::

Ô này là $\mathrm{C_2}$, có 2 phép. Nói chung, $\mathrm{C}_n$ chỉ chứa các phép quay quanh một trục bậc $n$, nên nó có $n$ phép. Chiếc chong chóng có $n$ cánh cong gắn trên que là hình ảnh đẹp của ô này.

Hãy để ý hai kiểu chữ. *Phép* $C_2$ là phép quay nửa vòng, viết bằng chữ nghiêng. *Nhóm* $\mathrm{C_2}$ là một danh sách có hai phép, $E$ và $C_2$, viết bằng chữ đứng. Lịch sử của các tên gọi đã để lại cái bẫy này, và bây giờ muốn đổi thì đã muộn.

## Các gương chứa trục {#sec:knd-c-n-v}

Bây giờ là một họ giàu có. Ở nước, ammonia và bromine pentafluoride, các gương chứa trục. Chúng đứng quanh trục như những trang của một cuốn sách đang mở.

::: figure fig:knd-c-n-v {fig=f7-02-box-c-n-v width=1 interactive=box-c-n-v}
Nước, ammonia và bromine pentafluoride cùng các gương của chúng. Trục bậc 2, 3 hoặc 4 có hai, ba hoặc bốn gương.
:::

Có bao nhiêu gương? Nếu đã tìm được *một* gương chứa trục, bạn biết luôn những gương còn lại.

::: proposition prop:knd-mirrors-along (Một gương dọc cho n gương) {lean="none: một mệnh đề về gương và phép quay, giải thích ở đoạn sau đó"}
Nếu có một gương chứa một trục bậc $n$ thì có $n$ gương chứa trục ấy. Hai gương cạnh nhau làm thành góc $180°/n$.
:::

Lí do là cái bản lề ở @sec:kal-hinge. Hai gương làm thành góc $\alpha$ cho một phép quay góc $2\alpha$. Hãy đọc điều này theo chiều ngược lại. Trước hết là một phép gương, rồi đến phép quay $360°/n$: gộp lại, chúng lại là một phép gương, và gương này cách gương thứ nhất một nửa góc ấy. Vậy cứ mỗi $180°/n$ các phép quay quanh trục lại sinh ra một gương, và trong nửa vòng tròn có đủ chỗ cho $n$ gương.

Ô này là $\mathrm{C}_{n\mathrm v}$. Chữ v là chữ đầu của từ tiếng Anh "vertical", nghĩa là thẳng đứng, vì người ta vẽ trục chính thẳng đứng. Ô có $n$ phép quay kể cả $E$ và $n$ phép gương, tất cả là $2n$ phép: 4 cho nước, 6 cho ammonia và 8 cho $\ce{BrF5}$.

Khi $n$ chẵn, các gương chia thành hai loại. Trong $\ce{BrF5}$, hai gương đi qua bốn nguyên tử fluorine, còn hai gương đi giữa chúng. Không phép quay nào của phân tử đưa loại này thành loại kia. Ta viết $\sigma_\mathrm{v}$ cho những gương đi qua nguyên tử và $\sigma_\mathrm{d}$ cho những gương đi giữa. Chữ d lấy từ "diagonal", nghĩa là đường chéo. Khi $n = 3$ thì chỉ có một loại. Chữ thứ ba là $\sigma_\mathrm{h}$, lấy từ "horizontal", nghĩa là nằm ngang: gương vuông góc với trục chính.

::: figure fig:knd-v-h-d {fig=f7-02-v-h-and-d width=1}
Ba loại gương quanh một trục thẳng đứng, với bốn nguyên tử ở bốn đỉnh hình vuông. Nhìn từ trên, v và d là những đường thẳng. Gương h chính là tờ giấy.
:::

## Một gương vuông góc với trục {#sec:knd-c-n-h}

Ở một dạng của 1,2-dichloroethene, hai nguyên tử chlorine nằm khác phía của liên kết đôi. Trục bậc hai nhô ra khỏi mặt phẳng phân tử, qua điểm giữa của liên kết C=C. Mặt phẳng phân tử là một gương, và nó vuông góc với trục này.

::: figure fig:knd-c-n-h {fig=f7-02-box-c-n-h width=1 interactive=box-c-n-h}
Dạng 1,2-dichloroethene có hai nguyên tử chlorine ở khác phía. Trục đứng vuông góc với mặt phẳng phân tử, và mặt phẳng ấy là một gương. Vòng tím là cái tâm đi kèm với chúng.
:::

Hãy làm phép quay nửa vòng, rồi làm phép gương. Phép quay đổi dấu $x$ và $y$, phép gương đổi dấu $z$. Cả ba dấu đều đã đổi. Đó là phép nghịch đảo (@eq:kal-inversion), nên phân tử có cả tâm, tuy không câu nào hỏi đến. Ô này là $\mathrm{C_{2h}}$, và 4 phép của nó là $E$, $C_2$, $i$ và $\sigma_\mathrm{h}$.

Nói chung, $\mathrm{C}_{n\mathrm h}$ có $n$ phép quay kể cả $E$, và mỗi phép ấy thêm một lần nữa cùng với gương. Như vậy là $2n$ phép. Khi $n > 2$, trong số đó có những phép quay phản xạ.

Hãy so với nước. Cả hai ô có 4 phép, và cả hai có một phép quay nửa vòng. Nhưng chúng vẫn là hai ô, vì nước có hai gương và không có tâm, còn phân tử này có một gương và một tâm. Chỉ riêng con số thì chưa gọi được tên ô.

::: pitfall
Chữ h hỏi về gương vuông góc với *trục chính*, chứ không hỏi về mặt phẳng tờ giấy. Nước phẳng, và mặt phẳng của nó là một gương. Nhưng mặt phẳng ấy *chứa* trục, nên nó là v. Trong $\ce{BF3}$, mặt phẳng phân tử vuông góc với trục chính, và nó là h.
:::

Họ này còn một ô nữa. Một vật có thể có trục quay phản xạ mà không có gương nào, như tờ giấy bốn cánh ở @sec:kal-s4. Nó có một $S_4$, và phép quay nửa vòng của nó nằm sẵn trong đó. Các ô $\mathrm{S_4}$, $\mathrm{S_6}$, v.v. dành cho những vật như thế. Chúng đứng ở cuối lối đi: không có trục ngang, không có gương ngang, không có gương dọc. Trước khi viết $\mathrm{C}_n$ ở đó, hãy tìm xem có phép quay phản xạ bậc $2n$ không. Phân tử loại này hiếm, và Chương 3 cần đến một phân tử như thế.

::: figure fig:knd-one-axis {fig=f7-02-check-one-axis width=1}
Cho phần tự kiểm tra: năm phân tử. Không phân tử nào có trục vuông góc với trục chính.
:::

::: check chk:one-axis
1. Hãy gọi tên ô của năm phân tử trong @fig:knd-one-axis.
2. Ô $\mathrm{C_{5v}}$ có bao nhiêu phép, trong đó có bao nhiêu phép gương? Hai gương cạnh nhau làm thành góc bao nhiêu?
3. Hãy thay một nguyên tử hydrogen của nước bằng người anh em sinh đôi nặng hơn của nó là deuterium. Nếu bạn phân biệt được hai loại ấy thì còn lại những phép nào? Phân tử nằm ở ô nào?
4. Vì sao $\mathrm{C_{3h}}$ không có tâm, tuy $\mathrm{C_{2h}}$ có? Hãy dùng một điểm $(x, y, z)$.
:::
