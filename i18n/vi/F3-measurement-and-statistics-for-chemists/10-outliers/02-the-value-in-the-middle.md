---
title: Giá trị đứng giữa
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/02-the-value-in-the-middle.md
source_hash: e8e5e956
translator: agent:vi-2026-12
reviewed_by: ""
---

Trung bình là một điểm thăng bằng (@sec:sca-balance-point). Quả cân đặt xa thì có cánh tay đòn dài, nên một giá trị nằm xa có thể kéo trung bình đi không giới hạn. Hãy lấy năm kết quả đầu của bột mì: 2,9; 3,1; 3,4; 3,4 và 3,7. Trung bình của chúng là 3,3. Bây giờ cho số cuối đi dần sang phải, như trong @fig:odd-mean-runs-away. Khi nó đến 28,95 thì trung bình là 8,35, và không có số đọc nào ở gần đó.

::: figure fig:odd-mean-runs-away {fig=f3-10-mean-runs-away width=1 interactive=mean-runs-away}
Một trong năm số đọc đi ra xa về bên phải. Trung bình đi theo nó. Số đọc đứng giữa hàng vẫn ở chỗ cũ. Bốn trong năm giá trị là bốn giá trị đầu của bột mì [@possolo2015, example E22].
:::

Hãy nhìn chấm đứng giữa trong năm chấm. Nó chẳng hề gì. Bên trái nó có hai số đọc, bên phải có hai, và chúng ở xa bao nhiêu cũng không quan trọng.

::: definition def:odd-median (Trung vị) {lean="none: một định nghĩa, không có gì để chứng minh"}
Xếp $N$ số đọc theo thứ tự lớn nhỏ. Nếu $N$ lẻ, **trung vị** là số đọc đứng giữa hàng. Nếu $N$ chẵn, nó là trung bình của hai số đọc đứng giữa.
:::

Hãy thử bằng tay. Các vị trí từ 13 đến 17 của bảng bột mì là 5,28; 3,37; 3,03; 3,03 và 28,95. Xếp theo thứ tự thì được 3,03; 3,03; 3,37; 5,28 và 28,95, nên trung vị là 3,37. Thêm giá trị thứ sáu của nhóm, 3,77, thì có hai số đứng giữa, và trung vị là $(3{,}37 + 3{,}77)/2 = 3{,}57$. Trung bình của sáu số là 7,9. @fig:odd-median-by-hand cho thấy cả hai hàng.

::: figure fig:odd-median-by-hand {fig=f3-10-median-by-hand width=0.9}
Trung vị của năm số đọc và của sáu số đọc, tìm bằng cách xếp theo thứ tự. Các dấu đếm từ hai đầu vào giữa. Dữ liệu: [@possolo2015, example E22].
:::

::: derivation der:odd-median (Vì sao một giá trị nằm xa không kéo được trung vị đi)
Lấy năm số đọc theo thứ tự, $x_1 \le x_2 \le x_3 \le x_4 \le x_5$. Trung vị là $x_3$.

1. Dời $x_5$ lên cao bao nhiêu cũng được. Nó vẫn là số cuối, nên thứ tự không đổi, và $x_3$ vẫn đứng giữa.
2. Bây giờ thử dời $x_1$, từ đầu thấp lên một chỗ cao hơn hẳn mọi số khác. Thứ tự thành $x_2, x_3, x_4, x_5, x_1$, và số đứng giữa là $x_4$.
3. Vậy dù một số đọc gặp chuyện gì, trung vị cũng không thể rời khoảng giữa $x_2$ và $x_4$. Ba số đọc ở giữa giữ nó lại.
4. Trung bình thì dời đi một phần năm quãng đường của số đọc ấy, và không có điểm dừng.
5. Cho ba trong năm số cùng đi ra rất xa về một phía. Khi đó số đứng giữa cũng là một trong ba số ấy, và trung vị cũng mất.
:::

