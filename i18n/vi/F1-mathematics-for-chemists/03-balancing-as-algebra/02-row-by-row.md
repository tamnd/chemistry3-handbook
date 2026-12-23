---
title: Từng hàng một
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/02-row-by-row.md
source_hash: eb1f0b2c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn lửa propane dễ, vì carbon và hydrogen mỗi thứ chỉ có mặt ở một sản phẩm. Bắt đầu từ chúng, rồi oxygen tính sau cùng. Nhiều phản ứng không cho bạn một chỗ bắt đầu như thế. Bạn làm gì với bảy chất, khi nguyên tố nào cũng có trong ba chất? Bạn cần những bước lúc nào cũng dùng được, theo một thứ tự cố định, đến mức một máy tính cũng làm theo được. Ta trình bày các bước ấy trên chính ngọn lửa, vì bạn đã biết đáp án. Nhờ thế bạn có thể theo dõi phương pháp mà không phải lo về kết quả.

## Các hàng là phương trình {#sec:bal-rows-are-equations}

Gọi bốn số chưa biết là $\nu_1$ cho propane, $\nu_2$ cho oxygen, $\nu_3$ cho carbon dioxide và $\nu_4$ cho nước. Mỗi hàng của bảng nguyên tử là một phương trình cho chúng:

$$ 3\nu_1 + \nu_3 = 0, \qquad 8\nu_1 + 2\nu_4 = 0, \qquad 2\nu_2 + 2\nu_3 + \nu_4 = 0. $$

Trước hết, một phương trình như thế có tác dụng gì? Hãy lấy một propane và ba $\ce{CO2}$ để carbon đã đúng. Khi đó chỉ còn oxygen và nước là chưa biết. @fig:bal-two-lines đặt số phân tử oxygen theo chiều ngang và số phân tử nước theo chiều đứng. Hàng của hydrogen nói rằng có bốn phân tử nước, và không cần biết đến oxygen. Đó là đường nằm ngang. Hàng của oxygen nói rằng hai lần số phân tử oxygen phải bằng sáu cộng số phân tử nước, và đó là một đường đi lên. Mỗi điểm trên một đường thoả mãn một hàng. Chỉ có một điểm thoả mãn cả hai.

::: figure fig:bal-two-lines {fig=f1-03-two-lines width=0.95}
Một propane và ba $\ce{CO2}$ đã cố định. Trên đường xanh thì hydrogen cân bằng, trên đường đỏ thì oxygen cân bằng. Cả hai cùng đúng chỉ ở một điểm: năm $\ce{O2}$ và bốn $\ce{H2O}$.
:::

Vậy mỗi hàng lấy bớt đi một ít tự do. Giải cái bảng là tìm xem còn lại gì khi mọi hàng đều đã thoả mãn.

## Ba phép biến đổi không làm thay đổi đáp án {#sec:bal-three-moves}

Ta muốn biến đổi cái bảng cho đến khi đọc được đáp án từ nó. Nhưng dọc đường không được làm mất đáp án nào, cũng không được đưa vào một đáp án giả. Có ba phép biến đổi an toàn.

- Đổi chỗ hai hàng. Viết phương trình nào trước, phương trình nào sau thì cũng vậy.
- Nhân một hàng với một số khác không. Nếu $3\nu_1 + \nu_3$ bằng không thì một phần ba của nó cũng bằng không, và ngược lại.
- Cộng vào một hàng một bội của hàng khác. Bạn cộng không vào không.

Vì sao không có đáp án giả nào lọt vào? Vì phép biến đổi nào cũng có đường về. Đã đổi chỗ thì đổi chỗ lại lần nữa. Hàng đã chia cho 3 thì nhân với 3. Đã bớt đi 8 lần hàng thứ nhất thì cộng lại 8 lần hàng thứ nhất. Vậy bảng cũ có cùng các đáp án với bảng mới: từ bảng này bạn đi sang được bảng kia và ngược lại (@fig:bal-way-back).

::: figure fig:bal-way-back {fig=f1-03-way-back width=1}
Ba phép biến đổi trên hàng carbon và hàng hydrogen của ngọn lửa propane. Đỏ: phép biến đổi, và các hàng bị nó làm thay đổi. Xanh lục: phép biến đổi đưa các hàng cũ trở lại.
:::

Đích đến là một bảng mà mỗi cột đầu chỉ có một số 1, còn lại là số không. Khi đó mỗi hàng nói cho ta biết một trong các số bằng bao nhiêu.

::: derivation der:bal-propane (Ngọn lửa propane, không đoán gì)
Hãy theo các bước trong @fig:bal-row-steps. Ta viết $R_1$, $R_2$, $R_3$ cho các hàng như chúng đang có ở lúc ấy.

Từ (a) sang (b): chia $R_1$ cho 3 để nó bắt đầu bằng số 1. Nó thành $1, 0, \tfrac13, 0$.

