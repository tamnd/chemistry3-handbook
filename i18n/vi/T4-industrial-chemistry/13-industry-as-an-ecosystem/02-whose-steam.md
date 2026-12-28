---
title: Hơi nước của ai?
source: content/T4-industrial-chemistry/13-industry-as-an-ecosystem/02-whose-steam.md
source_hash: 3ee7f72c
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà máy lọc dầu ở mục trước có nước 90 °C mà không ai lấy. Nhà máy điện có hơi nước, và chỉ trong một năm đã có ba người nhận. Cả hai dòng đều là "nhiệt thải". Một dòng đáng để đặt đường ống, dòng kia thì không. Khác nhau ở đâu, nếu jun nào cũng là jun?

## Một cái thang, và chỉ đi xuống {#sec:twn-ladder}

Nhiệt tự nó đi từ nóng sang lạnh. Vậy một dòng làm ấm được mọi thứ lạnh hơn nó, và không làm ấm được thứ gì nóng hơn nó. Đó là quy tắc đầu tiên của cả nghề này, và @fig:twn-ladder là quy tắc ấy vẽ thành hình.

::: figure fig:twn-ladder {fig=t4-13-ladder-of-temperatures width=1}
Một cái thang nhiệt độ. Bên trái là những dòng cho nhiệt, bên phải là những việc cần nhiệt. Mũi tên được đi ngang hoặc đi xuống, không bao giờ đi lên. Mọi nhiệt độ đều là số tròn.
:::

Lấy khí rời lò của một lò reforming ở khoảng 850 °C. Nó làm ra được hơi nước cho một tuabin. Hơi nước rời tuabin đun sôi được nước mía trong một nhà máy đường, nước từ đó sưởi ấm được nhà cửa, và chút ấm còn lại sau cùng có thể đến một trại nuôi cá. Một lượng nhiệt đã làm bốn việc. Bây giờ hãy bắt đầu từ dưới cùng, với nước làm mát 40 °C. Nó làm ấm được cho cá, và danh sách hết ở đó.

