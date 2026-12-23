---
title: Ma trận đối xứng
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/06-symmetric-matrices.md
source_hash: afd7896f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy vẽ hai cặp mũi tên trên giấy kẻ ô. Cặp thứ nhất là (1; 1) và (1; −1), của hai con lắc. Cặp thứ hai là (3; −4) và (0; 1), hai phần tắt dần trong cái bình. Bây giờ đặt góc của một tờ giấy lên từng cặp. Góc giấy khớp với cặp thứ nhất và không khớp với cặp thứ hai. Hãy thử với mũi tên của những ma trận khác, và bạn sẽ thấy góc giấy khớp mỗi khi con số nào cũng có một con số bằng nó ở phía bên kia đường chéo.

## Một góc vuông không mất công {#sec:eig-symmetric}

Một ma trận gọi là *đối xứng* nếu nó không thay đổi khi bạn đổi hàng thành cột. Trong @fig:eig-fold, bạn có thể gấp cái bảng dọc theo đường chéo của nó, và những con số bằng nhau nằm chồng lên nhau. Bảng ghi điều mà thứ này gây ra cho thứ kia. Vậy nó đối xứng nếu mỗi thứ gây ra cho thứ kia đúng điều mà thứ kia gây ra cho nó. Sợi dây kéo hai con lắc với cùng một lực, một con sang trái và một con sang phải. Trong chuỗi phản ứng, A tạo ra B nhưng B không tạo ra A.

::: figure fig:eig-fold {fig=f1-09-fold width=1}
Ba bảng của chương này, với một nếp gấp dọc theo đường chéo. Trong hai bảng đầu, mỗi con số gặp một con số bằng nó. Trong bảng thứ ba, 0,20 gặp số không.
:::

::: derivation der:eig-orthogonal (Vì sao góc giấy khớp)
*Bước 1. Một ma trận đối xứng đổi bên được.* Cho $\mathbf{u}$ và $\mathbf{v}$ là hai mũi tên. Cho $\mathbf{v}$ đi qua ma trận có các hàng $(a; b)$ và $(b; d)$, rồi lấy tích vô hướng với $\mathbf{u}$:
$$ \mathbf{u}\cdot(\mathsf{M}\mathbf{v}) = a\,u_1v_1 + b\,(u_1v_2 + u_2v_1) + d\,u_2v_2. $$
Hãy đổi chỗ $\mathbf{u}$ và $\mathbf{v}$ ở vế phải. Không có gì thay đổi, vì $b$ đứng trước cả hai tích. Vậy $\mathbf{u}\cdot(\mathsf{M}\mathbf{v}) = (\mathsf{M}\mathbf{u})\cdot\mathbf{v}$.

<!-- chb:allow U003 the arrows and the matrix are pure numbers here, and n counts orbitals -->
*Bước 2. Đưa vào hai vectơ riêng.* Cho $\mathsf{M}\mathbf{u} = \lambda_1\,\mathbf{u}$ và $\mathsf{M}\mathbf{v} = \lambda_2\,\mathbf{v}$. Khi ấy vế trái là $\lambda_2\,\mathbf{u}\cdot\mathbf{v}$, và vế phải là $\lambda_1\,\mathbf{u}\cdot\mathbf{v}$.

