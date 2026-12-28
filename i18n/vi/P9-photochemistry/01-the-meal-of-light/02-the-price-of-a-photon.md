---
title: Giá của một photon
source: content/P9-photochemistry/01-the-meal-of-light/02-the-price-of-a-photon.md
source_hash: f0b6a147
translator: agent:vi-2026-12
reviewed_by: ""
---

Màu quyết định, cái bảng ở mục trước nói thế. Một màu là một bước sóng, và một bước sóng là một năng lượng. Nhà hoá học đếm năng lượng theo kilôjun cho mỗi mol, vì giá của các liên kết được ghi bằng đơn vị này. *Một màu có giá bao nhiêu kilôjun?*

## Từ một màu đến kilôjun {#sec:mea-colour-to-kilojoules}

Một photon có năng lượng $E_\mathrm{ph} = hc/\lambda$ (@law:lin-photon). Tính bằng jun, đó là một con số tí xíu, và không ai hình dung được nó. Vậy hãy lấy cả một mol photon, tức $6{,}02 \times 10^{23}$ hạt, như bạn vẫn làm với các phân tử (@sec:lin-a-mole-of-packets).

::: derivation der:mea-mole-of-photons (Năng lượng của một mol photon) {lean="none: ba hằng số của SI nhân với nhau"}
*Một photon.* $E_\mathrm{ph} = hc/\lambda$.

*Một mol photon.* Nhân với hằng số Avogadro:
$$ N_\mathrm{A} E_\mathrm{ph} = \frac{N_\mathrm{A} h c}{\lambda}. $$

