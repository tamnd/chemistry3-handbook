---
title: Hai nam châm, một con số
source: content/A2-structure-determination-by-spectroscopy/07-shielded-proton/02-two-magnets-one-number.md
source_hash: a595f11c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cùng một chất ở một thành phố khác {#sec:shi-another-magnet}

Một sinh viên đo benzene ở Hà Nội, trong một nam châm mà proton trả lời ở 60 MHz. Vòng cho một tín hiệu, cách chất chuẩn 442 Hz. Cô viết thư cho một người bạn ở thành phố khác. Phòng thí nghiệm của người bạn có sẵn benzene và có một máy mới 500 MHz, và người bạn trả lời: "3680 Hz."

Có ai trong hai người sai không? Hay benzene của người bạn không phải là cùng một chất? Hãy nghĩ một chút rồi đọc tiếp.

Không có gì sai cả. Nam châm của người bạn mạnh gấp $500/60 = 8{,}33$ lần. Proton của chất chuẩn trả lời nhanh gấp 8,33 lần, và proton của vòng cũng vậy. Vì thế *khoảng cách* giữa hai bên cũng tăng 8,33 lần, và $442 \times 8{,}33 = 3680$. Héc đếm số vòng trong một giây, và trong từ trường mạnh hơn thì có nhiều vòng hơn.

## Chia cho nam châm {#sec:shi-same-number}

Một con số cứ đổi từ thành phố này sang thành phố khác là một manh mối tồi. Vì vậy ta chia cho tần số của máy:
$$ \delta = \frac{\nu - \nu_\mathrm{ref}}{\nu_0} , $$ {#eq:shi-ppm}
trong đó $\nu$ là tần số của tín hiệu, $\nu_\mathrm{ref}$ của chất chuẩn và $\nu_0$ của máy. Ở Hà Nội, đó là $442/60\,000\,000 = 7{,}36 \times 10^{-6}$, còn ở chỗ người bạn là $3680/500\,000\,000 = 7{,}36 \times 10^{-6}$. Một phần triệu là một ppm, nên cả hai tờ phổ đều ghi 7,36 ppm.

Vì sao làm vậy lại được? @def:shi-nuclear-shielding có lí do. Đám mây trả lời tỉ lệ với từ trường. Phần mà nó lấy bớt là một *tỉ lệ* cố định, và tỉ lệ thì không cần biết cái toàn thể lớn bao nhiêu. Nếu đám mây lấy bớt một số tesla cố định thì không phép chia nào giúp được.

::: law law:shi-hertz-to-ppm (Héc và ppm) {lean="none: một quy tắc về đơn vị"}
Trên máy $x$ MHz, một ppm là $x$ Hz. Khoảng cách tính bằng ppm như nhau trên mọi nam châm. Khoảng cách tính bằng héc tăng theo nam châm.
:::

Quy tắc ngắn gọn như vậy vì "mega" và "phần triệu" triệt tiêu nhau. Ở 60 MHz, một ppm là 60 Hz, và ở 500 MHz là 500 Hz.

::: example ex:shi-two-magnets (Từ ppm ra héc và ngược lại)
1,4-Dimethylbenzene có tín hiệu ở 7,065 và 2,308 ppm. Trên máy 60 MHz và máy 500 MHz, chúng cách chất chuẩn bao xa?

Ở 60 MHz: $7{,}065 \times 60 = 423{,}9$ Hz và $2{,}308 \times 60 = 138{,}5$ Hz.

Ở 500 MHz: $7{,}065 \times 500 = 3532{,}5$ Hz và $2{,}308 \times 500 = 1154$ Hz.

Bây giờ đi ngược lại. Có người đọc một tín hiệu ở 1428 Hz trên máy 400 MHz. Khi ấy $\delta = 1428/400 = 3{,}57$ ppm. Hãy thử lại kết quả bằng bề rộng của tờ phổ: gần như mọi proton nằm giữa 0 và 12 ppm, nên trên máy này, một câu trả lời lớn hơn khoảng 5000 Hz là đáng ngờ.
:::

::: figure fig:shi-sixty-and-five-hundred {fig=a2-07-sixty-and-five-hundred width=1}
1,4-Dimethylbenzene trên hai nam châm. Trên trục tính bằng héc, khi nam châm mạnh lên thì các tín hiệu chạy ra xa số 0. Trên trục tính bằng ppm, không có gì dời đi. Vẽ từ các độ chuyển dịch của bản ghi 834 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm [@bmrb2026]; bề rộng của các vạch là tự đặt.
:::

## Vậy mua nam châm lớn hơn để làm gì? {#sec:shi-bigger-magnet}

Nếu ppm ở đâu cũng như nhau thì một nam châm 60 MHz là đủ. Nó rẻ hơn nhiều, và đặt vừa trên bàn. Bỏ thêm tiền thì được gì?

Hãy nhìn một phân tử thật. Acid linoleic là một acid béo có trong dầu thực vật. Từ 3,0 đến 1,7 ppm, nó có ba tín hiệu: ở 2,77, ở 2,35 và ở 2,05 ppm. Mỗi tín hiệu là một cái lược nhỏ gồm nhiều vạch. Vì sao một tín hiệu có nhiều vạch là vụ án của Chương 8. Ở đây bạn chỉ cần biết một điều về những cái lược: khoảng hở giữa các răng có độ rộng cố định tính bằng *héc*. Chúng do các láng giềng trong phân tử gây ra, và không nam châm nào kéo giãn được chúng.

Vậy hãy so sánh. Các tín hiệu ở 2,35 và ở 2,05 ppm cách nhau 0,30 ppm. Ở 500 MHz, đó là 149 Hz, còn ở 60 MHz là 18 Hz. Hai cái lược rộng khoảng 15 Hz và 21 Hz trên *cả hai* máy. Ở 500 MHz, giữa chúng là một con đường trống. Ở 60 MHz, cái lược này vừa hết thì cái kia bắt đầu.

::: figure fig:shi-why-a-big-magnet {fig=a2-07-why-a-big-magnet width=1}
Ba tín hiệu của acid linoleic trên hai nam châm. Tính bằng héc, các cái lược rộng như nhau, nên trên trục ppm chúng bè ra ở 60 MHz và hẹp lại ở 500 MHz. Tính từ các độ chuyển dịch của bản ghi 604 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm [@bmrb2026], với các khoảng hở 7,0 và 7,5 Hz.
:::

::: law law:shi-magnet-separates (Nam châm mạnh hơn làm được gì) {lean="none: một phép so sánh giữa hai đơn vị"}
Nam châm mạnh hơn không làm thay đổi độ chuyển dịch. Nó đưa hai *tín hiệu* ra xa nhau tính bằng héc và để nguyên bên trong mỗi cái lược, nên những tín hiệu trước đây nằm chồng lên nhau có thể tách ra.
:::

Còn một điều lợi thứ hai. Trong từ trường mạnh hơn, máy cũng nhận được điện áp mạnh hơn từ cùng một mẫu, nên cần ít chất hơn hoặc ít thời gian hơn. Nam châm và cuộn dây làm việc ra sao thì Tập A3 kể.

Một danh sách tín hiệu không ghi tần số của máy vẫn còn có giá trị, vì các độ chuyển dịch tính bằng ppm. Một danh sách *héc* mà không ghi tần số thì chẳng có giá trị gì. Khi viết một bản ghi, hãy ghi cả dung môi và tần số. Vì sao phải ghi dung môi thì @sec:shi-other-room sẽ nói.

::: check chk:shi-two-towns
1. Ở 500 MHz, một tín hiệu cách chất chuẩn 1810 Hz. Tính bằng ppm, nó đứng ở đâu? Ở 60 MHz, nó cách bao nhiêu héc?
2. Hai tín hiệu cách nhau 0,05 ppm. Mỗi tín hiệu rộng 9 Hz. Ở 60 MHz, chúng có chạm nhau không? Còn ở 500 MHz?
3. Một người bạn nói: "Trong nam châm mới của tôi, mọi proton đều ít được chắn hơn, vì các số tính bằng héc lớn hơn." Bạn trả lời thế nào?
:::
