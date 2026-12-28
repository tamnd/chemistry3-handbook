---
title: Trong suốt mà vẫn là dây dẫn
source: content/M3-materials-chemistry/09-light-in-solids/04-clear-and-yet-a-wire.md
source_hash: 79f777be
translator: agent:vi-2026-12
reviewed_by: ""
---
Chạm vào màn hình điện thoại, và nó biết ngón tay bạn ở đâu. Có những sợi dây nằm trên hình ảnh, mà bạn không thấy chúng. Pin mặt trời cần cùng một mẹo ấy, và mọi chiếc đèn phẳng cũng vậy. Công việc là: *cho ánh sáng qua, và mang một dòng điện.* Chất rắn nào làm được?

## Hai điều mong muốn chống nhau {#sec:lum-two-wishes}

Nếu mỗi lần chỉ đòi một điều thì câu trả lời dễ.

*Trong suốt* nghĩa là không photon nhìn thấy nào tìm được một bậc. Vùng cấm phải rộng hơn 3,1 eV. Thuỷ tinh làm được, và thuỷ tinh là chất cách điện. Hơi ấm không đưa được electron nào qua một vùng cấm như thế.

*Dẫn điện* nghĩa là có những electron tự do, và ngay phía trên chúng có chỗ trống. Đồng và bạc làm được, và chúng là gương. Một lớp màng bạc chỉ cho hai phần ba ánh sáng lục đi qua khi nó mỏng cỡ 10 nm. Đó là khoảng bốn mươi lớp nguyên tử.

::: figure fig:lum-wishes {fig=m3-09-two-wishes-that-fight width=1}
Ba cách lấp đầy các vùng. Chất cách điện trong suốt và không dẫn điện. Kim loại dẫn điện và là một tấm gương. Chất thứ ba có vùng cấm của chất thứ nhất và vài electron tự do trong vùng trên.
:::

Lối ra nằm ở bên phải của @fig:lum-wishes. Lấy một chất rắn có vùng cấm rộng, rồi từ bên ngoài đưa *vài* electron vào vùng trống của nó. Đây là mẹo của @sec:mse-levels-in-gap: một nguyên tử lạ thừa một electron. Thiếc trong indium oxide làm được việc ấy. Một ion indium góp ba electron vào các liên kết, còn một ion thiếc góp bốn. Electron thứ tư tự do. Antimony trong tin oxide và nhôm trong zinc oxide cũng làm như vậy.

::: definition def:lum-clear-conductor (Chất dẫn điện trong suốt) {concept=transparent-conductor lean="none: định nghĩa của một loại chất rắn, không có gì để chứng minh"}
**Chất dẫn điện trong suốt** là một chất rắn có vùng cấm rộng hơn 3,1 eV, và có nhiều electron tự do trong vùng trên đến mức nó mang dòng điện như một kim loại dẫn kém. Người ta dùng nó ở dạng màng, mỏng hơn một bước sóng.
:::

"Vài" ở đây là một con số lớn. Một lớp màng indium oxide có thiếc chứa $1{,}2 \times 10^{27}$ electron tự do trong một mét khối [@korneluk2023]. Một nguyên tử phosphorus giữa năm triệu nguyên tử silicon đem lại $10^{22}$, ít hơn một trăm nghìn lần (@sec:mse-levels-in-gap). Đồng có $8{,}5 \times 10^{28}$, nhiều hơn bảy mươi lần [@wikipediachargecarrierdensity2026]. Chất dẫn điện trong suốt đứng giữa hai thứ, và gần kim loại hơn nhiều.

## Gương bắt đầu từ đâu {#sec:lum-mirror-edge}

Nhưng các electron tự do làm thành gương, như trong mọi kim loại. Sao ở đây lại không?

Vì chúng có quán tính. Điện trường của ánh sáng đẩy các electron tự do qua lại. Khi ánh sáng dao động chậm, chúng theo kịp. Chúng di chuyển sao cho điện trường trong chất rắn bị triệt tiêu, và ánh sáng bị hắt lại. Khi ánh sáng dao động quá nhanh, chúng không theo kịp. Chúng hầu như không nhúc nhích, và ánh sáng đi qua. Ranh giới giữa hai trường hợp tuỳ vào số electron cùng chia nhau công việc. Với nhiều electron, ranh giới nằm ở tần số cao, tức là ở bước sóng ngắn.

