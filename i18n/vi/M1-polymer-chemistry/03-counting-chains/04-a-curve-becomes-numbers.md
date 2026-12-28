---
title: Một đường cong trở thành những con số
source: content/M1-polymer-chemistry/03-counting-chains/04-a-curve-becomes-numbers.md
source_hash: f5969443
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta mở giấy chứng nhận của cái chai và nhìn cái bảng dưới hai con số.

## Năm mươi bảy dòng {#sec:avg-fifty-seven}

Mỗi dòng có hai con số. Con số thứ nhất là logarit của một khối lượng mol. Con số thứ hai nói bao nhiêu phần trăm *khối lượng* nằm trong các mạch từ khối lượng mol ấy trở xuống. Đây là ba trong 57 dòng:

| $\log M$ | khối lượng ở dưới, phần trăm |
|---|---|
| 3,900 | 10,50 |
| 4,400 | 43,4 |
| 5,016 | 88,9 |

Một mạch có $\log M = 3{,}900$ có 7940 g/mol. Vậy 10,5 phần trăm khối lượng nằm trong các mạch nhẹ hơn thế. @fig:avg-cumulative cho thấy mọi dòng. Đường cong bắt đầu ở 0, vì không ai nằm dưới mạch nhẹ nhất, và nó kết thúc ở 100. Nó chỉ có thể đi lên.

::: figure fig:avg-cumulative {fig=m1-03-cumulative-curve-1475 width=1}
57 dòng của giấy chứng nhận, đo bằng một cột gel. Mỗi điểm nói phần nào của khối lượng nằm trong các mạch nhẹ hơn chỗ ấy. Những điểm đầu tiên thấp đến nỗi trông như nằm ngay trên trục.
:::

Chỉ với một ngón tay, bạn đọc được nhiều điều từ nó. Một nửa khối lượng nằm dưới $\log M = 4{,}47$, tức là khoảng 29 500 g/mol. Và 6,3 phần trăm khối lượng nằm trên $\log M = 5{,}16$, nơi các mạch có hơn 145 000 g/mol. Hãy nhớ con số 6,3 phần trăm này.

## Một dải là một hiệu {#sec:avg-strips}

Một đường cong đi lên từ 0 đến 100 có đủ mọi thông tin, nhưng nó trông không giống một đám đông. Để thấy đám đông, hãy lấy hiệu của hai dòng. Giữa $\log M = 4{,}400$ và $4{,}454$ đường cong leo lên một chút. Đoạn leo này là khối lượng của các mạch nằm *giữa* hai dòng (@fig:avg-strips). Đó là một dải.

::: figure fig:avg-strips {fig=m1-03-from-steps-to-strips width=1}
Đoạn leo giữa hai dòng trở thành diện tích của một dải. Bên trái là vài dòng của giấy chứng nhận, bên phải là các dải làm từ chúng. Tính từ bảng đo được.
:::

Nếu bạn chia đoạn leo cho bề rộng của dải, bạn được chiều cao của nó, và tất cả các dải gộp lại là hình vẽ của @fig:avg-curve. Bạn đã biết mẹo này từ @sec:are-one-strip: diện tích của một dải là một lượng, và mọi diện tích gộp lại là toàn bộ.

::: figure fig:avg-curve {fig=m1-03-curve-of-1475 width=1}
Quả chuông bị nghiêng. Mỗi dải có khối lượng nằm giữa hai dòng của giấy chứng nhận. Hai dấu cho thấy các trung bình của giấy chứng nhận. Không dấu nào đứng ở đỉnh đồi. Đo bằng một cột gel, các hiệu thì tính ra.
:::

Đó là một quả chuông, nhưng nó nghiêng, và cái thang giúp nó trông đẹp hơn. Hãy nhớ rằng trục là trục logarit. Dải ở tận cùng bên phải chứa những mạch nặng gấp một nghìn lần những mạch ở tận cùng bên trái. Trên một trục thường, ngọn đồi sẽ là một cái kim ở bên trái với một cái đuôi chạy ra ngoài trang giấy.

Đỉnh đồi nằm ở 26 700 g/mol. Trung bình số, 18 310, ở bên trái nó, còn trung bình khối, 53 070, ở xa bên phải.

## Hai tổng {#sec:avg-two-sums}

Phần còn lại là @eq:avg-from-shares, từng dòng một. Mỗi dải chiếm một phần $w_i$ của khối lượng. Các mạch của nó không có chung một khối lượng mol, nhưng chúng gần giống nhau, nên ta cho tất cả chúng khối lượng mol $M_i$ ở giữa dải. (Nghĩa là ở giữa của các logarit. Chỗ ấy thấp hơn giữa của các khối lượng mol một chút.) Khi đó

