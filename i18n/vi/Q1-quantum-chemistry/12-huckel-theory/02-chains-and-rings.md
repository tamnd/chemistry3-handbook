---
title: Mạch và vòng
source: content/Q1-quantum-chemistry/12-huckel-theory/02-chains-and-rings.md
source_hash: d1315753
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái bảng có mười hàng thì có mười giá trị riêng, và không ai muốn tìm chúng bằng tay. Nhưng có hai họ phân tử để lộ ngay các giá trị riêng của mình: mạch và vòng. Với họ thứ nhất bạn cần một sợi dây, với họ thứ hai bạn cần một cái compa.

## Mạch là sợi dây có hạt cườm {#sec:huc-chain}

Bốn nguyên tử carbon thành hàng là butadiene. Mạch có sáu nguyên tử là hexatriene. Trong F1 bạn đã vẽ hệ số của những mạch như thế thành các hạt cườm, và thấy rằng chúng nằm trên một làn sóng (@fig:eig-string-of-beads). Bây giờ hãy hỏi *vì sao*.

::: derivation der:huc-chain (Vì sao các hạt cườm nằm trên một đường sin) {lean="none: một quy tắc cộng của hàm sin và hai đầu mạch; một phát biểu cho giai đoạn Lean của tập này"}
Hãy thử $c_r = \sin(r\theta)$ với một góc $\theta$ mà ta chưa biết. Quy tắc của các nguyên tử kề hỏi $c_{r-1} + c_{r+1}$ bằng bao nhiêu. Tổng của hai sin là
$$ \sin\bigl((r-1)\theta\bigr) + \sin\bigl((r+1)\theta\bigr) = 2\cos\theta\,\sin(r\theta). $$
Vậy quy tắc đúng ở mọi nguyên tử có hai nguyên tử kề, với *mọi* $\theta$, và $x = 2\cos\theta$.

Bây giờ đến hai đầu. Nguyên tử 1 không có nguyên tử kề bên trái. Quy tắc vẫn đúng ở đó nếu sóng bằng không ở vị trí 0, và $\sin 0$ quả là bằng không. Nguyên tử $N$ không có nguyên tử kề bên phải. Vậy sóng phải bằng không ở vị trí $N + 1$, và điều này không đúng với mọi góc: $\sin((N+1)\theta) = 0$ đòi hỏi
$$ \theta = \frac{j\pi}{N+1}, \qquad j = 1, 2, \ldots, N. $$
Đó là $N$ góc với $N$ giá trị $x$ khác nhau, vậy là đủ hết.
:::

Bạn đã gặp điều này trước đây, trong Chương 2. Electron trong hộp phải có giá trị không ở cả hai bức tường, nên chỉ một số sóng vừa với hộp. Ở đây hai bức tường đứng cách các nguyên tử ngoài cùng một bước (@fig:huc-chain-as-a-string).

