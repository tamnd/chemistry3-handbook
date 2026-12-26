---
title: Vì sao bước sau yếu hơn bước trước
source: content/I2-coordination-chemistry/10-stability-constants/02-why-each-step-is-weaker.md
source_hash: abb77e29
translator: agent:vi-2026-12
reviewed_by: ""
---

2,795, 2,24, 1,73, 1,19, 0,75, 0,03. Cứ thế mà giảm. Phải chăng chỗ thứ sáu ở nickel là một chỗ tồi? Hay các phân tử ammonia đẩy nhau? Trước khi đi tìm một lực, hãy đếm đã.

## Ghế và khách {#sec:stb-seats}

Quanh một cái bàn tròn có sáu cái ghế giống hệt nhau. Người khách đầu tiên muốn ngồi đâu cũng được: có sáu cách để vào. Người khách cuối cùng chỉ còn một ghế: một cách.

Ra về thì ngược lại. Khi mới có một người khách, chỉ người ấy có thể đứng dậy. Khi đủ sáu người, ai trong sáu người cũng có thể.

::: figure fig:stb-seats {fig=i2-10-seats-and-guests width=1}
Sáu cái ghế như nhau. Người khách thứ nhất có sáu cách để vào và một cách để ra. Đến người thứ sáu, có một cách để vào và sáu cách để ra. Chẳng cần ai phải ghét cái ghế cuối.
:::

Cân bằng là chuyện vào và ra bù nhau. Vậy bước đầu được lợi $6/1$ và bước cuối chỉ $1/6$, chênh nhau 36 lần giữa những chỗ hoàn toàn như nhau.

::: derivation der:stb-seats-and-guests (Chỗ giảm chỉ do đếm) {lean="none: một phép đếm số cách, và kết quả là tỉ số của chúng"}
Một kim loại có $N$ chỗ như nhau. Chỗ nào cũng giữ phối tử tốt như nhau, dù các chỗ khác có gì.

*Vào.* Ion mang $n - 1$ phối tử còn $N - n + 1$ chỗ trống. Tốc độ vào tỉ lệ với số này.

*Ra.* Ion mang $n$ phối tử thì có $n$ phối tử có thể ra đi. Tốc độ ra tỉ lệ với $n$.

*Bù nhau.* Ở cân bằng, hai tốc độ bằng nhau, nên

$$K_n = k\,\frac{N - n + 1}{n}$$

trong đó $k$ là hằng số của một chỗ riêng lẻ, giống nhau cho mọi chỗ.

*Hai bước liền nhau.* $k$ triệt tiêu:

$$\frac{K_{n+1}}{K_n} = \frac{(N-n)\,n}{(n+1)(N-n+1)}$$

Với sáu chỗ, tỉ số này là $\dfrac{(6-n)\,n}{(n+1)(7-n)}$.

*Điều đã giả định.* Mọi chỗ đều như nhau, và phối tử không cảm thấy láng giềng của mình. Công thức cho biết điều gì xảy ra khi giữa các phối tử *không* có chút hoá học nào.
:::

::: example ex:stb-drop-by-counting (Bao nhiêu phần của chỗ giảm là do đếm?)
*Câu hỏi.* Theo công thức, mỗi lần giảm bao nhiêu, và đo được bao nhiêu?

*Theo phép đếm.* Từ bước 1 sang bước 2: $(5 \times 1)/(2 \times 6) = 0{,}417$, và $\log 0{,}417 = -0{,}38$. Năm lần giảm là 0,38, 0,27, 0,25, 0,27 và 0,38.

*Đo được.* $2{,}795 - 2{,}24 = 0{,}555$, rồi 0,51, 0,54, 0,44 và 0,72 [@bjerrum1945].

*Gộp lại.* Từ bước đầu đến bước cuối, phép đếm cho 1,56 luỹ thừa của mười. Bảng có 2,77. Vậy 56 phần trăm chỗ giảm là do đếm.

*Thử lại bằng cách khác.* Từ bước đầu đến bước cuối, công thức cho $6/1 : 1/6 = 36$, và $\log 36 = 1{,}56$.
:::

::: figure fig:stb-drop {fig=i2-10-drop-by-counting width=1}
Năm lần giảm của nickel với ammonia. Phần sẫm của mỗi cột là phần do đếm. Phần nhạt ở trên là chỗ còn lại cho hoá học.
:::

Phần còn lại có gì? Mỗi bước còn 0,17 đến 0,34 luỹ thừa của mười, tức một hai kJ/mol. Thế là ít. Nó nói rằng ion nickel đã có năm ammonia kéo phân tử thứ sáu hơi yếu hơn ion trần kéo phân tử thứ nhất. Mỗi nguyên tử cho đã đẩy một ít electron về phía kim loại, và kim loại có nhiều electron quanh mình hơn thì đòi ít hơn. Đó là cách hiểu thông thường, và là một cách hiểu có lí. Nhưng bảng không cho thấy điều đó. Bảng chỉ cho thấy một phần còn lại.

