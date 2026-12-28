---
title: Láng giềng trung bình
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/05-the-average-neighbour.md
source_hash: e3b26739
translator: agent:vi-2026-12
reviewed_by: ""
---

Câu trả lời chính xác cho tấm thì khó, còn cho không gian thì không ai có. Vì vậy từ lâu người ta đã dùng một lối tắt. Nó chỉ dài một dòng, và nó sai theo một cách dạy ta được nhiều điều.

## Bốn láng giềng thành một {#sec:nei-average}

Cái gì làm phép đếm khó? Mỗi ô nhìn vào bốn láng giềng, và các láng giềng ấy lại nhìn vào những ô khác. Bây giờ hãy cắt cái chuỗi này. Đừng hỏi lúc này bốn láng giềng có màu gì. Hãy cho mỗi láng giềng điểm *trung bình* $m$ của cả tấm. Đó là một **trường trung bình**.

::: figure fig:nei-average-neighbour {fig=p6-13-average-neighbour width=1}
Trái: một ô và bốn láng giềng thật của nó, thay đổi từng lúc. Phải: cũng ô ấy, với bốn láng giềng đều có điểm trung bình $m = 0{,}5$.
:::

::: law law:nei-mean-field (Trung bình của mọi láng giềng) {lean="none: một thừa số Boltzmann cho hai trạng thái, với một trung bình ở chỗ của các láng giềng"}
Nếu mỗi láng giềng trong bốn láng giềng có điểm trung bình $m$, thì điểm của ô ở giữa có trung bình là
$$ m = \tanh\!\left(\frac{4\,\varepsilon_\mathrm{n}\,m}{kT}\right). $$ {#eq:nei-mean-field}
Đây là một ước đoán, không phải câu trả lời chính xác cho một tấm.
:::

Lí do gói được trong ba dòng. Với những láng giềng như thế, ô giữa sẫm có năng lượng $-4\varepsilon_\mathrm{n}m$, còn ô giữa nhạt có $+4\varepsilon_\mathrm{n}m$. Đặt $y = 4\varepsilon_\mathrm{n}m/(kT)$ thì hai thừa số là $\mathrm{e}^{y}$ và $\mathrm{e}^{-y}$, nên điểm trung bình là $(\mathrm{e}^{y} - \mathrm{e}^{-y})/(\mathrm{e}^{y} + \mathrm{e}^{-y}) = \tanh y$. Mà ô ở giữa cũng là một ô như mọi ô khác, nên điểm trung bình của nó phải đúng bằng $m$ mà ta đã dùng lúc đầu.

Phương trình có $m$ ở cả hai vế. Bạn giải nó được bằng một hình vẽ. Vế trái là một đường thẳng, vế phải là một đường cong, và các câu trả lời là những điểm chúng gặp nhau.

::: figure fig:nei-line-meets-curve {fig=p6-13-line-meets-curve width=1}
Hai vế của @eq:nei-mean-field theo $m$. Ở $kT = 2{,}5\,\varepsilon_\mathrm{n}$ chúng gặp nhau ba lần, ở $5\,\varepsilon_\mathrm{n}$ chỉ gặp ở không. Ở $4\,\varepsilon_\mathrm{n}$, đường cong bắt đầu với đúng độ dốc của đường thẳng.
:::

::: example ex:nei-average-neighbour (Tính tay cho hai nhiệt độ)
*Ở $kT = 2\varepsilon_\mathrm{n}$.* Bắt đầu với $m = 1$ và đặt nó vào vế phải: $\tanh2 = 0{,}964$. Lại đặt số này vào: $\tanh1{,}928 = 0{,}959$. Rồi 0,958, và nó dừng ở đó. Điểm chính xác là 0,911.

*Ở $kT = 5\varepsilon_\mathrm{n}$.* Lại bắt đầu với 1: 0,664; 0,486; 0,370, và cứ thế. Nó giảm về không, chỉ có điều ngày càng chậm.

*Bước chuyển ở đâu?* Muốn có điểm gặp nhau thứ hai thì đường cong phải bắt đầu dốc hơn đường thẳng. Với $y$ nhỏ thì $\tanh y \approx y$, nên độ dốc lúc đầu là $4\varepsilon_\mathrm{n}/(kT)$. Nó bằng 1 ở $kT_\mathrm{c} = 4\,\varepsilon_\mathrm{n}$.

*Nhìn lại.* Vị trí chính xác là 2,269. Lối tắt đặt nó cao gấp 1,76 lần, tức là cao quá ba phần tư.
:::

::: figure fig:nei-too-high {fig=p6-13-too-high-by-three-quarters width=1}
Điểm trung bình của một tấm vô tận: láng giềng trung bình và công thức chính xác. Cả hai đều có một bước chuyển ở một nhiệt độ. Vị trí và hình dạng thì khác nhau.
:::

## Lối tắt sai ở đâu {#sec:nei-average-wrong}

Hãy cho lối tắt qua phép thử gay go nhất, một hàng. Ở đó mỗi ô có hai láng giềng. Cũng các bước ấy cho một bước chuyển ở $kT = 2\varepsilon_\mathrm{n}$, trong khi bạn đã chứng minh rằng một hàng không có bước chuyển nào (@sec:nei-long-row). Vậy với một hàng, láng giềng trung bình sai ở chính điều quan trọng nhất. Với một tấm, nó đúng khi nói rằng có một bước chuyển, và sai về vị trí. Trong không gian, mỗi ô có sáu láng giềng, và ở đó nó còn khá hơn. Một ô càng có nhiều láng giềng thì chúng càng gần với trung bình của mình, và láng giềng nào đã lật càng ít quan trọng.

Cái gì đã mất đi khi ta cắt? Những hòn đảo. Trong một tấm thật, sẫm đứng cạnh sẫm. Một ô ở bờ đảo thấy hai hoặc ba láng giềng cùng màu với mình, còn điểm trung bình không biết gì về điều này. Láng giềng trung bình trải đều sự đồng màu ra khắp tấm, và vì thế làm nó trông mạnh hơn thực tế.

## Gần đỉnh của đường sôi {#sec:nei-near-the-top}

Bây giờ hãy xem hình dạng. Ở sát bước chuyển của mình, láng giềng trung bình cho
$$ m \approx \sqrt3\,\left(1 - \frac{T}{T_\mathrm{c}}\right)^{1/2}. $$ {#eq:nei-half}
Vậy điểm lớn lên như một căn bậc hai (@exr:nei-one-half). Tấm có số mũ 1/8, và trong không gian là 0,3265. Còn cái ống chứa carbon dioxide thì sao?

::: example ex:nei-carbon-dioxide (Số mũ của cái ống thuỷ tinh)
Hiệu của hai khối lượng riêng đứng vào chỗ của $m$. Theo dữ liệu của [@nistgas2026], với đỉnh ở 304,13 K:

| $T$, tính bằng K | thấp hơn đỉnh, tính bằng K | chất lỏng trừ hơi, tính bằng g/cm³ |
| ---: | ---: | ---: |
| 280,04 | 24,09 | 0,761 |
| 303,17 | 0,958 | 0,246 |

*Tìm số mũ.* Nếu hiệu ấy lớn lên như (khoảng cách)$^{p}$ thì
$$ p = \frac{\ln(\qty{0.761}{}/\qty{0.246}{})}{\ln(\qty{24.09}{}/\qty{0.958}{})} = \frac{\qty{1.13}{}}{\qty{3.22}{}} = \qty{0.35}{}. $$

*Nhìn lại.* Con số này xa 1/2 và gần 0,33. Cái lưới trong không gian, một mô hình đồ chơi không biết gì về carbon và oxygen, lại đến gần hơn mọi lí thuyết dùng một láng giềng trung bình.
:::

::: figure fig:nei-shape-near-top {fig=p6-13-shape-near-the-top width=1}
Hiệu khối lượng riêng của chất lỏng và hơi carbon dioxide theo khoảng cách đến đỉnh, cả hai theo luỹ thừa của mười. Các điểm: cứ mười dòng dữ liệu của [@nistgas2026] thì lấy một. Hai đường thẳng có độ dốc 0,350 và 1/2.
:::

Phương trình van der Waals cũng là một láng giềng trung bình: mỗi phân tử cảm thấy lực hút trung bình của mọi phân tử khác (@der:fug-critical-constants). Nó cũng cho số mũ 1/2. Vì thế cái vòm mà nó vẽ ra không đủ bẹt ở đỉnh.

Vì sao một món đồ chơi lại giỏi đến thế ở đây? Ở xa đỉnh, mỗi chất lưu là một trường hợp riêng. Ở gần đỉnh, có những giọt và những lỗ trống đủ mọi cỡ, như trong hình ở giữa của @fig:nei-three-grids. Khi ấy, một phân tử riêng lẻ trông ra sao không còn quan trọng. Điều quan trọng là lực hút có tầm ngắn, không gian có ba chiều, và thứ phải quyết định là một con số, đặc hơn hay loãng hơn. Mọi chất lưu loại này có cùng số mũ [@pelissetto2002].

Đừng chờ thêm chữ số từ dữ liệu của chúng tôi. Các điểm đến từ một phương trình đã được khớp với các phép đo, và một phương trình như thế có hình dạng riêng của nó trong một độ cuối cùng dưới đỉnh. Bài thực hành với dữ liệu của chương này xem xét điều đó (@lab:nei-carbon-dioxide-near-the-top).

::: check chk:nei-which-power
@fig:nei-check-power vẽ hai đường thẳng trên giấy có luỹ thừa của mười ở cả hai trục. Một đường thuộc về láng giềng trung bình, đường kia thuộc về cái lưới trong không gian.

1. Đường nào là đường nào?
2. Bạn đi về phía đỉnh, cho đến khi khoảng cách nhỏ đi 100 lần. Trong mỗi trường hợp, hiệu giữa chất lỏng và hơi nhỏ đi bao nhiêu lần?
:::

::: figure fig:nei-check-power {fig=p6-13-check-which-power width=0.9}
Dành cho @chk:nei-which-power. Hai chất lưu ở gần đỉnh của đường sôi.
:::
