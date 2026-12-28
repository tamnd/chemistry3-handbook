---
title: Những toạ độ tốt
source: content/Q2-computational-chemistry/04-finding-the-minimum/04-good-coordinates.md
source_hash: "e886dba6"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn chỉ cho một người bạn cách gấp máy bay giấy. Bạn nói "gấp cánh trái xuống theo đường này". Bạn không nói "dời cái chóp sang trái 3 cm, xuống 2 cm và ra trước 1 cm, giờ đến điểm tiếp theo". Cả hai cách đều tả cùng một nếp gấp. Mục này nói về chính sự lựa chọn ấy cho các phân tử, và nó quyết định một chuyến đi cần bao nhiêu bước.

## Cứng và mềm {#sec:min-stiff-soft}

Trong @ex:min-step-too-long, rắc rối là một thung lũng dốc theo chiều ngang gấp mười lần chiều dọc. Trong một phân tử thì thế nào? Hãy lấy ethanol ở hình dạng tốt nhất và chỉ dời nguyên tử hydrogen của nhóm $\ce{O-H}$, lần nào cũng đi cùng một quãng đường. Bạn có thể kéo nó ra xa nguyên tử oxygen, uốn nó sang bên, hoặc xoay nó quanh liên kết $\ce{C-O}$.

::: figure fig:min-stiff-soft {fig=q2-04-stiff-and-soft width=1}
Năng lượng của ethanol khi một nguyên tử hydrogen dời đi tối đa 20 pm theo ba cách: kéo giãn, uốn và xoắn. HF/STO-3G, chúng tôi tự tính.
:::

Hãy nhìn quãng đường 12 pm. Kéo giãn tốn 35 kJ/mol khi đi ra và 55 kJ/mol khi đi vào. Uốn tốn khoảng 6 kJ/mol. Xoắn tốn 0,3 kJ/mol, và bạn khó mà nhìn thấy nó trong @fig:min-stiff-soft. Với những quãng nhỏ, kéo giãn cứng gấp 7 lần uốn, và uốn cứng gấp 19 lần xoắn. Giữa kéo giãn và xoắn, thừa số là hơn 130.

Vậy một phân tử là một thung lũng hẹp có vách dựng đứng. Kéo giãn định ra bước lớn nhất, còn xoắn thì cần rất nhiều bước cỡ ấy. Một người đi bộ chỉ có một thừa số cho mọi hướng thì bó tay ở đây. Nhưng nếu cô biết hướng nào là kéo giãn và hướng nào là xoắn, cô có thể bước ngắn theo hướng này và bước dài theo hướng kia.

## Những cái tên cho một hình dạng {#sec:min-names}

Trong $x$, $y$ và $z$, cô không thể biết điều đó. Một cú xoắn của nhóm methyl dời ba nguyên tử theo những cung tròn. Viết bằng $x$, $y$ và $z$, nó là danh sách chín thay đổi, và nếu cú xoắn lớn thì các nguyên tử phải đi vòng qua một góc mà không bước thẳng nào theo được.

::: figure fig:min-twist-plain {fig=q2-04-twist-in-plain-coordinates width=1}
Một cú xoắn 60° của nhóm methyl trong ethanol. Các mũi tên thẳng là thay đổi theo $x$, $y$ và $z$. Đi dọc theo chúng thì các liên kết $\ce{C-H}$ sẽ bị ép ngắn lại ở giữa đường.
:::

Một nhà hoá học tả ethanol theo cách khác: liên kết này dài bấy nhiêu, góc này rộng bấy nhiêu, độ xoắn này lớn bấy nhiêu. Đó là những cái tên bạn đã dùng khi lắp mô hình đầu tiên của mình, và một chương trình cũng dùng được chúng.

::: definition def:min-internal (Toạ độ nội) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Toạ độ nội* tả một hình dạng bằng độ dài của các liên kết, góc giữa hai liên kết, và độ xoắn quanh một liên kết. Chúng không đổi khi cả phân tử dời đi hay quay.
:::

