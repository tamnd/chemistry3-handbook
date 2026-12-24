---
title: Ma trận là một cái máy
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/01-a-matrix-is-a-machine.md
source_hash: feeddb94
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nước, glucose có hai dạng, và các nhà hoá học gọi chúng là α và β. Chúng khác nhau ở vị trí của một nhóm OH. Một phân tử ở dạng này biến thành dạng kia rồi biến trở lại, hết lần này đến lần khác, không cần ai giúp. Có người hoà tan glucose mà lúc đầu toàn là dạng α, ở 25 °C. Mười lăm phút sau, trong cốc có gì?

Các tốc độ đo được [@hudson1917; @hudson1917a] cho câu trả lời, làm tròn đến từng phân tử. Trong 100 phân tử α, sau 15 phút có 80 phân tử vẫn là α và 20 phân tử là β. Nếu bạn bắt đầu với 100 phân tử β thì sau cùng thời gian ấy, 11 phân tử là α và 89 là β. @fig:eig-two-flasks cho thấy cả hai.

::: figure fig:eig-two-flasks {fig=f1-09-two-flasks width=1}
Mười lăm phút trong hai cái cốc. Vòng tròn đặc là α, vòng tròn rỗng là β. Hai kết quả đứng cạnh nhau trong một bảng, mỗi điểm xuất phát một cột.
:::

Bây giờ hãy rót một cốc thứ ba với 100 α và 50 β. Bạn không cần đo lại lần nào cho nó. Các phân tử ở xa nhau, và không phân tử nào biết trong cốc còn có gì khác. Vậy 100 α làm đúng như trong cốc thứ nhất, và 50 β làm bằng một nửa của 100 β trong cốc thứ hai. Hãy cộng hai kết quả:
$$ 100 \begin{pmatrix} \qty{0.80}{} \\ \qty{0.20}{} \end{pmatrix} + 50 \begin{pmatrix} \qty{0.11}{} \\ \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} 80 + \qty{5.5}{} \\ 20 + \qty{44.5}{} \end{pmatrix} = \begin{pmatrix} \qty{85.5}{} \\ \qty{64.5}{} \end{pmatrix}. $$
Lúc đầu có 150 phân tử, và lúc cuối cũng 150. Đừng bận tâm vì có nửa phân tử: hãy đọc các con số là milimol, hoặc là trung bình của nhiều cốc.

Hai thí nghiệm là đủ cho *mọi* hỗn hợp. Sức mạnh của một bảng số nằm ở đó.

## Các cột nói hai mũi tên đơn vị đi đến đâu {#sec:eig-columns}

Hãy viết một hỗn hợp thành một mũi tên. Thành phần thứ nhất là lượng α, thành phần thứ hai là lượng β. α tinh khiết là một mũi tên chỉ sang phải, còn β tinh khiết là một mũi tên chỉ lên trên. Mười lăm phút nhận một mũi tên và trả lại một mũi tên khác, như trong @fig:eig-machine.

::: figure fig:eig-machine {fig=f1-09-machine width=1}
Hỗn hợp (100; 50) đi vào và (85,5; 64,5) đi ra. Bước sang phải trở thành một bội của cột thứ nhất, và bước lên trên trở thành một bội của cột thứ hai.
:::

