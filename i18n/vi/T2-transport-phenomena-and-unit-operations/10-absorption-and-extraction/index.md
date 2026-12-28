---
title: Hấp thụ và chiết
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/index.md
source_hash: 480b9feb
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:abx-opening-tower-of-rings {fig=t2-10-opening-tower-of-rings width=1}
Một cái tháp cắt đôi. Bên trong đầy những cái vòng nhỏ. Nước chảy xuống trên chúng, và khí leo lên giữa chúng. Ở dưới, khí có 40 phần trăm carbon dioxide. Ở trên cùng còn 2 phần trăm.
:::

Hãy mở một chai nước có ga và để nó trên bàn qua đêm. Sáng ra uống thấy nhạt. Khí đã đi vào không khí, và chẳng ai phải đẩy nó.

Làm sao cho khí đi theo chiều ngược lại, từ không khí vào nước?

Cái tháp trong @fig:abx-opening-tower-of-rings làm việc ấy suốt ngày. Nó đứng sau một trang trại, nơi vi khuẩn làm ra khí sinh học từ phân và rơm. Khí này là methane trộn với 40 phần trăm carbon dioxide, thứ không cháy. Nước mang carbon dioxide đi. Hãy tìm những cái tầng mà bạn đã biết từ Chương 8, và bạn sẽ không thấy tầng nào. Không có mâm, không có bậc, cũng không có chỗ nào để khí và nước đứng yên với nhau. Chỉ có những cái vòng, và chúng ướt.

::: figure fig:abx-three-views-packing {fig=t2-10-three-views-packing width=1}
Cái tháp dưới ba góc nhìn. Những cái vòng mà bạn thấy, màng nước có khí ở bên cạnh, và hai đường phân bố từ đáy lên đỉnh. Các phân tử là bịa ra, còn hai đường thì do tính ra.
:::

Vậy một cái tháp như thế phải cao bao nhiêu? Bạn không đếm được những tầng không có. Trong chương này, bạn chẻ câu hỏi làm đôi. Trước hết: *một phân tử cần bao nhiêu cơ hội?* Đó là câu hỏi về cân bằng, và bạn trả lời được bằng một đường thẳng và một đường cong. Rồi đến: *một cơ hội cao mấy mét?* Đó là câu hỏi về tốc độ, và hai lớp màng của Chương 4 trả lời nó.

::: figure fig:abx-look-here-first {fig=t2-10-look-here-first width=1}
Hãy nhìn vào đây trước. Tháp nào trong chương này cũng là một cái hộp có bốn dòng. Khí vào ở dưới và ra ở trên, còn chất lỏng đi ngược lại.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ đường làm việc của một phép rửa khí, và nói các phân tử đi theo chiều nào;
- tìm lượng chất lỏng ít nhất làm được việc;
- đếm số bậc của một phép rửa, bằng công thức hoặc trên giản đồ;
- đổi cơ hội ra mét, và tính chiều cao của một cái tháp không có mâm;
- nói khí hay chất lỏng là bên giữ lại, và khi ấy cái gì giúp được;
- so sánh các dung môi bằng bốn câu hỏi;
- nói vì sao một cái tháp không nhận được mọi lưu lượng.

## Bạn đã sẵn sàng chưa?

1. Áo và nước đi qua ba cái chậu theo hai chiều ngược nhau. Cứ một thể tích ở lại trong áo thì có hai thể tích nước đi đến. Bao nhiêu phần xà phòng đi ra theo cái áo?
2. Một chất khí có tỉ số hoà tan $s$ = 100. Nước cân bằng với một chất khí có 0,02 mol/m³. Nước có bao nhiêu?
3. Một bức tường có hai lớp với trở lực 50 và 7. Bạn bỏ lớp thứ hai đi thì mật độ dòng tăng bao nhiêu phần trăm?

Đây là câu trả lời. Ở câu 1 là $1/(1+2+4+8)$, tức 6,7 phần trăm. Ở câu 2, nước có 2 mol/m³. Ở câu 3, mật độ dòng tăng 57/50 lần, tức là thêm 14 phần trăm. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Bậc và đường.** Trong một bậc cân bằng, hai dòng đi ra đồng ý với nhau (@def:eqs-equilibrium-stage). Phép cân bằng quanh một đầu tháp là một đường thẳng, đường làm việc (@thm:eqs-operating-line). Ở khoảng giữa hai tầng, bạn nằm trên đường thẳng, còn trên một tầng thì bạn nằm trên đường cong.

> **Ngược chiều.** Nước sạch nhất gặp cái áo sạch nhất. Khi cứ một thể tích trong áo có $r$ thể tích nước, $n$ cái chậu để lại phần $1/(1 + r + \dots + r^n)$ (@thm:eqs-counter-wash).

> **Hai lớp màng.** Trên đường vào nước, khí đi qua một màng khí đứng yên và một màng nước đứng yên. Hai trở lực cộng lại. Ở mặt phân cách, nồng độ nhảy một bước bằng tỉ số hoà tan $s$ (@thm:mfx-two-films). Định luật Henry nói rằng $s$ không phụ thuộc vào lượng khí, miễn là lượng ấy còn ít (@law:mix-henry).

> **Con số $k$.** Với một dòng chảy, bạn không biết màng đứng yên dày bao nhiêu. Vì thế người ta đo mật độ dòng rồi chia cho độ chênh nồng độ. Kết quả là hệ số truyền khối $k$, tính bằng m/s (@def:cnv-mass-transfer-coefficient). Bạn có thể đọc nó như một tốc độ, và $1/k$ là một trở lực.

## Chương này đứng ở đâu

Chương 8 đã tìm ra bậc và đường làm việc. Chương 9 dùng chúng cho những hỗn hợp đang sôi, nơi nhiệt đẩy hơi đi lên và hơi quay về thành chất lỏng. Ở đây không có gì sôi. Một chất thứ hai từ ngoài đi vào, gọi là *dung môi*, và nó mang một thứ đi theo. Vì thế có một câu hỏi mới: sau đó bạn làm gì với dung môi? Và có một công cụ mới: một cái tháp mà bạn đếm bằng mét. Tập F2 đã lấy một chất màu ra khỏi nước bằng một chất lỏng thứ hai, một lần và bằng tay (@def:dis-extraction). Ở đây, cũng việc ấy chạy mãi không dừng.

## Dự đoán

Một cái tháp 4 m rửa một chất khí mà nước giữ rất chặt. Nước lấy đi 95 phần trăm, và 5 phần trăm đi tiếp. Một quy định mới chỉ cho 0,25 phần trăm đi tiếp. Tháp phải cao bao nhiêu?

- 4,2 m
- 8 m
- 16 m
- 80 m

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:abx-each-nine, và ở đó còn có một chất khí mà với nó câu trả lời lại khác.
