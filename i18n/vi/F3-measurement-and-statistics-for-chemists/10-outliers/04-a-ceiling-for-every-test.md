---
title: Phép thử nào cũng có một cái trần
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/04-a-ceiling-for-every-test.md
source_hash: 523a2366
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn chuẩn độ ba lần và được 20,10; 20,10 và 25,00 mL. Giá trị cuối thật vô lí. Hãy tính khoảng cách từ nó đến trung bình, theo đơn vị $s$. Trung bình là 21,73, $s = 2{,}83$, nên $G = 3{,}27/2{,}83 = 1{,}155$.

Chỉ 1,155 thôi sao? Hãy thử 250 mL thay cho 25. Trung bình là 96,7, $s = 132{,}7$, và $G$ lại là 1,155. Số đọc thứ ba có nằm trên Mặt Trăng thì nó cũng không ra xa hơn. @fig:odd-three-readings cho thấy vì sao.

::: figure fig:odd-three-readings {fig=f3-10-three-readings width=0.95}
Hai số đọc bằng nhau và số thứ ba đi ra xa. Trung bình đi theo nó, và $s$, tức độ dài của thanh, cũng lớn lên theo nó. Số đọc thứ ba lúc nào cũng cách trung bình 1,155 thanh.
:::

Số đọc nằm xa gây ra hai việc cùng một lúc. Nó đi xa khỏi trung bình, và nó kéo dài cây thước mà bạn dùng để đo, vì $s$ được làm từ chính các số đọc ấy. Hai việc này bù trừ nhau.

## Cái trần nằm ở đâu {#sec:odd-ceiling}

::: derivation der:odd-ceiling (Không số đọc nào có thể xa hơn thế)
Lấy $N$ số đọc không phải tất cả đều bằng nhau. Vậy có ít nhất hai số, và $s$ khác 0. Một số đọc, số nằm xa, cách trung bình của tất cả một khoảng $d$.

