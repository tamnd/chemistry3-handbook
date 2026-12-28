---
title: Những vạch của một cái tấm
source: content/M3-materials-chemistry/03-how-to-look-inside/02-lines-of-a-plate.md
source_hash: db78757d
translator: agent:vi-2026-12
reviewed_by: ""
---
## Lá thư thứ nhất {#sec:lok-first-letter}

Đây là lá thư thứ nhất. Một chút của cái tấm được nghiền thành bột và nằm trong chùm tia của một ống đồng có bước sóng 154,06 pm [@nistxray2026]. (Một cái ống như thế nằm trong máy đóng kín và thuộc về những người đã được huấn luyện. Bạn chỉ cần đến tờ giấy nó in ra.)

::: figure fig:lok-lines {fig=m3-03-lines-of-alumina width=1}
Giản đồ của alumina. Chỗ của các vạch được tính từ ô mạng, còn độ cao thì đo được [@swanson1960]. Như trong tập M2, độ cao vẽ ra là căn của cường độ, để thấy được cả những vạch yếu. Bốn vạch mạnh đầu tiên có ghi góc.
:::

Bốn vạch được đánh dấu nằm ở 25,58°; 35,15°; 37,78° và 43,36°. Nếu có một tấm phiếu ghi sẵn các số này, bạn chỉ việc so, và một phút là xong. Các phòng thí nghiệm làm đúng như vậy. Họ có một kho với rất nhiều phiếu, và một chương trình lục tìm trong đó. Nhưng bốn con số ấy từ đâu ra? Biết được điều đó, bạn cũng nói được một vạch lệch đến đâu thì còn chấp nhận.

## Từ ô mạng đến góc {#sec:lok-cell-to-angle}

Bạn đã làm việc này với hình lập phương. Ở đó một cạnh là đủ (@eq:pdr-distance). Ô mạng của alumina không phải hình lập phương. Nhìn từ trên xuống, nó là hình thoi có cạnh $a$ và góc 120°, và nó đứng cao: $a = \qty{475.8}{pm}$ và $c = \qty{1299.1}{pm}$ [@swanson1960]. Trong tập M2 bạn đã gặp tinh thể này dưới tên corundum.

::: figure fig:lok-cell {fig=m3-03-cell-of-alumina width=1 interactive=cell-of-alumina}
Ô mạng của alumina, vẽ theo các vị trí đo được [@cod1000017]. Sáu lớp oxygen nằm chồng lên nhau. Giữa hai lớp có những hốc dành cho aluminium, và cứ ba hốc thì hai hốc có ion. Hãy xoay nó, các lớp sẽ tự hiện ra. Các quả cầu được vẽ nhỏ để bạn nhìn xuyên qua được.
:::

Bây giờ đến các mặt phẳng. Những mặt nằm ngang như các lớp có số 0 0 *l*. Khoảng cách của chúng là $c$ chia cho *l*, và cạnh $a$ không có tiếng nói nào ở đây. Những mặt dựng đứng có số *h k* 0, và ở đây $c$ không có tiếng nói. Mọi mặt khác đều nghiêng, và cả hai cạnh cùng tham gia:

