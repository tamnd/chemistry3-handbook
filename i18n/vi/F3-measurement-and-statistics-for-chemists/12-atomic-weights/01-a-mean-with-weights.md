---
title: Một trung bình có trọng số
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/01-a-mean-with-weights.md
source_hash: 14eea360
translator: agent:vi-2026-12
reviewed_by: ""
---

Bảng tuần hoàn ghi 35,45 cho chlorine. Có bao nhiêu nguyên tử chlorine nặng 35,45 u? Không có nguyên tử nào. Nếu cân từng nguyên tử một, như quyển P1 làm trong Chương 4, bạn sẽ tìm thấy hai loại. Một loại có khối lượng 34,97 u, loại kia 36,97 u [@nistisotopes2015]. Cả hai có 17 proton, nên cả hai là chlorine. Chúng khác nhau hai neutron, và ta gọi chúng là các đồng vị.

Vậy 35,45 là một trung bình. Nhưng điểm giữa của hai khối lượng ấy là 35,97, lệch mất nửa đơn vị. Còn thiếu gì? @fig:awt-chlorine-again cho thấy điều đó.

::: figure fig:awt-chlorine-again {fig=f3-12-chlorine-again width=1}
Hai loại nguyên tử chlorine. Các thanh cho biết trong 100 nguyên tử có bao nhiêu nguyên tử mỗi loại. Đường đứt không biết các con số này, còn đường liền thì biết. Dữ liệu: [@nistisotopes2015].
:::

Hai loại ấy không phổ biến như nhau. Trong 100 nguyên tử chlorine có 76 nguyên tử nhẹ và 24 nguyên tử nặng. Hãy cho mỗi nguyên tử một lá phiếu, và loại nhẹ có 76 phiếu trên 100. Nó kéo trung bình về phía mình.

::: definition def:awt-isotopic-abundance (Độ phổ biến đồng vị và nguyên tử khối) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy lấy các nguyên tử của một nguyên tố trong một mẫu. **Độ phổ biến đồng vị** của một đồng vị là phần $x$ của nó trong số nguyên tử này: số nguyên tử của đồng vị ấy chia cho số tất cả các nguyên tử của nguyên tố. Phần của mọi đồng vị cộng lại bằng 1.