Chương trình tìm ra chúng bằng cách nào? Chương trình geomeTRIC làm việc đó trong ba bước [@geometricdocs2026]. Hai nguyên tử được coi là có liên kết nếu chúng ở gần nhau hơn 1,2 lần tổng bán kính của chúng. Hai liên kết ở cùng một nguyên tử tạo thành một góc. Ba liên kết nối tiếp nhau tạo thành một độ xoắn. Với ethanol, ta có 8 độ dài, 13 góc và 12 độ xoắn, tất cả là 33 cái tên (@fig:min-names).

::: example ex:min-count-names (Đếm các tên của ethanol)
*Ethanol có chín nguyên tử: $\ce{CH3}$, $\ce{CH2}$ và $\ce{OH}$ thành một mạch. Nó có bao nhiêu độ dài, góc và độ xoắn, và bao nhiêu con số thì xác định được hình dạng của nó?*

*Độ dài.* Chín nguyên tử nối thành hình cây không có vòng thì có tám liên kết: năm $\ce{C-H}$, một $\ce{C-C}$, một $\ce{C-O}$ và một $\ce{O-H}$.

*Góc.* Một nguyên tử có $n$ hàng xóm thì có $n(n-1)/2$ cặp liên kết. Mỗi nguyên tử carbon có bốn hàng xóm và cho 6 góc, còn nguyên tử oxygen có hai và cho 1. Tổng cộng là 13.

*Độ xoắn.* Hãy nhìn dọc theo từng liên kết ở giữa mạch. Liên kết $\ce{C-C}$ có ba hàng xóm ở đầu này và ba ở đầu kia, nên có $3 \times 3 = 9$ độ xoắn. Liên kết $\ce{C-O}$ có $3 \times 1 = 3$. Tổng cộng là 12.

*Cần bao nhiêu.* Chỉ $3 \times 9 - 6 = 21$ con số là đủ để xác định một hình dạng.

*So sánh.* Danh sách có 33 cái tên cho 21 hướng tự do. Mười hai cái trong đó nói lại điều mà những cái khác đã nói rồi.
:::

::: figure fig:min-names {fig=q2-04-names-for-a-shape width=1}
Ethanol và các tên của nó: 8 độ dài, 13 góc và 12 độ xoắn.
:::

Có quá nhiều tên thì có dở không? Một người muốn đặt cho mỗi chỗ trong thành phố đúng một cái tên sẽ bảo là dở. Chương trình thì bảo không. Nó giữ hết, vì mỗi cái tên đi theo một hướng hoặc cứng hoặc mềm. Trước mỗi bước, nó tính xem những thay đổi nào khớp với nhau và thuộc về một hình dạng có thật. Từ dùng cho chuyện này là *dư thừa*. Trong một vòng, bạn không cách nào tránh được nó.

::: figure fig:min-ring-names {fig=q2-04-ring-has-too-many-names width=1}
Cyclohexane, một chất lỏng dễ cháy [@wikipediacyclohexane2026], ở đây chỉ là hình vẽ sáu nguyên tử carbon thành vòng. Sáu độ dài, sáu góc và sáu độ xoắn của vòng là 18 cái tên, và $3 \times 6 - 6 = 12$ trong số đó là tự do. Xoay một liên kết thì các liên kết khác phải theo.
:::

## Cùng một chuyến đi bằng hai ngôn ngữ {#sec:min-two-languages}

Toạ độ nội còn có một lợi thế thứ hai. Phỏng đoán đầu tiên về các độ cong đã tốt ngay. Một liên kết nhận con số lớn, một góc nhận con số nhỏ hơn, và một độ xoắn nhận con số nhỏ. Phỏng đoán ấy thô, nhưng nó đã biết cái gì cứng và cái gì mềm. Chuyến đi không phải học điều đó nữa.

