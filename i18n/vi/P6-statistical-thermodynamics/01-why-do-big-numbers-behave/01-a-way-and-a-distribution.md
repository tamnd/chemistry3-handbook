---
title: Một cách và một phân bố
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/01-a-way-and-a-distribution.md
source_hash: d59f5569
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy một con xúc xắc xanh và một con đỏ. Con xanh có thể ra sáu số, và với mỗi số ấy, con đỏ cũng có thể ra sáu số. Vậy có $6\times6 = 36$ cách rơi. Xanh 3 với đỏ 4 là một cách. Xanh 4 với đỏ 3 là một cách khác.

Nhưng trong phần lớn trò chơi, không ai hỏi đến màu. Người ta hỏi tổng, mà tổng thì chỉ có 11, từ 2 đến 12. @fig:thr-two-dice-table đặt từng cách trong 36 cách vào chồng của tổng ấy.

::: figure fig:thr-two-dice-table {fig=p6-01-two-dice-table width=1}
Trái: 36 cách của hai con xúc xắc. Phải: vẫn 36 ô vuông ấy, bây giờ xếp vào chồng theo tổng. Không ô nào mất đi và không ô nào thêm vào.
:::

::: example ex:thr-two-dice (Tổng bảy và tổng hai)
Tổng 7 có 6 cách: 1 và 6, 2 và 5, 3 và 4, 4 và 3, 5 và 2, 6 và 1. Tổng 2 có một cách, 1 và 1. Vậy với xúc xắc cân đối, các xác suất là $6/36 = \qty{0.167}{}$ và $1/36 = \qty{0.028}{}$. Tổng bảy đến nhiều gấp sáu lần tổng hai.

*Nhìn lại.* Không có gì ưu tiên cho tổng bảy. Xanh 3 với đỏ 4 không dễ gặp hơn xanh 1 với đỏ 1. Tổng bảy chỉ có nhiều vé số hơn mà thôi.
:::

Để nói chuyện này bạn cần hai từ, và chúng sẽ đi suốt cả tập.

::: definition def:thr-way (Cách)
Một *cách* nói rõ từng vật đang ở trạng thái nào. Khi các vật là những phân tử của một mẫu, sách vở còn gọi nó là **trạng thái vi mô**.
:::

::: definition def:thr-distribution (Phân bố)
Một *phân bố* chỉ nói mỗi trạng thái có bao nhiêu vật, hoặc cho một con số nào khác của cả đám đông, chẳng hạn một tổng. Số cách của nó là $W$. Sách vở còn gọi nó là **trạng thái vĩ mô**. Phân bố có $W$ lớn nhất là **phân bố có xác suất lớn nhất**.
:::

Tập P2 đã có hai ý này dưới tên cách sắp xếp và cách chia (@def:why-ways). Ta cần một từ rộng hơn, vì chẳng bao lâu nữa một phân tử sẽ có nhiều hơn hai chỗ để ở. Từ "cách" thì ngắn, và bạn sẽ gặp nó vài trăm lần.

::: figure fig:thr-way-and-distribution {fig=p6-01-way-and-distribution width=1}
Cùng một lần tung năm mảnh giấy, kể theo hai kiểu. Cách thì có tên của từng mảnh. Phân bố đã quên các tên và chỉ giữ lại hai con số.
:::

@fig:thr-way-and-distribution cho thấy điều gì mất đi trên đường từ trái sang phải. Nhiều cách cho cùng một phân bố, và dụng cụ trên bàn bạn chỉ đọc được phân bố. Cái cân không nói cho bạn biết *những phân tử nào* đang nằm trên nó.

## Chín hay mười {#sec:thr-nine-or-ten}

Với ba con xúc xắc, lẫn hai từ ấy với nhau là mất tiền thật. Tổng nào đến nhiều hơn, 9 hay 10?

Hãy viết các bộ ba ra. Với tổng 9, bạn tìm được 1 2 6, 1 3 5, 1 4 4, 2 2 5, 2 3 4 và 3 3 3. Với tổng 10, bạn tìm được 1 3 6, 1 4 5, 2 2 6, 2 3 5, 2 4 4 và 3 3 4. Bên nào cũng sáu bộ. Vậy 9 và 10 có vẻ dễ gặp như nhau. Những người chơi thời Galileo chơi lâu nên biết là không phải thế, và có người đã lệnh cho ông tìm ra lí do [@galilei1898].

::: figure fig:thr-three-dice-by-hand {fig=p6-01-three-dice-by-hand width=1}
Các bộ ba có tổng 9 và tổng 10, và số thứ tự mà ba con xúc xắc có thể cho ra mỗi bộ. Mỗi bên sáu bộ, nhưng một bên 25 cách, một bên 27.
:::

Một bộ ba không phải là một cách. Hãy sơn ba con xúc xắc màu xanh lam, đỏ và xanh lục. Bây giờ bộ 2 3 4 có thể rơi theo $3\times2\times1 = 6$ thứ tự, bộ 1 4 4 theo ba thứ tự, còn bộ 3 3 3 chỉ có một. @fig:thr-three-dice-by-hand cộng chúng lại: 25 cách cho tổng 9 và 27 cách cho tổng 10, trong tất cả $6^3 = 216$ cách. Tổng 10 hơn, cứ 108 lần tung thì hơn một lần.

