---
title: Bài tập
source: content/P6-statistical-thermodynamics/14-rates-from-counting/exercises.md
source_hash: c972b1fd
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy dùng $k = 1{,}381\times10^{-23}$ J/K, $h = 6{,}626\times10^{-34}$ J s và $u = 1{,}661\times10^{-27}$ kg. $RT$ là 2,479 kJ/mol ở 25 °C và 5,820 kJ/mol ở 700 K.

## Những bước đầu tiên

::: exercise exr:top-three-walkers {level=1 kind=computation}
**Đếm trước đã.** Một vạch nằm ngang một con đường. Khi đồng hồ bắt đầu chạy, có bốn người ở gần vạch. An ở bên trái vạch, cách 3 m, và đi sang phải với tốc độ 1 m/s. Bình ở bên trái, cách 5 m, và đi sang phải với tốc độ 2 m/s. Chi ở bên trái, cách 3 m, và đi sang phải với tốc độ 0,5 m/s. Dũng ở bên trái, cách 1 m, và đi sang *trái*.

*(a)* Sau 4 giây, ai đã qua vạch?

*(b)* Với mỗi người, lúc đầu phải đứng gần đến đâu mới qua được vạch trong vòng 4 giây?

*(c)* Bây giờ, trên 100 m của con đường có 40 người. Một nửa trong số họ đi sang phải, tất cả với tốc độ 1,5 m/s. Trong một phút có bao nhiêu người qua vạch sang phải?

*(d)* Hai con đường có cùng một dòng. Trên một con đường, người ta đi nhanh gấp đôi. Còn điều gì khác nữa?
:::

::: exercise exr:top-kt-over-h-500 {level=1 kind=computation}
Một phân tử vỡ ra ở 500 K. Đỉnh nằm cao hơn thung lũng 100 kJ/mol. Cả hai nơi có số trạng thái mở như nhau.

*(a)* Tính $kT/h$ ở 500 K.

*(b)* Tìm hằng số tốc độ.

*(c)* Cái đỉnh có thêm trạng thái, thành gấp mười lần. Hằng số tốc độ thay đổi ra sao?

*(d)* Trở lại với số trạng thái bằng nhau, và làm nóng lên 600 K. $kT/h$ tăng lên mấy lần, và cái giá tăng lên mấy lần?
:::

::: exercise exr:top-three-tops {level=1 kind=context views=true}
@fig:top-three-tops vẽ ba phân tử ở trong thung lũng và ở trên đỉnh. X mất một mảnh, Y khép lại thành vòng, còn ở Z một nguyên tử dời sang nguyên tử bên cạnh.

*(a)* Hãy xếp ba cái đỉnh từ lỏng đến chặt. Với mỗi cái đỉnh, hãy nói chuyển động nào được thêm hay bị mất.

*(b)* Ba thừa số $A$ là $10^{11}$, $10^{13}$ và $10^{16}$ trong một giây. Thừa số nào thuộc về phân tử nào? Hãy so với $kT/h$.

*(c)* *Đổi cách nhìn.* Với mỗi phân tử, hãy vẽ hai cái thang gồm các mức, một cho thung lũng và một cho cái đỉnh, như trong @fig:top-two-ladders. Ở đâu các bậc nằm sát nhau?
:::

::: figure fig:top-three-tops {fig=p6-14-problem-three-tops width=1}
Cho @exr:top-three-tops. Trên, phân tử ở trong thung lũng của nó. Dưới, cũng phân tử ấy ở trên đỉnh. Các phân tử do chúng tôi đặt ra.
:::

::: exercise exr:top-helium-wall {level=1 kind=estimation}
Hai bình giống nhau chứa helium (heli) và nitơ, cả hai ở 25 °C và 1 bar. Mỗi bình có một cái lỗ nhỏ hơn rất nhiều so với quãng đường giữa hai lần chạm. Bên ngoài không có gì.

*(a)* Khí nào thoát ra nhanh hơn, và nhanh hơn mấy lần? Chỉ dùng các khối lượng, 4,00 u và 28,0 u.

*(b)* @ex:top-nitrogen-wall có dòng của nitơ. Hãy ước tính trong một giây có bao nhiêu phân tử nitơ đi qua một cái lỗ 10 nm nhân 10 nm.

*(c)* Cái bình chứa một lít. Khoảng bao lâu thì phần lớn chất khí đã thoát ra?
:::

