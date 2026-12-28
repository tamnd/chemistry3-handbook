---
title: Bốn cách lớn lên
source: content/M1-polymer-chemistry/09-two-monomers-at-once/01-four-ways-to-grow.md
source_hash: ed670b82
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch đang lớn lên chỉ có một chỗ mà ở đó có chuyện xảy ra: đầu của nó. Trong Chương 7, đầu mạch không có gì để chọn. Chỉ có một monomer, và câu hỏi duy nhất là *khi nào*. Bây giờ có hai monomer, và ở mỗi bước có câu hỏi *cái nào*.

## Ai đứng ở đầu mạch? {#sec:cop-who-stands}

::: figure fig:cop-four-steps {fig=m1-09-four-growth-steps width=1}
Hai loại đầu và hai monomer làm nên bốn bước lớn lên. Vòng tròn có dấu chấm là electron không có bạn ghép đôi. Sau mỗi bước, nó nằm ở đơn vị mới.
:::

Hãy nghĩ đến một phòng khiêu vũ. Người vào sau cùng đứng ở cửa và nói ai được vào tiếp. Người kế tiếp vừa vào thì đến lượt *người ấy* đứng ở cửa. Ai đã ở đó trước thì không còn gì để nói nữa.

Với mạch cũng vậy. Nếu đơn vị cuối cùng là A, ta gọi nó là một đầu A, và nếu là B thì là một đầu B. Một đầu A có thể nhận một A hoặc một B. Một đầu B có thể nhận một B hoặc một A. Đó là bốn bước, và mỗi bước có hằng số tốc độ riêng (@fig:cop-four-steps):

$$ \begin{aligned} \text{đầu A} + \text{A} &\rightarrow \text{đầu A} & & k_{11} \\ \text{đầu A} + \text{B} &\rightarrow \text{đầu B} & & k_{12} \\ \text{đầu B} + \text{B} &\rightarrow \text{đầu B} & & k_{22} \\ \text{đầu B} + \text{A} &\rightarrow \text{đầu A} & & k_{21} \end{aligned} $$

Chữ số thứ nhất cho biết ai đứng ở đầu, chữ số thứ hai cho biết ai đi vào. A là monomer 1 và B là monomer 2. Các tên ấy chỉ là nhãn, nhưng đừng đổi chúng ở giữa một phép tính.

Ta đã đặt ra một giả thiết đơn giản: chỉ đơn vị *cuối cùng* là đáng kể. Cái gì đứng sau nó thì không quan trọng. Ai cũng bắt đầu bằng bức tranh này, và với nhiều cặp thì nó đủ tốt. Ở @sec:cop-one-unit-back bạn sẽ gặp một cặp mà nó không đủ.

::: definition def:cop-copolymer (Copolymer) {lean="none: tên gọi của một loại vật liệu"}
Một **copolymer** là một polymer mà mạch được dựng từ nhiều hơn một loại monomer. Cả hai loại đơn vị nằm trong cùng một mạch.
:::

Tên của một chất dẻo như thế có chữ "co" nhỏ ở trong, như poly(styrene-*co*-methyl methacrylate). Chữ "co" nói rằng cả hai đều có trong mạch. Nó không nói gì về thứ tự [@wikipediacopolymer2026]. Mỗi loại bao nhiêu, và theo thứ tự nào? Đó là hai câu hỏi của chương này.

## Hai con số thay cho bốn {#sec:cop-two-numbers}

Bốn hằng số là nhiều. Nhưng với câu hỏi *cái nào đến tiếp theo*, ta không cần biết một đầu nhanh đến đâu. Ta chỉ cần biết nó chia phần ưu ái của mình ra sao. Một đầu A chậm với cả hai và một đầu A nhanh với cả hai dựng nên cùng một mạch, nếu chúng chọn theo cùng một cách.

::: definition def:cop-reactivity-ratio (Tỉ số hoạt tính) {lean="none: tên gọi của thương hai hằng số đo được"}
**Tỉ số hoạt tính** của một đầu cho biết nó nhận monomer của chính nó nhanh gấp mấy lần monomer kia, khi hai loại có lượng bằng nhau:
$$ r_1 = \frac{k_{11}}{k_{12}} , \qquad r_2 = \frac{k_{22}}{k_{21}} . $$
:::

