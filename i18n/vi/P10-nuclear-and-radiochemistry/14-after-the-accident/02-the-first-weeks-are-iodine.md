---
title: Những tuần đầu là của iodine
source: content/P10-nuclear-and-radiochemistry/14-after-the-accident/02-the-first-weeks-are-iodine.md
source_hash: f5e34b1b
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, chúng ta đã nhìn những gì còn lại sau hàng chục năm. Bây giờ hãy quay về ngày đầu tiên. Vào ngày ấy, caesium (xesi) không phải là chuyện chính. Với tai nạn năm 1986, uỷ ban của Liên Hợp Quốc nêu khoảng 1760 PBq iodine-131 (iot), và chừng ấy gấp hai mươi lần caesium-137 [@unscear2020annexb].

Một tờ báo gọi tất cả những thứ này là "phóng xạ". Nhà hoá học thì thấy một hỗn hợp. *Mỗi nguyên tố trong đó đi con đường riêng của mình, và mỗi nuclit có thời gian riêng của mình.*

::: figure fig:fal-three-roads {fig=p10-14-three-elements-three-roads width=1 interactive=three-elements-three-roads}
Một cơn mưa, ba con đường. Iodine đi qua cỏ và sữa đến tuyến giáp. Caesium đi cùng kali vào thịt, và phần nhiều của nó ở lại trong đất sét. Strontium đi cùng calcium (canxi) đến xương. Hình vẽ minh hoạ, không phải bản đồ.
:::

## Con đường ngắn {#sec:fal-short-road}

Iodine đứng ở nhóm 17, dưới chlorine (clo) và bromine (brom). Cơ thể cần một ít iodine, và chỉ có một cơ quan gom nó: tuyến giáp, một tuyến nhỏ ở cổ họng. Tuyến ấy lắp iodine vào hormone của mình. Nó không phân biệt được iodine-131 với iodine-127 thông thường, vì các đồng vị của một nguyên tố có cùng hoá học. Y học tận dụng điều này, còn sau một tai nạn thì cũng điều ấy gây hại.

Iodine đi từ một đám mây vào một cái tuyến bằng cách nào? Bằng một con đường ngắn, mà vào mọi ngày khác thì cũng vô hại.

::: figure fig:fal-grass {fig=p10-14-grass-cow-milk width=1}
Con đường ngắn của iodine-131 trong một mùa hè. Mỗi ngày một con bò gặm một khoảng cỏ rộng. Những gì nằm trên nhiều mét vuông dồn lại vào vài lít sữa.
:::

Điều bất ngờ ở đây là con bò. Một người đứng trên đồng cỏ chỉ chạm vào một mét vuông. Một con bò thì mỗi ngày gặm một khoảng rộng, và một phần iodine đi vào sữa. Vậy con đường này làm hai việc cùng lúc. Nó *gom lại* từ một diện tích lớn, và nó *nhanh*. Sau một hai ngày sữa đã ở cửa hàng, trong khi iodine-131 vẫn còn gần như đủ các nguyên tử của nó.

## Tám ngày, tám mươi ngày {#sec:fal-eighty-days}

::: example ex:fal-eighty-days (Một phần nghìn)
*Cho biết.* Iodine-131 có chu kì bán rã 8,03 ngày. *Sau bao nhiêu ngày thì còn lại một phần nghìn của nó?*

*Cách làm.* Chia đôi cho đến khi được một phần nghìn. Mười lần chia đôi cho $1/2^{10} = 1/1024$.

*Tính.* $10 \times 8{,}03 = 80$ ngày. Dùng lôgarit thì đó là $8{,}03 \times \log_2 1000 = 8{,}03 \times 9{,}97 = 80{,}0$ ngày.

*So sánh.* Cũng trong 80 ngày ấy, caesium-137 mất 0,5 phần trăm.

*Nhìn lại.* Chỉ cần nhớ ba con số: 8 ngày cho một nửa, 27 ngày cho một phần mười, 80 ngày cho một phần nghìn.
:::

::: figure fig:fal-first-weeks {fig=p10-14-first-weeks width=1}
Tỉ lệ iodine-131 còn lại, từng ngày một. Các mốc là 8 ngày, 27 ngày và 80 ngày. Mô hình chỉ tính từ chu kì bán rã; những gì mưa và sự lớn lên của cỏ làm thêm không có trong đó.
:::

Có một ngày caesium vượt lên. Lúc đầu, iodine-131 có độ phóng xạ gấp $1760/85 = 20{,}7$ lần caesium-137. Muốn mất khoảng cách ấy, nó cần $\log_2 20{,}7 = 4{,}4$ chu kì bán rã, tức là 35 ngày. Điều này đúng cho tổng của tất cả những gì đã thoát ra. Ở từng ngôi làng thì hỗn hợp khác đi, vì iodine và caesium không di chuyển theo cùng một cách.

