---
title: Điều Arrhenius đã thấy
source: content/P4-chemical-kinetics/05-why-warm-is-fast/01-what-arrhenius-saw.md
source_hash: bad70b3a
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nước có một ít acid, đường mía tách ra thành hai loại đường nhỏ hơn. Một nhà hoá học tên là Spohr đo xem nó nhanh đến đâu, ở năm nhiệt độ. Năm 1889 Svante Arrhenius in lại các con số của ông [@arrhenius1889, trang 229]. Đơn vị là đơn vị riêng của Spohr, và ở đây chỉ các tỉ số là đáng kể.

| Nhiệt độ, °C | 25 | 40 | 45 | 50 | 55 |
| --- | --- | --- | --- | --- | --- |
| Hằng số | 9,67 | 73,4 | 139 | 268 | 491 |

Từ 25 đến 55 °C, hằng số lớn lên 51 lần. Trong bài báo còn nhiều bảng như bảng này. Arrhenius không tự làm phép đo nào trong số đó. Ông thu thập chúng từ những người khác, tám bộ số cho bảy phản ứng, và ông hỏi chúng có gì chung.

::: figure fig:war-sugar-of-1889 {fig=p4-05-sugar-of-1889 width=1}
Tám bộ số của năm 1889, vẽ từ các bảng trong bài báo. Trong mỗi bộ, logarit của hằng số chạy dọc theo một đường thẳng theo $1/T$. Các con số là độ dốc do chúng tôi tính, theo kJ/mol. Các đường được dời lên hoặc xuống để bạn thấy được tất cả.
:::

Bạn đã biết hình này. Điều bài báo hỏi tiếp theo thì không có trong P2, và đó mới là phần hay hơn.

## Quá dốc so với tốc độ của phân tử {#sec:war-too-steep}

Ở 25 °C, thêm một độ làm phản ứng của đường nhanh lên 15 phần trăm. Arrhenius nói đến khoảng 10 đến 15 phần trăm cho mỗi độ, với các phản ứng ở gần nhiệt độ phòng [@arrhenius1889]. Phản ứng của ester với kiềm trong chính bảng của ông thì ít hơn, 6 đến 7 phần trăm. Còn thứ gì khác thay đổi nhiều như thế khi nước ấm lên một độ?

Ông đi qua từng thứ một. *Tốc độ* của các phân tử tăng theo $\sqrt{T}$, và số lần gặp nhau của chúng cũng thế. Như vậy là khoảng $\tfrac16$ phần trăm cho mỗi độ. Độ đặc sánh của chất lỏng thì thay đổi nhiều hơn, khoảng 2 phần trăm cho mỗi độ. Không thứ gì đến gần được 10 hay 15.

Hãy làm phép tính cho cả bảng. Từ 25 đến 55 °C, tốc độ của phân tử tăng theo thừa số $\sqrt{328{,}15/298{,}15} = 1{,}049$. Nếu tốc độ ấy là lí do thì 9,67 sẽ thành 10,1. Spohr đo được 491.

::: figure fig:war-too-steep {fig=p4-05-too-steep-for-speed width=0.85}
Đường mía trong acid. Các điểm là những hằng số đã đo, và đường đứt nét là điều mà các phân tử nhanh hơn sẽ làm được. Bạn phải nhìn thật kĩ mới thấy nó rời khỏi đáy đồ thị.
:::

Vậy câu nói quen thuộc "phân tử ấm chuyển động nhanh hơn, vì thế chúng phản ứng nhanh hơn" không sai ở nửa đầu. Ở nửa sau, nó sai năm mươi lần.

## Một phần nhỏ đã sẵn sàng {#sec:war-active}

Cái gì có thể tăng 15 phần trăm cho mỗi độ? Arrhenius biết một thứ như thế: một cân bằng hoá học thu nhiệt. Hằng số $K$ của nó có thể tăng nhanh đến vậy, theo phương trình van 't Hoff (@der:far-van-t-hoff ở P2). Thế là ông đưa ra một phỏng đoán. Thứ phản ứng không phải là đường mía, mà là một thứ hình thành từ nó, một "đường mía hoạt động" giả định. Nó ở trạng thái cân bằng với đường thường, lúc nào cũng chỉ có một lượng vết, và nó thu nhiệt khi hình thành. Làm ấm nước lên thì có nhiều chất này hơn. Acid chỉ gặp được số ít đã sẵn sàng ấy.

::: figure fig:war-active-molecules {fig=p4-05-active-molecules width=1}
Ý tưởng của năm 1889. Phần lớn đường chưa sẵn sàng. Một vài phân tử thì đã sẵn sàng, và chúng cân bằng với phần còn lại. Khi ấm lên, đám đông trông vẫn thế, nhưng số phân tử sẵn sàng tăng gấp mấy lần. Số chấm trong hình lớn hơn rất nhiều so với một dung dịch thật.
:::