Với một chất rắn có $n_\mathrm{e}$ electron tự do trong mỗi mét khối, ranh giới nằm gần

$$\lambda_\mathrm{m} = 2\pi c\,\sqrt{\frac{\varepsilon_0\,\varepsilon_\infty\,m^*}{n_\mathrm{e}\,e^2}}$$ {#eq:lum-mirror-edge}

Ánh sáng có bước sóng *ngắn hơn* thì đi qua, còn ánh sáng có bước sóng *dài hơn* thì bị hắt lại. Ở đây $\varepsilon_0$ là hằng số điện. Con số $\varepsilon_\infty$ cho biết các electron liên kết ngả theo đến đâu, và nó gần bằng $n^2$. Khối lượng $m^*$ là khối lượng mà electron có vẻ như có trong tấm lưới của chất rắn. Chúng tôi chỉ nêu công thức ra. Cốt lõi của nó là một căn bậc hai: *gấp bốn số electron, còn một nửa bước sóng.*

::: example ex:lum-clear-film (Hai lớp màng và một kim loại)
*Gương bắt đầu từ đâu khi có $10^{27}$ electron trong một mét khối? Lấy $\varepsilon_\infty = 4$ và $m^*$ bằng 0,35 lần khối lượng của electron.*

*Căn bậc hai.* $\varepsilon_0 \varepsilon_\infty m^* = 8{,}854 \times 10^{-12} \times 4 \times 0{,}35 \times 9{,}109 \times 10^{-31} = 1{,}129 \times 10^{-41}$. Và $n_\mathrm{e} e^2 = 10^{27} \times (1{,}602 \times 10^{-19})^2 = 2{,}567 \times 10^{-11}$. Căn bậc hai của tỉ số là $6{,}63 \times 10^{-16}$ s.

*Mép gương.* $2\pi \times 2{,}998 \times 10^{8} \times 6{,}63 \times 10^{-16} = 1{,}25 \times 10^{-6}$ m, tức là 1,25 µm. Đó là hồng ngoại. Toàn bộ ánh sáng nhìn thấy đi qua.

*Ít hơn mười lần.* Với $10^{26}$, mép dời đến $1{,}25 \times \sqrt{10} = 3{,}95$ µm.

*Đồng.* Với $8{,}5 \times 10^{28}$ electron, $\varepsilon_\infty = 1$ và khối lượng đầy đủ, mép nằm ở 0,115 µm. Đó là sâu trong vùng tử ngoại. Toàn bộ ánh sáng nhìn thấy gặp một tấm gương.

*Nhìn lại.* Hai số đưa vào, 4 và 0,35, là do chúng tôi tự chọn cho loại oxide này. Một lớp màng indium oxide có thiếc, khi đo, đổi từ trong suốt sang gương ở 1,26 µm [@polyanskiy2024]. Vậy độ lớn thì đúng.
:::

Các phép đo trên màng tin oxide cho thấy sự thay đổi ấy gắt đến đâu. Một lớp màng không được cho thêm nguyên tử lạ nào có $3{,}3 \times 10^{26}$ electron trong một mét khối. Nó cho 72 phần trăm ánh sáng hồng ngoại từ 1,4 đến 2,5 µm đi qua. Một lớp có antimony có $1{,}0 \times 10^{27}$ và dày hơn một chút. Nó cho 1,3 phần trăm đi qua. Còn với ánh sáng nhìn thấy, hai lớp cho 78 và 65 phần trăm đi qua [@ramzan2026].

::: figure fig:lum-edge {fig=m3-09-edge-of-the-mirror width=1 interactive=move-the-mirror-edge}
Một lớp màng 150 nm trên thuỷ tinh, tính bằng mô hình của @eq:lum-mirror-edge. Hình vẽ phần đi qua theo bước sóng, cho hai số electron. Dải màu đánh dấu ánh sáng nhìn thấy.
:::

Vậy một kim loại *có thể* trong suốt. Nó chỉ cần có đủ ít electron. Còn chất dẫn điện trong suốt *là* một tấm gương, với thứ ánh sáng mà bạn không thấy. Hãy nhớ lấy điều này. Một lớp màng cho nắng vào và hắt hơi ấm trở lại nghe như dành cho cửa sổ, và ta sẽ gặp nó ở @sec:lum-silver.

## Bao nhiêu ôm cho một ô vuông {#sec:lum-square}

Lớp màng dẫn điện tốt đến đâu? Gọi độ dẫn điện là $\kappa$ và độ dày là $d$. Một mảnh dài $L$ và rộng $b$ có điện trở

$$\frac{L}{\kappa\, d\, b} = \frac{1}{\kappa d}\cdot\frac{L}{b}$$

Dòng điện chạy dọc theo $L$. Với một ô vuông thì $L = b$, và thừa số thứ hai bằng 1. *Một ô vuông của một lớp màng chỉ có một điện trở, dù nó to bằng con tem hay bằng cái bàn.*

$$R_\square = \frac{1}{\kappa\, d}$$ {#eq:lum-square}

Ô vuông lớn hơn thì dài hơn, điều này cản dòng điện, và cũng rộng hơn, điều này giúp dòng điện đúng bằng ấy lần (@fig:lum-square). Một dải dài gấp mười lần chiều rộng là một hàng mười ô vuông.

::: figure fig:lum-square {fig=m3-09-square-of-a-film width=1}
Vì sao cỡ của ô vuông không quan trọng. Bốn ô vuông nhỏ, hai ô nối tiếp nhau và hai ô cạnh nhau, có chung điện trở bằng của một ô.
:::

Lớp màng đã đo dày 70 nm, cho 85 phần trăm ánh sáng đi qua, và có $1/\kappa = 5{,}2 \times 10^{-6}$ Ω m [@korneluk2023]. Một ô vuông của nó có $5{,}2 \times 10^{-6}/(70 \times 10^{-9}) = 74$ Ω. Như thế là đạt yêu cầu của trang mở đầu, dưới 100 Ω. Cũng lớp màng ấy mà bằng đồng thì có khoảng 0,24 Ω, và bạn sẽ thấy mặt mình trong đó.

Có làm được lớp màng tốt hơn không? Có ba tay nắm để vặn, và mỗi tay nắm có cái giá của nó.

- *Dày hơn.* Dày gấp đôi thì số ôm còn một nửa. Nhưng nhiều ánh sáng bị giữ lại hơn trên đường đi, và màng có thể nứt khi uốn màn hình.
- *Nhiều electron hơn.* Độ dẫn điện tăng. Nhưng mép gương dời về phía ánh sáng nhìn thấy. Ở $3 \times 10^{27}$, nó đứng ở 0,72 µm, và màu đỏ bắt đầu nhạt đi.
- *Electron có đường đi dài hơn.* Cách này không tốn chút ánh sáng nào. Vì vậy người làm loại màng này chăm lo cho trật tự, cho hạt sạch và cho ít khuyết tật.

::: informal (Indium đi đâu)
Phần lớn lượng indium mà thế giới dùng đi vào những lớp màng như thế cho màn hình phẳng [@usgsindium2025]. Năm 2024, người ta sản xuất khoảng 1080 t. Vì vậy nhiều nhóm đang tìm một lớp màng không cần đến nó. Tin oxide có antimony đã tiến xa: $5{,}3 \times 10^{-6}$ Ω m với $1{,}0 \times 10^{27}$ electron trong một mét khối [@ramzan2026]. Con số này gần bằng giá trị ở trên. Các electron của nó di chuyển cũng dễ gần như thế. Một nguyên tố hiếm đến đâu, và từ đó sinh ra điều gì, là chuyện của Chương 14.
:::

::: check chk:lum-clear-or-not
::: figure fig:lum-check-clear {fig=m3-09-check-clear-or-not width=1}
Phần ánh sáng đi qua ba lớp màng dày như nhau, tính bằng mô hình của @eq:lum-mirror-edge.
:::

1. Lớp màng nào có nhiều electron tự do nhất, và lớp nào có ít nhất?
2. Bạn lấy lớp màng nào cho màn hình? Nêu cả hai nửa của lí do.
3. Lớp màng A được thêm electron cho đến khi có gấp bốn. Mép của nó dời đến đâu?
4. Một dải màng dài 60 mm và rộng 5 mm, với 74 Ω cho mỗi ô vuông. Điện trở của nó từ đầu này đến đầu kia là bao nhiêu?
:::
