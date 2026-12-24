---
title: Electron gần tốc độ ánh sáng
source: content/I1-main-group-chemistry/13-mercury-and-the-inert-pair/03-electrons-near-the-speed-of-light.md
source_hash: a93ab166
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong Tập P1 có một công thức kèm theo một dòng chữ nhỏ: *với hạt nhân nặng, kết quả hơi thấp*. Đó là năng lượng của một electron quanh một hạt nhân có điện tích $Z$ (@eq:pul-one-electron). Vì sao thấp, và vì sao chỉ thấp với các hạt nhân nặng? Không ai đo sai cả. Chính công thức đã bỏ sót Einstein.

## Electron đầu tiên nhanh bao nhiêu? {#sec:ine-speed}

Hãy đặt một electron quanh một hạt nhân có $Z$ proton, trên vòng tròn nhỏ nhất của Bohr (@mod:lin-bohr). Nó bị giữ với $13{,}6\,Z^2$ eV, và năng lượng chuyển động của nó cũng lớn bằng thế. Vậy electron của hydrogen đi được 2190 km trong một giây. Nhanh thật, nhưng ánh sáng còn nhanh hơn 137 lần. Năng lượng đi theo bình phương của tốc độ, nên tốc độ đi theo chính $Z$:

$$ \frac{v}{c} = Z\alpha, \qquad \alpha = \frac{1}{\qty{137.036}{}}. $$ {#eq:ine-speed}

Con số $\alpha$ gọi là hằng số cấu trúc tinh tế. Bạn tự tìm ra công thức này trong @exr:ine-derive-speed.

::: figure fig:ine-speed {fig=i1-13-speed-of-the-first-electron width=0.95}
Tốc độ của electron đầu tiên tính theo phần của tốc độ ánh sáng, và độ co đi theo tốc độ ấy. Vàng, thuỷ ngân và chì được đánh dấu. Đường trên thì thẳng, đường dưới thì không.
:::

Với carbon, phần ấy là 4 phần trăm. Với kẽm là 22, với thuỷ ngân là 58. Hơn nửa tốc độ ánh sáng, trong một giọt mà bạn thấy đang nằm yên.

Tốc độ làm thay đổi điều gì? Ở những tốc độ gần $c$, khi bị đẩy, electron đáp lại như thể nó nặng hơn. Hệ số ấy là $\gamma$:

$$ \gamma = \frac{1}{\sqrt{1 - (v/c)^2}}. $$ {#eq:ine-gamma}

Mà bán kính của một vòng tròn Bohr tỉ lệ nghịch với khối lượng. Vậy một electron "nặng hơn" chạy trên một vòng tròn nhỏ hơn.

::: model mod:ine-fast-electron (Electron đầu tiên chạy nhanh) {lean="none: một mô hình để ước tính"}
Electron trong cùng của một nguyên tử có $Z$ proton chuyển động với $v = Z\alpha c$. Thuyết tương đối làm quỹ đạo của nó co lại theo hệ số
$$ \frac{r}{r_0} = \frac{1}{\gamma} = \sqrt{1 - (Z\alpha)^2}. $$ {#eq:ine-shrink}

**Những gì chúng tôi bỏ qua.** Các electron khác, spin, và việc electron không hề chạy trên một vòng tròn. Mô hình này dành cho electron 1s. Với electron lớp ngoài, không ai lấy được con số nào từ nó: muốn có số thì phải tính toán đầy đủ.
:::

::: example ex:ine-gamma (Kẽm so với thuỷ ngân)
*Thuỷ ngân, $Z = 80$.* $v/c = 80/137{,}036 = 0{,}584$. Bình phương của nó là 0,341, vậy $\gamma = 1/\sqrt{0{,}659} = 1{,}23$ và $r/r_0 = 0{,}812$. Quỹ đạo nhỏ đi 19 phần trăm.

*Kẽm, $Z = 30$.* $v/c = 0{,}219$, $\gamma = 1{,}025$, và quỹ đạo nhỏ đi 2,4 phần trăm.

Từ kẽm đến thuỷ ngân, tốc độ tăng 2,7 lần, còn độ co tăng gần 8 lần. Thế là nhiều hơn quy luật bình phương một chút. Đó cũng là lí do không ai thấy thiếu Einstein trong hoá học của bốn chu kì đầu.
:::

## Từ trong ra ngoài {#sec:ine-outside}

Đến đây bạn nên cãi lại. Hoá học là việc của các electron *lớp ngoài*. Các electron 6s của thuỷ ngân ở xa hạt nhân, và chỉ thấy một phần nhỏ điện tích của nó. Việc gì chúng phải bận tâm?

Vì chúng không ở ngoài mãi. Một electron s có cơ hội nhỏ, nhưng có thật, để ở sát hạt nhân (@sec:pul-penetration). Mỗi lần đi qua đó, nó nhanh như những electron vẫn sống ở đó. Vì thế cả orbital 6s co vào và nằm ở mức năng lượng thấp hơn. Các electron d và f hiếm khi đến gần hạt nhân. Điều chúng nhận thấy là bây giờ các electron s và p che hạt nhân kĩ hơn. Chúng bị hút yếu đi. Vì thế chúng dịch *ra*, và nằm cao hơn.

::: figure fig:ine-orbit-shrinks {fig=i1-13-orbit-shrinks width=1 interactive=raise-the-charge}
Thuyết tương đối làm gì với một nguyên tử. Các orbital s co vào, các orbital d dịch ra. Kích thước của vòng tròn 1s lấy từ @eq:ine-shrink. Các thay đổi ở bên ngoài được vẽ lớn hơn thật và chỉ cho biết hướng.
:::

::: pitfall pit:ine-outer-electron (Không dùng cho electron lớp ngoài)
Trang này cho bạn một con số cho electron 1s và một hướng cho các electron khác. Nếu bạn đưa electron lớp ngoài của vàng vào @eq:ine-shrink, bạn cũng được một con số. Nó chẳng có nghĩa gì.
:::

## Bốn điều bạn nhìn thấy được {#sec:ine-four-things}

**Thuỷ ngân giữ electron của mình.** Orbital 6s đã co vào, nên các electron của nó đắt: 10,44 eV cho electron đầu tiên, so với 8,99 của cadmium. Đó là chỗ quay đầu trong bảng ở @fig:ine-group-12. Còn một lí do thứ hai đẩy về cùng một hướng. Trước thuỷ ngân là 14 nguyên tố đang làm đầy lớp 4f, mà electron f thì che kém.

**Thuỷ ngân chảy.** Năm 2013, một nhóm nghiên cứu đã tính sự nóng chảy của thuỷ ngân từ lực giữa các nguyên tử, một lần có thuyết tương đối và một lần không có. Thuyết ấy hạ điểm nóng chảy xuống 105 K [@calvo2013]. Cộng số ấy vào 234 K đo được, thì thuỷ ngân sẽ nóng chảy ở gần 66 °C. Trên tay bạn, nó sẽ là một đồng xu.

::: figure fig:ine-melts-early {fig=i1-13-mercury-melts-early width=0.85}
Điểm nóng chảy của thuỷ ngân như nó vốn thế, và như nó sẽ thế nếu có thêm 105 K mà thuyết tương đối đã lấy đi. Thanh trên là phép cộng của chúng tôi từ một kết quả tính toán, và không ai đo được nó [@calvo2013].
:::

**Vàng có màu vàng.** Một kim loại trông trắng như bạc khi nó hắt trả mọi màu nhìn thấy được. Muốn lấy ánh sáng, một electron phải leo từ dải d lên các mức ở gần đỉnh của dải s. Trong vàng, các electron d nằm cao hơn và các electron s nằm thấp hơn so với khi không có thuyết tương đối, nên quãng leo này ngắn. Nó bắt đầu ở gần 2 eV, trong vùng ánh sáng nhìn thấy. Vàng lấy phần xanh lam và gửi trả phần còn lại. Trong một phép tính không có thuyết tương đối, quãng leo bắt đầu ở 3,5 eV, trong vùng tử ngoại [@romaniello2005]. Thứ vàng ấy sẽ trông như bạc.

::: figure fig:ine-gold {fig=i1-13-gold-yellow-silver-white width=1}
Chỗ vàng bắt đầu lấy ánh sáng, trong một phép tính có thuyết tương đối và một phép tính không có. Tập I3 kể đầy đủ về màu của kim loại. Số liệu: [@romaniello2005].
:::

**Chì giữ lại cặp electron của mình.** Chính lực hút giữ các electron 6s của thuỷ ngân cũng giữ chúng trong $\ce{Pb^2+}$. Trao chúng cho một oxygen hay một chlorine thì tốn hơn ở thiếc. Đó là phần còn thiếu của @def:ine-inert-pair-effect.

## Bình ắc quy trong ô tô {#sec:ine-battery}

Nếu với chì số +4 nằm ở trên cao, thì $\ce{PbO2}$ là một chất oxi hoá mạnh. Hãy đặt nó cạnh chì kim loại, trong sulfuric acid, và cả hai kết thúc ở +2:

$$ \ce{Pb + PbO2 + 2 H2SO4 -> 2 PbSO4 + 2 H2O}. $$

Ngăn pin này đã làm nổ máy ô tô hơn một trăm năm nay. Bao nhiêu phần điện áp của nó là nhờ thuyết tương đối?

::: example ex:ine-battery (Phần lớn một bình ắc quy ô tô)
Năm 2011, năm tác giả tính năng lượng của mọi chất trong phản ứng này hai lần, một lần có và một lần không có thuyết tương đối [@ahuja2011]. Khi có, mỗi ngăn cho 2,13 V. Giá trị đo được là 2,11, vậy phép tính là tốt. Khi không có, mỗi ngăn chỉ cho 0,39 V.

Hiệu số là $2{,}13 - 0{,}39 = \qty{1.74}{V}$, và phần của nó là $1{,}74/2{,}13 = 0{,}82$. Thuyết tương đối làm ra bốn phần năm điện áp. Sáu ngăn nối tiếp nhau sẽ cho $6 \times 0{,}39 = \qty{2.3}{V}$ thay cho 12,8, và động cơ sẽ không quay.
:::

::: figure fig:ine-battery {fig=i1-13-battery-with-and-without width=0.9}
Một ngăn của bình ắc quy ô tô: số đo được, số tính khi có thuyết tương đối, và số tính khi không có. Số liệu: [@ahuja2011].
:::

Hãy so với lời đoán của bạn ở trang đầu. Phần lớn hiệu ứng nằm ở $\ce{PbO2}$, chất mà trong đó chì đã mất cặp 6s của mình. Các tác giả kết thúc bài báo bằng câu này: "Finally, we note that cars start due to relativity." Nghĩa là: cuối cùng, chúng tôi lưu ý rằng ô tô nổ máy được là nhờ thuyết tương đối. [@ahuja2011]

::: misconception mis:ine-relativity (Thuyết tương đối là chuyện của tên lửa)
*"Thuyết tương đối chỉ quan trọng với tên lửa và máy gia tốc hạt. Trong hoá học nó quá nhỏ."* Chúng tôi không tìm thấy nghiên cứu nào đếm xem bao nhiêu người học nghĩ như thế. Nhưng nghĩ thế thì dễ, vì trong ống nghiệm chẳng có gì chuyển động nhanh.

Chỗ nhầm là nhìn vào ống nghiệm, còn @sec:ine-speed nhìn vào trong nguyên tử. Các nguyên tử trong ống thì chậm, còn các electron ở sâu bên trong thì không. Một tên lửa rời Trái Đất với chừng 11 km trong một giây. Electron đầu tiên của thuỷ ngân đi được 175 000. @fig:ine-misconception-relativity đặt cả hai trên cùng một đường.
:::

::: figure fig:ine-misconception-relativity {fig=i1-13-misconception-relativity width=1}
Bên trái, bị gạch chéo: ý nghĩ rằng tên lửa mới là chỗ của thuyết tương đối. Bên phải: các tốc độ tính theo phần của tốc độ ánh sáng. Thanh của tên lửa mỏng quá, không nhìn thấy được.
:::

::: figure fig:ine-check-trust {fig=i1-13-check-trust-the-estimate width=0.95}
Dùng cho phần tự kiểm tra: năm electron, và số ước tính của @eq:ine-shrink cho mỗi electron.
:::

::: check chk:near-the-speed-of-light
1. Với electron nào trong năm electron ở @fig:ine-check-trust thì bạn được dùng số ước tính? Ở đâu nó đúng mà chẳng để làm gì? Ở đâu nó chỉ sai hướng?
2. Thiếc đứng trên chì. $v/c$ của thiếc lớn bao nhiêu? Bạn có chờ đợi một bình ắc quy bằng thiếc chạy tốt không?
3. Một người bạn nói: "Trong thuỷ ngân, các electron lớp ngoài chuyển động với 58 phần trăm tốc độ ánh sáng." Chỗ nào đúng, chỗ nào không?
4. Vàng và bạc có cùng một kiểu cấu hình lớp ngoài. Trong hai kim loại, kim loại nào có năng lượng ion hoá thứ nhất cao hơn, và vì sao điều đó trái quy luật?
:::

Một electron nhanh làm cho thuỷ ngân thành một chất lỏng có hơi. Hơi ấy đi vào phổi. Mục sau nói về con người.
