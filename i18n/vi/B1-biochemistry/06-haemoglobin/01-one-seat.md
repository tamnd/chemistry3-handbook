---
title: Một chỗ ngồi
source: content/B1-biochemistry/06-haemoglobin/01-one-seat.md
source_hash: eecf29e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi hỏi một chất chở khôn khéo làm việc thế nào, ta cần một chất chở đơn giản. Hãy hình dung một phân tử chỉ có một chỗ, nơi một phân tử oxygen có thể ở lại một lúc. Nơi ấy là *chỗ ngồi*, gọi tắt là chỗ, và oxygen là *khách*.

## Áp suất của khách {#sec:hbn-pressure}

Có bao nhiêu oxygen để gắn vào? Trong một chất khí, ta đếm bằng *áp suất riêng phần* $p$, tức là phần áp suất do oxygen tạo ra. Máu thì lỏng. Với máu, $p$ là áp suất của oxygen trong một chất khí đang cân bằng với máu. Vậy "máu ở 5,3 kPa" là máu không nhận thêm mà cũng không nhả bớt oxygen, khi đặt cạnh một chất khí có oxygen ở 5,3 kPa.

Chương này dùng ba áp suất. Trong máu từ phổi đi ra, $p$ từ 10,0 đến 13,3 kPa. Trong máu trở về từ một cơ thể đang nghỉ, $p$ từ 4,0 đến 5,3 kPa [@wikipediabloodgas2026]. Ta lấy hai đầu trên, 13,3 và 5,3 kPa. Với một cơ bắp làm việc nặng, ta lấy một nửa số thứ hai, 2,7 kPa. Con số cuối này là mô hình của ta, không phải một phép đo. Bác sĩ và nhiều bài báo đếm bằng milimét thuỷ ngân, và 1 kPa là 7,50 mmHg. Khi đó ba áp suất là 100, 40 và 20 mmHg.

## Đầy một nửa ở một áp suất {#sec:hbn-half-full}

Khách không ở lại mãi. Khách đến, ngồi, rồi đi, và một khách khác đến. Khi áp suất đứng yên, mỗi giây có bao nhiêu chỗ được lấp thì có bấy nhiêu chỗ trống ra. @fig:hbn-one-seat-counts cho thấy điều đó nghĩa là gì với mười hai chỗ.

::: figure fig:hbn-one-seat-counts {fig=b1-06-one-seat-counts width=1}
Mười hai phân tử, mỗi phân tử một chỗ, ở ba áp suất. Bên trái có 4 trên 12 chỗ đã có khách, ở giữa có 6, bên phải có 8. Ba áp suất là một nửa, một lần và hai lần áp suất nửa đầy. Chỗ nào có khách thì lúc nào cũng thay đổi. Bao nhiêu chỗ có khách thì gần như giữ nguyên.
:::

::: definition def:hbn-saturation (Độ bão hoà) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Độ bão hoà* $Y$ của một chất chở là phần số chỗ đã có khách. Đó là một số từ 0 đến 1. *Áp suất nửa đầy* $p_{50}$ là áp suất tại đó $Y = 0{,}5$.
:::

Hãy nhìn lại các con số. Từ hình giữa sang hình phải, áp suất tăng gấp đôi, mà số chỗ có khách chỉ đi từ 6 lên 8. Có hai lí do. Chỗ trống ít đi, nên ít khách tìm được chỗ hơn. Chỗ có khách nhiều lên, nên nhiều khách rời đi hơn.

::: derivation der:hbn-one-seat (Đường cong của một chỗ)
*Phần đi vào.* Càng nhiều khách thì một chỗ trống càng hay gặp khách. Vậy số chỗ được lấp mỗi giây tỉ lệ với $p$ và với phần số chỗ còn trống, $1 - Y$. Ta viết $a\,p\,(1 - Y)$.

*Phần đi ra.* Khách rời đi mà chẳng hỏi có bao nhiêu khách khác. Vậy số chỗ trống ra mỗi giây tỉ lệ với $Y$. Ta viết $b\,Y$.

*Cân bằng.* Hai phần bằng nhau: $a\,p\,(1 - Y) = b\,Y$. Bây giờ hãy tìm áp suất nửa đầy. Tại $Y = \tfrac12$, phương trình cho $a\,p_{50} = b$. Thay $b = a\,p_{50}$ vào cân bằng thì $a$ biến mất:

$$p\,(1 - Y) = p_{50}\,Y .$$

Giải tìm $Y$:

