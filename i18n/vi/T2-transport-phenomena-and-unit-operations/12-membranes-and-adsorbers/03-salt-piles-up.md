---
title: Muối dồn lại
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/03-salt-piles-up.md
source_hash: 1a950b56
translator: agent:vi-2026-12
reviewed_by: ""
---

Màng giữ muối lại. Vậy muối đi đâu?

## Muối ở sát mặt màng {#sec:mbr-salt-at-the-wall}

Nước chở muối đến mặt màng, hết lít này đến lít khác, rồi nước đi qua. Muối ở lại. Nó không thể ở lại mãi, nếu không sẽ mọc thành một lớp vỏ. Nó phải trở về với dòng nước, và khi phải ngược dòng thì chỉ còn một ngả: đi theo đồng xu. Muốn thế phải có dốc. Vậy ở sát mặt màng phải có nhiều muối hơn ở giữa dòng.

::: figure fig:mbr-salt-at-the-wall {fig=t2-12-salt-at-the-wall width=1}
Muối trước mặt một cái màng, với ba mức dòng nước, tính với một màng đứng yên dày 62 µm. Nước đi qua càng nhiều, muối ở mặt màng leo càng cao.
:::

::: definition def:mbr-polarization (Phân cực nồng độ)
**Phân cực nồng độ** là việc nồng độ của chất bị giữ lại, ở sát mặt màng, tăng cao hơn trong dòng. Người ta đo nó bằng tỉ số của hai nồng độ.
:::

Bạn đã biết nơi chuyện này xảy ra. Đó là màng đứng yên ở @def:mfx-still-film, một lớp nước, đừng lẫn với cái màng bằng chất dẻo. Ở Chương 4, lớp nước ấy làm chậm những gì đi *đến* thành. Ở đây, nó làm chậm những gì phải *rời* thành.

