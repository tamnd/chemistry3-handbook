---
title: Cái giá của electron kia
source: content/Q1-quantum-chemistry/08-helium/02-the-price-of-the-other.md
source_hash: dbba5790
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta hãy khiêm tốn. Hãy giữ hai đám mây như khi không có lực đẩy, và chỉ hỏi lực đẩy tốn *trung bình* bao nhiêu. Đó là một con số. Để tìm nó, ta không cần định luật mới nào, nhưng phải cộng lực đẩy giữa hai đám mây lại, từng mảnh một. Một hình ảnh của điện học làm cho việc này ngắn đi.

## Một điện tích ở trong một lớp vỏ {#sec:hli-shell}

Hãy lấy một quả cầu rỗng có điện tích trải đều trên vỏ. Ở gần nó, một electron cảm thấy gì?

*Ở bên ngoài*, nó cảm thấy một lực đẩy như thể mọi điện tích nằm ở tâm. Nhìn từ rất xa thì điều này không có gì lạ. Việc nó đúng cho đến tận mặt vỏ là một món quà của định luật nói rằng lực đẩy giảm theo bình phương của khoảng cách.

*Ở bên trong*, nó không cảm thấy gì cả, ở mọi chỗ chứ không chỉ ở tâm. Hãy đứng ở một chỗ không phải là tâm, rồi nhìn qua một cái nón hẹp đến phần vỏ ở gần, và cũng qua cái nón ấy, về phía sau, đến phần vỏ ở xa (@fig:hli-charge-inside-a-shell). Giả sử phía xa ở cách bạn xa gấp ba lần. Khi ấy lực đẩy của mỗi mẩu điện tích ở đó yếu hơn chín lần. Nhưng cái nón cắt ra một mảnh vỏ rộng gấp chín lần. Hai lực đẩy bằng nhau, và chúng khử nhau. Điều này đúng với mọi cái nón.

::: figure fig:hli-charge-inside-a-shell {fig=q1-08-charge-inside-a-shell width=0.95}
Trái, một electron ở trong một lớp vỏ tích điện. Mảnh vỏ ở phía xa cách nó xa gấp ba lần và có diện tích gấp chín lần, nên hai lực đẩy khử nhau. Phải, một electron ở bên ngoài: lớp vỏ đẩy như thể điện tích của nó nằm ở tâm.
:::

Ở bên trong không có lực đẩy, nhưng không có nghĩa là không có năng lượng. Đưa một electron đến một lớp vỏ có bán kính $s$ và một đơn vị điện tích thì tốn $1/s$. Từ mặt vỏ đi vào trong thì không tốn thêm gì. Vậy năng lượng là $1/r$ ở bên ngoài và là giá trị phẳng $1/s$ ở bên trong. Nói trong một câu: *cái nào ở xa hơn thì cái ấy được tính*.

Một đám mây có dạng $\mathrm{e}^{-2\zeta r}$ là một bộ những lớp vỏ như thế, lớp nọ nằm trong lớp kia, như một củ hành. Đó là tất cả những gì ta cần.

## Lực đẩy của một đám mây {#sec:hli-cloud}

Đám mây của một electron có hàm $\mathrm{e}^{-\zeta r}$ có điện tích tổng cộng bằng một đơn vị. Lớp vỏ nằm giữa $r$ và $r + \mathrm{d}r$ giữ tỉ lệ $4\zeta^3r^2\mathrm{e}^{-2\zeta r}\,\mathrm{d}r$ của nó (Chương 5). Chữ Hi Lạp $\zeta$, đọc là "zeta", cho biết đám mây được kéo sát đến mức nào. Khi không có lực đẩy, nó là điện tích $Z$ của hạt nhân. Ta để ngỏ nó, vì sắp tới ta sẽ vặn nó.

::: derivation der:hli-cloud (Một đám mây làm gì với electron thứ hai) {lean="none: hai tích phân của một hàm mũ"}
Hãy đặt electron thứ hai ở khoảng cách $r$, và đo bằng đơn vị của đám mây, $x = \zeta r$.

