---
title: Bài tập
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/exercises.md
source_hash: 2a516caf
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi năng lượng tính theo cái giá $\varepsilon_\mathrm{n}$, và $K = \varepsilon_\mathrm{n}/(kT)$. "Các mép nối với nhau" nghĩa là ô cuối của một hàng hoặc một cột là láng giềng của ô đầu.

::: exercise exr:nei-ring-of-three {level=1 kind=derivation}
**Đếm trước đã.** Ba ô nằm thành một vòng, nên mỗi ô là láng giềng của hai ô kia.

*(a)* Viết ra cả tám cách và năng lượng của chúng.

*(b)* Tính tổng với $K = 1$. Cả ba cùng màu với tỉ lệ bao nhiêu?

*(c)* Thử tổng của bạn với @eq:nei-ring.

*(d)* Trong một vòng bốn, các ô có thể xen kẽ sẫm và nhạt. Vì sao ở đây không làm thế được?
:::

::: exercise exr:nei-energy-of-a-grid {level=1 kind=computation views=true}
Một lưới 16 ô có các mép nối với nhau.

*(a)* Vẽ bốn cái lưới: một ô sẫm và mọi ô khác nhạt; một khối sẫm 2 nhân 2; các cột sẫm, sẫm, nhạt, nhạt; các cột xen kẽ sẫm, nhạt, sẫm, nhạt.

*(b)* Đánh dấu mỗi chỗ đứt bằng một vạch ngắn rồi đếm. Năng lượng của mỗi lưới là bao nhiêu?

*(c)* Hãy đọc khối 2 nhân 2 như bốn phân tử trên một bề mặt. Bốn phân tử còn có thể nằm theo cách nào khác mà vẫn có cùng số cặp láng giềng? Vẽ một cách có ít cặp hơn.

*(d)* Trong lưới thứ hai của bạn, những ô nào lật được mà không tốn gì?
:::

::: exercise exr:nei-other-dice {level=1 kind=computation}
Trong một cửa hàng đồ chơi, bạn thấy một con xúc xắc tám mặt.

*(a)* Bạn chỉ lật một ô tốn 4 khi gieo được mặt tám. Đó là nhiệt độ nào? Với một cái giá 8, bạn cần bao nhiêu mặt tám liền nhau?

*(b)* Cả 16 ô sẽ cùng màu thường xuyên hơn so với con xúc xắc thường, hay ít hơn?

*(c)* Bạn muốn chơi ở đúng bước chuyển, ở $kT = 2{,}269\,\varepsilon_\mathrm{n}$. Một lần lật tốn 4 phải có xác suất bao nhiêu? Làm sao tạo ra nó bằng hai chữ số từ 00 đến 99?
:::

::: exercise exr:nei-half-full {level=1 kind=computation}
Một vòng bốn chỗ trên một bề mặt có phần thưởng $b = 4$ cho các láng giềng cùng đầy.

*(a)* Ở $x$ nào thì vòng đầy một nửa?

*(b)* Tính năm số hạng của @eq:nei-surface ở giá trị $x$ này, và tỉ lệ các vòng có 0, 1, 2, 3 và 4 chỗ đầy.

*(c)* Làm như thế với $b = 1$. Phần thưởng đã làm gì với phần giữa, và làm gì với hai đầu?

*(d)* Ở 25 °C, lực hút ứng với $b = 4$ lớn bao nhiêu, tính bằng kJ/mol?
:::

::: exercise exr:nei-open-row {level=2 kind=derivation}
Hãy cắt một vòng ra. Bây giờ $N$ ô nằm trong một hàng có hai đầu, và có $N-1$ cặp.

*(a)* Chỉ ra rằng $Q = 2\,(2\cosh K)^{N-1}$. Bắt đầu với màu của ô đầu tiên, rồi ở mỗi cặp hãy quyết định: bằng nhau hay đứt.

*(b)* Tính $Q$ cho bốn ô ở $K = 1$, và thử lại bằng cách xếp các cách theo số chỗ đứt: 0, 1, 2 và 3.

*(c)* Vòng bốn có 121,23. Chênh lệch từ đâu ra?

*(d)* Vì sao hàng mở không cần điều kiện số chỗ đứt phải chẵn?
:::

::: exercise exr:nei-heat-of-the-ring {level=2 kind=computation}
Vòng bốn có các năng lượng $-4$, 0 và $+4$ với 2, 12 và 2 cách.

*(a)* Tính năng lượng trung bình ở $kT = 0{,}9$; 1,0 và 1,1 $\varepsilon_\mathrm{n}$.

*(b)* Tìm nhiệt dung ở $kT = \varepsilon_\mathrm{n}$ từ giá trị đầu và giá trị cuối, tính theo $k$.