Chúng tôi cho ethanol và butane đi từ cùng một chỗ xuất phát thô ba lần, bằng Hartree-Fock và bộ hàm nhỏ STO-3G. Một chuyến dùng toạ độ nội. Một chuyến dùng $x$, $y$ và $z$ với cùng chương trình cẩn thận ấy. Và một chuyến dùng $x$, $y$ và $z$ với một quy tắc học đơn giản, bắt đầu bằng độ cứng như nhau cho mọi hướng, giống người đi bộ của chúng ta trong @sec:min-learned.

Mỗi chuyến cần bao nhiêu lần tính để năng lượng còn cao hơn điểm cuối chưa đến 1 kJ/mol, và bao nhiêu lần để quy tắc của nó nói dừng?

| Chuyến đi | Ethanol, 1 kJ/mol | Ethanol, dừng | Butane, 1 kJ/mol | Butane, dừng |
| --- | ---: | ---: | ---: | ---: |
| toạ độ nội | 4 | 12 | 8 | 13 |
| $x$, $y$, $z$, chương trình cẩn thận | 7 | 37 | 31 | 54 |
| $x$, $y$, $z$, phỏng đoán đầu như nhau | 10 | 24 | 32 | 38 |

::: figure fig:min-two-languages {fig=q2-04-same-walk-two-languages width=1}
Ethanol và butane đi đến thung lũng gần nhất từ cùng một chỗ xuất phát, mỗi chất theo ba cách. Độ cao so với điểm cuối thấp nhất được vẽ theo luỹ thừa của mười. HF/STO-3G, chúng tôi tự tính.
:::

Butane có nhiều hơn ethanol năm nguyên tử. Với toạ độ nội, điều đó chỉ tốn thêm một lần tính cho đến khi dừng. Trong $x$, $y$ và $z$, nó tốn gấp chừng bốn lần cho đến 1 kJ/mol cuối cùng. Lí do nằm ở chỗ xuất phát. Phân tử butane thô của chúng tôi bị xoắn lệch hẳn, và mạch dài của nó phải quay quanh những liên kết mềm.

Hai chuyến đi trong $x$, $y$ và $z$ gần như giống nhau, dù một chương trình cẩn thận hơn chương trình kia nhiều. (Chuyến thứ ba dừng sớm hơn vì quy tắc dừng của nó lỏng hơn. Nó kết thúc cao hơn 0,08 kJ/mol với ethanol và 0,18 kJ/mol với butane.) Vậy ở đây sự khéo léo của quy tắc chẳng làm được bao nhiêu, còn ngôn ngữ thì làm gần như tất cả.

Với bạn, chuyện này có một mặt thực tế. Nếu một chuyến đi đã 150 bước mà chưa xong, hãy nhìn vào các toạ độ trước khi đổ lỗi cho phương pháp. Hai phân tử chỉ tựa vào nhau thì không có liên kết nào ở giữa, và khi ấy các tên không nói gì về việc phân tử này nằm trên phân tử kia ra sao. Trong trường hợp đó, chương trình chúng tôi dùng thêm sáu con số nữa cho mỗi phân tử, ba phép dời và ba phép quay [@geometricdocs2026].

::: check chk:min-names
1. Propane, $\ce{C3H8}$, có bao nhiêu độ dài, góc và độ xoắn? Bao nhiêu con số tự do xác định hình dạng của nó?
2. Vì sao một phỏng đoán về độ cong trong $x$, $y$ và $z$ biết ít hơn một phỏng đoán theo độ dài và độ xoắn?
3. Hãy điền vào bảng của @fig:min-check-count.
4. Một chuyến đi trong toạ độ nội và một chuyến trong $x$, $y$ và $z$ kết thúc ở cùng một năng lượng. Cấu trúc nào trong hai cấu trúc tốt hơn?
:::

::: figure fig:min-check-count {fig=q2-04-check-count-the-numbers width=1}
Nguyên tử, toạ độ và số tự do. Có bốn ô trống.
:::
