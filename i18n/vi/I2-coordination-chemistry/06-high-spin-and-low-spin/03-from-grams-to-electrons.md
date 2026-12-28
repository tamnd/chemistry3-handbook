---
title: Từ gam đến electron
source: content/I2-coordination-chemistry/06-high-spin-and-low-spin/03-from-grams-to-electrons.md
source_hash: 1fe994a3
translator: agent:vi-2026-12
reviewed_by: ""
---

Cân cho lực kéo lên một gam. Ta muốn biết trong một ion có mấy electron không có bạn ghép cặp. Giữa hai điều ấy có ba bước: từ gam sang mol, từ một nhiệt độ sang mọi nhiệt độ, và từ lực kéo sang số electron.

## Bước thứ nhất: từ gam sang mol {#sec:spn-from-grams}

Hãy nhân với khối lượng của một mol. Một gam muối màu lục có độ cảm từ $41{,}5\times10^{-6}\ \unit{cm^3/g}$, và một mol của nó nặng 278,0 g. Vậy một mol có $11\,537\times10^{-6}\ \unit{cm^3/mol}$.

Đó là cái mà cân nhận ra, và nó là tổng của một lực kéo và một lực đẩy. Mọi lớp đầy trong muối, của sulfate, của nước và ở sâu trong sắt, đều bị đẩy ra. Ta lại muốn biết riêng lực kéo của các electron độc thân.

::: figure fig:spn-closed-shells {fig=i2-06-closed-shells-push-back width=1}
Một mol ammonium nickel sulfate ở 287 K. Các lớp đầy lấy bớt 195 trong số 4413 của hai electron độc thân, chưa đến một phần hai mươi.
:::

Lực đẩy lớn chừng nào? Hãy lấy một muối cấu tạo giống như thế mà không có electron độc thân, rồi đọc số của nó trong cùng bảng ấy. Kẽm sulfate ngậm bảy phân tử nước có $-0{,}48\times10^{-6}$ cho một gam, tức là $-138\times10^{-6}$ cho một mol. Kẽm(II) to gần bằng sắt(II). Vậy ta dùng luôn số 138 cho muối màu lục: sắt trong đó kéo với $11\,537 + 138 = 11\,675$ phần triệu. Phép hiệu chỉnh này vào khoảng 1 %, có sai chút ít cũng không hại gì.

::: pitfall
**Coi chừng dấu.** Lực đẩy của các lớp đầy là số âm, và cân đã tính nó vào rồi. Muốn được riêng phần của electron độc thân, hãy *trừ đi số âm ấy*, tức là cộng thêm độ lớn của nó. Nếu số đã hiệu chỉnh lại nhỏ hơn số từ cân thì bạn đã nhầm dấu.
:::

## Bước thứ hai: lạnh thì mạnh hơn {#sec:spn-cold}

::: figure fig:spn-cold {fig=i2-06-cold-is-stronger width=1}
Một mol muối manganese $\ce{(NH4)2Mn(SO4)2.6H2O}$ từ 15 đến 290 K, theo bảng năm 1929 [@ict1929]. Đường cong màu xám là 4,375 chia cho nhiệt độ.
:::

Trong các phòng thí nghiệm cách đây một trăm năm, người ta đã nhúng những ống như thế vào không khí lỏng và hydrogen lỏng. Kết quả ở trong @fig:spn-cold. Ở 15 K, lực kéo mạnh gấp hai mươi lần trong phòng ấm.

Lí do chính là điều nói ở cuối @sec:spn-not-like-a-nail. Từ trường chỉ thu được một phần dôi nhỏ trong cả đám đông, vì chuyển động nhiệt chống lại nó. Nhiệt ít đi thì phần dôi lớn lên. Lớn lên bao nhiêu? Lạnh hơn hai mươi lần thì mạnh gấp hai mươi lần. Vậy lực kéo nhân với nhiệt độ phải luôn cho cùng một số.

::: figure fig:spn-flat {fig=i2-06-times-temperature-is-flat width=1 interactive=times-temperature-is-flat}
Độ cảm từ nhân với nhiệt độ của bốn muối có cùng kiểu tinh thể và bốn kim loại khác nhau. Các đường đứt nét là giá trị ứng với hai, ba, bốn và năm electron độc thân. Trong hình động, bạn chọn số electron độc thân và nhiệt độ.
:::

