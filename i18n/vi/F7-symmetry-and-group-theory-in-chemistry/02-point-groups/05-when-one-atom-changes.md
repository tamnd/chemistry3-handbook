---
title: Khi một nguyên tử thay đổi
source: content/F7-symmetry-and-group-theory-in-chemistry/02-point-groups/05-when-one-atom-changes.md
source_hash: 6554e0df
translator: agent:vi-2026-12
reviewed_by: ""
---

Các nhà hoá học suốt ngày làm phân tử thay đổi. Họ thay một nguyên tử, họ đưa phân tử vào tinh thể, họ gắn thêm một nhóm vào một đầu. Lần nào danh sách phép cũng thay đổi theo. Nếu lần nào cũng phải bắt đầu lại từ câu hỏi thứ nhất thì thật mệt. Thường thì bạn có thể lấy danh sách cũ và gạch bớt vài dòng.

## Thay các nguyên tử hydrogen của methane {#sec:knd-replace}

Hãy lấy mô hình methane và 24 phép của nó. Bây giờ hãy sơn xanh lá một nguyên tử hydrogen và gọi nó là chlorine. Phép nào đưa một quả cầu trắng đến chỗ quả cầu xanh thì không còn là phép của phân tử nữa. Chỉ còn lại những phép để quả cầu xanh yên tại chỗ. Từ @prop:knd-count bạn biết có bao nhiêu phép như thế: 6. Đó là các phép của ammonia, nên chloromethane nằm trong ô $\mathrm{C_{3v}}$.

Hãy sơn quả cầu thứ hai. Bây giờ một phép có thể đổi chỗ hai quả cầu xanh cho nhau, hoặc để cả hai đứng yên. Hãy đi qua 24 phép. Còn lại $E$; phép quay nửa vòng quanh đường đi giữa hai quả cầu xanh; gương chứa cả hai quả; và gương ở giữa hai quả. Như vậy là 4 phép, và là ô của nước, $\mathrm{C_{2v}}$.

Khi có ba quả cầu xanh, bạn có thể nhìn vào quả cầu trắng duy nhất còn lại. Phép nào cũng phải để nó yên tại chỗ. Vậy ta lại có 6 phép, trong ô của chloromethane. Còn khi có bốn quả cầu xanh thì tất cả lại như nhau: 24.

::: figure fig:knd-chlorine {fig=f7-02-one-chlorine-two-chlorine width=1 interactive=one-chlorine-two-chlorine}
Methane có 0, 1, 2, 3 và 4 nguyên tử chlorine, cùng những trục và gương còn lại. Ở hai phân tử ngoài cùng chỉ vẽ các trục bậc ba. Ở giữa, số phép nhỏ nhất.
:::

Vậy thứ tự hỏi ở đầu chương là: $\ce{CCl4}$ có 24, rồi $\ce{CH3Cl}$ và $\ce{CHCl3}$ mỗi chất 6, và $\ce{CH2Cl2}$ có 4. Nhiều chlorine hơn không có nghĩa là kém đối xứng hơn. Điều đáng kể là các nguyên tử *khác nhau* được phân bố thế nào.

::: proposition prop:knd-replace (Sơn màu chỉ có thể gạch bớt phép) {lean="none: một mệnh đề về danh sách phép, giải thích ở đoạn sau đó"}
Giả sử lúc đầu mọi nguyên tử của một vật đều như nhau. Nếu bạn đánh dấu vài nguyên tử và giữ nguyên mọi vị trí, thì mỗi phép của vật có dấu là một phép của vật chưa có dấu.
:::

Lí do rất ngắn. Một phép của vật có dấu đưa xanh đến xanh và trắng đến trắng. Nếu sau đó bạn quên màu đi, nó vẫn đưa quả cầu đến quả cầu. Vậy nó đã có trong danh sách cũ rồi. Đánh dấu thì bạn có thể mất phép, chứ không thể được thêm phép nào.

::: figure fig:knd-lost {fig=f7-02-moves-that-are-lost width=1}
Cầu thang đi xuống từ methane. Mỗi bậc ghi những phép còn lại. Bậc của một và bậc của hai nguyên tử chlorine đều bắt đầu từ methane, và không bậc nào nằm trên bậc kia.
:::

::: pitfall
"$\ce{CH2Cl2}$ sinh ra từ $\ce{CH3Cl}$, nên 4 phép của nó nằm trong 6 phép kia." Không phải. Dichloromethane có một phép quay nửa vòng, còn chloromethane thì không. Hai danh sách chỉ chung nhau $E$ và một phép gương. Trong $\ce{CH3Cl}$ các màu đã có sẵn, và bước sang $\ce{CH2Cl2}$ sơn đè lên một màu cũ. Quy tắc so sánh vật có dấu với vật *chưa có dấu*, ở đây là methane. Cũng vì thế mà bốn quả cầu xanh lấy lại được cả 24 phép.
:::

Còn một chỗ đáng ngờ. Trong phân tử thật, các vị trí không giữ nguyên. Góc H-C-H là 109,5° trong methane, và ở gần một nguyên tử chlorine nó hơi thay đổi. Điều đó có làm mất thêm phép nào không? Không nhất thiết. Quả cầu xanh làm gì với ba nguyên tử bên cạnh thì cũng làm như nhau với cả ba. Vì thế cái kiềng ba chân có thể mở ra hay khép lại mà vẫn có 6 phép. Một bảng các hình dạng đo được ghi $\mathrm{C_{3v}}$ cho chloromethane [@cccbdb2022].

