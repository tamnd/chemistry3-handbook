---
title: Không có gương mà cũng không có tay
source: content/F7-symmetry-and-group-theory-in-chemistry/03-what-symmetry-forbids-at-once/03-no-mirror-and-no-hand.md
source_hash: a1ca0231
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương, bạn được hỏi một phân tử không có mặt phẳng gương có bắt buộc phải khác ảnh của nó trong gương không. Phần lớn trường hợp thì có. Mục này cho bạn thấy một vật mà câu trả lời là không. Bạn có thể tự làm nó từ một tờ giấy.

## Bốn cánh giấy {#sec:fbd-four-flaps}

Bạn đã biết tờ giấy bốn cánh từ @sec:kal-s4. Đó là một hình vuông, mỗi cạnh có một cánh hẹp. Mỗi cánh nằm ở đầu bên phải của cạnh mình, khi bạn nhìn cạnh ấy từ ngoài vào. Các cánh được gấp lên, xuống, lên, xuống.

Hãy tìm một cái gương. Gương dựng đứng, đi qua điểm giữa của hai cạnh thì sao? Nó sẽ đưa một cánh từ đầu bên phải sang đầu bên trái của cạnh. Ở đầu bên trái không có cánh nào. Gương đi qua hai góc thì sao? Nó sẽ đưa một cánh gấp lên đến cạnh có cánh gấp xuống. Còn chính mặt phẳng tờ giấy? Nó sẽ biến mọi cánh lên thành cánh xuống, ở đúng những chỗ cũ. Vậy là không có gương. Cũng không có tâm: phép nghịch đảo sẽ đưa một cánh lên sang cạnh đối diện và đặt nó ở phía dưới. Nhưng cánh ở cạnh đối diện lại là một cánh lên.

::: figure fig:fbd-flaps {fig=f7-03-four-flaps-model width=1 interactive=four-flaps-model}
Tờ giấy bốn cánh, thử với ba gương và với phép nghịch đảo. Trong mỗi hình, những cánh vẽ nét đứt cho thấy phép thử sẽ đặt các cánh vào đâu. Không phép thử nào trong bốn phép cho lại đúng tờ giấy.
:::

Nhìn nhanh thì bạn nói: không gương, không tâm, vậy nó có tay. Đừng tin cái nhìn nhanh ấy. Hãy làm ra ảnh trong gương rồi xem.

Hãy nghĩ đến một cái gương nằm phẳng bên dưới tờ giấy. Trong ảnh, mỗi cánh lên đã thành cánh xuống. Thứ tự bây giờ là xuống, lên, xuống, lên, và cánh nào cũng vẫn nằm ở đầu bên phải của cạnh mình. Hãy quay ảnh này 90° quanh trục thẳng đứng. Thứ tự lại là lên, xuống, lên, xuống. Ảnh phủ kín tờ giấy.

::: figure fig:fbd-s4 {fig=f7-03-s4-covers-itself width=1 interactive=s4-covers-itself}
Bên trái là tờ giấy, ở giữa là ảnh của nó trong cái gương nằm phẳng, bên phải là ảnh ấy sau khi quay một phần tư vòng. Hình cuối và hình đầu là cùng một vật ở cùng một vị trí.
:::

Ta có thể kiểm tra bằng số. Lấy tâm hình vuông làm gốc toạ độ, và đo bằng nửa cạnh của nó. Điểm giữa của bốn mép tự do nằm ở
$$ (1\text{;}\ \qty{0.7}{}\text{;}\ h),\quad (-\qty{0.7}{}\text{;}\ 1\text{;}\ -h),\quad (-1\text{;}\ -\qty{0.7}{}\text{;}\ h),\quad (\qty{0.7}{}\text{;}\ -1\text{;}\ -h). $$
Cái gương nằm phẳng đổi dấu của $z$. Phép quay một phần tư vòng đổi $(x,\ y)$ thành $(-y,\ x)$. Hãy đi theo điểm thứ nhất: $(1;\ 0{,}7;\ h)$ đi đến $(1;\ 0{,}7;\ -h)$, rồi đến $(-0{,}7;\ 1;\ -h)$. Đó là điểm thứ hai. Điểm thứ hai đi đến $(-0{,}7;\ 1;\ h)$, rồi đến $(-1;\ -0{,}7;\ h)$, tức là điểm thứ ba. Điểm thứ ba đến điểm thứ tư, và điểm thứ tư đến điểm thứ nhất. Cả bốn chỗ lại đầy.

Vậy danh sách là $E$, $S_4$, $C_2$ và $S_4$ làm ba lần. Ô là $\mathrm{S_4}$. Nó có những phép có soi gương, và theo @der:fbd-hand tờ giấy không có tay. Chẳng cần đến một tấm gương nào.

## Có phân tử nào như thế không? {#sec:fbd-real-s4}