Loại của mình ở trên, loại kia ở dưới. Cả hai tỉ số đều như thế. Vậy $r_1 = 4$ nghĩa là: khi lượng bằng nhau, đầu A nhận bốn A cho mỗi B. Và $r_2 = 1/4$ nghĩa là: khi lượng bằng nhau, đầu B nhận một B cho mỗi bốn A.

Hai số này là tỉ số của cặp mô hình của chúng ta. Hãy đọc chúng một lần nữa. Cả hai câu đều kết thúc bằng bốn A cho một B. Vì vậy mà những mạch đầu tiên ở trang mở đầu có bốn A cho một B. Câu đố về những mạch *đầu tiên* đã giải xong, trước khi ta viết một phương trình nào.

::: figure fig:cop-what-a-ratio-means {fig=m1-09-what-a-ratio-means width=1}
Một đầu A làm gì khi lượng bằng nhau, với bốn giá trị của tỉ số. Các phần là $r_1/(r_1 + 1)$.
:::

Có ba giá trị đáng giữ trong đầu (@fig:cop-what-a-ratio-means).

- $r_1 = 0$. Đầu A *không bao giờ* nhận thêm một A. Nó chỉ nhận được B.
- $r_1 = 1$. Đầu A không phân biệt hai loại. Cái gì đến thì nó nhận.
- $r_1 = 10$. Đầu A nhận loại của mình trong 91 trên 100 lần. Nó hiếm khi cho một B vào.

Phần lớn các tỉ số có thật nằm giữa 0 và 1. Khi ấy đầu mạch sẵn sàng với loại kia hơn một chút so với loại của chính nó.

## Quay vòng quay {#sec:cop-turn-the-wheel}

Các lượng cũng góp phần. Nếu trong bình hầu như không có A thì ngay cả một đầu có $r_1 = 4$ cũng phần lớn nhận B, vì nó chẳng gặp được mấy thứ khác. Một đầu nhận một loại thường xuyên đến đâu là *hằng số nhân với lượng*. Gọi $f_1$ là phần của monomer 1 trong hỗn hợp, và $f_2 = 1 - f_1$ là phần của monomer 2. Khi đó với một đầu A

$$ \text{khả năng nhận A} = \frac{r_1 f_1}{r_1 f_1 + f_2} , $$ {#eq:cop-chance-a}

và với một đầu B

$$ \text{khả năng nhận A} = \frac{f_1}{f_1 + r_2 f_2} . $$ {#eq:cop-chance-b}

Bạn có thể hình dung mỗi biểu thức như một vòng quay may mắn có hai phần. Mạch có hai vòng quay, và đầu mạch cho biết phải quay vòng nào.

::: figure fig:cop-which-goes-next {fig=m1-09-which-goes-next width=1 interactive=which-goes-next}
Một cặp có $r_1 = r_2 = 0{,}1$ với lượng bằng nhau. Nếu đầu là A thì B đến trong 91 trên 100 lần. Nếu đầu là B thì A đến như thế. Trong hình chuyển động, bạn thêm từng đơn vị một, cho ba cặp mô hình.
:::

Hãy chơi với @fig:cop-which-goes-next một lát, hoặc làm trên giấy với một con xúc xắc. Với cặp 0,1 và 0,1, hai vòng quay khác nhau rất xa, và gần như sau mỗi bước ta lại dùng vòng kia. Với cặp mô hình 4 và 1/4, hai vòng quay *giống hệt nhau*: 80 trên 100 cho A, dù ai đứng ở đầu. Đó là một trường hợp đặc biệt, và về sau ta sẽ thấy nó đặc biệt ở chỗ nào.

::: check chk:cop-which-end
::: figure fig:cop-check-which-end {fig=m1-09-check-which-end width=1}
Đầu của một mạch, và những gì trôi nổi quanh nó.
:::

Trong @fig:cop-check-which-end, đầu mạch là A với $r_1 = 3$. Quanh nó có hai A và sáu B.

1. Loại nào có khả năng đến tiếp theo hơn?
2. Khả năng ấy là bao nhiêu?
3. Bây giờ một B đã vào. Bạn còn nói được khả năng A đến tiếp theo là bao nhiêu không?
:::

Một mạch chọn như thế hết lần này đến lần khác, một nghìn lần trong một giây. Với một bước, bạn chỉ có thể nêu ra một khả năng. Với một nghìn bước, ngẫu nhiên biến thành một con số tin được. Con số ấy đến ngay sau đây.
