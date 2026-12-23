---
title: Những sóng chạy đi
source: content/Q1-quantum-chemistry/03-states-and-operators/03-waves-that-travel.md
source_hash: 3d003393
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong hộp, mọi thứ đều đứng. Nhưng các electron của hai cái khe đến từ một nơi nào đó và bay tới màn. Trong kính hiển vi electron, chúng chạy qua một cái ống, tất cả cùng một hướng, với tốc độ do bạn chọn. Hàm sóng nào thuộc về một electron như thế?

## Một hàm sin thì không xong {#sec:ope-sine-will-not-do}

Lấy một electron có năng lượng 1 eV trên một cái sàn phẳng. Bước sóng của nó tính từ @eq:orb-de-broglie trong P1, và bằng 1,226 nm. Vậy hãy viết một hàm sin có bước sóng ấy. Độ cong chia cho độ cao của nó là đúng, và nó là nghiệm của phương trình sóng.

Bây giờ hãy bình phương nó. Bình phương có những ngọn đồi và những nút, và từ nút này sang nút kia là 0,61 nm. Thế có nghĩa là ở một số chỗ trong cái ống rỗng, không bao giờ gặp electron. Vì sao lại ở những chỗ ấy? Chỗ nào trong ống cũng giống chỗ nào. Hàm sóng của một electron bay tự do phải có bình phương *phẳng*.

Còn một lỗi thứ hai. Hãy lấy ảnh trong gương của một hàm sin, và nó lại là một hàm sin. Trong nó không có mũi tên nào. Làm sao nó nói được rằng electron bay sang phải?

Vậy ta cần một sóng có bước sóng và có bình phương phẳng. Nếu độ cao là những con số thường thì không thể làm được. Sóng phải lên và xuống, và bình phương của nó lên xuống theo. Bình phương chỉ phẳng mãi được nếu có một độ cao *thứ hai*, lớn ở chỗ độ cao thứ nhất nhỏ.

F1 có một cặp như thế. Ở mỗi vị trí, $\cos^2 + \sin^2 = 1$. Vậy hãy cho sóng hai độ cao ở mỗi vị trí, $\cos kx$ và $\sin kx$, và lấy tổng các bình phương của chúng làm xác suất.

## Một hàng kim đồng hồ {#sec:ope-clock-hands}

Hai con số ở mỗi vị trí là một số phức (@def:wav-complex trong F1). Hãy vẽ nó như một cái kim đồng hồ: số thứ nhất hướng sang phải, số thứ hai hướng lên trên. Khi bạn đi dọc theo đường thẳng, cái kim quay, còn độ dài của nó không bao giờ đổi (@fig:ope-clock-hands-along-a-line). Hết một bước sóng, nó đã quay một vòng.

::: figure fig:ope-clock-hands-along-a-line {fig=q1-03-clock-hands-along-a-line width=1}
Một sóng chạy, vào một thời điểm. Ở mỗi vị trí có một cái kim. Kim nào cũng dài bằng nhau, và mỗi kim quay thêm một chút so với kim ở bên trái nó.
:::

