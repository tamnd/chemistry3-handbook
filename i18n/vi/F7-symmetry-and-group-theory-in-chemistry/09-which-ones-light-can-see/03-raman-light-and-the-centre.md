---
title: Ánh sáng Raman, và điều mà một cái tâm cấm
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/03-raman-light-and-the-centre.md
source_hash: a23a8111
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai dải của carbon dioxide nằm trong vùng hồng ngoại, còn dao động kéo dãn đối xứng thì không. Nhưng ta đã nói rằng nó nằm ở 1333 cm⁻¹. Làm sao có ai biết được chỗ của một dao động không lấy ánh sáng nào? Có một cách nhìn thứ hai.

## Ánh sáng trở ra yếu hơn {#sec:see-raman-light}

Cho ánh sáng chỉ có *một* màu đi qua một chất khí, chẳng hạn ánh sáng xanh lá ở 18 797 cm⁻¹ (sóng của nó dài 532 nm). Nó không bị lấy đi, vì không dao động nào có nhịp nhanh như thế. Gần hết ánh sáng đi thẳng qua. Một phần rất nhỏ bị hắt sang các bên. Phần lớn của phần ấy vẫn xanh lá như trước. Nhưng một phần rất nhỏ của phần rất nhỏ ấy đã đổi khác. Nó trở ra với năng lượng của mỗi gói ánh sáng *ít* hơn một chút. Với carbon dioxide, một ít ánh sáng trở ra ở 17 409 cm⁻¹, tức 574 nm, gần như màu vàng. Phần chênh lệch 1388 cm⁻¹ đã đi đâu? Nó ở lại trong phân tử. Ánh sáng đã trả cho một bước của dao động trong khi đi ngang qua.

::: figure fig:see-weaker {fig=f7-09-light-that-comes-back-weaker width=1}
Ánh sáng Raman. Ánh sáng xanh lá đi vào, và ánh sáng có số sóng nhỏ hơn đi ra ở bên cạnh. Chỗ chênh lệch chính là chỗ của dao động.
:::

Ánh sáng này gọi là *ánh sáng Raman*, theo tên nhà vật lí Ấn Độ C. V. Raman. Không ai cần đến ánh sáng hồng ngoại để có nó. Dụng cụ đọc những chênh lệch nhỏ giữa hai màu mắt thấy được. Người ta làm việc này bằng một laser mạnh trong một hộp kín như thế nào thì Tập P5 sẽ kể. Ta hỏi câu hỏi cũ: dao động *nào* làm được điều đó?

Chuyện xảy ra như sau. Điện trường của ánh sáng xanh lá kéo các electron của phân tử sang một bên, rồi sang bên kia. Đám mây đi theo, và phân tử thành một lưỡng cực nhỏ đung đưa cùng ánh sáng. Một lưỡng cực đung đưa thì phát ra ánh sáng. Đám mây đi theo nhiều hay ít được gọi là *độ phân cực hoá*. Bạn đã gặp nó cho một nguyên tử ở Tập Q1 (@def:nud-polarizability): moment lưỡng cực là $\mu = \alpha_\mathrm{p}\,\mathcal{E}$. Bây giờ cho các nguyên tử chuyển động trong lúc ấy. Trong phân tử có liên kết dài, các electron bị giữ lỏng hơn, và đám mây đi theo xa hơn. Khi liên kết ngắn, nó đi theo ít hơn. Vậy $\alpha_\mathrm{p}$ tăng và giảm theo nhịp chậm của dao động, và sự đung đưa nhanh của lưỡng cực cũng lớn lên rồi nhỏ đi theo. Hai nhịp trộn với nhau là vì thế (@fig:see-cloud).

::: figure fig:see-cloud {fig=f7-09-cloud-follows-the-pull width=1}
Cùng một lực kéo lên cùng một phân tử, khi liên kết ngắn và khi liên kết dài. Đám mây của phân tử dài hơn đi theo xa hơn.
:::

## Hai mũi tên thay cho một {#sec:see-two-arrows}

Với ánh sáng hồng ngoại chỉ có một mũi tên, là điện trường. Với ánh sáng Raman thì có hai: điện trường kéo, và lưỡng cực đáp lại. Chúng không nhất thiết chỉ về cùng một phía. Nếu phân tử nằm xiên, điện trường theo $x$ cũng có thể kéo đám mây một chút theo $y$. Vậy cú đẩy thuộc về một *cặp* hướng: $x$ với $x$, $x$ với $y$, và cứ thế. Một cặp hướng đi cùng một tích của hai toạ độ.