Vậy trước mỗi lần đếm, hãy tự hỏi: các vật *có đánh dấu*, tức là ta phân biệt được chúng, hay chúng *giống hệt nhau*? Xúc xắc thật thì có đánh dấu, dù tất cả đều màu trắng. Bạn có thể đưa mắt theo dõi từng con. Trong chương này, mọi vật đều có đánh dấu. Các phân tử của cùng một chất khí là trường hợp khó hơn, và Chương 4 sẽ phải trả giá cho chuyện ấy.

## Không cách nào đặc biệt {#sec:thr-no-way-is-special}

Mười mảnh giấy rơi xuống, và cả mười đều có chấm nằm trên. Bạn sẽ gọi bạn bè đến xem. Bạn sẽ bảo lần tung này hiếm hơn một lần tung bình thường.

@fig:thr-each-way-is-equal có sáu lần tung mười mảnh giấy, và các mảnh xếp thành hàng để mảnh nào cũng có chỗ của mình. Một trong sáu hàng là hàng nổi tiếng kia. Hàng nào khó gặp nhất?

::: figure fig:thr-each-way-is-equal {fig=p6-01-each-way-is-equal width=1}
Sáu lần tung mười mảnh giấy có đánh dấu. Tính trung bình, hàng nào cũng đến một lần trong 1024 lần tung. Cạnh mỗi hàng là số cách có cùng số chấm với nó.
:::

Không hàng nào cả. Mảnh thứ nhất hiện chấm với xác suất ½, mảnh thứ hai cũng vậy, và cứ thế tiếp tục. Dù bạn viết ra hàng nào thì xác suất của nó cũng là $(\tfrac12)^{10} = 1/1024$. Điều đó đúng cho mười chấm, và cũng đúng cho hàng thứ hai trong hình, cái hàng chẳng bao giờ có ai nhớ đến.

Vậy điều gì làm cho mười chấm trở nên đặc biệt? Chính bạn. Bạn đã đặt tên cho riêng một hàng này, "tất cả", còn 252 hàng khác thì bạn gọi chung bằng một tên, "nửa nọ nửa kia". Xác suất của một *cái tên* là do số cách mang tên ấy.

::: pitfall pit:thr-pushed (Có gì kéo về giữa không?)
Nhiều người cảm thấy có một thứ gì đó đẩy đám đông về nửa nọ nửa kia: một định luật, một sự cân bằng, một kiểu công lí. Không có gì như thế. Mảnh giấy đang rơi không hề biết có bao nhiêu chấm đang nằm trên. Ở giữa thắng vì có nhiều cách dẫn đến đó hơn, ngoài ra không vì gì khác. Nếu thấy mình đang viết "hệ muốn", hãy gạch đi và viết "có nhiều cách hơn".
:::

## Nhiều hơn hai trạng thái {#sec:thr-many-sorts}

Mảnh giấy có hai mặt, xúc xắc có sáu mặt, còn phân tử có cả một cái thang các mức. Một phân bố trên nhiều trạng thái có bao nhiêu cách?

Cho $N$ vật có đánh dấu đứng thành hàng. Có $N! = N\times(N-1)\times\dots\times1$ thứ tự để xếp chúng. Bây giờ cắt hàng thành từng nhóm: $n_1$ vật đầu vào trạng thái 1, $n_2$ vật tiếp theo vào trạng thái 2, và cứ thế. Thứ tự bên trong một nhóm không ảnh hưởng đến kết quả, nên mỗi kết quả đã được đếm $n_1!\,n_2!\dots$ lần. Còn lại
$$ W = \frac{N!}{n_1!\;n_2!\;n_3!\cdots}. $$ {#eq:thr-ways}

Với hai trạng thái, đây là con số trong tam giác Pascal (@eq:cha-ways). Hãy thử với mười vật và bốn trạng thái, có lần lượt 4, 3, 2 và 1 vật.

::: example ex:thr-ten-in-four (Mười vật trong bốn trạng thái)
$$ W = \frac{10!}{4!\;3!\;2!\;1!} = \qty{12600}{}. $$
Cả mười vật ở cùng một trạng thái cũng là một phân bố, và nó có $10!/10! = 1$ cách. Chia thật đều thì không được, vì 10 không chia hết cho 4. Gần đều nhất là 3, 3, 2 và 2, với $10!/(3!\,3!\,2!\,2!) = \qty{25200}{}$ cách.
:::

Hãy đọc lại @eq:thr-ways một lần nữa, lần này không cầm bút. Tử số không để ý đến các trạng thái. Mẫu số thì lớn khi nhiều vật chen vào một trạng thái. Vậy $W$ lớn khi các vật tản ra, và lớn nhất khi chúng tản ra đều nhau. Sang Chương 2 thì khác. Ở đó mỗi trạng thái tốn một năng lượng, và chia đều thì đám đông không trả nổi.

::: check chk:thr-more-ways
Hãy nhìn @fig:thr-check-more-ways. Trên bàn có năm mảnh giấy có đánh dấu, hoặc năm phân tử có đánh dấu trong ba trạng thái. Hãy xếp bốn phân bố theo thứ tự, từ ít cách nhất đến nhiều cách nhất. Trước hết thử làm mà không tính.
:::

::: figure fig:thr-check-more-ways {fig=p6-01-check-which-has-more-ways width=1}
Bốn phân bố của năm vật có đánh dấu vào ba trạng thái. Phân bố nào có ít cách nhất, phân bố nào có nhiều cách nhất?
:::
