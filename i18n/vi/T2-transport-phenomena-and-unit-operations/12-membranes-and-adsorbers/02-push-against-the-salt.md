---
title: Ép ngược với muối
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/02-push-against-the-salt.md
source_hash: 6790242c
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn ép lên biển 10 bar rồi chờ nước ngọt ở bên kia. Lúc nãy bạn đã ghi câu nào?

## Ba ngả cho nước {#sec:mbr-three-ways}

::: figure fig:mbr-osmosis-three-ways {fig=t2-12-osmosis-three-ways width=1}
Nước biển bên trái, nước ngọt bên phải, và ba áp suất. Mũi tên chỉ hướng nước đi. Ở 26 bar, nước đứng yên.
:::

Nước đi *vào nước biển*. Ở 10 bar cũng như khi không ép gì cả, chỉ chậm hơn. Đến 26 bar thì dòng nước dừng. Phải vượt quá 26 bar, nó mới quay đầu và nước ngọt mới đi ra (@fig:mbr-osmosis-three-ways). Đó là **thẩm thấu ngược**.

Vì sao một sức ép chưa đủ lại không cho nổi vài giọt? Vì điều quan trọng không phải là áp suất, mà là thế hoá học của nước ở hai bên. Muối đã kéo nó xuống trong nước biển. 26 bar đầu tiên chỉ nâng nó trở lại ngang với nước ngọt.

::: figure fig:mbr-push-against-the-salt {fig=t2-12-push-against-the-salt width=1 interactive=mbr-push-against-the-salt}
Dòng nước qua màng theo áp suất, tính bằng mô hình của mục này. Dưới mức 0, nước chảy vào nước biển. Trên màn hình, bạn thay đổi được áp suất và lượng muối.
:::

Đường thẳng ở @fig:mbr-push-against-the-salt cắt mức 0 ở áp suất thẩm thấu, chứ không phải ở gốc toạ độ. Tất cả sự khác nhau giữa một cái màng và một cái lọc nằm ở đó. Nước giếng ít muối có áp suất thẩm thấu nhỏ, và đường của nó bắt đầu xa về bên trái.

## Hoà tan, đi, rời khỏi {#sec:mbr-dissolve-and-walk}

Giữa hai thứ nước là một lớp da bằng chất dẻo. Nó không có lỗ nào bạn nhìn thấy được, kể cả bằng kính hiển vi tốt nhất. Vậy nước qua bằng cách nào?

::: figure fig:mbr-dissolve-walk-leave {fig=t2-12-dissolve-walk-leave width=1}
Mô hình của lớp da. Nước hoà tan vào nó ở bên trái, đi theo đồng xu của Chương 1, rồi rời khỏi ở bên phải. Muối cũng làm thế, nhưng gần như không có muối nào vào được.
:::

Hãy coi lớp da như một chất lỏng đứng yên. Nước hoà tan vào nó một ít. Ở phía bị ép, trong da có nhiều nước hơn phía kia một chút. Vậy là có một con dốc, và nước đi xuống dốc (@fig:mbr-dissolve-walk-leave). Muối cũng có thể đi như thế. Nhưng một ion gắn chặt với nước quanh nó, và chỉ gắn yếu với chất dẻo. Vì thế gần như không có muối nào hoà tan vào da.

::: figure fig:mbr-pores-of-four-sizes {fig=t2-12-pores-of-four-sizes width=1}
Mỗi loại màng giữ lại những gì, trên một trục chia theo luỹ thừa của mười. Cái lọc có lỗ xốp thì chọn theo kích thước. Ở đầu bên trái không còn lỗ nào, và mô hình của mục này thay vào. Kích thước lấy từ [@wikipediareverseosmosis2026].
:::

Những loại màng khác thì có lỗ xốp thật, và chúng chọn theo kích thước (@fig:mbr-pores-of-four-sizes). Chúng giữ lại cát hoặc vi trùng. Muối ăn đi qua phần lớn các loại ấy, và những loại mịn nhất cũng chỉ giữ được một phần.

Cả hai cuộc đi đều là định luật Fick với một bước nhảy ở mỗi mặt, như ở Chương 4. Nếu gom mọi điều chưa biết vào hai con số thì chỉ còn hai quy tắc ngắn.

