---
title: Những cái que trên một hàng
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/02-rods-on-a-line.md
source_hash: 137d7355
translator: agent:vi-2026-12
reviewed_by: ""
---

Một khay hạt cườm thì chỉ chương trình mới đếm nổi. Vậy hãy lấy chất lỏng nhỏ nhất mà bạn đếm được bằng tay.

## Ba cái que, 35 cách {#sec:rdf-three-rods}

Một hàng có mười chỗ. Trên đó có ba cái que, mỗi que chiếm hai chỗ. Các que giống hệt nhau, và chúng không được đè lên nhau. Chỉ có thế. Có bao nhiêu cách?

Bạn có thể liệt kê, và @fig:rdf-rods-35 làm đúng như thế. Có một lối ngắn hơn. Ba que chiếm sáu chỗ, nên còn bốn chỗ trống. Từ trái sang phải bạn có bảy vật xếp thành hàng: ba que và bốn chỗ trống. Mỗi cách là một lần chọn xem ba vật nào là que. Như vậy có
$$ \binom73 = 35. $$

::: figure fig:rdf-rods-35 {fig=p6-11-rods-all-35 width=1}
Cả 35 cách xếp ba que trên mười chỗ. Dấu bên cạnh một cách nói rằng hai que đầu chạm nhau. Có 15 cách như vậy.
:::

Bây giờ, ở mỗi cách, hãy đo khoảng cách từ đầu trái của que thứ nhất đến đầu trái của que thứ hai. Gọi nó là bước. Bước nhỏ nhất là 2, vì khi ấy hai que chạm nhau.

::: example ex:rdf-rods (Bước nào có nhiều cách nhất?)
Cho hai que đầu chạm nhau. Khi ấy chúng như một vật dài hơn. Bạn có vật này, một que nữa và bốn chỗ trống: sáu vật, trong đó hai vật không phải là chỗ trống. Như vậy là $\binom62 = 15$ cách.

Cho một chỗ trống nằm giữa hai que. Khi ấy chỗ này thuộc về vật dài, và chỉ còn ba chỗ trống. Bây giờ có năm vật, và $\binom52 = 10$ cách.

Cứ thế mà đi tiếp:

| bước | 2 | 3 | 4 | 5 | 6 |
| ----------- | --: | --: | --: | --: | --: |
| số cách | 15 | 10 | 6 | 3 | 1 |

Table: Bước từ que thứ nhất đến que thứ hai. Tổng là 35.

*Nhìn lại.* Chạm nhau là bước hay gặp nhất, với 43 % số cách. Và hãy xem ta đã đặt vào những gì: một độ dài, và quy tắc hai que không được đè lên nhau. Ta không đặt vào lực hút nào.
:::

::: figure fig:rdf-gap-counts {fig=p6-11-gap-counts width=0.9}
Số cách cho mỗi bước. Ba que và bốn chỗ trống.
:::

Làm sao các que lại ở sát nhau được nếu không có gì kéo chúng? Hãy nhìn que thứ ba. Khi hai que đầu chạm nhau, chúng để lại cho nó nhiều chỗ, và nó có 15 cách. Khi hai que đầu ở xa nhau, chúng để lại cho nó một cách. *Cặp ở gần nhau hay gặp là vì nó nhường nhiều cách cho những vật khác.*

@fig:rdf-push nói cùng điều ấy bằng lời của những cú đẩy. Que ở giữa bị que thứ ba va vào từ bên phải. Từ bên trái, từ cái khe nhỏ, không có gì đến. Thế là qua nhiều lần va, nó bị dồn về phía láng giềng. Cả hai câu chuyện đều đúng, và phép đếm cho con số.

::: figure fig:rdf-push {fig=p6-11-push-from-behind width=1}
Ba cái que, và những gì que thứ ba làm được. Khi hai que đầu chạm nhau, nó có nhiều chỗ. Khi chúng ở xa nhau, nó chỉ còn một chỗ.
:::

## Một hàng dài {#sec:rdf-long-line}