*Các lớp vỏ ở bên trong.* Chúng tác dụng như từ tâm. Phần điện tích của chúng là
$$ q(x) = 1 - (1 + 2x + 2x^2)\,\mathrm{e}^{-2x}, $$ {#eq:hli-cloud-charge}
và chúng cho năng lượng $q/r = \zeta q/x$.

*Các lớp vỏ ở bên ngoài.* Mỗi lớp cho giá trị phẳng của nó, tức là điện tích chia cho bán kính. Cộng lại, đó là
$$ \zeta\int_x^\infty \frac{4u^2\mathrm{e}^{-2u}}{u}\,\mathrm{d}u = \zeta\,(1 + 2x)\,\mathrm{e}^{-2x}. $$

Hãy cộng hai phần, và phần lớn các số hạng khử nhau:
$$ V(r) = \zeta\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right], \qquad x = \zeta r . $$ {#eq:hli-cloud-potential}

*Hãy thử lại.* Ở rất xa bên ngoài, hàm mũ đã tắt, và $V = \zeta/x = 1/r$: một điện tích điểm. Ở tâm, hãy thay $\mathrm{e}^{-2x} \approx 1 - 2x$, và $V = \zeta$: một con số hữu hạn.
:::

Một điện tích điểm sẽ đẩy mạnh mãi lên khi bạn đến gần. Một đám mây thì không. Trong @fig:hli-potential-of-a-cloud, hai đường cong trùng nhau ở xa bên ngoài, còn ở gần hạt nhân, đường của đám mây uốn xuống và kết thúc nằm ngang.

::: figure fig:hli-potential-of-a-cloud {fig=q1-08-potential-of-a-cloud width=0.9}
Năng lượng của electron thứ hai trong đám mây của electron thứ nhất, với một đám mây có $\zeta = 2$. Nét đứt: một điện tích điểm ở tâm. Đám mây thì mềm, vì khi đứng gần tâm, phần lớn đám mây nằm ở phía ngoài. Tính ra.
:::

Hãy đi xuyên qua đám mây với @fig:hli-push-from-a-cloud. Ở $x = 1$, nơi lớp vỏ của đám mây chứa nhiều điện tích nhất, chỉ có 32 % điện tích nằm ở bên trong. Ở $x = 2$ là 76 %.

::: figure fig:hli-push-from-a-cloud {fig=q1-08-push-from-a-cloud width=0.95 interactive=push-from-a-cloud}
Electron thứ hai trên đường đi xuyên qua đám mây của electron thứ nhất. Phần sẫm hơn của đám mây là điện tích nằm gần hạt nhân hơn electron ấy, và chỉ phần này đẩy nó ra ngoài. Trên trang web, bạn tự dời electron.
:::

## Năm phần tám {#sec:hli-five-eighths}

Electron thứ hai không ở một khoảng cách nhất định. Nó cũng là một đám mây, có cùng dạng. Vậy hãy lấy $V$ ở mỗi khoảng cách, nhân nó với xác suất tìm thấy electron thứ hai ở đó, rồi cộng lại.

::: derivation der:hli-repulsion (Lực đẩy trung bình giữa hai đám mây như nhau) {lean="none: ba tích phân của một hàm mũ"}
Xác suất để electron thứ hai nằm giữa $x$ và $x + \mathrm{d}x$ là $4x^2\mathrm{e}^{-2x}\,\mathrm{d}x$. Với @eq:hli-cloud-potential, trung bình là
$$ J = \zeta\int_0^\infty 4x^2\mathrm{e}^{-2x}\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right]\mathrm{d}x . $$
Hãy nhân ra. Có ba diện tích, và với mỗi diện tích bạn chỉ cần $\int_0^\infty x^n\mathrm{e}^{-ax}\,\mathrm{d}x = n!/a^{n+1}$:
$$ \frac J\zeta = \underbrace{\int_0^\infty 4x\,\mathrm{e}^{-2x}\,\mathrm{d}x}_{1} - \underbrace{\int_0^\infty 4x^2\,\mathrm{e}^{-4x}\,\mathrm{d}x}_{1/8} - \underbrace{\int_0^\infty 4x\,\mathrm{e}^{-4x}\,\mathrm{d}x}_{1/4} = \frac58 . $$
Vậy
$$ J = \tfrac58\,\zeta \quad\text{(tính bằng hartree).} $$ {#eq:hli-five-eighths}
Diện tích thứ nhất là cái giá của một điện tích điểm ở tâm. Hai diện tích kia là phần được giảm, vì electron thứ nhất là một đám mây (@fig:hli-area-of-the-repulsion).
:::

::: figure fig:hli-area-of-the-repulsion {fig=q1-08-area-of-the-repulsion width=0.9}
Diện tích cho ra năm phần tám. Đường cong trên ứng với một điện tích điểm ở tâm, có diện tích 1. Đường cong dưới là đám mây, có diện tích $\tfrac58$. Tính ra.
:::

Với helium có $\zeta = 2$, lực đẩy tốn 1,25 hartree, tức là 34,0 eV. Con số này nói lên điều gì? Hai điện tích điểm có năng lượng ấy khi chúng ở cách nhau 0,8 bohr, hay 42 pm. Lớp vỏ chứa nhiều điện tích nhất của đám mây ở 26,5 pm. Vậy hai electron tốn nhiều như thể chúng ở hai phía gần như đối diện nhau của nguyên tử. Nhưng đừng coi đây là một bức tranh về chỗ của chúng. Trong hàm này, mỗi electron ở bất cứ đâu, và nó không để ý electron kia ở đâu.

::: example ex:hli-first-order (Bước thứ nhất)
*Helium không có lực đẩy có −4 hartree. Hãy cộng lực đẩy trung bình vào.*
$$ E = -4 + \qty{1.25}{} = -\qty{2.75}{}\ E_\mathrm{h} = -\qty{74.83}{eV}. $$
Nguyên tử có 79,005 eV, vậy còn thiếu 4,17 eV. Sai số đã giảm từ 38 % xuống 5 %.

*Electron thứ nhất tốn bao nhiêu?* Ion còn lại có −54,42 eV. Vậy bước này nói $74{,}83 - 54{,}42 = 20{,}41$ eV, còn bảng nói 24,59 eV. Sai số 4,17 eV trông nhỏ bên cạnh 79 và lớn bên cạnh 24,6. Đó là cùng một sai số.

*Ta đang ở phía nào?* Bây giờ năng lượng quá *cao*. Nó phải như thế. Ta đã lấy một phỏng đoán cho $\Psi$, tích của trường hợp không có lực đẩy, và dùng nó để lấy trung bình của toán tử đầy đủ. Đây đúng là trường hợp của Chương 7.

Cách làm này có một cái tên và một chương riêng. Hãy lấy một bài toán mà bạn giải được, thêm một số hạng nhỏ, rồi lấy trung bình của số hạng ấy bằng hàm cũ: Chương 9 biến nó thành một phương pháp.
:::

::: remark
**Lực đẩy giữa hai đám mây khác nhau.** Cũng con đường ấy dẫn đến các con số mà Chương 6 đã dùng cho helium có một electron ở 1s và một electron ở 2s. Hãy lấy $V$ của đám mây 1s và nhân nó với xác suất của electron 2s, $\tfrac18x^2(2 - x)^2\mathrm{e}^{-x}\,\mathrm{d}x$. Số hạng thứ nhất của $V$ cho $\tfrac14$, số hạng thứ hai cho $\tfrac{13}{324}$, và hiệu là $\tfrac{17}{81}$. Vậy $J = \tfrac{17}{81}Z$, và với helium đó là $\tfrac{34}{81}$ hartree, hay 11,42 eV. Với $K$, điện tích của đám mây là tích 1s·2s thay cho một bình phương. Vẫn hai bước ấy cho $\tfrac{16}{729}Z$, với helium là 1,19 eV.
:::

::: check chk:hli-shell
1. Trong @fig:hli-check-shell, một electron có thể đứng ở ba chỗ trong đám mây của một electron khác. Ở đâu *lực đẩy* lên nó lớn nhất, và ở đâu *năng lượng* lớn nhất?
2. Một electron ở bên trong một lớp vỏ tích điện, sát mặt vỏ. Nó bị đẩy về phía nào?
3. Lực đẩy trung bình trong Li⁺ với $\zeta = 3$ là bao nhiêu, tính bằng hartree và bằng eV?
4. Hai đám mây cùng được làm rộng gấp đôi. Lực đẩy trung bình giữa chúng thay đổi thế nào?
:::

::: figure fig:hli-check-shell {fig=q1-08-check-shell width=0.9}
Cho câu 1 của phần tự kiểm tra. Đường cong là năng lượng của electron thứ hai trong đám mây của electron thứ nhất, còn A, B và C là ba chỗ.
:::
