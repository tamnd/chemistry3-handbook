---
title: Bao nhiêu photon
source: content/P5-molecular-spectroscopy/09-why-are-things-coloured/02-how-many-photons.md
source_hash: 66c19711
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cốc nước đứng trong ánh sáng. Chúng ta cho vào hai cốc số phân tử phẩm màu bằng nhau. Một cốc trở thành màu cam, cốc kia vẫn trong như nước, dù cả hai phẩm màu có một bước nhảy ở cùng một năng lượng. Bước nhảy có đó, mà phần lớn photon vẫn đi qua. Một phân tử bắt ánh sáng giỏi đến đâu?

## Cái bóng của một phân tử {#sec:cfl-shadow}

::: figure fig:cfl-shadow {fig=p5-09-shadow-of-a-dye width=1}
Beta-carotene, $\ce{C40H56}$, vẽ đúng tỉ lệ. Cái đĩa tối là bóng của nó đối với ánh sáng 451 nm, trung bình trên mọi hướng của phân tử. Cái đĩa là một con số, không phải một hình dạng thật.
:::

Hãy nghĩ photon là một quả bóng nhỏ, còn phân tử là một cái đĩa bắt mọi quả bóng trúng vào nó. Cái đĩa phải lớn bao nhiêu để chiếc cốc tối đúng như ta thấy? Diện tích này là *tiết diện* σ của phân tử. Chúng ta có thể gọi nó là cái bóng.