::: definition def:eig-matrix (Ma trận và mũi tên)
[Ma trận]{.idx} là một bảng số xếp thành hàng và cột. Nó tác dụng lên một mũi tên có số thành phần bằng số cột của ma trận. Với hai thành phần,
$$ \mathsf{M}\mathbf{v} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = x\begin{pmatrix} a \\ c \end{pmatrix} + y\begin{pmatrix} b \\ d \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}. $$ {#eq:eig-matrix-arrow}
:::

Dạng cuối cùng là quy tắc của @sec:bal-machine: đi dọc một hàng và xuống theo cột, nhân rồi cộng. Dạng đứng trước nó nói được nhiều hơn. *Cột thứ nhất là chỗ mà mũi tên đơn vị (1; 0) đến, và cột thứ hai là chỗ mà (0; 1) đến.* Muốn thử, hãy đặt $x = 1$ và $y = 0$ vào phương trình. Trong sách, ma trận được in bằng chữ hoa không chân, $\mathsf{M}$, và mũi tên được in đậm, $\mathbf{v}$. Khi viết tay, bạn muốn viết cả hai thế nào cũng được, miễn là bạn biết cái nào là cái nào.

Với glucose, mười lăm phút là
$$ \mathsf{M} = \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.20}{} & \qty{0.89}{} \end{pmatrix}. $$ {#eq:eig-sugar}
Đọc một cột từ trên xuống là bạn theo dõi một dạng: α trở thành những gì. Đọc ngang một hàng là bạn gom một dạng lại: α ở lúc cuối từ đâu mà có. Mỗi cột có tổng bằng 1, vì không có glucose nào mất đi.

Bảng của một phép quay trong Chương 8 cũng là một ma trận. Hai cột của nó là chỗ mới của hai mũi tên đơn vị, và bạn đã viết nó ra đúng theo cách ấy. Vậy cùng một quy tắc vừa quay các phân tử, vừa cho một dung dịch già đi mười lăm phút. Hai việc ấy có gì chung? @fig:eig-unit-square cho thấy điều đó trên cả một tờ giấy kẻ ô.

::: figure fig:eig-unit-square {fig=f1-09-unit-square width=1}
Giấy kẻ ô trước và sau khi ma trận của @eq:eig-sugar tác dụng. Mọi ô vuông đều trở thành cùng một hình xiên. Các đường thẳng vẫn thẳng, và điểm không vẫn ở chỗ cũ.
:::

Một chỗ trên giấy là chừng ấy bước sang phải và chừng ấy bước lên trên. Qua cái máy, nó vẫn là chừng ấy bước, nhưng là những bước *mới*. Vì thế mọi ô vuông thay đổi như nhau. Một ma trận có thể quay tờ giấy, kéo dài nó, làm nó xiên đi, soi gương nó hay ép nó bẹp xuống. Nó không uốn cong được một đường thẳng, và nó không dời được điểm không. Khi mũi tên đi vào dài gấp đôi thì mũi tên đi ra cũng dài gấp đôi.

::: pitfall pit:eig-linear (Không phải sự thay đổi nào cũng là ma trận)
Ma trận dùng được khi mỗi phân tử tự làm việc của mình. Giả sử hai phân tử phải gặp nhau mới phản ứng, như trong @sec:req-second. Khi ấy, lượng chất gấp đôi cho sự thay đổi nhiều hơn gấp đôi, và không bảng số cố định nào mô tả được mười lăm phút ấy. Hãy thử bằng một câu hỏi: điểm xuất phát gấp đôi có cho kết quả gấp đôi không?
:::

## Hai cái máy nối tiếp nhau {#sec:eig-product}

Sau mười lăm phút thứ nhất là mười lăm phút thứ hai. α tinh khiết đã trở thành (0,80; 0,20). Hãy cho nó qua máy một lần nữa:
$$ \qty{0.80}{} \begin{pmatrix} \qty{0.80}{} \\ \qty{0.20}{} \end{pmatrix} + \qty{0.20}{} \begin{pmatrix} \qty{0.11}{} \\ \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} \qty{0.662}{} \\ \qty{0.338}{} \end{pmatrix}. $$
Làm như thế với β tinh khiết, lúc này đã là (0,11; 0,89), và bạn được (0,186; 0,814). Hai kết quả ấy là các cột của một ma trận mới. Nó làm trong một bước điều mà ma trận cũ làm trong hai bước (@fig:eig-table-times-table).

::: definition def:eig-product (Tích của hai ma trận)
[Tích của hai ma trận]{.idx} $\mathsf{N}\mathsf{M}$ là ma trận làm $\mathsf{M}$ trước rồi làm $\mathsf{N}$ sau. Mỗi cột của $\mathsf{M}$ đi qua cái máy $\mathsf{N}$, và các kết quả là các cột của tích.
:::

::: figure fig:eig-table-times-table {fig=f1-09-table-times-table width=1}
Ma trận của 15 phút nhân với chính nó là ma trận của 30 phút. Một hàng của bảng bên trái gặp một cột của bảng bên phải, và mỗi lần gặp cho một con số.
:::

Khi tính bằng số, đó lại là quy tắc hàng nhân cột. Muốn có con số ở hàng thứ nhất và cột thứ hai, hãy lấy hàng thứ nhất của ma trận bên trái và cột thứ hai của ma trận bên phải.

Hãy nhìn một tích trong đó, $0{,}11 \times 0{,}20 = 0{,}022$. Nó có ý nghĩa. Đó là phần của những phân tử α đã thành β trong mười lăm phút đầu rồi trở về trong mười lăm phút sau. Tổng $0{,}80 \times 0{,}80 + 0{,}11 \times 0{,}20$ đếm hai cách để là α sau nửa giờ: ở lại cả hai lần, hoặc đi rồi về. Quy tắc hàng nhân cột cộng mọi con đường đi qua chặng giữa.

