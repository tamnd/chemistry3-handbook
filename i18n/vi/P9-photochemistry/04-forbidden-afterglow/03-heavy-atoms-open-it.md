---
title: Nguyên tử nặng mở cánh cửa
source: content/P9-photochemistry/04-forbidden-afterglow/03-heavy-atoms-open-it.md
source_hash: e45f1b8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy lấy dự đoán của bạn ra. Ba bản của một phân tử, với chlorine, bromine và iodine ở mép. Bản nào sáng lâu nhất sau khi đèn tắt?

Người ta dễ nói là iodine. Nguyên tử nặng thì chậm và lười, ta nghĩ vậy, và giữ mọi thứ lại. Điều ngược lại mới đúng. Để thấy vì sao, bạn chỉ cần chính nguyên tử ấy và một con số đo được.

## Ba nguyên tử và một khoảng cách {#sec:aft-three-atoms}

Lấy một nguyên tử chlorine, không phải phân tử. Ở lớp ngoài của nó còn một chỗ trống. Đám mây electron với cái lỗ ấy quay quanh hạt nhân, và nó có một spin. Spin có thể đứng thuận hay ngược với chiều quay. Vì vậy mức thấp nhất của nguyên tử là hai mức, cách nhau một khoảng nhỏ. Khoảng ấy là *số đo trực tiếp* cho biết spin cảm thấy quỹ đạo mạnh đến đâu.

::: figure fig:aft-halogens {fig=p9-04-halogens-split-their-level width=1}
Mức thấp nhất của một nguyên tử halogen là hai mức, vì spin cảm thấy quỹ đạo. Mọi khoảng cách theo cùng một tỉ lệ. Các giá trị đo được [@nistatomiclevels2026].
:::

| Nguyên tử | Số proton | Khoảng cách của hai mức, cm⁻¹ |
| --- | ---: | ---: |
| Fluorine (flo) | 9 | 404,14 |
| Chlorine | 17 | 882,35 |
| Bromine | 35 | 3685,24 |
| Iodine | 53 | 7603,15 |

Các con số lấy từ các bảng của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ [@nistatomiclevels2026]. Từ fluorine đến iodine, khoảng cách tăng 19 lần. Hạt nhân có nhiều proton hơn kéo electron lướt qua nó với tốc độ cao hơn, và electron cảm thấy một từ trường mạnh hơn.

Bây giờ đến chỗ rò. Sự ghép spin-quỹ đạo trộn một phần singlet vào triplet. Nếu sự ghép mạnh gấp đôi thì phần *hàm sóng* bị trộn vào lớn gấp đôi. Nhưng ánh sáng hỏi *bình phương* của moment lưỡng cực chuyển mức (@sec:jmp-square). Sự ghép mạnh gấp đôi cho tốc độ gấp bốn.

::: example ex:aft-halogens (Bình phương của ba tỉ số)
*Câu hỏi.* Một sự lật spin sẽ nhanh hơn bao nhiêu khi các nguyên tử chlorine của một phân tử được thay bằng bromine, và bromine bằng iodine, nếu không có gì đáng kể ngoài sự ghép của halogen?

*Tính.* Bình phương tỉ số của các khoảng cách:
$$ \left(\frac{\qty{3685.24}{}}{\qty{882.35}{}}\right)^2 = \qty{17.4}{}, \qquad \left(\frac{\qty{7603.15}{}}{\qty{3685.24}{}}\right)^2 = \qty{4.3}{}, \qquad \left(\frac{\qty{7603.15}{}}{\qty{882.35}{}}\right)^2 = 74 . $$

*Nhìn lại.* Từ chlorine đến iodine, sự lật spin nhanh hơn 74 lần, và việc gì mất ít thời gian hơn 74 lần thì kéo dài ngắn hơn 74 lần. Nếu bản có chlorine sáng một giây, thì bản có iodine sáng khoảng một phần trăm giây. Nhân hai kết quả đầu với nhau để kiểm tra: $17{,}4 \times 4{,}3 = 75$, đúng như phải thế, nếu tính cả sai lệch do làm tròn.
:::

