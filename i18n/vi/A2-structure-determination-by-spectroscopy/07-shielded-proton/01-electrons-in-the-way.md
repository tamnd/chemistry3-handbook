---
title: Các electron đứng chắn đường
source: content/A2-structure-determination-by-spectroscopy/07-shielded-proton/01-electrons-in-the-way.md
source_hash: d44b0ab9
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một loại hạt nhân, hai câu trả lời {#sec:shi-two-answers}

Lấy cyclohexane, $\ce{C6H12}$. Phổ proton của nó có một tín hiệu, ở 1,43 ppm. Cả mười hai hydrogen có xung quanh như nhau, nên điều đó không có gì lạ. Bây giờ lấy 1,4-dimethylbenzene (p-xylene), $\ce{C8H10}$. Nó có hai tín hiệu, ở 7,07 và ở 2,31 ppm.

Proton nào cũng là proton. Những proton trên vòng không nặng hơn những proton trong các nhóm $\ce{CH3}$, và chúng cũng không phải là nam châm tốt hơn. Chúng đứng trong cùng một nam châm, vào cùng một lúc. Vậy mà chúng trả lời ở hai tần số khác nhau. Chỗ khác nhau ấy từ đâu ra?

Không thể từ proton. Vậy nó phải đến từ từ trường mà proton cảm thấy. Có thứ gì đó đứng giữa nam châm lớn và hạt nhân, và nó đứng ở đó trong mọi phân tử: các electron.

::: figure fig:shi-look-here-first {fig=a2-07-look-here-first width=1}
Chỗ cần nhìn đầu tiên: đám đông quanh proton. Bên trái, đám đông dày. Bên phải, một láng giềng đã kéo đi một phần, và proton đứng trống trải hơn.
:::

## Một đám mây biết trả lời {#sec:shi-cloud}

Hãy đưa một nam châm lại gần một chiếc vòng đồng: trong một thoáng, có dòng điện chạy quanh vòng. Dòng điện này tạo ra từ trường của riêng nó, và từ trường ấy hướng ngược lại sự thay đổi. Trong đồng, dòng điện tắt ngay, vì kim loại có điện trở.

Các electron quanh một hạt nhân cũng làm gần như vậy khi phân tử đi vào một nam châm. Chúng có thêm một chuyển động quanh hướng của từ trường. Không có gì hãm chúng lại, nên chuyển động ấy còn mãi chừng nào phân tử còn ở trong nam châm. Điện tích chuyển động tạo ra một từ trường nhỏ, và ở chỗ hạt nhân, từ trường này hướng *ngược* với từ trường lớn.

::: figure fig:shi-cloud-against-field {fig=a2-07-cloud-against-field width=1}
Từ trường của nam châm hướng lên. Đám mây trả lời bằng một dòng điện quanh hướng ấy, và dòng điện tạo ra một từ trường nhỏ hướng xuống ở giữa. Hạt nhân ngồi ở đó và cảm thấy phần hiệu. Từ trường nhỏ được vẽ to hơn thật rất nhiều.
:::

Vậy hạt nhân không bao giờ cảm thấy toàn bộ từ trường. Nó cảm thấy phần mà đám mây chừa lại.

::: definition def:shi-nuclear-shielding (Sự chắn hạt nhân) {lean="none: tên của một tỉ số đo được"}
Các electron quanh một hạt nhân tạo ra một từ trường nhỏ ngược với từ trường $B_0$ của nam châm. Hạt nhân chỉ cảm thấy
$$ B = B_0\,(1 - \sigma) . $$ {#eq:shi-shielded-field}
Số $\sigma$ là **sự chắn hạt nhân**. Nó không có đơn vị, và nó thuộc về một chỗ trong một phân tử. Với proton, càng nhiều electron ở quanh thì $\sigma$ càng lớn.
:::

Nó lớn cỡ nào? Với proton trong nước, người ta biết rõ sự chắn này: $25{,}67 \times 10^{-6}$ [@codata2022]. Trong một nam châm 9,40 T, đám mây lấy bớt 0,00024 T, khoảng năm lần từ trường của Trái Đất. Kim la bàn sẽ nhận ra nó, vậy mà nó chỉ là 26 phần triệu của nam châm. Bây giờ bạn thấy vì sao Chương 6 cần một thiết bị phân biệt được từng phần triệu, và vì sao chương ấy viết độ chuyển dịch bằng ppm.

Trong định nghĩa còn một điều mà người ta hay bỏ sót. Dòng điện có mặt *vì* nam châm có mặt. Trong từ trường mạnh gấp đôi, đám mây trả lời mạnh gấp đôi. Vì thế $\sigma$ là một con số thuần tuý, và @sec:shi-same-number sống nhờ điều đó.

## Ít electron hơn, xa hơn về bên trái {#sec:shi-left}

Bây giờ hãy đi theo chuỗi lập luận từng bước một, và đi thật chậm, vì đây là chỗ người ta hay lộn chiều.

1. Một láng giềng kéo electron ra khỏi proton. Đám mây mỏng đi.
2. Đám mây mỏng tạo ra từ trường ngược nhỏ hơn. $\sigma$ nhỏ hơn.
3. Hạt nhân cảm thấy nhiều hơn từ trường lớn.
4. Trong từ trường mạnh hơn, proton trả lời ở tần số *cao hơn*.
5. Tần số cao hơn nghĩa là độ chuyển dịch lớn hơn, và độ chuyển dịch lớn hơn đứng ở bên trái.

Vậy một proton đã *mất* bớt electron thì đi sang *trái*. Proton có đám mây dày thì đứng ở bên phải, gần số 0. Ở đó, theo thoả thuận, là tetramethylsilane, $\ce{Si(CH3)4}$. Silicon giữ electron yếu hơn carbon, nên các nhóm $\ce{CH3}$ của nó được che kín.

::: figure fig:shi-three-views {fig=a2-07-three-views-shift width=1}
Ba cách nhìn một sự việc. Tín hiệu dời đi, đám mây mỏng đi, và trong công thức $\sigma$ nhỏ đi. Đổi một trong ba thì hai cái kia phải đổi theo.
:::

Bạn có thể viết bước cuối thành công thức. Độ chuyển dịch $\delta$ so tần số của một proton với tần số của chất chuẩn. Cả hai tần số đi theo từ trường ở chỗ hạt nhân, nên
$$ \delta = \frac{\sigma_\mathrm{ref} - \sigma}{1 - \sigma_\mathrm{ref}} \approx \sigma_\mathrm{ref} - \sigma , $$ {#eq:shi-shift-from-shielding}
vì $1 - \sigma_\mathrm{ref}$ bằng 1 với sai lệch chưa đến một phần mười nghìn. *Độ chuyển dịch là phần chắn còn thiếu.*

Hãy thử với nước. Trong nước nặng, tín hiệu của nó đứng ở 4,79 ppm [@fulmer2010]. Vậy các proton của chất chuẩn có sự chắn khoảng $25{,}7 + 4{,}8 = 30{,}5$ ppm. Một proton không có electron nào thì sẽ đứng gần 30 ppm, ra hẳn ngoài tờ phổ. Không láng giềng nào kéo đi được cả đám đông, và gần như mọi proton ở dưới 12 ppm.

Trong các bài báo, bạn sẽ gặp hai cách gọi cũ. Ở những máy đầu tiên, người ta thay đổi từ trường và giữ nguyên tần số. Proton được chắn kĩ cần từ trường mạnh hơn, nên bên phải được gọi là *phía trường cao*, bên trái là *phía trường thấp*. Máy móc đã đổi, còn cách gọi thì ở lại. Cuốn sách này nói "sang phải" và "sang trái".

## Láng giềng kéo {#sec:shi-neighbour-pulls}

Những láng giềng nào kéo? Bạn biết điều đó từ Tập P1. Độ âm điện cho biết một nguyên tử kéo electron của liên kết về phía mình mạnh đến đâu (@def:pul-electronegativity). Tập O1 gọi lực kéo dọc theo một mạch liên kết đơn là hiệu ứng cảm (@def:whe-inductive-effect). Bốn phân tử có thể kiểm tra ý này. Mỗi phân tử có một nhóm $\ce{CH3}$ và một nguyên tử halogen [@wikipediahnmr2026]:

| Phân tử | Độ âm điện của halogen | Độ chuyển dịch của $\ce{CH3}$, ppm |
| --- | --- | --- |
| $\ce{CH3I}$ | 2,66 | 2,2 |
| $\ce{CH3Br}$ | 2,96 | 2,7 |
| $\ce{CH3Cl}$ | 3,16 | 3,0 |
| $\ce{CH3F}$ | 3,98 | 4,3 |

::: figure fig:shi-halogens {fig=a2-07-halogens-in-a-row width=1 interactive=pull-of-the-neighbour}
Kéo mạnh hơn thì xa hơn về bên trái. Bốn halogen nằm trên một đường thẳng. Oxygen nằm gần đường ấy, còn carbon nằm xa nó. Trên màn hình, bạn thay đổi lực kéo, và tín hiệu đi dọc theo trục.
:::

Bốn điểm nằm trên một đường thẳng. Bạn có tin nó không? Vậy hãy hỏi nó về một thứ nó chưa thấy. Với $\ce{CH3}$ bên cạnh một nguyên tử carbon khác (độ âm điện 2,55), đường thẳng cho 2,0, còn giá trị đo được trên một mạch là 0,8. Với oxygen (3,44) nó cho 3,4, và một alcohol có 3,3. Vậy chiều thì lần nào cũng đúng, còn đường thẳng là món quà của bốn halogen. Độ âm điện chưa phải là toàn bộ câu chuyện. Electron của chính láng giềng cũng chuyển động trong từ trường của nam châm, và một nguyên tử lớn như iodine có rất nhiều electron.

Lực kéo cũng yếu dần theo khoảng cách. Trong một mạch liên kết đơn, $\ce{CH3}$ bên cạnh nguyên tử chlorine ở 3,0. Trong ethyl ethanoate, $\ce{CH2}$ cạnh nguyên tử oxygen ở 4,12, còn $\ce{CH3}$ ở xa hơn một carbon thì chỉ ở 1,26 [@fulmer2010]. *Một proton biết nhiều về láng giềng sát bên, biết chút ít về người kế tiếp, và hầu như không biết gì về những người còn lại.*

::: check chk:shi-order-of-four
@fig:shi-check-four có bốn phân tử, và trong mỗi phân tử có một $\ce{CH3}$ được tô màu.

1. Xếp bốn nhóm có màu theo thứ tự, từ bên trái tờ phổ sang bên phải.
2. Theo bạn, bước nào giữa hai nhóm liền nhau là nhỏ? Vì sao?
3. Hạt nhân nào có $\sigma$ lớn nhất?
:::

::: figure fig:shi-check-four {fig=a2-07-check-order-of-four width=1}
Bốn nhóm $\ce{CH3}$ với bốn kiểu láng giềng.
:::
