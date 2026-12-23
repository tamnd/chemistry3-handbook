---
title: Người bạn lặng lẽ
source: content/S13-atoms-and-the-periodic-table/03-the-number-that-names/02-the-silent-partner.md
source_hash: 19b37b53
translator: agent:vi-2026-12
reviewed_by: ""
---

Hạt nhân helium có hai proton, còn hạt nhân hydrogen có một. Vậy một nguyên tử helium đáng lẽ phải nặng gấp hai lần một nguyên tử hydrogen. Cái cân nói không phải. Nó nặng gấp bốn lần.

@fig:zed-mass-does-not-fit cho thấy điều này với bốn nguyên tố. Carbon có điện tích dương của sáu proton và khối lượng của mười hai proton. Với vàng, hai con số ấy là 79 và 197, và chỗ chênh lệch còn lớn hơn nữa. Trong hạt nhân có một thứ gì đó nặng mà không có điện tích.

::: figure fig:zed-mass-does-not-fit {fig=s13-03-mass-does-not-fit width=1}
Điện tích và khối lượng của bốn hạt nhân, cả hai đều đếm bằng proton. Chỉ với hydrogen thì hai thanh mới bằng nhau.
:::

## Một phỏng đoán tính ra đúng {#sec:zed-a-guess}

Bạn sẽ đoán thế nào? Vào những năm 1920, người ta chỉ biết hai viên gạch xây nên vật chất, là proton và electron [@chadwick1935]. Vì vậy nhiều người nghĩ như sau. Helium có bốn proton trong hạt nhân, và bên cạnh chúng có hai electron, cũng ở trong chỗ bé tí ấy. Điện tích là $4 - 2 = 2$. Khối lượng là của bốn proton, vì electron hầu như chẳng nặng gì. Mọi thứ đều khớp, như @fig:zed-guess-electrons cho thấy.

::: figure fig:zed-guess-electrons {fig=s13-03-guess-electrons-inside width=1}
Hai hình ảnh về cùng một hạt nhân helium. Cả hai đều có điện tích đúng và khối lượng đúng. Vậy phép tính không cho biết hình nào đúng.
:::

Một phép tính ra kết quả đúng cho thấy phỏng đoán ấy là có thể. Nó không cho thấy phỏng đoán ấy là thật. Muốn thế, phải có người tìm ra một sự việc mới.

## Hạt không để lại vết {#sec:zed-chadwick}

Một hạt mang điện để lại vết, vì nó kéo và đẩy các electron của những nguyên tử mà nó bay qua. Một hạt không có điện tích thì đi qua lặng lẽ. Làm sao tìm ra một thứ như thế?

James Chadwick làm việc ở Cambridge, nước Anh, và năm 1932 ông có trên bàn mình một thứ bức xạ lạ. Nó phát ra từ kim loại beryllium (beri) khi các hạt alpha đập vào đó. Nó không có điện tích, và nó đi xuyên qua 10 cm chì [@chadwick1935]. @fig:zed-chadwick-knock cho thấy ông đã làm gì. Ông cho nó chiếu vào những chất khác, chẳng hạn vào hydrogen và vào nitơ. Ở đó nó hích cả những nguyên tử văng về phía trước, và chúng thì có để lại vết. Ông đo xem chúng bay nhanh đến đâu.

::: figure fig:zed-chadwick-knock {fig=s13-03-chadwick-knock width=1}
Thí nghiệm năm 1932, vẽ đơn giản lại. Không bao giờ thấy neutron. Điều thấy được là vật mà nó đập vào.
:::

Ánh sáng không hích được một nguyên tử mạnh như thế. Một viên bi nặng bằng một proton thì được. "Các khó khăn biến mất", ông viết, nếu bức xạ ấy gồm "những hạt có khối lượng 1 và điện tích 0, tức là neutron" [@chadwick1932]. Nguyên tử văng đi là nhân chứng, còn neutron là điều chúng ta suy ra.

::: definition def:zed-neutron (Neutron) {lean="none: tên gọi của một vật, không có gì cần chứng minh"}
**Neutron** là một hạt trong hạt nhân, không có điện tích. Nó nặng hơn proton một chút xíu. Số neutron trong một hạt nhân là $N$.
:::

@fig:zed-three-particles so sánh ba loại hạt. Đơn vị u được chọn sao cho một proton và một neutron có khối lượng xấp xỉ 1. Chương 4 giải thích đơn vị này. Phải hơn 1800 electron mới cân bằng được với một proton.

::: figure fig:zed-three-particles {fig=s13-03-three-particles-card width=1}
Ba loại hạt của nguyên tử [@codata2022]. Ở đây các viên bi to gần bằng nhau, nhưng đó chỉ là để vẽ.
:::

