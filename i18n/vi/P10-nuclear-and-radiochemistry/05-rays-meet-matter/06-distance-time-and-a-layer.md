---
title: Khoảng cách, thời gian và một lớp chắn
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/06-distance-time-and-a-layer.md
source_hash: 36bbc76f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngọn nến trong một sảnh tối soi sáng cuốn sách cách nó một mét. Ở ba mét thì bạn không đọc được nữa. Vẫn ngọn nến ấy, giữa bạn và nó không có bức tường nào, và không khí chẳng lấy đi gì. *Ánh sáng ở đâu?* Nó còn nguyên. Nó chỉ trải ra trên một khoảng rộng hơn.

## Bình phương của khoảng cách {#sec:rys-square}

::: law law:rys-inverse-square (Định luật bình phương) {lean="none: diện tích của mặt cầu, nhắc lại"}
Một nguồn nhỏ phát tia đều ra mọi phía. Nếu ở giữa không có gì lấy mất tia nào, thì số tia gặp mỗi xentimét vuông giảm theo bình phương của khoảng cách,
$$ \frac{I_2}{I_1} = \left(\frac{r_1}{r_2}\right)^2 . $$ {#eq:rys-square}
:::

Lí do là một quả cầu bao quanh nguồn. Mọi tia đều đi qua nó, dù nó to hay nhỏ, và diện tích của nó là $4\pi r^2$ (@fig:rys-square). Bạn đã gặp chính quy tắc này trong một bài tập của *Toán học cho người học hoá* (@exr:slo-inverse-square).

::: figure fig:rys-square {fig=p10-05-square-of-the-distance width=1}
Cùng chín tia ấy ở một, hai và ba mét. Chúng rơi lên một viên gạch, lên bốn viên và lên chín viên.
:::

::: example ex:rys-three-metres (Từ một mét ra ba mét)
*Câu hỏi.* Một máy đếm cách một nguồn nhỏ một mét chỉ 900 số đếm mỗi phút trên mức nền. Ở ba mét thì nó chỉ bao nhiêu?

*Cách làm.* $900\times(1/3)^2 = 100$ số đếm mỗi phút trên mức nền.

*Kiểm tra.* Từ một ra ba mét là gấp ba. Ở giữa, tại hai mét, sẽ là 225. Ba con số là 900, 225 và 100, và mỗi số nhân với bình phương khoảng cách của nó đều cho 900.

*Điều đó nghĩa là gì.* Lùi hai bước thì bớt được tám phần chín. Không lớp chắn nào rẻ đến thế. Nhưng định luật đòi một nguồn *nhỏ* và một căn phòng trống. Cạnh một vật lớn, một sàn nhà hay một bức tường tự nó phát ra tia, thì lùi hai bước giúp được ít hơn nhiều.
:::

Hãy đọc định luật theo chiều ngược lại nữa. Từ một mét vào mười xentimét, con số tăng lên *gấp trăm lần*.

## Ba cách để nhận ít hơn {#sec:rys-three-ways}

Một liều gồm những gì đến trong mỗi giây và số giây bạn ở lại. Vậy có ba cách để nhận ít hơn.

- *Khoảng cách.* Bình phương làm hết việc.
- *Thời gian.* Nửa thời gian là nửa liều. Đây là cách đơn giản nhất trong ba cách, và là cách người ta hay quên nhất.
- *Một lớp chắn.* Nó lấy đi một phần, và phần nào thì tuỳ vào năng lượng và vật liệu. Với tia alpha và beta, một lớp mỏng là đủ. Với photon, hãy nghĩ bằng các lớp giảm nửa.

@fig:rys-three-ways đặt những con số vào một trường hợp: một nguồn nhỏ phát photon của caesium (xesi), một người cách một mét, một giờ.

::: figure fig:rys-three-ways {fig=p10-05-three-ways-to-get-less width=1}
Phần còn lại của một liều, tính bằng phần trăm, trong một trường hợp tính toán với photon 662 keV. Mỗi cột đổi một thứ, và cột cuối đổi cả ba.
:::

Ở ba mét là một phần chín. Với hai mươi phút là một phần ba. Sau một xentimét chì là 29 phần trăm, hay thật ra là hơn một chút, vì có những photon bị tán xạ (@sec:rys-narrow-and-broad). Cả ba cùng nhau để lại khoảng một phần trăm. *Chúng nhân với nhau, vì mỗi cách tác động lên những gì các cách kia để lại.*

Bạn hiểu vì sao những người làm việc với tia nghĩ đến cả ba, và theo đúng thứ tự này. Đi ra xa thì không mất tiền. Làm nhanh cũng không mất tiền. Một lớp chắn thì tốn tiền, nặng, và có thể sai loại, như khi lấy chì chắn tia beta. Và có một cách thứ tư đứng trước tất cả: đừng để nguồn ở đó, nếu không có nó vẫn trả lời được câu hỏi. Các bài thực hành của chúng tôi được làm theo cách này.

## Còn sau đó? {#sec:rys-afterwards}

Người đứng sau bức tường, còn chính bức tường đã chặn hàng triệu photon. Bây giờ nó có nguy hiểm không?

::: misconception mis:rys-wall-remembers (Cái gì đã chặn các tia thì bây giờ phóng xạ)
*"Tấm tạp dề chì đã hứng biết bao nhiêu tia, chắc nó phải chứa đầy tia."* Một photon kết thúc trong chì đã đẩy một electron. Electron ấy đã dừng lại, và còn chút hơi ấm. Không hạt nhân nào của chì thay đổi (@sec:rys-heat), và không có gì nằm bên trong chờ để thoát ra sau này. Trong một nghiên cứu ở Anh, học sinh 16 tuổi thường lẫn lộn thứ mà các tia đã chạm tới với thứ mang chất phóng xạ [@millar1996]. Câu hỏi giúp gỡ rối là câu của *Nguyên tử và Bảng tuần hoàn*: có chất ấy *ở trên* nó hay *ở trong* nó không (@mis:dec-near-is-radioactive)? Có những tia làm thay đổi được một hạt nhân, và Chương 10 nói về chúng. Photon của các nuclit trong chương này thì không làm được.
:::

::: check chk:rys-three-ways
1. Ở nửa mét, một máy đếm chỉ 400 số đếm mỗi phút trên mức nền. Ở một mét thì nó chỉ bao nhiêu?
2. Cách nào bớt được nhiều hơn: khoảng cách gấp đôi, hay thời gian một nửa?
3. Vì sao định luật bình phương không đúng cho ánh sáng trước một bức tường trắng được chiếu đều?
4. Có người lùi từ một mét ra hai mét và ở lại lâu gấp bốn lần. Được lợi gì?
:::