*(c)* Khi càng lúc càng nóng, năng lượng trung bình đi đến đâu? Còn nhiệt dung?

*(d)* Nhiệt dung này có một cái bướu, còn một tấm 32 ô mỗi cạnh có một đỉnh. Cả hai có gì chung với cái bướu của @eq:prt-hump, và trong tấm thì có gì mới?
:::

::: exercise exr:nei-chess {level=2 kind=context views=true}
Hãy đảo cái giá lại: bây giờ hai láng giềng *khác nhau* có $-\varepsilon_\mathrm{n}$, và bằng nhau có $+\varepsilon_\mathrm{n}$.

*(a)* Vẽ hai cách tốt nhất cho 16 ô có các mép nối với nhau.

*(b)* Lấy một bàn cờ và lật mọi ô nằm trên một ô trắng của bàn cờ. Chuyện gì xảy ra với mỗi cặp láng giềng? Dùng điều này để chỉ ra rằng cái lưới mới có đúng cùng tổng $Q$ với cái lưới cũ.

*(c)* Vậy một tấm lớn loại này mất trật tự ở nhiệt độ nào? Điểm trung bình của nó có phải là một tham số trật tự không? Nếu không, hãy làm ra một cái tốt hơn.

*(d)* Vẽ một vòng ba với cái giá mới. Năng lượng thấp nhất của nó là bao nhiêu, và bao nhiêu cách có năng lượng ấy?
:::

::: exercise exr:nei-average-other-grids {level=2 kind=computation}
Láng giềng trung bình dùng được cho mọi lưới, chỉ cần bạn biết số láng giềng $z$.

*(a)* Chỉ ra rằng nó đặt bước chuyển ở $kT_\mathrm{c} = z\,\varepsilon_\mathrm{n}$.

*(b)* Tính điều này cho một hàng, một tấm ô vuông và một lưới trong không gian. Trong ba trường hợp, bạn so được trường hợp nào với một kết quả chính xác, và ra sao?

*(c)* Bạn sẽ tìm bước chuyển thật trong không gian ở đâu: gần 0,6 của ước đoán, gần 0,8, hay trên 1? Hãy nêu lí do. Chưa ai biết công thức nào.

*(d)* Giả sử mỗi ô là láng giềng của *mọi* ô khác, mỗi cặp với một cái giá rất nhỏ. Khi ấy láng giềng trung bình sẽ tốt hay tồi?
:::

::: exercise exr:nei-two-kinds {level=2 kind=derivation}
Một bề mặt có hai loại chỗ, số lượng bằng nhau, và các láng giềng không quan trọng. Chỗ loại thứ nhất có thừa số $x$, chỗ loại thứ hai có $9x$, vì ở đó phân tử được giữ chặt hơn.

*(a)* Chỉ ra rằng tỉ lệ các chỗ đầy là
$$ \theta = \frac12\left(\frac{x}{1+x} + \frac{9x}{1+9x}\right). $$

*(b)* Ở $x$ nào thì bề mặt đầy một nửa?

*(c)* Bề mặt đầy 10 % ở $x = 0{,}0238$ và đầy 90 % ở $x = 4{,}66$. Áp suất phải tăng bao nhiêu lần? So với một bề mặt chỉ có một loại chỗ.

*(d)* Một đường cong đo được đi lên trong một khoảng *hẹp hơn* so với đường cong của một loại chỗ. Một hỗn hợp nhiều loại chỗ có giải thích được không? Cái gì giải thích được?
:::

::: exercise exr:nei-boiling-line {level=2 kind=context}
Trên lưới, trung điểm của hai khối lượng riêng luôn bằng một nửa. Với carbon dioxide, nó là 0,5910; 0,5463; 0,5026 và 0,4692 g/cm³ ở 219,95; 250,03; 280,04 và 303,17 K [@nistgas2026].

*(a)* Vì sao trên lưới nó phải bằng một nửa? Hãy nghĩ đến việc lật mọi ô.

*(b)* Trong khoảng thứ nhất, thứ hai và thứ ba, trung điểm của carbon dioxide giảm bao nhiêu cho mỗi kelvin?

*(c)* Đi tiếp bằng một đường thẳng đến đỉnh ở 304,13 K. Bạn dự đoán khối lượng riêng nào ở đó? Dữ liệu có 0,4676.

*(d)* Phân tử thật làm được gì mà các chỗ trên lưới không làm được, để trung điểm phải dịch đi? Hãy nêu một điều trong chất lỏng.
:::

::: exercise exr:nei-helix-forty {level=2 kind=computation}
Một sợi có 40 mắt xích, với thừa số bắt đầu $a = 1/1000$ và bước $s = 1$. Hãy dùng quy tắc một đoạn xoắn.

*(a)* Có thể có bao nhiêu đoạn, tính cả các chỗ nằm của chúng? $q$ là bao nhiêu?

