---
title: Lớp bẩn lớn dần
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/04-dirt-that-grows.md
source_hash: 5f6701cd
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngày đầu tiên, một thiết bị trao đổi nhiệt tốt đúng như phép tính nói. Ngày thứ hai, nó kém đi một chút. Chẳng ai thay đổi gì, và không bộ phận nào hỏng. Chuyện gì đã xảy ra?

## Một lớp không ai đặt mua {#sec:hxr-fouling}

Nước để lại cặn, sữa để lại chất đạm, biển để lại vỏ sò và chất nhờn. Thứ nào cũng tạo thành một lớp trên vách, và nhiệt phải đi qua lớp ấy.

::: definition def:hxr-fouling (Sự bám cặn) {lean="none: một định nghĩa"}
**Sự bám cặn** là khi một lớp không ai muốn lớn dần lên trên vách của thiết bị trao đổi nhiệt. Nhiệt trở của lớp ấy, $R_\text{f} = d_\text{f}/\lambda_\text{f}$, cộng thêm vào hàng nhiệt trở của vách sạch:
$$ \frac1{U_\text{dirty}} = \frac1{U_\text{clean}} + R_\text{f} . $$ {#eq:hxr-fouling}
Ở đây *clean* là lúc sạch, *dirty* là lúc bẩn.
:::

::: figure fig:hxr-scale-under-a-lens {fig=t2-07-scale-under-a-lens width=1}
Một vách thép 1 mm với nửa milimét cặn. Lớp cặn mỏng hơn thép, mà giữ nhiệt lại gấp ba lần rưỡi. Hình vẽ, với các nhiệt trở do tính ra.
:::

Cặn phần lớn là calcite, có một ít nước trong các lỗ xốp. Những khối calcite có 10 đến 20 % nước bên trong thì dẫn nhiệt với 2,5 đến 2,1 W/(m K) [@wikipediathermalconductivities2026]. Chúng tôi lấy 2,2. Đó là một phần bảy độ dẫn nhiệt của lớp thép bên dưới. Vậy một lớp cặn cản nhiệt bằng một lớp thép dày gấp bảy lần (@fig:hxr-scale-under-a-lens).

::: example ex:hxr-scale (Một phần mười milimét lấy đi bao nhiêu?)
Hai vách thép 1 mm cùng bị một lớp cặn như nhau. Vách thứ nhất có nước chảy nhanh ở hai bên, với 5000 W/(m² K). Vách thứ hai có nước ở một bên và không khí với 50 W/(m² K) ở bên kia. Lớp cặn 0,1 mm và 0,5 mm làm $U$ thay đổi thế nào?

*Lớp cặn.* Nhiệt trở của nó là $0{,}0001/2{,}2 = 0{,}045$ m² K/kW khi dày 0,1 mm, và 0,227 khi dày 0,5 mm.

*Nước và nước.* Hàng sạch là 0,463 m² K/kW, nên $U = 2160$ W/(m² K). Thêm 0,1 mm thì hàng ấy là 0,508, và $U = 1970$. Như thế là kém 9 %. Thêm 0,5 mm thì nó là 0,690, và $U = 1450$. Một phần ba đã mất.

*Nước và không khí.* Hàng sạch là 20,26 m² K/kW. Thêm 0,5 mm thì là 20,49, và $U$ đi từ 49,4 xuống 48,8 W/(m² K). Như thế là kém 1 %.

*Nhìn lại.* Cùng một lớp bẩn là tai hoạ cho thiết bị này, còn thiết bị kia hầu như không nhận ra. Thiết bị của bạn càng tốt thì càng khổ vì bẩn. Đó lại là quy tắc về nhiệt trở lớn nhất (@sec:hxr-money).
:::

## Sữa bám vào vách {#sec:hxr-milk-film}

Sữa mang theo lớp bẩn riêng của nó. Trên khoảng 65 °C, một số chất đạm trong sữa đổi hình dạng và bám vào thép nóng, cùng với một muối phosphate của calcium [@tarapata2025; @tetrapakheat2026]. Vách càng nóng thì càng bám nhiều. Vì thế nhà máy sữa không đun bằng hơi nước ở nhiệt độ cao. Họ đun bằng nước chỉ nóng hơn sữa vài độ. Ở đây cũng vậy, độ chênh nhỏ là tốt, và bây giờ có thêm một lí do thứ hai.

Lớp này lớn lên theo giờ chứ không theo năm. Nhà máy sữa rửa các tấm sau mỗi đợt sản xuất [@tetrapakheat2026]. Các kĩ sư biết chuyện này, và họ đặt nhiều tấm hơn con số mà phép tính cho vách sạch đòi hỏi. Trong nhà máy sữa, phần diện tích thêm thường là 70 đến 80 % [@tarapata2025].

Loại lớp thứ ba thì có sự sống. Trong nước sông và nước biển, các sinh vật nhỏ đến ở trên vách, rồi nhiều con khác đến ở trên chúng. Lớp nhờn ấy phần lớn là nước, nên độ dẫn nhiệt của nó gần 0,6 W/(m K). Một phần mười milimét chất nhờn giữ nhiệt lại nhiều bằng một phần ba milimét cặn.

## Nó lớn lên thế nào {#sec:hxr-growth}

Hình ảnh đơn giản nhất là một lớp mỗi ngày dày thêm như nhau. Khi ấy $R_\text{f}$ tăng theo đường thẳng. Còn $U$ thì không giảm theo đường thẳng. Lúc đầu nó giảm nhanh, sau đó chậm dần, vì lớp mỏng làm hại vách sạch nhiều nhất (@fig:hxr-u-falls-with-time).

::: figure fig:hxr-u-falls-with-time {fig=t2-07-u-falls-with-time width=1}
Hệ số truyền nhiệt tổng của một thiết bị có nước chảy nhanh ở hai bên, trong 90 ngày với ba lần rửa. Mỗi ngày lớp cặn thêm 0,01 m² K/kW. Tốc độ này là bịa ra, đường cong do tính ra.
:::

Không phải lớp nào cũng lớn như thế. Có lớp chờ một thời gian rồi mới bắt đầu. Có lớp lớn chậm dần rồi đứng lại, vì dòng chảy mang đi cũng nhiều bằng phần mới bám vào [@wikipediafouling2026].

::: figure fig:hxr-sweeping-away {fig=t2-07-sweeping-away width=1}
Hai cách giữ cho vách sạch. Dòng chảy nhanh kéo chất bẩn còn lỏng lẻo ra khỏi vách. Ở những góc chảy chậm, nó lắng xuống và ở lại. Hình vẽ.
:::

Đây là việc đầu tiên bạn làm được để chống bám cặn: hãy cho dòng chạy nhanh (@fig:hxr-sweeping-away). Với nước trong ống, người ta thường nhắm đến khoảng 2 m/s [@wikipediafouling2026]. Cái giá là một cái bơm mạnh hơn, và Chương 2 cho bạn biết mạnh hơn bao nhiêu. Việc thứ hai là cho dòng bẩn đi vào chỗ mà bàn chải với tới được, tức là trong những ống thẳng chứ không phải trong cái vỏ quanh ống. Việc thứ ba là giữ cho vách đừng quá nóng. Việc thứ tư là rửa.

Có một cách tiết kiệm mà thật ra không phải là cách. Nếu bạn đặt một thiết bị quá lớn thì các dòng trong đó chạy chậm, mà dòng chậm thì bám cặn nhiều hơn. Khi ấy phần diện tích thêm lại rước về đúng thứ chất bẩn mà người ta mua nó để chống.

## Hãy chọn một ngày {#sec:hxr-clean}

Rửa thì tốn tiền, vì nhà máy phải dừng và có người phải làm. Không rửa cũng tốn tiền, vì bộ đun phải bù phần mà các tấm không còn cho nữa. Vậy khi nào bạn rửa?

Hãy lấy trường hợp đơn giản. Mỗi lần rửa tốn $K$. Tiền cho nhiệt bị mất tăng thêm $c$ sau mỗi ngày kể từ lần rửa trước. Sau $t$ ngày, nhiệt bị mất đã tốn $ct^2/2$, vì tiền mỗi ngày đã đi từ 0 lên $ct$. Tính cho mỗi ngày của cả vòng, tiền trung bình là
$$ k(t) = \frac Kt + \frac{ct}2 . $$ {#eq:hxr-clean}
Bạn càng chờ thì phần thứ nhất càng giảm, còn phần thứ hai càng tăng. Tổng nhỏ nhất ở chỗ hai phần bằng nhau, và đó là $t = \sqrt{2K/c}$.

::: derivation der:hxr-clean (Ngày tốt nhất) {lean="none: một lập luận ngắn với một bình phương"}
Hãy viết tổng thành một bình phương: $\dfrac Kt+\dfrac{ct}2 = \left(\sqrt{\dfrac Kt}-\sqrt{\dfrac{ct}2}\right)^2 + \sqrt{2Kc}$. Phần cuối không phụ thuộc vào $t$. Bình phương thì không bao giờ âm, và nó bằng 0 khi $K/t = ct/2$. Vậy tiền trung bình nhỏ nhất là $\sqrt{2Kc}$, và nó đến ở $t = \sqrt{2K/c}$.
:::

::: figure fig:hxr-day-to-clean {fig=t2-07-day-to-clean width=1}
Tiền trung bình của một ngày theo số ngày giữa hai lần rửa, khi một lần rửa tốn 400 € và phần mất tăng thêm 10 € mỗi ngày. Giá tiền là bịa ra, các đường cong do tính ra.
:::

Khi một lần rửa tốn 400 € và phần mất tăng thêm 10 € mỗi ngày, vòng tốt nhất có 9 ngày và tốn 89 € một ngày (@fig:hxr-day-to-clean). Hãy nhìn hình dạng của đường cong gần điểm thấp nhất. Rửa sau 12 ngày thay cho 9 ngày thì bạn trả 93 €. *Lệch ngày tốt nhất một chút cũng không sao.* Vậy hãy rửa khi tiện, vào hôm nhà máy đằng nào cũng nghỉ. Nhưng đừng đi quá xa ngày ấy. Rửa sau 2 ngày hay sau 40 ngày thì bạn trả 210 €.

::: check chk:dirt-that-grows
1. Một thiết bị sạch có $U = 2000$ W/(m² K). Sau một tháng, nó có 1600. Nhiệt trở của lớp bám là bao nhiêu? Nếu đó là cặn thì nó dày bao nhiêu?
2. Trong một nhà máy có một thiết bị cho không khí và nước, và một thiết bị cho nước và nước. Tuần này bạn chỉ rửa được một cái. Bạn chọn cái nào?
3. Tiền cho một lần rửa tăng từ 400 lên 1600 €. Bây giờ bạn chờ bao nhiêu ngày?
:::
