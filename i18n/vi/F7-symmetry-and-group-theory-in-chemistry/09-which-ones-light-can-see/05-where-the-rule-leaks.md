---
title: Quy tắc rò ở đâu
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/05-where-the-rule-leaks.md
source_hash: bd010cee
translator: agent:vi-2026-12
reviewed_by: ""
---

Số 0 chính xác với phân tử trong hình vẽ của ta: ở xa mọi phân tử khác, cứng, và mỗi lần chỉ đi một bước. Một mẫu thật không phải lúc nào cũng dễ chịu như thế. Đây là những lí do thường gặp khiến một phổ cho thấy nhiều dải hơn bạn đã đếm, hoặc ít hơn. Khi phép đếm và phổ không khớp nhau, hãy đi qua các lí do này trước khi vứt bỏ hình dạng.

## Hai dải trông như một {#sec:see-one-broad}

Dụng cụ không vẽ một vạch ở một chỗ. Nó vẽ một quả đồi có bề rộng. Mẫu cũng góp thêm bề rộng của nó, và bột thì góp nhiều hơn chất khí. Khi hai dải nằm gần nhau hơn khoảng một bề rộng của chúng, hai quả đồi nhập làm một. Hãy thử trong @fig:see-one-broad.

::: figure fig:see-one-broad {fig=f7-09-one-broad-band width=1 interactive=one-broad-band}
Hai dải cao bằng nhau, cách nhau 6 cm⁻¹, như dụng cụ vẽ ra. Hãy làm các quả đồi rộng thêm, và thung lũng ở giữa sẽ đầy dần.
:::

Rộng bao nhiêu là quá rộng? Với hai quả đồi bằng nhau có hình quả chuông, thung lũng biến mất khi bề rộng ở nửa chiều cao bằng 1,18 lần khoảng cách. Hai dải của phức chất cis trong @ex:see-two-chlorides cách nhau 6 cm⁻¹. Bề rộng 7,1 cm⁻¹ là đủ để che mất một dải. Ở đây chẳng có gì rò cả. Cả hai dải đều có mặt. Chỉ có mắt bạn đếm được một.

## Hai bước cùng một lúc {#sec:see-two-steps}

Quy tắc của ta nói về *một* bước. Một phân tử cũng có thể đi hai bước cùng một lúc, hai bước của cùng một dao động (một [[overtone>|dải hoạ âm]]) hoặc mỗi dao động trong hai dao động một bước. Những dải như thế thường yếu. Nhưng chúng có hàng riêng, và đó không phải là hàng của từng bước đơn. Bạn tìm hàng ấy bằng phép nhân. Trong carbon dioxide, mỗi bước của dao động uốn mang chữ u. Hai bước thì cho u nhân u, tức là g. Vậy bước đôi của dao động uốn không lấy được ánh sáng hồng ngoại, dù bước đơn lấy được. Nó có thể hiện ra trong ánh sáng Raman.

Hãy đổi điều này thành một lời nhắc: một dải yếu ở nơi đáng lẽ không có dao động cơ bản nào có thể là một bước đôi. Hãy cộng chỗ của các dải mạnh theo từng cặp và xem có tổng nào khớp không.

## Hai mức gặp nhau {#sec:see-meet}

Bây giờ đến hai vạch của carbon dioxide trong ánh sáng Raman. Ta đếm được một dao động mang chữ g. Dụng cụ cho thấy hai vạch mạnh, ở 1285 và 1388 cm⁻¹. Trông như phép đếm đã sai hẳn.

::: proposition prop:see-same-row-may-mix (Cùng hàng thì có thể trộn) {lean="none: suy ra từ mệnh đề đầu tiên của chương này; sẽ nối với Lean sau"}
Hai trạng thái của một phân tử chỉ có thể trộn với nhau nếu chúng có cùng một hàng. Nếu hàng khác nhau thì tích phân nối chúng bằng 0. Nếu cùng hàng thì chúng có thể trộn, và năng lượng của chúng càng gần nhau thì chúng trộn càng nhiều.
:::