Vậy đây là câu trả lời cho dự đoán. *Nguyên tử nặng không giữ ánh sáng lại. Chúng thả nó ra.* Ánh lưu quang sáng hơn trong khoảnh khắc đầu, và nó hết sớm hơn.

## Điều đã đo được {#sec:aft-measured}

Năm 1949, Donald McClure ở Berkeley đo xem ánh sáng từ các triplet kéo dài bao lâu, cho rất nhiều phân tử hữu cơ. Các thời gian đi từ một phần mười nghìn giây đến khoảng mười giây. Khi ông so những phân tử giống nhau mà mang các halogen nặng dần, thì cơ hội của đường về nhà tăng gần như theo bình phương của năng lượng spin-quỹ đạo của halogen [@mcclure1949]. Ông dùng điều ấy làm bằng chứng. Nếu nguyên tử nặng hơn làm ánh sáng nhanh lên theo đúng cách này, thì đường về phải cần một sự lật spin, và trạng thái đang chờ phải là triplet.

::: law law:aft-heavy-atom (Hiệu ứng nguyên tử nặng) {evidence=xp:aft-phthalimides lean="none: một quy tắc rút ra từ các dãy đo được, có ngoại lệ"}
Một nguyên tử nặng trong phân tử hay ở cạnh phân tử làm mọi sự lật spin nhanh hơn. Trong một dãy phân tử cùng loại, hằng số tốc độ của ánh sáng từ T₁ tăng đại khái theo bình phương của sự ghép spin-quỹ đạo của nguyên tử nặng. Đó là **hiệu ứng nguyên tử nặng**.
:::

::: experiment xp:aft-phthalimides (Một phân tử, ba thứ mép)
Năm 2024, một nhóm ở Rennes làm các bản của một phân tử, một phthalimide, với tám nguyên tử hydrogen ở mép các vòng của nó, hoặc tám nguyên tử fluorine, hoặc tám nguyên tử bromine [@demangeat2024]. Họ hoà tan từng bản và làm đông dung dịch ở 77 K, nhiệt độ của nitơ đang sôi. Sau khi đèn tắt, cả ba cho ánh sáng xanh lam lục có đỉnh ở gần 460 nm. Thời gian sống của nó vào khoảng 1,0 s với hydrogen, khoảng 1,0 s với fluorine, và 6,3 ms với bromine. Các tác giả viết rằng bằng mắt thường người ta thấy một ánh lưu quang dài, và với bromine thì hầu như không thấy gì.
:::

::: figure fig:aft-square {fig=p9-04-square-of-a-ratio width=1}
Thời gian sống của ánh sáng từ T₁ theo khoảng cách spin-quỹ đạo của nguyên tử halogen, cả hai trên các thang luỹ thừa của mười. Các chấm đặc: hai phthalimide có fluorine và bromine, đo được [@demangeat2024]. Đường nét đứt giảm theo bình phương, như quy tắc nói. Nó được vẽ qua chấm của bromine và là một mô hình. Dải ở trên là thời gian sống của bản có hydrogen, bản không có halogen.
:::

Hãy đem quy tắc của chính bạn ra thử. Từ fluorine đến bromine, bình phương của tỉ số là $(3685/404)^2 = 83$. Các thời gian sống đo được khác nhau $1{,}0\ \mathrm{s} / 6{,}3\ \mathrm{ms} = 160$ lần. Như thế là tốt hay tồi?

Đó là điều mà một quy tắc như vậy làm được. Thứ tự đúng, và độ lớn đúng trong vòng một thừa số hai. Không nên đòi hơn, vì ba lí do. Quy tắc chỉ tính ánh sáng, còn thời gian sống tính cả sự mất không có ánh sáng. Bản có fluorine sáng lâu bằng bản có hydrogen, nên trong nó fluorine không cầm quyền: phần còn lại của phân tử có một chỗ rò nhỏ của riêng nó. Và hai halogen có thể làm thay đổi trong phân tử nhiều thứ hơn là từ tính của nó.