*Nguyên tử khối* $A_\mathrm{r}$ của nguyên tố trong mẫu là khối lượng trung bình $\bar{m}$ của các nguyên tử, chia cho đơn vị u, tức là một phần mười hai khối lượng của một nguyên tử carbon-12. Với hai đồng vị có khối lượng $m_1$ và $m_2$, đó là
$$ A_\mathrm{r} = \frac{\bar{m}}{\qty{1}{u}}, \qquad \bar{m} = x_1 m_1 + x_2 m_2. $$ {#eq:awt-weight}
Có thêm đồng vị thì có thêm số hạng.
:::

Với chlorine ta được $0{,}7576\times 34{,}969 + 0{,}2424\times 36{,}966 = 35{,}45$, đúng con số trong bảng. Nguyên tử khối không có đơn vị, vì ta đã chia cho u. Trong tiếng Anh nó còn mang tên "atomic weight", tức "trọng lượng nguyên tử", dù nó không phải là trọng lượng. Cái tên ấy có từ trước khi người ta phân biệt kĩ khối lượng với trọng lượng, và ai cũng giữ nó.

Trong định nghĩa có một chỗ dễ đọc lướt qua: *trong mẫu*. Khối lượng của hai đồng vị thì chai nào trên Trái Đất cũng như nhau. Còn với phần của chúng thì chưa ai hứa điều đó.

## Bập bênh của các nguyên tử {#sec:awt-seesaw}

Trung bình là điểm thăng bằng (@sec:sca-balance-point), và trung bình này cũng vậy. Đồng có hai đồng vị, 62,93 và 64,93 u. Hãy lấy 100 nguyên tử từ một sợi dây đồng. Khoảng 69 nguyên tử là nhẹ và 31 là nặng [@nistisotopes2015]. Hãy chất chúng lên một cây thước nhẹ, mỗi chồng ở đúng khối lượng của nó, như trong @fig:awt-seesaw-of-isotopes.

::: figure fig:awt-seesaw-of-isotopes {fig=f3-12-seesaw-of-isotopes width=1 interactive=seesaw-of-isotopes}
Một trăm nguyên tử đồng trên một cây thước. Mỗi ô vuông là một nguyên tử. Cây thước thăng bằng tại nguyên tử khối. Khối lượng và phần của các đồng vị: [@nistisotopes2015].
:::

Cây thước thăng bằng ở 63,55. Cánh tay đòn tới đám nguyên tử nhẹ đông đúc thì ngắn, 0,62 u, còn cánh tay đòn tới số ít nguyên tử nặng thì dài, 1,38 u. Số nguyên tử nhân với cánh tay đòn cho cùng một số ở hai bên: $69\times 0{,}62 = 43$ và $31\times 1{,}38 = 43$. Nếu bạn đổi một nguyên tử nhẹ lấy một nguyên tử nặng, điểm thăng bằng dời đi một phần trăm quãng đường giữa hai khối lượng. Đó là 0,02 u.

Từ đây bạn thấy vì sao một bảng số có thể sai với mẫu của bạn. Không ai đổi được các khối lượng. Nhưng bất cứ điều gì ưu ái một đồng vị, dù chỉ chút ít, cũng chuyển nguyên tử từ chồng này sang chồng kia, và điểm thăng bằng đi theo.

## Từ trung bình trở về phần của đồng vị {#sec:awt-back-to-the-share}

Bạn cũng có thể hỏi ngược lại. Nếu biết điểm thăng bằng, thì mỗi bên có bao nhiêu nguyên tử?

::: derivation der:awt-two-isotopes (Phần của đồng vị từ nguyên tử khối) {lean="none: một phương trình bậc nhất, đã giải trong bài"}
Gọi $x_2$ là phần của đồng vị nặng. Đồng vị nhẹ giữ phần còn lại, $x_1 = 1 - x_2$. Vậy khối lượng trung bình trong @eq:awt-weight là
$$ \bar{m} = (1-x_2)\,m_1 + x_2 m_2 = m_1 + x_2\,(m_2 - m_1). $$
Nói bằng lời: hãy xuất phát ở khối lượng nhẹ và đi một phần $x_2$ của quãng đường tới khối lượng nặng. Bây giờ giải ra phần ấy:
$$ x_2 = \frac{\bar{m} - m_1}{m_2 - m_1}. $$ {#eq:awt-share}
Con số này chắc đến đâu? Khối lượng của các đồng vị đã được biết đến tám chữ số và hơn nữa, nên trong thực tế mọi điều chưa chắc nằm ở nguyên tử khối. Nếu $\bar{m}$ lệch đi một lượng nhỏ, thì $x_2$ lệch đi lượng ấy chia cho $m_2 - m_1$. Với $u$ là độ không đảm bảo đo chuẩn chứ không phải đơn vị khối lượng, ta có
$$ u(x_2) = \frac{u(\bar{m})}{m_2 - m_1}. $$ {#eq:awt-share-uncertainty}
:::

::: example ex:awt-silver (Những lá phiếu trong chiếc thìa bạc)
Bạc có hai đồng vị, 106,90509 và 108,90476 u, và nguyên tử khối của bạc là 107,8682 với độ không đảm bảo 0,0002 [@nistisotopes2015]. Đồng vị nào phổ biến hơn, và bạn chắc đến đâu?

*Nhìn trước đã.* Chính giữa hai khối lượng là 107,905. Nguyên tử khối nằm thấp hơn một chút, vậy loại nhẹ chiếm đa số một chút.

*Giải.* Với @eq:awt-share và @eq:awt-share-uncertainty
$$ x_2 = \frac{\qty{107.8682}{} - \qty{106.90509}{}}{\qty{108.90476}{} - \qty{106.90509}{}} = \qty{0.4816}{}, \qquad u(x_2) = \frac{\qty{0.0002}{}}{\qty{2.000}{}} = \qty{0.0001}{}. $$

*Nhìn lại.* Trong 10 000 nguyên tử bạc có 4816 nguyên tử nặng, hơn kém một nguyên tử. Bảng cũng ghi 0,4816.
:::

@fig:awt-share-on-a-ruler cho thấy công thức làm gì: nó đo một quãng đường rồi chia cho cả quãng đường.

::: figure fig:awt-share-on-a-ruler {fig=f3-12-share-on-a-ruler width=1}
Phần của bạc nặng là một phần của quãng đường. Nếu mọi nguyên tử đều nhẹ, nguyên tử khối sẽ đứng ở đầu bên trái. Nếu tất cả đều nặng, nó sẽ đứng ở đầu bên phải.
:::

Trong một nguyên tử khối có bảy chữ số là một phép đếm mà bạn không thể tự tay làm.

## Một trong 6400 {#sec:awt-one-in-6400}

Bây giờ đến hydrogen trong hai cốc nước. Hydrogen có hai đồng vị bền. Đồng vị phổ biến là ¹H, một proton, nặng 1,007825 u. Đồng vị kia là ²H, một proton và một neutron, nặng 2,014102 u [@possolo2015, example E33]. Nó có tên riêng là [deuterium]{.idx}, và chúng ta cũng gọi nó là hydrogen nặng.

Ở đây phiếu không chia 69 và 31. Mọi phòng thí nghiệm so nước của mình với cùng một loại nước chuẩn, đại diện cho nước trung bình của các đại dương. Trong nước ấy cứ một triệu nguyên tử ¹H thì có 155,76 nguyên tử ²H. Tức là khoảng 6400 nguyên tử mới có một nguyên tử nặng, và @fig:awt-one-in-6400 cho thấy nó lẻ loi thế nào.

::: figure fig:awt-one-in-6400 {fig=f3-12-one-in-6400 width=1}
Hydrogen của nước chuẩn. Mỗi ô vuông nhỏ là một nguyên tử, và có 6400 ô.
:::

Hãy đặt chúng lên bập bênh. Nếu cánh tay đòn tới nguyên tử nặng dài 1 m, thì cánh tay đòn tới các nguyên tử nhẹ dài 0,16 mm. Điểm thăng bằng gần như nằm ngay trên khối lượng nhẹ:
$$ A_\mathrm{r} = \qty{1.0078250}{} + \qty{0.00015574}{}\times \qty{1.0062768}{} = \qty{1.0079817}{}. $$
Vậy các nguyên tử nhẹ làm ra các chữ số 1,0078, và số ít nguyên tử nặng quyết định những gì đứng sau. Nếu số nguyên tử nặng thay đổi vài phần triệu, thì các chữ số cuối thay đổi, và chỉ các chữ số ấy.

Khác biệt giữa hai cốc nước chỉ có vậy. Trong một triệu nguyên tử hydrogen của nước cam có 158,3 nguyên tử nặng, của nước máy có 153,1, mỗi số có độ không đảm bảo 0,3. @fig:awt-three-views-two-hydrogens đặt cốc nước, các nguyên tử và con số cạnh nhau.

::: figure fig:awt-three-views-two-hydrogens {fig=f3-12-three-views-two-hydrogens width=1}
Hai cốc nước, nhìn theo ba cách. (b) Mỗi ô vuông ứng với một triệu nguyên tử hydrogen, và chỉ vẽ các nguyên tử nặng, ở những chỗ chọn bằng cách rút thăm. (c) Các vạch ngắn ở trên và ở dưới mỗi chấm cách chấm một độ không đảm bảo đo chuẩn. Tính từ các phép đo trong [@possolo2015, example E33].
:::

Hãy nhìn hai ô vuông ở giữa. Bạn có nói được ô nào nhiều chấm hơn không? Khó lắm. Vậy mà đã có người phân biệt được 158 với 153 trong một triệu, và chắc đến một phần ba nguyên tử. Không ai đếm giỏi đến thế. Mục tiếp theo cho bạn xem mẹo của họ, và mẹo ấy bắt đầu bằng việc không đếm gì cả.

::: check chk:a-mean-with-weights
1. Gallium có hai đồng vị nặng 68,93 và 70,92 u, và nguyên tử khối là 69,72. Trong 100 nguyên tử gallium có khoảng bao nhiêu nguyên tử nặng?
2. Có thể có một miếng bạc với nguyên tử khối 109,2 không?
3. Fluorine có một đồng vị bền. Nguyên tử khối của nó là trung bình của những gì?
4. Một người bạn nói: "Đồng là 63,546, vậy một nguyên tử đồng có 34,546 neutron." Bạn sẽ trả lời thế nào?
:::
