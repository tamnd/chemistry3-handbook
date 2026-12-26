---
title: Phỏng đoán thứ hai
source: content/Q1-quantum-chemistry/09-small-disturbances/02-the-second-guess.md
source_hash: 95110e05
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên sàn nghiêng, electron có một bên rẻ và một bên đắt. Muốn hay ở bên rẻ hơn, hàm của nó phải thay đổi. Nó có thể thay đổi thành gì? Chương 3 đã trả lời: mọi đường cong giữa hai bức tường là một tổng các trạng thái của hộp phẳng. Vậy hàm mới là hàm cũ có trộn thêm *một chút của các trạng thái khác*.

Các trạng thái khác thì nhiều vô tận. Nếu bạn thấy một tổng vô tận ở phía trước và muốn gấp sách lại, thì đừng. Trước hết ta chỉ lấy một láng giềng duy nhất. Với hộp nghiêng, như thế đã cho 99,9 phần trăm của đáp án.

## Một láng giềng {#sec:nud-one-neighbour}

Lấy trạng thái 1 và thêm một chút trạng thái 2. Ở nửa trái cả hai đều dương, nên chúng cộng vào nhau. Ở nửa phải, trạng thái 2 âm, nên nó lấy bớt đi. Đám mây nghiêng sang trái, về bên rẻ (@fig:nud-one-neighbour).

::: figure fig:nud-one-neighbour {fig=q1-09-one-neighbour-is-enough width=1}
Trái: trạng thái 1 và một chút trạng thái 2, vẽ với phần góp 0,2 để bạn nhìn thấy được. Phải: đám mây trước (xám) và sau (tô màu). Nó nghiêng về bên thấp của sàn. Trong hộp nghiêng, phần góp chỉ là 0,032.
:::

