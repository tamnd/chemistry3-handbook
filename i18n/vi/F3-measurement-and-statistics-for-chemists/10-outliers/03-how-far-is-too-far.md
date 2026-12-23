---
title: Xa bao nhiêu là quá xa?
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/03-how-far-is-too-far.md
source_hash: 3af8b81a
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều phòng thí nghiệm từng có một quy tắc như thế này: số đọc nào nằm xa trung bình hơn hai độ lệch chuẩn thì loại. Với hình chuông, cứ 100 số đọc chỉ có 5 số nằm xa đến thế, nên quy tắc nghe có vẻ cẩn thận. Bây giờ hãy nghĩ đến một bộ 24 số đọc tốt. Số nào trong đó cũng có cơ hội thành số nằm xa. Bao lâu thì có ít nhất một số nằm ngoài $2s$?

Trong 100 bộ thì có 72 bộ như thế. Chúng tôi cho máy tính bốc thật nhiều bộ 24 số đọc từ một hình chuông hoàn hảo, và đó là kết quả đếm được. Quy tắc ấy tìm ra một thủ phạm trong gần ba phần tư số bộ, mà chẳng có thủ phạm nào cả.

## Số nằm xa nhất trong nhiều số {#sec:odd-farthest}

Trong bộ nào cũng có một số đọc nằm xa trung bình nhất. Gọi khoảng cách của nó, đếm bằng độ lệch chuẩn, là $G$:
$$ G = \frac{|x_\text{xa} - \bar{x}|}{s}. $$ {#eq:odd-grubbs}
Khi không có gì sai thì $G$ lớn bao nhiêu? @fig:odd-farthest-of-n cho thấy điều đó với ba cỡ bộ số.

::: figure fig:odd-farthest-of-n {fig=f3-10-farthest-of-n width=1}
Số đọc nằm xa nhất ở xa đến đâu trong các bộ tốt, theo mô phỏng: 300 bộ gồm 5 số đọc, 300 bộ gồm 24 và 300 bộ gồm 100, mỗi bộ là một chấm. Dấu lớn là trung vị. Vạch ngắn là giới hạn mà cứ 100 bộ thì có 5 bộ vượt qua.
:::

Với năm số đọc, giữa đám đông nằm ở 1,4, với 24 số đọc thì ở 2,2, và với 100 thì ở 2,7. Bạn đọc càng nhiều số thì số xa nhất nằm càng xa. Điều này không có gì lạ. Ai mua nhiều vé số hơn thì trúng nhiều lần hơn. Vậy một quy tắc với con số cố định, hai hay ba, không thể đúng cho mọi bộ. Giới hạn phải lớn lên theo $N$.

## Phép thử Grubbs {#sec:odd-grubbs-test}

Năm 1950, nhà thống kê Frank Grubbs đã tính ra một giới hạn như thế, và [phép thử Grubbs]{.idx} dùng nó [@nistgrubbs]. Ý tưởng như sau. Giả sử mọi số đọc đều đến từ một hình chuông. Hãy tìm khoảng cách mà số đọc nằm xa nhất chỉ vượt qua trong 5 trên 100 bộ như vậy. Khoảng cách ấy là giới hạn cho $N$ này. Nếu $G$ của bạn lớn hơn thì hoặc bạn đã gặp một trong những bộ hiếm, hoặc giá trị nằm xa không thuộc về hình chuông. @fig:odd-limit-from-the-crowd tìm giới hạn cho 24 số đọc theo cách này.

::: figure fig:odd-limit-from-the-crowd {fig=f3-10-limit-from-the-crowd width=1}
Khoảng cách $G$ của số đọc nằm xa nhất trong 20 000 bộ mô phỏng, mỗi bộ 24 số đọc, tất cả từ một hình chuông. Chiều cao của cột là số bộ. Các cột sẫm nằm ngoài 2,80, và chúng chứa 5 trên 100 bộ. Mũi tên là $G$ của bột mì, tính trong @ex:odd-flour. Dữ liệu về bột mì: [@possolo2015, example E22].
:::

| $N$ | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 15 | 20 | 24 | 30 | 50 | 100 |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| giới hạn, 5 phần trăm | 1,154 | 1,481 | 1,715 | 1,887 | 2,020 | 2,127 | 2,290 | 2,548 | 2,708 | 2,802 | 2,908 | 3,128 | 3,384 |
| giới hạn, 1 phần trăm | 1,155 | 1,496 | 1,764 | 1,973 | 2,139 | 2,274 | 2,482 | 2,806 | 3,001 | 3,112 | 3,236 | 3,482 | 3,754 |

Chúng tôi tính các số này từ công thức mà NIST cho [@nistgrubbs],
$$ G_\text{giới hạn} = \frac{N-1}{\sqrt{N}}\sqrt{\frac{t^2}{N - 2 + t^2}}, $$ {#eq:odd-grubbs-limit}
trong đó $t$ lấy từ bảng Student với $N - 2$ bậc tự do. Khả năng của nó là 5 phần trăm chia đều cho $N$ số đọc và cho hai phía. Bảng tính biết số này: với $N$ ở ô A1, hãy viết `=T.INV.2T(0.05/A1; A1-2)`. Với 24 số đọc thì $t = 3{,}49$ và giới hạn là 2,80.

Một bảng in sẵn có thể cho các số nhỏ hơn. Khi đó nó chỉ hỏi về một phía, ví dụ chỉ hỏi giá trị *cao nhất* có quá cao không. Với tám số đọc, giới hạn ấy là 2,03, còn giới hạn của chúng ta cho cả hai phía là 2,13. Bạn chỉ được dùng bảng một phía nếu đã chọn phía trước khi thấy số liệu.

::: example ex:odd-flour (Hai phép thử cho bột mì)
28,95 và 5,28 có nằm quá xa không? @fig:odd-grubbs-line cho câu trả lời trong một hình.

**Số 28,95.** Cả 24 kết quả có trung bình 4,280 và $s = 5{,}297$. Vậy
$$ G = \frac{\qty{28.95}{} - \qty{4.280}{}}{\qty{5.297}{}} = \qty{4.66}{}. $$
Giới hạn cho 24 số đọc là 2,80. Giá trị này nằm ngoài giới hạn rất xa.

**Số 5,28.** Lấy 28,95 ra và tính lại. Trung bình của 23 số kia là 3,208, và $s = 0{,}687$. Vậy
$$ G = \frac{\qty{5.28}{} - \qty{3.208}{}}{\qty{0.687}{}} = \qty{3.02}{}. $$
Giới hạn cho 23 số đọc là 2,78. Vậy 5,28 cũng quá xa, nhưng ít hơn. Với giới hạn 1 phần trăm, tức 3,09, thì nó được ở lại.

**Rồi sao nữa?** Không có cả hai số ấy, số nằm xa nhất là 2,2, và nó chỉ cách trung bình 1,72 độ lệch chuẩn. Giới hạn cho 22 số là 2,76. Đám số đứng liền với nhau. Ở đây chúng tôi đi tiếp sau giá trị đầu tiên vì hình vẽ cho thấy hai giá trị ấy đứng lần lượt, cách xa nhau. Làm thành thói quen thì không tốt, và cuối mục này cho thấy vì sao.
:::

::: figure fig:odd-grubbs-line {fig=f3-10-grubbs-line width=0.95}
Giới hạn của phép thử cho các bộ từ 3 đến 100 số đọc, và ba phép thử của @ex:odd-flour. Phía trên các đường, số đọc nằm quá xa. Thang của $N$ tăng theo những lần bằng nhau. Dữ liệu: [@possolo2015, example E22].
:::

Với 28,95 thì không cần bảng. Với 5,28 thì cần, và kết quả tuỳ vào số phần trăm bạn chọn. Vậy hãy chọn trước khi nhìn. Một phép thử có giới hạn được chọn sau thì chỉ nói điều bạn muốn nó nói.

## 5 phần trăm nghĩa là gì {#sec:odd-five-percent}

Giới hạn được đặt sao cho trong 100 bộ tốt có 5 bộ vượt qua nó. Những bộ ấy mất đi một số đọc tốt. Nếu phòng thí nghiệm của bạn mỗi năm làm 200 bộ tốt và bỏ mọi số bị phép thử đánh dấu thì khoảng mười số đọc tốt đi vào thùng rác, số nào cũng kèm một tờ giấy chứng nhận của thống kê. Đó là cái giá, và nó không thể bằng 0.

Phép thử còn coi như có hình chuông. Một đám đông nghiêng về một phía, như những lần chờ tiếng tách trong @fig:sca-not-every-heap-is-a-bell, có một cái đuôi dài gồm những giá trị cao mà vẫn tốt. Ở đó phép thử lúc nào cũng đánh dấu những số đọc tốt. Hãy vẽ các chấm, và hỏi xem đám số không có giá trị nằm xa của nó trông có giống hình chuông không.

::: pitfall pit:odd-again-and-again (Thử, bỏ, rồi thử nữa)
Lấy một giá trị ra thì $s$ nhỏ đi. Bây giờ đến lượt giá trị kế tiếp trông xa, và cứ thế. Với quy tắc cố định $2s$, lặp lại cho đến khi không còn số nào nằm ngoài, các bộ mô phỏng gồm 24 số đọc tốt của chúng tôi mất trung bình 1,7 số đọc. Cứ 13 bộ thì có một bộ mất năm số trở lên. $s$ của phần còn lại nhỏ hơn mức đúng 16 phần trăm. Với giới hạn Grubbs, trò chơi này đỡ tốn hơn nhiều, vì trong 95 trên 100 bộ nó dừng ngay ở bước đầu. Nhưng NIST khuyên không nên làm một chuỗi như vậy [@nistoutliers]. Nếu có hai giá trị nằm xa, phép thử đầu tiên có thể im lặng, và chuỗi kết thúc trước khi bắt đầu. Khi có nhiều hơn một giá trị nằm xa thì có những phép thử khác, và trang của NIST nêu tên hai phép [@nistgrubbs].
:::

## Số này che số kia {#sec:odd-masking}

Bây giờ là một điều mà phép thử không thấy được. Đây là chín số đọc do chúng tôi đặt ra:

3,0; 3,1; 3,2; 3,2; 3,3; 3,3; 3,4; 3,5 và 5,0.

Trung bình là 3,44 và $s = 0{,}60$, nên $G = 2{,}58$. Giới hạn cho chín số là 2,22. Số 5,0 bị loại. Bây giờ có thêm số đọc thứ mười, và nó cũng là 5,0. Bạn sẽ nghĩ rằng bằng chứng về một chuyện không ổn đã mạnh lên. Trung bình tăng lên 3,60 và $s$ lên 0,75. Bây giờ $G = (5{,}0 - 3{,}60)/0{,}75 = 1{,}86$, mà giới hạn cho mười số là 2,29. Phép thử chẳng tìm thấy gì cả (@fig:odd-one-hides-another).

::: figure fig:odd-one-hides-another {fig=f3-10-one-hides-another width=1 interactive=one-hides-another}
Tám số đọc trong một đám, số thứ chín ở 5,0, và số thứ mười. Trên: số thứ mười là 3,6, và 5,0 nằm ngoài giới hạn. Dưới: số thứ mười cũng là 5,0, và giới hạn đã dời ra ngoài cả hai số. Vùng xám đi từ trung bình đến giới hạn ở mỗi phía. Mọi con số đều do chúng tôi đặt ra.
:::

Mỗi giá trị nằm xa kéo trung bình về phía mình và làm $s$ lớn lên, và như thế nó che cho giá trị kia. Các nhà thống kê gọi đó là [che khuất]{.idx}. Phép thử Grubbs được làm ra cho một giá trị nằm xa. Có hai giá trị ở cùng một phía thì nó có thể không thấy gì. NIST cũng cảnh báo như vậy [@nistoutliers].

Trung vị và MAD thì không bị lừa. Với mười số đọc này, trung vị là 3,3 và 1,4826 MAD là 0,22, nên cả hai giá trị nằm xa đều ở cách gần tám bề rộng. Vậy đây là công cụ tốt hơn cho cái nhìn đầu tiên vào một bộ số mới. Hãy đếm khoảng cách đến trung vị theo đơn vị 1,4826 MAD, và xem lại mọi số đọc nằm xa hơn 3,5 đơn vị như thế [@nistoutliers]. Ở bột mì, cách này đánh dấu 28,95 và cả 5,28, số nằm cách 3,6 đơn vị. Dấu ấy là lời nhắc đi tìm nguyên nhân. Nó không có số phần trăm chính xác như giới hạn Grubbs.

::: check chk:how-far-is-too-far
1. Năm thể tích chuẩn độ: 20,12; 20,15; 20,10; 20,14 và 20,42 mL. Tính $G$ của số cuối và so với giới hạn.
2. Vì sao giới hạn cho 100 số đọc lớn hơn giới hạn cho 10 số?
3. Một bộ 12 số đọc có $G = 1{,}9$. Điều đó có chứng minh rằng cả 12 đều tốt không?
4. Một phương pháp cho kết quả thành hai đám, vì hai nhà hoá học đọc thang theo hai cách khác nhau. Phép thử Grubbs nói gì về chuyện này?
:::

Hãy nhìn lại cột đầu tiên của bảng. Với ba số đọc, giới hạn là 1,154 ở mức 5 phần trăm và 1,155 ở mức 1 phần trăm. Vì sao hai số gần như trùng nhau? Và vì sao các giới hạn này nhỏ như vậy? Có một bức tường ở phía sau chúng.
