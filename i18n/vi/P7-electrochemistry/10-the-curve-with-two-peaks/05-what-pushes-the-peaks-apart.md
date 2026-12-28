---
title: Cái gì đẩy hai đỉnh ra xa nhau
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/05-what-pushes-the-peaks-apart.md
source_hash: 8b367ef0
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai đỉnh của cobalt cách nhau 71 đến 96 mV chứ không phải 57. Có ba thứ làm con vịt biến dạng. Hai thứ đẩy hai đỉnh ra xa nhau, và một thứ nâng đường cong lên.

## Điện trở làm con vịt nghiêng {#sec:duk-resistance}

Dụng cụ đọc điện thế của đĩa so với đầu mút của điện cực so sánh. Giữa hai chỗ ấy là chất lỏng, và dòng điện chạy qua nó. Vậy một phần điện áp mất dọc đường, và phần ấy bằng dòng điện nhân với điện trở.

::: figure fig:duk-resistance-leans-the-duck {fig=p7-10-resistance-leans-the-duck width=1}
Một cặp nhanh khi không có điện trở (nét đứt) và khi có 300 ôm (nét liền), với đỉnh 0,1 mA. Chỗ nào dòng điện lớn thì điểm ở đó bị dời đi xa. Đỉnh thứ nhất dời sang phải, đỉnh thứ hai dời sang trái. Hình tính ra.
:::

::: example ex:duk-resistance (Hai trăm ôm)
Một cặp nhanh có một electron cho đỉnh 0,10 mA. Giữa đĩa và đầu mút có 200 ôm. Hai đỉnh cách nhau bao xa?

*Đỉnh thứ nhất.* $0{,}10\ \text{mA} \times 200\ \text{ohm} = 20$ mV. Kim loại chậm hơn con số dụng cụ chỉ 20 mV. Vậy đỉnh có vẻ đến muộn 20 mV.

*Đỉnh thứ hai.* Ở đây nó đo từ số 0, nên dòng điện của nó khoảng 0,07 đến 0,075 mA. Đó là 15 mV về phía bên kia.

*Tổng.* $58 + 20 + 15 = 93$ mV.

*So sánh.* Phép tính đầy đủ cho 103 mV. Tổng đơn giản quá nhỏ, vì ở kim loại, tốc độ quét không còn đều nữa: trong lúc dòng điện leo lên, kim loại nhận được ít hơn tốc độ của dụng cụ, và đỉnh trở nên rộng và bẹt.
:::

Điện trở có dấu hiệu riêng: độ dời tăng theo *dòng điện*. Lấy ít chất phản ứng hơn, một cái đĩa nhỏ hơn hoặc quét chậm hơn, và nó co lại. Các dụng cụ tốt đo điện trở rồi bù phần điện áp đã mất. Người ta đã làm thế với các đường cong cobalt [@sheng2024]. Nhưng không bao giờ biết được còn sót lại bao nhiêu.

## Dòng điện không có phản ứng {#sec:duk-filling}

Kim loại và các ion đứng trước nó tạo thành một [[double-layer>|lớp điện kép]]. Nó giữ điện tích, như hai bản kim loại. Muốn đổi điện thế, bạn phải nạp cho nó, và việc nạp ấy là một dòng điện dù chẳng có gì phản ứng.

::: derivation der:duk-filling-current (Dòng nạp) {lean="none: một phép lấy đạo hàm"}
*Điện tích.* Một mét vuông của lớp giữ một điện tích tăng theo điện thế. Khi điện thế đổi $\mathrm{d}E$, nó nhận thêm $C_\mathrm{d}\,\mathrm{d}E$. Con số $C_\mathrm{d}$ là [[double-layer-capacitance>|điện dung của lớp điện kép]], với một kim loại nhẵn thường là vài chục µF cho mỗi cm². Ở đây ta coi nó là hằng số.

