---
title: Bài tập
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/exercises.md
source_hash: 22808cb5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $F/RT = 38{,}9$ cho mỗi vôn và $RT/F = \qty{25.7}{mV}$ ở 25 °C, $F = \qty{96485}{C/mol}$ và $RT = \qty{2.48}{kJ/mol}$. Chỗ nào không ghi nhiệt độ thì lấy 25 °C, chỗ nào không ghi $\alpha$ thì lấy 0,5. Mọi dung dịch ở đây đều là dung dịch trên giấy.

## Bài ngắn {#sec:btv-short-ones}

::: exercise exr:btv-sixty-millivolts {level=1 kind=computation}
Một điện cực có $j_0 = \qty{0.50}{mA/cm^2}$. Hãy tính mật độ dòng điện ở $\eta = +60$ mV và ở −60 mV bằng cả phương trình. Chiều về bằng bao nhiêu phần trăm chiều đi? Dạng Tafel có đủ tốt không?
:::

::: exercise exr:btv-warm-slope {level=1 kind=computation}
Với một electron, độ dốc Tafel bằng bao nhiêu ở 0 °C và ở 60 °C? Một người bạn đo được 118 mV ở 60 °C và nói "vậy $\alpha$ là 0,5". Thật ra nó bằng bao nhiêu?
:::

::: exercise exr:btv-resistance-from-exchange {level=1 kind=computation}
Một điện cực 2,0 cm² có $j_0 = \qty{0.20}{mA/cm^2}$. Điện trở chuyển điện tích của nó bằng bao nhiêu ôm cm², và điện trở mà một đồng hồ sẽ tìm được bằng bao nhiêu ôm? Dòng điện nào chạy ở $\eta = \qty{5}{mV}$?
:::

::: exercise exr:btv-volts-for-a-current {level=1 kind=computation}
Bạn muốn có 5,0 mA/cm² hydrogen từ một điện cực có $j_0 = \qty{2.0}{\micro A/cm^2}$. Bạn cần quá thế bao nhiêu, kể cả dấu? Bạn cần bao nhiêu nếu $\alpha$ là 0,40?
:::

## Mỗi bài hai ý {#sec:btv-two-ideas}

::: exercise exr:btv-two-numbers-from-four-points {level=2 kind=data}
Đây là những số đọc tự nghĩ ra của một sự khử ở 25 °C, với một độ phân tán nhỏ:

| $\lvert j\rvert$, mA/cm² | 0,050 | 0,20 | 0,80 | 3,2 |
| --- | --- | --- | --- | --- |
| $\lvert\eta\rvert$, mV | 142 | 225 | 311 | 395 |

Vẽ chúng trên một trục có các luỹ thừa của mười. Tìm $b$, $\alpha$ và $j_0$. Ở điểm đầu tiên, chiều về đã đủ nhỏ chưa? Bạn tin được bao nhiêu chữ số của $j_0$, nếu mỗi số đọc có thể sai 2 mV?
:::

::: exercise exr:btv-way-back-five {level=2 kind=derivation}
Hãy chứng tỏ rằng chiều về chia cho chiều đi bằng $\mathrm{e}^{-F|\eta|/RT}$, với mọi $\alpha$. Ở quá thế nào thì nó bằng 5 phần trăm, ở 25 °C và ở 60 °C? Nói bằng lời vì sao $\alpha$ biến mất. Hãy nhìn @fig:btv-tilt-the-hill để tìm lí do.
:::

::: exercise exr:btv-which-part-is-slow {level=2 kind=computation}
**Phần nào chậm?** Một cái pin có hai điện cực cùng diện tích. Một cái có $j_0 = \qty{10}{mA/cm^2}$, cái kia có $\qty{0.0010}{mA/cm^2}$. Một dòng điện 1,0 mA/cm² đi qua cả hai. Hai quá thế bằng bao nhiêu? Bạn được làm nhám *một* trong hai điện cực, để bề mặt thật của nó lớn gấp mười. Bạn tiết kiệm bao nhiêu milivôn nếu chọn đúng cái, và bao nhiêu nếu chọn sai?
:::

::: exercise exr:btv-where-are-the-volts {level=2 kind=computation}
**Số vôn ở đâu?** @fig:btv-volts-in-a-row vẽ một cái pin có 1,10 V lúc nghỉ. Khi có dòng điện, điện cực chậm lấy 0,35 V, chất lỏng lấy 0,10 V. Điện cực kia nhanh đến mức bạn có thể bỏ nó ra. (a) Đồng hồ chỉ bao nhiêu? (b) Bạn giảm dòng điện còn một nửa. Bây giờ điện cực chậm và chất lỏng lấy bao nhiêu, và đồng hồ chỉ bao nhiêu? (c) Bên nào trả lại nhiều vôn hơn, và bên nào trả lại một *phần* lớn hơn?
:::

::: figure fig:btv-volts-in-a-row {fig=p7-07-volts-in-a-row width=1}
Cho @exr:btv-where-are-the-volts. Điện áp lúc nghỉ và phần còn lại của nó khi có cả dòng điện. Các con số là tự nghĩ ra.
:::

::: exercise exr:btv-hill-to-curve {level=2 kind=computation views=true}
Một điện cực có ngọn đồi 60 kJ/mol lúc nghỉ và $\alpha = 0{,}70$. (a) Tính cả hai chiều cao ở $\eta = +0{,}20$ V và vẽ ngọn đồi lúc nghỉ và sau khi đẩy, đúng tỉ lệ. (b) Tính hai dòng điện theo bội số của $j_0$ và vẽ chúng thành hai mũi tên. (c) Phác $j$ theo $\eta$ từ −0,1 đến +0,1 V. Đường cong dốc hơn ở phía nào? (d) Trong một câu, hãy nói cho một người không biết công thức nào rằng đỉnh của ngọn đồi này đứng ở đâu.
:::

