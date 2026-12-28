---
title: Mọi màu cùng một lúc
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/02-all-colours-at-once.md
source_hash: 087ce173
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai màu {#sec:ftr-two-colours}

Một màu cho một sóng. Nếu ánh sáng có hai màu thì sao? Đầu dò không tách được chúng. Nó cộng mọi ánh sáng rơi vào nó, nên tín hiệu là tổng của hai sóng (@fig:ftr-beat).

::: figure fig:ftr-beat {fig=p5-12-two-colours-beat width=1}
Ánh sáng 2000 cm⁻¹, ánh sáng 2400 cm⁻¹, và cái mà đầu dò viết ra khi cả hai đến cùng một lúc. Đã bỏ phần không đổi. Tính ra.
:::

Ở $\delta = 0$ cả hai sóng đều ở đỉnh. Rồi sóng nhanh hơn chạy lên trước. Ở 12,5 µm nó đi trước nửa sóng. Sóng này lên trong khi sóng kia xuống, và tổng nằm yên. Ở 25 µm nó đi trước trọn một sóng, và tổng lại lớn như lúc đầu. Bạn đã biết điều này từ hai nốt tạo thành phách (@sec:wav-beats). Khoảng cách giữa hai chỗ mạnh bằng 1 chia cho hiệu của hai số sóng, ở đây là $1/400$ cm = 25 µm.

Hãy nhớ lấy con số này. *Hai màu đứng sát nhau cần một quãng đường dài thì tín hiệu mới cho thấy chúng là hai.* @sec:ftr-out-of-step biến điều đó thành một quy tắc.

## Vì sao có một cú vọt {#sec:ftr-spike}

Một thanh nóng đỏ không phát ra hai màu mà phát ra mọi màu. Với mỗi màu, đầu dò nhận thêm một sóng, và nó cộng tất cả.

::: law law:ftr-sum-of-waves (Tín hiệu là một tổng của các sóng) {evidence=xp:ftr-gas-library lean="none: đầu dò làm phép cộng, nên đây là một tổng của định luật cho một màu"}
Nếu ánh sáng có độ sáng $S(\tilde\nu)$ ở số sóng $\tilde\nu$, phần thay đổi của tín hiệu là
$$ I(\delta) = \int S(\tilde\nu)\,\cos(2\pi\tilde\nu\delta)\,\mathrm d\tilde\nu. $$ {#eq:ftr-sum}
Mỗi màu góp vào đó một sóng. Số sóng quyết định sóng ấy dao động nhanh bao nhiêu, và độ sáng quyết định nó cao bao nhiêu.
:::

$S(\tilde\nu)$ là cái ta muốn có: phổ. $I(\delta)$ là cái ta nhận được: *giao thoa đồ*, như F5 gọi. Ta thường nói đơn giản là *tín hiệu thô*.

Vì sao tín hiệu thô có một cú vọt? Hãy xếp hai mươi sóng của hai mươi màu thành từng hàng, hàng này ở phía trên hàng kia (@fig:ftr-twenty). Ở $\delta = 0$ sóng nào cũng ở đỉnh, bất kể màu nào, vì hai đường không hơn kém nhau thì chẳng ai lệch nhịp được. Xa hơn một chút, có sóng lên, có sóng xuống, và chúng dập tắt nhau. *Có một chỗ mà mọi màu đều đồng ý, và chỉ một chỗ.* Đó là cú vọt.

::: figure fig:ftr-twenty {fig=p5-12-everything-meets-in-the-middle width=1}
Hai mươi màu giữa 800 và 4000 cm⁻¹, mỗi màu một đường, và tổng của chúng ở bên dưới. Tính ra.
:::

Vậy cú vọt nói rất ít. Nó cao khi đèn sáng, và nó nói rằng ở đây hai đường bằng nhau. Nó không biết gì về chất khí. Nó tắt nhanh đến đâu thì cho bạn biết có bao nhiêu màu khác nhau tham gia. Với thanh nóng của chúng tôi, sau 3 µm nó còn chưa đến một phần mười.

## Chất khí ở đâu? {#sec:ftr-where-is-the-gas}

Một chất khí lấy vài vạch mảnh ra khỏi ánh sáng. Nó lấy gì ra khỏi tín hiệu thô? Nó lấy đi các sóng của những vạch này, và bây giờ tổng *thiếu* các sóng ấy. Một sóng bị thiếu cũng dễ thấy như một sóng có mặt. Nó có cùng số dao động trong mỗi xentimét, chỉ là lên đổi thành xuống.

Và đây mới là điều đáng nói. Thanh nóng có một đường cong rộng và trơn với hàng nghìn màu nằm cạnh nhau. Các sóng của chúng dập tắt nhau sau vài phần trăm milimét, và từ đó thanh nóng im lặng. Một vạch mảnh của chất khí thì gần như là một màu duy nhất. Bên cạnh nó không có ai để dập tắt nó. Sóng của nó đi mãi, đi mãi (@fig:ftr-parts).

::: figure fig:ftr-parts {fig=p5-12-spike-and-small-waves width=1}
Tín hiệu thô với tên của từng phần. Bên trái là 0,1 mm đầu tiên của quãng đường: cú vọt và các sóng chậm bên cạnh nó thuộc về thanh nóng. Bên phải là quãng đường từ 0,1 mm đến 6 mm, phóng to một nghìn lần: những gợn sóng nhỏ này thuộc về chất khí. Tính ra.
:::

::: figure fig:ftr-gas-or-not {fig=p5-12-gas-in-the-small-waves width=1}
Một đoạn của tín hiệu thô ở xa cú vọt, khi có hydrogen chloride và khi không có. Không có chất khí thì đường nằm phẳng. Có chất khí thì có những gói sóng, cứ khoảng 0,5 mm một gói. Các độ cao chỉ cỡ vài phần triệu độ cao của cú vọt. Tính ra.
:::

Các gói trong @fig:ftr-gas-or-not là chiếc lược của hydrogen chloride, nghe như một phách. Hai răng cạnh nhau trong chiếc lược cách nhau khoảng 20 cm⁻¹. Vậy mọi răng lại cùng nhịp sau $1/20$ cm, tức là nửa milimét, và ở đó chúng cộng lại thành một gói. Bạn có thể đo khoảng cách của các răng từ tín hiệu thô mà chẳng cần máy tính. (Hãy thử với hai gói đầu tiên. Sau hai gói ấy, các gói chạy lẫn vào nhau. Các răng của dãy bên trái cách nhau khoảng 23 cm⁻¹ và của dãy bên phải khoảng 18, nên hai dãy lệch nhịp nhau. Ngay gói thứ hai đã có hai cái bướu.)

Bây giờ cũng rõ vì sao các vạch của một *chất lỏng* là việc nhanh hơn. Dải của chúng rộng, chừng mười cm⁻¹. Một dải như thế là một đám đông màu, không phải một màu. Các sóng của nó dập tắt nhau trong vòng một milimét, và sau đó tấm gương có thể về nhà.

::: experiment xp:ftr-gas-library (Tín hiệu của một cái máy thật)
Cục Bảo vệ Môi trường Hoa Kỳ giữ một thư viện phổ hồng ngoại của các chất khí, và giữ cả các tín hiệu thô [@epaftir2026]. Với mỗi phổ có một tín hiệu khi chất khí ở trong chùm sáng và một tín hiệu với *chính cái ống ấy đã được bơm rỗng*. Ai không tin cái phổ làm sẵn thì có thể làm lại nó từ hai tín hiệu. Chương trình mà cục này đã dùng cũng nằm trên trang ấy.
:::

Chúng tôi không in tín hiệu nào của thư viện này, vì điều kiện sử dụng của nó hẹp hơn điều kiện của cuốn sách này. Các tín hiệu của chúng tôi đều là tính ra, và chú thích nào cũng nói như vậy. Nếu bạn có máy tính và một chút kiên nhẫn, hãy xem thử một tín hiệu của họ. Bạn sẽ tìm thấy cú vọt và những gợn sóng nhỏ.

::: check chk:ftr-where-is-the-gas
@fig:ftr-check-gas cho thấy một tín hiệu thô với bốn chỗ được đánh dấu, P, Q, R và S.

1. Đèn yếu đi một phần mười, và không có gì khác thay đổi. Tín hiệu thay đổi ở những chỗ nào?
2. Chất khí bị bơm ra ngoài. Ở những chỗ nào bạn thấy điều đó ngay?
3. Có người muốn tiết kiệm thời gian và cho gương quay đầu ở chỗ Q. Phổ sẽ cho thấy gì, và sẽ không cho thấy gì?
:::

::: figure fig:ftr-check-gas {fig=p5-12-check-where-is-the-gas width=1}
Một phía của một tín hiệu thô. Sau chỗ ngắt, thang chia mịn hơn một nghìn lần. Tính ra.
:::