*Theo thời gian.* Chia cho thời gian $\mathrm{d}t$. Mỗi giây điện thế đổi $v$, nên
$$ j_\mathrm{fill} = C_\mathrm{d}\,v. $$ {#eq:duk-filling}

*Trên lượt về*, điện thế giảm, và cùng dòng điện ấy chạy theo chiều ngược lại.
:::

Vậy dòng nạp nâng lượt đi lên và hạ lượt về xuống. Nó làm đường cong há ra như cái miệng, ngay cả ở chỗ không có chất nào phản ứng.

::: figure fig:duk-filling-lifts-the-duck {fig=p7-10-filling-lifts-the-duck width=1}
Hai đường cong ở 5 V/s, có dòng nạp 0,10 mA/cm² (nét liền) và không có nó (nét đứt). Bên trái: 1 mmol/L chất phản ứng. Bên phải: ít hơn mười lần. Dòng nạp ở hai bên như nhau, còn con vịt thì không. Tính với 20 µF/cm².
:::

Hãy so xem hai thứ tăng thế nào. Đỉnh đi theo *căn bậc hai* của tốc độ. Dòng nạp đi theo *tốc độ*. Vậy ở tốc độ cao, dòng nạp thắng:

| tốc độ quét, V/s | đỉnh cho 1 mmol/L, µA/cm² | dòng nạp, µA/cm² | dòng nạp so với đỉnh |
| ------ | ------ | ------ | ------ |
| 0,1 | 225 | 2 | 1 phần trăm |
| 1 | 711 | 20 | 3 phần trăm |
| 5 | 1590 | 100 | 6 phần trăm |
| 100 | 7110 | 2000 | 28 phần trăm |

::: example ex:duk-filling (Dòng nạp của cái đĩa cobalt)
Trong các đường cong cobalt, đã có một dòng điện trước khi cặp bắt đầu phản ứng. Ở −1,05 V, nó là 0,89 µA với 0,20 V/s, và 4,87 µA với 2,0 V/s. Đó có phải là dòng nạp không?

*Thử.* Dòng nạp tăng theo tốc độ, nên nó phải lớn gấp 10 lần. Nó chỉ lớn gấp 5,5 lần. Vậy có hai phần, một phần tăng theo tốc độ và một phần không.

*Tách ra.* Dòng điện tăng 3,98 µA khi tốc độ tăng 1,8 V/s. Điều này cho $3{,}98/1{,}8 = 2{,}2$ µF cho cái đĩa, và $2{,}2/0{,}0707 = 31$ µF/cm².

*Phần kia.* $0{,}89 - 2{,}2\times0{,}20 = 0{,}45$ µA không phụ thuộc vào tốc độ. Đó có thể là vết của một chất khác phản ứng chậm.

*Kết quả.* 31 µF/cm² là độ lớn thường gặp của một lớp điện kép. Bốn đường cong ở giữa không nằm hết trên đường thẳng này; chúng lệch khỏi nó đến 0,4 µA. Vậy hãy hiểu con số ấy là "khoảng 30".
:::

## Một electron không nhanh {#sec:duk-slow}

Ở Chương 7, ta đã gặp những cặp mà electron bước qua chậm. Khi ấy kim loại không giữ được sự cân bằng mà ta đã giả định. Muốn có cùng dòng điện, nó cần đẩy thêm, tức là một [[overpotential>|quá thế]]. Đỉnh thứ nhất đến muộn hơn, đỉnh thứ hai cũng thế, mỗi đỉnh về phía của mình.

Muộn bao nhiêu thì tuỳ một cuộc đua. Việc bước qua có một hằng số tốc độ $k$, đo bằng mét trong một giây; @def:btv-exchange-current là hằng số ấy nhân với $zFc$. Việc tự đi cũng có tốc độ. Trong thời gian $\tau$ của một nấc điện thế, nó đi được $\sqrt{D\tau}$, nên tốc độ của nó là $\sqrt{D/\tau} = \sqrt{zFvD/(RT)}$. Ta so hai tốc độ:
$$ \Lambda = \frac{k}{\sqrt{zFvD/(RT)}}. $$ {#eq:duk-race}

| $\Lambda$ | khoảng cách, mV | độ cao của đỉnh thứ nhất so với cặp nhanh |
| ------ | ------ | ------ |
| 10 | 62 | 0,99 |
| 5 | 67 | 0,98 |
| 3 | 72 | |
| 2 | 80 | 0,95 |
| 1 | 100 | 0,91 |
| 0,5 | 133 | |
| 0,1 | 271 | 0,80 |

::: figure fig:duk-slow-electron {fig=p7-10-slow-electron width=1}
Cùng một cặp với ba cách bước qua khác nhau. Nhanh (nét đứt), $\Lambda = 1$, và $\Lambda = 0{,}1$. Hai đỉnh rời xa nhau, thấp đi và rộng ra. Tính cho một electron và một ngọn đồi đối xứng.
:::

Hãy nhìn @eq:duk-race: trong đó có *tốc độ quét*. Vậy "nhanh" không phải là tính chất của riêng cặp ấy. Một cặp có thể nhanh ở 0,1 V/s và chậm ở 100 V/s. Xoay núm vặn đủ mạnh thì electron nào cũng đến muộn. Người ta đo $k$ đúng bằng cách này: quét mỗi lúc một nhanh cho đến khi hai đỉnh dời đi, rồi đọc $\Lambda$ từ khoảng cách.

## Phân biệt chúng {#sec:duk-tell-apart}

Khoảng cách của cobalt tăng từ 71 lên 96 mV. Đó là một electron chậm, hay là phần điện trở mà dụng cụ chưa bù hết? Chúng tôi đã tính cả hai.

::: figure fig:duk-two-stories {fig=p7-10-two-stories width=1}
Bên trái: sáu khoảng cách đo được và hai đường tính ra, một đường cho electron chậm có $k = 0{,}020$ cm/s, một đường cho electron nhanh có điện trở 300 ôm. Cả hai đều khớp. Bên phải: vẫn hai câu chuyện ấy, với chất phản ứng ít hơn mười lần. Bây giờ chúng tách nhau. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data]; hai đường là của chúng tôi.
:::

Ở bên trái, hai đường chênh nhau chưa đến nửa milivôn. Chỉ với sáu con số này thì không ai chọn được. *Một đường cong khớp vẫn chưa phải là một lời giải thích.*

Nhưng hai câu chuyện không giống nhau. Điện trở cần có dòng điện. Với chất phản ứng ít hơn mười lần, dòng điện nhỏ đi mười lần, và điện áp mất cũng thế. Các khoảng cách sẽ trở về giữa 59 và 62 mV. Một electron chậm thì không hỏi xung quanh có bao nhiêu electron khác. Các khoảng cách của nó sẽ ở lại 71 đến 96 mV. Vậy chỉ cần đo thêm một lần là rõ. Phép đo ấy không có trong các tệp chúng tôi có. Các tác giả gọi cặp này là "gần thuận nghịch, nếu không phải thuận nghịch hoàn toàn" [@sheng2024]. Câu ấy để ngỏ cho cả hai.

Đây là một kế hoạch ngắn cho mọi con vịt quá rộng:

1. Lấy chất phản ứng ít hơn mười lần. Khoảng cách có co lại không? Nếu có thì đó là *điện trở*.
2. Quét chậm hơn. Khoảng cách có xuống đến 57 mV không? Lí do nào cũng cho điều ấy, nhưng nó nói cho bạn biết ở đâu thì gọi cặp là nhanh được.
3. Lấy một cặp đã biết là nhanh, chẳng hạn ferrocene, trong cùng bình ấy. Nếu hai đỉnh của nó cũng xa nhau quá thì hãy xem lại cái bình chứ đừng xem chất của bạn.
4. Ghi một đường cong không có chất phản ứng. Cái bạn thấy lúc ấy là *dòng nạp*, và bạn được phép trừ nó đi.

::: figure fig:duk-check-which-reason {fig=p7-10-check-which-reason width=1}
Cho câu 3. Ba cặp, mỗi cặp ba phép đo. Các con số do chúng tôi đặt ra.
:::

::: check chk:what-pushes-the-peaks-apart
1. Một bình có 150 ôm giữa đĩa và đầu mút. Đỉnh thứ nhất cao 40 µA. Nó dời đi bao nhiêu milivôn?
2. Bạn quét nhanh gấp 100 lần. Đỉnh tăng mấy lần, và dòng nạp tăng mấy lần?
3. Hãy nhìn @fig:duk-check-which-reason. Cặp nào có điện trở, cặp nào có electron chậm, và cặp nào chủ yếu có dòng nạp?
4. Một cặp có $\Lambda = 5$ ở 0,1 V/s. Ở tốc độ nào thì $\Lambda = 1$?
:::
