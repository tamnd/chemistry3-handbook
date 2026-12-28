---
title: Ba tháng hay hai mươi giây
source: content/O3-physical-organic-chemistry/11-solvents-and-ion-pairs/01-three-months-or-twenty-seconds.md
source_hash: bc115a05
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu như mọi khi trong tập này: trước hết là các mô hình, rồi đến điều có thể loại bỏ chúng, và sau cùng mới đến những chiếc đồng hồ.

## Hai mô hình về dung môi {#sec:ipr-two-models}

**Mô hình A: dung môi là một nơi chốn.** Các phân tử của nó chen lấn, xô đẩy, và không làm gì khác. Một phân tử tự rời ra thì chẳng hỏi mình đang ở đâu.

**Mô hình B: dung môi là một bên tham gia.** Các phân tử của nó có một phía dương và một phía âm. Chúng xoay mình quanh mỗi điện tích và giữ lấy nó. Giai đoạn nào tạo ra điện tích thì được giúp.

| | Mô hình A dự đoán | Mô hình B dự đoán |
| --- | --- | --- |
| một phân tử trung hoà mở ra thành hai ion | cùng một hằng số tốc độ trong mọi chất lỏng | nhanh hơn nhiều ở nơi chất lỏng giữ điện tích tốt |
| một điện tích đã có sẵn trải rộng ra | cùng một hằng số tốc độ | *chậm hơn* một chút ở nơi chất lỏng giữ điện tích tốt |
| hai ion trái dấu khép lại một liên kết | cùng một hằng số tốc độ | chậm hơn ở nơi chất lỏng giữ điện tích tốt |

Mô hình B chịu rủi ro ở hàng thứ hai và thứ ba. "Có nước thì cái gì cũng chạy" là một ý nghĩ rẻ tiền. Mô hình B nói rằng nước cũng phải làm một số thứ chậm đi. Hãy giữ lấy cái bảng: mục này lo hàng thứ nhất, còn @sec:ipr-charge-types lo các hàng kia.

## Tám chiếc đồng hồ {#sec:ipr-eight-clocks}

Đây là các phép đo cho *tert*-butyl chloride ở 25 °C [@nbs1951]. "Ethanol 80 %" nghĩa là 80 phần thể tích ethanol và 20 phần nước, đo trước khi trộn.

| Ethanol theo thể tích | $k$, 1/s | Một nửa đã phản ứng sau |
| --- | --- | --- |
| 100 % | $9{,}70\times 10^{-8}$ | 83 ngày |
| 90 % | $1{,}73\times 10^{-6}$ | 4,6 ngày |
| 80 % | $9{,}24\times 10^{-6}$ | 21 giờ |
| 70 % | $4{,}07\times 10^{-5}$ | 4,7 giờ |
| 60 % | $1{,}27\times 10^{-4}$ | 91 phút |
| 50 % | $3{,}67\times 10^{-4}$ | 31 phút |
| 40 % | $1{,}29\times 10^{-3}$ | 9,0 phút |
| 0 % | $3{,}3\times 10^{-2}$ | 21 giây |

::: figure fig:ipr-half-life-against-water {fig=o3-11-half-life-against-water width=1}
Chu kì bán huỷ của *tert*-butyl chloride ở 25 °C theo phần nước. Cứ lên một đường kẻ là thêm một thừa số mười. Tính ra từ các hằng số của Circular 510 [@nbs1951].
:::

Hãy nhìn thang chia của @fig:ipr-half-life-against-water trước khi nhìn các điểm. Ở đó có bảy đường kẻ, mỗi đường là một thừa số mười. Phần mười nước đầu tiên làm được nhiều nhất: nó khiến phản ứng nhanh gấp 18 lần. Mô hình A bị loại cho phản ứng này, và bị loại rất xa.

Nước có thể tác dụng theo cách khác không, chẳng hạn làm chất tham gia đi tấn công? Alcohol tinh khiết cũng có chất tham gia, và 100 % đâu có nghĩa là "không có chất tham gia". Hơn nữa ở Tập O1 bạn đã thấy một chất tham gia mạnh hơn không làm chloride này phản ứng nhanh hơn (@sec:sub-two-steps). Vậy sự giúp đỡ phải đến *trước khi* chất tham gia tạo liên kết.

## Từ một thừa số đến một năng lượng {#sec:ipr-factor-energy}

::: example ex:ipr-factor (Một thừa số 340 000 đáng giá bao nhiêu?)
Hằng số là $\qty{9.70e-8}{s^{-1}}$ trong ethanol và $\qty{3.3e-2}{s^{-1}}$ trong nước, cả hai ở 25 °C. Trong nước ngọn đèo thấp hơn bao nhiêu?

