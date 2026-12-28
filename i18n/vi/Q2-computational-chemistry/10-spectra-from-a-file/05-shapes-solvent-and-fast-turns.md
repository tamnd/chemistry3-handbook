---
title: Hình dạng, dung môi và những cú quay nhanh
source: content/Q2-computational-chemistry/10-spectra-from-a-file/05-shapes-solvent-and-fast-turns.md
source_hash: "c8ada3c7"
translator: agent:vi-2026-12
reviewed_by: ""
---

Tệp của ethanol có chín độ chắn, mỗi nguyên tử một con số. Sáu trong số đó là của hydrogen. Trong một thiết bị, ethanol có ba loại proton. Ba con số kia đi đâu?

## Ba proton, một vạch {#sec:irn-methyl}

Hãy nhìn nhóm CH₃ trong dạng anti của ethanol. Một proton của nó chỉ ra xa nguyên tử oxygen, còn hai proton kia đứng ở hai bên. Đó là hai chỗ khác nhau trong phân tử, nên một tệp có hai độ chắn khác nhau cho chúng. Phổ tính được của một phân tử cứng sẽ có hai vạch cho nhóm này. (Các con số của chính chúng tôi cho chúng còn chưa đến, @rem:irn-shifts-to-come.)

Thiết bị thì có một vạch ở 1,25 ppm [@fulmer2010]. Nhóm này quay quanh liên kết của nó hàng tỉ lần trong một giây (@sec:cnm-turning), và thiết bị lắng nghe lâu hơn một lần quay rất nhiều. Trong thời gian ấy, proton nào cũng đã ở qua mọi chỗ, và cả ba đều cảm thấy cùng một giá trị trung bình.

::: law law:irn-fast-mean (Những hạt nhân đổi chỗ cho nhau) {evidence=xp:irn-one-methyl-line lean="none: nó nói khi nào một thiết bị thấy một giá trị trung bình"}
Nếu các hạt nhân đổi chỗ cho nhau nhanh hơn nhiều so với khoảng cách giữa các vạch của chúng tính bằng héc, thiết bị cho thấy một vạch, ở chỗ trung bình. Vậy hãy lấy trung bình của các *độ chắn*, mỗi độ chắn nhân với phần thời gian mà một hạt nhân ở tại chỗ ấy.
:::

::: experiment xp:irn-one-methyl-line (Một vạch cho ba proton)
Trong các bảng của Fulmer và các đồng tác giả [@fulmer2010], nhóm CH₃ của ethanol có một độ chuyển dịch duy nhất trong mỗi dung môi, 1,25 ppm trong chloroform có hydrogen nặng. Nhóm CH₂ có một, ở 3,72. Không bảng nào có hai độ chuyển dịch cho các proton của cùng một nhóm CH₃.
:::

"Nhanh hơn nhiều" là nhanh đến đâu? Giả sử hai vạch của nhóm sẽ đứng cách nhau 1 ppm. Trong một thiết bị 400 MHz, khoảng ấy là 400 Hz. Trong một giây ấy nhóm quay hàng tỉ lần, nên còn thừa rất nhiều. A2 có phía chậm của câu chuyện này, với những nhóm mà cái lạnh giữ lại được (@sec:exh-slow-middle-fast).

## Hai hình dạng, một vạch {#sec:irn-shapes}

Bây giờ vẫn quy tắc ấy, nhưng cho cả phân tử. Ethanol đi qua đi lại giữa dạng anti và hai dạng gauche, và nó làm việc đó quá nhanh đối với thiết bị.

::: example ex:irn-two-shapes (Trung bình trên hai hình dạng)
Hãy lấy các tỉ lệ như ở Chương 7: mỗi hình dạng được tính $e^{-\Delta E/RT}$, và gauche được tính hai lần, vì có hai dạng gauche. *Giả sử* gauche nằm cao hơn anti 2 kJ/mol. (Đây là con số cho bài tập. Các con số tính được nằm giữa 0,3 và 0,7, xem @sec:irn-candidates.) Ở 298 K, vạch của carbon trong CH₃ đứng ở đâu?