Có lời cảnh báo thứ tư, từ chính bài báo ấy. Trong *tinh thể* của các phân tử này, thứ tự đơn giản không còn nữa. Ở đó bromine còn đổi cách các phân tử xếp chồng, và điều này đáng kể hơn [@demangeat2024]. *Quy tắc đúng trong một dãy mà chỉ có trọng lượng thay đổi.* Ít có dãy nào tử tế đến thế.

## Một hàng xóm nặng là đủ {#sec:aft-heavy-neighbour}

Nguyên tử nặng có phải thuộc về phân tử không? Không. Chỉ cần đám mây của phân tử kích thích vươn vào đám mây của một nguyên tử nặng ở cạnh nó.

Reineke và Baldo đặt một phân tử hữu cơ, NPB, vào hai loại nhựa [@reineke2013]. Một loại là polystyrene. Loại kia là polystyrene có một nguyên tử bromine trên mỗi vòng. Phân tử bên trong là một, và không có gì liên kết với nó. Trong nhựa thường, ánh lưu quang của nó có thời gian sống 400 ms, ở nhiệt độ phòng và trong khí nitơ. Trong nhựa có bromine, nó là 108 ms.

::: figure fig:aft-neighbour {fig=p9-04-heavy-neighbour-is-enough width=1}
Cùng một phân tử trong hai loại nhựa. Chỉ có hàng xóm là khác: bên phải, mỗi vòng của nhựa mang một nguyên tử bromine. Các thời gian sống của ánh lưu quang, đo ở nhiệt độ phòng [@reineke2013].
:::

Hai tác giả cũng xem độ sáng, và đây là một câu đố hay. Đời sống ngắn đi 3,7 lần, mà vẫn có *nhiều* ánh sáng muộn hơn, gấp 1,55 lần, so với sự phát sáng. Làm sao một đời sống có thể vừa ngắn hơn vừa sáng hơn? Hãy nghĩ đến các phần. Hiệu suất của ánh sáng từ T₁ là hằng số tốc độ của nó nhân với thời gian sống. Thời gian sống đã giảm còn $1/3{,}7$, và ánh sáng đã tăng 1,55 lần. Vậy hằng số tốc độ của ánh sáng, nhân với số phân tử đến được T₁, phải đã tăng $1{,}55 \times 3{,}7 = 5{,}7$ lần. Một nguyên tử nặng mở *mọi* cánh cửa cần sự lật spin: vào T₁, ra khỏi T₁ có ánh sáng, và ra khỏi T₁ không có ánh sáng. Hai tác giả nói thẳng rằng các con số của họ không cho biết mỗi cánh cửa đã được thêm bao nhiêu.

Chuyện này đi xa được đến đâu? Đặt nguyên tử nặng không phải ở mép mà ở chính giữa, và để ánh sáng đến từ các electron của chính nó. Phức chất ruthenium mà bạn đã gặp ở @sec:jab-five-molecules làm xong sự lật spin sau 40 fs [@bhasikuttan2002], và nó cho ánh sáng đỏ từ triplet với thời gian sống 650 ns [@wikipediarubpy2026]. Từ một giây đến chưa đầy một phần triệu giây: đó là khoảng mà trong đó các nhà hoá học có thể chỉnh đồng hồ của một triplet bằng cách chọn một nguyên tử. Những người làm màn hình dùng điều này (@exr:aft-screen).

## Tự kiểm tra

::: check chk:aft-order
@fig:aft-check-order cho thấy ba phân tử có vòng với một nguyên tử khác nhau ở mép.

1. Xếp chúng theo thời gian sống của ánh lưu quang trong một khối thuỷ tinh đông cứng, lâu nhất đứng trước.
2. Phân tử có chlorine có thời gian sống 0,30 s. Hãy ước lượng thời gian sống của phân tử có bromine bằng @law:aft-heavy-atom.
3. Trong ba phân tử, ở phân tử nào có nhiều phân tử đến được T₁ nhất? Vì sao điều này không suy ra được từ thời gian sống của ánh lưu quang?
:::

::: figure fig:aft-check-order {fig=p9-04-check-order-the-lifetimes width=1}
Cho @chk:aft-order. Ba phân tử, giống nhau trừ một nguyên tử.
:::