$$\frac{1}{d^2} = \frac{4}{3}\,\frac{h^2 + hk + k^2}{a^2} + \frac{l^2}{c^2}$$ {#eq:lok-distance}

Số hạng đầu là phần đứng, số hạng sau là phần nằm. Thừa số 4/3 và số hạng *hk* có mặt vì hai cạnh gặp nhau ở góc 120° chứ không phải góc vuông. Hãy thử với một mặt mà bạn thấy được: 1 1 0 cắt hình thoi dọc theo đường chéo ngắn, và các mặt của nó cách nhau nửa cạnh. Công thức cho $1/d^2 = 4 \times 3/(3a^2)$, nên $d = a/2$. Đúng.

::: example ex:lok-first-lines (Bốn vạch từ hai cạnh)
*Cái tấm có thể là alumina không? Hãy tính xem bốn vạch mạnh đầu tiên của alumina phải nằm ở đâu, với các mặt 0 1 2, 1 0 4, 1 1 0 và 1 1 3. Rồi tính khối lượng riêng làm phép thử thứ hai.*

*Tính.* Với 0 1 2, phần đứng là $\tfrac43 \times 1/475{,}8^2 = \qty{5.890e-6}{pm^{-2}}$ và phần nằm là $4/1299{,}1^2 = \qty{2.370e-6}{pm^{-2}}$. Tổng là $8{,}260 \times 10^{-6}$, và nghịch đảo của căn cho $d = \qty{347.9}{pm}$.

Định luật Bragg nói $\sin\theta = \lambda/2d = 154{,}06/695{,}9 = 0{,}2214$, nên $\theta = 12{,}79°$, và vạch nằm ở góc gấp đôi, 25,58°.

Ba mặt kia tính y như vậy:

| Mặt phẳng | Khoảng cách (pm) | Vạch ở |
| --- | ---: | ---: |
| 0 1 2 | 347,9 | 25,58° |
| 1 0 4 | 255,1 | 35,15° |
| 1 1 0 | 237,9 | 37,78° |
| 1 1 3 | 208,5 | 43,36° |

Table: Bốn vạch mạnh đầu tiên của alumina, tính từ ô mạng của nó.

*Khối lượng riêng.* Đáy của ô mạng là $a^2 \sin 120°$, nên ô mạng có thể tích $475{,}8^2 \times 0{,}8660 \times 1299{,}1 = \qty{2.547e8}{pm^3}$. Đó là 2,547 × 10⁻²² cm³. Trong nó có sáu lần $\ce{Al2O3}$, nặng $6 \times 101{,}96/(6{,}022 \times 10^{23}) = \qty{1.0159e-21}{g}$. Thương là 3,99 g/cm³.

*Nhìn lại.* Các vạch khớp với lá thư đến 0,01°. Vậy cái tấm *có thể* là alumina. Nó có đúng là alumina không? Khối lượng riêng của một miếng thật sẽ thấp hơn nếu trong nó có lỗ, và không vạch nào nói cho bạn về các lỗ. Hãy cân cái tấm và đo thể tích của nó: nếu bạn được 3,7 trong khi tinh thể có 3,99 thì khoảng 7 phần trăm cái tấm là không khí @eq:spo-porosity.
:::

Một vạch phải nằm gần đến đâu? Các cạnh đúng đến khoảng một phần nghìn. Khoảng cách dài thêm một phần nghìn thì vạch ở 43,36° dời đi 0,05°. Rồi còn chính thứ bột: khi nó nằm hơi cao trong giá đỡ, mọi vạch cùng dời. Vậy quy tắc của chương này là: *bốn vạch, vạch nào cũng đúng trong vòng một phần mười độ, và không thiếu vạch mạnh nào.* Một vạch khớp thì chưa nói lên gì. Đâu đó trong kho luôn có một chất rắn có vạch ở 35,2°.

## Gần như cùng một dãy {#sec:lok-almost}

Chromium oxide, $\ce{Cr2O3}$, xây cùng kiểu tinh thể ấy bằng những ion lớn hơn một chút. Vậy nó có cùng dãy vạch, vạch nào ứng với vạch nấy, và mỗi vạch nằm ở góc nhỏ hơn. Vạch đầu tiên ở 24,5° chứ không ở 25,6° [@swanson1955a]. Chỉ liếc qua dáng của giản đồ, bạn sẽ gọi nó là alumina.

::: figure fig:lok-check-alumina {fig=m3-03-check-is-it-alumina width=1}
Dành cho @chk:lok-is-it-alumina. Ba giản đồ vẽ từ các vạch đo được [@swanson1960; @swanson1955a; @swanson1953]. Các nét đứt đánh dấu chỗ bốn vạch mạnh đầu tiên của alumina.
:::

::: check chk:lok-is-it-alumina
1. Trong ba giản đồ ở @fig:lok-check-alumina, giản đồ nào là của alumina?
2. Một trong hai giản đồ kia thuộc về cùng kiểu tinh thể với ion lớn hơn. Đó là giản đồ nào, và bạn nhận ra bằng cách nào?
3. Giản đồ thứ ba có một vạch gần 43,1°, chỉ cách một vạch của alumina một phần năm độ. Vì sao đó không phải là dấu hiệu của alumina?
4. Với các mặt 0 0 *l* của alumina, số *l* nào cho vạch đầu tiên, và ở góc nào? (Hãy dùng điều này: cứ sáu mặt mới có một mặt cho vạch.)
:::

## Vạch rộng, tinh thể nhỏ {#sec:lok-broad}

Một phòng thí nghiệm thứ hai gửi đến giản đồ của một thứ bột trắng khác. Các vạch nằm ở đúng những góc ấy, nhưng vạch nào cũng rộng, giống đồi hơn là giống vạch. Có ai làm ẩu chăng?

Có thể, nhưng còn một lí do hay hơn. Trong tập M2 bạn đã thấy vạch hẹp là vì nhiều mặt phẳng cùng nhịp (@sec:pdr-few-planes). Tinh thể nhỏ có ít mặt phẳng, nên vạch của nó rộng. Bề rộng của vạch ở nửa độ cao, sau khi trừ phần của chính máy đo, vào khoảng

$$\beta = \frac{\qty{0.9}{}\,\lambda}{L\cos\theta}$$ {#eq:lok-line-width}

trong đó $L$ là kích thước của các tinh thể và $\beta$ là một góc tính bằng *radian* (@law:pdr-width). Vẫn là quy tắc ở đó. Chúng tôi viết lại vì bạn sẽ cần nó ba lần.

::: figure fig:lok-narrow {fig=m3-03-narrow-and-broad width=1 interactive=narrow-and-broad}
Một vạch của alumina, ở 35,15°, với các tinh thể 10, 40 và 200 nm. Đây là mô hình tính từ @eq:lok-line-width, và diện tích dưới các đường cong bằng nhau. Hãy kéo thanh kích thước, và xem khi nào mắt không còn thấy vạch hẹp thêm nữa.
:::

::: example ex:lok-line-width (Các tinh thể to bao nhiêu?)
*Vạch ở 35,15° rộng 0,2° ở nửa độ cao, sau khi đã trừ phần của máy. Các tinh thể to bao nhiêu?*

*Tính.* Trước hết đổi độ ra radian: $\beta = 0{,}2 \times \pi/180 = 0{,}003491$. Rồi lấy một nửa của 35,15° làm $\theta$: $\cos 17{,}575° = 0{,}9533$. Vậy

$$L = \frac{\qty{0.9}{} \times \qty{154.06}{}}{\qty{0.003491}{} \times \qty{0.9533}{}} = \qty{4.17e4}{pm} = \qty{42}{nm}.$$

*Nhìn lại.* Trong phép tính này có hai cái bẫy. Góc phải tính bằng radian, nếu không bạn được 0,7 nm, một tinh thể chỉ có vài nguyên tử. Và phải dùng $\theta$, một nửa của số ghi trên trục. Còn một điều dễ ngờ cuối cùng: "nhỏ" ở đây là kích thước của một tinh thể chứ không phải của một hạt bột. Một hạt bột mà bạn nhìn thấy có thể là một đống gồm cả triệu tinh thể nhỏ.
:::

Với tinh thể 200 nm, bề rộng là 0,04°. Khi máy tự thêm vào 0,1° của nó, mọi thứ trên 100 nm trông đều như nhau. Vậy phương pháp này dùng được cho tinh thể nhỏ và mù với tinh thể lớn. Một cái tấm có hạt vài micrômét cho những vạch hẹp, và chúng chỉ nói "lớn hơn mức ấy", ngoài ra không nói gì.

## Ngọn đồi của thuỷ tinh {#sec:lok-hill}

Giả sử lá thư thứ nhất không cho thấy vạch nào, mà chỉ có một ngọn đồi thoai thoải.

::: figure fig:lok-glass-hill {fig=m3-03-glass-has-a-hill width=1}
Thạch anh và thuỷ tinh silica, cả hai đều là $\ce{SiO2}$. Các vạch của thạch anh là đo được [@swanson1954]. Với thuỷ tinh, chỉ có chỗ của đỉnh là đo được [@benmore2021]; hình dáng ngọn đồi là một mô hình.
:::

Đó cũng là một câu trả lời. Trong thuỷ tinh, mỗi nguyên tử silicon có bốn nguyên tử oxygen của mình, như trong thạch anh, nhưng hình mẫu không bao giờ lặp lại. Không có mặt phẳng nào. Cái còn lại là một khoảng cách hay gặp giữa các nhóm cạnh nhau, khoảng 411 pm, và nó cho một ngọn đồi quanh 21,6°.

Bây giờ là một lời cảnh báo. Ngọn đồi nói "không có tinh thể". Nó không nói đó là thuỷ tinh nào. Và trong một hỗn hợp, ngọn đồi rất dễ bị bỏ sót: mười phần trăm thuỷ tinh trong một cái tấm tinh thể nằm thấp và trải rộng dưới các vạch, và con mắt đi tìm vạch thì nhìn lướt qua nó. Trong chương này, hãy nhớ câu ấy theo chiều ngược lại: *một giản đồ có vạch không nói rằng cả mẫu đều là tinh thể.*

Vậy lá thư thứ nhất cho bạn biết: trong cái tấm có một tinh thể mang ô mạng của alumina, và các tinh thể ấy lớn hơn khoảng 100 nm. Nó chưa nói gì về thuỷ tinh giữa các hạt, về chừng một phần trăm của một chất khác, và về các lỗ.