$$Y = \frac{p}{p + p_{50}} . $$ {#eq:hbn-one-seat}

*Kiểm tra.* Tại $p = p_{50}$, nó cho 1/2. Ở áp suất rất nhỏ, nó gần bằng $p/p_{50}$, một đường thẳng. Ở áp suất cao, nó tiến gần 1 mà không bao giờ tới. Khi $p$ bằng một nửa và bằng hai lần $p_{50}$, nó cho 1/3 và 2/3, đúng là 4 và 8 trên mười hai chỗ ở @fig:hbn-one-seat-counts.
:::

::: lean der:hbn-one-seat
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng phần đi vào và phần đi ra bằng nhau khi và chỉ khi $Y = p/(p + p_{50})$. Nó cũng kiểm tra rằng $Y$ tăng theo áp suất, không bao giờ đạt đến 1, và bằng một nửa tại $p_{50}$ và không ở áp suất nào khác. Hai tốc độ thì đưa vào làm giả thiết: một tốc độ tỉ lệ với $p$ và với số chỗ còn trống, tốc độ kia tỉ lệ với số chỗ đã có khách. Một chất chuyên chở thật có làm như thế hay không thì chỉ phép đo mới nói được.
:::

Bạn có thể đi tới cùng phương trình ấy từ định luật tác dụng khối lượng (@law:far-mass-action). Khi đó $K = Y/((1 - Y)\,p)$, và $p_{50} = 1/K$. Chỗ ngồi giữ khách càng tốt thì áp suất nửa đầy càng nhỏ. Vậy $p_{50}$ là thước đo *độ giữ chặt*, nhưng nó chạy ngược chiều: áp suất nửa đầy thấp nghĩa là giữ chặt.

::: definition def:hbn-binding-curve (Đường cong liên kết) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **đường cong liên kết** cho biết phần số chỗ đã có khách ở mỗi áp suất hoặc mỗi nồng độ của khách. Với một chất chở có một chỗ, đó là @eq:hbn-one-seat.
:::

Một khách và một chỗ: đường cong này sẽ trở lại với mọi phân tử được giữ ở một nơi của protein. Trong Chương 8, nó là đường cong của một enzyme, và phân tử đường ngồi vào chỗ của oxygen.

## Phần giao được {#sec:hbn-delivered}

Một chất chở không tốt vì nó đầy. Nó tốt khi nó cho đi nhiều. Ở áp suất của phổi, nó nhận đến mức $Y_1$, và ở áp suất của cơ bắp, nó giữ lại $Y_2$. Hiệu của hai số là phần cơ bắp nhận được.

::: figure fig:hbn-field {fig=b1-06-field-saturation width=1}
Đường cong liên kết của một chỗ với áp suất nửa đầy 3,55 kPa. Ở phổi, nó nhận đến 0,79. Lúc nghỉ, nó giữ lại 0,60, và khi làm việc nặng giữ lại 0,43. Chênh lệch độ cao giữa hai chấm là phần giao được.
:::

@fig:hbn-field là một chất chở có một chỗ, với áp suất nửa đầy của máu, 3,55 kPa. Ở phổi, chỉ 79 trên 100 chỗ có khách, và 43 chỗ vẫn còn khách trong cơ bắp làm việc nặng. Vậy 36 trên 100 chỗ giao được oxygen.

Một áp suất nửa đầy khác có làm tốt hơn không? Hãy để nó giữ chặt hơn: chất chở đầy ở phổi, và ở cơ bắp nó cũng đầy. Hãy để nó giữ lỏng hơn: ở cả hai nơi nó đều vơi. @fig:hbn-poor-carrier cho thấy hai trường hợp kém và trường hợp tốt nhất nằm giữa chúng.

::: figure fig:hbn-poor-carrier {fig=b1-06-poor-carrier width=1}
Ba chất chở có một chỗ, nhận ở 13,3 kPa và giao ở 2,7 kPa. Chất giữ chặt gần như không cho gì, chất giữ lỏng thì không bao giờ đầy. Giữa hai áp suất này, chất tốt nhất có áp suất nửa đầy 6,0 kPa, và nó giao 38 trên 100.
:::

Vậy một chất chở có một chỗ thì có trần. Giữa hai áp suất này, *không* áp suất nửa đầy nào cho nhiều hơn 38 trên 100 chỗ. Đường cong ấy quá lười: nó cần một khoảng áp suất rộng mới đi được từ rỗng đến đầy. Muốn tốt hơn, ta cần một đường cong dốc hơn ở giữa, và trong @eq:hbn-one-seat chẳng có gì làm cho nó dốc hơn được.

Thiên nhiên dùng một chất chở đơn giản như thế ở nơi không cần đường cong dốc. *Myoglobin* là một protein nhỏ trong cơ bắp, một chuỗi với một chỗ [@wikipediamyoglobin2026]. Áp suất nửa đầy của nó là 0,31 kPa [@seiyama2006]. Ở 2,7 kPa, nó vẫn đầy 90 phần trăm, nên nó nhận lấy phần oxygen mà máu để lại. Nó chỉ buông ra khi áp suất trong cơ bắp xuống gần tới 0. Để chở thì nó kém, để làm kho thì nó tốt.

::: check chk:hbn-read-load
@fig:hbn-read-load có đường cong liên kết của hai chất chở có một chỗ, A và B.

1. Đọc áp suất nửa đầy của A và của B.
2. Mỗi chất giao được bao nhiêu giữa 12 kPa và 3 kPa?
3. Chất nào giữ chặt hơn?
4. Áp suất ở phổi giảm từ 12 xuống 9 kPa. Chất nào mất nhiều hơn trong phần nó nhận được?
:::

::: figure fig:hbn-read-load {fig=b1-06-check-read-load width=1}
Cho @chk:hbn-read-load. Hai chất chở có một chỗ, nghĩ ra cho trang này.
:::