::: lean der:odd-median
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra quy tắc cho mọi số lẻ số đọc, $2k + 1$. Khi $j$ số trong đó thay đổi, và $j$ không lớn hơn $k$, trung vị dời đi nhiều nhất $j$ chỗ dọc theo hàng cũ. Khi hơn một nửa số đọc nằm bên kia một vạch thì trung vị cũng nằm bên kia vạch ấy. Trường hợp số số đọc là chẵn không có trong chứng minh.
:::

Bước 5 là giới hạn của phương pháp. Trung vị còn đứng vững khi số số đọc hỏng chưa đến một nửa. Với 24 kết quả của bột mì, đó là 11.

## Đám số rộng bao nhiêu? {#sec:odd-mad}

Độ lệch chuẩn cũng yếu ở đúng chỗ trung bình yếu, mà còn yếu hơn, vì nó lấy bình phương các khoảng cách. Với 24 kết quả, nó bằng 5,30 µg/g. Bỏ 28,95 đi thì nó là 0,69. Từ trung bình 4,28, đi xuống một $s$ thì bạn đến $-1{,}02$, ít hơn cả không có chút đồng nào.

Vậy với bề rộng, ta làm như đã làm với điểm giữa. Tìm khoảng cách từ mỗi số đọc đến trung vị. Bỏ dấu. Xếp các khoảng cách theo thứ tự rồi lấy số đứng giữa.