::: theorem thm:mbr-polarization (Chỗ dồn ở mặt màng) {lean="none: dựa trên hình ảnh một màng đứng yên"}
Nước chảy qua một màng đứng yên đến mặt màng lọc muối với mật độ dòng $J$, tính bằng thể tích trên diện tích và thời gian. Màng đứng yên có hệ số $k = D/\delta$. Ở trạng thái dừng,
$$ \frac{c_\mathrm w - c_\mathrm p}{c_\mathrm b - c_\mathrm p} = \mathrm e^{J/k} . $$ {#eq:mbr-pile}
Ở đây $c_\mathrm b$ là nồng độ muối trong dòng, $c_\mathrm w$ ở sát mặt màng và $c_\mathrm p$ trong nước ngọt.
:::

::: derivation der:mbr-pile
Hãy nhìn một lát mỏng của màng đứng yên, và cho $x$ chạy về phía mặt màng. Có hai thứ chở muối. Dòng nước đưa $Jc$ về phía mặt màng, còn cuộc đi theo đồng xu đưa $D\,\mathrm dc/\mathrm dx$ trở lại. Hiệu của hai phần là lượng đi qua màng, $Jc_\mathrm p$:
$$ Jc - D\frac{\mathrm dc}{\mathrm dx} = Jc_\mathrm p . $$
Vậy $c - c_\mathrm p$ có độ dốc bằng $J/D$ nhân với chính nó. Đại lượng nào có tính chất này thì tăng theo luỹ thừa của e. Từ dòng đến mặt màng, quãng đường là $\delta$, nên nó tăng $\mathrm e^{J\delta/D}$ lần, mà $\delta/D$ chính là $1/k$.
:::

Với một cái màng tốt, $c_\mathrm p$ gần bằng 0. Khi ấy tỉ số chỉ còn là $\mathrm e^{J/k}$. Trong đó có hai tốc độ: nước đến nhanh bao nhiêu, và muối trở về được nhanh bao nhiêu.

::: example ex:mbr-pile (Chỗ dồn cao đến đâu?)
Một dòng nước chảy dọc theo màng, và màng đứng yên của nó có $k$ = 2,4 × 10⁻⁵ m/s. Đó là số tròn của chúng tôi cho một dòng chảy tốt. Với 15, 30 và 60 L/(m² h), ở sát mặt màng có nhiều muối hơn bao nhiêu lần?

*Đưa về một đơn vị.* Mật độ dòng 1 L/(m² h) là một milimét nước mỗi giờ. Còn $k$ là 2,4 × 10⁻⁵ × 3600 = 0,086 m mỗi giờ, tức 86 L/(m² h).

*Các hệ số.* $\mathrm e^{15/86}$ = 1,19; $\mathrm e^{30/86}$ = 1,42 và $\mathrm e^{60/86}$ = 2,0.

*Nó nói gì?* Ở 60 L/(m² h), mặt màng gặp lượng muối gấp đôi của biển, nên nó gặp 52 bar thay vì 26 bar.
:::

## Ép thêm, được ít hơn {#sec:mbr-gain-less}

Màng không biết đến biển. Nó chỉ biết lớp nước chạm vào nó. Áp suất thẩm thấu trong @eq:mbr-two-fluxes là áp suất *ở sát mặt màng*, và áp suất này tăng theo dòng nước. Ép mạnh hơn thì chỗ dồn cao hơn, và chỗ dồn cao hơn lại đẩy trở lại.

::: figure fig:mbr-push-harder-gain-less {fig=t2-12-push-harder-gain-less width=1}
Dòng nước theo áp suất, khi có và khi không có chỗ dồn muối. Tính cho cái màng ở @ex:mbr-flux và màng đứng yên ở @ex:mbr-pile. Cả hai đường bắt đầu ở 26 bar.
:::

| Áp suất, bar | 40 | 60 | 80 | 100 | 120 |
| --- | ---: | ---: | ---: | ---: | ---: |
| dòng nước khi không có chỗ dồn, L/(m² h) | 14 | 34 | 54 | 74 | 94 |
| dòng nước khi có chỗ dồn, L/(m² h) | 11 | 25 | 39 | 52 | 65 |
| muối ở sát mặt màng, g/L | 40 | 47 | 55 | 64 | 74 |

Bước từ 40 lên 60 bar cho thêm 14,6 L/(m² h). Bước từ 100 lên 120 bar cho thêm 12,6. Đường này uốn cong, và sau mỗi bước lại uốn thêm.

Chỗ dồn còn gây hại theo cách thứ hai. Lượng muối đi qua màng cũng tính theo muối ở sát mặt màng. Và cách thứ ba là tệ nhất. Trong biển không chỉ có muối ăn. Nếu một muối của calcium ở trong dòng đã gần tới giới hạn tan thì ở sát mặt màng nó vượt giới hạn ấy, và rơi ra ngay tại đó thành một lớp vỏ cứng. Thế là trên màng có một lớp cặn cứng như đá.

## Quét mặt màng {#sec:mbr-sweep}

Ép mạnh hơn không giúp gì được với chỗ dồn. Vậy cái gì giúp? Dưới $J$ chỉ có $k$. Hãy làm cho màng đứng yên mỏng đi. Chương 5 đã nói cách làm: cho nước chạy nhanh hơn dọc theo mặt màng, hoặc khuấy nó lên.

::: figure fig:mbr-sweep-the-wall {fig=t2-12-sweep-the-wall width=1}
Khe giữa hai cái màng. Bên trái là khe trống, với màng đứng yên dày. Bên phải là tấm lưới có những sợi bẻ cong dòng nước và làm cho màng đứng yên mỏng đi.
:::

Trong cuộn màng, đó là việc thứ hai của tấm lưới nằm giữa các tấm. Nó giữ cho các tấm cách nhau, và mỗi sợi lưới bẻ cong dòng nước (@fig:mbr-sweep-the-wall). Sau mỗi sợi, màng đứng yên bắt đầu lại từ đầu, mà màng mới thì mỏng. Nhưng không có gì là cho không. Tấm lưới làm tụt áp suất dọc theo cuộn. Nếu nhà máy cho nước biển chạy nhanh gấp đôi, nó phải trả bằng bơm cho những gì được lợi ở mặt màng.

Vì thế người thiết kế đi tìm *bên yếu hơn* trong hai bên. Nếu màng kín và chậm thì màng đứng yên không quan trọng, quét thêm chỉ phí công. Nếu màng thoáng và nhanh thì chính màng đứng yên quyết định.

Hãy thử với con số, ở 60 bar và với cái màng của chúng ta. Nó cho 25 L/(m² h). Một cái màng để nước qua nhiều gấp mười lần chỉ cho 63, chứ không phải 250. Còn nếu bạn lấy cái màng để nước qua nhiều gấp đôi, đồng thời làm cho màng đứng yên mỏng đi một nửa, bạn được 50, gấp đôi dòng nước cũ. Một thay đổi chỉ có lợi trọn vẹn khi thay đổi kia đi cùng. Một bài tổng quan năm 2011 xem xét vật liệu mới còn làm được gì cho năng lượng của nước biển [@elimelechphillip2011]. Chúng tôi chỉ đọc phần tóm tắt.

::: check chk:salt-piles-up
@fig:mbr-check-pile cho thấy nồng độ muối dọc theo một đường xuyên qua màng, mỗi bên có một màng đứng yên.

1. Nước biển ở bên nào, trái hay phải?
2. Nước đi về hướng nào?
3. Cái bơm đẩy nước dọc theo mặt màng bị tắt, còn áp suất vẫn giữ. Muối ở sát mặt màng thay đổi ra sao?
4. Hệ số $\mathrm e^{J/k}$ là 1,42. Một tấm lưới tốt hơn làm cho $k$ lớn gấp đôi, dòng nước vẫn thế. Bây giờ hệ số là bao nhiêu?
:::

::: figure fig:mbr-check-pile {fig=t2-12-check-pile width=1}
Cho @chk:salt-piles-up. Nồng độ muối theo vị trí, từ trái sang phải qua hai màng đứng yên và cái màng ở giữa. Các con số là bịa ra.
:::