## Hai ý cùng một lúc

::: exercise exr:top-water-into-nothing {level=2 kind=computation}
Trên mặt nước ở 25 °C, hơi nước cân bằng có áp suất 3170 Pa [@nistwatervapour2026]. Khi cân bằng, có bao nhiêu phân tử tới mặt nước thì có bấy nhiêu phân tử rời đi.

*(a)* Trong một giây, có bao nhiêu phân tử tới một mét vuông? Khối lượng là 18,0 u.

*(b)* Mọi hơi nước bị lấy đi ngay lập tức, và giả sử phân tử nào tới mặt nước cũng ở lại trong nước. Trong một giây, bao nhiêu kilôgam rời khỏi một mét vuông?

*(c)* Một cái đĩa trong căn phòng lặng gió mất 2 mm nước trong một ngày, một con số do chúng tôi đặt ra. Như thế chậm hơn (b) mấy lần?

*(d)* Các phân tử khác đi đâu? Điều này giống chỗ sai nào của phép đếm trong @sec:top-over-and-back?
:::

::: exercise exr:top-two-turns-lost {level=2 kind=computation}
Một đỉnh cứng lấy đi hai chuyển động quay của hai phân tử tham gia. Trong thung lũng, mỗi chuyển động quay có 10 trạng thái mở. Mỗi dao động thế chỗ nó có 1,6.

*(a)* So với một đỉnh lỏng có cùng độ cao, phản ứng chậm hơn mấy lần?

*(b)* Một nhà hoá học tìm được một cái đỉnh khác. Nó cũng cứng, nhưng ngọn đồi của nó thấp hơn. Ở 25 °C, nó phải thấp hơn bao nhiêu kJ/mol để bù cho (a)?

*(c)* Ở 700 K, nó có bù được cho (a) không?
:::

::: exercise exr:top-heavy-half {level=2 kind=computation}
Ở trên đỉnh, một liên kết với hydrogen bị đứt. Dao động thấp nhất của liên kết này tốn 18,0 kJ/mol. Với deuterium, nó là 13,2 kJ/mol. Đây là những con số do chúng tôi đặt ra, có độ lớn thường gặp.

*(a)* Ở 25 °C, phân tử nhẹ có thể phản ứng nhanh hơn bao nhiêu, nếu toàn bộ độ chênh mất đi ở trên đỉnh?

*(b)* Còn nếu mất đi một nửa?

*(c)* Có người đo được một tỉ số 1,0. Con số này nói gì về cái đỉnh?

*(d)* Một người khác đo được 30. Bạn nghi ngờ điều gì, và bạn thử điều đó bằng cách nào?
:::

::: exercise exr:top-power-of-t {level=2 kind=derivation}
Hãy bỏ cái giá ra ngoài và hỏi phần còn lại của @eq:top-rate thay đổi theo $T$ ra sao. Cho mỗi đơn vị thể tích, số trạng thái bay của một phân tử tỉ lệ với $T^{3/2}$, của một chuyển động quay với $T^{1/2}$, của một dao động cứng với $T^0$ và của một dao động mềm với $T^1$.

*(a)* Chỉ ra rằng hai quả cầu cho $T^{1/2}$.

*(b)* Hai phân tử thẳng, như hai phân tử HI, gặp nhau ở một đỉnh cứng và gấp khúc. Chỉ ra rằng điều này cho $T^{-1}$.

*(c)* Bây giờ mọi dao động đã thế chỗ các chuyển động quay đều mềm. Có bao nhiêu dao động như thế, và bây giờ số mũ là bao nhiêu?

*(d)* Giữa 556 và 781 K, $T^1$ tăng lên mấy lần? Chín hằng số của năm 1899 có phân biệt được (a) với (b) không?
:::

::: exercise exr:top-forward-and-back {level=2 kind=derivation}
Phản ứng $\ce{A + B <=> C + D}$ đi qua một cái đỉnh.

*(a)* Viết @eq:top-rate cho cả hai chiều. Với mỗi năng lượng của đỉnh, hãy nói nó được tính từ đâu.

*(b)* Chia hai hằng số cho nhau, và tìm ra @eq:top-both-ways.

*(c)* Có người tính cả hai hằng số với một $q^\ddagger$ sai. Tỉ số của người ấy có sai không?

*(d)* Những con đường quay về làm số đếm quá lớn. Ở cả hai chiều, chúng có buộc phải làm thế với cùng một thừa số không? Hãy dùng điều bạn biết về $K$.
:::

