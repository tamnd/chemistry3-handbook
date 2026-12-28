---
title: Ở lại hay thay đổi
source: content/P9-photochemistry/09-bonds-that-turn/05-stay-or-change.md
source_hash: 61452d63
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở chỗ chạm, phân tử có hai lối đi tiếp. *Điều gì quyết định nó đi lối nào?* Năm 1932, bốn người tìm ra câu trả lời cho trường hợp đơn giản nhất, mỗi người một mình: Landau, Zener, Stueckelberg và Majorana [@wikipedialandauzenerformula2026]. **Công thức Landau-Zener** (*Landau-Zener formula*) của họ có một hướng và hai đường thẳng, vậy mà nó vẫn cho bạn biết điều gì là đáng kể.

## Hai đường đáng lẽ cắt nhau {#sec:ret-two-lines}

Hãy nghĩ đến hai *tính cách* mà các electron có thể có. Ở tính cách thứ nhất, cặp thứ hai giữ như trong phân tử cong. Ở tính cách thứ hai, nó giữ theo cách kia, như trong phân tử thẳng. Dọc theo một hướng của hình dạng, năng lượng của tính cách thứ nhất đi lên và năng lượng của tính cách thứ hai đi xuống. Vẽ thành đường thẳng, chúng cắt nhau.

Nhưng hai tính cách có thể pha trộn, một chút. Độ mạnh của sự pha trộn này là một năng lượng, $H_{12}$, và chúng ta gọi nó là *sự ghép* (*coupling*). Ở chỗ hai đường thẳng cắt nhau, sự pha trộn đẩy hai đường cong ra xa nhau một khoảng $2H_{12}$.

::: figure fig:ret-crossing {fig=p9-09-crossing-in-one-dimension width=1}
Hai đường thẳng có hiệu độ dốc 200 kJ/mol cho mỗi ångström, và một sự ghép 2 kJ/mol. Nét đứt: hai tính cách. Nét liền: hai đường cong có được khi chúng pha trộn, với một khe hở 4 kJ/mol. Một phân tử đi đến dọc theo một đường cong có thể ở lại trên đường ấy và thay đổi tính cách, hoặc nó có thể giữ tính cách và đổi sang đường cong kia. Một mô hình.
:::

Hãy cẩn thận với các từ này, vì chúng là một cái bẫy. Hãy nhìn một phân tử đi đến từ bên trái trên đường cong *dưới*, chậm rãi. Nó ở lại trên đường cong của mình, đi qua cái đỉnh tròn và xuống ở phía bên kia. Các electron của nó đã có thời gian để sắp xếp lại, nên nó *thay đổi tính cách*. Bây giờ hãy để nó đến nhanh. Các electron không có thời gian. Phân tử đi thẳng tiếp, dọc theo đường nét đứt, và *giữ tính cách của mình*. Muốn thế, nó phải nhảy qua khe hở sang đường cong kia.

Vậy "ở lại" và "thay đổi" tuỳ vào điều bạn nhìn. Chúng ta hỏi về tính cách.

Còn chất màu của mắt? Nó đến từ bên trái trên đường cong *trên*, vì một photon đã đặt nó ở đó. Các từ ấy vẫn đúng. Nếu nó giữ tính cách, nó đổi đường cong và đi xuống ở phía xa, đến dạng thẳng. Nếu nó ở lại trên đường cong của mình, nó vẫn bị kích thích.

