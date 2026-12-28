---
title: Vì sao ngọn lửa không làm được
source: content/P9-photochemistry/01-the-meal-of-light/03-why-a-flame-cannot-do-it.md
source_hash: 4bbb325b
translator: agent:vi-2026-12
reviewed_by: ""
---

Các phân tử lúc nào cũng xô đẩy nhau. Do ngẫu nhiên, vài phân tử nhận được nhiều hơn hẳn phần của mình, và các phản ứng thông thường bắt đầu như thế. *Vậy sao không đợi đến lúc ngẫu nhiên phát cho một phần bằng cả photon xanh lam?*

## Một giữa đám đông {#sec:mea-one-among-many}

Hãy hình dung một nghìn phân tử trong một cốc nước ở nhiệt độ phòng, và một phân tử trong số đó là chất màu. Mỗi phân tử có vài $RT$, và mỗi cú va chạm lại chuyển một ít từ tay này sang tay kia. Bây giờ một photon xanh lam bay đến, và phân tử chất màu nhận nó (@fig:mea-crowd).

::: figure fig:mea-crowd {fig=p9-01-one-molecule-in-a-cold-crowd width=1 interactive=one-molecule-in-a-cold-crowd}
Một đám đông lạnh, ngay sau khi một phân tử trong đó nhận một photon xanh lam. Các phân tử xám có vài $RT$ mỗi phân tử. Phân tử có ngôi sao là chất màu, và nó có thêm 107 $RT$. Hình chỉ là phác hoạ.
:::

Đây là hình ảnh nên giữ lại từ chương này. *Nước* không nóng. Nhiệt kế trong cốc không báo gì. Nhưng một phân tử có nhiều năng lượng hơn mức mà các phân tử bên cạnh có thể mong tới. Ngọn lửa thì phải làm nóng tất cả mới cho được một phân tử nhiều đến thế. *Ánh sáng làm được cho một phân tử giàu lên giữa một đám đông vẫn nghèo.*

## Đợi vận may {#sec:mea-waiting-for-luck}

Ngẫu nhiên làm được như thế hiếm đến đâu? Phần các phân tử có ít nhất năng lượng $E$ là khoảng $\mathrm{e}^{-E/(RT)}$ (@eq:fas-fraction-above). Vậy hãy đặt năng lượng của một photon vào.

::: example ex:mea-no-flame (Cùng một năng lượng, lấy từ hơi ấm)
*Câu hỏi.* Lấy 240 kJ/mol, năng lượng của một photon xanh lam lục và cũng gần bằng giá của một liên kết Cl-Cl. Ở 25 °C, phần nào của các phân tử có nhiều đến thế? Ở 1200 K, trong một ngọn lửa, thì phần nào?

*Cách làm.* Tính $E/(RT)$, rồi tính luỹ thừa của e.

*Tính.* Ở 298 K, $E/(RT) = 240/2{,}479 = 96{,}8$, và $\mathrm{e}^{-96{,}8} = 9 \times 10^{-43}$. Ở 1200 K, $RT$ là 9,98 kJ/mol. Khi ấy $E/(RT) = 24{,}1$, và $\mathrm{e}^{-24{,}1} = 4 \times 10^{-11}$.

*Kiểm tra.* Nhiệt độ cao gấp bốn lần, nên số mũ còn một phần tư: $96{,}8/4{,}02 = 24{,}1$. Như thế là khớp.

*Điều này có nghĩa là gì.* Ở 25 °C, bạn cần $1{,}1 \times 10^{42}$ phân tử mới tìm được một phân tử có nhiều đến thế. Đó là một khối nước hình lập phương cạnh 32 km. Trong một cái cốc thì chẳng có phân tử nào. Trong ngọn lửa, đó là một phân tử trong 28 tỉ.
:::

Hãy đi thêm một bước và lật ngược câu hỏi. *Phải nóng đến đâu để năng lượng như thế là phần hằng ngày của mỗi phân tử?* Muốn vậy, chính $RT$ phải lớn bằng năng lượng của một mol photon. Với ánh sáng 700 nm, đó là $T = 170\,900/8{,}314 = 20\,600$ K. Với 450 nm, đó là 32 000 K. Không ngọn lửa nào đến gần được mức ấy, và từ rất lâu trước đó đã chẳng còn phân tử nào.

::: figure fig:mea-share {fig=p9-01-share-against-temperature width=1}
Phần các phân tử có năng lượng bằng một photon, theo nhiệt độ. Mỗi bậc đi xuống trên thang là một nghìn tỉ lần. Tính từ @eq:fas-fraction-above cho photon 700 nm và photon 450 nm.
:::

Đây là lí do, gói trong một câu. *Nhiệt cho mỗi phân tử một ít, còn ánh sáng cho một phân tử thật nhiều.* Nếu muốn một phân tử trong một triệu phân tử có năng lượng của một photon xanh lam, bạn cần đưa tất cả lên khoảng 2300 K. Ánh sáng làm việc đó ở nhiệt độ phòng, và nó làm được trong sữa, trong chiếc lá và trong con mắt. Không thứ nào trong ba thứ ấy sống sót qua ngọn lửa.

## Cầu thang hay thang máy {#sec:mea-stairs-or-lift}