::: exercise exr:top-old-unit {level=2 kind=data}
**Đây có phải là một phép thử không?** Một bạn đọc đưa các con số của năm 1899 vào máy tính mà không đổi đơn vị. Bạn ấy tìm được một ngọn đồi 185,7 kJ/mol và $A = 2{,}36\times10^{11}$. Giá trị $A$ này tính bằng đơn vị riêng của Bodenstein và đếm các phân tử HI.

*(a)* Vì sao ngọn đồi vẫn ra đúng?

*(b)* Đổi $A$ của bạn ấy sang L/(mol s) cho số lượt của phương trình. Hãy dùng thừa số của @lab:top-bodenstein-counted.

*(c)* Bạn ấy đặt ngọn đồi và $A$ của mình trở lại công thức, và tìm được hằng số ở 700 K đúng trong phạm vi 10 %. "Vậy lí thuyết về cái đỉnh được xác nhận." Đây có phải là một phép thử không?

*(d)* Hãy kể một điều *thật sự* là một phép thử cho phép đếm.
:::

::: exercise exr:top-wrong-line {level=2 kind=estimation views=true}
Ba người có cùng một tấm bản đồ của một phản ứng. Mỗi người kẻ một vạch ngang con đường ở một chỗ khác nhau. Trong một giây, họ đếm được 50, 20 và 35 triệu lần qua vạch sang phải, cho cùng một chất khí.

*(a)* Cả ba tin vào Newton. Gộp lại, họ biết gì về tốc độ thật?

*(b)* Tốc độ thật có thể là 15 triệu không? Có thể là 25 không?

*(c)* Một thí nghiệm cho 28 triệu. Hãy kể ba điều có thể sai.

*(d)* *Đổi cách nhìn.* Hãy vẽ một ngọn đồi và đặt vào đó ba vạch khớp với ba số đếm này. Nếu chỉ năng lượng là đáng kể thì hai vạch kia nằm thấp hơn vạch tốt nhất bao nhiêu, tính bằng $kT$?
:::

## Cho một buổi tối dài

::: exercise exr:top-discs {level=3 kind=derivation}
Những cái đĩa cứng trượt trên một mặt phẳng, như hai đồng xu trên bàn. Hai cái đĩa chạm nhau khi khoảng cách hai tâm là $d$. Hãy tìm $k_\mathrm{r}$ từ phép đếm. Bây giờ đơn vị của nó là m²/s.

*(a)* So với hai cái đĩa riêng lẻ, cặp đĩa mất bao nhiêu trạng thái bay cho mỗi đơn vị diện tích?

*(b)* Cặp đĩa lúc chạm nhau có một hướng để quay. Đó là bao nhiêu trạng thái mở?

*(c)* Ghép lại và chỉ ra rằng $k_\mathrm{r} = 2\pi d\sqrt{kT/(2\pi\mu)}$.

*(d)* Hãy đọc kết quả như một dòng. Dòng ấy qua vạch nào?

*(e)* Tính nó cho $\mu = 0{,}672$ u, $d = 0{,}2$ nm và 300 K.
:::

::: exercise exr:top-best-line {level=3 kind=derivation}
Gần đỉnh, một ngọn đồi có năng lượng $V(x) = V_0\,(1 - x^2/a^2)$. Trên đường đi qua, thung lũng ở hai bên rộng dần ra: số trạng thái mở ở vị trí $x$ là $q_0\,\mathrm{e}^{cx/a}$.

*(a)* Với $c = 0$, vạch tốt nhất ở đâu?

*(b)* Tìm nơi có số đếm nhỏ nhất với $c$ bất kì.

*(c)* Số đếm nhỏ nhất nhỏ hơn số đếm ở $x = 0$ theo thừa số nào? Lấy $c = 2$ với $V_0 = 10\,kT$, rồi với $V_0 = 1\,kT$.

*(d)* Chất khí được làm nóng. Vạch tốt nhất dời về phía nào, phía chặt hay phía rộng?
:::

::: exercise exr:top-ring-opens {level=3 kind=computation}
Một vòng bốn nguyên tử carbon, cyclobutane (xiclobutan), mở ra và vỡ thành hai nửa. Một tuyển tập các hằng số đo được cho $\log_{10}(A\ \mathrm{s}) = 15{,}6$ ở gần 725 K [@benson1970].