*(b)* Bao nhiêu phần trăm số sợi có một đoạn xoắn? Với $s = 1$, độ dài trung bình của một đoạn là $(n+2)/3$. Bao nhiêu phần trăm mắt xích đang xoắn?

*(c)* Ở $s = 1$, từ độ dài nào trở đi thì hơn một nửa số sợi có một đoạn xoắn?

*(d)* Một nhà hoá học đổi một mắt xích ở giữa sợi, để mắt xích này không bao giờ xoắn được. Điều đó làm gì với một sợi 40 mắt xích, so với hai sợi 20 mắt xích?
:::

::: exercise exr:nei-is-this-a-test {level=2 kind=data}
**Đây có phải là một phép thử không?** Một tác giả viết phương trình cho một chất lưu. Ở gần đỉnh, phương trình có một số hạng với số mũ 0,325 đặt sẵn. Phương trình được khớp với 700 khối lượng riêng đo được, và khớp rất tốt. Rồi tác giả vẽ hiệu của hai khối lượng riêng, tính từ phương trình ấy, lên giấy có luỹ thừa của mười, và đọc được độ dốc 0,325.

*(a)* Hình vẽ ấy có chứng tỏ chất lưu có số mũ 0,325 không?

*(b)* Phương trình khớp tốt với các điểm đo. *Điều này* có phải là một phép thử cho số mũ không? Bạn còn phải thử thêm gì?

*(c)* Bài thực hành của chúng tôi cũng lấy các con số từ một phương trình (@lab:nei-carbon-dioxide-near-the-top). Trong hai kết quả của nó, kết quả nào chắc: "không phải 1/2", hay "0,350"? Hãy nêu lí do.

*(d)* Mô tả một phép thử có thể thất bại đối với số mũ 0,325.
:::

::: exercise exr:nei-one-half {level=3 kind=derivation}
Ở gần bước chuyển của mình, láng giềng trung bình cho một điểm $m$ nhỏ. Hãy tìm xem nhỏ thế nào.

*(a)* Viết $T_\mathrm{c}$ cho bước chuyển của láng giềng trung bình, tức là $4\varepsilon_\mathrm{n} = kT_\mathrm{c}$. Chỉ ra rằng $m = \tanh y$ với $y = m\,T_\mathrm{c}/T$.

*(b)* Với $y$ nhỏ thì $\tanh y \approx y - y^3/3$. Tìm $m^2$.

*(c)* Đặt $T = (1-d)\,T_\mathrm{c}$ với $d$ nhỏ, và chỉ ra rằng $m \approx \sqrt{3d}$.

*(d)* Một chương trình giải phương trình đầy đủ với $d = 0{,}01$ và được 0,1725; với $d = 0{,}1$ thì được 0,525. Công thức của bạn tốt đến đâu?
:::

::: exercise exr:nei-partner {level=3 kind=derivation}
Bước chuyển của tấm phẳng nằm ở đâu? Năm 1941, Hendrik Kramers và Gregory Wannier tìm ra vị trí ấy mà không cần chính cái tổng [@deoliveira2025]. Họ thấy rằng một tấm lạnh và một tấm ấm là một cặp bạn. Hãy lấy một tấm lớn $N$ ô với $2N$ cặp, và quên cái mép của nó đi.

*(a)* *Lạnh.* Bắt đầu với một màu duy nhất, và vẽ một đường quanh mỗi hòn đảo. Nếu mọi đường cộng lại dài $\ell$ thì lưới có $\ell$ chỗ đứt. Chỉ ra rằng $Q = 2\,\mathrm{e}^{2NK}\sum \mathrm{e}^{-2K\ell}$, trong đó tổng lấy trên mọi hình vẽ gồm các đường khép kín.

*(b)* *Ấm.* Với một cặp, viết $u$ cho tích hai điểm của nó. Chỉ ra rằng $\mathrm{e}^{Ku} = \cosh K\,(1 + u\tanh K)$ với $u = 1$ và với $u = -1$.

*(c)* Bây giờ $Q$ là một tổng trên mọi cách, mỗi số hạng là tích của $2N$ dấu ngoặc như thế. Hãy nhân ra. Mỗi số hạng chọn một số cặp, và bạn có thể vẽ mỗi cặp được chọn thành một vạch ngắn. Khi cộng trên mọi điểm, một số hạng bằng không ngay khi có một ô mang số vạch lẻ. Vì sao? Vậy ở đây cũng chỉ còn các đường khép kín, và $Q = 2^N(\cosh K)^{2N}\sum(\tanh K)^{\ell}$.

