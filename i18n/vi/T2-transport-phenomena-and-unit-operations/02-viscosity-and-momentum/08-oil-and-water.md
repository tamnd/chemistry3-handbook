---
title: Nước ấm loãng đi như thế nào
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/08-oil-and-water.md
source_hash: bbd0553a
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều thứ trong hoá học đi theo $\mathrm e^{-E/RT}$. Nếu độ dễ chảy, $1/\eta$, cũng thế thì logarit của độ nhớt theo $1/T$ sẽ là đường thẳng đi lên về bên phải. Ý tưởng đằng sau là cái lồng ở @sec:vsc-warm. Một phân tử cần năng lượng $E$ để lách ra giữa các phân tử bên cạnh, và hơi ấm giúp nó. Với nước thì có đúng không?

::: lab lab:vsc-oil-and-water (Một đường gần như thẳng) {kind=data data=T2/water-viscosity}

**Các con số.** Đây là độ nhớt của nước lỏng, từ một phương trình khớp với rất nhiều số đo. Nó đúng đến 1 % [@iapws2011]. Trong tệp của bài này, cứ 5 °C có một hàng.

| $t$, °C | 0 | 20 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1000/T$, 1/K | 3,661 | 3,411 | 3,193 | 3,002 | 2,832 | 2,680 |
| $\eta$, mPa s | 1,792 | 1,002 | 0,653 | 0,466 | 0,354 | 0,282 |
| $\ln(\eta/\text{mPa s})$ | 0,583 | 0,002 | −0,427 | −0,764 | −1,038 | −1,267 |

**Việc của bạn.**

1. Vẽ $\ln\eta$ theo $1000/T$. Trông có thẳng không? Hãy trả lời trước khi làm tiếp.
2. Kẻ đường thẳng qua điểm đầu và điểm cuối. Tính độ dốc của nó, rồi từ đó tính năng lượng $E = R\times\text{độ dốc}$, theo kJ/mol, với $R = 8{,}314$ J/(mol K).
3. Bây giờ vẽ *phần còn dư*: điểm trừ đi đường thẳng, cho từng cột. Hãy chọn thang sao cho mỗi nấc 0,05 là 1 cm.
4. Các điểm còn dư có nhảy lên nhảy xuống, như sai số của phép đo không? Hay chúng có một hình dạng?
5. Tính $E$ chỉ từ hai cột đầu, rồi chỉ từ hai cột cuối.
6. Giả sử có người chỉ đo ở 0 và 20 °C. Đường thẳng sẽ đoán bao nhiêu cho 100 °C? Nó sai đến đâu?
7. Si-rô 60 % đường có 237; 58,9 và 21,2 mPa s ở 0; 20 và 40 °C [@nbs440]. Tính $E$ của nó từ 0 đến 20 °C và từ 20 đến 40 °C.

:::

## Các con số nói gì {#sec:vsc-warm-answer}

Hãy che phần này lại cho đến khi bạn có hình vẽ của riêng mình.

Nhìn bằng mắt thì đồ thị gần như thẳng. Độ dốc của đường qua hai đầu là 1886 K, và cho 15,7 kJ/mol. Nhưng phần còn dư không phải chỗ nào cũng là 0. Các số là 0; −0,11; −0,13; −0,10; −0,06 và 0. Đó là một chỗ võng trơn tru, không phải nhảy lung tung. Ở giữa, đường thẳng sai 13 %, gấp mười ba lần sai số của các con số. Vậy với nước, đường thẳng là *sai*, và đồ thị của logarit đã che điều ấy đi. Đường cong có thể trông như thẳng, vì mắt không thấy được chênh lệch một phần mười. *Hãy vẽ phần còn dư.* Đó là thói quen có ích nhất bạn có thể mang theo từ trang này.

Năng lượng là 19,4 kJ/mol từ 0 đến 20 °C và 12,5 kJ/mol từ 80 đến 100 °C. Trong nước lạnh, có nhiều liên kết giữ lấy một phân tử hơn, và chúng đứt dần khi nước ấm lên. Vậy "năng lượng của cái lồng" thay đổi theo nhiệt độ. Từ 0 và 20 °C, đường thẳng đoán 0,18 mPa s cho 100 °C. Giá trị đúng là 0,28. Đường thẳng kẻ qua hai điểm gần nhau thì ra xa không tin được.

Với si-rô, bạn được 46 và 39 kJ/mol. Nó lớn hơn gấp đôi so với nước, và cũng giảm theo cùng một cách. Vì thế đường của si-rô ở @fig:vsc-cold-and-warm-syrup dốc hơn nhiều.
