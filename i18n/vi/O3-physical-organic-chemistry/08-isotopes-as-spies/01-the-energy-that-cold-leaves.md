---
title: Phần năng lượng còn lại
source: content/O3-physical-organic-chemistry/08-isotopes-as-spies/01-the-energy-that-cold-leaves.md
source_hash: a0f4c767
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong Tập O1, bạn đã gặp hiệu ứng của hydrogen nặng dưới dạng một phép thử ngắn: thừa số gần 7 có nghĩa là liên kết C−H bị cắt trên đèo (@sec:eli-heavy). Ở đây ta tháo phép thử ấy ra xem. Con số bảy từ đâu mà có, điều gì phải đúng thì mới có nó, và nhiệt độ làm gì?

## Một thung lũng, hai tầng {#sec:kie-two-floors}

Thung lũng của một liên kết là do các electron tạo ra. Chúng không cảm thấy neutron, nên $\ce{C-H}$ và $\ce{C-D}$ có *cùng một* thung lũng: cùng độ sâu, cùng độ rộng, cùng độ cứng. Chỉ có vật chuyển động trong đó là có khối lượng khác.

Một quả cầu nặng trên lò xo dao động chậm hơn. Chậm hơn bao nhiêu thì còn tuỳ vào cả hai đầu của lò xo. Với một liên kết giữa hai khối lượng $m_1$ và $m_2$, số sóng tỉ lệ nghịch với căn bậc hai của khối lượng rút gọn, $\mu = m_1 m_2/(m_1 + m_2)$.

::: example ex:kie-from-mass
**Chỉ từ các khối lượng.** *Một liên kết C−H có số sóng 2900 cm⁻¹. Nếu lò xo vẫn thế thì bạn nghĩ C−D nằm ở đâu?*

*Lời giải.* Với C−H, $\mu = 12{,}00 \times 1{,}008/13{,}01 = 0{,}930$. Với C−D, $\mu = 12{,}00 \times 2{,}014/14{,}01 = 1{,}725$. Vậy
$$\frac{\tilde\nu_\mathrm{D}}{\tilde\nu_\mathrm{H}} = \sqrt{\frac{\qty{0.930}{}}{\qty{1.725}{}}} = \qty{0.734}{}, \qquad \tilde\nu_\mathrm{D} = \qty{0.734}{} \times 2\,900 = 2\,129\ \text{cm}^{-1}.$$

*Kiểm tra.* Khối lượng của nguyên tử hydrogen tăng gấp đôi, và $1/\sqrt2 = 0{,}707$. Nguyên tử carbon cũng chuyển động một chút, nên thừa số thật nằm gần 1 hơn một ít. Các bài giảng và sách hay lấy hai số tròn 2900 và 2100 [@knowles2005kie], và từ đây trở đi ta cũng vậy.
:::

Bây giờ đến cái thang. Bậc thấp nhất của liên kết nằm cao hơn đáy thung lũng nửa bậc. Với C−H, nửa bậc là 17,3 kJ/mol, còn với C−D là 12,6 kJ/mol. Vậy hai phân tử ở hai tầng của một ngôi nhà, và phân tử nặng ở tầng thấp hơn (@fig:kie-two-ladders).

::: figure fig:kie-two-ladders {fig=o3-08-two-ladders-in-one-well width=0.85}
Một thung lũng có hai cái thang. Cả hai đứng trên cùng một đáy. Các bậc của C−D nằm sát nhau hơn, và vì thế bậc thấp nhất của nó nằm sâu hơn 4,8 kJ/mol.
:::

Có phân tử nào đứng ở bậc cao hơn không? Với C−H, bậc kế tiếp nằm cao hơn bậc thấp nhất 34,7 kJ/mol, tức là gấp 14 lần $RT$ ở 25 °C. Chưa đến một phần triệu số phân tử ở đó. Vậy cả câu chuyện diễn ra ở hai tầng thấp nhất.

## Điều gì xảy ra với khoảng chênh {#sec:kie-gap}

Chỉ riêng khoảng chênh thì không làm được gì. Phân tử có deuterium xuất phát sâu hơn, và nếu mọi thứ giữ nguyên thì nó cũng qua đèo ở chỗ sâu hơn. Khi ấy hai chặng leo bằng nhau. Hiệu ứng đến từ sự *thay đổi* của khoảng chênh giữa chỗ xuất phát và ngọn đèo.

