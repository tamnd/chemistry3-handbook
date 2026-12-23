---
title: Những hướng giữ nguyên
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/02-directions-that-stay.md
source_hash: 47c7a95f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cốc glucose toàn α có 80 α và 20 β sau mười lăm phút. Sau hai lần mười lăm phút, nó có 66 và 34, rồi 57 và 43, rồi 50 và 50. Mỗi lần, sự thay đổi lại nhỏ đi. Một cốc toàn β cũng thay đổi, từ phía bên kia: 11 α, rồi 19. Hai cốc gặp nhau ở đâu?

@fig:eig-walk cho thấy cả hai. Các điểm nằm trên một đường thẳng, vì lúc nào mỗi cốc cũng có 100 phân tử. Chúng đi về cùng một chỗ, gần 35 α và 65 β. Dù bạn hoà tan glucose ở dạng nào, cái cốc cũng kết thúc ở đó. Một hỗn hợp bắt đầu ngay ở đó thì không thay đổi gì cả.

::: figure fig:eig-walk {fig=f1-09-walk width=1}
Hai cái cốc, cứ mười lăm phút một điểm. Màu lam bắt đầu với α tinh khiết, màu đỏ với β tinh khiết. Mũi tên màu lục là hỗn hợp giữ nguyên.
:::

Ta có thể cứ đi cho đến khi không còn gì thay đổi. Nhưng ta cũng có thể hỏi thẳng ma trận.

## Hai mũi tên giữ nguyên hướng {#sec:eig-stay}

Cho một hỗn hợp $(x; y)$ giữ nguyên như nó đang có. Ma trận của @eq:eig-sugar lấy đi 0,20 số α của nó và đem về 0,11 số β. Nếu không có gì thay đổi thì hai lượng ấy bằng nhau:
$$ \qty{0.20}{}\,x = \qty{0.11}{}\,y, \quad\text{nên}\quad x : y = 11 : 20. $$
Mũi tên (11; 20) là một hỗn hợp như thế, với 31 phân tử. Với 100 phân tử thì đó là 35,5 α và 64,5 β. Mọi bội của nó cũng được, vì một cốc có gấp đôi cả hai thứ thì cũng đứng yên. Vậy câu trả lời không phải là một mũi tên. Nó là một *hướng*.

Còn một hướng thứ hai, và bạn tìm ra nó bằng cách lấy một hiệu. Hãy lấy hai cốc có cùng số phân tử, một cốc nhiều α hơn một chút, cốc kia nhiều β hơn một chút. Lấy mũi tên thứ nhất trừ đi mũi tên thứ hai. Hiệu có dấu cộng ở α và dấu trừ ở β, lớn bằng nhau, chẳng hạn (1; −1). Ma trận làm gì với nó?
$$ \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.20}{} & \qty{0.89}{} \end{pmatrix}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} \qty{0.80}{} - \qty{0.11}{} \\ \qty{0.20}{} - \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} \qty{0.69}{} \\ -\qty{0.69}{} \end{pmatrix} = \qty{0.69}{}\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
Mũi tên ngắn lại, và giữ nguyên hướng. Không cốc nào chứa được (1; −1), vì không có lượng β âm. Hãy đọc nó như một *phần dư*: thừa một α, và thiếu một β. Sau mười lăm phút, phần dư còn lại 0,69. @fig:eig-check-by-hand đặt hai kết quả cạnh nhau.

::: figure fig:eig-check-by-hand {fig=f1-09-check-by-hand width=1}
Hai mũi tên đi qua ma trận, và đi ra là một bội của chính mũi tên ấy. Đây cũng là cách bạn kiểm tra một đáp án.
:::

Mọi mũi tên khác đều bị quay đi. @fig:eig-arrows-that-stay cho thấy mười mũi tên như thế, rồi đến hai mũi tên không bị quay.

::: figure fig:eig-arrows-that-stay {fig=f1-09-arrows-that-stay width=1 interactive=arrows-that-stay}
Ma trận của glucose làm gì với những mũi tên dài bằng nhau. Phần lớn chúng ngả về đường thẳng của hỗn hợp đứng yên. Hai hướng giữ nguyên.
:::

