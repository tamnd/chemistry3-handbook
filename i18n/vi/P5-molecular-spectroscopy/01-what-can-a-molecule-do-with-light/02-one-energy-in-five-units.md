---
title: Một năng lượng, năm đơn vị
source: content/P5-molecular-spectroscopy/01-what-can-a-molecule-do-with-light/02-one-energy-in-five-units.md
source_hash: bb0cd159
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hỏi bốn người về cùng một vạch. Nhà thiên văn nói 4,61 micrômét. Người kĩ sư có chiếc chảo vô tuyến nói 65,0 terahéc. Nhà vật lí nói 0,269 electronvolt. Nhà hoá học có chiếc máy hồng ngoại nói 2169, và bỏ luôn đơn vị. Cả bốn đều nói về cùng một chỗ khuyết trong cùng một dải.

Nghe như một trò đùa dở. Nhưng mỗi con số trả lời một câu hỏi có ích trong nghề của mình, và trong tập sách này bạn cần cả bốn. Vậy hãy giải quyết chúng ngay bây giờ, một lần cho xong.

## Đếm sóng trong một xentimét {#sec:wlt-counting-waves}

Bạn đã biết hai cách từ Tập P1. Năng lượng của một photon là $h\nu$, với tần số $\nu$, và tần số là $c/\lambda$, với bước sóng $\lambda$ (@eq:lin-photon). Sóng ngắn là photon giàu năng lượng. Điều đó hơi vướng: con số này tăng thì con số kia giảm.

Thay vào đó, hãy lấy một cây thước dài một xentimét và đặt dọc theo sóng. Có bao nhiêu sóng nằm trên thước? Với 10 sóng trên thước, mỗi sóng dài một phần mười xentimét. Với 20 sóng, mỗi sóng ngắn bằng một nửa, nên photon có năng lượng gấp đôi (@fig:wlt-waves-in-a-centimetre). Con số trên thước và năng lượng cùng tăng.

::: figure fig:wlt-waves-in-a-centimetre {fig=p5-01-waves-in-a-centimetre width=1}
Một xentimét ánh sáng, phóng to nhiều lần. Ở trên có mười sóng nằm trên thước, ở dưới có hai mươi. Số sóng gấp đôi thì năng lượng của mỗi photon gấp đôi.
:::

Con số này là *số sóng*, và Tập A2 dùng nó cho phổ hồng ngoại (@def:ifr-wavenumber). Kí hiệu của nó là $\tilde\nu$, và đơn vị là một phần xentimét, cm⁻¹. Người ta đọc là "2169 xentimét trừ một". Ba kí hiệu gắn với nhau như sau:

