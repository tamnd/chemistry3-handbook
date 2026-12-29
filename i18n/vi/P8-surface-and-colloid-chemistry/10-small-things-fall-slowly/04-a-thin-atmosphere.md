---
title: Một bầu khí quyển mỏng
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/04-a-thin-atmosphere.md
source_hash: b225134c
translator: agent:vi-2026-12
reviewed_by: ""
---

Không khí có trọng lượng, vậy mà nó không nằm bẹp trên mặt đất thành một lớp mỏng. Nó đứng phía trên chúng ta, dày đặc ở dưới và loãng ở trên, vì các phân tử của nó không bao giờ nghỉ. Một đám đông hạt trong cốc cũng làm y như thế. Chỉ có thang là khác: không khí giảm một nửa sau 5,9 km [@williams2024], còn một đám đông hạt giảm một nửa chỉ sau vài micrômét.

::: figure fig:stl-atmosphere {fig=p8-10-atmosphere-in-a-drop width=1}
Không khí phía trên một ngọn núi, và các hạt trong một lớp nước dày 0,1 mm. Hai bức tranh có một quy tắc và hai cái thang. Các hạt là những vị trí mô phỏng theo định luật độ cao, vẽ lớn hơn thật.
:::

## Cái giá của một bậc đi lên {#sec:stl-price-of-a-step}