Từ (b) sang (c): làm cho số 8 ở dưới thành số không. Lấy $R_2$ trừ đi 8 lần $R_1$. Đi dọc theo hàng, từng số một:
$$ 8 - 8 \cdot 1 = 0, \qquad 0 - 8 \cdot 0 = 0, \qquad 0 - 8 \cdot \tfrac13 = -\tfrac83, \qquad 2 - 8 \cdot 0 = 2. $$

Từ (c) sang (d): hàng thứ hai có số không ở cột thứ hai, còn hàng thứ ba có số 2 ở đó. Đổi chỗ hai hàng. Bây giờ hàng nào cũng bắt đầu lùi sang phải hơn hàng trên nó.

Từ (d) sang (e): chia $R_2$ cho 2. Nó thành $0, 1, 1, \tfrac12$. Chia $R_3$ cho $-\tfrac83$, tức là nhân với $-\tfrac38$. Số cuối của nó là $2 \cdot (-\tfrac38) = -\tfrac34$, nên hàng thành $0, 0, 1, -\tfrac34$.

Từ (e) sang (f): phía trên số 1 cuối cùng còn hai số. Lấy $R_1$ trừ đi $\tfrac13 R_3$, và lấy $R_2$ trừ đi $R_3$. Ở cột cuối, ta được
$$ 0 - \tfrac13 \cdot (-\tfrac34) = \tfrac14, \qquad \tfrac12 - (-\tfrac34) = \tfrac54. $$