Có một chỗ vướng. Hàng của ta có hai đầu. Ngay cả hai que không có que thứ ba cũng có các bước 2, 3, 4 và cứ thế tiếp, với 7, 6, 5 cách và ít dần, chỉ vì một cặp ngắn đặt vừa vào hàng ở nhiều chỗ hơn một cặp dài. Ta muốn một hàng dài đến mức hai đầu không còn đáng kể. Khi ấy ta so được với ngẫu nhiên, như ở Mục 1.

Với một hàng như thế, phép đếm cũng ngắn như vậy. Lấy những que chiếm năm chỗ mỗi que. Trên 100 chỗ có 16 que, và 20 chỗ còn trống. Hãy đi sang phải từ cuối một que. Vật tiếp theo hoặc là một chỗ trống, hoặc là một que, và có 20 chỗ trống cho 16 que. Vậy nó là chỗ trống với khả năng $20/36 = 0{,}56$. Với vật sau nữa cũng thế. *Cứ mỗi khi bước dài thêm một chỗ, nó lại ít gặp đi theo cùng một thừa số, 0,56.* Bạn chứng minh điều này trong @exr:rdf-one-factor.

@fig:rdf-fuller có hàm $g$ cho hàng này và cho hai hàng khác. Con số ở 5 chỗ nói rằng hai que chạm nhau nhiều gấp bao nhiêu lần so với ngẫu nhiên.

::: figure fig:rdf-fuller {fig=p6-11-fuller-line-higher-peak width=1}
Những que năm chỗ trên một hàng dài. Chúng phủ 20, 50 hoặc 80 % của hàng. Tính trọn vẹn từ phép đếm, không dùng số ngẫu nhiên.
:::

| phần của hàng bị phủ | 10 % | 20 % | 50 % | 80 % |
| --------------------------------- | ---: | ---: | ---: | ---: |
| $g$ khi chạm nhau, 5 chỗ | 1,09 | 1,19 | 1,67 | 2,78 |
| $g$ ở 9 chỗ | 1,00 | 0,98 | 0,80 | 0,26 |
| $g$ ở 10 chỗ | 1,00 | 0,99 | 0,95 | 1,38 |

Table: Hàm phân bố cho những que năm chỗ trên một hàng dài.

Khi hàng đầy lên, có ba điều xảy ra.

- Đỉnh thứ nhất cao lên.
- Sau nó có một thung lũng. Chỗ nào đã có láng giềng nằm thì không que nào khác bắt đầu ở đó được.
- Một đỉnh thứ hai xuất hiện ở 10 chỗ. Đó là láng giềng của láng giềng.

Và hãy nhìn đầu kia của bảng. Với 10 % thì hàm gần như bằng một ở mọi nơi (@fig:rdf-thin-line). Trong một chất khí loãng, các vật khác ở xa đến mức chúng không xô đẩy. *Cái đỉnh là do đám đông, và đám đông không cần lực hút nào để làm ra nó.*

::: figure fig:rdf-thin-line {fig=p6-11-thin-line-is-flat width=0.9}
Cái hàng thưa. Những que năm chỗ phủ 10 % của hàng. Không que nào đến gần hơn 5 chỗ, và từ đó trở đi thì ngẫu nhiên quyết định.
:::

Vậy đây là câu trả lời cho câu hỏi đặt trước Mục 1. Với những quả cầu cứng không hút nhau, chỗ hay gặp nhất của quả thứ hai, tính trên những phần chỗ bằng nhau, là ngay sát quả thứ nhất.

::: check chk:rdf-rods
1. @fig:rdf-check-more-rods có ba đường cong cho những que năm chỗ. Hãy xếp chúng theo số que.
2. Bốn que hai chỗ nằm trên mười chỗ. Hãy đếm số cách như ta đã làm, và số cách mà hai que đầu chạm nhau.
3. Cả ba que có thêm một lực hút nhỏ với nhau. Tỉ lệ các cách có một cặp chạm nhau tăng hay giảm? Không có lực hút thì nó có bằng không không?
:::

::: figure fig:rdf-check-more-rods {fig=p6-11-check-more-rods width=1}
Cho câu hỏi thứ nhất. Cùng một loại que, với ba số que khác nhau.
:::