Các neutron làm gì? Các proton trong hạt nhân đẩy nhau ra. Mọi hạt trong hạt nhân cũng giữ lấy nhau, bằng một lực chỉ với tới những hạt ngay bên cạnh. Neutron góp phần giữ mà không đẩy. Hạt nhân có nhiều proton thì cần nhiều neutron cho việc này hơn hạt nhân nhỏ.

## Hai phép đếm và một định luật {#sec:zed-two-counts}

::: informal (Trong sách này chúng tôi nói)
*[Số khối]{.idx}* $A$ là số proton và neutron đếm chung lại. Đó là một số đếm, nên nó là số nguyên và không có đơn vị. Nó không phải là khối lượng, nhưng gần bằng khối lượng tính theo u. Tập P1 dùng cùng từ ấy và cùng kí hiệu ấy.
:::

::: law law:zed-count (Đếm một nguyên tử) {lean="none: hai phép tính suy ra từ chính nghĩa của các từ"}
Với mọi nguyên tử và mọi ion:
$$ A = Z + N $$
$$ \text{điện tích} = \text{số proton} - \text{số electron}. $$
:::

Dòng thứ nhất nói về hạt nhân. Dòng thứ hai không nhắc gì đến neutron, vì chúng không có điện tích. Hãy dùng từng dòng một.

::: example ex:zed-three-cards (Ba tấm thẻ)
Các nguyên tử ở đầu chương là gì?

*Giải.* Thẻ A có $Z = 6$, nên nó là carbon. $A = 6 + 6 = 12$, và điện tích là $6 - 6 = 0$.

Thẻ B có $Z = 6$, nên nó cũng là carbon. $A = 6 + 8 = 14$, và điện tích là $6 - 6 = 0$.

Thẻ C có $Z = 7$, nên nó là nitơ. $A = 7 + 7 = 14$, và điện tích là $7 - 6 = +1$.

*Nhìn lại.* Thẻ B và thẻ C có cùng số khối, 14, mà lại là hai nguyên tố khác nhau. Thẻ C không phải là một nguyên tử nguyên vẹn. Nó là một nguyên tử nitơ đã mất một electron. Điều này xảy ra trong không khí khi có tia lửa điện đi qua.
:::

Vậy A lấy từ bút chì và C lấy từ cái bình. Khi còn trong bình, C có bảy electron. Nó mất một electron lúc được lấy ra để viết thẻ. Thẻ B lấy từ mẩu gỗ cũ. Trong các nguyên tử carbon của gỗ có một số rất ít, một phần bé tí, giống như nguyên tử này.

::: example ex:zed-gold (Các neutron của vàng)
Toàn bộ vàng trong thiên nhiên gồm những nguyên tử có $Z = 79$ và $A = 197$ [@iaealivechart2026]. Một nguyên tử như thế có bao nhiêu neutron, và bao nhiêu electron?

*Giải.* Từ $A = Z + N$ bạn được
$$ N = A - Z = 197 - 79 = 118. $$
Nguyên tử trung hoà, nên nó có số electron bằng số proton. Đó là 79.

*Nhìn lại.* Vàng có số neutron nhiều hơn số proton là 39, như @fig:zed-neutrons-of-gold cho thấy. Trong carbon ở thẻ A, hai con số ấy bằng nhau.
:::

::: figure fig:zed-neutrons-of-gold {fig=s13-03-neutrons-of-gold width=1}
Hạt nhân của một nguyên tử vàng, xếp thành hàng. Trong hạt nhân thật, các hạt nằm lẫn vào nhau.
:::

## Ba con số quanh một kí hiệu {#sec:zed-read-a-symbol}

**Kí hiệu nguyên tử** có thể mang theo tất cả những điều này. @fig:zed-read-a-symbol tháo rời một kí hiệu ra. Số khối đứng ở phía trên bên trái. Số proton đứng ngay dưới nó. Điện tích đứng ở phía trên bên phải, và nếu là số không thì không ai viết ra.

::: figure fig:zed-read-a-symbol {fig=s13-03-read-a-symbol width=1}
Một kí hiệu với mọi con số của nó. Ở đó không có chỗ cho N. Bạn tìm ra nó bằng 35 − 17.
:::

Con số ở dưới có thể bỏ đi, vì các chữ cái đã nói thay nó rồi. Cl, tức chlorine (clo), lúc nào cũng có $Z = 17$. Trong bài viết, bạn viết "chlorine-35", và đọc y như viết.

::: check chk:the-silent-partner
1. Một nguyên tử có $Z = 15$ và $A = 31$. Nó có bao nhiêu neutron?
2. Chadwick chưa bao giờ nhìn thấy neutron. Ông đã đo cái gì?
3. Phần nào của $\ce{^{27}_{13}Al}$ có thể bỏ đi mà không mất gì? Vì sao?
:::