::: proposition prop:see-raman (Ánh sáng Raman) {lean="none: suy ra từ mệnh đề đầu tiên của chương này; sẽ nối với Lean sau"}
Một dao động chỉ có thể hiện ra trong ánh sáng Raman trong một bước nếu hàng của nó nằm trong số các hàng của $x^2$, $y^2$, $z^2$, $xy$, $xz$ và $yz$. Với mọi hàng khác, tích phân bằng 0.

Giới hạn cũng như với ánh sáng hồng ngoại: một phân tử đứng riêng, dao động rất ít quanh hình dạng lúc nghỉ của nó.
:::

Có ngay một điều. Trong nhóm nào thì tổng $x^2 + y^2 + z^2$ cũng là bình phương của khoảng cách đến điểm giữa, và không phép nào làm thay đổi khoảng cách ấy. Vậy hàng toàn số 1 lúc nào cũng có mặt trong sáu hàng này. Nhịp thở của phân tử, trong đó không phép nào làm gì thay đổi, luôn được phép trong ánh sáng Raman. Vùng hồng ngoại hay bỏ sót nó. Ánh sáng Raman thì không.

## Một bảng cho cả hai loại ánh sáng {#sec:see-table}

Bạn không phải lần nào cũng tìm hàng của các bình phương. Đây là chúng, cho những nhóm bạn hay gặp nhất. Cột cuối sẽ làm bạn ngạc nhiên.