::: law law:spn-curie (Định luật Curie) {lean="none: một định luật rút ra từ phép đo, phần dưới có lập luận cho một electron"}
Nếu các ion của một chất không ảnh hưởng đến nhau, nếu số electron độc thân của chúng không đổi, và nếu lực kéo chỉ do spin mà ra, thì $\chi_\mathrm{m}T$ không phụ thuộc vào nhiệt độ.
:::

Hãy xem lại @fig:spn-flat với định luật này trong đầu. Manganese phẳng hết mức, từ 15 K lên đến nhiệt độ phòng. Nickel gần như phẳng. Nhưng sắt tăng thêm một phần năm, còn cobalt tăng hơn một nửa. Ở hai muối này, lực kéo không chỉ do spin mà ra, nên điều kiện cuối của định luật không được thoả mãn. Ta sẽ trở lại chuyện này ở @sec:spn-orbit.

## Bước thứ ba: từ lực kéo sang số electron {#sec:spn-staircase}

Bốn đường đứt nét trong @fig:spn-flat nằm ở 1; 1,875; 3 và 4,375. Hãy nhân mỗi số với 8. Bạn được 8, 15, 24 và 35, tức là $2\times4$, $3\times5$, $4\times6$ và $5\times7$. Số electron độc thân nhân với chính số ấy cộng hai. Quy tắc này lạ, nhưng nó có lí do.

::: derivation der:spn-where-the-rule-comes-from (Một chia cho T, rồi n nhân n cộng hai: từ đâu mà ra) {lean="none: một lập luận cho từ trường nhỏ; tổng cho mọi n chỉ được kiểm tra với năm số"}
*Bước 1: một electron có hai vị trí.* Nam châm của nó mạnh bằng một *magneton Bohr* $\mu_\mathrm{B}$, và trong từ trường $B$, ta thấy nó thuận chiều hoặc ngược chiều với trường. Thuận chiều thì năng lượng thấp hơn một lượng $\mu_\mathrm{B}B$, ngược chiều thì cao hơn đúng lượng ấy.

*Bước 2: đếm phần dôi.* Nhiệt đưa electron vào cả hai vị trí, nhưng vào vị trí thấp nhiều hơn một chút. Khi $\mu_\mathrm{B}B$ còn nhỏ so với $k_\mathrm{B}T$, phần dôi chiếm tỉ lệ $\mu_\mathrm{B}B/k_\mathrm{B}T$ trong tất cả. Với 1 tesla và 300 K, tỉ lệ này là 0,0022.

*Bước 3: nhân lên.* Mỗi electron trong phần dôi góp $\mu_\mathrm{B}$. Vậy tính trung bình, nam châm của một electron là $\mu_\mathrm{B}^2B/k_\mathrm{B}T$. Nhiệt độ nằm ở mẫu số. Đó là định luật Curie.

*Bước 4: nhiều electron độc thân.* Các electron có spin giống nhau đứng cạnh nhau thì quay như một nam châm lớn. Với $n$ electron, nam châm ấy có $n+1$ vị trí dọc theo trường, với độ mạnh $n$, $n-2$, cứ thế xuống đến $-n$. Tính lại như ở bước 2 và 3 thì thay cho số 1, ta được trung bình của *bình phương* các độ mạnh ấy.

*Bước 5: lấy trung bình của các bình phương.* Với $n = 1$ được 1. Với $n = 2$, các độ mạnh là 2, 0 và $-2$, trung bình là $8/3$. Với $n = 3$ là 3, 1, $-1$ và $-3$, trung bình là $20/4 = 5$. Với 4 là $40/5 = 8$, và với 5 là $70/6 = 35/3$. Số nào cũng bằng $n(n+2)/3$.

*Bước 6: ghép lại.*
$$\chi_\mathrm{m}T = \frac{N_\mathrm{A}\mu_\mathrm{B}^2}{3k_\mathrm{B}}\,n(n+2) = \qty{0.125}{}\,n(n+2)\ \unit{K.cm^3/mol}.$$
Số 0,125 tính ra từ các hằng số của tự nhiên viết theo đơn vị cũ, còn việc nó gần một phần tám đến thế chỉ là tình cờ.
:::

Các nhà hoá học hay viết kết quả thành độ mạnh của một nam châm, tính bằng magneton Bohr. Đó là một cách viết khác của $\chi_\mathrm{m}T$, không có gì mới trong đó.

