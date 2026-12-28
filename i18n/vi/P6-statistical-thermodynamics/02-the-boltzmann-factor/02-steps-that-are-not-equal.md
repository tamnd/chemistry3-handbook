---
title: Những bậc không bằng nhau
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/02-steps-that-are-not-equal.md
source_hash: 3794f718
translator: agent:vi-2026-12
reviewed_by: ""
---

Các mảnh giấy đều giống nhau, nên các bậc của người chơi cũng vậy. Phân tử thì có những cái thang khác. Các mức của một phân tử đang quay nằm ở 0, 2, 6 và 12 đơn vị (@law:vib-rotor). Các mức của electron trong nguyên tử trông như một cầu thang sau trận động đất. Ở đó, thừa số ấy còn đúng không?

Hãy lấy cái thang nhỏ nhất có một khoảng trống: các mức 0, 1 và 3, theo một đơn vị năng lượng nào đó. @fig:bol-ladder-with-a-gap đặt nó cạnh một cái thang có các bậc bằng nhau.

::: figure fig:bol-ladder-with-a-gap {fig=p6-02-ladder-with-a-gap width=1}
Trái: một cái thang có các bậc bằng nhau. Phải: cái thang của mục này. Phân tử có thể có 0, 1 hoặc 3 đơn vị năng lượng, và không bao giờ có 2.
:::

Bây giờ một phân tử muốn lấy năng lượng thì phải lấy đúng những gì cái thang cho phép. Từ 0, nó lấy được một đơn vị hoặc ba. Từ 1, nó lấy được hai. Câu hỏi là một *đơn vị* năng lượng giá bao nhiêu. Giá ở bậc dưới và ở bậc trên có như nhau không?

## Sáu phân tử, bảy mươi sáu cách {#sec:bol-six}

Cho sáu phân tử có đánh dấu sáu đơn vị năng lượng. Những phân bố nào có năng lượng ấy? Hãy viết mỗi phân bố bằng ba con số: bao nhiêu phân tử ở mức 0, ở mức 1 và ở mức 3.

Nếu không có phân tử nào ở mức 3 thì cả sáu đơn vị đều đi lẻ, nên cả sáu phân tử ở mức 1. Nếu một phân tử có 3 đơn vị thì còn lại ba đơn vị, và ba phân tử có mỗi phân tử một. Nếu hai phân tử có 3 đơn vị thì không còn gì. Với ba phân tử ở mức 3, năng lượng sẽ là 9, như vậy là quá nhiều. @fig:bol-six-molecules có cả ba trường hợp.

::: figure fig:bol-six-molecules {fig=p6-02-six-molecules-76-ways width=1}
Sáu phân tử với sáu đơn vị năng lượng trên các mức 0, 1 và 3. Có ba phân bố, với 1, 60 và 15 cách.
:::

::: example ex:bol-six-molecules (Mọi cách của sáu phân tử)
Theo @eq:thr-ways, ba phân bố có
$$ \frac{6!}{0!\,6!\,0!} = \qty{1}{}, \qquad \frac{6!}{2!\,3!\,1!} = \qty{60}{}, \qquad \frac{6!}{4!\,0!\,2!} = \qty{15}{} $$
cách, tất cả là 76. Cả 76 cách đều có cùng một xác suất. Vậy số phân tử trung bình ở mức thấp nhất là
$$ \frac{1\times0 + 60\times2 + 15\times4}{76} = \qty{2.37}{}. $$
Làm như thế, bạn tìm được 2,45 ở mức 1 và 1,18 ở mức 3.

*Nhìn lại.* Hãy thử lại năng lượng: $2{,}45\times1 + 1{,}18\times3 = 6{,}0$. Và để ý rằng mức 1 còn đông hơn mức 0 một chút. Đám đông sáu phân tử thì nhỏ, và ở đây chưa thấy được số phân tử giảm dần.
:::