1. Các khoảng cách đến trung bình cộng lại bằng 0, nên $N - 1$ số đọc kia cộng lại nằm về phía ngược lại một khoảng $d$. Tính trung bình, mỗi số cách trung bình $d/(N-1)$.
2. Ta muốn $s$ nhỏ hết mức. Số nằm xa góp $d^2$ vào tổng bình phương, dù các số kia thế nào. Các số kia góp ít nhất khi chúng đều bằng nhau, vì chúng càng tản ra thì chỉ càng thêm bình phương. Khi đó chúng góp $(N-1)\left(\dfrac{d}{N-1}\right)^2 = \dfrac{d^2}{N-1}$.
3. Vậy tổng bình phương ít nhất là $d^2 + \dfrac{d^2}{N-1} = \dfrac{d^2 N}{N-1}$.
4. Chia cho $N - 1$ rồi lấy căn. Vậy $s$ ít nhất là $\dfrac{d\sqrt{N}}{N-1}$.
5. Khi đó khoảng cách theo đơn vị $s$ nhiều nhất là
$$ G \le \frac{N-1}{\sqrt{N}}. $$ {#eq:odd-ceiling}
Độ lớn của $d$ đã biến mất.
:::

::: lean der:odd-ceiling
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:odd-ceiling cho mọi số lượng số đọc không phải tất cả đều bằng nhau. Nó cũng kiểm tra trường hợp ít nhất ở bước 2. Khi mọi số đọc trừ một số đều bằng nhau thì số ấy nằm đúng ở trần, dù gần hay xa.
:::

@fig:odd-ceiling-balance cho thấy trường hợp ít nhất với năm số đọc: $s$ ít nhất là $d\sqrt{5}/4 = 0{,}56\,d$, và $G$ nhiều nhất là 1,79.

::: figure fig:odd-ceiling-balance {fig=f3-10-ceiling-balance width=1}
Bước 1 và 2 cho năm số đọc. Trung bình là điểm thăng bằng. Một số đọc ở khoảng cách $d$ bên phải cần bốn số ở $d/4$ bên trái. Các hình vuông cho thấy mỗi số đọc góp bao nhiêu vào tổng: một hình vuông lớn và bốn hình nhỏ.
:::

Đây là một số cái trần, $(N-1)/\sqrt{N}$:

| $N$ | 3 | 4 | 5 | 6 | 8 | 10 | 11 | 24 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| trần | 1,155 | 1,500 | 1,789 | 2,041 | 2,475 | 2,846 | 3,015 | 4,695 | 9,900 |

Hãy đọc bảng này và nhớ đến một quy tắc hay gặp: "Một số đọc là bất thường nếu nó nằm xa trung bình hơn ba độ lệch chuẩn." Với mười số đọc trở xuống, chuyện đó không bao giờ xảy ra được. Quy tắc nghe nghiêm ngặt, mà trong một bộ nhỏ thì nó ngủ. Với quy tắc hai độ lệch chuẩn, điều này cũng đúng cho đến năm số đọc. Nếu bạn muốn dùng một số cố định lần $s$, thì $s$ phải đến từ nơi khác, từ nhiều lần làm trước đây của phương pháp. @fig:odd-ceiling vẽ cái trần cùng với giới hạn của phép thử Grubbs.

::: figure fig:odd-ceiling {fig=f3-10-ceiling width=1}
Cái trần $(N-1)/\sqrt{N}$ và giới hạn Grubbs ở mức 5 phần trăm. Giữa hai đường là khoảng trống để phép thử có thể tìm thấy một điều gì đó. Với ba số đọc, nó mỏng như sợi tóc.
:::

Số 28,95 của bột mì nằm sát trần của nó. Nó có $G = 4{,}66$, mà 24 số đọc cho phép nhiều nhất là 4,695. Đặt 289,5 vào chỗ ấy thì $G$ lên đến 4,694. Vậy một $G$ lớn nói *rằng* một giá trị nằm xa, và hầu như không nói *xa bao nhiêu*. Trung vị và MAD thì nói được. Với chúng, 28,95 nằm cách 49 bề rộng, còn 289,5 nằm cách 544 bề rộng.

## Ba số đọc {#sec:odd-three}

Trong một ngày của nhà hoá học, ba số đọc là chuyện thường. Ở đây khoảng trống giữa giới hạn, 1,1543, và trần, 1,1547, là 0,0004. Ba số đọc phải trông thế nào thì mới rơi vào đó?

::: example ex:odd-thirty-three (Số thứ ba phải xa bao nhiêu?)
Hai thể tích chuẩn độ nằm sát nhau, cách nhau $g$. Số thứ ba cách điểm giữa của cặp ấy một khoảng $L$. Khi nào phép thử Grubbs đánh dấu nó?

Trung bình của ba số cách điểm giữa của cặp $L/3$, nên số đọc thứ ba cách trung bình $\frac{2}{3}L$. Tổng bình phương có hai phần. Cặp số góp $g^2/2$ quanh điểm giữa của chính nó, còn khoảng cách giữa cặp và số thứ ba góp $\frac{2}{3}L^2$. Vậy
$$ s^2 = \frac{g^2}{4} + \frac{L^2}{3}, \qquad G = \frac{2L/3}{\sqrt{g^2/4 + L^2/3}}. $$
Cho $G$ bằng giới hạn rồi giải ra $L$. Kết quả là $L = 33\,g$.

Nếu cặp số khác nhau 0,02 mL thì thể tích thứ ba phải cách nó 0,66 mL phép thử mới lên tiếng. Nhà hoá học nào cũng thấy điều này mà không cần phép thử. @fig:odd-thirty-three vẽ một cặp như thế và hai chỗ cho thể tích thứ ba, tất cả đúng tỉ lệ.
:::

::: figure fig:odd-thirty-three {fig=f3-10-thirty-three width=1}
Các thể tích chuẩn độ, vẽ đúng tỉ lệ. Cặp bên trái khác nhau 0,02 mL. Thể tích thứ ba ở 24,31 mL (vòng tròn rỗng) trông lạ bên cạnh cặp ấy, mà phép thử không đánh dấu nó. Phép thử bắt đầu đánh dấu ở 24,79 mL, cách 33 lần $g$.
:::

::: pitfall pit:odd-equal-pair (Hai số đọc giống hệt nhau)
Bây giờ lấy 20,10; 20,10 và 20,12 mL. Hai số đầu cách nhau 0, nên $G$ nằm ở trần, 1,1547, tức là trên giới hạn. Phép thử gọi 20,12 là giá trị bất thường, dù nó chỉ cách 0,02 mL. Lỗi nằm ở việc làm tròn. Khoảng cách thật giữa hai số đầu khác 0, mà phép thử không biết điều đó. Khi hai trong ba số đọc bằng nhau đến chữ số cuối, phép thử Grubbs không có nghĩa gì.
:::

Vậy với ba số đọc, bạn không thể dùng tính toán để biết một số có sai không. Bạn có thể tìm nguyên nhân. Hoặc bạn có thể đọc thêm. Trong một bộ sáu hay tám số, một giá trị nằm xa thì ai cũng thấy.

::: check chk:a-ceiling-for-every-test
1. $G$ lớn nhất mà bốn số đọc có thể có là bao nhiêu? Bốn số ấy trông thế nào?
2. Một chương trình tô đỏ mọi giá trị nằm ngoài $3s$. Một học sinh có tám kết quả, một kết quả lớn gấp mười lần, mà không có gì màu đỏ. Chương trình có hỏng không?
3. Vì sao cái trần của $G$ không còn đúng khi $s$ được lấy từ 200 lần làm trước đây?
:::

Nhiều người gặp ba số đọc thì dùng một quy tắc khác, không cần phép thử nào và không cần bảng nào: lấy hai số hợp nhau. Đó là câu hỏi ở đầu chương này. Lời đoán của bạn đáng giá đến đâu?