## Những ngày nào nặng nhất {#sec:fal-which-days}

Bây giờ hãy đếm những gì sữa mang đến, không phải những gì nằm trên cỏ. Lấy mô hình đơn giản nhất: mỗi ngày đàn bò ăn cùng một lượng cỏ, và iodine trên cỏ chỉ phân rã chứ không làm gì khác. Vào những ngày nào thì sữa mang nhiều nhất?

::: derivation der:fal-first-days (Phần của những ngày đầu) {lean="none: tổng của những lần chia đôi"}
Sữa của một ngày mang một lượng tỉ lệ với những gì còn lại vào ngày ấy. Vậy tổng đến ngày $t$ là diện tích dưới đường cong phân rã từ 0 đến $t$. Diện tích dưới cả đường cong ứng với tất cả các nguyên tử. Các nguyên tử đã phân rã tính đến ngày $t$ là tỉ lệ $1 - 2^{-t/t_{1/2}}$, và diện tích lớn lên theo cùng một cách:
$$ \text{tỉ lệ tính đến ngày } t = 1 - 2^{-t/t_{1/2}} $$ {#eq:fal-first-days}
:::

Sau 8 ngày, một nửa của tất cả những gì sữa sẽ mang đã được mang đi rồi. Sau 16 ngày là ba phần tư, và sau 27 ngày là chín phần mười. *Tuần đầu nặng bằng tất cả các tuần sau nó.*

::: figure fig:fal-milk {fig=p10-14-what-the-milk-carries width=1}
Những gì sữa đã mang cho đến lúc này, tính theo tỉ lệ của tất cả những gì nó sẽ mang. Các bậc đánh dấu một, hai và ba chu kì bán rã. Mô hình chỉ có phân rã, từ @eq:fal-first-days. Trên một đồng cỏ thật, mưa và cỏ mới làm cho những ngày đầu còn nặng hơn nữa.
:::

## Nơi nó bị chặn lại, và nơi nó không bị chặn {#sec:fal-stopped-or-not}

Đường cong này giải thích một đoạn lịch sử. Sau một tai nạn, sữa của những tuần đầu là việc của cơ quan có thẩm quyền, và việc ấy phải nhanh. Hai tai nạn lớn khác nhau đúng ở chỗ này.

Năm 1986, đó là cuối tháng 4. Ở nhiều vùng, bò đã ra đồng cỏ. Những người sống quanh nhà máy, nhất là ở các làng, không được báo kịp thời, và sữa đã được uống [@unscear2020annexb]. Uỷ ban viết rằng sữa và rau ăn lá là con đường đưa iodine đến tuyến giáp, và tuyến giáp của trẻ em bị nặng nhất [@unscearchernobyl2026].

Năm 2011, đó là tháng 3, và ở Nhật Bản cỏ mới chỉ bắt đầu mọc. Phần lớn gia súc ở trong chuồng và ăn thức ăn dự trữ. Cơ quan có thẩm quyền đo thực phẩm và giữ lại những gì vượt giới hạn của họ [@unscear2020annexb].

Vậy sự khác nhau có hai phần, một mùa trong năm và một lời thông báo. Phần thứ nhất là may mắn. Phần thứ hai là một quyết định, và nó cần những người đo, những người nói ra và những người tin họ.

Iodine đã để lại điều gì cho trẻ em của năm 1986 thì có ở @sec:fal-thyroid. Ở đây chỉ thêm một điều về thời gian: người ta nhận liều từ iodine-131 trong vài tuần, nhưng căn bệnh có thể theo sau thì cần nhiều năm. *Khi người ta đếm được hậu quả thì nguyên nhân đã phân rã từ lâu.*

::: figure fig:fal-check-who {fig=p10-14-check-who-is-who width=1}
Tỉ lệ còn lại của ba nuclit sau một tháng, một năm và mười năm. Tên của chúng thì thiếu.
:::

::: check chk:fal-who-is-who
Trong @fig:fal-check-who, ba hàng ứng với iodine-131, caesium-134 và caesium-137.

1. Hàng nào ứng với nuclit nào?
2. Một mẫu cỏ được lấy một năm sau cơn mưa và chưa từng được đo. Phòng thí nghiệm còn tìm ra iodine-131 trong đó không?
3. Có người nói: "Trong đất họ chỉ tìm thấy caesium, vậy là không có iodine." Câu này sai ở đâu?
:::