Bây giờ, muốn có ma trận của một giờ, bạn chỉ phải nhân thêm một lần, và muốn có ma trận của hai giờ thì thêm một lần nữa: 15 phút, 30, 60, 120. Sau bốn giờ, hai cột là (0,357; 0,643) và (0,354; 0,646), gần như một. Hầu như không ai còn nói được bạn đã bắt đầu với gì. Mục sau sẽ xem xét điều này.

## Thứ tự là quan trọng {#sec:eig-order}

Với các con số, 3 nhân 5 cũng là 5 nhân 3. Với các cái máy thì không như thế. Giả sử bạn có một enzyme phá huỷ β và không động đến α. Bạn dùng nó cho đến khi một nửa số β đã hết, nhanh đến mức trong lúc ấy không có gì khác xảy ra. Bước này cũng có một ma trận. α tinh khiết đi đến (1; 0), và β tinh khiết đi đến (0; 0,5):
$$ \mathsf{E} = \begin{pmatrix} 1 & 0 \\ 0 & \qty{0.5}{} \end{pmatrix}. $$

Hãy lấy một cốc α tinh khiết, 100 phần. Nếu bạn chờ 15 phút rồi mới dùng enzyme, bạn có (80; 20) rồi (80; 10). Nếu bạn dùng enzyme trước, nó chẳng tìm thấy β nào. Sau đó bạn chờ, và cuối cùng có (80; 20). @fig:eig-order-counts có cả hai cách.

::: figure fig:eig-order-counts {fig=f1-09-order-counts width=1}
Vẫn hai bước ấy theo hai thứ tự, từ cùng một điểm xuất phát. Lượng α tính sang phải, bắt đầu từ 60, và lượng β tính lên trên.
:::

::: example ex:eig-order (Cả hai tích)
*Chờ rồi lấy đi.* Các cột của $\mathsf{M}$ đi qua $\mathsf{E}$. Nó để yên thành phần thứ nhất và giảm thành phần thứ hai còn một nửa:
$$ \mathsf{E}\mathsf{M} = \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.10}{} & \qty{0.445}{} \end{pmatrix}. $$
*Lấy đi rồi chờ.* Các cột của $\mathsf{E}$ đi qua $\mathsf{M}$. Cột thứ nhất, (1; 0), cho cột thứ nhất của $\mathsf{M}$. Cột thứ hai, (0; 0,5), cho một nửa của cột thứ hai:
$$ \mathsf{M}\mathsf{E} = \begin{pmatrix} \qty{0.80}{} & \qty{0.055}{} \\ \qty{0.20}{} & \qty{0.445}{} \end{pmatrix}. $$
Hai bảng khác nhau ở hai chỗ. Vậy $\mathsf{E}\mathsf{M}$ và $\mathsf{M}\mathsf{E}$ là hai cái máy khác nhau.
:::

Người nấu ăn nào cũng biết điều này. Bóc vỏ trứng rồi luộc thì khác hẳn luộc trứng rồi bóc vỏ. Tích của các ma trận giữ thứ tự ngay trong cách viết, và ta đọc nó từ bên phải: trong $\mathsf{E}\mathsf{M}\mathbf{v}$, ma trận đứng cạnh mũi tên làm việc trước.

::: check chk:eig-machine
1. Một ma trận có các hàng (2; 0) và (0; 1). Hai mũi tên đơn vị đi đến đâu? Một ô vuông trở thành hình gì?
2. Dùng @eq:eig-sugar cho một cốc có 200 α và 100 β. Sau 15 phút, trong cốc có gì? Bạn có lấy được câu trả lời từ @fig:eig-machine mà không cần tính lại không?
3. Bảng của phép quay 90° có các cột (0; 1) và (−1; 0). Hãy nhân nó với chính nó. Kết quả là phép quay nào?
4. Tấm gương đổi dấu thành phần thứ hai có các cột (1; 0) và (0; −1). Phép quay của câu 3 và tấm gương này có cho cùng một kết quả theo cả hai thứ tự không? Hãy đi theo mũi tên (1; 0).
5. Các cột của @eq:eig-sugar có tổng bằng 1. Một cột có tổng bằng 0,9 sẽ cho bạn biết điều gì?
:::

Hãy cho cái máy mũi tên (100; 0), và kết quả có một hướng khác. Với (0; 100) và (100; 50) cũng thế. Ở đâu đó giữa chúng phải có một hỗn hợp giữ nguyên như nó đang có. Làm sao tìm ra nó mà không phải thử mò? Và đó có phải là mũi tên duy nhất giữ nguyên hướng của mình không?