*Bước 3. Trừ.*
$$ (\lambda_1 - \lambda_2)\,\mathbf{u}\cdot\mathbf{v} = 0. $$ {#eq:eig-orthogonal}
Nếu hai giá trị riêng khác nhau thì tích vô hướng bằng không. Theo @sec:vec-length, đó là một góc vuông.
:::

Với một bảng có ba hàng hay ba mươi hàng, bước 1 vẫn như vậy: mỗi con số bên cạnh đường chéo đều có một con số bằng nó ở phía bên kia. Vậy ở đó góc giấy cũng khớp, với ba mũi tên như ba cạnh của một cái hộp. @fig:eig-right-angle-pair đặt hai trường hợp cạnh nhau.

::: lean der:eig-orthogonal
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều này cho ma trận đối xứng gồm các số thực, với số hàng bất kì. Hai vectơ riêng có giá trị riêng khác nhau thì có tích vô hướng bằng không. Khi hai giá trị riêng bằng nhau, chứng minh không nói gì về hướng của chúng.
:::

::: figure fig:eig-right-angle-pair {fig=f1-09-right-angle-pair width=1}
Trái: một vòng tròn các mũi tên và ảnh của nó qua ma trận đối xứng của hai orbital không bằng nhau. Ảnh là một elip, và hai vectơ riêng nằm dọc theo hai trục của nó. Phải: cũng như thế với A và B trong chuỗi phản ứng. Hai vectơ riêng lệch nhau 37°, và các trục của elip không cho thấy chúng. So với vòng tròn của nó, elip bên phải được vẽ lớn hơn thật khoảng bảy lần.
:::

Và còn một điều nữa cũng không mất công. Trong @eq:eig-levels, dưới dấu căn là tổng của hai bình phương, và tổng như thế không bao giờ âm. Vậy một bảng đối xứng có hai hàng *bao giờ* cũng có đủ hai giá trị riêng. Phép quay 90° thì không có giá trị nào, vì nó không để mũi tên nào ở lại trên đường thẳng của mình. Với những bảng lớn hơn, chứng minh cần các công cụ khác, và bạn tìm thấy nó trong math3:A1. Ta chỉ phát biểu kết quả.

::: theorem thm:eig-spectral (Điều mà một ma trận đối xứng bảo đảm) {lean="none: một định lí mà thư viện Mathlib đã có, và chương này dùng nó"}
Cho một ma trận đối xứng có $n$ hàng gồm các số thực. Khi ấy nó có $n$ vectơ riêng, mỗi vectơ vuông góc với mọi vectơ còn lại. Mọi giá trị riêng của nó đều là số thực.
:::

Với nhà hoá học, đây là một lời hứa. Một phân tử có $n$ orbital ghép với nhau thì có $n$ mức, không thiếu mức nào. Một phân tử có $n$ khối lượng gắn với các lò xo thì có đủ số chuyển động của nó, và ở đây cũng không thiếu cái nào. (Bảng của các vị trí trong carbon dioxide trông không đối xứng, vì các khối lượng khác nhau. Nó trở nên đối xứng nếu bạn đo mỗi vị trí bằng một đơn vị có chứa căn của khối lượng. Tập Q1 làm việc này.)

## Tìm các phần bằng cái bóng {#sec:eig-shadows}

Góc vuông có ích gì? Nó bớt việc cho ta. Trong @ex:eig-rates, ta phải giải ba phương trình để tách một điểm xuất phát thành các phần. Bây giờ hãy nhìn @fig:eig-split-a-start. Nếu hai hướng vuông góc với nhau thì mỗi phần là cái bóng của điểm xuất phát trên hướng của nó. Cái bóng thì bạn đã biết từ Chương 8. Đó là một tích vô hướng:
$$ \text{phần của } \mathbf{v} = \frac{\mathbf{v}\cdot\mathbf{s}}{\mathbf{v}\cdot\mathbf{v}}. $$ {#eq:eig-shadow}
Ở đây $\mathbf{s}$ là điểm xuất phát. Mỗi phần được tính riêng. Bạn hoàn toàn không cần biết các hướng kia.

::: figure fig:eig-split-a-start {fig=f1-09-split-a-start width=1}
Điểm xuất phát (5; 1) là một tổng. Trái: các hướng của hai con lắc. Hai cái bóng cộng lại thì cho điểm xuất phát. Phải: các hướng của chuỗi phản ứng. Hai cái bóng cộng lại thì đến một chỗ khác.
:::

::: example ex:eig-shadow (Hai con lắc, kéo cả hai)
Hai con lắc bắt đầu ở 5 cm và 1 cm. Trong điểm xuất phát này có bao nhiêu mỗi mode?

*Cùng chiều.* (1; 1) · (5; 1) = 6, và (1; 1) · (1; 1) = 2. Phần ấy là 3.

*Ngược chiều.* (1; −1) · (5; 1) = 4, và ta lại chia cho 2. Phần ấy là 2.

*Kiểm tra.* 3 (1; 1) + 2 (1; −1) = (5; 1).

*Bây giờ với các bình phương.* Điểm xuất phát có bình phương 5² + 1² = 26. Các phần là (3; 3) và (2; −2), với các bình phương 18 và 8. Tổng của chúng là 26. Đó là Pythagoras, và nó cần góc vuông.
:::

Nhờ dòng cuối mà các phần của một electron trong @ex:eig-unequal có ý nghĩa. Ta đã lấy các bình phương rồi chia cho tổng của chúng. Làm vậy chỉ cho các phần có tổng bằng 1 khi các hướng vuông góc với nhau. Năng lượng của một phân tử đang dao động cũng chia được cho các mode theo cách ấy. Còn với cái bình chứa A, B và C thì không có cách chia nào như thế.

::: pitfall pit:eig-shadow (Cái bóng trong một cái bình)
Đừng dùng @eq:eig-shadow cho chuỗi phản ứng. Bóng của (100; 0) trên (3; −4) là 300/25 = 12 lần mũi tên này, còn con số đúng là 33,3. Với một bảng không đối xứng, bạn phải giải các phương trình. Hãy nhìn cái bảng trước khi đi đường tắt.
:::

## Ba và bốn orbital thành hàng {#sec:eig-chains}

Trong ethene, hai nguyên tử carbon đứng cạnh nhau, mỗi nguyên tử có một orbital loại này. Nếu có ba nguyên tử thành hàng thì sao? Đó là trường hợp của cation allyl, C₃H₅⁺, mà bạn sẽ gặp trong Tập O1. Mỗi orbital ghép với orbital kề bên, còn orbital thứ nhất và thứ ba không chạm nhau. Ta đếm năng lượng từ $E_0$, theo đơn vị $\beta$. Khi ấy bảng có số không trên đường chéo và số một ở bên cạnh:
$$ \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}. $$ {#eq:eig-three}

::: example ex:eig-allyl (Ba orbital thành hàng, rồi bốn)
*Ba.* Cho $x$ là giá trị riêng. Ba hàng nói
$$ c_2 = x\,c_1, \qquad c_1 + c_3 = x\,c_2, \qquad c_2 = x\,c_3. $$
Hàng thứ nhất và hàng thứ ba cho $x\,c_1 = x\,c_3$. Vậy có hai lối ra. Hoặc $x = 0$. Khi ấy $c_2 = 0$ và $c_3 = -c_1$, và mũi tên là (1; 0; −1). Hoặc $c_3 = c_1$. Khi ấy hàng giữa nói $2c_1 = x\,c_2 = x^2c_1$, nên $x = \pm\sqrt{2}$, và các mũi tên là (1; √2; 1) và (1; −√2; 1).

*Thử góc vuông.* (1; √2; 1) · (1; −√2; 1) = 1 − 2 + 1 = 0, và (1; √2; 1) · (1; 0; −1) = 1 − 1 = 0.

*Bốn.* Nhìn từ hai đầu, chuỗi giống hệt nhau. Vậy ở hai chỗ là ảnh trong gương của nhau, mỗi mũi tên có hai số bằng nhau hoặc đối nhau: $c_4 = \pm c_1$ và $c_3 = \pm c_2$, với cùng một dấu. Hàng thứ nhất nói $c_2 = x\,c_1$. Hàng thứ hai nói $c_1 + c_3 = x\,c_2$, tức là $c_1 = (x \mp 1)\,c_2$. Gộp lại,
$$ x\,(x \mp 1) = 1. $$
Với dấu ở trên, $x$ là 1,618 hoặc −0,618. Với dấu ở dưới, nó là 0,618 hoặc −1,618.
:::

Vì $\beta$ âm nên $x$ lớn nhất là mức thấp nhất. @fig:eig-allyl-butadiene có các mức cho hai, ba và bốn orbital. Ở đây bạn không cần đến định thức có ba hàng. Cách nhìn từ hai đầu đã làm xong việc, và Tập F7 biến cách nhìn này thành một phương pháp. (Trong hoá học, một bảng chỉ tính các orbital kề nhau, tất cả với cùng một sự ghép, gọi là [phương pháp Hückel]{.idx}.)

::: figure fig:eig-allyl-butadiene {fig=f1-09-allyl-butadiene width=1}
Các mức của hai, ba và bốn orbital bằng nhau xếp thành hàng, và mũi tên của mỗi mức vẽ thành các thanh lên và xuống. Các con số là giá trị riêng $x$. Các electron được vẽ cho hai phân tử trung hoà ethene và buta-1,3-diene, và cho gốc allyl.
:::

Bây giờ hãy đọc các hình ấy như một nhà hoá học. Gốc allyl có ba electron. Hai electron lấp đầy mức thấp nhất, và electron thứ ba ở mức có $x = 0$. Mũi tên của mức ấy là (1; 0; −1), và các bình phương là 1, 0 và 1. Vậy electron này ở hai đầu, mỗi đầu một nửa, và không bao giờ ở giữa. Khi gốc gặp một chất khác, nó phản ứng bằng một đầu của mình. Còn trong cation thì mức này trống. Electron bị thiếu cũng thiếu ở hai đầu. Một hình vẽ có một liên kết đôi chỉ đặt được dấu cộng ở một đầu, nên các nhà hoá học vẽ hai hình. Ma trận thì chỉ cần một.

Butadiene có bốn electron, hai ở 1,618 và hai ở 0,618. Tổng là 2 · 1,618 + 2 · 0,618 = 4,472, tính theo đơn vị $|\beta|$. Hai phân tử ethene riêng rẽ có 4 · 1 = 4. Vậy sự ghép giữa hai liên kết đôi hạ năng lượng thêm 0,472. Hai liên kết đôi ở ngay cạnh nhau thì nhận ra nhau.

Còn một điều nữa để nhìn. Hãy vẽ các con số của một mũi tên thành những hạt cườm, như trong @fig:eig-string-of-beads. Chúng nằm trên một làn sóng. Mức thấp nhất có một nửa sóng, mức kế tiếp có hai nửa sóng, và cứ thế, như các âm của một sợi dây đàn guitar. Chuỗi dài bao nhiêu cũng vậy. Với các đường sin, bạn còn viết ra được các mức của một chuỗi $n$ orbital mà không cần ma trận:
<!-- chb:allow U003, U004 the arrows and the matrix are pure numbers here, and n counts orbitals -->
$$ x_j = 2\cos\frac{j\,\pi}{n + 1}, \qquad j = 1, 2, \ldots, n. $$ {#eq:eig-long-chain}
Với $n = 3$ và $j = 1$, đó là 2 cos 45° = 1,414, và với $n = 4$ là 2 cos 36° = 1,618.

::: figure fig:eig-string-of-beads {fig=f1-09-string-of-beads width=1}
Bốn mũi tên của một chuỗi bốn orbital, vẽ thành hạt cườm trên một sợi dây. Dây được giữ ở hai đầu, mỗi đầu cách hạt ngoài cùng một bước. Các đường cong nét đứt là một nửa sóng, hai nửa, ba và bốn. Hạt nào cũng nằm trên đường cong của nó.
:::

@fig:eig-long-chains cho thấy chuyện này đi đến đâu. Chuỗi dài hơn có nhiều mức hơn trong cùng một dải, nên các mức gần nhau hơn. Bước từ mức đầy cao nhất đến mức trống thấp nhất ngắn lại: 2 với hai nguyên tử, 1,24 với bốn, 0,89 với sáu. Electron cần ít năng lượng hơn cho bước này, và ánh sáng có bước sóng dài hơn cũng đủ. Đó là một phần của câu trả lời vì sao cà rốt có màu cam. Tập Q1 xét một dãy chất màu có chuỗi ngày càng dài, và đo xem ý này đi được bao xa. Nếu bạn để chuỗi dài ra mãi không dừng, các mức lấp đầy cả dải. Một dải đầy các mức là thứ bạn gặp trong kim loại.

::: figure fig:eig-long-chains {fig=f1-09-long-chains width=1}
Mọi mức của các chuỗi có từ 1 đến 12 orbital. Các vạch đậm là những mức đầy khi mỗi chỗ mang đến một electron, và mức đầy một nửa có một vòng tròn. Không mức nào ra khỏi dải từ −2 đến 2.
:::

::: check chk:eig-chains
1. Những bảng nào sau đây đối xứng? Các hàng (2; 5), (5; −1); các hàng (2; 5), (−5; 2); các hàng (0; 3), (3; 0).
2. Một ma trận đối xứng có hai hàng nhận (2; 1) làm vectơ riêng. Hãy tìm vectơ riêng kia mà không cần ma trận.
3. Tách điểm xuất phát (4; 0) của @sec:eig-beats bằng @eq:eig-shadow.
4. Một electron của gốc allyl được đặt ở nguyên tử thứ nhất, (1; 0; 0). Hãy tách điểm xuất phát này thành ba mũi tên của @ex:eig-allyl. Ba phần của bình phương là bao nhiêu?
5. Dùng @eq:eig-long-chain với $n = 5$. Mức nào nằm ở số không, và electron của nó không bao giờ có mặt ở những chỗ nào?
:::

Đến đây chương khép lại vòng tròn của mình. Nó bắt đầu với hai liên kết bằng nhau mà có hai con số. Nó kết thúc với những làn sóng trên một dãy nguyên tử. Làm sao cộng các sóng lại, tách chúng ra, và tìm từng âm trong một tổng? Chương 10 làm việc này, bằng cái bóng trên những mũi tên có hàng nghìn thành phần.
