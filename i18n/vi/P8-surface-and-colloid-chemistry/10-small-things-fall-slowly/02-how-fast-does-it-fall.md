---
title: Nó rơi nhanh đến đâu?
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/02-how-fast-does-it-fall.md
source_hash: 4201ddd0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hạt trong nước chịu sức hút của Trái Đất như mọi hòn đá khác. Vậy nó rơi. Chỉ còn câu hỏi: nhanh đến đâu? Với một viên sỏi thì bạn không cần chương này. Với một hạt đất sét, câu trả lời là nửa đầu câu chuyện về cái chai của Faraday.

## Bình phương của kích thước {#sec:stl-square-of-the-size}

Bạn đã biết ba lực ấy từ tập về các hiện tượng truyền (@sec:vsc-three-forces). Trọng lượng kéo xuống, lực đẩy của nước đẩy lên, còn lực cản níu một hạt đang chuyển động.

::: figure fig:stl-forces {fig=p8-10-three-forces width=1}
Một hạt lớn và một hạt rộng bằng một nửa, cả hai đang ở tốc độ không đổi của mình. Các mũi tên lực vẽ theo cùng một tỉ lệ, còn các mũi tên nét đứt của tốc độ theo một tỉ lệ khác. Mỗi lực lên hạt nhỏ bằng một phần tám của lực ấy lên hạt lớn.
:::