*(d)* Vẫn những hình vẽ ấy, với $\mathrm{e}^{-2K}$ trong tổng lạnh và $\tanh K$ trong tổng ấm. Một tấm lạnh có $K$ là bạn của một tấm ấm có $K'$ nếu $\mathrm{e}^{-2K} = \tanh K'$. Giả sử chỉ có *một* bước chuyển. Khi ấy nó phải là bạn của chính nó. Hãy giải $\mathrm{e}^{-2K} = \tanh K$.
:::

::: exercise exr:nei-alloy {level=3 kind=context}
Hai kim loại A và B được trộn, mỗi thứ một nửa. Các nguyên tử nằm trên một mạng trong đó mỗi nguyên tử có tám láng giềng: các góc và các tâm của những hình lập phương (@fig:nei-alloy). Một cặp A với B có năng lượng thấp hơn trung bình của một cặp A với A và một cặp B với B.

*(a)* Hai cách tốt nhất để lấp cái mạng là gì?

*(b)* Hãy gọi các góc là "ô trắng" và các tâm là "ô đen". Làm sao bài toán này thành cái lưới của @def:nei-grid-energy? Dùng @exr:nei-chess.

*(c)* Ở một nhiệt độ nào đó, 80 % số nguyên tử A nằm ở các góc. Hãy định nghĩa một tham số trật tự bằng 1 khi trật tự hoàn hảo và bằng 0 khi ngẫu nhiên, rồi tính nó.

*(d)* Láng giềng trung bình đặt bước chuyển ở đâu? Trong những năm 1930, đó là lí thuyết đầu tiên về trật tự trong hợp kim. Nhiệt độ của nó cao quá hay thấp quá?

*(e)* Khi lạnh, chuyện gì xảy ra nếu một cặp A với B *đắt hơn* trung bình của hai cặp kia? Hình nào của chương này cho thấy điều đó?
:::

::: figure fig:nei-alloy {fig=p6-13-problem-alloy width=1}
Dành cho @exr:nei-alloy. Hai kim loại trên một mạng, bên trái có trật tự, bên phải ngẫu nhiên. Mỗi nguyên tử ở tâm một hình lập phương có tám láng giềng ở các góc của nó.
:::

::: exercise exr:nei-island {level=3 kind=estimation}
Hãy ước đoán bước chuyển của tấm phẳng từ bờ của một hòn đảo. Một hòn đảo có bờ dài $L$ bước, và mỗi bước tốn $2\varepsilon_\mathrm{n}$.

*(a)* Hãy đi theo bờ từng bước một. Ở mỗi góc, nó có thể đi thẳng, rẽ trái hoặc rẽ phải. Một cái bờ $L$ bước có nhiều nhất bao nhiêu hình dạng, nếu nó bắt đầu ở một điểm cho trước?

*(b)* Nhân số hình dạng với thừa số. Ở những nhiệt độ nào các bờ dài có trọng số ngày càng nhỏ, và ở những nhiệt độ nào ngày càng lớn?

*(c)* Bạn được $kT_\mathrm{c}$ bằng bao nhiêu? So với 2,269.

*(d)* Làm như thế với một đoạn trong một hàng. Bờ của nó có bao nhiêu "bước", và đầu thứ hai của nó có thể nằm ở bao nhiêu chỗ? Ra nhiệt độ nào?
:::

::: exercise exr:nei-oxygen {level=3 kind=data}
Hemoglobin (haemoglobin) có bốn chỗ cho oxygen. Từ lúc đầy 10 % đến lúc đầy 90 %, áp suất phải tăng 81 lần nếu các chỗ không biết gì về nhau, và trong máu thì tăng khoảng 5,1 lần (@ex:hbn-factor-81).

Đây là số lần ấy với bốn chỗ có phần thưởng $b$ cho các láng giềng cùng đầy:

| Phần thưởng $b$ | 1 | 4 | 5 | 9 | 12 | 13 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| vòng, mỗi chỗ có 2 láng giềng | 81 | 12,4 | 9,9 | 6,2 | 5,2 | 5,0 |
| tất cả chạm nhau, mỗi chỗ có 3 láng giềng | 81 | 6,1 | 5,0 | 3,7 | 3,4 | 3,4 |

*(a)* Trong mỗi mô hình, máu cần phần thưởng nào? Lực hút lớn bao nhiêu, tính bằng kJ/mol, ở 37 °C, nơi $RT = 2{,}579$ kJ/mol?

*(b)* Viết ra năm số hạng của $q$ cho bốn chỗ đều chạm nhau.

*(c)* Cả hai mô hình đều cho được 5,1. Mô hình nào đúng? Con số này có quyết định được không?

*(d)* Các nguyên tử sắt của hai chỗ cách nhau 2,4 nm hoặc hơn (@sec:hbn-halves), còn một phân tử oxygen dài 0,12 nm. Các phân tử oxygen có vẻ hút được nhau không? Ở đây "láng giềng" có thể có nghĩa gì?
:::
