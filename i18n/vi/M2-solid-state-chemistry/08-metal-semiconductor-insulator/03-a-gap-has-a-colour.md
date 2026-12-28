---
title: Vùng cấm có một màu
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/03-a-gap-has-a-colour.md
source_hash: 584c9aec
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiệt chỉ thỉnh thoảng mới nâng được một electron qua vùng cấm. Ánh sáng làm việc ấy trong một nhát. Một photon gặp một electron, và hoặc photon có đủ năng lượng cho cả vùng cấm, hoặc nó cứ thế đi tiếp.

## Cái bờ {#sec:mse-edge}

Hãy cho ánh sáng trắng đi vào một tinh thể cadmium sulfide. Vùng cấm của nó là 2,42 eV. Một photon xanh lam với 2,8 eV có thừa năng lượng. Nó biến mất, và một electron cùng một lỗ trống ra đời. Một photon đỏ với 1,9 eV thì có quá ít. Không có chỗ nào để photon này nâng electron lên, vì trong vùng cấm không có mức nào. Nó đi qua như thể chẳng có ai ở đó.

Vậy ánh sáng bị cắt làm hai. Tất cả những gì ở trên vùng cấm bị chặn lại, và tất cả những gì ở dưới thì đi qua (@fig:mse-edge-step). Hãy so với một chất màu hữu cơ. Chất màu *cắn một miếng* ra khỏi ánh sáng, vì nó có vài mức riêng lẻ. Còn một vùng có các mức liền nhau, nên khi năng lượng đã đủ thì mọi năng lượng lớn hơn cũng đủ.

