---
title: Hai hộp và cả nhà máy
source: content/T1-chemical-engineering-principles/03-the-balance/05-two-boxes-and-the-whole.md
source_hash: 34a57915
translator: agent:vi-2026-12
reviewed_by: ""
---

Hiếm có nhà máy nào chỉ có một hộp. Hễ có hai hộp là bạn được chọn một điều mà một hộp không bao giờ cho chọn: *vẽ đường bao ở đâu?* Các con số không thay đổi theo lựa chọn của bạn. Công sức thì có.

## Ba đường bao cho hai hộp {#sec:mbl-three-lines}

::: figure fig:mbl-two-boxes-three-lines {fig=t1-03-two-boxes-three-lines width=1}
Hai hộp nối tiếp nhau, và ba đường bao. Đường bao quanh cả nhà máy không cắt dòng ở giữa.
:::

Nước mía được làm sạch ở hộp thứ nhất và đun cô ở hộp thứ hai (@fig:mbl-two-boxes-three-lines). Bạn có thể vẽ đường bao quanh hộp thứ nhất, quanh hộp thứ hai, hoặc quanh cả hai. Mỗi đường trong ba đường cho bạn những phép cân bằng. Trong đó có bao nhiêu phép là mới?

Hãy viết toàn bộ khối lượng cho hai hộp, với các dòng đã đánh số. Dòng 1 đi vào hộp thứ nhất, dòng 2 và dòng 3 đi ra. Dòng 3 đi vào hộp thứ hai, dòng 4 và dòng 5 đi ra:
$$ \dot m_1 = \dot m_2 + \dot m_3 , \qquad \dot m_3 = \dot m_4 + \dot m_5 . $$
Bây giờ cộng hai vế trái với nhau và hai vế phải với nhau. Dòng 3 có mặt ở cả hai vế, nên nó mất đi:
$$ \dot m_1 = \dot m_2 + \dot m_4 + \dot m_5 . $$
Đó chính là phép cân bằng của đường bao quanh cả hai hộp.

::: theorem thm:mbl-lines-add (Các đường bao cộng được với nhau)
Phép cân bằng của đường bao quanh hai hộp là tổng các phép cân bằng của hai hộp. Dòng đi từ hộp này sang hộp kia bị triệt tiêu, vì nó là *ra* với hộp thứ nhất và là *vào* với hộp thứ hai.
:::

::: lean thm:mbl-lines-add
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho số hộp và số dòng bất kì, không chỉ cho hai hộp. Hãy cộng hiệu vào trừ ra của tất cả các hộp nằm trong một đường bao. Phần còn lại là những gì đi vào qua đường bao, trừ những gì đi ra qua đường bao. Mỗi dòng nối hai hộp ở bên trong đều triệt tiêu.
:::

::: figure fig:mbl-cancelled-stream {fig=t1-03-cancelled-stream width=1}
Cộng hai phép cân bằng. Dòng ở giữa một lần mang dấu trừ, một lần mang dấu cộng, và nó mất đi.
:::

Vậy đường bao thứ ba không cho điều gì mới, giống như phép cân bằng thứ ba ở mục trước. Nhưng nó cho một điều *ngắn gọn*. Mọi chuyện xảy ra bên trong nhà máy đều không còn mặt trong đó (@fig:mbl-cancelled-stream). Nếu bạn chỉ hỏi cái gì vào cổng và cái gì ra cổng, hãy lấy đường bao quanh cả nhà máy trước tiên.

## Nước cam và con đường vòng {#sec:mbl-side-road}

Nước cam đã đun cô thì dễ chở đi xa, nhưng mất bớt mùi thơm. Vì thế một phần nước cam tươi đi vòng qua bên cạnh nồi cô đặc và được trộn vào ở cuối. Đây là một mẹo đã cũ, và Chương 5 sẽ cho nó một cái tên.