*Lời giải.* Tỉ số là $3{,}3\times 10^{-2}/9{,}70\times 10^{-8} = 3{,}4\times 10^{5}$. Khi đó
$$ \Delta\Delta G^\ddagger = RT\ln(\qty{3.4e5}{}) = \qty{2.479}{} \times \qty{12.74}{} = \qty{31.6}{kJ/mol}. $$

*Nhìn lại.* Một thừa số mười đáng giá 5,7 kJ/mol, và $3{,}4\times 10^5$ hơn năm thừa số mười rưỡi một chút. Lại ra 31,6. Để so sánh: cả chặng leo trong ethanol là 113 kJ/mol theo định luật Eyring (@law:pas-eyring). Nước đã lấy đi hơn một phần tư chặng ấy, mà nó còn không có mặt trong phương trình của giai đoạn này.
:::

Một liên kết hydrogen giữa hai phân tử nước đáng giá khoảng 20 kJ/mol. Vậy hai chất lỏng chênh nhau chừng một liên kết hydrogen tốt rưỡi. Có lẽ ít hơn bạn tưởng, thế mà đủ cho ba tháng bên này và hai mươi giây bên kia.

## Ai trả tiền? {#sec:ipr-who-pays}

::: figure fig:ipr-pass-is-held-by-water {fig=o3-11-pass-is-held-by-water width=1}
Giai đoạn đầu trong ethanol và trong nước. Điểm xuất phát được vẽ ở cùng một độ cao, vì tốc độ chỉ cho biết khoảng chênh giữa điểm xuất phát và ngọn đèo.
:::

Trên đỉnh đèo ở @fig:ipr-pass-is-held-by-water, liên kết đã dài, và carbon với chlorine mỗi bên mang gần trọn một điện tích. Nước có thể giúp theo hai cách.

*Thứ nhất, đám đông xoay mình.* Phân tử nước có một phía dương và một phía âm. Quanh một điện tích, các phân tử xoay sao cho mỗi phân tử chìa ra phía kéo được điện tích ấy (@fig:ipr-water-turns). Nhiều lực kéo nhỏ cộng lại, kể cả từ hàng thứ hai và thứ ba. Hai điện tích ít cảm thấy nhau hơn, nên kéo chúng xa nhau tốn ít hơn.

*Thứ hai, vài láng giềng nắm lấy tay.* Chloride đang rời đi nhận liên kết hydrogen từ các nhóm O−H ở phía nó. Đây là những chỗ tiếp xúc có hướng, từ một phân tử đến một ion. Chỉ dung môi có một nhóm như thế mới cho được.

::: figure fig:ipr-water-turns {fig=o3-11-water-turns-round-a-charge width=1}
Trước và sau. Bên trái, các phân tử nước chĩa về mọi hướng quanh một phân tử không mang điện. Bên phải, chúng đã xoay mình quanh hai ion. Vẽ bằng tay.
:::

Bây giờ hãy cẩn thận với hình vẽ năng lượng. Tốc độ cho biết ngọn đèo nằm *cao hơn điểm xuất phát* bao nhiêu. Nó không cho biết cái nào trong hai cái đã dịch chuyển. *tert*-Butyl chloride là một phân tử có tính dầu, và nước không ưa nó. Vì vậy điểm xuất phát trong nước cao hơn trong alcohol, mà điểm xuất phát cao hơn cũng làm chặng leo ngắn lại. Bao nhiêu? Muốn biết, bạn cần một phép đo khác: chất ấy sẵn lòng rời mỗi chất lỏng để thành hơi đến mức nào. Ta nói gọn "nước giữ ngọn đèo". Câu trung thực là "nước giữ ngọn đèo tốt hơn nó giữ điểm xuất phát".

::: check chk:three-months-or-twenty-seconds
1. Từ ethanol 50 % sang 40 %, hằng số tăng từ $3{,}67\times 10^{-4}$ lên $1{,}29\times 10^{-3}$ mỗi giây. Thừa số là bao nhiêu, và năng lượng là bao nhiêu?
2. @fig:ipr-check-factor-to-energy đổi thừa số thành năng lượng ở 25 °C. Hãy đọc năng lượng ứng với thừa số 50. Thừa số nào ứng với 20 kJ/mol?
3. Phép đo nào của mục này loại bỏ mô hình A? Hàng nào của cái bảng còn chưa được thử?
4. Có người nói: "Nước tấn công giỏi hơn alcohol, nên phản ứng trong nước nhanh hơn." Sự thật nào ở Tập O1 nói ngược lại?
:::

::: figure fig:ipr-check-factor-to-energy {fig=o3-11-check-factor-to-energy width=1}
Dành cho câu tự kiểm tra 2. Ngọn đèo thấp hơn bao nhiêu năng lượng, theo thừa số trong tốc độ, ở 25 °C.
:::