Cái bóng tính được từ con số mà nhà hoá học đo. Đó là *hệ số hấp thụ mol* ε: độ hấp thụ của 1 mol trong 1 L ở một lớp dày 1 cm. Hãy đi từ một lít đến từng phân tử, và từ luỹ thừa của mười đến luỹ thừa của e:
$$ \sigma = \frac{1000 \ln 10}{N_\mathrm{A}}\,\varepsilon = \qty{3.82e-21}{cm^2} \times \varepsilon. $$ {#eq:cfl-shadow}
Ở đây ε tính bằng L/(mol cm), và 1000 là số xentimét khối trong một lít.

Beta-carotene có $\varepsilon = 139\,500$ ở 451 nm [@omlccarotene2026]. Vậy bóng của nó là $5{,}3 \times 10^{-16}$ cm², hay 0,053 nm². Bản thân phân tử, khi nằm phẳng, che hơn 1 nm². Vậy nó là một tấm lưới tối có nhiều lỗ: cứ khoảng hai mươi photon đi qua phân tử thì một photon bị bắt, nếu năng lượng vừa khớp.

Một trong hai mươi là bắt *rất giỏi*. Chúng ta sắp gặp những phân tử chỉ bắt được một trong một triệu.

::: example ex:cfl-how-dilute (Bao nhiêu phẩm màu thì làm một cái cốc tối?)
*Bao nhiêu beta-carotene cho độ hấp thụ 1 trong một cốc dày 1 cm?*

Từ $A = \varepsilon c \ell$, chúng ta có $c = 1/139\,500 = 7{,}2 \times 10^{-6}$ mol/L. Một mol có khối lượng 537 g, nên đó là 3,8 mg trong một lít.

*Nhìn lại.* Hãy đếm phân tử: mỗi xentimét khối có $4{,}3 \times 10^{15}$ phân tử. Các bóng của chúng cộng lại là $4{,}3 \times 10^{15} \times 5{,}3 \times 10^{-16}\ \mathrm{cm^2} = 2{,}3\ \mathrm{cm^2}$ phía sau một xentimét vuông của cốc. Các bóng che diện tích ấy hơn hai lần, vậy mà một phần mười ánh sáng vẫn đi qua. Đó là vì các đĩa chồng lên nhau: có chỗ năm đĩa, có chỗ không đĩa nào.
:::

::: figure fig:cfl-how-dark {fig=p5-09-how-dark-is-the-glass width=1}
Beta-carotene ở một lớp dày 1 cm, tại 451 nm. Độ hấp thụ tăng theo một đường thẳng cùng với lượng chất. Phần đi qua giảm nhanh rồi giảm chậm.
:::

@fig:cfl-how-dark có cả hai cách nói. Đường thẳng tiện cho việc tính. Đường cong là cái mà mắt nhận được.

## Diện tích, không phải độ cao {#sec:cfl-area}

ε ở đỉnh có phải là một thước đo công bằng cho một phẩm màu không? Chưa đâu. Nhiệt và dung môi làm nhoè một dải, như Chương 8 của tập này đã kể. Một cốc ấm có dải rộng hơn và thấp hơn một cốc lạnh, mà các phân tử trong đó vẫn là những phân tử ấy.

Cái giữ nguyên là *diện tích* của dải. Trong Chương 8, tổng trên mọi bậc của một bước nhảy là cố định, dù các bậc chia nhau thế nào. Đây là chính định luật ấy trong một chiếc áo khác. Một bước nhảy có một lượng bắt cố định, và nó có thể trải lượng ấy trên một khoảng hẹp hay một khoảng rộng của phổ.

::: figure fig:cfl-area {fig=p5-09-area-not-height width=1}
Hai dải mô hình có cùng diện tích. Dải hẹp cao gấp ba lần dải rộng. Từ một ánh sáng có mọi số sóng với phần như nhau, mỗi phân tử lấy số photon như nhau.
:::

Để nói về diện tích, chúng ta cần một trục mà trên đó cùng một diện tích luôn có cùng một ý nghĩa. Đó là số sóng $\tilde\nu$, không phải bước sóng. Bây giờ chúng ta cần một cái gì để so sánh. Kẻ bắt ánh sáng hoàn hảo sẽ là gì?

Vật lí có một kẻ như thế: một electron duy nhất treo trên một lò xo và đung đưa được theo mọi hướng. Ánh sáng lay nó, và nó lấy năng lượng khi ánh sáng có đúng tần số riêng của nó. Người ta tính được diện tích của dải này từ điện tích và khối lượng của electron, không cần một lời nào về hoá học. Electron này nhận con số 1.

::: definition def:cfl-oscillator-strength (Lực dao động tử) {lean="none: tên gọi cho một diện tích đo được, chia cho một diện tích cố định"}
**Lực dao động tử** $f$ của một dải là diện tích của nó chia cho diện tích mà một electron tự do trên một lò xo sẽ có. Với ε tính bằng L/(mol cm) và $\tilde\nu$ tính bằng cm⁻¹,
$$ f = \qty{4.32}{} \times 10^{-9} \int \varepsilon\,\mathrm{d}\tilde\nu. $$
Nó là một con số trơn, không có đơn vị.
:::

::: figure fig:cfl-strength-scale {fig=p5-09-strength-on-a-scale width=1}
Các độ mạnh trên một thang luỹ thừa của mười. Chấm đặc: từ một dải đã đo. Các độ cao ghi phía trên thang thuộc về một dải rộng 3000 cm⁻¹. Bên cạnh mỗi nhóm là lí do khiến nó yếu.
:::

::: example ex:cfl-as-strong-as-it-gets (Mạnh hết mức)
*Một dải có $f = 1$ cao đến đâu, nếu nó có hình chuông và rộng 3000 cm⁻¹ ở nửa độ cao?*

Diện tích dưới một hình chuông bằng 1,0645 lần độ cao nhân với bề rộng này. Vậy
$$ \varepsilon_\text{đỉnh} = \frac{1}{\qty{4.32}{} \times 10^{-9} \times \qty{1.0645}{} \times 3000} \approx \qty{72500}{L/(mol cm)}. $$

*Nhìn lại.* Điều này cho một quy tắc nhanh cho mọi dải trong một chất lỏng: chia ε ở đỉnh cho 70 000, và bạn có gần đúng độ mạnh của nó. Quy tắc này đúng trong phạm vi một thừa số hai, vì các dải có bề rộng từ 1500 đến 6000 cm⁻¹.
:::

Hãy thử quy tắc với củ cà rốt. Đỉnh ở 139 500, nên chúng ta nghĩ sẽ có $f \approx 2$. Diện tích cho 2,5, và bạn sẽ tự cộng nó trong @lab:cfl-strength-of-a-carrot. Một con số lớn hơn 1 ư? Một electron không làm được việc đó. Nhưng phân tử này có 22 electron trong đám mây dài của nó, và trong bước nhảy này chúng đung đưa cùng nhau. Với $N$ electron, tất cả độ mạnh của mọi bước nhảy có tổng bằng $N$. Chứng minh cho một electron trong một cái hộp đang đợi bạn ở @exr:cfl-all-lines-of-one-electron.

## Điện tích đi bao xa? {#sec:cfl-how-far}

Chương 2 của tập này đã kể điều gì làm một bước nhảy mạnh. Trong lúc electron đổi từ trạng thái này sang trạng thái kia, đám mây đung đưa qua lại. Độ lớn của lượt đung đưa này là *moment lưỡng cực chuyển mức* μ. Tốc độ của bước nhảy tỉ lệ với bình phương của nó. Bây giờ chúng ta có thể đổi một diện tích đo được thành độ dài này.

::: derivation der:cfl-from-area-to-dipole (Từ diện tích của một dải đến lượt đung đưa của điện tích)
*Bước 1.* Ánh sáng phải thực hiện công lên điện tích. Xác suất của bước nhảy tỉ lệ với $\mu^2$. Mỗi photon bị bắt mang đi năng lượng $hc\tilde\nu$. Vậy năng lượng bị thiếu trong ánh sáng, và cùng với nó là diện tích, tỉ lệ với $\tilde\nu\mu^2$:
$$ f = C\,\tilde\nu\,\mu^2. $$

*Bước 2.* Để có hằng số $C$, chúng ta dùng electron trên lò xo, vì chúng ta biết nó có $f = 1$. Cơ học lượng tử cho nó các mức của một lò xo, và giữa hai mức thấp nhất, lưỡng cực dọc theo một hướng là
$$ \mu_x^2 = \frac{e^2\hbar}{2m_\mathrm{e}\omega} = \frac{e^2 h}{8\pi^2 m_\mathrm{e} c\,\tilde\nu}. $$

*Bước 3.* Điều này đúng với ánh sáng đung đưa dọc theo $x$. Lò xo cho electron đung đưa theo ba hướng, và cả ba thuộc về dải. Vậy $\mu^2$ lớn gấp ba. Hãy đặt nó vào dòng đầu tiên với $f = 1$:
$$ C = \frac{8\pi^2 m_\mathrm{e}c}{3 h e^2}. $$

*Bước 4.* Với μ tính bằng debye và $\tilde\nu$ tính bằng cm⁻¹, các hằng số cho
$$ f = \qty{4.70}{} \times 10^{-7}\;\tilde\nu\,\mu^2. $$ {#eq:cfl-strength-from-dipole}
:::

Với một phẩm màu thật, số 3 có một ý nghĩa đơn giản. Điện tích của nó chỉ đung đưa dọc theo chuỗi. Trong chất lỏng, các phân tử nằm theo mọi hướng, và có thể nói ánh sáng gặp một phần ba số phân tử ở đúng tư thế.

::: example ex:cfl-swing-of-chlorophyll (Hai lượt đung đưa của chlorophyll a)
*Dải của chlorophyll a ở vùng đỏ có diện tích $4{,}95 \times 10^7$ L/(mol cm²), từ 600 đến 700 nm. Điện tích đung đưa bao xa?*

Độ mạnh là $4{,}32 \times 10^{-9} \times 4{,}95 \times 10^7 = 0{,}214$. Chỗ giữa của dải ở 15 400 cm⁻¹. Vậy
$$ \mu = \sqrt{\frac{\qty{0.214}{}}{\qty{4.70}{} \times 10^{-7} \times \qty{15400}{}}} = \qty{5.4}{}\ \text{debye}. $$
Một electron dời đi 100 pm làm ra 4,80 D. Vậy lượt đung đưa lớn bằng một điện tích trọn vẹn đi 113 pm.

*Nhìn lại.* Dải xanh lam, từ 380 đến 480 nm, có $f = 1{,}06$ và 9,6 D, hay 200 pm. Phân tử có một cái vòng phẳng lớn. Điện tích không chạy từ bên này sang bên kia của vòng. Nó đung đưa qua một phần của vòng.
:::

Bắt giỏi thì có cái giá của nó. Kẻ nào bắt giỏi thì cũng trả lại giỏi. Chương 2 của tập này có định luật: độ mạnh của bước nhảy lên ấn định phân tử có thể rơi xuống nhanh đến đâu bằng cách phát ra ánh sáng. Với $f$ gần 1 trong vùng khả kiến, việc này mất vài nanô giây. Phần lớn các phẩm màu không đợi lâu đến thế, vì năng lượng mất đi thành nhiệt sớm hơn nhiều. Số ít giữ được nó là những phẩm màu phát sáng, và tập P9 kể chuyện của chúng.

::: check chk:cfl-strongest-band
@fig:cfl-check-strongest có ba dải mô hình, mỗi dải có độ cao và bề rộng của nó.

1. Xếp chúng theo độ mạnh. Dải nào bắt nhiều photon nhất từ một ánh sáng trắng?
2. Dải nào cho cái cốc tối nhất với một cái đèn chỉ phát ra ánh sáng ở đỉnh của dải ấy?
3. Hai trong số đó đến từ cùng một phân tử, một lần trong dung môi lạnh và một lần trong dung môi ấm. Hai dải nào?
:::

::: figure fig:cfl-check-strongest {fig=p5-09-check-strongest-band width=1}
Dành cho câu hỏi. Các con số là do chúng tôi tự nghĩ ra.
:::
