---
title: Những bạn phản ứng mang điện
source: content/P4-chemical-kinetics/12-in-a-crowd/04-partners-with-charges.md
source_hash: ac1c35cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến đây các bạn phản ứng không để ý đến nhau trước khi chạm vào nhau. Các ion thì có. Một ion dương và một ion âm hút nhau từ xa, còn hai ion dương đẩy nhau ra. Trong một đám đông, điều này làm thay đổi việc ai tìm thấy ai. Thay đổi bao nhiêu?

## Một điện tích với xa đến đâu? {#sec:cro-reach}

Hãy lấy hai ion có số điện tích $z_\mathrm{A}$ và $z_\mathrm{B}$ ở khoảng cách $r$. Định luật Coulomb cho năng lượng của chúng, như trong P1 (@eq:bon-coulomb). Trong một chất lỏng, các phân tử ở giữa làm năng lượng ấy yếu đi theo một hệ số $\varepsilon$, là *hằng số điện môi tương đối*. Cho một mol cặp ion,
$$ E(r) = \frac{z_\mathrm{A}z_\mathrm{B}\,e^2 N_\mathrm{A}}{4\pi\varepsilon_0\,\varepsilon\,r}. $$ {#eq:cro-coulomb}
Nước có $\varepsilon$ = 78,4 ở 25 °C [@iapws2011], nên một ion trong nước yếu hơn 78 lần so với trong khoảng không. Có còn lại gì không?

Cây thước đúng cho câu hỏi này là $RT$. Một năng lượng nhỏ so với $RT$ thì chìm mất trong những cú xô của đám đông. Vậy hãy hỏi ở khoảng cách nào thì lực hút cho một năng lượng lớn *đúng bằng* $RT$. Với các điện tích đơn,
$$ r_\mathrm{c} = \frac{e^2 N_\mathrm{A}}{4\pi\varepsilon_0\,\varepsilon\,RT} = \qty{0.72}{nm} \quad\text{trong nước ở 25 °C}. $$ {#eq:cro-reach}
Sách vở gọi nó là độ dài Bjerrum [@wikipediabjerrumlength2026]. Nó rộng bằng hai hoặc ba phân tử nước (@fig:cro-reach). Bên trong khoảng cách này điện tích làm chủ, còn bên ngoài thì đám đông làm chủ.

::: figure fig:cro-reach {fig=p4-12-where-pull-equals-heat width=1}
Khoảng cách ở đó năng lượng hút của hai điện tích đơn lớn bằng $RT$. Trong nước nó là 0,72 nm, và vài phân tử nước được vẽ theo cùng tỉ lệ. Trong hexane, với $\varepsilon$ = 1,89, nó là 30 nm, xa hơn bốn mươi lần.
:::

@fig:cro-pull-push vẽ năng lượng ấy thành một đường cong. Ở khoảng cách chạm nhau của hai ion còn mang nước của mình, khoảng 0,5 nm, năng lượng hút là 3,5 kJ/mol, tức là lớn hơn $RT$ một chút. Trong nước các ion có cảm thấy nhau, nhưng chỉ vào phút cuối.

::: figure fig:cro-pull-push {fig=p4-12-pull-and-push width=1}
Năng lượng của hai điện tích đơn theo khoảng cách giữa chúng, trong nước ở 25 °C. Bên dưới, trái dấu: một con dốc đi về phía nhau. Bên trên, cùng dấu: một ngọn đồi. Dải tô màu là $\pm RT$. Tính từ @eq:cro-coulomb.
:::

## Một hệ số cho giới hạn {#sec:cro-factor}

Bây giờ hãy trở lại với dòng chảy vào một quả cầu. Khi có điện tích, mỗi B không chỉ bị xô đẩy ngẫu nhiên. Nó còn trượt xuống theo con dốc năng lượng, hoặc phải leo lên. Peter Debye đặt cả hai điều vào một phương trình, và kết cục của nó thì ngắn [@eigen1967; @wikipediadiffusioncontrolled2026].

::: law law:cro-charge-factor (Điện tích và giới hạn) {lean="none: một định luật của tự nhiên; các ion là những điểm trong một chất lỏng trơn đều không có muối"}
Với các bạn phản ứng có số điện tích $z_\mathrm{A}$ và $z_\mathrm{B}$, giới hạn là
$$ k_\mathrm{D} = 4\pi Dd\,N_\mathrm{A}\cdot f, \qquad f = \frac{x}{\mathrm{e}^{x}-1}, \qquad x = z_\mathrm{A}z_\mathrm{B}\,\frac{r_\mathrm{c}}{d}. $$ {#eq:cro-charge-factor}
Số $x$ là năng lượng lúc chạm nhau, chia cho $RT$.
:::

Hãy thử nó trước khi dùng. Không có điện tích thì $x$ tiến đến 0, và khi ấy $f$ tiến đến 1. Với một lực hút mạnh thì $x$ lớn và âm, $\mathrm{e}^x$ gần bằng 0, và $f$ thành $-x$. Khi ấy $d$ biến mất khỏi tích $d \cdot f$, và thứ còn lại là $|z_\mathrm{A}z_\mathrm{B}|\,r_\mathrm{c}$. *Ion bắt lấy mọi thứ đi vào tầm với của nó.* Với một lực đẩy mạnh thì $f$ gần bằng $x\,\mathrm{e}^{-x}$, và thế là ngọn đồi của Arrhenius lại hiện ra.

::: example ex:cro-ions (Ba cặp ion)
Hai ion trong nước phản ứng ở khoảng cách 0,75 nm, khi giữa chúng vẫn còn một lớp nước. Giới hạn thay đổi thế nào nếu tích các điện tích là −1, +1 hoặc −2?

*Lời giải.* Với −1, $x = -0{,}715/0{,}75 = -0{,}953$, và $f = -0{,}953/(0{,}386 - 1) = 1{,}55$. Với +1, $x = +0{,}953$ và $f = 0{,}953/(2{,}594 - 1) = 0{,}60$. Với −2, $x = -1{,}91$ và $f = -1{,}91/(0{,}149 - 1) = 2{,}24$.

*Hãy nhìn các độ lớn.* Đây không phải là những luỹ thừa của mười. Trong nước, một cặp điện tích đơn làm giới hạn thay đổi khoảng một nửa, lên hoặc xuống. Nước che điện tích giỏi đến mức các ion gặp nhau gần như những phân tử trung hoà.
:::

@fig:cro-bars có mọi tích từ −4 đến +4. Hai phía không giống nhau. Lực hút cho nhiều nhất là một hệ số bốn. Lực đẩy thì cứ chia tiếp, và ở +4 chỉ còn lại một phần mười hai của giới hạn.

::: figure fig:cro-bars {fig=p4-12-charge-factor-bars width=1}
Hệ số $f$ cho các tích điện tích từ −4 đến +4, ở khoảng cách 0,75 nm trong nước ở 25 °C. Không có điện tích thì nó bằng 1. Tính từ @eq:cro-charge-factor.
:::

## Hai ion nhanh hơn {#sec:cro-two-protons}

Bây giờ đến điều đoán trước ở trang đầu. Trong nước, $\ce{H3O+}$ và $\ce{OH-}$ tạo thành hai phân tử nước. Bạn đã có một nửa câu trả lời: tích các điện tích là −1, nên lực hút cho hệ số 1,55 ở 0,75 nm. Từ 7 tỉ, hệ số này sẽ đưa lên 11 tỉ.

Còn đo được bao nhiêu? $1{,}4 \times 10^{11}$ L/(mol s) ở 25 °C [@eigen1967, trang 193]. Con số này lớn hơn *mười hai lần*. Eigen đã cần một phương pháp mới chỉ để thấy được một phản ứng nhanh như thế. Nửa kia từ đâu ra?

::: example ex:cro-proton (Nửa còn lại)
Một ion tải dòng điện trong nước tốt đến đâu thì cho biết nó đi nhanh đến đó, theo định luật $D = RT\lambda/F^2$. Ở đây $\lambda$ là độ dẫn điện mol của nó, 349,8 S cm²/mol cho $\ce{H3O+}$ và 198,6 cho $\ce{OH-}$, còn phần lớn các ion khác có 40 đến 80 [@wikipediamolarconductivity2026]. Giới hạn cho hai ion này là bao nhiêu?

*Lời giải.* Với $\ce{H3O+}$, $D = 2479 \times 349{,}8 \times 10^{-4}/96\,485^2 = 9{,}31 \times 10^{-9}\ \mathrm{m^2/s}$. Với $\ce{OH-}$ nó là $5{,}29 \times 10^{-9}$. Cộng lại, chúng là $1{,}46 \times 10^{-8}$, *gấp bảy lần* tổng của hai phân tử nhỏ. Với $d$ = 0,75 nm, giới hạn khi trung hoà là $4\pi \times 1{,}46 \times 10^{-8} \times 0{,}75 \times 10^{-9} \times N_\mathrm{A} = 8{,}3 \times 10^{10}$ L/(mol s). Lực hút làm cho nó thành $1{,}55 \times 8{,}3 \times 10^{10} = 1{,}3 \times 10^{11}$.

*Kiểm tra.* Giá trị đo được là $1{,}4 \times 10^{11}$. Ta đã chọn 0,75 nm sao cho nó khớp, nên sự phù hợp này không phải là bằng chứng. Nhưng không có kích thước phân tử nào khớp được nếu thiếu cách đi nhanh ấy.
:::

Hai ion này đi trong nước không giống bất cứ thứ gì khác. Bằng cách nào? Chúng không tự mang mình đi. Một proton trong nước ngồi trên một nguyên tử oxygen và có một liên kết hydrogen với nguyên tử oxygen kế bên. Nó dời sang dọc theo liên kết này, và bây giờ một proton *khác* ở phía bên kia thành proton thừa ra. Proton ấy cũng dời tiếp, và cứ thế đi dọc chuỗi. Mỗi proton chỉ đi một bước ngắn, còn *điện tích* thì đã đi một đoạn dài. Nó giống một xô nước chuyền tay dọc một hàng người, trong khi mọi người đứng yên. Trong S14 bạn đã gặp liên kết hydrogen (@sec:one-gives-one-takes). Ở đây nó là một con đường. Trong @fig:cro-protons bạn xoay chuỗi ấy và nhìn dọc theo nó.

::: figure fig:cro-protons {fig=p4-12-protons-hand-to-hand width=1 interactive=protons-hand-to-hand}
Một chuỗi phân tử nước có thừa một proton ở bên trái. Các nét đứt là liên kết hydrogen. Nếu mỗi proton được đánh dấu dời sang phân tử kế bên, thì điện tích thừa nằm ở đầu bên phải, và không phân tử nào rời chỗ. Vị trí tính toán, một chuỗi lí tưởng. Trong bản đọc trên máy, bạn xoay nó.
:::

Điều này cũng cho bạn biết vì sao 0,75 nm không phải là một khoảng cách vô lí. Hai ion không cần chạm nhau. Ngay khi có một chuỗi phân tử nước đứng giữa chúng, proton chạy dọc theo chuỗi. Eigen nói rằng mỗi lần gặp đều dẫn đến phản ứng, và proton đi qua cả một chuỗi liên kết hydrogen [@eigen1967, trang 193]. Ở đó ông không nêu khoảng cách nào, nên con số 0,75 nm là do chúng tôi chọn.

Và bây giờ là một cặp cho thấy giới hạn của chính giới hạn ấy. Electron trong nước và $\ce{H3O+}$ hút nhau và đi nhanh. Theo định luật, chúng phải lên đến khoảng $10^{11}$ L/(mol s). Đo được là $2{,}3 \times 10^{10}$ [@buxton1988]. Vậy ở đây hành động *không* miễn phí, và đường đi không phải là một lời đoán trước. Nó là một giới hạn trên, không hơn.

::: check chk:partners-with-charges
1. Trong @fig:cro-check-charges có ba cặp ion cùng kích thước. Hãy xếp chúng theo giới hạn, từ thấp nhất đến cao nhất.
2. Hai ion có tích điện tích −1 phản ứng trong một chất lỏng có $\varepsilon$ = 20. Hệ số $f$ lớn hơn hay nhỏ hơn so với trong nước?
3. $\ce{H3O+}$ tải dòng điện tốt hơn một ion natri khoảng bảy lần. Có phải một $\ce{H3O+}$ bơi qua nước nhanh gấp bảy lần không?
4. Vì sao kích thước $d$ biến mất khỏi giới hạn khi lực hút mạnh?
:::

::: figure fig:cro-check-charges {fig=p4-12-check-charges width=1}
Dùng cho câu 1 của phần tự kiểm tra. Ba cặp ion trong nước với điện tích của chúng.
:::