Hãy nâng một hạt lên độ cao $z$. Trọng lượng của nó trừ lực đẩy của nước là
$$ F = (\rho_\mathrm{p}-\rho)\,g\,\frac{\pi d^3}{6} , $$ {#eq:stl-weight}
nên cái giá của bậc ấy là $F z$. Ai trả? Hơi ấm của nước trả. Trong mỗi cú đập nó cho vay rồi đòi lại, và phần nó cho một chuyển động vay là cỡ một $k_\mathrm{B}T$. Đó là $4{,}1\times10^{-21}$ J ở 25 °C. Vậy câu hỏi "cao bao nhiêu?" trở thành câu hỏi về một cái ví: *với một $k_\mathrm{B}T$, có thể nâng một hạt lên cao bao nhiêu?*

::: definition def:stl-gravitational-length (Độ dài trọng trường) {lean="none: một định nghĩa"}
**Độ dài trọng trường** của một hạt là độ cao mà một $k_\mathrm{B}T$ có thể nâng nó lên:
$$ l_\mathrm{g} = \frac{k_\mathrm{B}T}{F} = \frac{6\,k_\mathrm{B}T}{\pi\,(\rho_\mathrm{p}-\rho)\,g\,d^3} . $$ {#eq:stl-length}
:::

Ở dưới mẫu có luỹ thừa bậc ba. Lấy một hạt nhỏ bằng một phần mười, và độ dài ấy gấp một nghìn lần.

::: example ex:stl-length (Bốn độ dài)
Hơi ấm nâng bốn hạt thạch anh lên cao bao nhiêu?

*Với 1 µm.* Thể tích là $5{,}24\times10^{-19}$ m³. Vậy $F = 1653 \times 9{,}81 \times 5{,}24\times10^{-19} = 8{,}5\times10^{-15}$ N, và
$$ l_\mathrm{g} = \frac{\qty{4.12}{}\times10^{-21}}{\qty{8.5}{}\times10^{-15}}\ \mathrm{m} = \qty{4.9}{}\times10^{-7}\ \mathrm{m} . $$
Đó là 0,49 µm.

*Các hạt còn lại.* Với 10 µm, độ dài là 0,49 nm, với 100 nm là 0,49 mm, và với 10 nm là 0,49 m.

*Nhìn lại.* Một hạt 10 µm chỉ được nâng lên một bề rộng phân tử. Với chúng ta, nó nằm yên dưới đáy. Một hạt 10 nm có thể được nâng lên nửa mét, nên trong một cái cốc thì đơn giản là chỗ nào cũng có nó. Giữa "luôn ở dưới đáy" và "luôn ở khắp nơi", kích thước chỉ khác nhau một nghìn lần. Ở 0,83 µm, bề rộng của hạt bằng chính độ dài trọng trường của nó. Đó là một đường biên tốt cho từ hệ keo.
:::

::: figure fig:stl-length-against-size {fig=p8-10-length-against-size width=1}
Độ dài trọng trường theo kích thước, cho thạch anh và vàng trong nước. Từ đầu này đến đầu kia, kích thước đổi một nghìn lần, còn độ dài đổi một tỉ lần. Tính toán.
:::

## Định luật độ cao {#sec:stl-height-law}

::: theorem thm:stl-height-law (Định luật độ cao) {lean="none: suy ra từ thừa số Boltzmann, mà Tập P6 suy ra"}
Các hạt như nhau trong một chất lỏng đứng yên đã đạt trạng thái dừng, và chúng ít đến mức không quấy rầy nhau. Khi ấy số hạt trong một lít ở độ cao $z$ là
$$ n(z) = n(0)\,\mathrm{e}^{-z/l_\mathrm{g}} . $$ {#eq:stl-height}
:::

::: derivation der:stl-height-law (Từ thừa số Boltzmann đến định luật độ cao)
1. Một hạt ở độ cao $z$ có thêm năng lượng $\varepsilon = Fz$ so với khi ở dưới đáy.
2. Thừa số Boltzmann cho biết có bao nhiêu hạt đứng trên bậc cao hơn (@eq:bol-ratio): $n(z)/n(0) = \mathrm{e}^{-\varepsilon/k_\mathrm{B}T}$.
3. Đặt năng lượng vào: $Fz/k_\mathrm{B}T = z/l_\mathrm{g}$. Đó là @eq:stl-height.
:::

Cứ lên một quãng $l_\mathrm{g}$ thì đám đông chia cho 2,72, và cứ lên một quãng $l_\mathrm{g}\ln 2 = 0{,}69\,l_\mathrm{g}$ thì nó giảm một nửa. Định luật không cho biết một hạt *đang ở* đâu. Nó cho biết đám đông ở đâu. Một hạt riêng lẻ thỉnh thoảng đi lên tận trên cùng rồi xuống tận đáy.

::: figure fig:stl-three-views {fig=p8-10-three-views-colloid width=1}
Một cái cốc nhìn theo ba cách: bạn thấy gì, các hạt làm gì, và kí hiệu nói gì.
:::

Bạn có thể tìm ra cũng định luật ấy mà không cần từ năng lượng. Một đám đông dày đặc ở dưới thì lan lên trên nhờ điệu nhảy của nó, và cùng lúc hạt nào cũng rơi. Ở trạng thái dừng, hai dòng ấy triệt tiêu nhau ở mọi độ cao. Perrin đã kể theo cách này ở Stockholm [@perrin1926], và bạn sẽ làm như thế trong @exr:stl-two-flows.

## Lại nói về cái thang của Perrin {#sec:stl-perrins-ladder}

::: figure fig:stl-ladder {fig=p8-10-ladder-of-perrin width=1}
Bốn số đếm của Perrin cho các hạt có bán kính 0,212 µm, trên một thang mà mỗi vạch là giảm một nửa. Đường thẳng là phép khớp của chúng tôi. Perrin đo [@perrin1913].
:::

::: example ex:stl-perrin (Một mol có bao nhiêu phân tử?)
Các hạt của Perrin có bán kính 0,212 µm, và khối lượng riêng của chúng lớn hơn của nước 0,2067 g/cm³. Ở 20 °C, cứ lên 29,3 µm thì số hạt giảm một nửa [@perrin1913; @perrin1910]. Bây giờ bạn có thể cân một phân tử.

*Độ dài.* $l_\mathrm{g} = 29{,}3/0{,}693 = 42{,}3$ µm.

*Lực kéo.* Một hạt có $\frac{4}{3}\pi\,(0{,}212\times10^{-6})^3 = 3{,}99\times10^{-20}$ m³. Vậy $F = 206{,}7 \times 9{,}81 \times 3{,}99\times10^{-20} = 8{,}09\times10^{-17}$ N.

*Cái ví.* $k_\mathrm{B}T = F\,l_\mathrm{g} = 3{,}42\times10^{-21}$ J, nên $k_\mathrm{B} = 1{,}17\times10^{-23}$ J/K.

*Mol.* $N_\mathrm{A} = R/k_\mathrm{B} = 8{,}314/(1{,}17\times10^{-23}) = 7{,}1\times10^{23}$.

*Nhìn lại.* Con số ngày nay là 6,02, vậy ông cao hơn 18 phần trăm. Ở đây bán kính có mặt ba lần: sai 5 phần trăm ở bán kính thì kết quả sai 16 phần trăm. Vậy mà một cái thước, một cái cân và việc đếm các chấm đã cho biết số nguyên tử trong một gam hydrogen.
:::

::: figure fig:stl-history {fig=p8-10-history-perrin width=1}
Ba bước đến định luật độ cao: Brown thấy điệu nhảy, Einstein tính nó, và Perrin đếm.
:::

## Khi đám đông cần chỗ {#sec:stl-crowd-needs-room}

Định luật đúng khi có ít hạt. Ở đáy cốc thì chúng không ít. Ở đó, một hạt thấy chỗ của mình đã có hạt khác, và nó phải đứng cao hơn mức định luật muốn. Perrin cũng thấy điều này: khi hạt chiếm quá vài phần trăm thể tích, đám đông của ông không còn theo định luật đơn giản nữa [@perrin1926].

::: figure fig:stl-crowded-bottom {fig=p8-10-crowded-bottom width=1}
Các quả cầu cứng trong một cái hộp cao, theo số liệu mở của một mô phỏng [@macdowellnoya2026]. Trọng lượng được chọn sao cho $l_\mathrm{g}$ bằng một đường kính. Các chấm là trung bình trên một đường kính, còn đường thẳng là định luật đơn giản, vẽ qua phần thưa ở trên. Mô phỏng.
:::

Trong @fig:stl-crowded-bottom, phần thưa ở trên theo đúng định luật. Xuống thấp hơn, các quả cầu chen chúc, và càng xuống sâu thì đám đông hầu như không đặc thêm. Các quả cầu thấp nhất còn đứng thành hàng và làm thành một tinh thể. Ở @lab:stl-crowded-bottom bạn sẽ đọc $l_\mathrm{g}$ từ những con số như thế.

## Trở lại với cái chai {#sec:stl-back-to-the-bottle}

Vàng của Faraday sẽ đứng cao đến đâu? Ta không biết kích thước các hạt của ông. Hãy lấy 10 nm làm lời đoán, và 19 300 kg/m³ cho vàng. Khi ấy @eq:stl-length cho 4,4 cm, khoảng nửa chiều cao của một cái chai nhỏ. Những hạt như thế đã rơi hết mức mà chúng có thể rơi. Với 20 nm, độ dài là 5,5 mm, và màu đỏ sẽ là một lớp ở dưới đáy. Với 50 nm thì nó là 0,35 mm.

Vậy nửa đầu của câu trả lời là thế này: phần vàng mịn nhất không còn chỗ nào để rơi nữa. Trạng thái dừng của nó là một đám mây cao bằng cái chai. Một cái chai cũng không bao giờ hoàn toàn lặng, vì căn phòng lúc ấm lúc lạnh, và những dòng chảy chậm khuấy nó lên.

Nhưng câu trả lời này có một điều kiện ẩn: các hạt phải *đơn lẻ* mãi. Nếu hai hạt gặp nhau và dính vào nhau, cặp ấy nặng hơn, rồi hạt thứ ba đến. Tám hạt 10 nm vón thành một cục thì có độ dài trọng trường của một hạt 20 nm. Vì sao trong 170 năm chúng không dính vào nhau? Điệu nhảy không giải thích được điều này. Nó chỉ làm cho chuyện khó hiểu hơn, vì nó đưa các hạt lại gần nhau. Đó là câu hỏi của Chương 11.

::: figure fig:stl-check-sizes {fig=p8-10-check-two-sizes width=1}
Hai cái cốc có hạt của cùng một chất, sau một thời gian dài để yên. Một cốc có hạt 0,2 µm, cốc kia có hạt 0,1 µm. Trong hình, các quãng giảm một nửa không vẽ đúng tỉ lệ.
:::

::: check chk:stl-height (Tự kiểm tra)
1. Trong @fig:stl-check-sizes, cốc nào có hạt nhỏ hơn? Lớp hạt của nó cao gấp mấy lần?
2. Người ta thay nước bằng một chất lỏng có khối lượng riêng đúng bằng của hạt. $l_\mathrm{g}$ thay đổi thế nào, và bạn thấy gì?
3. Một đám đông cứ lên 10 µm thì giảm một nửa. $l_\mathrm{g}$ là bao nhiêu? Cao hơn 40 µm thì còn lại bao nhiêu phần?
4. Độ nhớt của chất lỏng có làm thay đổi chiều cao cuối cùng của lớp hạt không? Nó có thay đổi điều gì không?
:::