::: law law:spn-spin-only (Moment chỉ do spin) {lean="none: ở đây dùng làm quy tắc để so với số đo"}
*Moment hiệu dụng* của một ion được tính từ độ cảm từ đo được bằng công thức
$$\mu_\mathrm{eff} = \qty{2.828}{}\,\sqrt{\chi_\mathrm{m}T},$$
với $\chi_\mathrm{m}$ tính bằng $\unit{cm^3/mol}$ và $T$ tính bằng kelvin. Kết quả tính bằng magneton Bohr. Nếu chỉ có spin của $n$ electron độc thân góp vào, đó là **moment chỉ do spin**
$$\mu_\mathrm{eff} = \sqrt{n(n+2)}.$$
:::

::: figure fig:spn-staircase {fig=i2-06-staircase-of-moments width=1}
Các bậc là moment chỉ do spin ứng với 0 đến 7 electron độc thân. Các chấm là chín muối ở gần nhiệt độ phòng, tính ra từ bảng năm 1929 [@ict1929].
:::

::: example ex:spn-manganese-moment (Năm electron trong manganese)
*Câu hỏi.* Một gam $\ce{(NH4)2Mn(SO4)2.6H2O}$ có $37{,}8\times10^{-6}\ \unit{cm^3/g}$ ở 289,8 K. Một mol nặng 391,2 g, và các lớp đầy có $-195\times10^{-6}\ \unit{cm^3/mol}$. Manganese có mấy electron độc thân?

*Sang mol.* $37{,}8 \times 391{,}2 = 14\,787$, thêm phần của các lớp đầy được $14\,787 + 195 = 14\,982$, đều tính bằng phần triệu.

*Nhân với nhiệt độ.* $0{,}014982 \times 289{,}8 = 4{,}342$.

*Sang moment.* $2{,}828 \times \sqrt{4{,}342} = 5{,}89$.

*Sang số electron.* Bậc gần nhất trong @fig:spn-staircase là 5,92, ứng với $n = 5$. Bốn electron sẽ cho 4,90 và sáu sẽ cho 6,93.

*Con số ấy nói gì.* Manganese(II) có năm electron d, và cả năm đều độc thân. Với sáu phân tử nước ở quanh, nó có spin cao. Cái cân đã đếm được điều đó mà không nhìn vào electron nào.
:::

::: example ex:spn-ferricyanide (Sắt(III) với sáu cyanide)
*Câu hỏi.* Muối $\ce{K3[Fe(CN)6]}$ có $7{,}08\times10^{-6}\ \unit{cm^3/g}$ ở 294 K, khối lượng mol 329,3 g/mol, và các lớp đầy có $-119\times10^{-6}\ \unit{cm^3/mol}$. Spin cao hay spin thấp?

*Tính.* $7{,}08 \times 329{,}3 + 119 = 2450$ phần triệu, nhân với 294 K được 0,720, và moment là $2{,}828 \times \sqrt{0{,}720} = 2{,}40$.

*So sánh.* Spin cao với năm electron độc thân sẽ cho 5,92, spin thấp với một electron cho 1,73. Số tính ra gần 1,73 hơn và ở xa 5,92. Vậy là spin thấp.

*Con số ấy nói gì.* Nhưng 2,40 không phải là 1,73. Nó thậm chí không nằm trên bậc nào. Nếu bạn làm tròn thành 2,83, bạn sẽ được hai electron độc thân, mà điều ấy không thể có: năm electron thì để lẻ ra một, ba hoặc năm, không bao giờ hai. Vậy ion này có một electron độc thân *và thêm một cái gì nữa*.
:::

::: figure fig:spn-cyanide {fig=i2-06-cyanide-takes-four-away width=1}
Sắt(III) với sáu phân tử nước và với sáu cyanide. Bốn electron độc thân đã biến mất, thế mà moment đo được vẫn cao hơn moment của riêng một spin.
:::

## Cái phần thêm ấy là gì {#sec:spn-orbit}

::: figure fig:spn-orbit {fig=i2-06-orbit-adds-something width=1}
Moment đo được trừ đi moment chỉ do spin, của sáu ion ở gần nhiệt độ phòng, tính ra từ bảng năm 1929 [@ict1929].
:::

Trong @fig:spn-orbit, chromium(III) và manganese(II) nằm sát số 0. Nickel(II) và đồng(II) cao hơn một chút. Sắt(II) và nhất là cobalt(II) thì cao hơn hẳn.

