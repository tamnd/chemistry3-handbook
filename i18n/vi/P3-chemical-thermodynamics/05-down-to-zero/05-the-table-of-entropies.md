---
title: Bảng entropy
source: content/P3-chemical-thermodynamics/05-down-to-zero/05-the-table-of-entropies.md
source_hash: a70cfb4c
translator: agent:vi-2026-12
reviewed_by: ""
---

Khối bột ở Washington thế là xong. Con số của nó, 167,59, giờ đứng trong một cái bảng bên cạnh vài trăm con số khác. Một bảng như thế cho bạn biết gì, trước khi bạn dùng nó để tính?

## Một số không cho tất cả {#sec:low-table}

::: definition def:low-standard-entropy (Entropy chuẩn)
**Entropy chuẩn** $S^\circ$ của một chất là entropy của một mol chất ấy ở áp suất 1 bar, tính từ tinh thể hoàn hảo ở 0 K. Các bảng cho nó ở 25 °C.
:::

Có ba điều đáng nhìn. Nó là $S$ chứ không phải $\Delta S$, vì định luật thứ ba cho ta điểm xuất phát. Các đơn chất *không* có giá trị không. Một mol sắt hay một mol oxygen cũng đã ấm lên như mọi thứ khác. Và nếu một tinh thể giữ phần dư thì phần dư ấy thuộc về con số. Vậy nước có 69,95 J/(mol K), trong đó có cả 3,4 của nước đá.

::: figure fig:low-entropy-table {fig=p3-05-entropy-table width=1}
Mười sáu chất trên một thang, tính bằng J/(mol K) ở 25 °C. Các chất khí đứng cao, và helium, chất nhẹ nhất trong bốn chất khí, đứng thấp nhất trong số đó. Số liệu từ [@cox1989; @robie1995; @furukawa1951].
:::

@fig:low-entropy-table tự nó đã có thứ tự. Các tinh thể cứng ở dưới cùng, rồi đến tinh thể mềm và chất lỏng, trên cùng là chất khí. Chỉ có helium đứng thấp hơn những chất cùng nhóm, và lát nữa bạn sẽ thấy vì sao. Phân tử lớn nhất trong các chất rắn, benzoic acid, có 15 nguyên tử và lên cao ngang các chất khí. Đây không phải là một định luật, nhưng là một phỏng đoán ban đầu tốt.

## Nặng, mềm và lớn {#sec:low-size}

Vì sao chì có 64,8 mà kim cương chỉ có 2,4? Cả hai đều là đơn chất, và cả hai đều là tinh thể. Hãy xem các nguyên tử của chúng rung ra sao. Trong chì, một nguyên tử nặng treo trên những lò xo yếu. Nó rung chậm, và rung chậm thì nhận những gói năng lượng nhỏ. Vậy ngay cả ở chỗ lạnh cũng có nhiều gói để chia, và có nhiều cách chia. Trong kim cương, một nguyên tử nhẹ treo trên những lò xo cứng. Nó rung nhanh, và một gói lớn đến mức ở 25 °C, phần lớn các dao động không có gói nào (@fig:low-heavy-soft).

::: figure fig:low-heavy-soft {fig=p3-05-heavy-soft-hard width=1}
Hai tinh thể ở 25 °C. Lò xo của chì mềm và nguyên tử của nó nặng, nên năng lượng đến thành nhiều gói nhỏ. Kim cương cứng và nhẹ, nên các gói của nó ít và lớn. Số gói được vẽ để nêu ý, không theo tỉ lệ.
:::

Bạn nghe được sự khác nhau ấy trên một cây đàn guitar. Dây to cho âm trầm, dây nhỏ cho âm cao. Âm trầm thì rẻ, và entropy đếm chính điều đó.

Với chất khí, khối lượng có quy tắc riêng. @fig:low-size có 13 chất khí. Năm khí hiếm nằm trên một đường thẳng, nếu trên trục khối lượng bạn cho mỗi khoảng chia ứng với cùng một số lần. Mỗi phân tử của chúng là một nguyên tử. Nó không quay cũng không uốn được, nên chỉ có khối lượng là khác nhau. Quy tắc là $\tfrac{3}{2}R\ln M$. Từ helium đến xenon, khối lượng tăng 32,8 lần, và
$$ \tfrac{3}{2} \times \qty{8.314}{} \times \ln \qty{32.8}{} = \qty{43.5}{J/(mol K)}. $$
Bảng có $169{,}69 - 126{,}15 = 43{,}5$.