::: definition def:mse-absorption-edge (Bờ hấp thụ) {concept=absorption-edge lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Bờ hấp thụ** của một chất rắn là chỗ trong quang phổ mà sự hấp thụ bắt đầu. Ánh sáng có sóng dài hơn thì đi qua, và ánh sáng có sóng ngắn hơn thì bị chặn.
:::

Cái bờ ấy ở đâu? Một photon có bước sóng $\lambda$ mang năng lượng $hc/\lambda$ (@eq:fla-packet). Hãy đặt nó bằng vùng cấm, và đổi các số sang những đơn vị chúng ta dùng:

$$ \frac{\lambda}{\text{nm}} = \frac{1240}{E_\mathrm{g}/\text{eV}}. $$ {#eq:mse-edge}

::: figure fig:mse-edge-step {fig=m2-08-edge-in-the-spectrum width=1}
Một tinh thể cadmium sulfide làm gì với ánh sáng trắng. Mọi thứ ở bên trái 512 nm bị chặn. Bậc thềm được vẽ hơi mềm, và màu của ô vuông được tính từ phần ánh sáng còn lại.
:::

Bây giờ bạn lấy dự đoán của mình ra được rồi. Với cadmium sulfide, bờ nằm ở $1240/2{,}42 = 512$ nm. Tím, xanh lam và phần đầu của xanh lục mất đi. Còn lại là phần sau của xanh lục, vàng, cam và đỏ. Mắt nhìn tổng ấy thành *vàng*. Nếu bạn đã viết "xanh lam, vì nó lấy xanh lam", thì bạn đã lẫn cái chất rắn giữ lại với cái nó trả về. Mắt nhận phần còn lại.

Còn bột thì sao? Ánh sáng chạy qua nhiều hạt nhỏ, bị hắt lại ở các mặt của chúng rồi lại đi ra. Trên lối đi, nó mất cùng phần ấy. Bột của một chất không màu thì trắng, như bạn đã biết với muối và đường ăn, còn bột cadmium sulfide thì vàng.

## Từ không màu đến đen {#sec:mse-row}

::: example ex:mse-edges (Bốn viên đá, bốn cái bờ)
*Bờ của kim cương (5,47 eV), sphalerite (3,54 eV), gallium phosphide (2,22 eV) và silicon (1,12 eV) nằm ở đâu, và mắt thấy gì?*

*Chia.* $1240/5{,}47 = 227$ nm, $1240/3{,}54 = 350$ nm, $1240/2{,}22 = 559$ nm và $1240/1{,}12 = 1107$ nm.

*So với mắt.* Mắt thấy từ khoảng 400 đến 700 nm. Hai bờ đầu nằm trong vùng tử ngoại. Không ánh sáng nhìn thấy nào bị chặn, nên kim cương không màu và bột sphalerite thì trắng.

*Gallium phosphide.* Bờ nằm ở giữa. Tím, xanh lam và xanh lục mất đi, còn vàng, cam và đỏ ở lại. Chúng ta dự đoán màu cam.

*Silicon.* Bờ nằm trong vùng hồng ngoại. Mọi photon nhìn thấy được đều có hơn 1,12 eV, và tất cả bị chặn. Không có ánh sáng nhìn thấy nào đi qua.

*Nhìn lại.* Đó là hàng trong @fig:mse-opening, và chỉ có một con số đã thay đổi: không màu, trắng, cam, xám. Với ánh sáng hồng ngoại có sóng dài hơn 1107 nm, silicon sẽ trong như cửa kính.
:::

Vì sao silicon xám và bóng, chứ không đen như bồ hóng? Một chất rắn lấy ánh sáng mạnh như vậy thì cũng hắt trở lại một phần khá lớn ở mặt nhẵn của nó, như kim loại. Nghiền nó ra thì ánh bóng mất đi.

::: figure fig:mse-gaps {fig=m2-08-row-of-gaps width=1}
Mười vùng cấm vẽ thành cột, và ánh sáng nhìn thấy là một dải màu. Cột nào kết thúc dưới dải thì chặn mọi màu. Cột nào kết thúc trên dải thì không chặn màu nào. Các ô vuông mang màu tính được. Vùng cấm lấy từ [@strehlow1973; @wikipediazincsulfide2026].
:::

| Chất rắn | Vùng cấm, eV | Bờ, nm | Người ta thấy gì |
| ------------------ | ------------ | ------------ | ------------------ |
| Ge | 0,665 | 1865 | xám, bóng |
| Si | 1,12 | 1107 | xám, bóng |
| CdSe | 1,72 | 721 | ở rìa của màu đỏ |
| GaP | 2,22 | 559 | cam |
| ZnTe | 2,25 | 551 | đỏ |
| CdS | 2,42 | 512 | vàng |
| ZnSe | 2,67 | 464 | vàng |
| GaN | 3,39 | 366 | không màu |
| ZnS, sphalerite | 3,54 | 350 | trắng |
| C, kim cương | 5,47 | 227 | không màu |
| NaCl | 8,97 | 138 | không màu |

Các vùng cấm và phần lớn các màu đứng cạnh nhau trong một bảng cũ có hơn một nghìn mục [@strehlow1973]. Hãy đọc hàng này từ dưới lên. Một vùng cấm nhỏ dần thì lấy tím trước, rồi xanh lam, rồi xanh lục. Phần còn lại đi từ trắng qua vàng, cam và đỏ rồi đến đen.

Bây giờ hãy tìm màu *không* có mặt ở đó. Không vùng cấm nào làm một chất rắn thành xanh lam. Muốn có xanh lam thì chất rắn phải để sóng ngắn đi qua và chặn sóng dài. Nhưng một photon đã đủ sức nâng electron thì không thể trở nên quá sức. Vì vậy khi bạn thấy một tinh thể xanh lam hay tím, có thứ khác đang làm việc. Mục sau nói đó là thứ gì.

Quy tắc này có ranh giới thô. Theo bờ của nó, zinc telluride (kẽm telua) phải có màu cam, mà bảng ghi là đỏ. Trong một mẩu dày, ánh sáng đi một quãng dài, và khi ấy cả phần chân yếu của bậc thềm cũng lấy phần của mình. Vậy hãy tin quy tắc đến người hàng xóm kế bên trong hàng, chứ đừng tin đến từng sắc độ.

::: informal (Khi hai đầu không nằm ngay trên nhau)
Trong silicon, đỉnh của vùng hoá trị và đáy của vùng dẫn thuộc về hai làn sóng *khác nhau* (@sec:rtb-reading). Ánh sáng khó mà đổi được làn sóng của một electron, nên photon cần có một cái rung của tinh thể giúp sức đúng lúc ấy. Chuyện này hiếm. Vì vậy sự hấp thụ bắt đầu nhè nhẹ, và phải đến một năng lượng lớn hơn nhiều nó mới mạnh. Gallium phosphide cũng thuộc loại này [@wikipediagalliumphosphide2026]. Đó là một lí do khiến các tinh thể trong suốt của nó trông dịu đến thế bên cạnh màu vàng mạnh của cadmium sulfide.
:::

## Trộn hai tinh thể {#sec:mse-mixed}

Nếu bạn cần một màu cam mà không chất rắn nào có đúng vùng cấm ấy thì sao? Bạn có thể đặt hai loại nguyên tử lên cùng một loại chỗ. Cadmium sulfide và cadmium selenide (cađimi selenua) có cùng một mạng lưới. Một tinh thể có thể giữ lưu huỳnh ở vài chỗ và selenium (selen) ở những chỗ kia, theo tỉ lệ nào cũng được. Hoạ sĩ dùng những tinh thể như thế: càng nhiều selenium thì màu đi từ vàng qua cam đến đỏ [@wikipediacadmiumpigments2026].

::: figure fig:mse-mixed {fig=m2-08-yellow-orange-red width=1}
Tinh thể hỗn hợp có lưu huỳnh (nhạt) và selenium (đậm) ở cùng một loại chỗ. Vùng cấm được lấy trên một đường thẳng giữa hai đầu, và đó là một mô hình. Các màu được tính từ các bờ.
:::

Đây là điều bất ngờ. Một tinh thể hỗn hợp có *một* bờ, ở đâu đó giữa chừng. Nó không có bờ của sulfide và bờ của selenide đứng cạnh nhau. Vùng thuộc về cả tinh thể, mỗi làn sóng chạy qua nhiều chỗ và cảm thấy trung bình của chúng. Nếu bạn lắc hai thứ *bột* vào nhau thì mỗi hạt giữ các vùng của riêng nó, và bạn có hai bờ.

Lời cảnh báo lúc nãy vẫn đúng ở đây: những màu này là để nhìn. Các hợp chất ấy độc, nhất là khi thành bụi, và màu vẽ có cadmium không dành cho trẻ em [@wikipediacadmiumpigments2026].

## Liên kết ngắn, vùng cấm rộng {#sec:mse-short-bonds}

Vì sao vùng cấm của kim cương rộng đến thế, còn của germanium thì hẹp? Chúng có cùng mạng lưới, cùng số electron và cùng loại liên kết. Chúng khác nhau ở độ dài. Bạn tính nó từ ô mạng bằng một dòng, vì trong mạng lưới này, liên kết dài bằng một phần tư đường chéo xuyên lòng khối lập phương, tức $0{,}433\,a$.

::: figure fig:mse-net-gap {fig=m2-08-gap-and-net width=1}
Vùng cấm theo độ dài liên kết, với mười một chất rắn có mạng lưới của kim cương. Đậm: một nguyên tố. Xanh lam: một nguyên tố nhóm 13 với một nguyên tố nhóm 15. Cam: một nguyên tố nhóm 12 với một nguyên tố nhóm 16. Vùng cấm lấy từ [@strehlow1973; @wikipediazincsulfide2026], ô mạng lấy từ [@wikipedialatticeconstant2026].
:::

Hãy đi theo các chấm đậm trong @fig:mse-net-gap. Carbon (cacbon) có 154 pm và 5,47 eV, silicon 235 pm và 1,12 eV, germanium 245 pm và 0,665 eV, còn thiếc xám 281 pm và gần như không có gì. Khi các nguyên tử ở gần nhau hơn thì mối nối giữa chúng mạnh hơn. Các orbital giữ những nguyên tử lại với nhau hạ xuống, các orbital đẩy chúng ra xa nâng lên, và quãng ở giữa rộng ra.

Bây giờ hãy đi thẳng lên trên. Silicon, gallium phosphide và sphalerite có liên kết dài gần như nhau, 235 hoặc 236 pm. Vùng cấm của chúng là 1,12; 2,22 và 3,54 eV. Ở đây độ dài không thể là lí do. Trong silicon, hai nguyên tử như nhau. Trong gallium phosphide, phosphorus (photpho) giữ electron của nó chặt hơn gallium, và trong sphalerite chỗ khác nhau còn lớn hơn nữa. Khi ấy vùng đầy nằm phần lớn trên một loại nguyên tử, vùng trống phần lớn trên loại kia, và muốn nâng một electron thì bạn phải lấy nó từ nguyên tử giữ chặt đưa sang nguyên tử giữ lỏng. Bạn đã gặp chuỗi này ở @exr:rtb-two-kinds.

Vậy có hai cái núm chỉnh vùng cấm: liên kết ngắn đến đâu, và hai loại nguyên tử khác nhau đến đâu.

Hai trong các chấm xanh lam là hợp chất của arsenic (asen), và người ta biết chúng gây ung thư [@ntparsenic2021]. Với bạn, chúng là những chấm trên một đồ thị.

::: check chk:mse-colour-of-gap
::: figure fig:mse-check-colour {fig=m2-08-check-colour-of-a-gap width=1}
Phần ánh sáng mà một chất rắn có vùng cấm 2,0 eV cho đi qua.
:::

1. Bờ của chất rắn trong @fig:mse-check-colour nằm ở đâu, và bạn dự đoán màu gì?
2. Một người bạn có một tinh thể xanh lam đậm và nói: "Nó có vùng cấm 2,7 eV, vì đó là năng lượng của ánh sáng xanh lam." Sai ở đâu?
3. Indium arsenide (inđi asenua) có cùng mạng lưới với gallium phosphide, với liên kết dài hơn. Vùng cấm của nó lớn hơn hay nhỏ hơn? Trông nó thế nào?
4. Một tinh thể hỗn hợp của germanium và silicon thì xám, dù tỉ lệ là bao nhiêu. Vì sao bạn nói được điều này mà không cần đo?
:::
