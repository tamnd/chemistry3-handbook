---
title: Bàn tay thứ hai ở ngay gần
source: content/I2-coordination-chemistry/11-the-chelate-effect/03-the-second-hand-is-near.md
source_hash: 48c8dc63
translator: agent:vi-2026-12
reviewed_by: ""
---

Có thể giải thích hiệu ứng chelate mà không cần chữ entropy. Hãy nghĩ đến một con chó bị buộc bằng sợi dây ngắn. Nó đi lại tự do, nhưng không bao giờ ở xa cái cọc.

## Một tay buộc trên sợi dây {#sec:che-tied-arm}

::: figure fig:che-tied-arm {fig=i2-11-tied-arm width=1}
Trái: một ammonia đang giữ, còn chỗ thứ hai chờ một phân tử bơi đâu đó trong cốc. Phải: một tay của en đang giữ, còn tay thứ hai treo trên một mạch hai nguyên tử carbon, ở gần chỗ ấy.
:::

Tay thứ nhất của en chiếm một chỗ, y như ammonia. Bây giờ đến chỗ thứ hai. Nếu phối tử tiếp theo là một ammonia tự do thì nó phải từ đâu đó trong cốc đi ngang qua. Nếu là tay kia của en thì tay ấy đã ở sẵn đó, cách 300 hay 400 pm, và không bơi đi đâu được.

Vậy đối với chỗ thứ hai, cái cốc trông như đầy tay. Đầy đến mức nào? Đo được, vì các hằng số cho ta biết.

::: example ex:che-first-arm (Ammonia phải đặc đến đâu?)
*Câu hỏi.* Một en giữ nickel bằng hai tay, và $\log K = 7{,}32$. Hai ammonia giữ nó cũng bằng hai tay, và $\log\beta_2 = 5{,}06$ [@phreeqcllnl2026]. Nồng độ ammonia phải là bao nhiêu thì bước thứ hai mới tốt ngang với việc khép vòng?

*Ý tưởng.* Cả hai đều bắt đầu với một tay trên kim loại. Cho tay thứ hai, ammonia góp nồng độ $c$ của nó, còn en góp những gì có sẵn trên sợi dây. Hai bên bằng nhau khi $c$ bằng tỉ số của hai hằng số.

*Con số.* $7{,}32 - 5{,}06 = 2{,}26$, và $10^{2{,}26} = 182$. Vậy là 182 mol/L.

*Các bảng khác.* Với hai ammonia, hai tệp kia cho 4,89 và 4,76. Từ đó ra 269 và 363 mol/L.

*Lớn cỡ nào?* Nước tinh khiết có 55,5 mol/L phân tử nước. Không cốc nào chứa nổi 180 mol/L ammonia. Sợi dây làm được điều mà không dung dịch nào làm được.
:::