*(a)* Một cái đỉnh có đúng những trạng thái của thung lũng, ở mỗi nhiệt độ, sẽ có $A = \mathrm{e}\,kT/h$. Thừa số $\mathrm{e}$ từ đâu ra? Tính $A$ này ở 725 K.

*(b)* Cái đỉnh thật có số trạng thái mở nhiều hơn mấy lần?

*(c)* Giả sử ở trên đỉnh, vài dao động cứng đã trở thành dao động mềm, với 100, 150, 200 và 300 cm⁻¹. Các dao động cứng được tính là 1. Bạn cần bao nhiêu trong bốn dao động này để có (b)?

*(d)* Phép đếm *không* cho bạn biết điều gì về cái đỉnh này?
:::

::: exercise exr:top-breaks-the-bound {level=3 kind=data}
Năm phản ứng trong chất khí, với thừa số $A$, hoặc $k_\mathrm{r}$ cho phản ứng cuối cùng, tính bằng cm³/s. Bốn phản ứng đầu là số đo [@atkinson2004]. Phản ứng cuối được tính ra cho 353 K, và gần như không có ngọn đồi nào [@salthammer2023].

| Phản ứng | $A$, cm³/s | các quả cầu, cm³/s |
| --- | ---: | ---: |
| $\ce{O + O3}$ | $8{,}0\times10^{-12}$ | $4{,}2\times10^{-10}$ |
| $\ce{HO + H2}$ | $7{,}7\times10^{-12}$ | $1{,}1\times10^{-9}$ |
| $\ce{HO + O3}$ | $1{,}7\times10^{-12}$ | $4{,}1\times10^{-10}$ |
| $\ce{NO2 + O3}$ | $1{,}4\times10^{-13}$ | $3{,}0\times10^{-10}$ |
| $\ce{H3O+}$ + acetone (axeton) | $3{,}4\times10^{-9}$ | $2{,}5\times10^{-10}$ |

Các quả cầu của bốn hàng đầu cũng là những thừa số $A$, có kèm căn bậc hai của e (@eq:top-hard-balls cho hằng số không có căn ấy). Các quả cầu của hàng cuối là chính hằng số ở 353 K, vì ở hàng đó phía bên kia cũng là một hằng số.

*(a)* Phản ứng nào vượt qua giới hạn của các quả cầu? Vượt mấy lần?

*(b)* Nó có vi phạm @law:top-upper-bound không? Hãy nói trong hai giới hạn, cái nào là một định luật và cái nào chỉ là một mô hình.

*(c)* Ở cặp này có gì khác? Cái vạch khó qua nhất nằm ở đâu?

*(d)* Hãy tìm bước sai: "$\ce{NO2 + O3}$ có $A$ nhỏ, nên ngọn đồi của nó cao."
:::

::: exercise exr:top-leaves-a-surface {level=3 kind=context}
Một nguyên tử 40 u nằm trong một chỗ lõm của một bề mặt phẳng ở 100 K (@fig:top-flat-surface). Ở đó nó dao động theo ba hướng, mỗi hướng có 40 cm⁻¹. Để rời đi, nó trèo thẳng lên. Ở trên đỉnh, nó bay tự do dọc theo bề mặt, trên diện tích của một chỗ lõm, 0,10 nm². Đây là những con số do chúng tôi đặt ra cho một nguyên tử giống argon (agon).

*(a)* Ở trên đỉnh, bao nhiêu trạng thái bay dọc theo bề mặt đang mở? Trước hết hãy tính $\Lambda$.

*(b)* Trong chỗ lõm có bao nhiêu trạng thái mở?

*(c)* Tìm thừa số đứng trước cái giá.

*(d)* Trung bình nguyên tử ở lại bao lâu, nếu đường ra tốn 10 kJ/mol? Còn nếu tốn 20 kJ/mol?

*(e)* Cái đỉnh này chặt hay lỏng? Điều gì thay đổi nếu ở trên đỉnh nguyên tử không bay được dọc theo bề mặt?
:::

::: figure fig:top-flat-surface {fig=p6-14-problem-flat-surface width=0.97}
Cho @exr:top-leaves-a-surface. Một nguyên tử dao động trong một chỗ lõm. Một nguyên tử khác ở trên đỉnh, ở đó nó bay dọc theo bề mặt, trên diện tích của một chỗ lõm. Hình vẽ minh hoạ.
:::