::: example ex:mbl-juice-two-boxes (Bao nhiêu nước cam đi đường vòng?)
*Câu hỏi.* Mỗi giờ có 1000 kg nước cam tươi với 12 phần trăm đường đi đến. Một phần vào nồi cô đặc và đi ra với 65 phần trăm. Phần còn lại đi đường vòng và được trộn vào. Sản phẩm có 42 phần trăm. Bao nhiêu nước cam đi đường vòng? Các con số là của chúng tôi.

*Vẽ.* Hai hộp, một nồi cô đặc và một máy trộn, cùng một chỗ mà nước cam chia làm hai. Các dòng là 1 nước cam tươi, 2 vào nồi cô đặc, 3 đi đường vòng, 4 nước cam đặc, 5 nước, 6 sản phẩm. Cơ sở là một giờ.

*Đường bao nào trước?* Hãy đếm ở đường bao quanh cả nhà máy. Nó cắt dòng 1, dòng 5 và dòng 6. Chúng có $2 + 1 + 2 = 5$ con số, đã biết 3. Có 2 phép cân bằng, nên không còn số nào tự do. Bắt đầu từ đây.

*Cả nhà máy.* Mối nối là đường: 120 kg. Trong sản phẩm, đó là 42 phần trăm:
$$ m_6 = \frac{\qty{120}{kg}}{\qty{0.42}{}} = \qty{285.7}{kg} , \qquad m_5 = \qty{1000}{kg} - \qty{285.7}{kg} = \qty{714.3}{kg} . $$

*Nồi cô đặc.* Bây giờ đã biết có 714,3 kg nước. Đường của dòng 2 là đường của dòng 4:
$$ \qty{0.12}{}\,m_2 = \qty{0.65}{}\,(m_2 - \qty{714.3}{}) . $$
Vậy $0{,}53\,m_2 = 464{,}3$, và $m_2 = 876$ kg. Khi đó có $1000 - 876 = 124$ kg đi đường vòng.

*Kiểm tra bằng máy trộn,* thứ ta chưa dùng. Nước cam đặc là $876 - 714{,}3 = 161{,}7$ kg với 105,1 kg đường. 124 kg từ đường vòng mang theo 14,9 kg đường. Cộng lại có 120,0 kg đường trong 285,7 kg. Kết quả khớp.
:::

::: figure fig:mbl-juice-with-a-side-road {fig=t1-03-juice-with-a-side-road width=1}
Nhà máy nước cam với các con số của nó, cho một giờ. Đường bao quanh cả nhà máy cắt ba mũi tên. Đó là đường mở ra được trước tiên.
:::

Chỉ một phần tám nước cam đi đường vòng, nhưng nó đem lại mùi trái cây tươi. Nếu bạn bắt đầu từ nồi cô đặc thì sao? Nồi có 5 con số và 2 phép cân bằng, mà chỉ biết hai phần đường. Còn một số tự do, và bạn mắc kẹt ngay.

## Đường bao nào mở ra trước? {#sec:mbl-which-line}

Đây là quy tắc cho nhà máy có bao nhiêu hộp cũng được. Hãy đếm ở từng đường bao. Bắt đầu ở chỗ không còn số nào tự do. Giải xong hộp ấy, các đáp số của nó là chìa mới cho những hộp bên cạnh. Lại đếm, rồi đi tiếp.

::: figure fig:mbl-which-line-first {fig=t1-03-which-line-first width=1}
Một nhà máy làm bột pha đồ uống từ sữa. Con số ở mỗi đường bao cho biết ở đó còn bao nhiêu số tự do. Chỉ hộp đầu tiên mở ra được ngay.
:::

@fig:mbl-which-line-first có ba hộp. Sữa được đun cô, rồi sấy, rồi trộn với đường. Ở hộp thứ nhất không còn số nào tự do. Ở máy sấy còn một số tự do, ở máy trộn cũng còn một. Ở đường bao quanh cả nhà máy còn hai. Vậy đường đi đã rõ: trước hết là nồi cô đặc, rồi máy sấy, rồi máy trộn. Sau mỗi bước, ổ khoá kế tiếp lại có chìa.

