---
title: Bốn ô trong một vòng
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/01-four-squares-in-a-ring.md
source_hash: dfa4cffc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với bốn mảnh giấy vuông. Mỗi mảnh có một mặt sẫm và một mặt nhạt. Xếp chúng thành một vòng, để mỗi ô có hai láng giềng. Như thế đủ nhỏ để đếm được tất cả.

## Mười sáu cách {#sec:nei-sixteen-ways}

Mỗi ô cho thấy mặt sẫm hoặc mặt nhạt. Vậy có $2^4 = 16$ cách. Các ô phân biệt được nhờ chỗ của chúng. Bây giờ hãy đặt cho các láng giềng một cái giá.

::: definition def:nei-grid-energy (Cái giá của một láng giềng)
Cho mỗi ô một điểm: $+1$ nếu sẫm và $-1$ nếu nhạt. Một cặp láng giềng có điểm *bằng nhau* có năng lượng $-\varepsilon_\mathrm{n}$, và một cặp có điểm *khác nhau* có năng lượng $+\varepsilon_\mathrm{n}$. Năng lượng của cái lưới là tổng trên mọi cặp láng giềng. Chúng ta viết
$$ K = \frac{\varepsilon_\mathrm{n}}{kT} $$ {#eq:nei-k}
cho cái giá đo bằng $kT$.
:::

Đó là **mô hình Ising**, xếp thành hàng, thành tấm hoặc trong không gian. Vật lí dùng nó cho nam châm, và ở đó mỗi điểm là một nam châm nhỏ chỉ lên hoặc chỉ xuống. Các sách khác viết $J$ thay cho $\varepsilon_\mathrm{n}$ của chúng tôi.

::: figure fig:nei-ring-all {fig=p6-13-ring-of-four-all-16 width=1}
Cả 16 cách của một vòng bốn ô, xếp theo năng lượng. Hai cách có mọi ô cùng màu nằm thấp nhất. Một vạch ngắn giữa hai ô đánh dấu một chỗ đứt.
:::

::: example ex:nei-ring-of-four (Một cái tổng cho bốn ô)
Vòng này có bốn cặp láng giềng.

*Đếm.* Nếu tất cả cùng màu, năng lượng là $-4\varepsilon_\mathrm{n}$: 2 cách. Nếu các ô xen kẽ nhau thì cả bốn cặp đều khác màu và năng lượng là $+4\varepsilon_\mathrm{n}$: 2 cách. 12 cách còn lại có hai cặp cùng màu và hai cặp khác màu, nên năng lượng bằng 0.

*Cộng lại.* Tổng trên mọi cách là
$$ Q = 2\,\mathrm{e}^{4K} + 12 + 2\,\mathrm{e}^{-4K}. $$
Ở $kT = \varepsilon_\mathrm{n}$ ta có $K = 1$ và $Q = 109{,}20 + 12 + 0{,}04 = 121{,}23$.

*Chia phần.* Tỉ lệ để mọi ô cùng màu là $109{,}20/121{,}23 = 0{,}901$.

*Nhìn lại.* Hai cách tốt nhất chiếm 90 %, dù chúng chỉ là 2 trong 16 cách. Ở $K = 0{,}5$ chúng chiếm 0,546, và ở $K = 0{,}25$ chỉ còn 0,299. Vậy cái vòng đi từ "tất cả cùng màu" đến "thế nào cũng được" từng chút một. Không có bước nhảy nào.
:::

::: figure fig:nei-ring-numbers {fig=p6-13-ring-in-numbers width=1}
Ba mức năng lượng của cái vòng ở bốn nhiệt độ: số cách, thừa số, và tỉ lệ của tất cả các cách ấy gộp lại.
:::

## Hãy đếm các chỗ đứt {#sec:nei-breaks}

Với một vòng $N$ ô, đừng nhìn các ô. Hãy nhìn các *chỗ đứt*. Chỗ đứt là nơi hai ô láng giềng khác màu nhau.

::: law law:nei-ring (Cái tổng của một vòng) {lean="none: một tổng hữu hạn dùng định lí nhị thức, được dẫn ra dưới đây và kiểm tra với vòng bốn ô"}
Với một vòng $N$ ô,
$$ Q = (2\cosh K)^N + (2\sinh K)^N. $$ {#eq:nei-ring}
Công thức này là chính xác.
:::

::: derivation der:nei-ring (Mọi chỗ đứt của một vòng) {lean="none: đại số với định lí nhị thức"}
1. Hãy đi một lần quanh vòng. Mỗi chỗ đứt đổi màu, và cuối cùng bạn trở về màu đầu tiên. Vì thế số chỗ đứt $n$ là số chẵn.
2. Một vòng có $N$ nơi có thể đứt. Số cách chọn $n$ nơi trong số đó là $\binom{N}{n}$. Khi các nơi đã chọn xong, màu của ô đầu tiên định luôn màu của mọi ô khác. Như vậy có $2\binom{N}{n}$ cách.
3. Với $n$ chỗ đứt, có $N-n$ cặp cùng màu và $n$ cặp khác màu. Thừa số là $(\mathrm{e}^{K})^{N-n}(\mathrm{e}^{-K})^n$.
4. Theo định lí nhị thức, tổng trên *mọi* $n$ là $(\mathrm{e}^K + \mathrm{e}^{-K})^N$. Nếu đặt dấu trừ trước mỗi $n$ lẻ thì tổng là $(\mathrm{e}^K - \mathrm{e}^{-K})^N$. Hãy cộng cả hai. Các số hạng lẻ mất đi, và các số hạng chẵn có mặt hai lần:
$$ Q = (\mathrm{e}^K + \mathrm{e}^{-K})^N + (\mathrm{e}^K - \mathrm{e}^{-K})^N. $$
Với $2\cosh K = \mathrm{e}^K + \mathrm{e}^{-K}$ và $2\sinh K = \mathrm{e}^K - \mathrm{e}^{-K}$, đó chính là @eq:nei-ring.
:::

Hãy thử: $(2\cosh1)^4 + (2\sinh1)^4 = 90{,}72 + 30{,}52 = 121{,}23$, đúng như trong @ex:nei-ring-of-four.

## Hàng dài thì luôn đứt {#sec:nei-long-row}

Trong một vòng dài, số hạng thứ hai nhỏ so với số hạng thứ nhất. Khi đó $Q = (\mathrm{e}^K + \mathrm{e}^{-K})^N$, và đây là tích của $N$ dấu ngoặc bằng nhau. Mỗi dấu ngoặc thuộc về một nơi giữa hai ô, và có hai số hạng: "cùng màu" và "đứt". Vậy các chỗ đứt của một hàng dài không biết gì về nhau. Mỗi nơi bị đứt với tỉ lệ
$$ \frac{\mathrm{e}^{-K}}{\mathrm{e}^{K} + \mathrm{e}^{-K}} = \frac{1}{1 + \mathrm{e}^{2K}}. $$ {#eq:nei-break-share}

::: law law:nei-neighbours-in-a-row (Một hàng đồng màu đến đâu) {lean="none: trung bình trên hai số hạng, và các chỗ đứt độc lập với nhau"}
Hãy nhân điểm của hai ô với nhau. Tích là $+1$ nếu chúng cùng màu và $-1$ nếu không. Trong một hàng dài, trung bình của tích ấy là
$$ \tanh K \quad\text{với hai láng giềng}, \qquad (\tanh K)^d \quad\text{với hai ô cách nhau $d$ chỗ.} $$ {#eq:nei-tanh}
:::

Phần thứ hai có được vì các chỗ đứt độc lập với nhau: tích qua $d$ bước là tích của $d$ thừa số, và mỗi thừa số có trung bình là $\tanh K$.

::: figure fig:nei-one-break {fig=p6-13-one-break-in-a-row width=1}
Một chỗ đứt trong một hàng. Nó tốn $2\varepsilon_\mathrm{n}$, dù sau nó có bao nhiêu ô đi nữa. Và nó có thể nằm ở bất cứ nơi nào giữa hai ô.
:::

::: example ex:nei-long-row (Một hàng một triệu ô)
Độ đồng màu của hai láng giềng là 0,197; 0,462; 0,762 và 0,964 khi $K = 0{,}2$; 0,5; 1 và 2. Các số này không bao giờ bằng 1.

*Một hàng đứt bao nhiêu lần?* Theo @eq:nei-break-share, cứ $1 + \mathrm{e}^{2K}$ ô thì có một chỗ đứt. Với $K = 1$, đó là một chỗ trong 8,4 ô, với $K = 2$ là một trong 56 ô, và với $K = 3$ là một trong 404 ô. Một hàng một triệu ô có khoảng 2500 chỗ đứt ở $K = 3$. Áo của người đầu hàng không nói được gì về áo của người cuối hàng.

*Nhìn lại.* Làm hàng lạnh đi thì các đoạn dài ra. Nhưng với mỗi nhiệt độ trên không, luôn có một hàng đủ dài để đứt.
:::

::: figure fig:nei-agreement-fades {fig=p6-13-agreement-fades-in-a-row width=1}
Độ đồng màu của hai ô trong một hàng dài, theo khoảng cách giữa chúng, với bốn giá trị của $K$. Đường cong nào cũng về không.
:::

Vì sao một hàng không giữ được với nhau? Hãy nhìn @fig:nei-one-break. Một chỗ đứt chỉ tốn $2\varepsilon_\mathrm{n}$ một lần, dù bao nhiêu ô phía sau bị lật. Vậy kho giữ lại thừa số $\mathrm{e}^{-2K}$ trong số cách của mình. Nhưng hàng có bao nhiêu ô thì chỗ đứt có bấy nhiêu nơi để nằm. Trong một hàng dài, số nơi thắng. Đó là câu trả lời cho phần đầu của dự đoán: không.

Ernst Ising tìm ra điều này trong luận án của ông ở Hamburg, một trăm năm trước. Rồi ông kết luận rằng trong không gian cũng vậy, và ở điểm này ông sai [@deoliveira2025]. Hai mục tiếp theo cho bạn thấy vì sao một tấm lại là chuyện khác.

::: check chk:nei-count-the-breaks
1. @fig:nei-check-breaks vẽ ba vòng sáu ô. Mỗi vòng có năng lượng bao nhiêu, tính bằng $\varepsilon_\mathrm{n}$?
2. Một vòng có thể có đúng ba chỗ đứt không?
3. Một vòng sáu ô có bao nhiêu cách với đúng hai chỗ đứt?
:::

::: figure fig:nei-check-breaks {fig=p6-13-check-count-the-breaks width=0.9}
Dành cho @chk:nei-count-the-breaks. Ba vòng sáu ô.
:::