::: law law:ret-landau-zener (Cơ hội giữ tính cách) {concept=landau-zener-formula lean="none: một công thức vật lí cho một mô hình có hai trạng thái và một đường thẳng, được nêu ra chứ không được suy ra"}
Hai trạng thái có năng lượng thay đổi theo đường thẳng, với các độ dốc $s_1$ và $s_2$. Chúng được ghép bằng một năng lượng không đổi $H_{12}$. Một phân tử chạy một lần qua chỗ mà đáng lẽ chúng cắt nhau, với tốc độ không đổi $v$. Cơ hội để nó giữ tính cách của mình là
$$ P_\mathrm{LZ} = \exp\left(-\frac{2\pi H_{12}^2}{\hbar\,v\,|s_1 - s_2|}\right). $$ {#eq:ret-landau-zener}
:::

Mọi năng lượng đều tính cho *một* phân tử, bằng jun, và các độ dốc tính bằng niutơn. Nếu bạn có kilôjun cho mỗi mol, trước hết hãy chia cho hằng số Avogadro. Với các độ dốc cũng làm như vậy.

Chúng tôi nêu công thức và không suy ra nó. Nhưng bạn có thể thấy nó phải trông như thế.

*Sự ghép bằng 0.* Khi đó số mũ bằng 0, và $P_\mathrm{LZ} = 1$. Những tính cách không biết gì về nhau thì đi xuyên qua nhau.

*Tốc độ bằng 0.* Khi đó số mũ lớn lên không có tận cùng, và $P_\mathrm{LZ} = 0$. Với thời gian vô tận, các electron luôn ổn định xong, và đây là quy tắc cũ của @sec:ret-old-rule.

*Các đường dốc đứng.* Hiệu độ dốc lớn nghĩa là hai đường chỉ gần nhau trên một đoạn ngắn. Điều đó có tác dụng như tốc độ.

*Cái gì đứng trên tử số?* Thời gian phân tử ở trong khe hở là khoảng $2H_{12}/(v\,|s_1 - s_2|)$. Thời gian các electron cần là khoảng $\hbar/H_{12}$. Hãy chia cái này cho cái kia, và ngoài một con số ra thì bạn có số mũ. *Công thức so sánh hai thời gian.*

## Thay số vào {#sec:ret-numbers}

::: example ex:ret-crossing (Năm độ mạnh của sự ghép)
*Câu hỏi.* Các độ dốc khác nhau 200 kJ/mol cho mỗi ångström. Các nguyên tử chuyển động với 1000 m/s. Cơ hội giữ tính cách lớn đến đâu với sự ghép 0,5; 1; 2; 5 và 10 kJ/mol?

*Cách làm.* Trước hết đổi tất cả cho một phân tử và sang đơn vị SI, rồi dùng công thức.

*Tính.* Các độ dốc: $200\,000\ \mathrm{J/mol} / 6{,}022 \times 10^{23}\ \mathrm{mol^{-1}} / 10^{-10}\ \mathrm{m} = 3{,}32 \times 10^{-9}$ N.

Một sự ghép 1 kJ/mol là $1{,}661 \times 10^{-21}$ J. Số mũ là
$$ \frac{2\pi \times (\qty{1.661}{} \times 10^{-21})^2}{\qty{1.055}{} \times 10^{-34} \times 1000 \times \qty{3.32}{} \times 10^{-9}} = \qty{0.0495}{} , $$
và $P_\mathrm{LZ} = \mathrm{e}^{-0{,}0495} = 0{,}95$.

Sự ghép đứng trong một bình phương. Với 2 kJ/mol số mũ lớn gấp bốn lần, với 5 thì gấp 25 lần, và cứ thế:

| Sự ghép $H_{12}$, kJ/mol | 0,5 | 1 | 2 | 5 | 10 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Số mũ | 0,012 | 0,049 | 0,198 | 1,24 | 4,95 |
| Cơ hội giữ tính cách | 0,99 | 0,95 | 0,82 | 0,29 | 0,01 |

: Một lần đi qua chỗ cắt nhau, tính từ @eq:ret-landau-zener.

*Kiểm tra.* 1000 m/s là 1 Å trong 100 fs. Điều đó hợp với một lần xoay mất 200 fs.

*Điều này có nghĩa là gì.* Từ 1 đến 10 kJ/mol, câu trả lời đi từ "hầu như luôn luôn" đến "hầu như không bao giờ". Mà 10 kJ/mol là bốn lần $RT$ ở nhiệt độ phòng, một năng lượng nhỏ trong hoá học.
:::

::: figure fig:ret-chance {fig=p9-09-chance-against-coupling width=1}
Cơ hội giữ tính cách theo sự ghép, với các con số của @ex:ret-crossing. Các chấm: năm giá trị trong bảng. Cơ hội là một nửa ở 3,7 kJ/mol. Một mô hình.
:::

::: figure fig:ret-faster {fig=p9-09-faster-is-straighter width=1}
Cùng chỗ cắt nhau ấy với sự ghép 5 kJ/mol, ở 500, 1000, 2000 và 4000 m/s. Phân tử càng nhanh thì phần dòng chảy đi thẳng càng nhiều. Trong một trăm phân tử, các bề rộng cho thấy 8, 29, 54 và 73. Một mô hình.
:::

## Công thức nói gì về mắt {#sec:ret-formula-eye}

Sẽ thật hay nếu đặt được con số 0,65 của mắt vào công thức và đọc ra sự ghép. Đừng làm thế! Công thức chỉ biết một hướng và một lần đi qua. Một chỗ chạm cần hai hướng, các nguyên tử hydrogen của chất màu nhô ra khỏi mặt phẳng, và nó có thể đi qua lần thứ hai. Một bài tổng quan về lí thuyết nói rằng hình ảnh với hai trạng thái và một góc là quá nhỏ. Nó đòi ít nhất hai toạ độ và ba trạng thái cho một lần xoay như thế [@levine2007].

Cái còn lại là chiều của câu trả lời. Tốc độ giúp phân tử đi thẳng tiếp. Nhóm ở Berkeley thấy rằng hiệu suất của chất màu giảm một chút với ánh sáng trên 500 nm. Một photon có ít năng lượng hơn thì khởi đầu lần xoay với tốc độ nhỏ hơn, và các tác giả đã so sánh các con số của mình với một công thức thuộc loại này. Từ 500 xuống đến 450 nm, hiệu suất giữ nguyên. Ở đó, theo họ, phần nhiều hơn của năng lượng dư đi vào những dao động không làm liên kết xoay [@kim2003]. Hiệu ứng này nhỏ, 5 phần trong một trăm. Đó là điều mà một công thức thuộc loại này đòi hỏi, và đó không phải là bằng chứng rằng mô hình đơn giản đúng.

Còn chất họ hàng có chỗ cong ở 9-10, với hiệu suất 0,26? Nó cần nhiều thời gian hơn để xoay, theo một phép tính. Ở trạng thái kích thích, trên đường đi của nó có một ngọn đồi nhỏ. Các phân tử bị giữ lại trước ngọn đồi, và nhiều phân tử rơi xuống đường cong dưới trước khi xoay được xa. Những phân tử này trở về hình dạng cũ. Các tác giả đã xem cả tốc độ trong cái phễu, và họ không nghĩ đó là lí do chính [@chung2010]. Vậy ở đây công thức với tốc độ duy nhất của nó sẽ dẫn chúng ta đi lạc. *Photon cho năng lượng. Hình dạng của các mặt quyết định năng lượng ấy trở thành gì.*

::: check chk:ret-more-coupling (Sự ghép mạnh hơn)
@fig:ret-check-coupling cho thấy hai chỗ cắt nhau, *A* và *B*, với các đường thẳng như nhau và tốc độ như nhau.

1. Chỗ nào có sự ghép lớn hơn?
2. Ở chỗ nào có nhiều phân tử giữ tính cách của mình hơn?
3. Ở chỗ nào có nhiều phân tử ở lại trên đường cong của mình hơn?
4. Sự ghép của *A* tăng gấp đôi. Điều gì xảy ra với số mũ?
5. Ở *B*, bạn muốn có cùng cơ hội như ở *A*. Bạn phải làm gì với tốc độ?
:::

::: figure fig:ret-check-coupling {fig=p9-09-check-more-coupling width=1}
Cho @chk:ret-more-coupling. Hai chỗ cắt nhau với sự ghép khác nhau, một mô hình.
:::