Bạn có thấy phép đếm vừa làm được gì không? Nó không chỉ nói bài toán có giải được hay không. Nó cho bạn biết cả *thứ tự*.

Còn nếu ở đường bao nào cũng có số tự do, trong khi phép đếm cho cả nhà máy lại ra số không? Chuyện này xảy ra khi có dòng chảy thành vòng. Khi đó bạn phải lấy hai hộp cùng một lúc, hoặc đoán rồi sửa dần. Chương 5 và Chương 11 nói về việc này.

## Rửa một lần hay ba lần {#sec:mbl-wash}

Vẫn một cái hộp, dùng đi dùng lại, có một điều bất ngờ. Bạn có cát ngấm nước muối và muốn lấy muối ra. Cát ướt lúc nào cũng giữ lại 0,1 L nước, dù bạn đợi bao lâu. Bạn có 3 L nước sạch. Bạn đổ hết một lần, hay chia làm ba phần?

::: example ex:mbl-washing (Ba lít nước theo hai cách)
*Một lần.* Cát giữ 0,1 L nước với toàn bộ muối. Đổ 3 L nước sạch vào và khuấy đều. Bây giờ muối trải ra trong 3,1 L. Nước chảy đi, còn lại 0,1 L. Phần muối còn lại là
$$ \frac{\qty{0.1}{L}}{\qty{3.1}{L}} = \qty{0.032}{} , $$
tức là 3,2 phần trăm.

*Ba lần.* Mỗi lần đổ vào 1 L, và muối trải ra trong 1,1 L. Phần còn lại sau mỗi lần là
$$ \frac{\qty{0.1}{L}}{\qty{1.1}{L}} = \qty{0.091}{} . $$
Sau ba lần là $0{,}091 \times 0{,}091 \times 0{,}091 = 0{,}00075$, tức là 0,075 phần trăm.

*Nhìn lại.* Vẫn chừng ấy nước, vẫn chỗ cát ấy, mà lượng muối còn lại ít hơn 40 lần. Lít nước thứ hai gặp cát đã gần sạch, và để lại cát sạch hơn nữa.
:::

::: figure fig:mbl-wash-once-or-thrice {fig=t1-03-wash-once-or-thrice width=1}
Phần muối còn lại trong cát theo lượng nước đã dùng, khi rửa một lần và khi rửa ba lần bằng nhau. Mỗi bậc của thang đo bên trái là mười lần.
:::

Bạn đã biết điều này từ trong bếp. Tráng cốc ba lần, mỗi lần một ít nước, thì cốc sạch hơn là tráng một lần đầy cốc. Hãy xem @fig:mbl-wash-once-or-thrice: càng nhiều nước thì càng lợi. Trong phép tính này, ta coi như lần nào muối cũng trải ra đều. Trong một đống cát thật, có những dòng nước chảy lướt qua, và cái lợi nhỏ hơn.

::: figure fig:mbl-check-two-boxes {fig=t1-03-check-two-boxes width=1}
Câu hỏi tự kiểm tra. Ba nhà máy có hai hộp. Bạn bắt đầu ở đường bao nào?
:::

::: check chk:mbl-two-boxes
1. Trả lời câu hỏi của @fig:mbl-check-two-boxes.
2. Một đường bao đi quanh năm hộp đứng thành một hàng. Nó cắt bao nhiêu dòng nằm giữa các hộp?
3. Ở @ex:mbl-juice-two-boxes, người ta muốn sản phẩm ngọt hơn, 50 phần trăm. Khi đó nước cam đi đường vòng nhiều hơn hay ít hơn? Hãy trả lời mà không tính.
4. Cát ở @ex:mbl-washing được rửa hai lần, mỗi lần 1,5 L. Phần muối còn lại nhiều hơn hay ít hơn 0,075 phần trăm? Nó là bao nhiêu?
:::