Hãy xem phỏng đoán này làm được gì. Nó lấy câu hỏi "vì sao *tốc độ phản ứng* tăng nhanh thế?" và biến thành câu hỏi "vì sao *số* phân tử sẵn sàng tăng nhanh thế?" Câu hỏi thứ hai đã có câu trả lời từ trước. Một hằng số cân bằng tuân theo $\mathrm{d}\ln K/\mathrm{d}T = \Delta H/(RT^2)$. Nếu tốc độ đi theo số phân tử sẵn sàng thì hằng số tốc độ cũng tuân theo cùng định luật ấy, với nhiệt để trở nên sẵn sàng ở chỗ của $\Delta H$.

::: law law:war-arrhenius (Định luật Arrhenius, kèm điều kiện của nó) {lean="none: một mệnh đề về các hằng số tốc độ đo được, và điều kiện nói về khoảng của một phép đo"}
Trong một khoảng nhiệt độ mà ở đó cùng một giai đoạn quyết định tốc độ,
$$ k = A\,\mathrm{e}^{-E_\mathrm{a}/(RT)}, \qquad\text{hay}\qquad \ln k = \ln A - \frac{E_\mathrm{a}}{RT}, $$ {#eq:war-arrhenius}

với hai số $A$ và $E_\mathrm{a}$ không thay đổi theo nhiệt độ.
:::

Đây lại là @law:fas-arrhenius, có thêm một điều kiện đứng trước. Phần lớn chương này nói về điều kiện ấy. @sec:slope-and-factor-are-tied hỏi năm điểm nói được gì về hai con số. @sec:what-the-slope-means hỏi $E_\mathrm{a}$ là năng lượng *của cái gì*. @sec:lines-that-bend xem những trường hợp có hơn một giai đoạn quyết định.

Ngày nay chúng ta nói điều này bằng năng lượng. Các phân tử lúc nào cũng trao năng lượng cho nhau, và ở mỗi thời điểm có vài phân tử mang rất nhiều. Trong mô hình đơn giản nhất, phần có ít nhất năng lượng $E$ là $\mathrm{e}^{-E/(RT)}$ (@der:fas-fraction-above). Hãy so sánh hai tác dụng của mười độ, từ 25 đến 35 °C, với rào năng lượng 52,9 kJ/mol:

- số lần gặp tăng theo thừa số $\sqrt{308{,}15/298{,}15} = 1{,}017$, tức là 1,7 phần trăm;
- phần các lần gặp có đủ năng lượng tăng từ $5{,}40 \times 10^{-10}$ lên $1{,}079 \times 10^{-9}$, và đó là thừa số 2,00.

::: figure fig:war-hits-against-share {fig=p4-05-hits-against-share width=0.85}
Thêm mười độ, từ 25 đến 35 °C, với rào năng lượng 52,9 kJ/mol. Số lần gặp hầu như không đổi. Phần các lần gặp đủ mạnh tăng gấp đôi.
:::

Nếu chỉ giữ lại một câu của mục này, bạn hãy giữ câu sau: ấm thì nhanh vì *có nhiều phân tử sẵn sàng hơn*, chứ không phải vì chúng gặp nhau thường xuyên hơn.

Còn một điều nữa về những bảng cũ. Với đường mía có một bộ số thứ hai, của Urech, và trong đó hằng số ở 1 °C được in là 0,434, còn hằng số ở 10 °C là 0,217. Một phản ứng chậm đi khi ấm lên, mà chỉ ở chỗ ấy thôi sao? Bằng công thức của chính mình, Arrhenius tính ra 0,491 cho chỗ này, còn công thức của ông thật ra cho 0,0491. Vậy bản in thiếu một chữ số 0, hai lần. Chúng tôi đã dùng 0,0434. Bạn chỉ tìm ra được một lỗi như thế khi tính lại các con số cũ.

::: check chk:what-arrhenius-saw
1. Ở 15 °C, một trong các phản ứng của bài báo nhanh lên 7 phần trăm cho mỗi độ, và một phản ứng khác nhanh lên 17 phần trăm. Phản ứng nào có rào năng lượng lớn hơn?
2. Một người bạn nói: "Ở 55 °C, các phân tử đường va vào acid thường xuyên hơn nhiều so với ở 25 °C." Thường xuyên hơn khoảng bao nhiêu?
3. Trong phỏng đoán của năm 1889, các phân tử sẵn sàng luôn luôn ít. Giả sử một nửa số đường đã sẵn sàng. Khi làm ấm, tốc độ có còn lớn lên được 51 lần không?
4. @fig:war-check-1889 có ba quan sát. Quan sát nào *cần* đến các phân tử sẵn sàng, và những quan sát nào được giải thích bằng một thay đổi nhỏ của tốc độ phân tử?
:::

::: figure fig:war-check-1889 {fig=p4-05-check-1889 width=1}
Cho câu hỏi kiểm tra số 4. Ba thứ thay đổi khi thêm mười độ.
:::

Đường mía và que phát sáng cho bạn biết rằng ấm thì nhanh hơn nhiều. Nhà bếp có một quy tắc nói nhanh hơn bao nhiêu.