::: definition def:che-effective-concentration (Nồng độ hiệu dụng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nồng độ hiệu dụng** của một tay buộc trên sợi dây là nồng độ mà các tay tự do cùng loại phải có để lấp chỗ ấy tốt như nó. Nồng độ này đo bằng mol/L, và có thể lớn hơn mọi nồng độ có thật.
:::

Nhưng có đúng là *chỗ ấy* đầy đến thế không? Hãy cầm thước mà xem.

## Bàn tay có thể ở đâu? {#sec:che-where}

Hãy treo một đầu của en lên kim loại và để mạch quay quanh các liên kết của nó. Nitơ ở đầu kia đi vòng trong một khoảng không lớn hơn phân tử bao nhiêu. Trước hết là ước lượng thô: một phân tử trong quả cầu bán kính 350 pm là

<!-- chb:allow I001 6,022, 1,80 và 9,2 là số thập phân có dấu phẩy, công thức giống hệt bản tiếng Anh -->
$$c = \frac{1}{N_\mathrm{A}\,\tfrac43\pi r^3} = \frac{1}{6{,}022 \times 10^{23} \times 1{,}80 \times 10^{-25}\ \mathrm{L}} = 9{,}2\ \mathrm{mol/L}$$

<!-- chb:allow N007 computed here from the radius and the constant of Avogadro -->

Vậy cái thước cho khoảng 10, còn các hằng số cho khoảng 200. Vẽ kĩ hơn cũng không đổi được bao nhiêu. Chúng tôi cho một chương trình tung cái mạch 600 000 lần, rồi tung thêm một lượt như thế nữa. Nó chỉ biết các độ dài đo được, các góc 109,5°, và biết rằng ở mỗi liên kết, mạch có thể đứng theo ba tư thế. Dáng nào có hai nguyên tử lấn vào nhau thì nó bỏ đi. Rồi nó đếm xem bao nhiêu lần nitơ thứ hai nằm đúng chỗ còn trống của kim loại.

::: figure fig:che-where-hand {fig=i2-11-where-can-the-hand-be width=1}
Nitơ thứ hai ở cách kim loại bao xa, với các mạch hai, bốn và sáu nguyên tử carbon. Dải xám là nơi nó phải có mặt thì mới giữ được. Tính từ một mô hình chỉ có độ dài và góc, không phải phép đo.
:::

Mô hình nói 8 mol/L cho mạch hai nguyên tử carbon. Đừng tin chữ số ấy. Khi chúng tôi cho các liên kết quay rộng hơn hay hẹp hơn một chút, hoặc đòi đúng chỗ một cách chặt hơn hay lỏng hơn một chút, kết quả nằm từ 5 đến 11. Nếu đòi một chỗ ở đúng 90°, gần như không cho xê dịch, thì nó tụt xuống dưới 1, vì en hơi ngắn và cắn ở 82° (@sec:lig-bite). Nhưng không cách nào cho ra con số cỡ 200.

Phần còn lại ở đâu? Ở nhiệt. Vòng đầu tiên của nickel toả nhiều hơn hai ammonia trong cùng tệp 7,9 kJ/mol, và 7,9 kJ/mol là một hệ số 24. Tám nhân 24 được khoảng 190.

Kết quả rơi gần 182 đến thế một phần là nhờ may, vì mô hình còn thô. Điều bạn có thể giữ lại là độ lớn của hai phần: *ở gần thì đáng giá bằng một dung dịch khoảng 10 mol/L, và loại nitơ tốt hơn thêm vào một hệ số mười hay hai mươi nữa.*

::: figure fig:che-let-go {fig=i2-11-let-go-and-hold-again width=1}
Điều xảy ra khi một liên kết mở ra. Phía trên, một ammonia buông tay và đi mất. Phía dưới, một tay của en buông ra, vẫn ở gần, và thường thì nắm lại đúng chỗ cũ.
:::

Liên kết giữa kim loại và phối tử thỉnh thoảng tự mở ra. Một ammonia đã buông thì bơi đi mất. Một tay đã buông thì vẫn treo bên kim loại, và cơ hội tiếp theo cũng thuộc về nó. Muốn cả phân tử en ra đi thì hai tay phải mở *cùng một lúc*, và điều đó hiếm. Đây là chuyện về tốc độ, và hằng số không cần đến nó. Nó giúp bạn thấy vì sao cái vòng ở lại lâu. Chương 12 nói về những khoảng thời gian như thế.

## Sợi dây được dài đến đâu? {#sec:che-how-long}

Nếu sợi dây là lí do thì độ dài của nó phải đáng kể. Dây càng dài, bàn tay càng có nhiều chỗ khác để ở.

::: figure fig:che-tie-longer {fig=i2-11-tie-it-longer width=1 interactive=tie-it-longer}
Nồng độ của tay thứ hai tại chỗ cần đến, với các mạch từ hai đến tám nguyên tử carbon, theo mô hình chỉ có độ dài và góc. Thang chia theo luỹ thừa của mười. Đường gạch là một phối tử tự do ở 1 mol/L.
:::

Trong mô hình, lúc đầu cứ thêm một nguyên tử carbon thì nồng độ giảm khoảng hai lần, và với bảy nguyên tử thì tại chỗ ấy bàn tay còn loãng hơn cả phối tử tự do trong dung dịch 0,3 mol/L. Khi ấy đầu tự do của một phân tử *khác* rất có thể lại ở gần hơn. Chương 2 đã cho xem một tinh thể có đúng chuyện này: butane-1,4-diamine nắm một ion bạc bằng tay trái và ion bạc kế bên bằng tay phải (@sec:lig-rings, [@cod2203000]).

Thế còn các con số thật? Dãy tốt nhất chúng tôi tìm được trong một bảng miễn phí là dãy các acid có hai đầu mang điện. Oxalate, malonate, succinate và adipate là $\ce{^{-}O2C-(CH2)_n-CO2^{-}}$ với $n = 0$, 1, 2 và 4, và các vòng sẽ có 5, 6, 7 và 9 nguyên tử.

::: figure fig:che-ring-size {fig=i2-11-ring-size-and-strength width=1}
Hằng số của các acid có hai tay, theo cỡ vòng, với calcium, magnesium và nickel, ở lực ion 0 [@phreeqcsit2026]. Các vạch ngắn bên trái là acetate, chỉ có một tay [@phreeqcminteq2024].
:::

| Phối tử | Số nguyên tử trong vòng | Ca | Mg | Ni |
| --- | --- | --- | --- | --- |
| oxalate | 5 | 3,19 | 3,56 | 5,19 |
| malonate | 6 | 2,43 | 2,86 | 4,39 |
| succinate | 7 | 2,34 | 2,27 | không có trong tệp |
| adipate | 9 | 2,19 | không có trong tệp | không có trong tệp |
| acetate, một tay | không có vòng | 1,18 | 1,27 | 1,37 |

Từ vòng năm sang vòng sáu, hằng số giảm ở cả ba kim loại. Sau đó calcium gần như không để ý nữa. Đến đây hãy cẩn thận: có đúng là calcium giữ adipate bằng một vòng chín nguyên tử không? Hằng số không nói thế. Adipate mang hai điện tích, acetate mang một, và điện tích đôi thì được giữ tốt hơn, dù có vòng hay không. Hằng số chỉ đếm các phức chất. Nó không thấy hình dạng của chúng. Muốn thấy thì phải có tinh thể hoặc phổ.

::: check chk:che-which-ring
@fig:che-check-ring có bốn phối tử, mỗi phối tử có hai nguyên tử nitơ. Một trong số đó không thể nào giữ một kim loại bằng cả hai tay. Đó là phối tử nào, và vì sao? Hãy xếp ba phối tử còn lại theo cỡ vòng.
:::

::: figure fig:che-check-ring {fig=i2-11-check-which-ring width=1}
Bốn phân tử có hai tay. Ethane-1,2-diamine, propane-1,3-diamine, butane-1,4-diamine, và 4,4'-bipyridine, một cái que cứng có nguyên tử nitơ ở mỗi đầu.
:::

## Cái bẫy trong đơn vị {#sec:che-unit}

Bây giờ là một lời phản đối mà bạn nên xem là nghiêm túc. "Hiệu ứng chelate không tồn tại. Nó do đơn vị mà ra." Lời ấy có phần đúng.

Hãy nhìn hằng số của phép đổi một lần nữa. Phía trên có $[\ce{NH3}]^6$, phía dưới có $[\ce{en}]^3$, nên còn dư ba nồng độ. Một con số có mol/L ở trong, đến ba lần, thì cần một lựa chọn: ta đếm bằng mol/L. Nếu đếm bằng đơn vị khác thì con số thay đổi.

::: law law:che-unit-is-a-choice (Phần lợi phải đi kèm đơn vị) {lean="none: suy ra từ định nghĩa của hằng số trong một dòng, đã được chương trình của chương kiểm tra"}
Khi một phản ứng thả ra nhiều hơn $n$ hạt so với số hạt nó buộc lại, $\Delta G^\circ$ của nó phụ thuộc vào nồng độ $c^\circ$ được tính là 1. Nếu chọn $c'$ thay cho $c^\circ$ thì nó thay đổi một lượng $n\,RT \ln (c'/c^\circ)$. Nhiệt không đổi. Toàn bộ thay đổi rơi vào entropy.
:::

