---
title: Khi các mức bằng nhau
source: content/Q1-quantum-chemistry/09-small-disturbances/04-when-levels-are-equal.md
source_hash: 4ef3f630
translator: agent:vi-2026-12
reviewed_by: ""
---

Mức thứ hai của hydrogen có bốn hàm cùng năng lượng: 2s và ba hàm 2p. Hãy đặt một trường lên nó và dùng bậc hai. Láng giềng gần nhất của 2s là 2p, và khoảng chênh bằng 0. Công thức bảo: hãy chia cho 0.

Một công thức làm như thế là muốn nói với bạn điều gì đó. Bậc hai đã nói "một chút của trạng thái kia trộn vào, và khoảng chênh kìm nó lại". Ở đây không có gì kìm nó cả.

## Trộn hết mức {#sec:nud-full-mixing}

Hãy trở lại với hai mức, và làm cho khoảng chênh $D$ nhỏ dần. Đáp án chính xác cho độ dời là $\sqrt{(D/2)^2 + b^2} - D/2$. Khi khoảng chênh lớn, nó là $b^2/D$, một bình phương. Khi $D = 0$, nó là $b$. Lúc ấy độ dời lớn bằng chính độ ghép, không có bình phương và không có mẫu số nhỏ nào. Và các phần góp thì không nhỏ. Hai trạng thái trộn nửa này nửa kia, dù độ ghép yếu đến đâu.

::: figure fig:nud-gap-closes {fig=q1-09-gap-closes interactive=gap-closes width=1}
Hai mức theo độ mạnh của nhiễu loạn, với ba khoảng chênh. Khi khoảng chênh lớn, các đường cong bắt đầu nằm ngang, như những parabol. Khi khoảng chênh bằng 0, chúng là hai đường thẳng ngay từ lúc đầu.
:::

Làm sao một nhiễu loạn yếu lại có tác dụng như vậy? Hãy nghĩ đến một viên bi trên mặt bàn phẳng. Cú đẩy nhỏ nhất cũng làm nó lăn đi, còn viên bi trong một cái bát thì chỉ rung nhẹ. Hai mức có năng lượng bằng nhau chính là mặt bàn phẳng ấy. Mọi cách trộn 2s và 2p đều có cùng một năng lượng, nên không cách trộn nào hơn cách nào. Trường sẽ chọn.

Điều này cho ta một cách làm với các mức bằng nhau. Trước hết hãy hỏi nhiễu loạn xem những cách trộn nào không còn bị nó ghép với nhau nữa. Nói cách khác, hãy giải ma trận của nhiễu loạn cho các trạng thái bằng nhau, như ở Chương 7. Sau đó bậc một lại đúng, cho từng cách trộn ấy.

::: derivation der:nud-second-level (Mức thứ hai của hydrogen trong trường) {lean="none: một tích phân và một ma trận có hai hàng; dự định làm trong giai đoạn Lean của tập"}
Ta tính bằng bohr và hartree, và nhiễu loạn là $Fz$.

*Bước 1. Ai được ghép?* Các hàm 2p hướng theo $x$ và $y$ có hai nửa bằng nhau ở $z$ và ở $-z$, và 2s cũng thế. Vậy với cả ba hàm này, trung bình của $z$ bằng 0. Một tích của $z$ với một thừa số $x$ hoặc $y$ thì đổi dấu cùng với $x$ hoặc với $y$, nên hàm 2p theo $x$ và hàm 2p theo $y$ không được ghép với gì cả. Chỉ còn lại một độ ghép, giữa 2s và hàm 2p theo $z$.

