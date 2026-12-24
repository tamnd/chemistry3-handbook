---
title: Gần nhau trong không gian
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/04-near-in-space.md
source_hash: fd5be45f
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi manh mối cho đến giờ đều đi dọc theo các liên kết. Một cái lược đi qua ba liên kết, một đốm trong HMBC đi qua hai hoặc ba. Nhưng một phân tử không chỉ là một danh sách liên kết. Nó là một vật trong không gian, và hai nguyên tử có thể ngồi cạnh nhau mà trên giấy chẳng mấy liên quan đến nhau. Có nhân chứng nào thấy được *điều đó* không?

## Một láng giềng to tiếng hơn {#sec:noe-louder}

Có một nhân chứng, và người ấy làm việc như sau. Bạn đo phổ proton. Rồi bạn đo lại, và trong lúc đo bạn bắt đúng một tín hiệu phải im lặng. Một sóng radio yếu có đúng tần số của tín hiệu ấy làm được việc này. Nó lay các proton của riêng loại này lâu đến mức chúng không còn cho tín hiệu nữa.

Bây giờ bạn so hai tờ phổ. Tín hiệu bị bắt im lặng đã biến mất. Điều đó thì đã dự đoán được. Nhưng một tín hiệu khác đã *cao lên* vài phần trăm. Và nó thuộc về một nguyên tử hydrogen ngồi gần nguyên tử im lặng trong không gian.

::: figure fig:noe-three-views {fig=a2-11-three-views-near width=1}
Hiệu ứng này trong ba cách nhìn. Bạn thấy một tín hiệu biến mất và một tín hiệu khác cao lên. Trong phân tử, hai nguyên tử hydrogen ở gần nhau. Bạn viết ra hiệu ứng giảm nhanh thế nào theo khoảng cách giữa chúng. Hình vẽ minh hoạ; các chiều cao là tự đặt.
:::

::: definition def:noe-nuclear-overhauser-effect (Hiệu ứng Overhauser hạt nhân) {lean="none: tên gọi của một điều quan sát được, không có gì để chứng minh"}
**Hiệu ứng Overhauser hạt nhân**, viết tắt là NOE, là sự thay đổi diện tích của một tín hiệu khi các proton của một tín hiệu khác bị xáo động. Nó truyền từ hạt nhân này sang hạt nhân kia qua không gian, chứ không đi dọc theo các liên kết.
:::

Vì sao có hiệu ứng ấy? Mỗi proton là một nam châm nhỏ. Trong chất lỏng, phân tử lộn nhào, nên mỗi proton cảm thấy trường của láng giềng thay đổi không ngừng, hàng triệu lần trong một mili giây. Qua cái trường run rẩy ấy, hai proton trao cho nhau một phần trật tự của mình. Khi bạn xáo động một proton, proton kia nhận ra. Vì sao điều này làm tín hiệu cao lên chứ không thấp xuống thì là một câu chuyện dài hơn, và tập P15 kể chuyện đó.

Phần được thêm nhiều nhất là một nửa. Khi hai proton chỉ có nhau và phân tử nhỏ, tín hiệu thứ hai tăng được nhiều nhất là 50 phần trăm [@wikipedianoe2026]. Trong một phân tử thật còn có những láng giềng khác và những xáo động khác, nên chỉ được vài phần trăm.

Hiệu ứng này mang tên Albert Overhauser, người đã tiên đoán năm 1953 một điều tương tự cho các electron và hạt nhân của một kim loại. Năm 1965, Frank Anet và Anthony Bourn dùng nó cho một câu hỏi giống câu hỏi của ta [@anet1965; @wikipedianoe2026]. Hãy nhìn một trong các chất của họ, 3-methylbut-2-enoic acid. Nó có hai nhóm $\ce{CH3}$ trên cùng một nguyên tử carbon. Một nhóm ở cùng phía với nguyên tử hydrogen duy nhất của liên kết đôi, và nhóm kia ở phía của nhóm acid. Phổ proton cho thấy hai vạch của hai nhóm này, và không cái lược nào nói vạch nào là nhóm nào. Thế nhưng nhóm thứ nhất cách nguyên tử hydrogen ấy 2,3 Å, còn nhóm thứ hai cách 3,8 Å (tính từ một mô hình). Hãy bắt lần lượt từng vạch im lặng, và xem lúc nào nguyên tử hydrogen cao lên.