::: definition def:odd-mad (Độ lệch tuyệt đối trung vị) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ lệch tuyệt đối trung vị**, viết tắt là MAD, là trung vị của các khoảng cách từ các số đọc đến trung vị của chúng, không kể dấu:
$$ \mathrm{MAD} = \text{trung vị của } |x_i - \text{trung vị}|. $$ {#eq:odd-mad}
:::

@fig:odd-mad-by-hand làm việc này cho năm số đọc có trung vị 3,37. Các khoảng cách là 1,91; 0; 0,34; 0,34 và 25,58. Xếp theo thứ tự: 0; 0,34; 0,34; 1,91 và 25,58. Vậy MAD là 0,34. Hai giá trị nằm xa vẫn có trong hàng, nhưng chúng xa bao nhiêu thì không tính.

::: figure fig:odd-mad-by-hand {fig=f3-10-mad-by-hand width=0.9}
Từ năm số đọc đến MAD của chúng. Trên: khoảng cách từ mỗi số đọc đến trung vị. Dưới: cũng các khoảng cách ấy, xếp theo độ dài, khoảng cách đứng giữa được đánh dấu. Khoảng dài nhất bị cắt bớt. Dữ liệu: [@possolo2015, example E22].
:::

MAD không phải là độ lệch chuẩn. Một nửa số đọc nằm gần trung vị hơn một MAD và một nửa nằm xa hơn. Trên hình chuông, một nửa số đọc nằm trong 0,6745 độ lệch chuẩn quanh điểm giữa. Vậy với một đám số trông như hình chuông, một MAD là khoảng $0{,}6745\,s$, và
$$ s \approx \frac{\mathrm{MAD}}{\qty{0.6745}{}} = \qty{1.4826}{}\,\mathrm{MAD}. $$ {#eq:odd-robust-s}

::: example ex:odd-flour-middle (Điểm giữa và bề rộng của bột mì)
24 kết quả nói gì khi các giá trị nằm xa không được phép hét to?

Theo thứ tự, kết quả thứ 12 là 3,37 và thứ 13 là 3,40. Vậy trung vị là \qty{3.385}{\micro g/g}. Các khoảng cách đến đó, xếp theo thứ tự, có 0,355 ở vị trí thứ 12 và cả thứ 13. Vậy MAD là 0,355, và
$$ \qty{1.4826}{} \times \qty{0.355}{\micro g/g} = \qty{0.53}{\micro g/g}. $$
Kết quả có hợp lí không? Hãy bỏ cả hai giá trị nằm xa rồi tính theo cách thường. 22 kết quả của đám có độ lệch chuẩn 0,53. MAD đã tìm ra đúng bề rộng ấy, dù các giá trị nằm xa vẫn còn trong danh sách.
:::

@fig:odd-box-of-the-flour so sánh hai cách mô tả. Một cách tả đám số, còn cách kia không tả được thứ gì bạn nhìn thấy. Với đơn vị mới, bạn cũng nói được hai giá trị kia nằm xa đến đâu. 5,28 nằm trên trung vị $(5{,}28 - 3{,}385)/0{,}53 = 3{,}6$ bề rộng, và 28,95 nằm trên đó 49 bề rộng.

::: figure fig:odd-box-of-the-flour {fig=f3-10-box-of-the-flour width=1}
Cùng 24 kết quả với hai cách mô tả. Trên: trung vị, với 1,4826 MAD về mỗi phía. Dưới: trung bình, với một $s$ về mỗi phía, và nó xuống đến dưới số 0. Trong cả hai, 28,95 nằm ngoài thang về bên phải. Dữ liệu: [@possolo2015, example E22].
:::

## Trung vị đắt ở chỗ nào {#sec:odd-cost-of-the-median}

@fig:odd-three-middles có ba kết quả cho bột mì. Ở đó trung vị trông rất tốt. Vậy sao không lúc nào cũng dùng nó? Vì nó bỏ phí một thứ. Nó chỉ dùng độ lớn của một hay hai số đọc, còn với mọi số khác, nó chỉ dùng việc chúng đứng về phía nào. Nếu các số đọc đều tốt và đi theo hình chuông, trung bình dùng tất cả chúng và là lời đoán tốt hơn. Trong một phép thử với 400 000 bộ mô phỏng, mỗi bộ 24 số đọc tốt, trung vị phân tán gấp 1,22 lần trung bình. Muốn trung vị chắc chắn bằng trung bình của 24 số đọc, bạn cần 36 số đọc. Đó là giá của tờ bảo hiểm.

::: figure fig:odd-three-middles {fig=f3-10-three-middles width=0.9}
Ba con số cho lượng đồng trong bột mì, mỗi số kèm một độ không đảm bảo đo chuẩn. Với trung vị, đó là $1{,}22 \times 0{,}53/\sqrt{24} = 0{,}13$, đúng nếu đám số giống hình chuông. Tính từ [@possolo2015, example E22].
:::

Hãy so sánh ba con số. Trung vị và trung bình không có 28,95 nằm sát nhau, và các thanh sai số của chúng chồng lên nhau. Trung bình của cả 24 đứng riêng ra, và thanh sai số của nó dài đến mức gần như không nói được gì. Khi trung bình và trung vị của một bộ số khác nhau nhiều hơn bạn chờ đợi, hãy nhìn các chấm. Trung vị có ích như thế ngay cả khi con số bạn báo cáo là trung bình.

::: pitfall pit:odd-median-of-two-heaps (Điểm giữa ở chỗ không có gì)
Trung vị và MAD mô tả một đám. Trộn mười đồng xu 2,5 g với mười đồng 3,1 g thì trung vị nằm ở 2,8 g, nơi không có đồng xu nào. Không có một con số nào mô tả được hai đám. Hãy vẽ các chấm trước.
:::

::: check chk:the-value-in-the-middle
1. Tìm trung vị và MAD của 12, 15, 11, 14, 38, 13 và 13.
2. Số 38 trong danh sách là do viết nhầm 18. Khi sửa lại, trung vị và trung bình thay đổi thế nào?
3. Mọi số đọc của một danh sách được đổi từ gam sang miligam. Trung vị thay đổi thế nào, và MAD thay đổi thế nào?
4. Trong một danh sách bảy số đọc, bốn số giống hệt nhau đến chữ số cuối. MAD là bao nhiêu? Nó cho bạn biết gì?
:::

5,28 nằm ra ngoài 3,6 bề rộng, còn 28,95 nằm ra ngoài 49. Cả hai đều có vẻ xa. Nhưng xa bao nhiêu là quá xa? Trong một đám lớn, thế nào cũng có một số đọc tốt nằm xa nhất, nên phải có một quy tắc biết đến số lượng số đọc.