$$ E = h\nu = \frac{hc}{\lambda} = hc\,\tilde\nu . $$ {#eq:wlt-one-energy}

Vậy số sóng là một năng lượng đã chia cho $hc$, và $hc$ như nhau với mọi ánh sáng. Bí quyết chỉ có thế. Khi tập sách này cho một con số tính bằng cm⁻¹, bạn có thể đọc nó như một năng lượng, và có thể cộng trừ nó như năng lượng. Với bước sóng thì không làm thế được.

Có một quy tắc bạn tính nhẩm được. Một xentimét có 10 000 micrômét, nên

$$ \lambda\ \text{tính bằng micrômét} \times \tilde\nu\ \text{tính bằng cm}^{-1} = \qty{10000}{} . $$ {#eq:wlt-ten-thousand}

Ở 2000 cm⁻¹, sóng dài 5 µm. Ở 1000 cm⁻¹, sóng dài 10 µm.

Và nếu số sóng là một năng lượng mặc áo khác, thì năng lượng của một *trạng thái* cũng mặc được chiếc áo ấy.

::: definition def:wlt-term-value (Số hạng phổ) {lean="none: một định nghĩa"}
**Số hạng phổ** của một trạng thái là năng lượng của nó chia cho $hc$, tính từ một điểm 0 được nói rõ. Đơn vị của nó là cm⁻¹. Người ta viết nó bằng chữ $\tilde G(v)$ cho một phân tử dao động và chữ $\tilde F(J)$ cho một phân tử quay. Số sóng của một vạch là hiệu của hai số hạng phổ:
$$ \tilde\nu = \tilde T_\mathrm{upper} - \tilde T_\mathrm{lower}. $$ {#eq:wlt-term-difference}
Ở đây $\tilde T$ thay cho một số hạng phổ loại nào cũng được.
:::

Làn sóng nhỏ trên đầu một chữ, *dấu ngã*, là một lời hứa: đại lượng này đã được chia cho $hc$ rồi. Cuốn sách không bao giờ bỏ dấu ấy.

## Năm con số cho một photon {#sec:wlt-five-numbers}

::: figure fig:wlt-one-photon-five-numbers {fig=p5-01-one-photon-five-numbers width=1}
Một vạch ánh sáng với năm con số của nó, và bên cạnh mỗi con số là những người thích dùng nó. Photon 2886 cm⁻¹ đến từ giữa một dải của hydrogen chloride (hiđro clorua).
:::

::: example ex:wlt-five-units (Năm con số cho một vạch)
Hydrogen chloride, một chất khí làm bỏng phổi, có một dải quanh 2886 cm⁻¹. Bốn con số còn lại của một photon 2886 cm⁻¹ là gì?

*Bước sóng.* Từ @eq:wlt-ten-thousand, nó bằng $10\,000/2886 = 3{,}465$ µm.

*Tần số.* Nó là $\nu = c\,\tilde\nu$. Hãy lấy $c$ tính bằng xentimét trong mỗi giây: $2{,}998\times 10^{10} \times 2886 = 8{,}652\times 10^{13}$ Hz, tức là 86,52 THz.

*Năng lượng của một photon.* Nó là $h\nu = 6{,}626\times 10^{-34} \times 8{,}652\times 10^{13} = 5{,}733\times 10^{-20}$ J. Chia cho điện tích của electron, $1{,}602\times 10^{-19}$, bạn được 0,358 eV.

*Năng lượng của một mol photon.* Nhân với hằng số Avogadro: $5{,}733\times 10^{-20} \times 6{,}022\times 10^{23} = 34\,520$ J, tức là 34,5 kJ/mol.

Bây giờ là phép thử bắt được phần lớn những lỗi sơ ý. Một electronvolt cho mỗi hạt là 96,5 kJ cho mỗi mol (@eq:lin-factor), và $0{,}358 \times 96{,}5 = 34{,}5$. Hai con số cuối khớp nhau, và chúng đến từ cùng một số jun, nên bạn chỉ mới thử hai bước cuối. Với các bước đầu, hãy hỏi: đây có phải hồng ngoại không? Vài micrômét, đúng vậy.
:::

Bạn sẽ không làm bốn bước này mỗi lần. Hãy nhớ một hàng số trong đầu, hoặc ghi vào mặt trong bìa hồ sơ của bạn. Chúng đến từ bốn hằng số của tự nhiên mà người ta biết đến chín chữ số trở lên [@codata2022]:

| một sóng trong một xentimét, 1 cm⁻¹, bằng | |
|---|---|
| tính theo bước sóng | 10 000 µm, một xentimét |
| tính theo tần số | 29,98 GHz, gần 30 |
| tính theo năng lượng của một photon | 0,1240 meV, nên 1 eV là 8066 cm⁻¹ |
| tính theo năng lượng của một mol | 11,96 J/mol, nên 1 kJ/mol là 83,59 cm⁻¹ |

Mười hai jun một mol cho mỗi cm⁻¹: chỉ với con số này, bạn đã so được một phổ hồng ngoại với một bảng liên kết trong khi người khác còn đang tìm máy tính.

::: example ex:wlt-green-photon (Một photon xanh lục đọ với một liên kết)
Ánh sáng xanh lục có bước sóng khoảng 550 nm. Nó mang bao nhiêu năng lượng đến cho một mol phân tử, và như thế có nhiều không?

Số sóng là $10^7/550 = 18\,182$ cm⁻¹, vì một xentimét có $10^7$ nanômét. Mỗi cm⁻¹ là 11,96 J, vậy được 217,5 kJ/mol, và $217{,}5/96{,}49 = 2{,}25$ eV cho một photon.

Như thế là nhiều. Để tách một mol phân tử iodine (iot) thành nguyên tử (@sec:hea-breaking-pays), bạn cần 151 kJ, một con số lấy từ các bảng nhiệt tạo thành [@wagman1968]. Một photon 550 nm mang nhiều hơn thế, đến cho *một* phân tử, trong một gói. Năng lượng ấy cũng đủ cho vài liên kết yếu trong những phân tử khác. Liên kết có đứt hay không lại là một câu hỏi khác, và Tập P9 hỏi câu ấy. Đủ năng lượng mới chỉ là tấm vé vào cửa.
:::

::: example ex:wlt-photons-of-a-milliwatt (Ánh sáng có nhiều photon không?)
Một ngọn đèn xanh lục nhỏ phát ra 1 mW ánh sáng 550 nm. Mỗi giây có bao nhiêu photon rời ngọn đèn?

Một photon có $217\,500/6{,}022\times 10^{23} = 3{,}612\times 10^{-19}$ J. Một milioát là $10^{-3}$ J mỗi giây. Vậy mỗi giây có $10^{-3}/3{,}612\times 10^{-19} = 2{,}77\times 10^{15}$ photon rời đèn.

Con số ấy lớn, nhưng không còn ngoài tầm với. Một mol phân tử có $6\times 10^{23}$. Nếu mỗi photon của ngọn đèn này nâng một phân tử thì đèn cần bảy năm cho một mol. Tính theo từng gói thì ánh sáng giàu, tính theo từng giây thì nó nghèo.
:::

## Nhiệt của căn phòng làm cây thước {#sec:wlt-heat-as-a-stick}

2169 cm⁻¹ là nhiều hay ít đối với một phân tử? Con số đứng một mình không bao giờ trả lời được. Bạn cần một thứ để đặt bên cạnh nó, và tự nhiên cho bạn một cây thước tốt: nhiệt của nơi phân tử đang sống.

Ở nhiệt độ $T$, khi gặp nhau, các phân tử trao đổi những năng lượng cỡ $kT$. Chia cho $hc$ thì được năng lượng ấy tính bằng số sóng. Ở 298 K,

$$ \frac{kT}{hc} = 207\ \text{cm}^{-1}. $$ {#eq:wlt-heat-of-a-room}

Hãy thuộc con số này. Nó là 2,48 kJ/mol, hay một phần bốn mươi electronvolt. Ở nhiệt độ khác, nó tăng tỉ lệ với $T$, mỗi kelvin 0,695 cm⁻¹.

::: figure fig:wlt-ruler-of-energy {fig=p5-01-ruler-of-energy width=1}
Một cây thước năng lượng. Mỗi bước sang phải là gấp mười. Vạch dấu ở 207 cm⁻¹ là nhiệt của căn phòng. Dưới vạch ấy, gần như cú va nào của láng giềng cũng nâng được một phân tử. Cao hơn hẳn vạch ấy thì chỉ ánh sáng hay ngọn lửa mới nâng được.
:::

Trước khi ánh sáng đến, có bao nhiêu phân tử ở tầng trên? Với hai trạng thái đơn lẻ, câu trả lời là thừa số Boltzmann (@law:bol-ratio), và với số sóng thì chỉ cần một phép chia:

$$ \frac{N_\mathrm{upper}}{N_\mathrm{lower}} = \mathrm{e}^{-hc\tilde\nu/kT}. $$ {#eq:wlt-factor}

::: figure fig:wlt-heat-of-a-room-as-a-stick {fig=p5-01-heat-of-a-room-as-a-stick width=1}
Cứ mỗi phân tử ở trạng thái dưới thì có bao nhiêu phân tử ở trạng thái trên, vẽ theo khoảng cách của hai trạng thái. Tính từ @eq:wlt-factor cho 100, 298 và 1000 K. Ba chấm là ba khoảng cách trong ví dụ kế tiếp.
:::

::: example ex:wlt-is-it-warm-enough (Đã đủ ấm chưa?)
Một căn phòng có 298 K. Như thế có đủ ấm để đưa phân tử lên trạng thái trên không, (a) với bậc quay đầu tiên của CO, 3,845 cm⁻¹, (b) với dao động uốn của CO₂, 667 cm⁻¹, (c) với dao động kéo dãn của CO₂ trong đó carbon (cacbon) đi ngược chiều hai oxygen (oxi), 2349 cm⁻¹? Hai con số của CO₂ lấy từ một bảng [@nistco2vib2026].

*(a)* $3{,}845/207{,}1 = 0{,}0186$, và $\mathrm{e}^{-0{,}0186} = 0{,}98$. Trạng thái này gần như đầy bằng trạng thái kia. Có, quá đủ ấm.

*(b)* $667/207{,}1 = 3{,}22$, và $\mathrm{e}^{-3{,}22} = 0{,}040$. Cứ một trăm phân tử ở tầng dưới thì có bốn phân tử ở tầng trên. Một ít.

*(c)* $2349/207{,}1 = 11{,}3$, và $\mathrm{e}^{-11{,}3} = 1{,}2\times 10^{-5}$. Cứ tám mươi nghìn phân tử thì có một. Không đủ.

Thừa số ấy so *một* trạng thái với *một* trạng thái. Mức trên của dao động uốn là hai trạng thái có cùng năng lượng, vì phân tử uốn được theo hai hướng, nên số phân tử ở đó gấp đôi. Mức quay thứ nhất của CO có ba trạng thái. Hãy đếm các trạng thái khi có người hỏi phần của cả một mức.
:::

Ví dụ này cho bạn một quy tắc dùng cho cả tập sách. Hãy chia cho 207. Nếu kết quả nhỏ hơn hẳn một thì căn phòng đã lấp hai trạng thái gần như ngang nhau. Nếu nó trên mười thì trạng thái trên trống, và mọi vạch đều bắt đầu từ trạng thái thấp nhất.

::: figure fig:wlt-check-unit-slip {fig=p5-01-check-unit-slip width=1}
Dùng cho câu hỏi 1. Bốn phép đổi. Một phép bị sai.
:::

::: check chk:one-energy-in-five-units
1. Trong @fig:wlt-check-unit-slip, phép đổi nào sai, và sai bao nhiêu? Phép nào bạn thử được mà không cần máy tính?
2. Một vạch nằm ở 5 µm và một vạch khác ở 10 µm. Một học sinh viết: "Photon thứ hai có năng lượng gấp đôi." Và một học sinh khác: "Khoảng cách giữa chúng là 5 µm, vậy đó là năng lượng giữa chúng." Hãy sửa cả hai câu.
3. Một vạch nằm ở 414 cm⁻¹. Hãy tính nhẩm: ở nhiệt độ phòng, cứ mỗi phân tử ở trạng thái dưới thì có khoảng bao nhiêu phân tử ở trạng thái trên?
4. Một bảng cho các số hạng phổ 0; 3,845 và 11,534 cm⁻¹ của ba mức quay thấp nhất của CO. Bạn nghĩ sẽ có những vạch nào, nếu mỗi lần phân tử chỉ lên một mức? Và những vạch nào, nếu mọi bước nhảy đều được phép?
:::