Có vẻ như tự nhiên ít dùng ô này, nhưng các nhà hoá học đã cố ý làm ra những phân tử như thế. Năm 1955, McCasland và Proskow công bố một hợp chất mà phân tử của nó phủ kín ảnh của mình trong gương, nhưng không có mặt phẳng đối xứng và không có tâm đối xứng. Tên bài báo của họ nói đúng điều ấy [@mccasland1955]. Bài thứ hai về chất này ra năm 1956 [@mccasland1956]. Chúng tôi mới chỉ đọc tên hai bài.

Sao lại có người chịu khó như vậy? Giả sử bạn tin câu này: *không mặt phẳng, không tâm, vậy có hai dạng*. Một nghìn phân tử khớp với câu ấy cũng không chứng minh được nó. Chỉ một cái chai cho kết quả ngược lại là nó hết đúng. Vì thế đây là một cách hay để thử một quy tắc: hãy tìm đúng cái ví dụ mà theo quy tắc thì không được phép có.

Bạn có thể tự vẽ một phân tử loại này. Hãy lấy vòng cyclooctatetraene, $\ce{C8H8}$. Vòng này không phẳng. Nó có hình một cái chậu, với ô $\mathrm{D_{2d}}$, đúng ô của allene. Bây giờ cứ cách một nguyên tử hydrogen lại thay một nguyên tử bằng fluorine. Mỗi gương của cái chậu đi qua điểm giữa của hai liên kết đôi đối diện. Nó đưa một F đến chỗ một H, nên nó mất. Các phép quay nửa vòng quanh trục ngang cũng mất. $S_4$ đưa nguyên tử carbon thứ nhất đến chỗ nguyên tử thứ ba, nguyên tử thứ ba đến chỗ thứ năm, cứ thế mãi, lần nào cũng F đến F. Phép này ở lại.

Vật nào có $S_4$ cũng ghép từ những mảnh lên và xuống phải không? Theo một nghĩa nào đó thì đúng. Hãy đi vòng quanh trục, và mỗi mảnh là ảnh trong gương của mảnh trước nó: trái, phải, trái, phải. Đó là bí mật của bốn cánh giấy. Cả vật không có tay vì những cái tay của nó triệt tiêu nhau từng đôi. Một bài tập ở cuối chương sẽ hỏi thêm.

## Phép thử nào mới đúng? {#sec:fbd-tests}

::: figure fig:fbd-tests {fig=f7-03-test-by-mirror-fails width=1}
Bốn phép thử xem một vật có tay không, và vật làm cho từng phép thử sai. Chỉ phép thử cuối không có vật nào như thế.
:::

Người ta dùng ba phép thử, và phép nào cũng nhanh hơn phép thử đầy đủ.

*"Hãy tìm một nguyên tử mang bốn nhóm khác nhau."* Phép thử này sai theo cả hai chiều. Penta-2,3-diene không có nguyên tử nào như thế mà có tay. Dạng *meso* của tartaric acid có hai nguyên tử như thế mà không có tay (@sec:han-meso).

*"Hãy tìm một cái gương."* Nếu tìm được thì xong: không có tay (@der:mir-plane). Nếu không tìm được thì bạn chưa biết gì cả. Bốn cánh giấy không có gương, và một phân tử chỉ có tâm cũng không có gương.

*"Hãy tìm một cái gương hoặc một cái tâm."* Phép thử này chỉ sai ở các ô $\mathrm{S_4}$, $\mathrm{S_8}$ và những ô cùng kiểu. Có thể bạn làm việc nhiều năm mà không gặp ô nào như thế. Nhưng bây giờ bạn biết lỗ hổng ở đâu.

*"Hãy tìm bất cứ phép có soi gương nào."* Đây là phép thử đầy đủ. Theo @der:fbd-hand, nó không thể sai.

Ba phép thử đầu dùng tốt khi cần nhìn nhanh. Khi câu trả lời là quan trọng, hãy lấy phép thử đầy đủ.

::: figure fig:fbd-s4-or-not {fig=f7-03-check-s4-or-not width=1}
Cho phần tự kiểm tra: ba tờ giấy vuông, mỗi tờ có bốn cánh, nhìn từ trên. Dấu cộng là cánh gấp lên, dấu trừ là cánh gấp xuống.
:::

::: check chk:s4-or-not
1. Trong @fig:fbd-s4-or-not, tờ nào có $S_4$ mà không có gương? Tờ nào có tay? Tờ nào có gương?
2. Với tờ có tay: ảnh của nó trong gương trông thế nào, và vì sao không phép quay nào giúp được?
3. Một người bạn nói: "Tôi đã nhìn phân tử này mười phút mà không thấy gương nào, nên tôi cần hai cái chai, một chai cho dạng trái và một chai cho dạng phải." Bạn sẽ hỏi lại câu gì?
:::