::: example ex:che-other-unit (Đếm theo đơn vị của nước tinh khiết)
*Câu hỏi.* Trong 50,6 kJ/mol còn lại bao nhiêu, nếu nồng độ được tính là 1 là 55,5 mol/L, tức nồng độ của nước trong nước?

*Một hạt.* $RT\ln 55{,}5 = 2{,}479 \times 4{,}016 = 9{,}96$ kJ/mol.

*Ba hạt.* 29,9 kJ/mol.

*Phần lợi.* $-50{,}6 + 29{,}9 = -20{,}7$ kJ/mol. Nhiệt vẫn là −29,2, nên phần của tự do bây giờ là $+8{,}4$: nó chống lại phức chelate.

*Trả lời.* Với lựa chọn này, entropy của trường hợp nickel đã đổi dấu, mà trong cốc không có gì thay đổi cả.
:::

::: figure fig:che-trap-unit {fig=i2-11-trap-of-the-unit width=1}
Phần lợi của phép đổi ở nickel, theo nồng độ được tính là 1. Nhiệt là một đường nằm ngang. Hai lựa chọn được đánh dấu: 1 mol/L, và 55,5 mol/L như trong nước tinh khiết.
:::

Vậy tất cả chỉ là trò ảo thuật? Hãy hỏi một câu không có lựa chọn nào ở trong. *Hai dung dịch phải đặc đến đâu thì không bên nào thắng?* Cho ammonia tự do và en tự do có cùng nồng độ $c$. Khi ấy

$$\frac{[\ce{Ni(en)3}]}{[\ce{Ni(NH3)6}]} = 10^{8{,}87}\,\frac{c^3}{c^6} = \frac{10^{8{,}87}}{c^3}$$

với $c$ tính bằng mol/L. Hai bên bằng nhau khi $c^3 = 7{,}3 \times 10^8$, tức là $c = 900$ mol/L. Con số này không đổi, dù bạn đếm bằng đơn vị nào, và trên đời không có dung dịch nào đặc đến thế. Trong mọi cái cốc mà người ta rót được, phức chelate đều thắng.

Và hãy nhìn $c^3$ ở dưới gạch phân số. Mỗi lần bạn pha loãng dung dịch mười lần thì phức chelate dẫn trước thêm một nghìn lần. Ở 1 mol/L mỗi chất, tỉ số là 700 triệu, còn ở 0,01 mol/L nó là $7 \times 10^{14}$. Hiệu ứng này không phải là trò ảo thuật của đơn vị. *Độ lớn của nó ở 1 mol/L là một lựa chọn, còn việc nó tăng lên trong dung dịch loãng là một sự thật.*

Vì vậy nó mới quan trọng với rễ cây, với máu và với bột giặt. Ở những nơi ấy mọi phối tử đều loãng, và một tay đơn lẻ hầu như không giữ được gì.

**Nhìn lại.** Ba cách nhìn cùng một điều: nhiều hạt tự do hơn, một chỗ đầy tay bên kim loại, và một hệ số tăng lên khi bạn thêm nước. Hãy thử nói trong một câu vì sao ba cách ấy chỉ là một.