| Nhóm | Hàng của $x$, $y$, $z$: hồng ngoại | Hàng của các bình phương và tích: Raman | Có ở cả hai | Không ở đâu |
| ----------- | ---------------------- | ----------------------- | ------------------ | -------------------- |
| $\mathrm{C_{2v}}$ | $\mathrm{A_1}$, $\mathrm{B_1}$, $\mathrm{B_2}$ | $\mathrm{A_1}$, $\mathrm{A_2}$, $\mathrm{B_1}$, $\mathrm{B_2}$ | $\mathrm{A_1}$, $\mathrm{B_1}$, $\mathrm{B_2}$ | không có |
| $\mathrm{C_{3v}}$ | $\mathrm{A_1}$, $\mathrm{E}$ | $\mathrm{A_1}$, $\mathrm{E}$ | $\mathrm{A_1}$, $\mathrm{E}$ | $\mathrm{A_2}$ |
| $\mathrm{C_{4v}}$ | $\mathrm{A_1}$, $\mathrm{E}$ | $\mathrm{A_1}$, $\mathrm{B_1}$, $\mathrm{B_2}$, $\mathrm{E}$ | $\mathrm{A_1}$, $\mathrm{E}$ | $\mathrm{A_2}$ |
| $\mathrm{D_{3h}}$ | $\mathrm{A_2''}$, $\mathrm{E'}$ | $\mathrm{A_1'}$, $\mathrm{E'}$, $\mathrm{E''}$ | $\mathrm{E'}$ | $\mathrm{A_2'}$, $\mathrm{A_1''}$ |
| $\mathrm{T_d}$ | $\mathrm{T_2}$ | $\mathrm{A_1}$, $\mathrm{E}$, $\mathrm{T_2}$ | $\mathrm{T_2}$ | $\mathrm{A_2}$, $\mathrm{T_1}$ |
| $\mathrm{C_{2h}}$ | $\mathrm{A_u}$, $\mathrm{B_u}$ | $\mathrm{A_g}$, $\mathrm{B_g}$ | **không có** | không có |
| $\mathrm{D_{2h}}$ | $\mathrm{B_{1u}}$, $\mathrm{B_{2u}}$, $\mathrm{B_{3u}}$ | $\mathrm{A_g}$, $\mathrm{B_{1g}}$, $\mathrm{B_{2g}}$, $\mathrm{B_{3g}}$ | **không có** | $\mathrm{A_u}$ |
| $\mathrm{D_{4h}}$ | $\mathrm{A_{2u}}$, $\mathrm{E_u}$ | $\mathrm{A_{1g}}$, $\mathrm{B_{1g}}$, $\mathrm{B_{2g}}$, $\mathrm{E_g}$ | **không có** | $\mathrm{A_{2g}}$, $\mathrm{A_{1u}}$, $\mathrm{B_{1u}}$, $\mathrm{B_{2u}}$ |
| $\mathrm{O_h}$ | $\mathrm{T_{1u}}$ | $\mathrm{A_{1g}}$, $\mathrm{E_g}$, $\mathrm{T_{2g}}$ | **không có** | $\mathrm{A_{2g}}$, $\mathrm{T_{1g}}$, $\mathrm{A_{1u}}$, $\mathrm{A_{2u}}$, $\mathrm{E_u}$, $\mathrm{T_{2u}}$ |

: Hàng nào hiện ra trong ánh sáng nào. Một chương trình đã tính mọi hàng từ các phép của từng nhóm.

Hãy thử bảng này với ammonia: hàng nào trong các dao động của nó cũng nằm ở cả hai cột, nên nó hiện ra đủ bốn chỗ trong cả hai loại ánh sáng. Hãy thử với boron trifluoride. Nhịp thở mà vùng hồng ngoại bỏ sót nằm ở cột Raman, còn các $\mathrm{E'}$ nằm ở cả hai.

## Lẻ và chẵn {#sec:see-odd-even}

Trong bốn nhóm của bảng, cột "có ở cả hai" để trống. Bốn nhóm ấy có gì chung? Nhóm nào cũng có phép nghịch đảo. Hãy xem phép nghịch đảo làm gì với $x$ và với $x^2$ (@fig:see-odd-even).

::: figure fig:see-odd-even {fig=f7-09-odd-and-even-through-the-centre width=1}
Đi qua tâm, $x$ thành $-x$. Nhưng $x^2$ vẫn như cũ, và $xy$ cũng thế.
:::

::: derivation der:see-mutual-exclusion (Không dao động nào có ở cả hai)
*Một phân tử có tâm.*

*Dòng 1.* Phép nghịch đảo biến $x$, $y$ và $z$ thành $-x$, $-y$ và $-z$. Vậy với $i$, các hàng của ánh sáng hồng ngoại có dấu −1. Chúng là hàng u.

*Dòng 2.* Nó biến $x^2$ thành $(-x)^2 = x^2$ và $xy$ thành $(-x)(-y) = xy$. Vậy các hàng của ánh sáng Raman có dấu +1. Chúng là hàng g.

*Dòng 3.* Một dao động của phân tử như thế có một hàng, với một dấu khi làm $i$. Dấu ấy không thể vừa là +1 vừa là −1.

Vậy **trong một phân tử có tâm, không dao động nào hiện ra cả trong ánh sáng hồng ngoại lẫn trong ánh sáng Raman.** Đó là **quy tắc loại trừ lẫn nhau**.
:::

::: lean der:see-mutual-exclusion
**Máy tính đã kiểm tra điều này.** Lean kiểm tra ba dòng ấy dưới dạng một mệnh đề về tích phân. Nếu một dao động có một dấu khi làm $i$ thì tích phân của nó với $x$ hoặc tích phân của nó với $x^2$ bằng 0. Có hai điều được đưa vào mà không chứng minh: mỗi dao động có một dấu như thế, và ánh sáng chỉ thấy nó khi một tích phân như thế khác 0. Điều thứ hai là vật lí, và không phép chứng minh nào cho được nó.
:::

::: figure fig:see-three-lines {fig=f7-09-exclusion-in-three-lines width=1}
Ba dòng ấy bằng ba hình.
:::

Đoạn suy ra thì ngắn mà dùng được rất nhiều. Bạn lấy hai phổ của một phân tử chưa biết và đặt phổ này trên phổ kia. Bạn không cần hiểu dải nào cả. Nếu có một dao động nằm trong cả hai thì phân tử *không* có tâm. Nhưng hãy nhìn cho kĩ. Hai dao động khác nhau có thể tình cờ nằm ở gần cùng một chỗ, và phân tử càng lớn thì điều này càng dễ xảy ra. (Ở ethene, một phân tử có tâm, nó xảy ra hai lần, @exr:see-ethene-two-lights.) Khi *phần lớn* các chỗ trùng nhau thì tình cờ không còn là lời giải thích tốt nữa.

Có thể nói ngược câu này không? "Không có gì ở cả hai, vậy là có tâm"? Cẩn thận. Đoạn suy ra chỉ nói về những phân tử có tâm. Một vòng phẳng có năm đỉnh như nhau thì không có tâm, vì đối diện mỗi đỉnh là một cạnh. Vậy mà khi bạn tìm các hàng của nó, $x$, $y$ và $z$ không có hàng nào chung với các bình phương. Những nhóm như thế hiếm, nhưng có. Hơn nữa, một dải có thể quá yếu nên không ai thấy. Vậy một dải có trong cả hai loại ánh sáng là bằng chứng mạnh rằng không có tâm, còn không có dải chung nào thì chỉ là một gợi ý rằng có tâm.

## Hai phổ cạnh nhau {#sec:see-two-spectra}

Bây giờ hãy nhìn hai phân tử có thật, mỗi phân tử ba nguyên tử. Các chỗ lấy từ một bảng cũ có một cột cho hồng ngoại và một cột cho ánh sáng Raman [@shimanouchi1972].

::: figure fig:see-co2-spectra {fig=f7-09-two-spectra-of-co2 width=1}
Carbon dioxide: ở trên là các chỗ trong vùng hồng ngoại, ở dưới là các chỗ trong ánh sáng Raman. Không chỗ nào có ở cả hai. (Vì sao trong ánh sáng Raman có hai vạch chứ không phải một, bạn sẽ thấy trong mục về những chỗ rò.)
:::

::: figure fig:see-water-spectra {fig=f7-09-two-spectra-of-water width=1}
Nước: ở trên là ba chỗ trong vùng hồng ngoại. Trong ánh sáng Raman, bảng chỉ có một chỗ, và đó là một trong ba chỗ kia.
:::

Cả hai phân tử đều có ba nguyên tử, hai liên kết bằng nhau và một nguyên tử ở giữa. Chỉ với @fig:see-co2-spectra và @fig:see-water-spectra, một người chưa từng nghe nói về hình dạng của chúng cũng có thể nói rằng nước không có tâm. Chỗ gần 3655 cm⁻¹ có ở cả hai. Có thể là tình cờ không? Vạch Raman duy nhất nằm cách một dải hồng ngoại 3 cm⁻¹, trên một cây thước dài 4000 cm⁻¹ có ba dải. Tình cờ như vậy thì hiếm, chưa đến một phần trăm. Một phân tử $\ce{OXO}$ không có tâm thì không thể thẳng với hai liên kết bằng nhau. Vậy nước gấp góc (hoặc hai liên kết của nó khác nhau). Không ai phải nhìn thấy một phân tử để biết điều này. Ta chỉ so vài con số.

Nhưng khoan. Bảng các hàng *cho phép* cả ba dao động của nước trong ánh sáng Raman. Hai dao động kia đâu? Bảng cũ không có giá trị cho chúng. Hãy nhớ nửa sau của câu: được phép thì không hứa hẹn gì. Có thể chúng quá yếu với dụng cụ thời ấy, và chỉ từ bảng này thì không ai nói thêm được gì. Với kết luận của ta, điều đó không quan trọng. Một dao động có ở cả hai là đủ, còn những chỗ thiếu thì không chứng minh được gì.

Cũng có những dao động thuộc cột cuối của bảng các hàng, *không* hiện ra trong loại ánh sáng nào. Người ta gọi chúng là những dao động im lặng. Chúng có thật, phân tử lúc nào cũng rung như thế, và cả hai dụng cụ đều mù trước chúng. Bạn sẽ gặp một dao động như vậy trong @lab:see-measured-spectra.

::: figure fig:see-centre-check {fig=f7-09-check-has-it-a-centre width=1}
Cho phần tự kiểm tra: hai chất có cùng công thức, $\ce{C2H2Cl2}$. Với mỗi chất, các chỗ hồng ngoại ở trên và các chỗ Raman ở dưới. Phần lớn các mẫu là chất lỏng hoặc chất khí, và cùng một dao động có thể nằm lệch nhau vài cm⁻¹ giữa hai loại mẫu.
:::

::: check chk:see-raman
1. Trong @fig:see-centre-check, hãy tìm những chỗ trùng nhau trong khoảng 10 cm⁻¹. Phân tử nào trong hai phân tử không thể có tâm? Bạn nói được gì về phân tử kia?
2. Vì sao hàng của nhịp thở không bao giờ làm nó vắng mặt trong ánh sáng Raman?
3. Hydrogen và nitơ không hiện ra chút nào trong vùng hồng ngoại. Có thể nghiên cứu dao động của chúng bằng ánh sáng Raman không?
4. Ánh sáng xanh lá ở 18 797 cm⁻¹ đi qua nitơ. Ánh sáng đã đổi khác trở ra ở số sóng nào, nếu nitơ đi một bước 2330 cm⁻¹? Nếu bạn còn thấy một ít ánh sáng ở 21 127 cm⁻¹ thì điều đó có nghĩa gì?
:::