Vậy *độ cao* trên cái thang cũng đáng tiền, chứ không chỉ lượng nhiệt. Tập P3 đã tìm ra nó đáng bao nhiêu. Với nhiệt ở nhiệt độ $T_\mathrm{h}$, nhiều nhất chỉ có phần
$$ \eta_\mathrm{max} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} $$ {#eq:twn-share}
trở thành công được, khi một dòng sông có nhiệt độ $T_\mathrm{c}$ nhận phần còn lại, theo @eq:one-carnot. Nhiệt độ tính bằng kelvin. Bên một dòng sông 25 °C, ta được:

| Nhiệt ở | Phần trở thành công được, nhiều nhất | Một ví dụ |
| --- | --- | --- |
| 850 °C | 73 phần trăm | khí từ một lò đốt |
| 400 °C | 56 phần trăm | khí phía sau chất xúc tác của sulfur dioxide (lưu huỳnh đioxit) |
| 200 °C | 37 phần trăm | hơi nước cho hàng xóm |
| 90 °C | 18 phần trăm | nước cho lò sưởi |
| 40 °C | 5 phần trăm | nước làm mát |

Một megajun ở 400 °C và một megajun ở 40 °C vẫn là cùng một megajun. Megajun thứ nhất nâng được nhiều gấp mười một lần megajun thứ hai. Vì thế một cụm nhà máy khôn khéo không bao giờ dùng nhiệt nóng cho một việc chỉ cần ấm, chừng nào còn có ai cần nó khi nóng. Nó chuyền nhiệt xuống từng bước, và mỗi thành viên lấy một bậc.

::: figure fig:twn-check-heat {fig=t4-13-check-can-it-heat width=1}
Bốn cặp cho các câu hỏi ở cuối mục. Dòng ở bên trái là bên cho.
:::

## Hai nhà máy cùng cỡ {#sec:twn-share}

Có bao nhiêu nhiệt để chia nhau? Hãy đặt hai nhà máy của cuốn sách này cạnh nhau.

::: example ex:twn-heat-to-share (Một nhà máy acid bên cạnh một nhà máy ammonia)
*Câu hỏi.* Một nhà máy sulfuric acid (axit sunfuric) và một nhà máy ammonia (amoniac) mỗi bên làm 2000 tấn một ngày. Nhà máy thứ nhất cho bao nhiêu megaoát, và nhà máy thứ hai cần bao nhiêu?

*Nhà máy acid.* Trên đường đi từ lưu huỳnh, một tấn acid toả ra 5,4 GJ (@sec:cnt-heat-as-product). Với 2000 tấn trong 86 400 giây, đó là
$$ \frac{2000 \times \qty{5.38e9}{}\ \mathrm{J}}{\qty{86400}{}\ \mathrm{s}} = 125\ \mathrm{MW} . $$

*Nhà máy ammonia.* Một nhà máy tốt cần 28 GJ cho mỗi tấn [@appl1997]. Đó là 648 MW, gấp năm lần, và số ấy đi vào dưới dạng khí thiên nhiên.

*Nó cho lại bao nhiêu.* Bước từ hydrogen (hiđro) và nitơ đến ammonia toả 46,11 kJ cho mỗi mol, tức 2,71 GJ cho một tấn. Đó là 63 MW.

*Điều đó nghĩa là gì.* Dù nhà máy acid có gửi hết nhiệt của nó sang bên kia đường thì cũng chỉ đủ một phần năm những gì nhà máy ammonia cần. Mà nó không gửi được: 80 trong 125 MW ấy đủ nóng cho hơi nước, nhưng lò reforming cần nhiệt trên 800 °C, và không hơi nước nào nóng đến thế.

*Nhìn lại.* Phép cộng cho hai nhà máy trông đẹp trên giấy, 125 so với 648. Cái thang thì nói không. Lần chia nhiệt nào cũng cần một bảng cân bằng năng lượng, và chỉ bảng ấy thôi thì không bao giờ đủ.
:::

::: figure fig:twn-megawatts {fig=t4-13-heat-in-megawatts width=1}
Nhà máy acid, nhà máy ammonia và hàng xóm của chúng, tính bằng megaoát. Bề rộng của mỗi dải tỉ lệ với công suất. Những người nhận ở bên phải là tự nghĩ ra.
:::

Vậy 80 MW của nhà máy acid làm được gì trong một thành phố? Dưới dạng hơi nước, đó là 128 tấn mỗi giờ. @fig:twn-megawatts đưa chúng cho một nhà máy giấy, nơi phải đun cho nước bay khỏi giấy, và cho một tuabin. Phần còn lại, 45 MW, là nước ấm. Đó là nhiều nhiệt trên một bậc thấp. Mùa đông nó sưởi ấm được nhà cửa, còn mùa hè nó ra sông.

## Một mạng lưới phải được nuôi {#sec:twn-net}

Mối nối giữa hai nhà máy là một sợi dây. Nếu đầu này buông ra thì đầu kia ngã. Một cụm lớn buộc các sợi dây thành một tấm lưới: vài ống hơi nước ở hai hoặc ba áp suất chạy qua trước mọi nhà máy. Ai có nhiệt thì đưa hơi nước vào, ai cần thì lấy hơi nước ra.

Điều này làm thay đổi loại tin cậy cần có. Một nhà máy giấy không cần biết nhà máy nào làm ra hơi nước cho mình. Nhưng bản thân tấm lưới thì lúc nào cũng phải được nuôi. Hơi nước không thể nằm trong ống chờ đến ngày mai. Vì vậy mạng lưới nào cũng có một nồi hơi sẵn sàng nhảy vào, và có người trả tiền cho nồi hơi ấy suốt năm, cả khi nó nguội. Với một khu dân cư được sưởi bằng nhiệt của nhà máy cũng thế: đằng sau có một nồi hơi cho ngày nhà máy nghỉ.

Bây giờ bạn thấy được vì sao "nhiệt thải là miễn phí" là một phép tính sai. Nhiệt thì miễn phí, nhưng đường ống, máy bơm, thiết bị trao đổi nhiệt và nồi hơi ở phía sau thì không. Và nếu nó ở quá thấp trên cái thang thì phải có ai đó nâng nó lên.

> **Nâng nhiệt lên.** Bơm nhiệt mang nhiệt lên cao trên cái thang, và nó trả bằng công. Theo @eq:twn-share, muốn nâng nhiệt từ 24 °C lên 75 °C thì phải tốn điện ít nhất bằng $1 - 297/348 = 15$ phần trăm lượng nhiệt giao đến. Máy thật thì tốn hơn. Ở Kalundborg người ta đã làm việc này với nước thải 24 °C [@wikipediakalundborg2026].

## Hai khách hàng nối tiếp nhau {#sec:twn-two-customers}

Còn một mẹo nữa, và bạn có thể thử nó với một cái cốc. Một dòng nóng có hai khách hàng, và cả hai chỉ muốn ấm, không cần nóng. Nó nên ghé từng người một, hay gặp cả hai cùng một lúc?

::: example ex:twn-two-cups (Một cốc nước ấm và hai bát nước lạnh)
*Câu hỏi.* 200 mL nước ở 50 °C đựng trong một cái cốc mỏng, đặt trong nước lạnh 20 °C cho đến khi hai bên có cùng nhiệt độ. Nước lạnh có tất cả 400 mL. Cách nào đưa cho nó nhiều nhiệt hơn: cả 400 mL cùng một lúc, hay hai bát 200 mL, bát này rồi đến bát kia?

*Cả hai cùng một lúc.* Nước cần 4,19 J cho mỗi gam và mỗi độ. Kết thúc là trung bình có tính theo khối lượng:
$$ \frac{200 \times 50 + 400 \times 20}{600} = 30\ ^\circ\mathrm{C} . $$
Cốc đã nguội đi 20 độ. Nó cho $200 \times 4{,}19 \times 20 = 16{,}8$ kJ.

*Bát này rồi đến bát kia.* Ở bát thứ nhất, cả hai kết thúc ở 35 °C, và cốc cho 12,6 kJ. Ở bát thứ hai, nó bắt đầu từ 35 °C và kết thúc ở 27,5 °C. Nó cho thêm 6,3 kJ. Cộng lại là 18,9 kJ.

*Điều đó nghĩa là gì.* Vẫn cốc nước ấm ấy và vẫn chỗ nước lạnh ấy, mà xếp nối tiếp thì cho nhiều nhiệt hơn một phần tám. Khi xếp nối tiếp, trước mặt cốc luôn có một người vẫn còn lạnh.

*Nhìn lại.* Một hàng dài những bát nhỏ còn tốt hơn nữa. Và nếu nước lạnh đi về phía nước ấm thì bạn có dòng ngược chiều của @sec:enf-exchanger.
:::

Các con số này đúng cho một cái cốc không mất gì vào không khí. Bài thực hành ở nhà @lab:twn-two-customers cho thấy điều ấy đúng đến đâu.

::: check chk:whose-steam
1. Hãy nhìn @fig:twn-check-heat. Trong bốn cặp, ở những cặp nào thì dòng bên trái tự mình làm được việc bên phải?
2. Một nhà máy bán hơi nước 200 °C cho một tiệm giặt, nơi chỉ cần nước 60 °C. Những bậc nào bị bỏ phí? Ai có thể đứng vào giữa hai bên?
3. Một hãng nói: "Nước làm mát của chúng tôi mang 100 MW ra sông, vậy chúng tôi có thể sưởi ấm cả một thành phố bằng nó." Bạn phải biết gì trước khi đồng ý?
4. Trong @ex:twn-two-cups, cốc ghé thêm một bát thứ ba có 200 mL ở 20 °C. Nó kết thúc ở đâu?
:::

Nhiệt được chia nhau là nhiên liệu không phải đốt. Vậy mỗi mối nối tiết kiệm được một ít carbon dioxide (cacbon đioxit). Nhưng có một phần carbon dioxide hoàn toàn không đến từ nhiên liệu, và với phần ấy thì không người hàng xóm nào giúp được.