*Con số trên tử.* Cả ba hằng số đều là những số chính xác của SI [@codata2022]. Tích của chúng là 0,119627 J m/mol. Hãy viết nó theo kilôjun và nanômét:
$$ N_\mathrm{A} E_\mathrm{ph} = \frac{119\,627\ \mathrm{kJ\,nm\,mol^{-1}}}{\lambda}. $$ {#eq:mea-mole-of-photons}
:::

Đây là công thức duy nhất của chương mà bạn nên thuộc lòng. Để ước lượng nhanh, hãy lấy 120 000. *Sóng ngắn cho gói lớn.* Bước sóng còn một nửa nghĩa là năng lượng gấp đôi.

Trong sách cũ, một mol photon có tên riêng, là *einstein*. Chúng tôi không dùng tên ấy. Một mol photon là một mol.

::: example ex:mea-blue-mole (Một mol xanh lam)
*Câu hỏi.* Trong một mol photon 450 nm có bao nhiêu năng lượng? Tính theo electronvôn cho mỗi photon thì đó là bao nhiêu, và so với hơi ấm của căn phòng thì bằng bao nhiêu lần?

*Cách làm.* Trước hết dùng @eq:mea-mole-of-photons. Rồi chia cho 96,485 kJ/mol ứng với mỗi electronvôn (@eq:lin-factor), và chia cho $RT$ ở 25 °C, tức 2,479 kJ/mol.

*Tính.* $119\,627/450 = 265{,}8$ kJ/mol. Đó là $265{,}8/96{,}485 = 2{,}76$ eV, và $265{,}8/2{,}479 = 107$ lần $RT$.

*Kiểm tra.* Ánh sáng nhìn thấy trải từ khoảng 1,8 đến 3,1 eV, và xanh lam nằm ở nửa trên. Như thế là khớp.

*Điều này có nghĩa là gì.* Hãy giữ lại con số cuối cùng, 107. Một phân tử ở nhiệt độ phòng có vài $RT$ năng lượng để di chuyển, quay và dao động. Một photon xanh lam đem đến một trăm lần $RT$ trong một món quà duy nhất.
:::

Hãy làm phép tính này cho chín bước sóng, và bạn có một cái bảng dùng được cho cả tập. Cột cuối ghi năng lượng ấy bằng bao nhiêu lần $RT$.

| Bước sóng, nm | Đó là gì | eV | kJ/mol | số lần $RT$ |
| ---: | :--- | ---: | ---: | ---: |
| 254 | tử ngoại xa | 4,88 | 471,0 | 190 |
| 300 | tử ngoại, mép của ánh nắng trên mặt đất | 4,13 | 398,8 | 161 |
| 350 | tử ngoại gần, đi qua được cửa sổ | 3,54 | 341,8 | 138 |
| 400 | tím | 3,10 | 299,1 | 121 |
| 450 | xanh lam | 2,76 | 265,8 | 107 |
| 500 | xanh lam lục | 2,48 | 239,3 | 97 |
| 600 | cam | 2,07 | 199,4 | 80 |
| 680 | đỏ, photon của chiếc lá | 1,82 | 175,9 | 71 |
| 700 | chỗ hết màu đỏ | 1,77 | 170,9 | 69 |

: Những gì một mol photon đem đến, tính từ @eq:mea-mole-of-photons. $RT$ lấy ở 25 °C.

Từ tím đến chỗ hết màu đỏ, năng lượng còn chưa giảm đến một nửa. Mọi thứ mắt nhìn thấy đều nằm giữa 160 và 320 kJ/mol. Đó chính là khoảng của nhiều liên kết hoá học, và điều này không phải chuyện nhỏ. Nếu các photon nhìn thấy nhỏ hơn mười lần thì chiếc lá chẳng làm được gì với chúng.

## Một liên kết tốn bao nhiêu? {#sec:mea-what-a-bond-costs}

Hãy đặt hai bảng giá cạnh nhau. Bảng trong P1 có năng lượng trung bình của các liên kết trong những phân tử khí (@sec:bon-mean-energies). Chia 119 627 cho một năng lượng như thế, bạn được bước sóng *dài nhất* mà photon của nó còn trả nổi cho liên kết này.

::: figure fig:mea-price-list {fig=p9-01-price-list-of-bonds width=1}
Sáu liên kết và ánh sáng trả nổi cho chúng. Mỗi thanh cho năng lượng của một liên kết. Con số ở đầu thanh là bước sóng dài nhất mà photon của nó có chừng ấy năng lượng. Cl-Cl lấy từ [@cox1989], các liên kết khác là giá trị trung bình lấy từ [@wagman1968].
:::

Liên kết giữa hai nguyên tử chlorine tốn 243 kJ/mol, và mọi ánh sáng cho đến 493 nm đều trả nổi. Đó là xanh lam và tím. Một liên kết C-C tốn khoảng 331 kJ/mol và cần ánh sáng dưới 362 nm, ngay bên ngoài vùng ta nhìn thấy. Với O-H thì cần 258 nm, và ánh sáng loại này không đi qua được không khí để xuống mặt đất (@sec:sun-air).

Vậy ánh nắng trên mặt đất trả nổi cho vài liên kết và không trả nổi cho những liên kết khác. Trông như lí thuyết đã xong. *Photon nào đủ lớn thì làm đứt liên kết.* Có đúng thế không?

::: figure fig:mea-colour-slide {fig=p9-01-colour-to-kilojoules width=1 interactive=colour-to-kilojoules}
Bên dưới là bước sóng, bên cạnh là năng lượng của một mol photon. Các vạch ở bên cạnh là ba liên kết. Hãy đi theo đường cong sang phải: cái gói nhỏ dần, và lần lượt từng liên kết trở nên quá đắt. Tính từ @eq:mea-mole-of-photons.
:::

## Trả nổi chưa đủ {#sec:mea-paying-is-not-enough}

Không đúng thế. Hãy trở lại hàng đầu trong bảng của Leary (@xp:mea-one-colour-at-a-time). Ánh sáng 330 nm có những gói lớn nhất trong cả danh sách, 363 kJ/mol, vậy mà ông không thấy gì xảy ra. Hoặc hãy lấy một thứ nhựa trong. Một mạch polyethene tinh khiết chỉ có liên kết C-C và C-H. Ánh sáng 340 nm có 352 kJ/mol, nhiều hơn giá của một liên kết C-C. Nó đi xuyên qua mạch ấy và chẳng làm gì cả, vì một mạch như thế chỉ nhận ánh sáng dưới khoảng 250 nm (@sec:lif-sun).

::: figure fig:mea-paying {fig=p9-01-paying-is-not-enough width=1}
Hai thứ ánh sáng mà không ai nhận. Bên trên, ánh sáng 340 nm gặp một mạch carbon tinh khiết. Các gói của nó đủ lớn cho một liên kết C-C, vậy mà vẫn không có gì được trả. Bên dưới, ánh sáng xanh lục đi qua nước. Các gói của nó thì còn quá nhỏ cho một liên kết O-H.
:::

Một photon giống như một tờ tiền chỉ trao cả tờ hoặc không trao gì. Dọc đường không ai đổi nó ra tiền lẻ được, và ba tờ nhỏ không cộng lại thành một tờ lớn. Nhưng tờ tiền còn phải được *chấp nhận*. Mỗi loại phân tử chỉ chấp nhận một số màu. Vì sao lại thế là chủ đề của P5. Ở đây ta chỉ cần sự thật ấy. Một bảng giá mà không kèm danh sách những gì được chấp nhận thì chẳng cho bạn biết gì.

Còn có cả bước thứ ba. Giả sử phân tử nhận photon, và cái gói đủ lớn. Lúc này năng lượng nằm trong các electron, và nơi nó đi đến không nhất thiết là một liên kết. Phân tử có thể trả nó ra thành ánh sáng hoặc thành nhiệt trước khi có gì bị đứt. Việc ấy xảy ra thường đến đâu là câu hỏi lớn của tập này. *Trong một trăm photon, bao nhiêu photon đã làm được việc?*

Vậy có ba câu hỏi xếp thành hàng, và một liên kết chỉ đứt sau ba lần "có":

1. Cái gói có đủ lớn không?
2. Phân tử có nhận nó không?
3. Năng lượng có đi vào liên kết không, trước khi nó đi nơi khác?

Vậy thì làm sao một chiếc ghế nhựa lại già đi dưới nắng? Nhựa thật không phải là một mạch tinh khiết. Những vết tạp chất từ nhà máy và những chỗ đã có oxygen ghé đến mang những nhóm nguyên tử nhận được ánh nắng (@sec:lif-sun). Sự hư hại bắt đầu từ các vị khách, rồi từ đó lan sang chủ nhà.

## Cửa sổ là một bộ lọc {#sec:mea-a-window-is-a-filter}

Tờ báo của ta nằm sau lớp kính. Kính cũng chấp nhận màu này mà không chấp nhận màu kia. Một tấm kính cửa sổ cho khoảng 90 phần trăm ánh sáng trên 350 nm đi qua. Dưới 300 nm, nó chặn hơn 90 phần trăm [@wikipediaultraviolet2026].

::: figure fig:mea-glass {fig=p9-01-glass-lets-through width=1}
Ánh nắng trên mặt đất, màu xám, và phần còn lại sau cửa sổ, màu xanh lam. Ánh nắng là một quang phổ chuẩn [@pvlibspectrum2026]. Bậc của tấm kính là một nét phác mà chúng tôi vẽ qua hai con số trong bài. Nó không phải là số đo.
:::

Những gói lớn nhất của ánh nắng ở lại bên ngoài. Dù vậy, ánh sáng 360 đến 385 nm, thứ đã làm giấy vàng, vẫn vào nhà dễ dàng. *Vì thế một trang giấy sau cửa sổ đóng kín vẫn có thể vàng đi.* Từ đó không suy ra được rằng cửa sổ bảo vệ con người, và cũng không suy ra được rằng nó không bảo vệ. Cuốn sách này không đưa ra lời khuyên nào về chuyện ấy.

::: check chk:mea-which-colour-pays
1. Một ngọn đèn phát ánh sáng 600 nm. Một ngọn đèn khác phát ánh sáng 300 nm. Năng lượng của các photon hơn kém nhau thế nào?
2. Trong @fig:mea-check-colour, xét theo độ lớn, đèn nào trong bốn đèn trả nổi cho liên kết ấy?
3. Dưới ánh sáng của các đèn này, liên kết có đứt không? Bạn còn phải biết gì nữa?
4. Có người nói: "Ánh sáng đỏ 700 nm có 171 kJ/mol. Hai photon như thế là 342 kJ/mol, vậy ánh sáng đỏ làm đứt liên kết C-C." Sai ở đâu?
5. Hãy tính nhẩm: photon 480 nm có khoảng bao nhiêu kJ/mol?

::: figure fig:mea-check-colour {fig=p9-01-check-which-colour-pays width=1}
Một liên kết 280 kJ/mol và bốn ngọn đèn, tất cả đều tự nghĩ ra.
:::
:::

Một photon xanh lam đem đến 107 lần $RT$. *Một phân tử có thể cứ đợi cho đến khi nhận đủ chừng ấy từ những phân tử bên cạnh không?*