Electron là một nam châm nhỏ nhờ spin của nó. Nếu nó còn đi vòng quanh hạt nhân được thì nó là một vòng dòng điện nhỏ, và đó cũng là một nam châm. Trong ion tự do, *phần do orbital* này lớn. Ở giữa sáu phối tử, phần lớn nó biến mất, vì các đám mây bị giữ ở những hướng nhất định. Nhưng với vài cách xếp, một phần của nó còn lại. Phần ấy lớn khi kệ dưới không được xếp đều, như ở sắt(II), ở cobalt(II) spin cao và ở sắt(III) spin thấp. Vì sao đúng những ion này, và lớn bao nhiêu, thì Tập I6 sẽ nói. Ở đây bạn chỉ cần nhớ: *số đo hơi cao quá không có nghĩa là có thêm một electron*.

::: example ex:spn-nickel-too-high (Ba phẩy hai ở nickel)
*Câu hỏi.* $\ce{(NH4)2Ni(SO4)2.6H2O}$ có $10{,}68\times10^{-6}\ \unit{cm^3/g}$ ở 286,6 K, khối lượng mol 395,0 g/mol, và các lớp đầy có $-195\times10^{-6}\ \unit{cm^3/mol}$. Hai electron độc thân, hay ba?

*Tính.* $10{,}68 \times 395{,}0 + 195 = 4414$ phần triệu, nhân với 286,6 K được 1,265, và moment là 3,18.

*So sánh.* Hai electron độc thân cho 2,83, ba cho 3,87. Số tính ra cao hơn số thứ nhất 0,35 và thấp hơn số thứ hai 0,69.

*Một lí lẽ chắc hơn.* Nickel(II) có tám electron d. Số electron chẵn thì số electron lẻ bạn cũng chẵn. Vậy ba là không thể, cân chỉ bao nhiêu cũng thế.

*Con số ấy nói gì.* Hai electron độc thân và một phần nhỏ do orbital. Trước khi hỏi bậc nào gần nhất, hãy hỏi ion ấy có thể ở những bậc nào.
:::

::: figure fig:spn-table {fig=i2-06-table-of-eight width=1}
Tám muối ở gần nhiệt độ phòng, tính ra từ bảng năm 1929 [@ict1929]. Với các muối của đồng và chromium, bảng không ghi nhiệt độ, và chúng tôi lấy 293 K.
:::

::: example ex:spn-gadolinium (Bảy electron trong gadolinium)
*Câu hỏi.* Với $\ce{Gd2(SO4)3.8H2O}$, giá trị ở 290 K là $72{,}9\times10^{-6}\ \unit{cm^3/g}$. Lượng muối chứa *một* mol gadolinium nặng 373,4 g, và các lớp đầy trong lượng ấy có $-137\times10^{-6}\ \unit{cm^3/mol}$. Có mấy electron độc thân?

*Tính.* $72{,}9 \times 373{,}4 + 137 = 27\,358$ phần triệu, nhân với 290 K được 7,93, và moment là 7,97.

*So sánh.* Bảy electron độc thân cho $\sqrt{7 \times 9} = 7{,}94$.

*Con số ấy nói gì.* Quy tắc này đúng cả ở ngoài khối d. Gadolinium(III) có bảy electron trong bảy orbital f, mỗi orbital một electron, và các phối tử không thay đổi được điều đó. Các đám mây f nằm sâu trong ion, nên khe nào cũng nhỏ xíu so với giá của một cặp. Hãy để ý khối lượng trong ví dụ này. Một đơn vị công thức có hai ion gadolinium, và ta đã chia cho hai ngay từ đầu.
:::

::: figure fig:spn-check-which-ion {fig=i2-06-check-which-ion width=1}
Ba muối, mỗi muối có một loại ion kim loại giữa sáu láng giềng. Ba ion ấy là chromium(III), manganese(II) và đồng(II).
:::

::: check chk:spn-which-ion
Hãy xem @fig:spn-check-which-ion.

1. Viết số electron độc thân lên từng thẻ.
2. Trên mỗi thẻ là ion nào?
3. Một trong ba là phức spin cao. Phức nào, và vì sao với hai phức kia, hai chữ "spin cao" chẳng nói lên điều gì?
4. Ở cùng nhiệt độ, lực kéo lên một mol A mạnh gấp mấy lần lực kéo lên một mol C?
:::