$$ M_\mathrm{w} = \sum_i w_i M_i , \qquad M_\mathrm{n} = \frac{1}{\sum_i w_i/M_i} . $$ {#eq:avg-strip-sums}

::: example ex:avg-one-strip (Một dải, từ đầu đến cuối)
Hãy lấy hai dòng $\log M = 4{,}292$ với 33,7 phần trăm và $\log M = 4{,}560$ với 58,3 phần trăm.

*Phần khối lượng.* $w = 0{,}583 - 0{,}337 = 0{,}246$. Một phần tư của toàn bộ khối lượng nằm trong dải này.

*Chỗ giữa.* $\log M = (4{,}292 + 4{,}560)/2 = 4{,}426$, vậy $M$ khoảng 26 700 g/mol.

*Nó góp gì cho trung bình khối.* $w M = 0{,}246 \times 26\,700 = 6560$ g/mol.

*Nó góp gì cho tổng các nghịch đảo.* $w/M = 0{,}246/26\,700 = 9{,}2 \times 10^{-6}$ mol/g.

Vậy mỗi dải là một dòng của một bảng, với hai kết quả, và hai trung bình ra từ hai tổng của hai cột.
:::

@fig:avg-eight-strips có bảng cho tám dải. Hãy đi qua nó thật chậm. Số lớn nhất của cột $wM$ đứng ở dòng *cuối cùng*, nơi chỉ có 6,3 phần trăm khối lượng. Nó góp hơn một phần ba của cả trung bình khối. Các số lớn nhất của cột $w/M$ đứng gần *đầu* bảng. Ở đó có rất nhiều mạch ngắn, và chúng làm cho trung bình số nhỏ.

::: figure fig:avg-eight-strips {fig=m1-03-table-of-eight-strips width=1}
Đường cong đo được, chia thành tám dải. Hai cột bên phải nhìn vào hai phía đối nhau của đám đông. Tính từ bảng của giấy chứng nhận.
:::

Hai tổng cho $M_\mathrm{n} = 15\,900$ và $M_\mathrm{w} = 55\,300$ g/mol. Giấy chứng nhận nói 18 310 và 53 070. Với tám dải thì như thế không tệ, mà cũng không tốt.

Nhiều dải hơn có giúp được không? Hãy tự cắt đường cong trong @fig:avg-cut.

::: figure fig:avg-cut {fig=m1-03-cut-into-strips interactive=cut-into-strips width=1}
Bạn chọn cắt đường cong thành bao nhiêu dải rộng bằng nhau, và cả hai trung bình được tính lại. Giữa các dòng của giấy chứng nhận, đường cong được coi là thẳng. Các dấu ở bên cạnh cho thấy các giá trị của giấy chứng nhận.
:::

Với 4 dải, trung bình khối là 56 500, với 8 dải là 51 600, và với 20 dải là 50 200. (Cái bảng cũng có 8 dải, nhưng dải cuối của nó rộng hơn các dải khác nhiều, và điều đó đã nâng trung bình khối của nó lên.) Sau đó nó hầu như không nhúc nhích nữa. Trung bình số leo từ 14 800 lên 16 700 rồi cũng đứng yên. Nhưng hãy xem chúng đứng yên ở đâu. *Không* phải ở các giá trị của giấy chứng nhận. Ngay cả với toàn bộ 56 dải bạn cũng được 16 800 và 50 000. Cả hai đều thấp hơn khoảng 6 đến 8 phần trăm.

## Đây có phải là một sai số? {#sec:avg-middle-or-edge}

Khi một con số không khớp, trước hết hãy xem bạn đã giả định điều gì. Ta đã đặt mọi mạch của một dải vào giữa dải. Nếu ta đặt chúng ở mép trên, hay ở mép dưới, thì sao? @fig:avg-middle-edge có câu trả lời.

::: figure fig:avg-middle-edge {fig=m1-03-middle-or-edge width=1}
Vẫn 56 dải ấy, cộng ba lần. Nếu mỗi dải được thay bằng mép dưới, bằng chỗ giữa hay bằng mép trên của nó, cả hai trung bình cùng dời đi. Vạch cho thấy giấy chứng nhận. Kết quả tính.
:::

Mép trên cho 17 900 và 53 000. Bây giờ đến phần thú vị. Trong bài báo năm 1972 có một câu rất dễ bị lướt qua. Các tác giả đã tính cả hai trung bình từ chính cái bảng in của họ, và họ được 17 900 và 52 900 [@ross1972]. Đó là mép trên, gần đến mức không thể đòi hơn. Vậy có vẻ như họ đã chọn cách đơn giản: mỗi dòng của bảng là một loại mạch, với khối lượng mol đứng trong dòng ấy. (Bài báo không nói thế. Đó là điều chúng tôi đoán từ các con số.)

Các giá trị của giấy chứng nhận được làm ra theo cách khác. Chúng là trung bình của mười hai lần chạy trên mười hai phần nhỏ, và mỗi lần chạy được cộng riêng, trước khi có một cái bảng nào. Vì thế tổng của bạn không trúng chúng, và vì thế bạn không cần lo. Bảng có các bậc, và mỗi bậc là một lời nói dối nhỏ về các mạch ở bên trong. Với những bậc rộng như thế này, lời nói dối đáng giá khoảng 6 phần trăm.

Giá trị nào là giá trị đúng? Ta có thể nói câu trả lời nào *không* tốt: câu trả lời có nhiều chữ số nhất. Nếu tổng của bạn cho 16 801 g/mol, thì hãy viết 17 000, và nói bạn đã cắt ra sao.

::: check chk:avg-one-strip
@fig:avg-check-strip cho bốn dòng của một giấy chứng nhận do chúng tôi đặt ra.

1. Phần nào của khối lượng nằm giữa dòng thứ hai và dòng thứ ba?
2. Dải này có khối lượng mol ở giữa là bao nhiêu?
3. Dải ở trên và dải ở dưới chứa phần khối lượng bằng nhau. Trong ba dải, dải nào góp nhiều nhất cho $1/M_\mathrm{n}$?
:::

::: figure fig:avg-check-strip {fig=m1-03-check-one-strip width=1}
Bốn dòng, ba dải. Các dòng do chúng tôi đặt ra, với những con số dễ.
:::