Vì sao điều này suy ra từ câu của ta? Cái trộn hai trạng thái cũng là một tích phân có ba thừa số: trạng thái này, năng lượng của phân tử, trạng thái kia. Không phép nào làm thay đổi năng lượng của phân tử. Vậy thừa số ở giữa có hàng toàn số 1, và hai thừa số kia phải có cùng một hàng.

::: example ex:see-fermi-pair (Một dao động kéo dãn, hai vạch)
*Ai có cùng hàng?* Dao động kéo dãn đối xứng có hàng toàn số 1 và nằm ở 1333 cm⁻¹. Bước đôi của dao động uốn nằm gần $2 \times 667 = 1334$ cm⁻¹. Hàng của nó đến từ tích của dao động uốn với chính nó, và tích này chứa hàng toàn số 1 (lúc nào cũng vậy, như bạn đã biết từ @sec:see-three). Vậy một phần của bước đôi có cùng hàng với dao động kéo dãn.

*Chúng được phép trộn, và chúng nằm gần như cùng một độ cao.* Tập F1 đã tính điều xảy ra tiếp theo (@ex:eig-fermi): hai mức gần như cùng độ cao mà nối với nhau thì tách xa nhau, một lên một xuống, và mỗi mức là khoảng một nửa kéo dãn, một nửa uốn đôi.

*So sánh.* Hai vạch nằm ở 1285,40 và 1388,15 cm⁻¹ [@nistco2vib2026]. Điểm giữa của chúng là 1336,8, gần cả hai chỗ ban đầu. Khoảng cách giữa chúng là 102,75 cm⁻¹, và phần nối bằng một nửa số ấy, khoảng 51 cm⁻¹.

*Phép đếm có sai không?* Không. Nó đếm những dao động đi một bước, và chỉ có một dao động như thế mang chữ g. Vạch thứ hai là một bước đôi đã mượn một nửa của dao động kéo dãn, và mượn luôn một nửa độ mạnh của nó. Hàng cho ta biết điều này *có thể* xảy ra. Còn việc hai mức nằm gần nhau đến thế là chuyện tình cờ của carbon dioxide, và không bảng đặc biểu nào nói trước được.
:::

::: figure fig:see-overtone {fig=f7-09-overtone-meets-a-stretch width=1}
Các mức của carbon dioxide trước và sau khi trộn. Nếu đứng riêng, chúng nằm cách nhau vài cm⁻¹. Đi với nhau, chúng cách nhau 103 cm⁻¹.
:::

## Hàng xóm {#sec:see-neighbour}

Hình dạng lúc nghỉ là của một phân tử không có hàng xóm. Trong tinh thể thì nó có hàng xóm, và chúng đẩy từ mọi phía. Nếu một phân tử có tâm nằm ở một nơi không có tâm thì những gì ở quanh làm nó méo đi một chút. Những phép mà hàng xóm không có thì mất, và số 0 mất theo (@fig:see-neighbour). Các dải bị cấm hiện ra, phần lớn là yếu. Benzene là một ví dụ hay. Dao động của nó ở 975 cm⁻¹ có một hàng mà ánh sáng không dùng được. Nhưng trong benzene *lỏng* có một dải hồng ngoại yếu ở chỗ này [@shimanouchi1972]. Cũng có chiều khác: hai phân tử trong một ô của tinh thể có thể rung cùng nhau hoặc ngược nhau, và một dải thành hai.

::: figure fig:see-neighbour {fig=f7-09-neighbour-breaks-the-rule width=1}
Một phân tử có tâm, khi đứng riêng và khi ở giữa những hàng xóm không có tâm. Điều đáng kể là đối xứng của chỗ mà nó nằm.
:::

Cả nitơ cũng chịu thua. Trong một ống không khí trên bàn, bạn không thấy gì. Nhưng trong khí nitơ ở áp suất cao và trong nitơ lỏng thì có một dải ở 2331 cm⁻¹ [@lofthus1977]. Các phân tử va vào nhau thường xuyên đến nỗi lúc nào cũng có vài phân tử đang bị va. Trong khi hai phân tử chạm nhau, đám mây của mỗi phân tử bị ép về một bên. Trong khoảng thời gian ngắn ấy có một lưỡng cực nhỏ, và nó thay đổi theo dao động. Cái tâm mà mỗi phân tử vốn có thì cả cặp lại không có.

