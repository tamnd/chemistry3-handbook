---
title: Cố ý toả nhiệt
source: content/B2-metabolism-and-bioenergetics/11-mitchell-and-the-turning-enzyme/05-heat-on-purpose.md
source_hash: caf84f7c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một lỗ thủng bên cạnh bánh xe {#sec:mtc-hole}

Hãy hình dung một cái bọng bằng giấy, trong tường có các bơm và một bánh xe. Bây giờ hãy chọc một lỗ nhỏ. Điều gì xảy ra?

H⁺ chạy vào qua lỗ thủng. Ở đó nó không làm ra công nào. Lực đẩy nhỏ đi. Bánh xe chậm lại, và nếu lỗ to thì bánh xe dừng. Còn các bơm? Giờ đây chúng làm việc *dễ hơn*. Một cái bơm nâng H⁺ chống lại một lực đẩy nhỏ thì chạy nhanh hơn. Nhiều thức ăn cháy hơn, nhiều oxygen bị dùng hơn, và ít ATP được làm ra hơn.

::: figure fig:mtc-leak {fig=b2-11-leak-in-the-wall width=1}
Bên trái, một bức tường kín: H⁺ về qua bánh xe. Bên phải, một bức tường có chỗ rò: một phần H⁺ về ở bên cạnh bánh xe, và cú rơi của phần ấy kết thúc thành nhiệt.
:::

::: definition def:mtc-uncoupling (Sự tách rời hai quá trình) {lean="none: một định nghĩa, không có gì để chứng minh"}
Việc đốt thức ăn và việc làm ra ATP *ghép* với nhau khi H⁺ chỉ về được qua ATP synthase. **Sự tách rời hai quá trình** có nghĩa là H⁺ về bằng lối khác. Khi ấy chuỗi vẫn chạy, mà không có ATP nào được làm ra cho nó.
:::

Công đi đâu mất? Chẳng có gì mất cả, vì định luật thứ nhất không có lỗ thủng nào. H⁺ chạy qua một chỗ rò lẽ ra làm được 17,4 kJ công cho mỗi mol, và nó không làm gì. Vì thế không có phần nào của thức ăn được giữ lại trong ATP, và tất cả những gì thức ăn cho đều là *nhiệt*. Khi có bánh xe, rốt cuộc thức ăn cũng cho chừng ấy nhiệt, vì ATP lại bị tách ở đâu đó. Nhưng khi H⁺ không qua bánh xe thì tất cả nhiệt ra ngay lập tức, và ra ở chính chỗ này.

::: example ex:mtc-with-a-leak (Một chỗ rò tốn bao nhiêu?)
Một glucose nâng 108 H⁺, khi đã trả hết các hoá đơn nhỏ. Hai ATP và hai GTP được làm ra trực tiếp. Bây giờ 20 phần trăm số H⁺ chạy về ở bên cạnh bánh xe. Còn lại bao nhiêu ATP?

*Ước lượng.* Bánh xe mất một phần năm của khoảng 30, vậy thiếu chừng sáu ATP.

*Lời giải.* $0{,}80 \times 108 = 86{,}4$ H⁺ đi qua bánh xe và các cánh cửa. Với 3,67 cho mỗi ATP, chúng làm ra 23,6. Thêm bốn là 27,6 ATP, thay vì 33,5.

*Kiểm tra.* Chỗ rò lấy $0{,}20 \times 108 = 21{,}6$ H⁺, và $21{,}6/3{,}67 = 5{,}9$ ATP. Và $33{,}5 - 5{,}9 = 27{,}6$. Với 10 phần trăm thì còn 30,5, và với 30 phần trăm thì còn 24,6.
:::

Bức tường thật nào cũng rò một chút. Đó là một lí do làm cho tỉ số P/O đo được nằm dưới các giới hạn. Trong @lab:mtc-oxygen-to-atp, bạn sẽ tìm ra một chỗ rò như thế trong một bảng số.

## Một chỗ rò có cổng {#sec:mtc-gate}

Khi lạnh, bạn run. Cơ tách ATP và toả nhiệt. Trẻ sơ sinh cũng cần nhiệt. Các em bé nhỏ, nên có nhiều da mà ít thân mình, và chóng bị lạnh. Các em có một thứ toả nhiệt mà không cần run: *mỡ nâu*. Ở trẻ sơ sinh, nó chiếm khoảng năm phần trăm cơ thể, nằm ở lưng và ở vai [@wikipediabrownfat2026].

Vì sao lại nâu? Mỡ trắng có một giọt mỡ lớn trong mỗi tế bào. Mỡ nâu có nhiều giọt nhỏ, và giữa chúng là một đám đông ti thể. Bạn biết màu ấy rồi. Đó là sắt của các cytochrome [@wikipediabrownfat2026].

Trong những năm 1960, người ta thấy một điều lạ ở mô này. Nó đốt thức ăn như thể có ai đó đã làm chập mạch. Trong những năm 1970, ba người trong số họ, David Nicholls, Vibeke Bernson và Gillian Heaton, tìm ra nguyên do: một protein trong bức tường trong cho H⁺ quay về [@wikipediathermogenin2026]. Tên của nó là *thermogenin*, cái làm ra nhiệt, hay UCP1.

Đó không phải là một lỗ thủng mà ai đó quên bịt. Nó có một cái cổng. Khi cơ thể lạnh, một tín hiệu đến tế bào, và chất béo bị tách thành các acid béo. Các acid béo mở cổng, *và* chúng cũng chính là nhiên liệu. GDP và ADP giữ cho cổng đóng [@wikipediathermogenin2026]. Vậy chỗ rò mở ra đúng lúc có thứ để đốt. Thật là một thiết kế khéo.

::: figure fig:mtc-map {fig=b2-11-map-synthase width=1}
Tấm bản đồ của tập này, với con phố cuối cùng trước ATP và con phố nhánh kết thúc thành nhiệt.
:::

Những con vật ngủ suốt mùa đông cũng có mỡ nâu. Mùa đông, một con nhím gai lạnh ngắt và gần như không thở. Đến mùa xuân, nó phải ấm lại thì mới chạy được, mà chẳng có ai nằm cạnh nó với một cái lò sưởi. Trong một bài tập ở cuối chương, bạn sẽ tính xem việc ấy tốn bao nhiêu.

::: remark rem:mtc-no-advice (Trang này không nói gì)
Đây là hoá học của một bức tường, và không phải là lời khuyên. Một người lớn có bao nhiêu mỡ nâu, và ở người lớn mỡ nâu làm gì, là câu hỏi của y học, và ở đây không có câu trả lời. Không có gì trong chương này bảo ai nên ăn gì, nên mặc ấm chừng nào, hay làm sao để đổi cân nặng.
:::

## Bốn điều kia nay ra sao {#sec:mtc-claims-again}

Hãy trở lại @fig:mtc-four-claims và đánh dấu từng điều.

1. Bức tường phải kín. *Đúng:* một chỗ rò lấy mất ATP, và ở mỡ nâu thì chỗ rò có ở đó là do cố ý.
2. Chuỗi phải chuyển H⁺. *Đúng:* mười cho mỗi NADH.
3. Phải có một cỗ máy chạy được với mọi sức đẩy. *Đúng:* các bọng màu lục trong bóng tối, chẳng có gì ngoài acid và base.
4. Không có sức đẩy thì không có ATP, còn chuỗi vẫn chạy tiếp. *Đúng,* và bạn tìm được điều ấy trong các con số đo.

Riêng một điều nào cũng không đủ. Một ý táo bạo trở thành định luật là như thế: nó chìa cổ ra bốn lần, và cái đầu của nó vẫn còn.