<!-- chb:allow U003 the text gives the unit of RT, kJ/mol, after the number -->
*Các tỉ lệ.* $RT = 2{,}478$ kJ/mol. Mỗi dạng gauche được tính $e^{-2/2{,}478} = 0{,}446$, và cả hai cộng lại là 0,892. Vậy anti có phần $1/1{,}892 = 0{,}53$, và gauche có 0,47.

*Trung bình.* Gọi độ chuyển dịch của hai hình dạng là $\delta_\mathrm a$ và $\delta_\mathrm g$. Khi ấy
$$ \delta = \qty{0.53}{}\,\delta_\mathrm a + \qty{0.47}{}\,\delta_\mathrm g . $$ {#eq:irn-shape-mean}

*Nhìn lại.* Vạch đứng gần như ở giữa hai độ chuyển dịch. Nếu hai hình dạng có cùng năng lượng thì gauche có 2/3. Vậy một sai số 2 kJ/mol trong năng lượng dời vạch đi $0{,}67-0{,}47 = 0{,}20$ khoảng cách giữa hai độ chuyển dịch.
:::

Nếu bạn quên hình dạng thứ hai thì sai số của bạn lên đến cả khoảng cách giữa hai độ chuyển dịch. Với một mạch dài có nhiều hình dạng, nó có thể lớn hơn mọi thứ khác.

## Proton mà không phép tính nào trong pha khí làm đúng {#sec:irn-oh}

Giờ hãy lấy proton gắn với nguyên tử oxygen của ethanol. @fig:irn-oh có sáu con số đo được cho nó.

::: figure fig:irn-oh {fig=q2-10-oh-is-lost width=1}
Proton OH của ethanol, đo trong sáu dung môi [@fulmer2010]. Ở cả sáu hàng đều là cùng một chất.
:::

Cùng một proton mà có các độ chuyển dịch từ 0,50 đến 4,63 ppm. Phép tính cho một phân tử trong khoảng không cho *một* con số. Dù con số ấy là bao nhiêu, nó cũng không thể khớp với cả sáu.

Một phép tính như thế không hẳn là kém. Nó trả lời cho một phân tử không có hàng xóm. Trong một dung môi nhận liên kết hydrogen, proton ngồi giữa hai nguyên tử oxygen, và các electron của nó bị kéo đi. Và chỉ cần một chút vết acid hay nước là nó lang thang từ phân tử này sang phân tử khác, nên vạch của nó là trung bình với vạch của nước (@sec:exh-mean-place). Một dung môi coi như môi trường trơn không sửa được chuyện này, vì liên kết hydrogen có hướng. Bạn sẽ phải tính ethanol *cùng với* các hàng xóm của nó.

## Hãy bỏ những cặp này ra {#sec:irn-leave-out}

Một phép so sánh chỉ tốt bằng cặp tệ nhất của nó. Vì vậy hãy gạch đi những cặp không thể khớp trước khi tính bất cứ độ lệch nào. Hãy lập danh sách ấy từ những gì bạn biết về mẫu, và đừng bao giờ lập từ các độ lệch. @fig:irn-leave-out là danh sách của chúng tôi.

::: figure fig:irn-leave-out {fig=q2-10-leave-these-out width=1}
Những gì không có chỗ trong phép so sánh nào, hoặc phải lấy trung bình trước đã.
:::

Câu cuối cùng là câu quan trọng. Nếu bạn gạch đi những cặp *trông* tệ thì cuối cùng ứng viên nào cũng khớp.

::: check chk:irn-how-many-lines
@fig:irn-check-lines-one có ba phân tử.

1. Một thiết bị cho thấy bao nhiêu vạch carbon với mỗi phân tử? Các proton của một nhóm CH₃ có một vạch. Trong một hình dạng cứng, chúng có bao nhiêu độ chắn khác nhau?
2. Với proton nào của ba phân tử thì bạn hoàn toàn không tính độ chuyển dịch?
3. Trong một tệp, hai nhóm CH₃ của propane có hai độ chắn khác nhau 0,02 ppm. Điều này cho bạn biết gì?
:::

::: figure fig:irn-check-lines-one {fig=q2-10-check-one-line-or-three width=1}
Propane, propene và acetic acid.
:::
