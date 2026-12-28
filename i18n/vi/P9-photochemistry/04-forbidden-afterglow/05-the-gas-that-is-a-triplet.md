---
title: Chất khí là một triplet
source: content/P9-photochemistry/04-forbidden-afterglow/05-the-gas-that-is-a-triplet.md
source_hash: 79802167
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một điều bất ngờ mà bạn đã biết từ lâu, chỉ chưa biết tên. Trong P1, một nam châm giữ được oxygen lỏng, và bạn đếm được hai electron đơn trong mỗi phân tử, với spin cùng chiều (@fig:mag-count-the-singles). Hai electron đơn, spin bằng nhau: đó là một triplet. *Không khí quanh bạn có một phần năm là triplet, và nó không hề bị kích thích.*

Vì sao? Oxygen có hai orbital $\pi^*$ cùng năng lượng và hai electron cho chúng. Dồn cả hai vào một orbital chẳng tiết kiệm được gì. Trong hai orbital, chúng có thể có spin bằng nhau, và bạn đã thấy ở mục thứ nhất rằng điều này có lợi. Vì vậy với oxygen, thứ tự quen thuộc bị đảo lại. Trạng thái *thấp nhất* là triplet, và các singlet nằm ở trên.

::: figure fig:aft-oxygen {fig=p9-04-oxygen-has-two-lonely-spins width=1}
Hai electron ngoài cùng của $\ce{O2}$ trong ba trạng thái thấp nhất của nó. Dưới cùng: oxygen của không khí, mỗi ô một electron, spin bằng nhau. Ở giữa: oxygen đơn bội, cả hai trong một ô. Trên cùng: một singlet thứ hai, mỗi ô một electron với spin ngược chiều. Các năng lượng phía trên trạng thái thấp nhất lấy từ các dải ánh sáng đo được [@huberherzberg2026]. Các mũi tên là một lối viết tắt, như trong @fig:aft-same-orbitals.
:::

::: definition def:aft-singlet-oxygen (Oxygen đơn bội) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Oxygen đơn bội** (*singlet oxygen*) là phân tử oxygen $\ce{O2}$ ở trạng thái singlet thấp nhất của nó. Nó nằm 94,3 kJ/mol phía trên oxygen của không khí. Người ta viết ${}^{1}\mathrm{O_2}$ cho nó và ${}^{3}\mathrm{O_2}$ cho oxygen của không khí.
:::

Đó vẫn là phân tử ấy với hai nguyên tử ấy. Nó không dính dáng gì đến ozone, chất có ba nguyên tử. Vậy mà nó phản ứng theo một cách khác, vì bây giờ các electron của nó đến thành cặp.

## Hai triplet gặp nhau {#sec:aft-two-triplets}

Oxygen thường khó hoà hợp với phần lớn phân tử của thế giới sống, và đó là điều may cho chúng ta. Gỗ, đường ăn và cả bạn đều có thể cháy trong không khí, và chúng không tự bắt lửa. Một trong các lí do là spin: chúng là những singlet còn oxygen là một triplet, và một triplet cùng một singlet không thể kết thúc thành hai singlet nếu không có spin nào lật ở đâu đó.

Bây giờ cho một phân tử ở T₁ gặp một phân tử oxygen. Triplet gặp triplet, và bỗng nhiên có một lối không cần lật gì cả.