::: law law:stl-stokes (Hạt nhỏ rơi theo bình phương kích thước) {lean="none: tổng các lực với một định luật về lực cản lấy từ một nguồn"}
Một quả cầu có đường kính $d$ và khối lượng riêng $\rho_\mathrm{p}$ rơi qua một chất lỏng có khối lượng riêng $\rho$ và độ nhớt $\eta$ với tốc độ không đổi
$$ u = \frac{(\rho_\mathrm{p} - \rho)\,g\,d^2}{18\,\eta} . $$ {#eq:stl-stokes}
Điều này đúng cho một quả cầu ở xa thành bình và xa các quả cầu khác, và cho một dòng chảy chậm. Khi $u$ âm, mảnh ấy đi lên.
:::

Ta lấy nó từ @eq:vsc-settling, nơi nó đã được suy ra. Trọng lượng trừ lực đẩy đi theo thể tích, tức là theo $d^3$. Lực cản đi theo $d$. Trong ba bậc luỹ thừa, một bậc bị lực cản ăn mất, và còn lại hai.

::: example ex:stl-fall (Mười xentimét cho bốn hạt thạch anh)
Thạch anh có 2650 kg/m³. Nước ở 25 °C có 997 kg/m³ và 0,890 mPa s [@iapws2011]. Các hạt 10 µm, 1 µm, 100 nm và 10 nm cần bao lâu cho 10 cm?

*Hạt thứ nhất.*
$$ u = \frac{1653 \times \qty{9.81}{} \times (\qty{1.0}{}\times10^{-5})^2}{18 \times \qty{8.90}{}\times10^{-4}}\ \mathrm{m/s} = \qty{1.01}{}\times10^{-4}\ \mathrm{m/s} . $$
Đó là một phần mười milimét trong một giây, và $0{,}10/(1{,}01\times10^{-4}) = 990$ s cho quãng đường ấy, tức là 16 phút.

*Các hạt còn lại.* Không cần phép tính mới. Nhỏ đi mười lần nghĩa là chậm đi một trăm lần.

| Đường kính | Tốc độ | Thời gian cho 10 cm |
| --- | --- | --- |
| 10 µm | 0,10 mm/s | 16 phút |
| 1 µm | 1,0 µm/s | 27 giờ |
| 100 nm | 10 nm/s | 114 ngày |
| 10 nm | 0,10 nm/s | 31 năm |

*Nhìn lại.* Trong phần dự đoán, bạn có đoán là bốn tháng không? Kích thước chia cho một trăm, còn thời gian nhân với mười nghìn. Dòng cuối có một tốc độ kì lạ: trong một giây hạt rơi được bề rộng của một nguyên tử. Đó có còn là rơi không, khi mọi thứ quanh nó đều rung? Hãy giữ câu hỏi này cho mục sau.
:::

::: figure fig:stl-time-to-fall {fig=p8-10-time-to-fall width=1 interactive=stl-time-to-fall}
Thời gian cho 10 cm nước theo kích thước của hạt, cho thạch anh và cho vàng. Công thức không biết gì về sự rung của nước, và trong phần tô bóng nó hứa quá nhiều. Tính toán. Trên trang web, bạn có thể chọn kích thước và chất.
:::

Vàng nặng hơn, nên đường của nó thấp hơn. Một hạt vàng 10 nm rơi 0,1 mm trong một ngày và 3,5 cm trong một năm. Các chai của Faraday đã đứng 170 năm. Nếu chỉ có @eq:stl-stokes tác dụng thì không còn hạt nào cỡ ấy ở phía trên đáy.

## Một kích thước từ một cái đồng hồ {#sec:stl-clock}

Hãy lật ngược định luật. Nếu bạn biết một hạt đã rơi bao xa trong bao lâu, thì bạn biết kích thước của nó:
$$ d = \sqrt{\frac{18\,\eta\,h}{(\rho_\mathrm{p}-\rho)\,g\,t}} . $$ {#eq:stl-clock}

Đây là một cách cũ và rẻ để đo cỡ hạt của một thứ bột mà không ai rây nổi. Người ta khuấy bột vào nước, đợi, rồi xem nước đã trong xuống đến đâu. Faraday cũng nghĩ đến cách ấy. Không kính hiển vi nào cho ông thấy vàng của mình, nên ông muốn đánh giá các mảnh "theo thời gian chúng đi xuống qua chất lỏng" [@faraday1857]. Nhưng vài chất lỏng của ông không để thứ gì rơi xuống, dù ông đợi bao lâu.

::: example ex:stl-clock (Tinh bột trong một cái cốc cao)
Người ta khuấy tinh bột vào nước ở 20 °C. Sau 15 phút, mép trên của phần trắng đã xuống 6 cm. Các hạt ở mép này to bao nhiêu? Hãy lấy 1500 kg/m³ cho tinh bột, 998 kg/m³ và 1,00 mPa s cho nước.

$$ d = \sqrt{\frac{18 \times \qty{1.00}{}\times10^{-3} \times \qty{0.060}{}}{502 \times \qty{9.81}{} \times 900}}\ \mathrm{m} = \qty{1.6}{}\times10^{-5}\ \mathrm{m} . $$
Đó là 16 µm.

*Nhìn lại.* Bằng ánh sáng laser, người ta tìm thấy một nửa lượng tinh bột ngô nằm dưới 15,5 µm và một nửa cao hơn [@domenelopez2019]. Cỡ độ lớn đúng. Nhưng "mép" là gì? Các hạt lớn đã rời khỏi đó từ lâu, còn các hạt mịn vẫn ở phía trên như một lớp mù mỏng. Cái đồng hồ cho một kích thước ứng với một đường mà mắt bạn vẽ ra.
:::

Bạn có thể tự làm việc này với một cái cốc và một chiếc điện thoại ở @lab:stl-starch-and-milk.

## Kéo mạnh hơn {#sec:stl-pull-harder}

Không ai muốn đợi bốn tháng cho một hạt 100 nm. Kích thước đã cho sẵn, độ nhớt cũng vậy. Nhưng $g$ trong công thức thì có thể làm lớn hơn. Một cái ống chạy vòng tròn ép mọi thứ ra ngoài, như bạn cảm thấy trong ô tô khi vào khúc cua. Trong một cái máy ép với 1000 $g$, 114 ngày co lại còn 2,7 giờ.

::: figure fig:stl-spin {fig=p8-10-spin-it width=1}
Cùng một hạt, khi đứng yên và trong một cái ống đang quay. Mũi tên hướng ra ngoài dài gấp một nghìn lần trọng lượng, nên hình chỉ vẽ một mẩu của nó.
:::

Perrin đã phân loại các hạt của mình theo cách này, suốt nhiều tháng (@sec:perrin-counts). Và ngày nào bệnh viện cũng làm như thế với máu.

::: figure fig:stl-check-cream {fig=p8-10-check-cream width=1}
Một cốc sữa tươi chưa xử lí sau một đêm: giọt béo, quả cầu casein và phân tử đường sữa. Kích thước các mảnh không vẽ theo cùng một tỉ lệ.
:::

::: check chk:stl-cream (Tự kiểm tra)
1. Trong sữa tươi chưa xử lí, váng kem tụ ở trên cùng (@fig:stl-check-cream). Với một giọt béo thì $u$ mang dấu gì, và vì sao?
2. Một quả cầu casein nặng hơn nước và rộng khoảng 0,1 µm. Vì sao sáng hôm sau bạn không thấy một lớp casein dưới đáy?
3. Đường sữa cũng nặng hơn nước. Bạn có thể áp dụng @eq:stl-stokes cho một phân tử đường sữa không? Điều gì sẽ sai?
4. Một nhà máy ép các giọt béo qua một khe hẹp, và chúng ra nhỏ đi mười lần. Váng kem nổi lên chậm hơn bao nhiêu lần?
:::