## Bốn mươi mô hình trong các ô

Bây giờ ta có thể xếp ngăn kéo cho ngăn nắp.

::: figure fig:knd-forty {fig=f7-02-forty-in-their-boxes width=1}
Bốn mươi phân tử của ngăn kéo nằm trong các ô của chúng. Con số dưới mỗi tên là số phép. Các số màu xám là số của mô hình trong ngăn kéo ở @fig:knd-drawer.
:::

Bạn thấy gì? Mười trong bốn mươi phân tử nằm trong ô của nước, tuy chúng có từ ba đến năm nguyên tử và có năm hình dạng khác nhau. Bảy phân tử nằm trong ô của ammonia, và hai trong số ấy được cắt ra từ methane. Boron trifluoride và phosphorus pentafluoride ở cùng nhau. Chỉ có hai phân tử, methanol và ethanol, có một gương duy nhất, và chỉ hydrogen peroxide có một phép quay nửa vòng mà không có gì khác. Không phân tử nào trong bốn mươi có danh sách trống $\mathrm{C_1}$. Bốn mươi phân tử này nhỏ, và những phân tử nhỏ có ít loại nguyên tử thì giàu phép.

Các ô cắt ngang qua những hình dạng mà bạn biết từ quy tắc các cặp electron. Tên một hình dạng cho biết các liên kết đứng thế nào. Một ô cho biết những nguyên tử nào đổi chỗ được cho nhau. Nước gấp khúc và $\ce{SF4}$ bập bênh là hai hình dạng trong một ô. Còn hai tứ diện, $\ce{CH4}$ và $\ce{CH3Cl}$, lại nằm ở hai ô.

## Gần đúng không phải là đúng {#sec:knd-near}

Đến giờ mọi hình dạng đều là mô hình, với những độ dài bằng nhau tuyệt đối. Trong một chất rắn thật thì điều đó đúng đến đâu? Ion sulfate, $\ce{SO4^2-}$, đáng lẽ phải như methane: bốn nguyên tử oxygen quanh một nguyên tử lưu huỳnh, 24 phép. Hãy nhìn một ion nằm trong tinh thể thạch cao, giữa các ion calcium và nước. Người ta đã đo vị trí các nguyên tử của nó bằng tia X [@cod9013164].

::: figure fig:knd-near {fig=f7-02-near-is-not-exact width=1}
Một ion sulfate trong thạch cao. Bên trái: sáu khoảng cách giữa các nguyên tử oxygen của nó. Trong tứ diện đều, cả sáu sẽ bằng nhau. Bên phải: có bao nhiêu phép khớp, nếu bạn bỏ qua một sai lệch cho trước về vị trí.
:::

Bốn liên kết S-O bằng nhau với sai lệch khoảng 0,001 Å. Nhưng sáu khoảng cách giữa các nguyên tử oxygen thì trải từ 2,357 đến 2,435 Å. Nếu bạn đòi hỏi phép phải khớp tuyệt đối, chỉ còn hai phép, $E$ và một phép quay nửa vòng, vì các hạt bên cạnh trong tinh thể không giữ lại nhiều hơn. Nếu bạn bỏ qua sai lệch 0,01 Å, bạn tìm được 8 phép. Và nếu bỏ qua 0,08 Å, cả 24 phép trở lại.

Vậy ô là một lời nói về một mô hình, và bạn chọn xem lời ấy phải chính xác đến đâu. Đó không phải là điểm yếu. Với nhiều câu hỏi, 24 phép là chỗ bắt đầu đúng, còn sai lệch nhỏ chỉ là một chỗ sửa nhỏ. Với những câu hỏi khác, như sự tách của một dải trong phổ của tinh thể này, thì sai lệch lại là toàn bộ câu chuyện. Chương 12 và Chương 13 dùng cả hai cách. Khi nêu một ô, bạn hãy nói đó là ô của cái gì: của ion tự do, hay của ion trong tinh thể này.

Với chuyển động cũng vậy. Phân tử dao động, và ở một thời điểm nào đó, các nguyên tử không bao giờ nằm đúng chỗ của chúng trong mô hình. Ô là ô của các vị trí trung bình, hoặc của cách sắp xếp có năng lượng thấp nhất.

::: check chk:one-atom
1. Hãy bắt đầu từ benzene và thay một nguyên tử hydrogen bằng chlorine. Còn lại những phép nào, và ô là gì?
2. Trong $\ce{SF6}$, bạn thay một nguyên tử fluorine bằng chlorine. Còn lại bao nhiêu phép? Đừng liệt kê: hãy dùng @prop:knd-count.
3. Đặt hai nguyên tử chlorine vào $\ce{SF6}$ thế nào thì giữ được nhiều phép hơn, cạnh nhau hay đối diện nhau?
4. Có người nói: "Ion sulfate trong thạch cao không có $C_3$, vậy sách viết sai về sulfate." Bạn trả lời thế nào?
:::
