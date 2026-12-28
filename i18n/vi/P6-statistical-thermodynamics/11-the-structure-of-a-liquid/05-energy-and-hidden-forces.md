---
title: Năng lượng và những lực ẩn
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/05-energy-and-hidden-forces.md
source_hash: ff54025a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có đường cong. Nó dùng để làm gì? Nó chứa nhiều thứ hơn là khoảng cách. Nếu bạn biết thêm năng lượng của một cặp, nó cho bạn năng lượng của cả chất lỏng.

## Năng lượng của một chất lỏng {#sec:rdf-energy}

Hãy hỏi một nguyên tử. Trong lớp ở $r$ nó có $4\pi r^2\rho\,g(r)\,\mathrm{d}r$ láng giềng. Với mỗi láng giềng nó có năng lượng $u(r)$. Hãy cộng tất cả các lớp. Rồi làm thế cho cả $N$ nguyên tử, và *lấy một nửa*, vì mỗi cặp đã được đếm từ cả hai đầu.

::: law law:rdf-energy (Năng lượng từ các khoảng cách) {lean="none: một lập luận bằng phép đếm, một dòng trong bài"}
Nếu năng lượng của một chất lỏng là tổng trên các cặp của nó, thì phần đến từ các lực là
$$ U_\mathrm{pot} = \frac N2\int_0^\infty 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r. $$ {#eq:rdf-energy}
:::

Hãy chú ý chữ "nếu". Chương 10 đã thấy rằng ba nguyên tử ở cạnh nhau không phải lúc nào cũng bằng tổng các cặp của chúng (@sec:vir-not-enough). Vậy định luật này có điều kiện, và ta thử được xem nó đúng đến đâu.

::: example ex:rdf-energy-argon (Argon, từ những vòng đến nhiệt)
Hãy lấy $g(r)$ đo được của argon ở 85 K, và đường cong của cặp ở Chương 10. Bảng này có tổng trên các lớp, cho một nguyên tử, chia cho $k$.

| từ, đến, nm | 0 đến 0,35 | 0,35 đến 0,42 | 0,42 đến 0,519 | 0,519 đến 0,85 | xa hơn |
| --------------------- | -----: | -----: | -----: | -----: | -----: |
| số láng giềng | 0,8 | 6,6 | 4,7 | 42 | nhiều |
| một nửa năng lượng, K | +42 | −325 | −168 | −178 | −60 |

Table: Năng lượng của một nguyên tử argon trong chất lỏng.

Tổng là −690 K. Cho một mol thì được $-690\times8{,}3145 = -5{,}74$ kJ/mol.

Còn đo được thì sao? Ở 85 K, năng lượng của hơi cao hơn năng lượng của chất lỏng 5,82 kJ/mol [@nistgas2026], hay 700 K cho một nguyên tử. Động năng thì hai bên như nhau. Vậy chất lỏng nằm thấp hơn các nguyên tử rời của nó 700 K, và ta đã tính ra 690.

*Nhìn lại.* Đường cong của cặp đến từ một chất khí trên cái cân. Các khoảng cách đến từ neutron. Nhiệt đến từ một bảng về sự sôi. Ba phép đo không biết gì về nhau mà khớp với nhau trong vòng 2 %.
:::

::: figure fig:rdf-energy-shells {fig=p6-11-energy-from-shells width=1}
Trên: $g(r)$ đo được của argon ở 85 K và đường cong của cặp. Dưới: mỗi khoảng cách góp bao nhiêu vào năng lượng của một nguyên tử. Lớp thứ nhất góp hai phần ba.
:::

Sự ăn khớp này có tốt như vẻ ngoài của nó không? Chưa chắc. Hãy đặt chính đường cong của cặp ấy vào mô hình của Mục 3, ở cùng khối lượng riêng và ở 85 K. Các nguyên tử của mô hình ngồi vào nơi mà *đường cong này* muốn, và tổng là −756 K. Như vậy là sâu quá 8 %. Ở 100 K câu chuyện cũng thế: mô hình có −698 K, còn bảng số có 632 K giữa chất lỏng và hơi.

Vì sao các khoảng cách đo được lại cho kết quả tốt hơn? Các nguyên tử thật ngồi gần nhau hơn 0,012 nm so với những gì đường cong của ta cho phép. Ở đó đường cong đã là một bức tường dốc, và cột đầu của bảng phải trả giá cho điều ấy bằng +42 K. *Vậy là hai sai số gần như đã triệt tiêu nhau.* Kích thước trong đường cong của ta thì to quá, và năng lượng của tất cả các cặp gộp lại thì sâu quá. Sai số thứ nhất là loại mà một chất khí khó làm lộ ra (@sec:vir-fit-hides). Ở sai số thứ hai, ba nguyên tử ở cạnh nhau có thể góp một phần (@sec:vir-not-enough), nhưng cái tổng này không cho biết phần ấy lớn chừng nào. Một con số khớp chưa phải là một chứng minh.

Có một cách nhanh hơn, với thung lũng vách thẳng, $\varepsilon/k = 93$ K. Mỗi láng giềng ở trong thung lũng cho 93 K, và mỗi cặp thuộc về hai nguyên tử.

::: example ex:rdf-neighbours-of-argon (Số láng giềng từ một lượng nhiệt)
Một nguyên tử argon cần bao nhiêu láng giềng ở trong thung lũng, nếu cả lượng nhiệt 700 K đều do chúng mà có?

$700 = n\times93/2$, nên $n = 15$. Ở điểm sôi, 87,3 K, nhiệt 6,51 kJ/mol [@gosman1969, page 19] cho $(6510 - 726)/8{,}3145 = 696$ K, sau khi trừ công $RT$ để đẩy không khí. Câu trả lời vẫn thế.

Nhưng đường cong đo được chỉ có 12,2 nguyên tử cho đến 0,522 nm, nơi thung lũng này hết.

*Nhìn lại.* Ước lượng này cao quá một phần tư. Lí do nằm ở cái mép. Một thung lũng đáy phẳng không có gì ở ngoài mép của nó. Lực hút thật thì còn đi tiếp: ở ví dụ trước, một phần ba năng lượng đến từ bên ngoài lớp thứ nhất. Với một cây bút chì và một dòng tính, như thế không tệ.
:::

::: figure fig:rdf-in-the-well {fig=p6-11-neighbours-in-the-well width=0.9}
Một lát cắt của mô hình ở 100 K, mô phỏng. Cái vòng là chỗ hết của thung lũng vách thẳng, cách nguyên tử ở giữa 0,522 nm.
:::

## Khi không có ai khác {#sec:rdf-thin}

Hãy nghĩ đến một chất khí loãng đến mức một cặp ở xa mọi nguyên tử khác. Khi đó không có gì thay đổi khả năng gặp một khoảng cách, ngoài năng lượng của chính cặp ấy. Chỗ này được tính là $\mathrm{e}^{-u(r)/(kT)}$ thay vì là một. Đó đúng là điều mà $g(r)$ hỏi.

::: law law:rdf-thin-gas (Chất khí loãng) {lean="none: giới hạn của tỉ số hai tích phân cấu hình"}
Khi khối lượng riêng tiến đến không,
$$ g(r) \to \mathrm{e}^{-u(r)/(kT)}. $$ {#eq:rdf-thin-gas}
:::

::: derivation der:rdf-thin-gas (Mọi nguyên tử khác đi xa) {lean="none: giới hạn của tỉ số hai tích phân cấu hình"}
Hãy giữ hai nguyên tử ở khoảng cách $r$ và lấy tổng trên các chỗ của $N - 2$ nguyên tử còn lại. Cách nào cũng có thừa số $\mathrm{e}^{-u(r)/(kT)}$ của cặp ta đang giữ. Phần còn lại là một cái tổng, trong đó hai nguyên tử này tác dụng lên những nguyên tử khác. Trong một thể tích lớn có ít nguyên tử, gần như ở cách nào thì mọi nguyên tử khác cũng ở xa. Vậy phần còn lại là cùng một con số cho mọi $r$, và nó mất đi khi ta chia cho giá trị của một cặp ở xa nhau. Cái còn lại là thừa số của cặp ấy.
:::

Mô hình của chất khí cho thấy điều đó (@fig:rdf-thin-gas). Ở 150 K, với 0,2 nguyên tử trong 1 nm³, giá trị cao nhất phải là $\mathrm{e}^{118/150} = 2{,}20$, ở 0,39 nm. Giá trị cao nhất của mô hình cũng là 2,20. Từ 0,38 nm trở đi, không điểm nào cách đường này quá 0,03.

::: figure fig:rdf-thin-gas {fig=p6-11-thin-gas-gives-the-pair width=0.9}
Argon ở 150 K, 0,2 nguyên tử trong 1 nm³, mô phỏng (các điểm), và thừa số của một cặp duy nhất (đường liền).
:::

Bạn có thấy cây cầu không? Chương 10 có $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ ở dưới dấu tổng của nó. Trong một chất khí loãng, đó là $g(r) - 1$. *Hệ số virial thứ hai là một cái tổng trên cấu trúc của chất khí.*

## Đường cong không phải của cặp {#sec:rdf-mean-force}

Bây giờ đi ngược lại. Trong chất khí loãng, bạn lấy logarit của $g(r)$ là có năng lượng của cặp, $u(r) = -kT\ln g(r)$. Sao không làm thế với chất lỏng?

Bạn cứ việc làm. Nhưng cái thu được là một thứ khác, và nó có tên riêng.

::: definition def:rdf-mean-force (Thế của lực trung bình) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thế của lực trung bình** là $w(r) = -kT\ln g(r)$. Độ dốc của nó là lực trung bình lên hai phân tử được giữ ở khoảng cách $r$, trong khi mọi phân tử khác chuyển động.
:::

::: example ex:rdf-peak-to-energy (Một cái đỉnh đổi ra năng lượng)
Một cái đỉnh có $g = 3$. Ở đó thế của lực trung bình sâu bao nhiêu?

$-\ln 3 = -1{,}10$. Vậy nó sâu 1,1 $kT$. Ở 85 K, đó là 93 K nhân với $k$. Một thung lũng có $g = 0{,}5$ là một ngọn đồi cao $+\ln 2 = 0{,}69$ $kT$.

*Nhìn lại.* Nhiều gấp ba lần, nghe như một trật tự mạnh. Tính ra năng lượng thì nó chỉ hơn năng lượng nhiệt một chút.
:::

@fig:rdf-two-curves có cả hai đường cong cho argon ở 85 K. Chúng không giống nhau. Hãy nhìn chỗ 0,519 nm. Ở đó cặp vẫn hút nhau: đường cong của nó ở −39 K và đi lên theo khoảng cách. Nhưng thế của lực trung bình lại có một *ngọn đồi* ở đó, +48 K. Và ở 0,70 nm nó có thung lũng thứ hai, nơi cặp không có gì cả.

::: figure fig:rdf-two-curves {fig=p6-11-two-curves-that-differ width=1}
Argon ở 85 K. Đường cong của cặp ở Chương 10, và $-T\ln g(r)$ từ đường cong đo được. Cả hai đều là năng lượng chia cho $k$.
:::

Ngọn đồi ấy từ đâu ra? Từ những nguyên tử khác. Hai nguyên tử cách nhau 0,519 nm thì có giữa chúng một khe hẹp quá, nguyên tử thứ ba không vào được. Đám đông đập vào chúng từ phía ngoài, còn từ phía khe thì không ai đập. Vậy là chúng bị đẩy lại gần nhau. Đây lại là cái que thứ ba của Mục 2.

Có thể có một cú đẩy như thế mà trên đời không hề có lực hút nào. Trên hàng đầy của Mục 2, hai que chạm nhau nhiều gấp 2,78 lần so với ngẫu nhiên. Đó là một thung lũng sâu $\ln 2{,}78 = 1{,}02$ $kT$, chỉ do các que khác làm ra. Một cái khay cho thấy điều này (@fig:rdf-gap). *Giữa hai quả cầu lớn ở gần nhau có một khe mà các quả nhỏ không vào được. Chúng đẩy từ mọi phía còn lại.* Tập P13 nói thêm về chuyện này.

::: figure fig:rdf-gap {fig=p6-11-gap-in-a-tray width=1}
Hai quả cầu lớn giữa những quả nhỏ, hình vẽ. Không quả nào hút quả nào. Phần tô màu là chỗ mà tâm của các quả nhỏ không vào được. Khi hai quả lớn gặp nhau, hai phần chỗ bị đóng của chúng đè lên nhau, và các quả nhỏ có thêm chỗ.
:::

Vậy hãy phân biệt hai thứ. $u(r)$ thuộc về hai phân tử, và nó không biết đến nhiệt độ. $w(r)$ thuộc về hai phân tử *ở trong một đám đông*. Nó thay đổi theo khối lượng riêng và theo nhiệt độ. Nó vừa là năng lượng vừa là entropy, giống như $A$.

::: check chk:rdf-energy
1. Trở lại @fig:rdf-two-curves. Ở khoảng cách nào cả hai đường cong đều nói "hút lại gần nhau", và ở khoảng cách nào chỉ một đường nói thế?
2. Lực hút của một cặp được làm mạnh gấp đôi, còn $g(r)$ gần như giữ nguyên. $U_\mathrm{pot}$ thay đổi ra sao?
3. Các quả cầu cứng không có năng lượng nào khác ngoài năng lượng của chuyển động bay. Với chúng, $w(r)$ có bằng không không?
:::