Trên đèo, liên kết đã đứt một nửa. Sự kéo dãn của liên kết này không còn là một dao động nữa. Nó đã trở thành chính con đường qua đèo: nguyên tử hydrogen đi ra, và không có gì kéo nó lại. Một chuyển động không có lò xo thì không có thang, và không có bậc thấp nhất nằm phía trên đáy. Vậy phần năng lượng này đã mất, với H cũng như với D (@fig:kie-gap-gone).

::: figure fig:kie-gap-gone {fig=o3-08-gap-gone-at-the-pass width=1 interactive=kie-ladder}
Khoảng chênh là 4,8 kJ/mol trong thung lũng và bằng 0 trên đèo. Vì thế phân tử nặng có chặng leo dài hơn. Trên trang web, bạn thay đổi hai số sóng, nhiệt độ, và phần khoảng chênh vẫn còn lại trên đèo.
:::

::: law law:kie-zero-point (Hiệu ứng thông thường lớn nhất) {lean="none: nó dựa trên một giả thiết vật lí về ngọn đèo"}
Nếu chỉ có bậc thấp nhất của một dao động kéo dãn có tác dụng, và nếu khoảng chênh giữa H và D đã mất trên đèo, thì
$$\frac{k_\mathrm{H}}{k_\mathrm{D}} = \exp\left[\frac{hcN_\mathrm{A}\,(\tilde\nu_\mathrm{H} - \tilde\nu_\mathrm{D})}{2RT}\right].$$ {#eq:kie-zero-point}
:::

::: derivation der:kie-zero-point
*Ta giả thiết điều gì?* Thung lũng và ngọn đèo có cùng hình dạng cho cả hai đồng vị, vì chúng do các electron tạo ra. Mọi phân tử đều ở bậc thấp nhất. Trên đèo, dao động kéo dãn đã mất. Mọi dao động khác có khoảng chênh trong thung lũng và trên đèo bằng nhau, nên chúng triệt tiêu.

*Hai chặng leo.* Hãy tính độ cao từ đáy thung lũng, và gọi độ cao của ngọn đèo là $E^\ddagger$. Phân tử nhẹ xuất phát ở $\tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{H}$, còn phân tử nặng ở $\tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{D}$. Vậy
$$E_\mathrm{D} - E_\mathrm{H} = \left(E^\ddagger - \tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{D}\right) - \left(E^\ddagger - \tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{H}\right) = \tfrac12 hcN_\mathrm{A}(\tilde\nu_\mathrm{H} - \tilde\nu_\mathrm{D}).$$
Độ cao của ngọn đèo đã ra khỏi phương trình. Ta không cần biết nó.

*Các tốc độ.* Hai chặng leo chênh nhau $\Delta E$ thì cho thừa số $e^{\Delta E/RT}$ (@eq:hil-ratio). Đó chính là @eq:kie-zero-point.

*Hai phép thử.* Nếu hai số sóng bằng nhau thì thừa số bằng 1. Nếu nhiệt độ tăng mãi thì số mũ tiến đến 0 và thừa số tiến đến 1: khi năng lượng dồi dào, một chút chênh nhau lúc xuất phát chẳng đáng gì.
:::

::: example ex:kie-one-bond
**Con số bảy.** *Hãy tính hiệu ứng lớn nhất cho 2900 và 2100 cm⁻¹ ở 25 °C, ở 0 °C và ở 100 °C.*

*Lời giải.* Khoảng chênh là $\tfrac12 \times 11{,}96 \times 800 = 4785$ J/mol, tức là 4,79 kJ/mol. Ở 25 °C, $RT = 2{,}479$ kJ/mol và $4{,}785/2{,}479 = 1{,}930$, nên $k_\mathrm{H}/k_\mathrm{D} = e^{1{,}930} = 6{,}9$. Ở 0 °C, $RT = 2{,}271$ kJ/mol, và thừa số là 8,2. Ở 100 °C, $RT = 3{,}103$ kJ/mol, và thừa số là 4,7.

*Kiểm tra.* Quy tắc nhẩm nói rằng ở 25 °C, thừa số mười tốn 5,7 kJ/mol. Khoảng chênh của ta nhỏ hơn một chút, và thừa số cũng vậy. Giá trị đo được 6,7 của phản ứng E2 nằm gần nó.
:::

Trong định luật này, không có gì hỏi đó là loại phản ứng nào. Con số đến từ liên kết và từ nhiệt độ. Vì thế thừa số 7 cứ trở lại hết lần này đến lần khác, với những base lấy proton, với những nguyên tử mang một nguyên tử hydrogen đi, và với các enzyme.

::: definition def:kie-primary (Hiệu ứng đồng vị bậc một) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu ứng đồng vị bậc một (primary isotope effect)** là hiệu ứng của một đồng vị mà liên kết của chính nó bị cắt hoặc được tạo thành trong giai đoạn ta đang xét.
:::

## Nhiệt độ {#sec:kie-temperature}

Trong định luật, $T$ đứng ở dưới vạch phân số, nên trời càng ấm thì hiệu ứng càng giảm.

| Nhiệt độ | 0 °C | 25 °C | 50 °C | 100 °C | 200 °C | 300 °C | 500 °C |
| ------ | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| $k_\mathrm{H}/k_\mathrm{D}$ | 8,2 | 6,9 | 5,9 | 4,7 | 3,4 | 2,7 | 2,1 |

::: figure fig:kie-temperature {fig=o3-08-effect-against-temperature width=0.85}
Hiệu ứng thông thường lớn nhất theo nhiệt độ, tính từ định luật với 2900 và 2100 cm⁻¹. Một con số không kèm nhiệt độ thì chẳng nói được mấy.
:::

Vậy thừa số 3 ở 200 °C và thừa số 7 ở 25 °C có thể có cùng một ý nghĩa (@fig:kie-temperature). Khi đọc một hiệu ứng đồng vị, hãy tìm nhiệt độ trước. Nếu không có nhiệt độ, bạn không đánh giá được con số ấy.

## Không phải chậm vì nặng {#sec:kie-not-slow}

Ta trở lại câu trả lời quen thuộc. "Nguyên tử nặng chuyển động chậm hơn, nên nó mất nhiều thời gian hơn để sang bên kia." Hãy thử câu ấy bằng ba câu hỏi (@fig:kie-not-slow).

::: figure fig:kie-not-slow {fig=o3-08-not-slow-because-heavy width=1}
Hai cách giải thích và điều mỗi cách dự đoán. Chỉ có phần năng lượng còn lại là vượt qua cả ba phép thử.
:::

*Lớn đến đâu?* Ở một nhiệt độ, tốc độ trung bình của một nguyên tử tỉ lệ với $1/\sqrt m$. Khối lượng gấp đôi cho thừa số 1,41. Sự chậm chạp làm được nhiều nhất là thế, còn ta thấy 7.

*Nhiệt độ làm gì?* Tỉ số của hai tốc độ chuyển động là $\sqrt2$ ở mọi nhiệt độ. Hiệu ứng đo được thì giảm khi ấm lên.

*Phân tử nặng có thể thắng không?* Theo tốc độ chuyển động thì không bao giờ. Ở Mục 8.3 thì nó thắng.

Phân tử nặng không đi chậm hơn trên đường. Nó xuất phát từ một chỗ thấp hơn. Mọi hiệu ứng trong chương này đều đến từ câu ấy, và từ câu hỏi: trên đường đi, khoảng chênh đã ra sao?

::: check chk:kie-largest
1. Trong @fig:kie-check-largest có ba đường cong. Một đường thuộc về 2900 và 2100 cm⁻¹, một đường thuộc về một liên kết O−H có 3400 và 2480 cm⁻¹, và một đường thuộc về một liên kết có 1200 và 890 cm⁻¹. Đường nào là của liên kết nào?
2. Một người bạn đo được 6,0 ở 25 °C cho một liên kết C−H. Trên đèo, khoảng chênh có mất hết không?
3. Tritium có nhiều hơn hydrogen hai neutron. $k_\mathrm{H}/k_\mathrm{T}$ lớn hơn hay nhỏ hơn $k_\mathrm{H}/k_\mathrm{D}$?
4. Vì sao trong @eq:kie-zero-point không có độ cao của ngọn đèo?
:::

::: figure fig:kie-check-largest {fig=o3-08-check-largest-effect width=0.8}
Ba liên kết và hiệu ứng thông thường lớn nhất của chúng, cho @chk:kie-largest.
:::