Còn một chỗ khác nhau nữa, và nó quyết định những sản phẩm nào đi ra.

::: figure fig:mea-stair {fig=p9-01-stair-or-lift width=1}
Hai cách đi lên. Với hơi ấm, một phân tử leo bằng nhiều cú đẩy nhỏ, và nó cũng tụt xuống thường xuyên như thế. Nó đi ra ở cánh cửa thấp nhất. Một photon nâng nó vượt qua tất cả những cánh cửa ấy trong một lần.
:::

Một phân tử trong ngọn lửa leo lên bằng nhiều cú đẩy nhỏ. Trên đường lên, nó đi ngang phản ứng dễ nhất trước tiên, và hầu như lần nào nó cũng ra ở lối ấy. Vì thế hơi ấm thiên về chỗ *yếu nhất* của phân tử. Một photon không đi ngang những cánh cửa bên dưới. Nó đưa phân tử vào một trạng thái kích thích, và điều dễ làm từ đó không phải là điều dễ làm trước đấy. Có những hình dạng mà không lò nào cho ra, còn ánh sáng thì cho ra dễ dàng. Chương 11 có những vòng thuộc loại này.

Vậy ánh sáng không phải là một cái lò tốt hơn. Nó là một lối vào khác.

## Nóng trong khoảnh khắc {#sec:mea-hot-for-a-moment}

Vậy trong câu chuyện này không có chút nhiệt nào sao? Có, và nó đến sau. Phần lớn các phân tử kích thích không bao giờ phản ứng. Cuối cùng năng lượng của chúng biến thành chuyển động thông thường, trước hết trong chính phân tử ấy, rồi trong các phân tử bên cạnh.

::: example ex:mea-shared-out (Một phân tử nóng đến đâu?)
*Câu hỏi.* Anthracene là một phân tử phẳng có 24 nguyên tử. Nó nhận một photon 375 nm, tức 319 kJ/mol, và tất cả năng lượng này trải ra trên các dao động của chính nó. Trong khoảnh khắc, nó nóng thêm bao nhiêu?

*Cách làm.* Một phân tử có $N$ nguyên tử thì có $3N - 6$ dao động. Cho mỗi dao động trọn phần cổ điển của nó, $R\,\Delta T$, rồi tính $\Delta T$.

*Tính.* Có $3 \times 24 - 6 = 66$ dao động. Vậy $\Delta T = 319\,000/(66 \times 8{,}314) = 581$ K.

*Kiểm tra.* Đây là một giới hạn dưới. Ở những nhiệt độ như thế, các dao động cứng lấy ít hơn phần trọn của mình. Ít người nhận hơn thì mỗi người được nhiều hơn, nên phân tử thật còn nóng hơn.

*Điều này có nghĩa là gì.* Trong khoảnh khắc, phân tử nóng như thể vừa ra khỏi một cái lò trên 800 K. Chất lỏng xung quanh không hay biết gì.
:::

Khoảnh khắc ấy dài bao lâu? Các phân tử bên cạnh lấy năng lượng đi bằng cách chạm vào nó. Trong chất lỏng, việc này mất thời gian cỡ picô giây, và Chương 2 có các giá trị đo được. Đường cong trong @fig:mea-hot là một mô hình với một thời gian do chúng tôi chọn.

::: figure fig:mea-hot {fig=p9-01-hot-for-a-moment width=1}
Một phân tử nóng trong một chất lỏng lạnh, mô hình. Điểm bắt đầu là 581 K của ví dụ. Thời gian để nguội xuống còn 37 phần trăm, 10 ps, là do chúng tôi chọn cho hình vẽ.
:::

Vậy cuối cùng ánh sáng có làm ấm cái cốc, mỗi photon một chút xíu. Khi tất cả ánh sáng đều được nhận và không có gì khác xảy ra, toàn bộ năng lượng của nó kết thúc thành nhiệt. Nhưng đó là màn *cuối cùng*. Đến lúc ấy, phản ứng quang hoá đã xảy ra rồi, hoặc đã không xảy ra.

::: check chk:mea-hotter-lamp
1. Trong @fig:mea-check-lamp, từ A sang B đèn sáng hơn, và từ A sang C đèn xanh hơn. Ở bước nào thì một phân tử nhận được nhiều năng lượng hơn?
2. Từ 298 K đến 1200 K, phần $\mathrm{e}^{-E/(RT)}$ của 240 kJ/mol tăng gấp bao nhiêu lần? Chỉ cần nêu luỹ thừa của mười.
3. Một tách trà có nhiệt độ 60 °C. Tính tổng cộng thì các phân tử của nó có rất nhiều năng lượng, vậy vì sao trà không phát sáng xanh lam?
4. Vì sao hơi ấm phần lớn làm đứt liên kết yếu nhất của phân tử, còn ánh sáng thì không nhất thiết như thế?

::: figure fig:mea-check-lamp {fig=p9-01-check-hotter-lamp width=1}
Ba ngọn đèn, tự nghĩ ra. Mỗi mũi tên là một nghìn tỉ photon trong một giây, và chiều dài mũi tên là năng lượng của một photon.
:::
:::

Ta đã nhiều lần dùng chữ "nhận" cho photon. *Có định luật nào cho việc này không?*
