---
title: Một sản phẩm tự tiếp sức cho mình
source: content/P4-chemical-kinetics/14-back-and-forth/02-a-product-that-helps-itself.md
source_hash: f4cb33a1
translator: agent:vi-2026-12
reviewed_by: ""
---

Dao động cần một thứ tăng nhanh. Tốc độ ấy từ đâu ra? Phần lớn các phản ứng mà bạn biết đều nhanh nhất lúc đầu, khi còn nhiều chất để phản ứng, rồi yếu dần. Trong mục này bạn gặp một phản ứng bắt đầu chậm rồi càng lúc càng nhanh, cho đến khi hết nhiên liệu.

## Một làm ra hai {#sec:osc-one-makes-two}

::: definition def:osc-autocatalysis (Tự xúc tác) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong hiện tượng **tự xúc tác**, một sản phẩm của phản ứng làm cho chính phản ứng ấy nhanh hơn. Trường hợp đơn giản nhất chỉ có một giai đoạn:
$$ \ce{A + B -> 2B}, \qquad r = k\,a\,b. $$ {#eq:osc-one-makes-two}
:::

Ở đây $a$ và $b$ là nồng độ của A và B, còn $r$ là tốc độ. Chất xúc tác làm phản ứng nhanh hơn mà không bị dùng hết (@def:cat-catalyst). B cũng làm như thế. Nhưng B còn là thứ do phản ứng tạo ra, nên sau mỗi lần phản ứng lại có thêm chất xúc tác.

::: figure fig:osc-one-makes-two {fig=p4-14-one-makes-two width=0.8}
Một B đi vào và hai B đi ra. Cả hai lại có thể đi vào.
:::

Bạn đã thấy điều này dưới một lớp áo khác. Trong một dây chuyền phân nhánh, một hạt mang làm ra hai (@def:whl-branching). Ở đó các hạt mang là những nguyên tử chỉ sống trong một phần rất nhỏ của giây, và cuối cùng còn lại khí và nhiệt. Ở đây B là một chất ở lại. Phép tính lúc đầu giống nhau, còn đoạn cuối thì khác: sự tăng dừng lại khi hết A.

Các trường hợp có thật hiếm khi chỉ có một giai đoạn. Dạng thường gặp là một vòng gồm hai hay ba giai đoạn, và chỉ khi cộng chúng lại mới đọc ra "B làm ra B". Định nghĩa chỉ hỏi về hiệu quả.

## Một đường cong như chữ S kéo dài {#sec:osc-s-curve}

Lúc đầu trong bình có $a_0$ chất A và một chút $b_0$ chất B. Mỗi lần phản ứng, một A mất đi và một B sinh ra, nên tổng $a + b = a_0 + b_0$ giữ nguyên. Ta gọi tổng ấy là $c_0$. Đường cong của B trông ra sao?

Lúc đầu có nhiều nhiên liệu mà ít chất tiếp sức. Tốc độ nhỏ, vì $b$ nhỏ. Khi B tăng, tốc độ tăng. Về sau có nhiều chất tiếp sức mà ít nhiên liệu, và tốc độ lại giảm. Chậm, dốc, rồi chậm: một chữ S kéo dài.

::: derivation der:osc-s-curve (Công thức của chữ S) {lean="none: một tích phân, với phép tách thành các phân thức đơn giản"}
Đưa $a = c_0 - b$ vào @eq:osc-one-makes-two:
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = k\,b\,(c_0 - b). $$
Chuyển mọi $b$ về một bên và tách phân số:
$$ \frac{1}{b\,(c_0-b)} = \frac{1}{c_0}\left(\frac1b + \frac1{c_0-b}\right). $$
Tích phân của mỗi phần là một logarit, nên
$$ \ln\frac{b}{c_0-b} - \ln\frac{b_0}{a_0} = k\,c_0\,t. $$
Vế trái có $b/a$, lượng chất tiếp sức ứng với mỗi đơn vị nhiên liệu. Tỉ số này tăng theo hàm mũ, không cong đi chỗ nào:
$$ \frac{b}{a} = \frac{b_0}{a_0}\,\mathrm{e}^{k c_0 t}. $$ {#eq:osc-s-curve}
:::

Điều này đáng nhìn lại lần nữa. Đường cong chữ S là một hàm mũ cải trang. Hãy vẽ $\ln(b/a)$ theo thời gian, và bạn có một đường thẳng với độ dốc $k c_0$. Đó là đồ thị nên vẽ khi bạn ngờ rằng một sản phẩm tự tiếp sức cho mình.

::: figure fig:osc-s-curve {fig=p4-14-s-curve width=1}
Phần A đã phản ứng, khi lúc đầu lượng B bằng một phần nghìn. Để so sánh có một phản ứng phân huỷ bậc một, dốc nhất ngay từ đầu. Thời gian tính bằng đơn vị $1/(k a_0)$.
:::

## Thời điểm dốc nhất {#sec:osc-steepest}

Khi nào tốc độ lớn nhất? Tốc độ là $k$ nhân $a$ nhân $b$, mà tổng của $a$ và $b$ thì cố định. Tích của hai số có tổng cố định lớn nhất khi hai số bằng nhau: 5 nhân 5 lớn hơn 4 nhân 6 và lớn hơn 1 nhân 9.

::: law law:osc-steepest (Thời điểm dốc nhất) {lean="none: có một suy luận ba dòng ở bên cạnh"}
Giai đoạn $\ce{A + B -> 2B}$ nhanh nhất khi lượng A bằng lượng B. Khi đó tốc độ là $k c_0^2/4$. Điều này xảy ra ở thời điểm
$$ t_\mathrm{s} = \frac{\ln(a_0/b_0)}{k\,(a_0+b_0)}. $$ {#eq:osc-steepest}
:::

Thời điểm ấy đến từ @eq:osc-s-curve. Ở chỗ dốc nhất $b/a = 1$, nên $\mathrm{e}^{kc_0t} = a_0/b_0$. Lấy logarit là có ngay.

::: figure fig:osc-steepest {fig=p4-14-steepest-moment width=0.8}
Tốc độ theo phần đã phản ứng. Đường cong là một ngọn đồi có đỉnh ở chính giữa. Đường gạch là một phản ứng bậc một có cùng tốc độ lớn nhất: nó chỉ có thể đi xuống.
:::

::: example ex:osc-s-curve (Bao lâu nữa thì có chuyện xảy ra?)
Lúc đầu, lượng B trong bình bằng một phần nghìn lượng A. Khi nào tốc độ lớn nhất, và đoạn dốc kéo dài bao lâu?

*Đơn vị.* Ta lấy $1/(k a_0)$ làm đơn vị thời gian, nên $k a_0 = 1$ và $b_0/a_0 = 0{,}001$.

*Thời điểm dốc nhất.* @eq:osc-steepest cho $\ln(1000)/1{,}001 = 6{,}908/1{,}001 = 6{,}90$.

*Đoạn dốc.* Giả sử nó kéo dài từ lúc 10 phần trăm A đã phản ứng đến lúc 90 phần trăm đã phản ứng. Ở 10 phần trăm, $b/a$ = 0,101/0,900 = 0,112, và ở 90 phần trăm nó là 0,901/0,100 = 9,01. Hai số này hơn kém nhau 80 lần, và logarit của 80 là 4,39. Vậy đoạn dốc kéo dài 4,39/1,001 = 4,38 đơn vị.

*Cách thứ hai.* Hãy đếm số lần nhân lúc đầu. Khi A còn dồi dào, B tăng e lần trong mỗi đơn vị thời gian. Muốn đi từ 0,001 đến khoảng 1/2 thì phải tăng 500 lần, và $\ln 500 = 6{,}2$. Nhiên liệu không dồi dào đến cuối, nên phải lâu hơn một chút. Điều đó hợp với 6,9.
:::

Bạn sẽ phải làm gì để nó bắt đầu sớm hơn? Hãy thử trong @fig:osc-seed trước khi đọc tiếp.

::: figure fig:osc-seed {fig=p4-14-seed-the-start width=1 interactive=seed-the-start}
Hãy chọn lượng B có lúc đầu. Đoạn dốc giữ nguyên hình dạng mà chỉ dời đi: cứ bớt B mười lần thì phải chờ thêm 2,3 đơn vị.
:::

::: pitfall pit:osc-nothing-happens (Không có gì xảy ra, vậy là không có gì ở đó)
Một đường cong chữ S bắt đầu từ một chút chất trông như đã chết suốt một thời gian dài. Trong @fig:osc-s-curve, ở thời điểm 4 mới có 5 phần trăm phản ứng, còn ở thời điểm 7 thì đã quá nửa. Ai chỉ nhìn một lần, nói "không phản ứng" rồi cho thêm nhiên liệu, thì đã làm một việc dại dột. Trong phòng thí nghiệm, một hỗn hợp có thời gian chờ ẩn là mối nguy hiểm mà người ta biết rõ, và Chương 15 có một hỗn hợp như thế nhưng vô hại.
:::

## Còn gì khác tự tiếp sức {#sec:osc-what-helps-itself}

::: figure fig:osc-fire {fig=p4-14-fire-gossip-and-clock width=1}
Ba thứ tự làm ra thêm chính mình, và một thứ thì không. Các chấm là ba thời điểm nối tiếp nhau.
:::

Một đám cháy, một tin đồn và một tế bào nấm men có chung quy tắc "càng nhiều thì càng tăng nhanh". Chúng cũng kết thúc vì cùng một lí do. Củi đã cháy hết, ai cũng đã biết tin đồn, đường đã bị ăn hết. Cây nến thì không phải loại ấy. Nó cháy đều đều, vì sợi bấc phát sáp ra từng chút một.

Một đường cong chữ S có chứng minh rằng sản phẩm tự tiếp sức cho mình không? Không. Một chuỗi gồm hai giai đoạn bình thường, $\ce{A -> I -> P}$, cũng khởi đầu chậm, vì P phải chờ I. Những chuỗi như thế là đề tài của Chương 4. Làm sao phân biệt được hai loại? Hãy làm thí nghiệm đặt ra đúng câu hỏi ấy: cho sẵn một ít sản phẩm vào lúc đầu. Nếu sản phẩm có tiếp sức, đoạn dốc đến sớm hơn nhiều. Nếu không, chẳng có gì thay đổi ngoài giá trị ban đầu.

::: check chk:a-product-that-helps-itself
1. @fig:osc-check-s-curve có hai bình, mỗi bình một lần không có và một lần có sẵn một nhúm sản phẩm lúc đầu. Ở bình nào sản phẩm tự tiếp sức cho mình?
2. Một bình có $b_0/a_0$ = 0,01, và thời điểm dốc nhất của nó là 4,6 đơn vị. Bạn muốn nó ở 9,2. Lúc đầu được có bao nhiêu B?
3. Một phản ứng loại này bắt đầu mà không có B, dù chỉ một phân tử. Công thức nói gì, và theo bạn điều gì xảy ra trong một bình thật?
:::

::: figure fig:osc-check-s-curve {fig=p4-14-check-s-curve width=1}
Cho câu 1. Lượng sản phẩm theo thời gian trong hai bình. Ở mỗi bình có một lần chạy với một nhúm sản phẩm lúc đầu. Các đường cong là đặt ra.
:::