Chính Jannik Bjerrum đã so như vậy từ năm 1931, cho đồng với *bốn* chỗ: đếm được 0,43, 0,35 và 0,43, đo được 0,64, 0,63 và 0,74 [@bjerrum1931]. Phần còn lại ở đó cũng cỡ như ở đây.

## Một trò chơi với những miếng giấy {#sec:stb-game}

Nếu bạn không tin một công thức nói về khách ngồi ghế, hãy chơi thử. Ở @sec:stb-chips-question có một trò chơi với một tờ giấy, hai con xúc xắc và vài miếng giấy nhỏ. Sáu kim loại, mỗi kim loại có sáu ô. Xúc xắc quyết định ô nào nhận thêm một miếng hay mất đi một miếng, và không ai phân biệt các ô hay các kim loại với nhau.

::: figure fig:stb-lay-the-chips {fig=i2-10-lay-the-chips width=1}
Sáu kim loại, mỗi kim loại sáu ô, giữa một ván chơi. Hai con xúc xắc ra 4 và 2, nên ô 2 của kim loại 4 thay đổi: ô đang trống, và bây giờ nó được một miếng.
:::

Sau một lúc, chừng một nửa trong 36 ô có miếng giấy. Vậy mỗi kim loại phải có ba miếng? Hãy nhìn một ván do máy tính chơi.

::: figure fig:stb-chips-result {fig=i2-10-chips-result width=1}
Một ván tính bằng máy, lặp lại 1000 lần với xúc xắc của máy tính. Các cột cho biết trong 100 kim loại có bao nhiêu kim loại mang 0 đến 6 miếng. Các chấm là kết quả đếm số cách. Chỉ 31 trên 100 có đúng ba miếng.
:::

Không ai đẩy ai, không ai kén chọn, vậy mà hơn hai phần ba số kim loại không mang con số trung bình. Riêng sự ngẫu nhiên đã làm chúng tản ra. Hãy nhớ bức hình này cho phần sau, vì nó là một nửa câu trả lời cho câu hỏi ở đầu chương.

::: check chk:stb-four-seats
Đồng(II) giữ chặt bốn phân tử ammonia. Hãy lấy bốn chỗ như nhau (@fig:stb-check-seats).

1. Ở mỗi bước trong bốn bước có bao nhiêu cách vào và bao nhiêu cách ra?
2. Tính các chỗ giảm của $\log K$ theo phép đếm.
3. Bốn con số của đồng là 4,31, 3,67, 3,04 và 2,30. Ở đây phép đếm có giải thích được hết không?
4. Số *thứ năm* là $-0{,}46$. Giả định nào của @der:stb-seats-and-guests bị phá vỡ ở đây?
:::

::: figure fig:stb-check-seats {fig=i2-10-check-how-many-seats width=1}
Cho @chk:stb-four-seats. Bốn cái ghế, lần lượt có người ngồi.
:::

## Một kim loại không theo nếp {#sec:stb-zinc}

Bây giờ là kẽm(II) với ammonia, cũng từ bảng ấy [@bjerrum1945]:

| $n$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $\log K_n$ | 2,37 | 2,44 | 2,50 | 2,15 |

Các số *đi lên*. Phân tử ammonia thứ ba được giữ chặt hơn phân tử thứ nhất. Không phép đếm nào trên những chỗ như nhau làm được thế, vì chỉ đếm thôi thì bước nào cũng phải yếu hơn bước trước.

Vậy ở giữa đường có gì đó thay đổi, và công thức đã báo cho ta biết bằng cách thất bại. Một công thức đơn giản có ích nhất là ở chỗ ấy: *nó không cần phải đúng, nó cần chỉ cho ta nhìn vào đâu.* Có thể là chuyện gì? Trong nước, kẽm có sáu phân tử nước. Trong các dung dịch nhiều ammonia, Bjerrum đếm được bốn ammonia quanh nó, ở bốn đỉnh một tứ diện. Đâu đó giữa hai trạng thái ấy, ion phải chuyển từ sáu láng giềng sang bốn, và lúc đó một ammonia đi vào thì hơn một phân tử nước được tự do. Từ @sec:hsb-cold-bond, bạn đã biết nước tự do làm gì cho một hằng số.

Đây là một lời đoán. Nó giải thích vì sao các con số đi lên. Còn hình dạng đổi ở bước nào thì bốn hằng số không nói được. @exr:stb-zinc-climbs nhờ bạn nghĩ ra một thí nghiệm nói được điều đó.