Theo @eq:wav-euler, cả hàng kim này được viết bằng một kí hiệu ngắn:
$$ \psi = \mathrm{e}^{\mathrm{i}kx} = \cos kx + \mathrm{i}\sin kx, \qquad k = \frac{2\pi}{\lambda}. $$ {#eq:ope-running}

Con số $k$ là *số sóng*. Nó nói cứ đi một nanômét thì kim quay một góc bao nhiêu. Với $\mathrm{e}^{-\mathrm{i}kx}$, các kim quay theo chiều ngược lại khi bạn đi sang phải. Vậy sóng này có mũi tên, và hai dấu là hai hướng.

Xác suất là bình phương độ dài của kim. Với một số phức, đó là số ấy nhân với bản có dấu sao của nó:
$$ \lvert\psi\rvert^2 = \psi^*\psi. $$ {#eq:ope-square-with-star}
Với $\mathrm{e}^{\mathrm{i}kx}$, nó bằng 1 ở mọi vị trí. Bình phương phẳng, đúng như ta muốn. Với một hàm thực, nó là $\psi^2$ như cũ.

::: figure fig:ope-travelling-wave {fig=q1-03-travelling-wave width=0.95 interactive=travelling-wave}
Hai phần của một sóng chạy sang phải, và bình phương phẳng của nó. Trên trang web, bạn chọn năng lượng và cho thời gian chạy.
:::

## Toán tử đọc ra động lượng {#sec:ope-momentum}

Động lượng của electron là $h/\lambda$. Viết với $k$, nó là
$$ p = \frac{h}{\lambda} = \hbar k. $$ {#eq:ope-p-of-k}
Vậy động lượng nằm trong cách các kim quay. Cái gì đọc nó ra được? Đạo hàm nói một hàm đổi thế nào từ chỗ này sang chỗ kia. Với sóng của ta,
$$ \frac{\mathrm{d}}{\mathrm{d}x}\,\mathrm{e}^{\mathrm{i}kx} = \mathrm{i}k\,\mathrm{e}^{\mathrm{i}kx}. $$
Hãy nhìn: cái đi ra là chính hàm đã đi vào, nhân với một con số. Sóng chạy là một hàm riêng của đạo hàm. Con số là $\mathrm{i}k$, mà ta muốn có $\hbar k$. Vậy hãy nhân với $-\mathrm{i}\hbar$, vì $-\mathrm{i}\times\mathrm{i} = 1$.

::: law law:ope-momentum (Toán tử của động lượng) {evidence=xp:orb-nickel lean="none: một phép gán được thí nghiệm ủng hộ"}
Động lượng theo hướng $x$ ứng với toán tử
$$ \hat p = -\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}. $$ {#eq:ope-momentum}
Các hàm riêng của nó là những sóng $\mathrm{e}^{\mathrm{i}kx}$, và các giá trị riêng là $\hbar k$.
:::

Ta đã đưa vào những gì? Chỉ có $p = h/\lambda$, hệ thức mà Davisson và Germer đã thử bằng một tinh thể nickel (@xp:orb-nickel trong P1). Còn lại chỉ là viết.

Nó có hợp với những gì ta đã có không? Năng lượng chuyển động là $p^2/2m$. Hãy cho $\hat p$ tác dụng hai lần: $(-\mathrm{i}\hbar)^2 = -\hbar^2$, nên $\hat p^2 = -\hbar^2\,\mathrm{d}^2/\mathrm{d}x^2$. Chia cho $2m_\mathrm{e}$, và đó chính là $\hat T$ của @eq:ope-hamiltonian. Cái dấu trừ trông thật lạ ở Chương 2 là bình phương của một chữ i.

::: example ex:ope-one-electronvolt (Một electron 1 eV)
Từ $E = \hbar^2k^2/2m_\mathrm{e}$ với 0,0381 eV nm², ta được
$$ k = \sqrt{\frac{1}{\qty{0.0381}{}}} = \qty{5.12}{}\ \text{cho mỗi nm}. $$
Bước sóng là $2\pi/5{,}123 = 1{,}226$ nm. Động lượng là $\hbar k = 5{,}40\times10^{-25}$ kg m/s. Chia cho khối lượng, ta được $5{,}93\times10^5$ m/s, tức 593 km trong mỗi giây. Với 3 eV, số sóng lớn gấp $\sqrt3$ lần, 8,87 cho mỗi nm, và bước sóng là 0,708 nm.
:::

::: example ex:ope-test-a-function (Hàm nào có động lượng xác định?)
Cho bốn hàm đi qua $-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$, rồi chia.

- $\mathrm{e}^{-\mathrm{i}kx}$ cho $-\hbar k$ lần chính nó. Có: electron này bay sang trái.
- $\cos kx + \mathrm{i}\sin kx$ là sóng của @eq:ope-running trong bộ áo khác. Có, với $+\hbar k$.
- $\sin kx$ cho một hàm cosin. Hình dạng đổi. Không.
- $\mathrm{e}^{-x^2/s^2}$, một đường hình chuông, cho $x$ nhân với cái chuông ấy. Không.
:::

## Cả hai chiều cùng một lúc {#sec:ope-both-ways}

Vậy hàm sin không có động lượng xác định. Thế nó có gì? Hãy viết nó bằng hai cái kim quay ngược chiều nhau:
$$ \sin kx = \frac{1}{2\mathrm{i}}\left(\mathrm{e}^{\mathrm{i}kx} - \mathrm{e}^{-\mathrm{i}kx}\right). $$ {#eq:ope-sine-two-ways}

Trong nó có cả hai hướng, mỗi hướng một nửa. Đo động lượng của một electron như thế, bạn được $+\hbar k$ hoặc $-\hbar k$, mỗi số trong một nửa số lần. Trung bình thì động lượng bằng không (@fig:ope-real-wave-stands). Đó lại là câu chuyện của mức 2: trung bình là một giá trị mà không electron nào cho thấy.

::: figure fig:ope-real-wave-stands {fig=q1-03-real-wave-stands width=0.95}
Hàm sin là một sóng sang phải và một sóng sang trái, cộng lại. Bình phương của nó có những ngọn đồi. Riêng một sóng thì có bình phương phẳng.
:::

Hàm thực nào cũng vậy: động lượng trung bình của nó bằng không (@exr:ope-real-momentum-zero). Vậy mọi mức của cái hộp, và mọi orbital của P1 mà bạn vẽ được bằng dấu cộng và dấu trừ, thuộc về những electron tính trung bình không đi đâu cả. Chúng không nằm yên. Chúng có năng lượng chuyển động, và với cả hai hướng nó đều bằng nhau.

Bây giờ bạn cũng biết cặp trạng thái trên cái vòng là gì. Ở Chương 2, bạn có thể vẽ $j = +2$ và $j = -2$ thành một sin và một cosin, hoặc thành hai sóng chạy vòng sang phải và sang trái. Cặp thứ hai là $\mathrm{e}^{\pm\mathrm{i}kx}$. Động lượng phân biệt được hai sóng này, còn năng lượng thì không.

## Cái kim quay theo thời gian {#sec:ope-time}

Một hàng kim vào một thời điểm là một bức tranh. Khi nào thì nó chạy? Nó chạy khi mọi kim đều quay theo thời gian. Với photon, năng lượng quyết định tần số, $E = h\nu$ (@eq:lin-photon trong P1). Louis de Broglie lấy cùng quy tắc ấy cho electron. Vậy cái kim của một electron có năng lượng $E$ quay $E/h$ vòng trong một giây. Với 1 eV, đó là $2{,}42\times10^{14}$ vòng, và mỗi vòng mất 4,14 fs.

Một cái kim quay cùng chiều kim đồng hồ theo thời gian và ngược chiều kim đồng hồ dọc theo $x$ là
$$ \Psi = \mathrm{e}^{\mathrm{i}(kx - \omega t)}, \qquad E = \hbar\omega. $$ {#eq:ope-running-in-time}
Chữ $\Psi$ hoa nói rằng trong hàm có cả thời gian. Chờ một chút, và cái kim đã đứng ở một chỗ thì nay gặp lại ở một chỗ hơi xa hơn về bên phải. Sóng chạy sang phải.

Ta lại hỏi cái gì đọc năng lượng ra được. Đạo hàm theo thời gian cho $-\mathrm{i}\omega$ lần hàm ấy. Vậy $\mathrm{i}\hbar$ nhân với đạo hàm này cho $\hbar\omega = E$. Nhưng $\hat H$ cũng cho $E$. Đặt hai cái cạnh nhau, và ta có định luật nói mỗi trạng thái diễn tiến thế nào.

::: law law:ope-time (Một trạng thái thay đổi thế nào) {evidence=xp:ope-krypton lean="none: một định luật của tự nhiên, không phải một định lí"}
Khi không ai đo, trạng thái của một electron thay đổi theo thời gian như sau:
$$ \mathrm{i}\hbar\,\frac{\partial\Psi}{\partial t} = \hat H\Psi. $$ {#eq:ope-time}
:::

Đây là *phương trình Schrödinger có thời gian*. Ta không suy ra nó. Ta thấy nó khớp với một sóng tự do, và Schrödinger đã đặt cược rằng nó đúng với mọi $\hat H$. Mục sau cho thấy một phép thử, trong đó các electron của một nguyên tử theo đúng thời gian biểu của nó.

## Đứng yên với cái kim đang quay {#sec:ope-stands-still}

Đặt một mức của cái hộp vào định luật này, tức là một hàm có $\hat H\psi = E\psi$. Câu trả lời tìm được ngay:
$$ \Psi(x, t) = \psi(x)\,\mathrm{e}^{-\mathrm{i}Et/\hbar}. $$ {#eq:ope-stationary}

Mọi vị trí có chung một cái kim, và ở đâu nó cũng quay nhanh như nhau. Còn đám mây thì làm gì? Bình phương độ dài của một cái kim không biết kim chỉ về đâu. Vậy lúc nào cũng có $\lvert\Psi\rvert^2 = \psi^2$. Không có gì chuyển động (@fig:ope-sharp-energy-stands-still).

::: figure fig:ope-sharp-energy-stands-still {fig=q1-03-sharp-energy-stands-still width=0.95}
Mức 2 của một cái hộp vào bốn thời điểm. Cái kim đã quay, hai phần của hàm sóng đã đổi, còn đám mây thì vẫn thế.
:::

Vì vậy, trạng thái có năng lượng xác định được gọi là **trạng thái dừng**. Trong nó, không trung bình nào và không xác suất nào thay đổi. Một nguyên tử ở trạng thái thấp nhất có thể chờ một triệu năm, và đám mây của nó vẫn như ngày đầu. Đừng nghĩ cái kim là một thứ quay vòng *ở trong hộp*. Nó là góc của một số phức, và không nằm ở chỗ nào cả.

::: example ex:ope-two-clocks (Đồng hồ của hai mức)
Trong hộp 1 nm, mức 1 có 0,376 eV. Một vòng của kim mất
$$ \frac{\const[6]{h}}{\qty{0.376}{eV}} = \qty{11.0}{fs}. $$
Mức 2 có năng lượng gấp bốn, 1,504 eV, và kim của nó cần 2,75 fs. Kim thứ nhất quay một vòng thì kim thứ hai quay bốn vòng.
:::

::: remark
**Lấy số không ở đâu?** Ai tính năng lượng từ một mặt sàn khác thì được những tốc độ quay khác. Nếu mọi năng lượng đều cao hơn 1 eV thì cứ 4,14 fs, mỗi kim quay thêm một vòng. Nhưng tất cả cùng làm như thế. Không đám mây nào thay đổi, và không ai đo được tốc độ của riêng một cái kim. Cái đo được là kim này nhanh hơn kim kia bao nhiêu. Mục sau nói về điều đó.
:::

Bây giờ ta có thể gom các toán tử của mình lại.

::: figure fig:ope-table-of-operators {fig=q1-03-table-of-operators width=1}
Các toán tử của tập này cho một electron trên đường thẳng. Trong không gian ba hướng, hai toán tử đầu có một bản cho mỗi hướng, và $\hat T$ là tổng của ba phần.
:::

::: check chk:ope-travel
1. @fig:ope-check-clock vẽ kim của ba mức trong cùng một cái hộp, lúc đầu và nửa femtô giây sau. Kim nào thuộc về mức cao nhất?
2. Một sóng là $\mathrm{e}^{-\mathrm{i}kx}$ với $k = 10$ cho mỗi nm. Electron bay về phía nào, và năng lượng chuyển động của nó là bao nhiêu?
3. Một electron ở mức 3 của cái hộp có động lượng trung bình bao nhiêu? Đo một lần thì bạn được gì?
4. Một người bạn nói: "Ở trạng thái dừng, electron không chuyển động." Câu này đúng ở phần nào?
:::

::: figure fig:ope-check-clock {fig=q1-03-check-clock width=0.85}
Cho câu hỏi thứ nhất. Ba cái kim lúc đầu, và cũng ba cái kim ấy nửa femtô giây sau.
:::