::: law law:huc-chain (Các mức của một mạch) {evidence=lab:huc-what-is-beta lean="none: suy ra từ der:huc-chain; dự định cho giai đoạn Lean"}
Một mạch gồm $N$ nguyên tử như nhau có các mức
$$ E_j = \alpha + 2\beta\cos\frac{j\pi}{N+1}, \qquad j = 1, 2, \ldots, N, $$ {#eq:huc-chain}
và các hệ số $c_{jr} = \sqrt{\frac{2}{N+1}}\,\sin\frac{jr\pi}{N+1}$.
:::

::: figure fig:huc-chain-as-a-string {fig=q1-12-chain-as-a-string width=1}
Bốn hàm đầu tiên của hexatriene. Các thanh là hệ số ở sáu nguyên tử, còn các đường cong mảnh là các âm của một sợi dây được giữ ở chỗ cách mỗi đầu một bước. Cứ lên một mức thì số chỗ bằng không giữa các nguyên tử tăng thêm một, và mức đi lên cao hơn.
:::

::: example ex:huc-butadiene (Bốn nguyên tử thành hàng)
*Sự ghép giữa hai liên kết đôi mang lại gì cho butadiene?*

*Các mức.* $N = 4$, và các góc là 36°, 72°, 108° và 144°. Hai lần cosin là 1,618; 0,618; −0,618 và −1,618.

*Xếp electron.* Bốn electron lấp đầy hai mức đầu. Tổng là $4\alpha + 2(1{,}618 + 0{,}618)\beta = 4\alpha + 4{,}472\beta$.

*So sánh.* Hai liên kết đôi riêng rẽ có $4\alpha + 4\beta$. Phần lợi là $0{,}472\beta$.
:::

@fig:huc-levels-of-chains có các mạch từ hai đến mười nguyên tử. Bạn đọc được ba điều ở đó. Mọi mức đều nằm giữa $\alpha + 2\beta$ và $\alpha - 2\beta$, dù mạch dài bao nhiêu. Các mức đi thành cặp, một mức ở trên và một mức ở dưới $\alpha$, cách $\alpha$ như nhau. Và bước từ mức đầy cao nhất đến mức trống thấp nhất ngày càng ngắn. Hai mức này có tên riêng mà bạn sẽ gặp trong mọi bài báo về đề tài này: [HOMO]{.idx} (highest occupied molecular orbital) là orbital phân tử bị chiếm cao nhất, và [LUMO]{.idx} (lowest unoccupied molecular orbital) là orbital phân tử trống thấp nhất. Chúng ta gọi chung hai mức ấy là *đường biên*.

::: figure fig:huc-levels-of-chains {fig=q1-12-levels-of-chains width=1}
Các mức của những mạch có từ hai đến mười nguyên tử. Vạch đậm là mức có hai electron, vạch nhạt là mức trống. Mạch có số nguyên tử lẻ có thêm một mức ở chính giữa, với một electron. Tính từ @eq:huc-chain.
:::

## Vòng là một cái compa {#sec:huc-ring}

Bây giờ hãy nối hai đầu lại. Nguyên tử nào cũng có hai nguyên tử kề, không nguyên tử nào đặc biệt, và không còn bức tường nào nữa. Thế chỗ cho bức tường là điều kiện rằng sóng phải khép kín.

::: derivation der:huc-ring (Các mức của một vòng) {lean="none: quy tắc cộng của hàm cosin và một vòng quay; một phát biểu cho giai đoạn Lean của tập này"}
Hãy thử $c_r = \cos(r\theta)$. Cũng như trước, hệ số của hai nguyên tử kề nguyên tử $r$ cộng lại bằng $2\cos\theta$ lần $c_r$, nên $x = 2\cos\theta$. Sau $N$ bước bạn trở về nguyên tử thứ nhất, và sóng phải y như lúc đầu. Vậy $N\theta$ phải là một số nguyên lần vòng quay trọn vẹn:
$$ \theta = \frac{2\pi j}{N}, \qquad j = 0, 1, 2, \ldots $$
Với $\sin(r\theta)$ cũng như thế. Khi $j = 0$, sin bằng không ở mọi nguyên tử, nên chỉ có một hàm. Khi $j$ nằm giữa 0 và $N/2$ thì có hai hàm, cosin và sin, *với cùng một $x$*. Nếu $N$ chẵn, $j = N/2$ cho một cosin đổi dấu từ nguyên tử này sang nguyên tử kia, còn sin lại bằng không. Hãy đếm: với $N = 6$ thì có $1 + 2 + 2 + 1 = 6$ hàm.
:::

::: law law:huc-ring (Các mức của một vòng) {evidence=lab:huc-ring-in-a-circle lean="none: suy ra từ der:huc-ring; dự định cho giai đoạn Lean"}
Một vòng gồm $N$ nguyên tử như nhau có các mức
$$ E_j = \alpha + 2\beta\cos\frac{2\pi j}{N}. $$ {#eq:huc-ring}
Mức thấp nhất, $j = 0$, có một lần. Mọi mức khác đều có hai lần, nhưng khi $N$ chẵn thì mức cao nhất cũng chỉ có một lần.
:::

Và đây là cái compa. $2\cos\theta$ là độ cao của một điểm trên đường tròn có bán kính 2. Các góc $2\pi j/N$ là các đỉnh của một đa giác. Vậy hãy vẽ một đường tròn, đặt đa giác của phân tử vào trong *với một đỉnh ở dưới cùng*, rồi đọc độ cao của các đỉnh (@fig:huc-ring-in-a-circle). Tâm là $\alpha$. Đỉnh thấp nhất là $\alpha + 2\beta$. Bạn không cần đến công thức. Arthur Frost và Boris Musulin đã in hình vẽ này năm 1953, trên hai trang giấy [@frost1953].

::: figure fig:huc-ring-in-a-circle {fig=q1-12-ring-in-a-circle width=1}
Benzene trong đường tròn. Hình lục giác đứng trên một đỉnh. Các đỉnh của nó ở 2, 1, 1, −1, −1 và −2, tính theo đơn vị là độ lớn của $\beta$, và đó là sáu mức.
:::

::: example ex:huc-benzene (Sáu nguyên tử thành vòng)
*Đám mây của benzene đáng giá bao nhiêu?*

*Các mức.* Các độ cao là 2, rồi 1 hai lần, rồi −1 hai lần, rồi −2.

*Xếp electron.* Sáu electron: hai ở 2 và bốn ở 1. Tổng là $6\alpha + (4 + 4)\beta = 6\alpha + 8\beta$.

*So sánh.* Ba liên kết đôi không để ý gì đến nhau có $6\alpha + 6\beta$. Phần lợi là $2\beta$, gấp hơn bốn lần phần lợi của butadiene.
:::

Hãy tự xoay đa giác trong @fig:huc-turn-the-polygon, hoặc làm việc ấy với giấy thật trong @lab:huc-ring-in-a-circle.

::: figure fig:huc-turn-the-polygon {fig=q1-12-turn-the-polygon width=1 interactive=turn-the-polygon}
Các vòng bốn, năm và bảy trong đường tròn. Trên màn hình, bạn chọn số đỉnh từ 3 đến 12 và thấy các mức ở bên cạnh đường tròn.
:::

@fig:huc-rings-three-to-eight so sánh các vòng. Ở vòng nào mức thấp nhất cũng nằm tại $\alpha + 2\beta$, và nó không có bạn cùng cặp. Phía trên nó là các cặp. Một mức nằm đúng tại $\alpha$ chỉ xuất hiện với 4, 8, 12 và cứ thế, khi có một đỉnh nằm ngang với tâm. Hãy nhớ điều này. Trong mục sau, mọi sự không may của hình vuông đều từ đó mà ra.

::: figure fig:huc-rings-three-to-eight {fig=q1-12-rings-three-to-eight width=1}
Các mức của những vòng có từ ba đến tám nguyên tử. Hai vạch cạnh nhau là hai mức có cùng năng lượng. Tính từ @eq:huc-ring.
:::

## Sáu hàm nhìn từ trên xuống {#sec:huc-six-functions}

Mức là một con số. Còn hàm thì trông thế nào? @fig:huc-six-functions-of-benzene cho thấy sáu hàm của benzene nhìn từ trên xuống. Trong hàm thấp nhất, cả sáu nguyên tử có cùng dấu, và đám mây là một cái vòng. Trong hai hàm tiếp theo, một đường thẳng cắt vòng thành nửa cộng và nửa trừ. Hai hàm ấy tốt như nhau, và mọi cách trộn chúng cũng tốt như thế, với đường cắt ở một góc khác. Trong hàm cao nhất, hai nguyên tử kề nhau luôn ngược dấu, và không có hai nguyên tử nào hợp sức với nhau.

::: figure fig:huc-six-functions-of-benzene {fig=q1-12-six-functions-of-benzene width=1}
Sáu hàm của benzene nhìn từ trên xuống. Diện tích của mỗi đĩa tròn tăng theo bình phương của hệ số, màu xanh và màu cam là hai dấu. Các đường nét đứt đi qua những chỗ mà dấu thay đổi. Tổng các bình phương lấy trên những hàm đầy thì bằng nhau ở mọi nguyên tử.
:::

::: pitfall pit:huc-equal-partners (Hai mức bằng nhau là một thứ)
Trong hình, một hàm của cặp thì lớn ở hai nguyên tử và nhỏ ở bốn nguyên tử kia. Hàm còn lại bằng không ở hai nguyên tử. Trông cứ như benzene có những góc đặc biệt. Nó không có góc nào như thế. Hình ảnh của hai hàm tuỳ thuộc vào chỗ bạn bắt đầu đếm, và chỉ *cả hai cùng nhau* mới có ý nghĩa. Hãy cộng các bình phương của chúng, và nguyên tử nào cũng được như nhau. Ai rút ra một sự thật hoá học từ một hàm của cặp như thế là đang đọc sự lựa chọn của người vẽ.
:::

::: check chk:huc-chains-and-rings
1. @fig:huc-check-circle có một vòng năm nguyên tử trong đường tròn. Hãy đọc năm mức. Nếu có sáu electron thì những mức nào đầy?
2. Mức thấp nhất của một mạch có một trăm nguyên tử và mức thấp nhất của một vòng có ba nguyên tử: mức nào thấp hơn?
3. Một mạch và một vòng đều có sáu nguyên tử. Bên nào có bước ngắn hơn ở đường biên?
4. Hàm của mức cao nhất của một mạch có bảy nguyên tử đổi dấu bao nhiêu lần?
:::

::: figure fig:huc-check-circle {fig=q1-12-check-circle width=0.8}
Cho @chk:huc-chains-and-rings. Một đường tròn có bán kính 2, và một hình ngũ giác đứng trên một đỉnh.
:::