Một nguyên tử loại khác cũng có thể lấy mất cái tâm. Có những phân tử carbon dioxide hiếm mang hai loại oxygen khác nhau, một nhẹ một nặng. Ở đó hai đầu không còn như nhau. Phép nghịch đảo không đưa phân tử về chính nó, và dao động kéo dãn ở 1333 không còn bị cấm. Vậy nó mạnh bao nhiêu? Đến giờ bạn đã biết: về chuyện này, cái bảng im lặng.

## Không thấy {#sec:see-not-seen}

Phân tử trong chất khí còn làm một việc nữa: chúng vừa rung vừa quay. Chuyển động quay có thể chuyển một chút độ mạnh của một dao động được phép cho một dao động bị cấm. Methane có một dao động thuộc hàng $\mathrm{E}$ gần 1534 cm⁻¹, mà đáng lẽ vùng hồng ngoại không thấy. Người ta vẫn thấy nó, vì nó mượn theo cách này từ dao động bên cạnh ở 1306 [@shimanouchi1972]. Tập P5 nói về các chuyển động quay.

Hãy gộp tất cả lại: hai dải gần nhau, hai bước, hai mức gặp nhau, hàng xóm, một nguyên tử loại khác, và chuyển động quay. Phần lớn chúng đem lại *nhiều* dải hơn bạn đã đếm. Chỉ điều đầu tiên làm bớt đi. Còn một lí do nữa làm bớt dải, và đó là lí do hay gặp nhất. Dải ấy được phép và yếu.

Vậy hai lời báo của một dụng cụ không nặng như nhau. "Có một dải ở chỗ này" là một sự thật về phân tử, sau khi bạn đã kiểm tra rằng không có gì khác trong mẫu tạo ra nó. "Không có dải nào ở chỗ này" là một sự thật về phân tử *và* về dụng cụ, bề dày của lớp chất, bề rộng của dải và lòng kiên nhẫn của người đo. Tập A2 đã cho bạn một câu hỏi để dùng ở đây: nếu có mặt thì dải ấy có mạnh không (@sec:ifr-silence)? Đối xứng vừa cho bạn trường hợp duy nhất có câu trả lời là một tiếng không dứt khoát.

Quy tắc rò có thường không? Chúng tôi đã đi qua chín phân tử của bảng cũ, từ nước đến benzene, và so từng chỗ với các hàng. Quy tắc *cấm* 68 ô, 38 trong vùng hồng ngoại và 30 trong ánh sáng Raman. Trong 68 ô này, tám ô vẫn có dải: một của methane và bảy của benzene. Cả bảy đều được đo trong chất lỏng hoặc chất rắn, và những dải có ghi độ mạnh thì đều yếu hoặc rất yếu. Quy tắc *cho phép* 84 ô. Mười ô trong số đó không có giá trị trong bảng. Vậy dải bị cấm mà vẫn có thì hiếm, và lần nào cũng có sẵn một lí do đáng tin. Dải được phép mà vắng mặt thì cũng nhiều ngang như thế.

Đừng coi phép đếm này là một phép thử khách quan. Những người lập bảng đã dùng chính quy tắc ấy để gán hàng cho từng dải.

::: check chk:see-leaks
1. Một phức chất trans có tâm cho thấy một dải thứ hai yếu trong phổ hồng ngoại của bột tinh thể, còn trong dung dịch thì không. Trước hết bạn nghĩ đến điều gì?
2. Bước đôi của một dao động trong phân tử có tâm: nó có bao giờ lấy được ánh sáng hồng ngoại không? Còn một bước của dao động u cùng một bước của dao động g thì sao?
3. Hai dao động của nước có hàng $\mathrm{A_1}$, ở 1595 và 3657 cm⁻¹. Vì sao ta không nghe nói đến một cặp như cặp của carbon dioxide?
4. Một dụng cụ vẽ những quả đồi rộng 4 cm⁻¹. Nó có cho thấy hai dải của phức chất, ở 344 và 339 cm⁻¹, tách khỏi nhau không?
:::