::: law law:mbr-solution-diffusion (Hai mật độ dòng qua một lớp da đặc) {lean="none: một mô hình của lớp da, có giới hạn; không phải một mệnh đề của toán học"}
Trong *mô hình hoà tan và khuếch tán*, nước và muối đi qua lớp da mà không giúp nhau:
$$ J_\mathrm w = A\,(\Delta p - \Delta\Pi) , \qquad J_\mathrm s = B\,(c_\mathrm w - c_\mathrm p) . $$ {#eq:mbr-two-fluxes}
$J_\mathrm w$ là thể tích nước qua mỗi mét vuông trong một giờ, và $J_\mathrm s$ là khối lượng muối. $\Delta p$ và $\Delta\Pi$ là độ chênh giữa hai bên. $c_\mathrm w$ là nồng độ muối sát mặt màng phía biển, còn $c_\mathrm p$ là nồng độ muối trong nước ngọt.
:::

$A$ và $B$ là của riêng một cái màng ở một nhiệt độ. Người ta phải đo chúng. Mô hình không nói chúng lớn bao nhiêu, và nó sai khi lớp da có vết nứt.

Bây giờ hãy nhìn xem trong quy tắc thứ hai *thiếu* cái gì. Trong đó không có áp suất.

::: figure fig:mbr-water-up-salt-same {fig=t2-12-water-up-salt-same width=1}
Hai mật độ dòng và lượng muối trong nước ngọt theo áp suất, cho cái màng ở @ex:mbr-flux. Nước tăng, muối giữ nguyên, nên nước ngọt càng lúc càng sạch.
:::

## Ép mạnh hơn, nước sạch hơn {#sec:mbr-purer}

Một cái lọc bị ép mạnh hơn thì để lọt nhiều chất bẩn hơn. Màng thì ngược lại. Mỗi giờ vẫn ngần ấy muối đi qua, mà nước đến pha loãng nó thì nhiều hơn (@fig:mbr-water-up-salt-same).

::: example ex:mbr-flux (Bốn áp suất)
Một cái màng có $A$ = 1,0 L/(m² h bar) và $B$ = 0,050 L/(m² h). Đó là những số tròn của chúng tôi. Biển có 35 g/L và 26 bar. Ở 30, 40, 55 và 60 bar, bao nhiêu nước đi qua, và trong nước ấy có bao nhiêu muối?

*Nước.* Ở 30 bar, $J_\mathrm w = 1{,}0\times(30 - 26)$ = 4 L/(m² h). Các áp suất khác cũng tính như vậy. Chúng ta bỏ qua áp suất thẩm thấu của nước ngọt, vì nó chưa đến nửa bar.

*Muối.* $J_\mathrm s = 0{,}050\times35$ = 1,75 g/(m² h), ở áp suất nào cũng thế.

*Muối trong nước.* Nước ngọt gồm chính những gì đi qua: $c_\mathrm p = J_\mathrm s/J_\mathrm w$, tức 1,75/4 = 0,44 g/L.

| Áp suất, bar | 30 | 40 | 55 | 60 |
| --- | ---: | ---: | ---: | ---: |
| nước, L/(m² h) | 4 | 14 | 29 | 34 |
| muối, g/L | 0,44 | 0,13 | 0,060 | 0,051 |

*Nó nói gì?* Từ 30 lên 60 bar, áp suất tăng gấp đôi còn nước tăng 8,5 lần. Chỉ phần vượt quá 26 bar mới có tác dụng.
:::

Ở 60 bar, màng giữ lại 99,85 phần trăm muối. Các nhà máy thật dùng nước biển chạy ở khoảng 40 đến 82 bar, còn các nhà máy dùng nước ít muối hơn chạy ở 2 đến 17 bar [@wikipediareverseosmosis2026].

## Một cái cuộn, và năng lượng trong nước muối đặc {#sec:mbr-roll}

Nhà máy cho một thị trấn nhỏ cần làm ra một nghìn mét khối mỗi ngày. Với 14 L/(m² h), phải có 3000 m² màng, gần nửa sân bóng đá. Không ai trải ngần ấy ra sàn. Hai tấm màng với một tấm lưới ở giữa làm thành một cái túi, và cái túi ấy được cuộn lại (@fig:mbr-roll-of-sheets).

::: figure fig:mbr-roll-of-sheets {fig=t2-12-roll-of-sheets width=1}
Một cuộn màng, cắt ra để nhìn. Nước biển vào ở đầu cuộn và chảy dọc theo các tấm. Phần đi qua lớp da thì chảy trong túi, vòng này qua vòng khác, đến cái ống ở giữa.
:::

Không bao giờ toàn bộ nước biển đều qua được màng. Các nhà máy lấy nhiều nhất chừng một nửa làm nước ngọt [@wikipediareverseosmosis2026]. Phần còn lại là *nước muối đặc*. Nó rời cuộn màng với gần như nguyên áp suất ban đầu, tức là mang công đi theo. Trong một nhà máy tốt, nó trả công ấy lại cho phần nước biển mới vào (@fig:mbr-brine-gives-back).

::: figure fig:mbr-brine-gives-back {fig=t2-12-brine-gives-back width=1}
Một cái bơm, một cái màng, một bộ trao đổi áp suất. Nước muối đặc ra với 52 bar và đẩy phần nước biển mới, trước khi trở về biển.
:::

Như vậy đỡ được bao nhiêu? Hãy lấy một nửa lượng nước. Ở cuối cuộn, muối đã đặc gấp đôi, nên giọt cuối cùng cần 52 bar. Một cái bơm đặt áp suất này lên tất cả nước, ngay từ giọt đầu tiên.

- *Không trả lại*, bạn phải ép hai mét khối lên 52 bar để có một mét khối nước ngọt. Như thế là 2,89 kWh.
- *Có trả lại*, bạn chỉ trả tiền cho phần đi qua màng, 1,44 kWh.
- *Mức tối thiểu* là 1,00 kWh. Muốn đạt được thì áp suất phải tăng dần dọc theo cuộn, lúc nào cũng chỉ hơn $\Pi$ một sợi tóc.

::: figure fig:mbr-price-against-recovery {fig=t2-12-price-against-recovery width=1}
Công cho một mét khối nước ngọt theo phần nước biển được lấy. Tính khi bơm không mất mát gì. Đường thấp nhất là công tối thiểu.
:::

Hai đường trên ở @fig:mbr-price-against-recovery cho biết vì sao các nhà máy dừng ở gần một nửa. Lấy ít hơn thì phải làm sạch và ép rất nhiều nước biển mà chẳng được bao nhiêu. Lấy nhiều hơn thì những giọt cuối đòi một áp suất khổng lồ. Và một nhà máy thật với 3 kWh còn phải trả cho phần ép vượt quá mức cân bằng để nước chảy, cho bơm, cho việc làm sạch nước biển và cho quãng đường đến thị trấn. Trong một nghiên cứu truy cập mở, khâu có màng cần chưa đến 3 kWh, còn cả nhà máy thì cần nhiều hơn [@aumesquet2022].

::: check chk:push-against-the-salt
1. Nước của một cái giếng có $\Pi$ = 3 bar. Bạn ép 10 bar, rồi ép 17 bar. Lượng nước thu được gấp mấy lần?
2. Màng trong một nhà máy cho ra nước ngày càng mặn, và lượng nước cũng *tăng*. Phần nào của mô hình đã hỏng?
3. Ban đêm, một nhà máy chạy ở 35 bar thay vì 55 bar để đỡ tốn điện. Lượng muối trong nước ngọt thay đổi ra sao?
4. Vì sao không nhà máy nào lấy 90 phần trăm nước biển làm nước ngọt? @fig:mbr-price-against-recovery sẽ giúp bạn.
:::

## Lớp da mỏng trên cái lưng dày {#sec:mbr-history}

Giữa những năm 1950, người ta đã biết những tấm giữ được muối. Nhưng nước qua ít đến mức chẳng ai dùng được [@wikipediareverseosmosis2026]. Mật độ dòng qua một tấm đặc tỉ lệ nghịch với bề dày, mà tấm đủ mỏng thì lại rách.

::: figure fig:mbr-history-thin-skin {fig=t2-12-history-thin-skin width=1}
Hai tấm dày như nhau. Tấm bên trái đặc suốt bề dày. Tấm bên phải chỉ có lớp da trên cùng là đặc, còn bên dưới đầy lỗ xốp. Kích thước không vẽ đúng tỉ lệ.
:::

Ở Đại học California tại Los Angeles có một sinh viên tên là Sidney Loeb, trước đó đã làm việc trong công nghiệp. Cùng với Srinivasa Sourirajan, ông làm ra một tấm có hai mặt không giống nhau. Trên cùng là một lớp da, phần còn lại là một miếng xốp chỉ để đỡ lớp da ấy. Tấm vẫn dày như cũ, nhưng quãng đi qua phần đặc thì ngắn (@fig:mbr-history-thin-skin). Năm 1965, Coalinga, một thị trấn nhỏ ở California, có nước từ những cái màng như thế. Trước đó, nước uống của thị trấn đến bằng tàu hoả [@wikipediasidneyloeb2026]. Bài báo của hai người [@loebsourirajan1963] chúng tôi chỉ biết qua tên bài.