Bao nhiêu trạng thái 2 thì vừa? Đó là bài toán hai hàm của Chương 7. Bạn cần hai mức, và bạn cần độ ghép, tức là diện tích
$$ H'_{12} = \int\psi_1\,\hat H'\,\psi_2\,\mathrm{d}\tau. $$ {#eq:nud-coupling}
Ta gọi khoảng cách giữa hai mức là $D = E_2 - E_1$ và viết $b$ cho độ ghép $H'_{12}$. Bậc một đã dời cả hai mức rồi. Với sàn nghiêng, nó dời chúng như nhau, nên ở đây ta có thể bỏ nó ra ngoài và tính từ các mức đã dời.

::: derivation der:nud-one-neighbour (Hai mức ở xa nhau) {lean="none: nghiệm của một phương trình bậc hai và các số hạng đầu của nó; dự định làm trong giai đoạn Lean của tập"}
*Bước 1. Đáp án chính xác.* Hai mức có khoảng cách $D$ và độ ghép $b$ trở thành hai mức mới. Tính từ chính giữa chúng, mỗi mức nằm cách $\sqrt{(D/2)^2 + b^2}$ (@eq:eig-levels). Vậy mức dưới xuống một đoạn
$$ \sqrt{\left(\tfrac{D}{2}\right)^2 + b^2} - \tfrac{D}{2}, $$ {#eq:nud-exact-two}
còn mức trên lên cũng một đoạn ấy.

*Bước 2. Độ ghép nhỏ.* Lấy $D/2$ ra ngoài căn. Còn lại $\sqrt{1 + 4b^2/D^2}$. Khi $x$ nhỏ, căn của $1 + x$ gần bằng $1 + \tfrac12x$ (@sec:apx-small-table), nên
$$ \tfrac{D}{2}\left(1 + \frac{2b^2}{D^2}\right) - \tfrac{D}{2} = \frac{b^2}{D}. $$

*Bước 3. Phần góp.* Với mức dưới, hàng thứ nhất của phương trình ma trận nói $E_1c_1 + bc_2 = Ec_1$, và hàng thứ hai nói $bc_1 + E_2c_2 = Ec_2$. Khi $c_1$ gần bằng 1 và $E$ gần bằng $E_1$, hàng thứ hai cho
$$ c_2 = -\frac{b}{D}. $$ {#eq:nud-share}
:::

Vậy độ dời là *bình phương* của độ ghép, chia cho khoảng chênh. Hãy đọc cả hai phần. Bình phương nói rằng dấu của độ ghép không quan trọng. Dấu chỉ quyết định đám mây nghiêng về bên nào. Khoảng chênh nói rằng một láng giềng gần đáng kể hơn một láng giềng xa (@fig:nud-gap).

::: example ex:nud-tilted-floor (Sàn nghiêng, bậc hai)
*Độ nghiêng 0,2 eV đẩy mức thấp nhất của hộp xuống bao xa, ngoài phần của bậc một?*

*Độ ghép.* Diện tích $\int\psi_1\,x\,\psi_2\,\mathrm{d}x$ là $-\frac{16L}{9\pi^2} = -0{,}1801$ nm với hộp của ta. Độ nghiêng là 0,2 eV trên mỗi nm. Vậy $b = -0{,}0360$ eV.

*Khoảng chênh.* $D = 4E_1 - E_1 = 3 \times 0{,}3760 = 1{,}128$ eV.

*Độ dời.* $b^2/D = 0{,}001298/1{,}128 = 0{,}00115$ eV. Mức đi xuống, 1,15 meV.

*Phần góp.* $c_2 = 0{,}0360/1{,}128 = 0{,}032$. Một phép đo sẽ thấy electron ở trạng thái 2 trong 0,1 phần trăm số lần.

*Tất cả cùng nhau.* Mức nằm ở $0{,}37603 + 0{,}10000 - 0{,}00115 = 0{,}47488$ eV. Lời giải chính xác cho 0,47488 eV.
:::

Đám mây cũng đã dời. Vị trí trung bình của electron đi từ 0,500 đến 0,4885 nm, tức là 11,5 pm. Đó là $2c_2$ nhân với diện tích trong ví dụ. Vậy vị trí thay đổi theo nhịp của nhiễu loạn, còn năng lượng thay đổi theo bình phương của nó.

::: figure fig:nud-levels-push {fig=q1-09-levels-push width=1}
Hai mức có độ ghép thì đẩy nhau ra xa. Mức dưới xuống $b^2/D$, và mức trên lên cũng một đoạn như thế. Mức trên nhận phần góp mang dấu kia, và đám mây của nó nghiêng về bên đắt.
:::

Mức trên trong @fig:nud-levels-push đáng được nhìn một chút. Trạng thái 2 nhận một mẩu trạng thái 1 mang dấu *kia*. Vậy đám mây của nó nghiêng về bên cao của sàn, và năng lượng của nó đi lên. Hai mức ghép với nhau thì luôn tách ra xa nhau.

## Một nửa phải trả lại {#sec:nud-half}

Hộp nghiêng được lợi năng lượng vì đám mây đi về bên rẻ. Ở đó nó được lợi bao nhiêu? Trung bình của độ nghiêng giảm $2b^2/D$. Nhưng mức chỉ xuống có $b^2/D$. Nửa kia đâu rồi?

Nó đã được trả cho việc trộn. Một phần góp của trạng thái 2 tốn năng lượng, vì trạng thái 2 nằm cao hơn một khoảng $D$. Xác suất là $c_2^2 = b^2/D^2$, nhân với khoảng chênh thì được $b^2/D$. Vậy sổ thu chi là
$$ \underbrace{-\frac{2b^2}{D}}_{\text{được lợi ở bên rẻ}} + \underbrace{\frac{b^2}{D}}_{\text{trả cho việc trộn}} = -\frac{b^2}{D}. $$ {#eq:nud-account}

Bạn đã biết cuốn sổ này từ một cái lò xo. Hãy treo một quả nặng vào nó. Quả nặng cho đi năng lượng, lò xo giữ lấy một nửa, và nửa còn lại là cái bạn được. Một đám mây ở trạng thái thấp nhất chính là một cái lò xo như thế, và khoảng chênh cho biết nó cứng đến đâu. Khoảng chênh lớn là đám mây cứng. Hãy nhớ con số một nửa này. Nó trở lại ở mục sau.

::: figure fig:nud-gap {fig=q1-09-gap-and-coupling width=0.95}
Độ dời theo khoảng cách của hai mức, với cùng một độ ghép $b$. Đường cong $b^2/D$ của bậc hai chạy đến vô cực khi hai mức lại gần nhau. Độ dời chính xác thì luôn hữu hạn và kết thúc ở $b$. Ở khoảng cách bằng bốn lần độ ghép, hai đường khác nhau 6 phần trăm, và xa hơn nữa thì khác ít hơn.
:::

## Và mọi trạng thái khác {#sec:nud-others}

Bây giờ hãy cho mọi trạng thái trộn vào. Việc này cần thêm một suy nghĩ và không cần ý mới nào.

::: derivation der:nud-second-order (Mỗi láng giềng có một cái núm riêng) {lean="none: điểm thấp nhất của một parabol cho mỗi phần góp; dự định làm trong giai đoạn Lean của tập"}
*Bước 1. Phỏng đoán.* Lấy $\phi = \psi_0 + c_1\psi_1 + c_2\psi_2 + \cdots$, trong đó $\psi_0$ là trạng thái ta đang hỏi và mọi phần góp đều nhỏ. Chúng cỡ bằng nhiễu loạn.

*Bước 2. Năng lượng của nó, đến bậc hai.* Mỗi phần góp $c_j$ mang vào hai phần. Nó được lợi nhờ độ ghép, $2c_jH'_{j0}$, và nó trả giá cho khoảng chênh, $c_j^2\,(E_j - E_0)$. Một tích của hai phần góp và một độ ghép thuộc bậc ba, và ta bỏ nó đi. Vậy
$$ E = E_0 + E^{(1)} + \sum_j\left[\,2c_jH'_{j0} + c_j^2\,(E_j - E_0)\right]. $$ {#eq:nud-knobs}

*Bước 3. Vặn mỗi núm đến chỗ tốt nhất.* Các ngoặc không dính gì đến nhau. Mỗi ngoặc là một parabol theo một phần góp. Độ dốc $2H'_{j0} + 2c_j(E_j - E_0)$ của nó bằng 0 ở
$$ c_j = -\frac{H'_{j0}}{E_j - E_0}. $$ {#eq:nud-shares}

*Bước 4. Đặt trở lại.* Phần lợi gấp đôi phần phải trả, và ngoặc cho $-\lvert H'_{j0}\rvert^2/(E_j - E_0)$.
:::

::: law law:nud-second-order (Bậc hai) {evidence=lab:nud-soft-atoms lean="none: một phát biểu về độ cong của một mức; dự định làm trong giai đoạn Lean của tập"}
Năng lượng của một trạng thái 0 có mức của riêng mình thay đổi ở bậc hai một lượng
$$ E^{(2)} = -\sum_j \frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}, $$ {#eq:nud-second-order}
trong đó tổng chạy qua mọi trạng thái $j$ khác.
:::

Với trạng thái thấp nhất, đó là phỏng đoán tốt nhất của Chương 7 với những bước rất nhỏ. Với một trạng thái cao hơn, ta không tìm chỗ thấp nhất. Ta tìm chỗ có độ dốc bằng 0, và kết quả có cùng dạng. Khi ấy vài khoảng chênh là số âm.

::: figure fig:nud-all-others {fig=q1-09-all-the-others width=1}
Mỗi trạng thái góp gì vào bậc hai của mức thấp nhất, với sàn nghiêng (trái) và với cái bướu 1 eV ở giữa (phải). Sàn nghiêng chỉ ghép trạng thái 1 với các trạng thái chẵn, và trạng thái chẵn đầu tiên làm hết mọi việc. Cái bướu chỉ ghép nó với các trạng thái lẻ, và ở đây tổng chậm hơn.
:::

Hãy nhìn hai bên của @fig:nud-all-others. Trong hộp nghiêng, trạng thái 2 cho 1,1505 meV, trạng thái 4 cho 0,0015 meV và trạng thái 6 gần như không cho gì. Với cái bướu hẹp, các phần là 12,2; 3,6 và 1,4 meV cho các trạng thái 3, 5 và 7. Một cái bướu hẹp cần một chỗ lõm hẹp trong đám mây, và muốn có nó thì bạn cần những sóng nhanh. Vậy tổng hội tụ chậm, và một láng giềng là không đủ: nó cho hai phần ba. Chữ "gần" trong câu "láng giềng gần đáng kể hơn" chỉ là một nửa của quy tắc. Nửa kia là độ ghép.

Có những độ ghép bằng 0, và bạn thấy được điều đó mà không cần tính. Độ nghiêng có một dấu ở bên trái điểm giữa và dấu kia ở bên phải, nếu bạn tính từ trung bình của nó. Các trạng thái 1 và 3 đều có bên trái và bên phải như nhau. Trong tích, hai nửa triệt tiêu nhau. Vậy sàn nghiêng không ghép 1 với 3. Lập luận này không cần một con số nào.

## Luôn đi xuống {#sec:nud-always-down}

Bậc hai mang dấu gì? Các tử số là bình phương, nên chỉ các khoảng chênh có tiếng nói. Với trạng thái thấp nhất, mọi láng giềng đều nằm trên nó, và mọi khoảng chênh đều dương. Vậy *bậc hai hạ mức thấp nhất xuống, dù nhiễu loạn là gì đi nữa* (@fig:nud-always-down).

::: figure fig:nud-always-down {fig=q1-09-always-down width=0.9}
Mỗi láng giềng đẩy một mức ra xa mình. Với mức thấp nhất, mọi láng giềng đều đẩy từ phía trên, nên nó đi xuống. Mức ở giữa thì bị đẩy từ cả hai phía.
:::

Đó là câu trả lời cho câu hỏi về cái bướu. Đường thẳng của bậc một là độ dốc tại số 0. Bậc hai uốn đường cong xuống, dù là bướu hay là hố. Và nó khớp với Chương 7, chương đã nói rằng phỏng đoán thứ nhất quá cao.

::: example ex:nud-level-two (Một mức có láng giềng ở cả hai phía)
*Độ nghiêng 0,2 eV làm gì với mức 2 của hộp, ở bậc hai?*

*Từ phía dưới.* Trạng thái 1 nằm cách −1,128 eV, và độ ghép là −0,0360 eV. Vậy nó cho $+1{,}150$ meV.

*Từ phía trên.* Trạng thái 3 nằm ở $9E_1$, nên khoảng chênh của nó là $5E_1 = 1{,}880$ eV. Độ ghép của 2 và 3 là −0,0389 eV. Nó cho $-0{,}0389^2/1{,}880 = -0{,}805$ meV.

*Cùng nhau.* Trạng thái 5 thêm −0,002 meV. Tổng là $+0{,}343$ meV. Mức 2 đi *lên*, vì láng giềng ở dưới nó gần hơn. Lời giải chính xác cho +0,343 meV.
:::

::: check chk:nud-second
1. Một độ ghép 0,02 eV nối hai mức cách nhau 0,5 eV. Mỗi mức dời bao xa? Độ dời thành bao nhiêu nếu nhiễu loạn mạnh gấp ba?
2. Trong @fig:nud-check-sign, một mức có một láng giềng ở trên và một ở dưới. Hai độ ghép như nhau. Mức ấy đi lên hay đi xuống?
3. Độ nghiêng bị đổi dấu, nên bên thấp bây giờ là bên phải. Cái gì thay đổi: bậc một, bậc hai, hay đám mây?
4. "Bậc hai của mức thấp thứ nhì phải là số dương." Câu này có đúng không?
:::

::: figure fig:nud-check-sign {fig=q1-09-check-sign width=0.8}
Cho câu 2 của phần tự kiểm tra. Mức ở giữa có một láng giềng thấp hơn nó 1 eV và một láng giềng cao hơn nó 2 eV, với cùng một độ ghép 0,1 eV đến cả hai.
:::

Bây giờ bạn đã có công cụ. Ta hãy mang nó đến một nguyên tử.