$$ {}^{3}\mathrm{M}^* + {}^{3}\mathrm{O_2} \;\to\; {}^{1}\mathrm{M} + {}^{1}\mathrm{O_2} $$ {#eq:aft-exchange}

Hãy nhìn các spin. Trước cuộc gặp có hai cặp mũi tên bằng nhau. Nếu hai cặp ấy chỉ ngược chiều nhau thì tổng của cả bốn bằng 0. Sau cuộc gặp có hai singlet, và tổng cũng bằng 0. Không spin nào đã lật. Hai phân tử đã *trao đổi* electron: phân tử kích thích cho đi electron ở trên của nó và nhận một electron có spin kia cho chỗ ở dưới.

::: figure fig:aft-partners {fig=p9-04-spins-change-partners width=1 interactive=spins-change-partners}
Một triplet gặp oxygen. Bước 1: hai phân tử, hai cặp mũi tên bằng nhau, chỉ ngược chiều nhau. Bước 2: chúng chạm nhau, và hai electron đổi chỗ. Bước 3: hai phân tử mà trong đó mũi tên nào cũng có bạn cặp. Ở mỗi bước, hãy đếm mũi tên lên và mũi tên xuống: hai và hai.
:::

Vậy với riêng người bạn này, cánh cửa bị cấm mở toang. Năng lượng nhảy sang oxygen, phân tử về lại S₀ sớm hơn hẳn thời hạn của nó, và ánh lưu quang tắt.

Có phải cuộc gặp nào cũng thành công không? Không. Ba trạng thái của triplet này và ba trạng thái của triplet kia có thể ghép với nhau theo chín cách, và chỉ một trong chín có spin toàn phần bằng 0. Vì vậy ta dự đoán rằng cứ chín cuộc gặp thì một cuộc thành công [@dalfen2022]. Với một triplet chờ nhiều mili giây thì đó không phải là điều an ủi, vì trong khoảng ấy nó bị gặp hàng nghìn lần.

::: remark
*Không phải cuộc gặp nào cũng lấy năng lượng.* Oxygen cũng có thể giúp một triplet về nhà mà không lấy năng lượng. Khi ấy hai spin của oxygen chỉ mở cửa, và năng lượng kết thúc thành nhiệt. Điều này xảy ra thường xuyên đến đâu, và sự phát sáng từ S₁ ra sao, Chương 6 sẽ đếm. Quy tắc của mục này, một trong chín, là một ước lượng đầu tiên chứ không phải một định luật.
:::

## Lập bảng cân đối {#sec:aft-account}

Triplet nào cũng làm được việc này sao? Nó phải có ít nhất 94,3 kJ/mol mà oxygen đòi.

::: example ex:aft-oxygen (Có đủ không?)
*Câu hỏi.* Một phân tử có T₁ ở 180 kJ/mol. Oxygen đơn bội nằm ở 7882,4 cm⁻¹ phía trên oxygen thường [@huberherzberg2026]. Phân tử ấy có kích thích được oxygen không? Phần còn lại ra sao? Và tự oxygen đơn bội sẽ cho ánh sáng nào?

*Tính.* Một cm⁻¹ là 0,0119627 kJ/mol. Vậy oxygen đòi $7882{,}4 \times 0{,}0119627 = 94{,}3$ kJ/mol. Triplet có 180. Phần còn lại, $180 - 94{,}3 = 85{,}7$ kJ/mol, thành sự rung của hai phân tử, rồi thành nhiệt.

Một mol photon mang 94,3 kJ có bước sóng
$$ \lambda = \frac{\qty{119627}{}\ \mathrm{kJ\,nm/mol}}{\qty{94.3}{}\ \mathrm{kJ/mol}} = 1269\ \mathrm{nm} . $$

*Nhìn lại.* Đó là trong vùng hồng ngoại, và không con mắt nào thấy được. Phần lớn oxygen đơn bội trong một chất lỏng không cho ánh sáng nào cả. Nhưng vài photon ở 1270 nm là chữ kí của nó, và các nhà hoá học dùng chúng để chứng minh rằng nó đã có mặt.
:::

::: figure fig:aft-where-94 {fig=p9-04-where-94-kilojoules-go width=1}
Bảng cân đối của @ex:aft-oxygen. Triplet trả 180 kJ/mol. Oxygen nhận 94,3 trong số đó vào các electron của mình, và 85,7 thành nhiệt ngay. Về sau oxygen đơn bội cũng trả 94,3 của nó, trong phần lớn trường hợp là thành nhiệt, hoặc trong một phản ứng.
:::

## Sau đó nó làm gì {#sec:aft-next}

Oxygen đơn bội không sống lâu trong một chất lỏng. Trong nước, nó có khoảng ba micrô giây, trong chất khí thì lâu hơn nhiều [@dalfen2022; @wikipediasingletoxygen2026]. Trong khoảng ấy nó gặp nhiều phân tử. Nếu một trong số đó có một liên kết đôi thuộc loại thích hợp, hai bên có thể phản ứng, vì bây giờ một cặp electron gặp một cặp, và không có spin nào cản đường.

Bạn đã thấy kết quả. Một tấm vải màu bạc đi dưới nắng, một chiếc ghế nhựa trở nên giòn, và ánh sáng là một trong các lí do làm dầu trong chai trong suốt bị hỏng. Trong mỗi thứ ấy, một phân tử đã nhận ánh sáng, đã thành triplet và đã trao năng lượng cho oxygen. Một chiếc lá xanh cũng gặp đúng rắc rối này, vì chlorophyll của nó cũng có thể tạo ra triplet. Chiếc lá giữ các carotenoid màu cam ở sát chlorophyll, và chúng lấy năng lượng đi khỏi cả hai, khỏi chlorophyll và khỏi oxygen đơn bội [@wikipediasingletoxygen2026]. Chương 14 trở lại chuyện này.

Chúng tôi dừng ở đây. Việc các nhà hoá học cố ý dùng oxygen đơn bội thế nào thuộc về Chương 13, và sách này không bàn đến việc dùng nó trong y học.