::: definition def:eig-value (Giá trị riêng và vectơ riêng)
Một mũi tên $\mathbf{v}$ khác không là một **vectơ riêng** của ma trận $\mathsf{M}$ nếu ma trận chỉ nhân nó với một số $\lambda$:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \mathsf{M}\mathbf{v} = \lambda\mathbf{v}. $$ {#eq:eig-value}
Số $\lambda$ là **giá trị riêng** đi kèm với nó.
:::

Trong tiếng Anh, hai tên gọi ấy là *eigenvector* và *eigenvalue*, và từ tiếng Đức *eigen* nghĩa là *riêng*. Ma trận có những hướng của riêng nó, và mỗi hướng có con số của riêng mình. Mũi tên có độ dài không thì không được tính, vì ma trận nào cũng để nó ở không, và ta chẳng học được gì từ đó. Giá trị riêng có thể bằng không hoặc âm. Khi bằng không, mũi tên bị ép đến mất hẳn. Khi âm, nó chỉ về phía ngược lại trên cùng một đường thẳng.

Cho đến nay, chữ $\lambda$ của ta là bước sóng, còn trong mục này nó là một giá trị riêng. Các giá trị riêng ở những mục sau sẽ là tốc độ, bình phương của tần số hay năng lượng, và ở đó ta viết chữ cái của đại lượng ấy.

## Hai mũi tên ấy dùng để làm gì {#sec:eig-parts}

α tinh khiết, (100; 0), không phải là một vectơ riêng. Nhưng nó là tổng của hai vectơ riêng:
$$ \begin{pmatrix} 100 \\ 0 \end{pmatrix} = \begin{pmatrix} \qty{35.5}{} \\ \qty{64.5}{} \end{pmatrix} + \qty{64.5}{}\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
Phần thứ nhất là hỗn hợp đứng yên, phần thứ hai là một phần dư 64,5. Ma trận tác dụng lên từng phần một cách độc lập. Nó để yên phần thứ nhất và nhân phần thứ hai với 0,69, như trong @fig:eig-split. Sau $n$ lần mười lăm phút, trong cốc có
$$ \begin{pmatrix} \qty{35.5}{} \\ \qty{64.5}{} \end{pmatrix} + \qty{64.5}{}\cdot \qty{0.69}{}^n\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$ {#eq:eig-parts}

::: figure fig:eig-split {fig=f1-09-split width=1}
Điểm xuất phát được tách làm hai. Mũi tên màu lục giữ nguyên, còn mũi tên màu tím cứ mỗi mười lăm phút lại ngắn đi theo cùng một thừa số. Con số bên cạnh nó là phần dư.
:::

Đó là lí do người ta đi tìm vectơ riêng. Bốn giờ là 16 lần mười lăm phút. Ở mục trước, bạn phải nhân ma trận mấy lần. Bây giờ chỉ cần một luỹ thừa của một con số: $0{,}69^{16} = 0{,}0026$, nên trong phần dư 64,5 chỉ còn 0,17. Cái bảng đã trở thành hai con số, và mỗi con số làm việc của mình mà không cần con số kia. Bạn cũng thấy phải chờ bao lâu. Cứ sau 28 phút, phần dư giảm một nửa, từ bất kì điểm xuất phát nào.

::: pitfall pit:eig-surplus (Dấu trừ không phải là lỗi)
Một phép tính cho vectơ riêng (1; −1), và bạn nghĩ rằng một hỗn hợp có −1 β thì phải là sai. Thế là có người "sửa" nó thành (1; 1). Hãy thử: ma trận đưa (1; 1) đến (0,91; 1,09), và đó là một hướng khác. Một vectơ riêng là một *phần* của hỗn hợp. Cả cốc thì phải có các lượng dương, còn một phần thì không cần.
:::

## Định thức tìm ra các con số {#sec:eig-determinant}

Với glucose, ta đã đoán cả hai hướng nhờ hoá học. Nếu bạn chỉ có bốn con số thì sao? Cái khó là @eq:eig-value có ba ẩn, $x$, $y$ và $\lambda$, mà chỉ có hai phương trình. Lối ra là trước hết hãy hỏi xem với $\lambda$ nào thì mới có nghiệm.

::: derivation der:eig-determinant (Khi nào hai phương trình có một nghiệm khác không)
<!-- chb:allow U003 the letters are pure numbers here -->
Chuyển mọi thứ trong $\mathsf{M}\mathbf{v} = \lambda\mathbf{v}$ sang vế trái:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ (a - \lambda)\,x + b\,y = 0, \qquad c\,x + (d - \lambda)\,y = 0. $$
Mũi tên (0; 0) lúc nào cũng là một nghiệm, và ta đi tìm một nghiệm khác.

*Bước 1. Khử $y$.* Nhân phương trình thứ nhất với $(d - \lambda)$ và phương trình thứ hai với $b$, rồi trừ. Các số hạng có $y$ bằng nhau nên mất đi. Còn lại
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \bigl[(a - \lambda)(d - \lambda) - bc\bigr]\,x = 0. $$

<!-- chb:allow U003 the letters are pure numbers here -->
*Bước 2. Khử $x$.* Nhân phương trình thứ hai với $(a - \lambda)$ và phương trình thứ nhất với $c$, rồi trừ. Khi ấy $\bigl[(a - \lambda)(d - \lambda) - bc\bigr]\,y = 0$.

*Bước 3. Đọc kết quả.* Nếu ngoặc vuông khác không thì cả $x$ lẫn $y$ phải bằng không. Vậy muốn có vectơ riêng thì phải có
<!-- chb:allow U003 the letters are pure numbers here -->
$$ (a - \lambda)(d - \lambda) - bc = 0. $$ {#eq:eig-determinant}

*Bước 4. Chiều ngược lại.* Cho ngoặc ấy bằng không. Mũi tên $(b; \lambda - a)$ thoả phương trình thứ nhất: hãy thay vào mà xem. Trong phương trình thứ hai, nó cho $bc + (d - \lambda)(\lambda - a)$, tức là chính cái ngoặc với một dấu trừ đứng trước, nên cũng bằng không. Nếu cả $b$ lẫn $\lambda - a$ đều bằng không, hãy lấy $(\lambda - d; c)$. Nếu mũi tên này cũng bằng không thì ma trận nhân mọi mũi tên với cùng một số, và hướng nào cũng giữ nguyên. Vậy bao giờ cũng có một vectơ riêng.
:::

Số $ad - bc$ của một ma trận là [định thức]{.idx} của nó. Nó có một ý nghĩa mà mắt thấy được: đó là diện tích của hình mà ô vuông đơn vị trở thành (@fig:eig-unit-square). Muốn thấy điều đó, hãy đặt hình ấy vào một hình chữ nhật rộng $a + b$ và cao $c + d$, rồi cắt bỏ các góc: $(a + b)(c + d) - ac - bd - 2bc = ad - bc$. Dấu trừ nói rằng tờ giấy đã bị lật lại, như qua một tấm gương. Với ba thành phần, điều tương tự đúng cho thể tích, và định thức là tích hỗn tạp của ba cột (@der:vec-hand).

Bây giờ @eq:eig-determinant cũng có một hình ảnh. Hãy lấy hai số trên đường chéo trừ đi $\lambda$. Nếu diện tích khác không, ma trận mới không đưa mũi tên nào về không, trừ mũi tên (0; 0). Nếu diện tích bằng không, cả hai cột nằm trên một đường thẳng. Cả tờ giấy bị ép lên đường thẳng ấy, và có một hướng bị ép đến mất hẳn. Đó là hướng ta cần. @fig:eig-determinant-zero cho thấy bốn giá trị của $\lambda$ với glucose.

::: lean der:eig-determinant
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:eig-determinant theo cả hai chiều. Nếu cái ngoặc bằng không, có một mũi tên giữ nguyên hướng và khác (0; 0). Nếu cái ngoặc khác không, không có mũi tên nào như thế. Điều này đúng với mọi ma trận có hai hàng số thực và với mọi số thực $\lambda$. Các ma trận lớn hơn không nằm trong chứng minh.
:::

::: figure fig:eig-determinant-zero {fig=f1-09-determinant-zero width=1}
Hai cột của ma trận glucose sau khi đường chéo đã trừ đi λ. Tại 0,69 chúng chỉ cùng một phía, và tại 1 chúng ngược nhau. Cả hai lần chúng nằm trên một đường thẳng, và diện tích bằng không.
:::

Hãy nhân các ngoặc của @eq:eig-determinant ra, và bạn có một phương trình có chứa một bình phương:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \lambda^2 - (a + d)\,\lambda + (ad - bc) = 0. $$ {#eq:eig-quadratic}
Với glucose, $a + d = 1{,}69$, và định thức là $0{,}80\cdot 0{,}89 - 0{,}11\cdot 0{,}20 = 0{,}712 - 0{,}022 = 0{,}69$. Phương trình là $\lambda^2 - 1{,}69\,\lambda + 0{,}69 = 0$, và hai nghiệm của nó là 1 và 0,69 (@fig:eig-quadratic).

::: figure fig:eig-quadratic {fig=f1-09-quadratic width=0.8}
Vế trái của phương trình với mọi λ. Ở chỗ đường cong gặp đường số không, có một giá trị riêng.
:::

::: remark rem:eig-new (Nếu bạn chưa gặp điều này)
Một *phương trình bậc hai* có chứa bình phương của ẩn. Hãy đưa nó về dạng $\lambda^2 - s\lambda + p = 0$. Các nghiệm của nó là
$$ \lambda = \frac{s}{2} \pm \sqrt{\left(\frac{s}{2}\right)^2 - p}. $$
Vì sao? Chuyển $p$ sang vế phải và cộng $(s/2)^2$ vào cả hai vế. Khi đó vế trái là bình phương $(\lambda - s/2)^2$, và bạn lấy căn. Hai nghiệm có tổng là $s$ và tích là $p$. Nhờ vậy, đôi khi bạn đoán được chúng: hai số nào có tổng 7 và tích 10? Đó là 2 và 5. Với glucose, tổng là 1,69 và tích là 0,69.
:::

Trong chú ý này có một món quà. *Hai giá trị riêng có tổng là $a + d$ và tích là $ad - bc$.* Phép thử này chỉ mất một lát, và nó tìm ra phần lớn các lỗi. Nó cũng giải thích vì sao glucose có giá trị riêng 1. Mỗi cột trong ma trận của nó có tổng bằng 1, nên $c = 1 - a$ và $b = 1 - d$. Thay vào định thức, ta được $a + d - 1$. Hai số có tổng $a + d$ và tích $a + d - 1$ là 1 và $a + d - 1$. Vậy mọi cốc kín thay đổi theo một ma trận như thế đều có một trạng thái đứng yên.

## Cả con đường, một lần {#sec:eig-way}

Hãy lấy một ma trận không có hoá học. Bạn sẽ còn gặp lại nó, vì hai con lắc bằng nhau và hai orbital bằng nhau cũng có dạng ấy.

::: example ex:eig-two (Các hàng (2; 1) và (1; 2))
*Các con số.* Tổng của đường chéo là 4, và định thức là $2\cdot 2 - 1\cdot 1 = 3$. Từ $\lambda^2 - 4\lambda + 3 = 0$, ta được $\lambda = 2 \pm \sqrt{4 - 3}$, tức là 3 và 1.

*Mũi tên cho 3.* Hàng thứ nhất nói $2x + y = 3x$, nên $y = x$. Hàng thứ hai nói $x + 2y = 3y$, và đó lại là $y = x$. Hãy lấy (1; 1).

*Mũi tên cho 1.* Hàng thứ nhất nói $2x + y = x$, nên $y = -x$. Hãy lấy (1; −1).

*Kiểm tra.* Các hàng cho (2 + 1; 1 + 2) = 3 (1; 1), và (2 − 1; 1 − 2) = 1 (1; −1).
:::

Trong ví dụ, hai hàng nói cùng một điều. Đó không phải là tình cờ. Tại một giá trị riêng, hai phương trình là bội của nhau, vì diện tích bằng không. Nếu hai hàng của bạn lệch nhau nhiều hơn mức làm tròn thì số $\lambda$ đã sai, và bạn biết điều đó trước khi viết thêm bất cứ thứ gì.

Có bao nhiêu hướng có thể giữ nguyên? Phương trình bậc hai có hai nghiệm, hoặc một, hoặc không có nghiệm nào, và @fig:eig-how-many có một ma trận cho mỗi trường hợp. (Khi có một nghiệm, cũng có thể mọi hướng đều giữ nguyên. Ma trận nhân đôi mọi mũi tên là một ví dụ.) Phép quay 30° không giữ nguyên hướng nào. Phương trình của nó là $\lambda^2 - 1{,}73\,\lambda + 1 = 0$, và dưới dấu căn bạn thấy một số âm. Chương 10 có những con số giải được cả phương trình này, và chúng sinh ra là để quay.

::: figure fig:eig-how-many {fig=f1-09-how-many width=1}
Các mũi tên màu xám đi vào. Mũi tên màu đỏ bị quay đi, còn mũi tên màu lục và màu tím vẫn nằm trên đường thẳng của mình. Cặp màu tím trong hình cuối có một thừa số âm: mũi tên chỉ lên đi xuống, và mũi tên chỉ xuống đi lên.
:::

::: check chk:eig-stay
1. Enzyme của @sec:eig-order có ma trận với các hàng (1; 0) và (0; 0,5). Hãy nói các vectơ riêng và các giá trị riêng của nó mà không cần tính.
2. Một ma trận có các hàng (4; 1) và (2; 3). Hãy tìm cả hai giá trị riêng và thử chúng bằng tổng và tích. Rồi tìm các mũi tên.
3. Một người bạn tìm được các giá trị riêng 3 và 4 cho ma trận có các hàng (3; 2) và (1; 4). Phép thử nhanh nào trong hai phép cho thấy lỗi? Người bạn đã quên điều gì?
4. Lúc đầu, một cốc có 50 α và 50 β. Hãy tách nó như trong @eq:eig-parts. Sau 30 phút, phần dư của α là bao nhiêu?
5. Một tấm gương đổi dấu thành phần thứ hai. Những hướng nào giữ nguyên, và các thừa số là gì?
:::

Glucose có một hỗn hợp đứng yên và một phần dư tắt dần. Hai hướng, và mỗi hướng đi con đường của mình. Trong carbon dioxide không có gì tắt dần, vậy mà vẫn có cái gì đó giữ nguyên dạng của nó. Hai hướng của một phân tử đang dao động là gì?