::: exercise exr:btv-dirty-lead {level=2 kind=context}
Đây là một bài trên giấy, vì không ai mở ắc quy chì ra. Một nhà làm ắc quy thấy rằng vài tấm mất điện tích nhanh gấp mười lần các tấm khác. Chì của những tấm hỏng có dấu vết của một kim loại khác trên bề mặt. (a) Lấy $\eta = \qty{-0.356}{V}$ cho hydrogen trên tấm, và lấy các giá trị của chì và nickel trong bảng ở @sec:btv-ladder. Phần nào của bề mặt phải là nickel để dòng điện của hydrogen lớn gấp mười? (b) Vì sao một vết nhỏ như thế lại quan trọng với cả tấm? (c) Những kim loại nào trong bảng sẽ vô hại nếu chỉ có dấu vết?
:::

::: exercise exr:btv-heat-or-volts {level=2 kind=estimation}
Một giai đoạn có ngọn đồi 90 kJ/mol. Bạn muốn nó nhanh gấp một nghìn lần. Bạn phải làm nó nóng đến đâu? Ở 25 °C, nó cần quá thế lớn bao nhiêu? Hãy kể một điều mà nhiệt làm được còn điện áp thì không, và một điều ngược lại.
:::

## Bài dài {#sec:btv-longer-ones}

::: exercise exr:btv-exchange-and-concentration {level=3 kind=derivation}
Cho đến giờ, $j_0$ là một con số mà ai đó đưa cho bạn. Bây giờ hãy để nó phụ thuộc nồng độ. Ở thế $E$, đo từ thế chuẩn $E^\circ$, viết hai dòng điện là
$$ j_\text{ox} = Fk\,c_\text{red}\,\mathrm{e}^{(1-\alpha)f(E-E^\circ)}, \qquad j_\text{red} = -Fk\,c_\text{ox}\,\mathrm{e}^{-\alpha f(E-E^\circ)}, \qquad f = \frac{F}{RT}. $$
(a) Ở $E$ nào thì tổng bằng 0? Bạn vừa rút ra định luật nào? (b) Hãy chứng tỏ rằng $j_0 = Fk\,c_\text{ox}^{1-\alpha}c_\text{red}^{\alpha}$. (c) Bạn làm $c_\text{ox}$ nhỏ đi mười lần và giữ nguyên $c_\text{red}$. Với $\alpha = 0{,}5$, $E_\mathrm{eq}$ và $j_0$ thay đổi thế nào? (d) Làm sao đo được $\alpha$ mà không cần đường Tafel?
:::

::: exercise exr:btv-rectifier {level=3 kind=computation}
Một điện cực có $\alpha = 0{,}30$. (a) Tính $j/j_0$ ở +100 và ở −100 mV. Hai độ lớn khác nhau bao nhiêu lần? (b) Bây giờ lắc điện cực giữa +10 và −10 mV, mỗi bên một nửa thời gian. Tính trung bình của $j/j_0$. Dòng điện tổng đi về phía nào, dù điện áp trung bình bằng 0? (c) Làm như thế với $\alpha = 0{,}50$. (d) Dòng điện trung bình tăng thế nào khi bạn tăng 10 mV lên gấp đôi? Trước hết hãy dùng @fig:btv-turn-the-exchange để đoán.
:::

::: exercise exr:btv-forty-millivolts {level=3 kind=data}
Hydrogen thoát ra ở một kim loại trong acid, ở 25 °C. Độ dốc của đường Tafel là 40 mV cho đến $|\eta| = \qty{80}{mV}$, và 119 mV khi vượt quá 200 mV. (a) Hai độ dốc ấy có $\alpha$ biểu kiến bằng bao nhiêu? (b) Độ dốc thứ nhất loại những hàng nào của @fig:btv-two-slopes-two-stories? (c) Tìm một câu chuyện có cả hai độ dốc trong đó, và nói cái gì thay đổi trên kim loại giữa 80 và 200 mV. (d) Một đồng nghiệp thấy cùng 119 mV ấy trên chì và nói "cùng một cơ chế". Bạn nhờ anh ấy đo cái gì?
:::

::: exercise exr:btv-hidden-resistance {level=3 kind=data views=true}
Đây là những số đọc tự nghĩ ra của một sự oxi hoá ở 25 °C:

| $j$, mA/cm² | 0,10 | 0,30 | 1,0 | 3,0 | 10 | 30 |
| --- | --- | --- | --- | --- | --- | --- |
| $\eta$, mV | 237 | 295 | 363 | 435 | 553 | 770 |

(a) Lấy hai điểm cuối, tính một độ dốc Tafel và $1-\alpha$ từ đó. (b) Vẽ mọi điểm, một lần theo $j$ và một lần theo $\lg j$. Đầu nào bị làm hỏng? (c) Tìm điện trở và độ dốc thật từ các điểm ở 0,10, 1,0 và 10 mA/cm². (d) Hiệu chỉnh mọi số đọc. Tính $j_0$ và $1-\alpha$. (e) Điện trở này thuộc về bề mặt hay thuộc về chất lỏng? Bạn có thể đổi gì trong thí nghiệm để quyết định điều đó?
:::