Bây giờ hãy đọc các hàng của (f) như những phương trình:
$$ \nu_1 + \tfrac14 \nu_4 = 0, \qquad \nu_2 + \tfrac54 \nu_4 = 0, \qquad \nu_3 - \tfrac34 \nu_4 = 0. $$
Không hàng nào nói gì về riêng $\nu_4$. Nó tự do. Gọi nó là $t$, và mọi số khác được tính theo:
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = t \left(-\tfrac14,\ -\tfrac54,\ \tfrac34,\ 1\right). $$ {#eq:bal-propane-t}
Số $t$ nhỏ nhất làm cho cả bốn số đều nguyên là 4, và nó cho $(-1, -5, 3, 4)$.
:::

::: figure fig:bal-row-steps {fig=f1-03-row-steps width=1 interactive=row-by-row}
Từ bảng nguyên tử đến đáp án. Các hàng đỏ là những hàng mà bước ấy đã thay đổi. Ở (f), mỗi cột trong ba cột đầu chỉ có một số 1, và cột xanh lục giữ đáp án với mọi dấu đã đổi.
:::

Ở đây không ai phải đoán gì. Và ta đã tìm được nhiều hơn một phương trình. @eq:bal-propane-t chứa mọi phương trình cân bằng viết được với bốn chất này: chọn một $t$ là bạn có một phương trình. Ngoài ra không còn phương trình nào khác, vì không phép biến đổi nào làm mất đáp án.

::: lean der:bal-propane
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:bal-propane-t theo cả hai chiều. Mỗi $t$ cho bốn số cân bằng được bảng của ngọn lửa, và bốn số bất kì cân bằng được bảng ấy đều từ một $t$ mà ra. Nếu cả bốn số đều nguyên thì chúng là một bội nguyên của $(-1, -5, 3, 4)$. Bảng nguyên tử được đưa vào nguyên như đã có. Việc propane cháy thành carbon dioxide và nước chứ không thành muội than không thuộc phần chứng minh.
:::

Tất cả các đáp án ấy gộp lại gọi là **hạch** (kernel) của cái bảng. Từ này là từ đã dùng ở @sec:eqp-composition-matrix. Với ngọn lửa, hạch là một đường thẳng. @fig:bal-ratio-line cho bạn thấy hai trong bốn chiều của nó, propane và oxygen.

::: figure fig:bal-ratio-line {fig=f1-03-ratio-line width=0.95}
Mọi đáp án của bảng propane nằm trên một đường thẳng qua gốc: cứ một $\ce{C3H8}$ thì năm $\ce{O2}$. Các nhãn ghi cả bốn số. Lần đoán có bốn $\ce{O2}$ không nằm trên đường ấy.
:::

Một đường thẳng qua gốc nghĩa là một tỉ lệ cố định. Đó là điều nhà hoá học muốn nói khi bảo rằng một phản ứng có phương trình "của nó". Viết ra điểm nào trên đường thẳng là chuyện sở thích, và người ta thích các số nguyên không có ước chung. Vậy "bộ số nguyên nhỏ nhất" chọn ra một điểm trên một đường thẳng. Nó không chọn được giữa hai đường thẳng. Hãy nhớ điều này cho bốn phương trình ở đầu chương.

## Một phản ứng thứ hai, chẳng có gì dễ {#sec:bal-second}

Để làm nitric acid (axit nitric), trước tiên nhà máy đốt ammonia trên một tấm lưới platinum (bạch kim) nóng. Sản phẩm là nitrogen monoxide (nitơ monoxit) và nước:

$$ \nu_1\,\ce{NH3},\quad \nu_2\,\ce{O2},\quad \nu_3\,\ce{NO},\quad \nu_4\,\ce{H2O}. $$

Oxygen có trong ba trên bốn chất. Nếu thử các con số, bạn sẽ cần kiên nhẫn. Hai, hai, hai và ba lúc đầu trông có vẻ ổn (@fig:bal-leftover-atoms). Nitơ khớp, hydrogen khớp, mà một nguyên tử oxygen không có chỗ. Sửa được chỗ ấy thì chỗ khác lại lệch. Với cái bảng, vẫn chỉ là mấy bước như lúc nãy.

::: figure fig:bal-leftover-atoms {fig=f1-03-leftover-atoms width=1 interactive=leftover-atoms}
Những gì đi vào và những gì đi ra, từng nguyên tử một. (a) Một lần đoán gần đúng. (b) Các số tìm được trong ví dụ sau hình.
:::

::: example ex:bal-ammonia-flame (Ammonia trên platinum nóng)
Các hàng là nitơ, hydrogen và oxygen:

| | $\ce{NH3}$ | $\ce{O2}$ | $\ce{NO}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- |
| N | 1 | 0 | 1 | 0 |
| H | 3 | 0 | 0 | 2 |
| O | 0 | 2 | 1 | 1 |

$R_1$ đã bắt đầu bằng số 1. Lấy hàng của H trừ đi $3R_1$. Nó thành $0, 0, -3, 2$. Đổi chỗ nó với hàng của O:

| | $\nu_1$ | $\nu_2$ | $\nu_3$ | $\nu_4$ |
| --- | --- | --- | --- | --- |
| $R_1$ | 1 | 0 | 1 | 0 |
| $R_2$ | 0 | 2 | 1 | 1 |
| $R_3$ | 0 | 0 | −3 | 2 |

Chia $R_2$ cho 2 và $R_3$ cho $-3$. Chúng thành $0, 1, \tfrac12, \tfrac12$ và $0, 0, 1, -\tfrac23$. Rồi dọn cột thứ ba: lấy $R_1$ trừ đi $R_3$, và lấy $R_2$ trừ đi $\tfrac12 R_3$. Cột cuối bây giờ là
$$ 0 + \tfrac23 = \tfrac23, \qquad \tfrac12 + \tfrac12 \cdot \tfrac23 = \tfrac56, \qquad -\tfrac23. $$
Vậy $\nu_1 = -\tfrac23 t$, $\nu_2 = -\tfrac56 t$, $\nu_3 = \tfrac23 t$ và $\nu_4 = t$. Các mẫu số là 3 và 6, nên $t = 6$ làm cho mọi số đều nguyên:
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = (-4, -5, 4, 6), \qquad \ce{4NH3 + 5O2 -> 4NO + 6H2O}. $$
Hãy thử lại trong bảng đầu tiên chứ không phải bảng cuối cùng, vì một lỗi dọc đường cũng sẽ có trong bảng cuối. N: $-4 + 4 = 0$. H: $3 \cdot (-4) + 2 \cdot 6 = 0$. O: $2 \cdot (-5) + 4 + 6 = 0$.
:::

Phép thử cuối cùng chỉ mất mười giây. Lần nào cũng hãy làm. Các bước có thể sai theo nhiều kiểu, nhưng một cột cho toàn số không trong bảng đầu tiên thì đúng, dù bạn đã tìm ra nó bằng cách nào.

::: pitfall pit:bal-zero-row (Đừng bao giờ nhân với không)
Nhân một hàng với không, và nó nói $0 = 0$. Điều đó đúng, và vô dụng: mất một điều kiện, mà không có đường về. Khi đó cái bảng có quá nhiều đáp án. Chuyện ấy cũng xảy ra một cách kín đáo khi bạn cộng $-1$ lần một hàng vào chính nó. Nó còn xảy ra khi bạn dùng $R_1$ để đổi $R_2$ và cùng lúc ấy dùng $R_2$ cũ để đổi $R_1$. Hãy làm một bước, viết bảng mới, rồi mới làm bước tiếp theo.
:::

::: check chk:bal-steps
Một người bạn giải bảng của $\ce{H2}$, $\ce{O2}$ và $\ce{H2O}$. Hàng của hydrogen là $2, 0, 2$ và hàng của oxygen là $0, 2, 1$. Cần bao nhiêu bước, và số tự do là số nào?
:::

Tập P2 làm các bước này cho ethanol ở @sec:eqp-row-reduction, với số nguyên từ đầu đến cuối. Chương trình máy tính làm như thế để không phải làm tròn gì. Với bút chì, phân số ngắn hơn.

Ở cả hai ví dụ, có một số tự do. Đó có phải là may mắn không? Hãy đếm lại: bốn chất, ba hàng. Còn nếu có bảy chất và năm hàng, như trong cái bình tím thì sao?