::: figure fig:low-size {fig=p3-05-entropy-and-size width=1}
Entropy của các chất khí ở 25 °C theo khối lượng của một mol. Đường thẳng dành cho các khí gồm những nguyên tử đơn lẻ. Mọi phân tử khác nằm trên nó, vì chúng còn quay và rung được. Số liệu từ [@cox1989].
:::

Trong sự khớp nhau này có một cái bẫy. Các con số của khí hiếm trong bảng được *tính ra* bằng công thức của Sackur và Tetrode, mà trong công thức ấy đã có số hạng này. Vậy chúng không thể kiểm tra nó. Và chuyện này không chỉ riêng cho khí hiếm. Với các chất khí nhỏ trong bảng như nitrogen, hydrogen và ammonia, có người đã đếm các cách bay, cách quay và cách uốn, rồi lấy các bậc năng lượng từ ánh sáng của chúng. Muốn kiểm tra thì cần thêm đường kia: đo nhiệt từ gần không kelvin rồi so sánh. William Giauque đã làm thế với oxygen, và nhiệt với ánh sáng khớp nhau hoàn toàn [@giauque1949]. Với hydrogen thì không khớp, và @sec:low-slope kể chuyện gì đã xảy ra sau đó.

Hãy nhìn argon và carbon dioxide trong hình. Khối lượng của chúng gần như nhau, 40 và 44. Nhưng carbon dioxide có nhiều hơn 59 J/(mol K). Một phân tử ba nguyên tử thì quay và uốn được, còn một nguyên tử argon chỉ biết bay.

## Entropy của một phản ứng {#sec:low-reaction}

Bây giờ cái bảng bắt đầu làm việc cho bạn. $S$ chỉ phụ thuộc vào trạng thái, nên bạn được phép cộng hai vế lại:

$$ \Delta S^\circ = \sum S^\circ(\text{sản phẩm}) - \sum S^\circ(\text{chất phản ứng}), $$ {#eq:low-reaction}

và mỗi giá trị được nhân với hệ số của nó trong phương trình.

::: example ex:low-ammonia-entropy (Entropy khi tạo ra ammonia)
Với $\ce{N2(g) + 3H2(g) -> 2NH3(g)}$ ở 25 °C:
$$ \Delta S^\circ = 2 \times \qty{192.77}{} - \qty{191.609}{} - 3 \times \qty{130.680}{} = \qty{-198.11}{J/(mol K)}. $$
*Dấu có đúng không?* Bốn mol khí thành hai mol. Một mol khí có phân tử nhỏ có khoảng 100 đến 200 J/(mol K), nên bớt hai mol thì mất vài trăm. Dấu và độ lớn đều đúng như bạn chờ đợi.
:::

::: figure fig:low-reaction-bars {fig=p3-05-reaction-entropy-bars width=1}
Trước và sau. Phần lớn entropy của vế trái nằm trong ba mol hydrogen. Tính từ [@cox1989].
:::

Lỗi hay gặp nhất ở đây là viết số không cho nitrogen và hydrogen, vì chúng là đơn chất. Khi ấy ammonia sẽ có $\Delta S$ *dương*, bằng 386. @fig:low-reaction-bars cho thấy như thế là quên mất bao nhiêu.

## Một cái lò đo entropy {#sec:low-slope}

Con số −198 có đúng không? Ba con số trong đó là đếm từ ánh sáng. Còn nếu bạn lấy nhiệt thì bạn gặp một chỗ không khớp. Năm 1930, Giauque cộng nhiệt của hydrogen từ đầu lạnh lên. Ông tìm được 124,4 J/(mol K), còn phép đếm từ ánh sáng của nó cho 130,7 [@giauque1930]. Với ba mol hydrogen, chỗ chênh là 19 J/(mol K). Nếu lấy hydrogen của bộ đốt nóng thì $\Delta S^\circ$ sẽ là $-198{,}1 + 18{,}8 = -179{,}3$ J/(mol K). Số nào đúng? Bạn muốn có một trọng tài không dùng bộ đốt nóng trong chỗ lạnh, cũng không dùng đèn.

Có một trọng tài như thế. Bạn đã biết $\Delta G = \Delta H - T\Delta S$. Nếu bạn vẽ $\Delta G$ theo $T$ thì đường ấy có độ dốc $-\Delta S$. (Ở Chương 6, điều này thành một định luật chính xác.) Và bạn có thể tìm $\Delta G$ từ một hiệu suất phản ứng: $\Delta G^\circ = -RT\ln K$. Vậy hãy đo xem một cái lò làm ra bao nhiêu ammonia ở những nhiệt độ khác nhau. Độ dốc là một entropy.

Năm 1923, A. T. Larson và R. L. Dodge đã làm các phép đo này [@larson1923]. Họ cho nitrogen và hydrogen đi qua một ống nóng chứa đầy chất xúc tác và đo xem có bao nhiêu ammonia đi ra. Ta lấy tám giá trị của họ ở 10 atm, từ 325 °C đến 500 °C.

::: figure fig:low-slope {fig=p3-05-slope-check width=1}
Năng lượng Gibbs của phản ứng ammonia, từ tám hiệu suất của năm 1923. Độ dốc của đường thẳng là một entropy đã đổi dấu. Tính từ [@larson1923].
:::

::: example ex:low-slope (Một cái lò làm trọng tài)
Các điểm ở @fig:low-slope nằm trên một đường thẳng. Nó lên cao 39,6 kJ/mol trong 175 K, nên
$$ \Delta S = -\frac{\qty{39600}{J/mol}}{\qty{175}{K}} = \qty{-226}{J/(mol K)} $$
ở điểm giữa, tức là ở 686 K. Bảng có −198 ở 298 K. *Chúng có mâu thuẫn không?* Không, vì nhiệt độ khác nhau. Khi bạn làm nóng cả hai vế, bốn mol bên trái nhận nhiều hơn hai mol bên phải. Với nhiệt dung của ba chất khí, các bảng cho −227,5 ở 686 K [@janaf1998]. Với hydrogen của bộ đốt nóng, con số sẽ bớt âm đi 18,8, tức là khoảng −209.
:::

Vậy cái lò nói −226, ánh sáng nói −227,5, còn bộ đốt nóng nói −209. Trọng tài đã rõ ràng. Cái lò và ánh sáng cách nhau 0,7 phần trăm, còn bộ đốt nóng đã bỏ sót cái gì đó.

Nó bỏ sót gì? Hydrogen có hai loại phân tử, cứ một phân tử loại này thì có ba phân tử loại kia. Hai hạt nhân có spin cùng chiều hoặc ngược chiều nhau. Trong cái lạnh, hai loại không biến đổi thành nhau, nên chất rắn ở 13 K là một hỗn hợp không tự sắp xếp lại được, và các phân tử của loại đông hơn vẫn còn lựa chọn về hướng. Nó giữ một phần dư 6,3 J/(mol K), vì đúng lí do của nước đá: *lúc cần thì nó không làm được nữa*. Giauque đếm phần dư này, và khi có nó thì nhiệt khớp với ánh sáng [@giauque1930]. Vậy định luật thứ ba vẫn đứng vững, và nó cho ông biết rằng hydrogen rắn không có trật tự.

Hãy nghĩ xem hai nhân chứng này khác nhau đến mức nào. Một bên, có người nhìn ánh sáng của từng phân tử. Bên kia, có người cho khí chảy qua một ống nóng và đo thứ đi ra. *Hai bên chẳng có gì chung ngoài các định luật.* Vậy mà giữa hai bên, họ tìm ra 6 jun đã thiếu trong một cốc nhỏ lạnh buốt.

Điều này cũng trả lời câu hỏi ở trang đầu. Làm sao tìm một entropy khi không có dụng cụ nào đo nó? Bạn cộng mọi lượng nhiệt từ đầu lạnh lên. Bạn so tổng ấy với phép đếm từ ánh sáng. Và nếu hai bên không khớp, bạn hỏi một phản ứng.

::: check chk:low-sign
1. @fig:low-check-sign có ba phản ứng vẽ thành hình nhỏ. Ở phản ứng nào entropy tăng, ở phản ứng nào nó giảm, và ở phản ứng nào nó hầu như không đổi?
2. Ở 25 °C, chất nào có $S^\circ$ lớn hơn, và vì sao: $\ce{Ne}$ hay $\ce{Kr}$; $\ce{H2O(l)}$ hay $\ce{H2O(g)}$; $\ce{CO}$ hay $\ce{CO2}$?
3. Một đường $\Delta G$ theo $T$ giảm 17 kJ/mol trong 100 K. $\Delta S$ là bao nhiêu?
4. Vì sao bảng có một con số cho $S^\circ$ của nitrogen, mà lại ghi không cho $\Delta_\mathrm{f}H^\circ$ của nó?
:::

::: figure fig:low-check-sign {fig=p3-05-check-sign width=1}
Cho @chk:low-sign. Mỗi khung cho thấy một mẩu nhỏ chất khí hoặc chất rắn, trước và sau.
:::