Sáu phân tử là ít, và 2,37; 2,45; 1,18 không có quy luật nào mà người ta gọi được là định luật. Hãy cho đám đông lớn lên, và vẫn giữ mỗi phân tử một đơn vị. Mười phân tử với mười đơn vị có bốn phân bố, với 1, 360, 3150 và 840 cách. Các trung bình là 4,22; 3,67 và 2,11. Bây giờ chúng giảm dần rồi. Với ba mươi phân tử trở lên thì chẳng ai muốn viết danh sách nữa, và một chương trình có vòng lặp làm việc ấy.

## Mỗi đơn vị một tỉ lệ {#sec:bol-one-unit}

Hãy so sánh hai mức kề nhau trên thang. Mức 1 nằm trên mức 0 một đơn vị, nên $n_1/n_0$ là phần còn lại sau *một* đơn vị. Mức 3 nằm trên mức 1 hai đơn vị. Nếu đơn vị nào cũng có cùng một cái giá thì $n_3/n_1$ là tỉ lệ ấy nhân hai lần, và căn bậc hai của nó là tỉ lệ cho một đơn vị. @ex:bol-more-molecules kiểm tra điều này, và @fig:bol-share-for-one-unit vẽ hai cột trong bảng của ví dụ.

::: example ex:bol-more-molecules (Ba mươi, một trăm, một nghìn)
Đám đông nào cũng có một đơn vị năng lượng cho mỗi phân tử. Chương trình đã đếm mọi phân bố.

| Số phân tử | Từ bậc thứ nhất, $n_1/n_0$ | Từ bậc thứ hai, $\sqrt{n_3/n_1}$ |
| --------: | -----------------------------: | -------------------------------------: |
| 10 | 0,870 | 0,758 |
| 30 | 0,814 | 0,784 |
| 100 | 0,800 | 0,791 |
| 1000 | 0,7943 | 0,7934 |

Hai cột tiến lại gần nhau. Với một đám đông vô tận, cả hai là
$$ \sqrt[3]{\tfrac12} = \qty{0.7937}{}, $$
và khi ấy ba mức có 43,6; 34,6 và 21,8 % số phân tử.

*Nhìn lại.* Vì sao lại đúng con số này? Với một đơn vị cho mỗi phân tử, phân tử nào ở mức 0 cũng thiếu một đơn vị, và phân tử nào ở mức 3 cũng thừa hai. Vậy ở dưới phải có gấp đôi ở trên: $n_0 = 2n_3$. Ba đơn vị làm số phân tử còn một nửa, nên một đơn vị cho căn bậc ba của một phần hai.
:::

::: figure fig:bol-share-for-one-unit {fig=p6-02-share-for-one-unit width=1}
Phần còn lại sau một đơn vị năng lượng, tìm từ bậc thứ nhất và từ bậc thứ hai của thang 0, 1, 3. Mỗi chấm là một phép đếm đầy đủ. Đường nét đứt là giá trị cho đám đông vô tận.
:::

Điều này nhiều hơn những gì F1 nói được với các bậc bằng nhau. Phân tử không trả giá theo *bậc*. Nó trả cho mỗi đơn vị *năng lượng*, và các đơn vị đến trong mấy bậc cũng không quan trọng. Khoảng trống ở 2 làm thay đổi chuyện có bao nhiêu phân tử ở đâu. Nó không làm thay đổi giá của một đơn vị.

Ai định ra cái giá này? Không ai trên cái thang cả. Cái giá hiện ra từ phép đếm của cả đám đông, và nó phụ thuộc vào chỗ đám đông có bao nhiêu năng lượng cho mỗi phân tử. Một đám đông có nửa đơn vị cho mỗi phân tử thì có giá 0,473, và có nhiều phân tử ở dưới đáy hơn. Mục sau sẽ tìm ra ai là người bán.

::: check chk:bol-count-five
Năm phân tử chia nhau năm đơn vị trên các mức 0, 1 và 3. Hãy tìm mọi phân bố, và đếm số cách của từng phân bố. @fig:bol-check-count-five cho bạn chỗ để vẽ. Tất cả có bao nhiêu cách?
:::

::: figure fig:bol-check-count-five {fig=p6-02-check-count-five width=1}
Những cái thang trống cho năm phân tử với năm đơn vị năng lượng. Hãy vẽ các phân tử vào. Có thể bạn không cần hết các thang.
:::