## Luỹ thừa bậc sáu {#sec:noe-sixth}

Gần là gần đến đâu? Hiệu ứng yếu đi theo khoảng cách, và nó yếu đi nhanh hơn mọi thứ bạn biết trong đời thường. Với hai proton cách nhau một khoảng $r$, hiệu ứng bắt đầu tăng với tốc độ

<!-- chb:allow N007 a proportion between a rate of growth and a distance, not an energy -->
$$\text{tốc độ} \propto \frac{1}{r^6}.$$ {#eq:noe-sixth}

Đó là quy tắc cho khoảnh khắc đầu tiên sau khi xáo động [@wikipedianoe2026]. Hãy đọc xem nó làm gì. Khi khoảng cách gấp hai lần, tốc độ nhỏ đi $2^6 = 64$ lần. Ánh sáng của một ngọn đèn trên cùng quãng đường ấy chỉ yếu đi bốn lần.

Để dùng quy tắc này làm thước, bạn không cần hằng số đứng trước. Bạn cần *một* cặp trong cùng phân tử mà bạn biết khoảng cách. Khi ấy

$$\frac{\text{hiệu ứng của cặp}}{\text{hiệu ứng của cặp đã biết}} = \left(\frac{r_\text{đã biết}}{r}\right)^6.$$ {#eq:noe-ruler}

Hai nguyên tử hydrogen sát bên nhau trên một vòng benzene là một cặp đã biết rất tốt. Trong mô hình của carvacrol, chúng cách nhau 2,45 Å, và vòng giữ chúng ở đó.

::: example ex:noe-ruler (Một cái thước có vách đá)
*Câu hỏi.* Hai proton cách nhau 2,0 Å, và ta cho hiệu ứng của chúng độ lớn 100. Còn lại bao nhiêu ở 2,5; 3; 4 và 5 Å?

*Tính.* Với $(2{,}0/r)^6$:

- 2,5 Å: $0{,}800^6 = 0{,}262$, vậy là 26;
- 3,0 Å: $0{,}667^6 = 0{,}088$, vậy là 8,8;
- 4,0 Å: $0{,}500^6 = 0{,}0156$, vậy là 1,6;
- 5,0 Å: $0{,}400^6 = 0{,}0041$, vậy là 0,4.

*Đọc.* Từ 2 đến 3 Å đã mất hơn chín phần mười. Quá 4 Å thì hầu như không còn gì, và ở 5 Å một tờ phổ thật thường chỉ có nhiễu.

*Kiểm tra.* Từ 2,5 đến 5,0 Å khoảng cách gấp đôi, nên hiệu ứng phải giảm 64 lần. $26{,}2/64 = 0{,}41$. Đúng.
:::

::: figure fig:noe-sixth {fig=a2-11-sixth-power width=1}
Hiệu ứng theo khoảng cách, với 100 ở 2 Å. Tính bằng $1/r^6$. Bốn điểm là các điểm của @ex:noe-ruler.
:::

::: figure fig:noe-slider {fig=a2-11-distance-slider width=1 interactive=distance-slider}
Hãy kéo hai proton ra xa nhau. Các cột cho thấy hiệu ứng còn lại bao nhiêu. Trên màn hình, bạn tự dời proton thứ hai, và một cột thứ hai cho thấy ánh sáng của một ngọn đèn trên cùng quãng đường ấy.
:::

Vách đá này có mặt tốt. Khi bạn *thấy* một hiệu ứng, bạn biết được nhiều: hai proton ở gần nhau, trong vòng chừng 4 Å. Khi làm việc với protein, người ta xếp các hiệu ứng thành mạnh, trung bình và yếu, và đọc chúng là "không quá" 2,5; 3,5 và 5,0 Å [@wikipedianoe2026]. Không ai đọc chữ số thập phân thứ hai.

Vách đá còn tha thứ cho bạn một phép đo kém. Nếu bạn đo hiệu ứng sai đi một phần ba thì khoảng cách sai theo căn bậc sáu của nó, và đó chỉ là khoảng 5 phần trăm. (Hãy lấy căn bậc sáu của 1,33. Nó là 1,049.)

## Bốn liên kết, mà vẫn gần {#sec:noe-four-bonds}

::: figure fig:noe-near {fig=a2-11-near-without-a-bond width=1}
Mô hình của carvacrol. Nguyên tử hydrogen ở giữa nhóm propan-2-yl và nguyên tử hydrogen b của vòng cách nhau 2,3 Å. Đi dọc theo các liên kết thì giữa chúng có bốn bước. Mô hình này do tính toán mà có; nó không phải là một phép đo.
:::

Trong @fig:noe-near, hai nguyên tử hydrogen được đánh dấu cách nhau bốn liên kết, và chúng không gây ra cái lược nào ở nhau. Thế nhưng trong không gian chúng gần như chạm nhau.

Đây là vài cặp trong cùng mô hình ấy. Hãy đếm liên kết và so các khoảng cách.

| Cặp trong carvacrol | Số liên kết ở giữa | Khoảng cách, Å | Hiệu ứng, với 100 cho a và b |
| --- | --- | --- | --- |
| a và b, sát bên nhau trên vòng | 3 | 2,45 | 100 |
| OH và hydrogen c của vòng | 4 | 2,21 | 186 |
| CH của propan-2-yl và b | 4 | 2,31 | 142 |
| CH của propan-2-yl và c | 4 | 3,81 | 7 |
| b và c, meta trên vòng | 4 | 4,31 | 3 |
| a và c, para trên vòng | 5 | 4,96 | 1,5 |

Bốn cặp có bốn liên kết, mà khoảng cách đi từ 2,2 đến 4,3 Å. Ở đây số liên kết không cho bạn biết gì. Cột cuối được tính bằng @eq:noe-ruler, như thể mỗi cặp không có láng giềng nào khác.

## Những thứ xoay được {#sec:noe-turn}

Cái bảng có một lỗi. Nó lấy từ *một* mô hình, mà phân tử thì không đứng yên. Vòng thì cứng, nhưng nhóm OH xoay quanh liên kết của nó, và nhóm $\ce{CH3}$ cùng nhóm propan-2-yl cũng vậy.

::: figure fig:noe-turn {fig=a2-11-turn-and-measure width=1 interactive=turn-and-measure}
Nhóm OH của carvacrol ở hai tư thế. Quay về một phía, nó cách nguyên tử hydrogen c 2,2 Å. Quay về phía kia, nó cách nguyên tử hydrogen gần nhất của nhóm $\ce{CH3}$ 2,1 Å. Trên màn hình, bạn xoay nó, và các khoảng cách chạy theo. Tính từ một mô hình.
:::

Trong @fig:noe-turn, nguyên tử hydrogen của OH cách c 2,2 Å khi quay về phía c, và 3,6 Å khi quay đi. Một phân tử thật làm cả hai, hàng tỉ lần trong một giây. NOE cho thấy gì?

Nó cho thấy một giá trị trung bình, nhưng là một trung bình lạ. Do luỹ thừa bậc sáu, những lúc ở gần tính nặng hơn nhiều so với những lúc ở xa. Nếu một proton dành nửa thời gian ở 2,5 Å và nửa thời gian ở 4,0 Å thì trung bình thường là 3,25 Å. Hiệu ứng lại trả lời như thể khoảng cách là 2,8 Å. (Bạn tính được điều này ở @exr:noe-mean.) Vậy một hiệu ứng không nói "chúng ở gần nhau". Nó nói "chúng *đủ thường xuyên* ở gần nhau".

## Một hiệu ứng vắng mặt đáng giá bao nhiêu {#sec:noe-missing}

Bạn bắt một tín hiệu im lặng, và một tín hiệu khác không cao lên. Vậy hai bên ở xa nhau. Có phải thế không?

Hoàn toàn không, hay nói đúng hơn là chưa. Một hiệu ứng có thể vắng mặt vì ít nhất năm lí do, và chỉ lí do đầu tiên nói về khoảng cách.

- Các proton ở xa nhau, hơn khoảng 4 Å.
- Chúng ở gần, nhưng hiệu ứng chỉ là một phần trăm nhỏ, và nó lẫn mất trong nhiễu (@fig:noe-ruler-noise).
- Phân tử có cỡ không thuận. Với những phân tử nhỏ trong một chất lỏng loãng, hiệu ứng làm tín hiệu cao lên. Với những phân tử lớn và chậm, nó làm tín hiệu thấp xuống. Ở khoảng giữa, với thứ gì đó cỡ một mẩu protein nhỏ, nó đi qua *số 0*, và hai proton chạm nhau cũng không có hiệu ứng nào.
- Có thứ khác xáo động proton ấy nhiều hơn láng giềng của nó. Oxygen của không khí hoà tan trong ống là đủ để che một hiệu ứng yếu [@wikipedianoe2026].
- Proton ấy có một bạn cặp khác gần hơn nhiều, hoặc nó nhảy đi sang phân tử khác, như proton của một OH có thể làm.

::: figure fig:noe-ruler-noise {fig=a2-11-ruler-with-noise width=1}
Vẫn đường cong lúc trước, với độ phân tán của một tờ phổ. Ở đâu đó giữa 3 và 4 Å, các điểm chìm vào nhiễu. Từ đó trở đi "không có hiệu ứng" và "có hiệu ứng nhỏ" trông như nhau. Mô phỏng, với độ phân tán 3 trên thang của chúng tôi.
:::

Vậy NOE là một nhân chứng chỉ nói một chiều. *Một hiệu ứng có mặt* gạch bỏ mọi nghi phạm mà trong đó hai proton ở xa nhau. *Một hiệu ứng vắng mặt* không gạch bỏ ai. Nếu bạn muốn dùng nó, hãy dùng như một phép so sánh: trong cùng ống ấy, cùng lúc ấy, một cặp khác cùng loại cho hiệu ứng rõ, còn cặp này không cho gì. Khi ấy nó là một gợi ý. Nó vẫn chưa phải là một kết luận.

## Nó sẽ nói gì về cái lọ của ta? {#sec:noe-prediction}

Giả sử bạn có cái ống chứa chất của ta và một giờ bên máy. Bạn sẽ bắt tín hiệu nào im lặng?

Nhóm $\ce{CH3}$ trên vòng, vạch f. Hãy nhìn các đỉnh trống bên cạnh nó, vì nguyên tử hydrogen ở đó chỉ cách nguyên tử hydrogen gần nhất của nó 2,4 Å.

| Nghi phạm | Bên cạnh nhóm $\ce{CH3}$ có | Vậy tín hiệu nào của vòng cao lên |
| --- | --- | --- |
| 6, carvacrol | OH và một CH | một, vạch đôi a |
| 5, thymol | hai CH | hai, một vạch đôi và nguyên tử đứng một mình |
| 8 | OH và một CH | một, nguyên tử đứng một mình |

Ba nghi phạm, ba câu trả lời khác nhau, và không cần đến nguyên tử carbon nào. Vậy NOE đã có thể làm thay việc của bản đồ HMBC, trong một thí nghiệm ngắn.

Có một điều ta phải nói thật. *Đây là một dự đoán.* Bản ghi của chất này không có NOE, và chúng tôi không tìm thấy số đo nào mở cho mọi người. Cái bảng nói ta sẽ tìm điều gì. Nó không phải là manh mối trong vụ này, và nó không gạch bỏ ai chừng nào chưa có người đo.

Khi muốn xét nhiều proton cùng một lúc thì có một tấm bản đồ, gọi là NOESY. Nó trông như bản đồ COSY và được đọc như bản đồ COSY, nhưng ở đây một đốm có nghĩa là "gần nhau trong không gian" chứ không phải "có tương tác". Nếu bạn đặt hai tấm bản đồ cạnh nhau, những đốm chỉ có ở tấm NOESY là những đốm đáng chú ý. Đó là những cặp mà tờ giấy không cho thấy.

::: figure fig:noe-check-pairs {fig=a2-11-check-noe width=1}
Cho @chk:noe-pairs. 1-Methyl-4-(propan-2-yl)benzene, với bốn cặp được đánh dấu.
:::

::: check chk:noe-pairs
@fig:noe-check-pairs có một phân tử với bốn cặp nguyên tử hydrogen được đánh dấu: P, Q, R và S.

1. Hãy xếp chúng theo số liên kết ở giữa.
2. Hãy xếp chúng theo khoảng cách trong không gian, bằng mắt.
3. Với những cặp nào bạn dự đoán có hiệu ứng rõ?
4. Với cặp S bạn không thấy gì. Bạn viết gì vào bản báo cáo?
:::