*Bước 2. Độ ghép.* Hai hàm là
$$ \psi_{2\mathrm{s}} = \frac{(2 - r)\,\mathrm{e}^{-r/2}}{4\sqrt{2\pi}}, \qquad \psi_{2\mathrm{p}} = \frac{z\,\mathrm{e}^{-r/2}}{4\sqrt{2\pi}}. $$
Trong tích với $z$ có $z^2$, và trong một đám mây tròn, trung bình của nó là $r^2/3$. Một lớp vỏ mỏng có thể tích $4\pi r^2\,\mathrm{d}r$. Vậy
$$ \int\psi_{2\mathrm{s}}\,z\,\psi_{2\mathrm{p}}\,\mathrm{d}\tau = \frac{1}{24}\int_0^\infty(2r^4 - r^5)\,\mathrm{e}^{-r}\,\mathrm{d}r = \frac{48 - 120}{24} = -3. $$ {#eq:nud-minus-three}

*Bước 3. Ma trận.* Trên đường chéo là hai số 0, tính từ $-\tfrac18$, vì mỗi hàm có trọng lượng bằng nhau ở hai bên. Bên cạnh đường chéo là $-3F$. Ma trận có các hàng $(0, -3F)$ và $(-3F, 0)$ có các giá trị riêng $+3F$ và $-3F$.

*Bước 4. Các hàm trộn.* Đó là $(\psi_{2\mathrm{s}} \pm \psi_{2\mathrm{p}})/\sqrt2$. Trong một hàm, đám mây nghiêng lên, trong hàm kia nó nghiêng xuống (@fig:nud-two-and-two).
:::

::: figure fig:nud-two-and-two {fig=q1-09-two-and-two width=1}
Hàm 2s và hàm 2p, rồi tổng và hiệu của chúng. Xanh lam là cộng và cam là trừ: đó là dấu của hàm chứ không phải điện tích. Ở hàng dưới, đám mây của hai hàm trộn nghiêng về hai phía, tính trung bình là 3 bohr.
:::

Các hàm mới có sẵn một moment lưỡng cực ngay từ đầu, $3\,ea_0$. Trường không phải tạo ra nó. Trường chỉ phải chọn hàm trộn. Vậy năng lượng là tích đơn giản của moment lưỡng cực và trường, và nó tỉ lệ với luỹ thừa *thứ nhất* của trường.

::: example ex:nud-second-level (Vẫn trường ấy, lên một mức)
*Trường của @ex:nud-how-small, $10^7$ V/m, tác dụng lên mức thứ hai của hydrogen. Mức ấy bị tách ra bao xa?*

*Độ dời.* $3F = 3 \times 1{,}945\times10^{-5} = 5{,}83\times10^{-5}$ hartree, lên và xuống. Đó là $\pm1{,}59$ meV, hay $\pm12{,}8$ trên xentimét.

*Các mức.* Một mức đi xuống, một mức đi lên, và hai mức còn lại đứng yên. Vậy có ba vị trí: $-1{,}59$ meV, 0 (hai lần) và $+1{,}59$ meV.

*So sánh.* Mức thứ nhất đã dời $2{,}3\times10^{-8}$ eV. Mức thứ hai dời xa hơn gần 70 000 lần, trong cùng một trường.
:::

::: figure fig:nud-straight-or-square {fig=q1-09-straight-or-square width=1}
Mức 1 và mức 2 của hydrogen theo trường. Hai khung có cùng một thang năng lượng. Mức thứ nhất dường như không động đậy. Mức thứ hai mở ra như một cái kéo.
:::

Bây giờ bạn trả lời được phần thứ hai của câu dự đoán. Nếu trường mạnh gấp đôi, mức thứ nhất dời xa gấp bốn, còn mức thứ hai dời xa gấp đôi.

## Một vạch thành nhiều vạch {#sec:nud-stark}

Một sự tách 1,6 meV thì dễ thấy trong phổ. Năm 1913, người ta đã thấy nó.

::: experiment xp:nud-stark (Một ngọn đèn trong trường, 1913)
*Câu hỏi.* Một nam châm làm tách các vạch của nhiều nguyên tử, và người ta đã biết điều đó. Một điện trường có làm tách vạch không?

*Người ta đã làm gì.* Ở Aachen, Johannes Stark cho hydrogen phát sáng bên trong một điện trường mạnh và nhìn hai vạch của nó qua một phổ kế, một vạch xanh lam lục và một vạch tím. (Đây là lịch sử. Loại đèn này cần điện áp cao, và nó không có chỗ ở nhà hay trong lớp học.)

*Người ta đã thấy gì.* Tháng 12 năm 1913, ông viết cho tạp chí *Nature* rằng mỗi vạch trong hai vạch ấy "bị điện trường tách thành năm thành phần". Ở ba thành phần giữa, ánh sáng dao động ngang với trường, còn ở hai thành phần ngoài thì dọc theo trường [@stark1913].

*Nó nói điều gì.* Các mức của hydrogen có tham gia thì bị trường tách ra. Một nguyên tử tròn chỉ có một mức cho mỗi năng lượng sẽ cho một độ dời bé tí và không tách.
:::

::: figure fig:nud-lamp {fig=q1-09-lamp-in-a-field width=1}
Một vạch thành nhiều vạch. Vạch đỏ của hydrogen trong một trường, tính ở bậc một từ mức 2 và mức 3. Mức trên có năm vị trí và mức dưới có ba, và mỗi bước nhảy giữa chúng là một vạch. Hình không cho biết độ mạnh của các vạch.
:::

Năm 1913 không ai tính được điều này. Paul Epstein tìm ra công thức vào năm 1916, bằng lí thuyết cũ về các quỹ đạo. Năm 1926, Erwin Schrödinger tính lại nó bằng những sóng mới của mình, trong bài thứ ba của loạt bài lớn. Ở đó, trước hết ông dựng phương pháp của chương này. Câu ông viết cho bậc một là câu mà bây giờ bạn đọc được không cần ai giúp: ở phép gần đúng thứ nhất, nhiễu loạn của năng lượng "bằng hàm nhiễu loạn, lấy trung bình trên chuyển động chưa bị nhiễu loạn" [@schrodinger1928]. Kết quả là công thức của Epstein, và đó là một lí lẽ mạnh ủng hộ các sóng.

## Gần bằng nhau {#sec:nud-nearly}

Trong một nguyên tử hydrogen thật, 2s và 2p có bằng nhau không? Không, nếu tính đến chữ số cuối cùng. Các bảng của NIST đặt mức 2p thấp nhất ở dưới 2s 0,035 cm⁻¹, và mức 2p kia ở trên nó 0,33 cm⁻¹ [@kramida2024]. Phương trình của Chương 5 bỏ qua thuyết tương đối và vài hiệu ứng nhỏ hơn nữa, và đây là chỗ chúng lộ ra. Các khoảng chênh ấy bé tí so với độ ghép của @ex:nud-second-level, 12,8 cm⁻¹. Vậy trường thắng, và sự tách đi theo đường thẳng.

Trong một trường *yếu* thì ngược lại. Nếu độ ghép nhỏ hơn khoảng chênh nhiều, mỗi mức cảm thấy trường dưới dạng bình phương. Ranh giới ở đâu? Nó nằm ở chỗ độ ghép $3F$ lớn bằng khoảng chênh 0,33 cm⁻¹. Đó là ở chừng $3\times10^5$ V/m. Dưới nó là các parabol, trên nó là các đường thẳng, và ở giữa thì phải dùng ma trận đầy đủ (@fig:nud-gap-closes).

Vậy "bằng nhau" không phải là một tính chất của hai mức. Nó là một phép so sánh: *chúng có ở gần nhau hơn tầm với của nhiễu loạn không?* Nếu có, hãy đặt cả hai vào chung một ma trận. Nếu không thì bậc hai là đủ tốt. Trong một bài toán, bạn có thể làm cả hai việc: các trạng thái gần nhau vào một ma trận nhỏ, mọi trạng thái ở xa thì theo @law:nud-second-order.

Bạn có thể cảm thấy điều này bằng đôi tay. Trong @lab:eig-pendulums, hai cái túi đựng đồng xu treo trên cùng một sợi dây chùng và trao cho nhau nhịp đung đưa của mình. Hai con lắc bằng nhau là hai mức bằng nhau, và nhịp đung đưa đi sang *hết*, dù sợi dây ghép chúng yếu đến đâu. Chỉ có thời gian là dài thêm. Bây giờ là một câu hỏi mới cho bài thực hành ấy, với mọi quy tắc an toàn ở trang của nó: *sự trao đổi thay đổi thế nào nếu một sợi chỉ ngắn hơn sợi kia một phần mười?* Hãy viết ra một phỏng đoán trước khi làm. Chúng tôi đã tính cho các kích thước của bài thực hành. Sự trao đổi trở nên *nhanh hơn*, chừng 16 s thay cho 20 s. Nhưng nó không còn trọn vẹn nữa: ở lúc nhỏ nhất, nhịp đung đưa của túi thứ nhất vẫn còn lớn hơn một nửa lúc đầu một chút. Khoảng chênh kìm sự trộn lại. (Chưa có người nào làm thử việc này.)

::: check chk:nud-equal
1. Một trường $F$ làm tách mức thứ hai của hydrogen. Nó làm gì với mức thứ hai của một *cái hộp*, nếu nó tác dụng dọc theo hộp?
2. Trong @fig:nud-check-equal, bạn thấy các mức thấp nhất của ba phân tử theo trường. Phân tử nào có hai mức bằng nhau khi không có trường? Phân tử nào có hai mức gần bằng nhau?
3. Hai mức bằng nhau có độ ghép 0,01 eV. Các mức mới là gì, và hệ ở mỗi trạng thái trong hai trạng thái cũ với xác suất bao nhiêu?
4. Vì sao mức thứ ba của hydrogen tách thành *năm* vị trí chứ không phải chín, dù có chín hàm thuộc về nó? Hãy đưa ra một lí do bằng lời. (@exr:nud-three-equal)
:::

::: figure fig:nud-check-equal {fig=q1-09-check-equal-levels width=1}
Cho câu 2 của phần tự kiểm tra. Hai mức thấp nhất của ba phân tử tự đặt ra A, B và C theo điện trường.
:::

Bạn đã có hai công cụ và một quy tắc để chọn. Đến lúc làm cho chúng hỏng.
