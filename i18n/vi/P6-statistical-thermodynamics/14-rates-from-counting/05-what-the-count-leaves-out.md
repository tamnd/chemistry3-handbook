---
title: Những gì phép đếm bỏ sót
source: content/P6-statistical-thermodynamics/14-rates-from-counting/05-what-the-count-leaves-out.md
source_hash: 2d67c575
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại chỗ ngồi của bạn trên đèo. Bạn đếm mỗi người bước qua vạch sang phải, và ghi "đã đến". Khi nào thì ghi như thế là sai? P4 đã kể ba câu chuyện về việc này (@sec:where-it-breaks). Ở đây, với mỗi câu chuyện, chúng ta hỏi: phép đếm ra quá lớn hay quá nhỏ?

## Qua vạch rồi quay lại {#sec:top-over-and-back}

Một người bước qua vạch, sực nhớ mình bỏ quên cái mũ, quay lại lấy, rồi lại đi qua (@fig:top-back-over). Bạn đã ghi hai lần qua vạch sang phải. Chỉ có một người đến nơi.

::: figure fig:top-back-over {fig=p6-14-back-over-the-line width=1}
Ba con đường từ trái sang phải, nhìn trên bản đồ. Con đường thứ nhất qua vạch một lần. Con đường thứ hai qua vạch sang phải hai lần và sang trái một lần. Con đường thứ ba qua vạch rồi quay về hẳn.
:::

Hãy lấy một con đường bất kì. Mỗi lần đã sang phải, nó chỉ trở lại được bằng một lần qua vạch sang trái. Vậy một con đường bắt đầu ở bên trái và kết thúc ở bên phải có số lần sang phải *nhiều hơn* số lần sang trái đúng một. Nó có ít nhất một lần. Một con đường quay về thì có số lần sang phải bằng số lần sang trái, và có thể có vài lần.

::: law law:top-upper-bound (Phép đếm không bao giờ quá nhỏ) {lean="none: một phép đếm số lần qua vạch của mỗi con đường, trong mô hình các quả cầu chuyển động với cân bằng ở vạch"}
Các phân tử chuyển động theo các định luật của Newton, và những phân tử đến từ bên trái cân bằng với thung lũng. Khi đó số lần qua vạch sang phải ít nhất bằng số phân tử đến nơi. Vậy hằng số tốc độ của @eq:top-rate là một *cận trên* của hằng số thật, dù vạch nằm ở đâu.
:::

Điều này biến một chỗ yếu thành một công cụ. Nếu vạch nào cũng đếm thừa, thì vạch có số đếm *nhỏ nhất* là vạch tốt nhất. Bạn được phép dời vạch và tìm nơi có dòng ít nhất.

::: example ex:top-line-beside (Một vạch đặt sai chỗ)
Một con đường đi qua một cái đỉnh trơn tru. Có người đặt vạch lệch sang bên cạnh một chút, ở nơi năng lượng thấp hơn $1\,kT$. Số đếm của người ấy lớn quá mấy lần?

Các trạng thái ở vạch của người ấy đầy hơn theo thừa số $\mathrm{e}^1 = 2{,}7$, còn cửa quay thì vẫn thế. Vậy số đếm lớn quá 2,7 lần. Những phân tử thừa ra đi đâu? Chúng có đủ năng lượng để tới vạch ấy, nhưng không đủ để tới đỉnh. Chúng trèo thêm một chút, quay đầu, và trở về qua vạch của người ấy.

*Nhìn lại.* Ở chỗ thấp hơn đỉnh $2\,kT$, số đếm lớn quá 7,4 lần. Chỗ đặt vạch quan trọng nhất khi cái đỉnh nhọn.
:::

::: figure fig:top-where-line {fig=p6-14-where-to-put-the-line width=1}
Trên, một ngọn đồi do chúng tôi đặt ra, với độ cao tính bằng $kT$. Dưới, số lần qua vạch sang phải mà bạn đếm được khi vạch nằm ở chỗ ấy, chia cho số phân tử đến nơi. Số đếm nhỏ nhất là ở đỉnh đồi.
:::

Trong một chất lỏng, mỗi phân tử bị xô đẩy liên tục, và nó có thể đi qua cái vạch tốt nhất nhiều lần. Khi ấy ngay cả số đếm nhỏ nhất cũng quá lớn. P4 có chữ $\kappa$ cho việc này (@sec:pas-come-back).

## Xuyên qua ngọn đồi {#sec:top-through-the-hill}

Cận trên có một điều kiện: "theo các định luật của Newton". Một nguyên tử hydrogen không giữ đúng các định luật ấy một cách chặt chẽ. Nó nhẹ đến mức có những nguyên tử đến được phía bên kia mà không có năng lượng của đỉnh. Đó là *đường hầm* của P4 (@sec:pas-tunnel). Chúng không hề đi qua vạch như một quả cầu, nên phép đếm bỏ sót chúng. Ở đây nó quá *nhỏ*.

Thiếu bao nhiêu? Hãy lấy một ngọn đồi trơn tru cao 36,8 kJ/mol, với cái đỉnh nhọn như đỉnh của ba nguyên tử hydrogen trong P4. Với một chiều, phương trình sóng có lời giải chính xác. @fig:top-through-hill cho phần lọt qua được, ở mỗi năng lượng. Với một quả cầu, nó bằng 0 ở dưới đỉnh và bằng 1 ở trên đỉnh. Với một nguyên tử hydrogen, nó là 0,09 ở 30 kJ/mol. Ở đó, một nguyên tử nặng gấp đôi có 0,03.

::: figure fig:top-through-hill {fig=p6-14-through-the-hill width=1}
Trái, phần lọt qua được một ngọn đồi trơn tru, theo năng lượng, cho một nguyên tử nhẹ và một nguyên tử nặng gấp đôi. Đường gạch: một quả cầu. Phải, đường hầm làm tốc độ của nguyên tử nhẹ tăng lên mấy lần, từ 300 đến 1500 K. Tính cho một ngọn đồi do chúng tôi đặt ra, theo một chiều.
:::

Ở 1000 K, đường hầm làm tốc độ của ngọn đồi này lớn hơn 1,26 lần. Ở 300 K, nó là 12 lần. Khi lạnh, gần như không ai có năng lượng của đỉnh, và số ít lẻn qua được làm nên cả dòng. Với $\ce{H + H2}$ thật, P4 tìm được một thừa số năm ở 300 K (@ex:pas-count-against-flask). Vậy ngọn đồi đơn giản của chúng ta đúng về chiều và sai về độ lớn. Con đường của ba nguyên tử không phải là một đường kẻ trên giấy. Tập Q16 làm việc này tốt hơn.

## Không ai lấp đầy lại cái đỉnh {#sec:top-too-few-collisions}

Điều kiện kia là cân bằng. Các trạng thái ở trên đỉnh phải được lấp đầy lại nhanh như chúng trống đi. Trong một chất khí loãng, một phân tử phải đợi lâu mới đến lần chạm tiếp theo, mà chỉ các lần chạm mới mang năng lượng tới (@fig:top-too-few). Những phân tử có đủ năng lượng đã ra đi, và ít phân tử mới đến thay. Cái đỉnh trống hơn Boltzmann nói, nên phép đếm lại quá lớn. P4, Chương 9 kể trọn câu chuyện này.

::: figure fig:top-too-few {fig=p6-14-too-few-collisions width=1}
Một chất khí đặc và một chất khí loãng. Ô vuông đầy đánh dấu những phân tử có đủ năng lượng để lên đỉnh. Trong chất khí loãng, chúng ra đi, và không ai kịp mang năng lượng mới tới. Hình vẽ minh hoạ.
:::

## Nhẹ và nặng {#sec:top-light-and-heavy}

Còn một điều nữa ẩn trong $\Delta E_0^\ddagger$. Nó được tính từ các *trạng thái thấp nhất*, chứ không từ đáy thung lũng. Một liên kết dao động ngay cả ở trạng thái thấp nhất của nó. Để làm việc này, một nguyên tử nhẹ cần nhiều năng lượng hơn một nguyên tử nặng.

::: example ex:top-lost-shake (Hydrogen và deuterium (đơteri))
Dao động thấp nhất của $\ce{H2}$ tốn 26,0 kJ/mol và của $\ce{D2}$ tốn 18,5 kJ/mol, tính từ các vạch ánh sáng [@huberherzberg2026]. Vì thế, $\ce{H2}$ có thể phản ứng nhanh hơn bao nhiêu?

Giả sử ở trên đỉnh, liên kết đã mất và không có gì thế chỗ dao động của nó. Khi ấy, trước khi lên đường, $\ce{H2}$ đã trèo sẵn cao hơn $\ce{D2}$ 7,5 kJ/mol. Với nó, ngọn đồi thấp hơn chừng ấy, và ở 298 K

$$ \mathrm{e}^{\qty{7.51}{}/\qty{2.479}{}} = 21. $$

*Nhìn lại.* Đây là một giới hạn. Ở một cái đỉnh thật, những dao động mới xuất hiện, và chúng cũng tốn nhiều hơn với nguyên tử nhẹ. Nếu một nửa độ chênh còn lại, thừa số là căn bậc hai của số trên, 4,5. Ở 1000 K, thừa số đầy đủ chỉ còn 2,5.
:::

::: figure fig:top-light-heavy {fig=p6-14-light-and-heavy width=1}
Các trạng thái thấp nhất của $\ce{H2}$ và $\ce{D2}$ trong cùng một thung lũng, và một cái đỉnh ở đó còn lại một nửa độ chênh. Phân tử nhẹ xuất phát từ chỗ cao hơn, nên ngọn đồi của nó thấp hơn.
:::

Vậy người ta nhìn tốc độ của hydrogen nhẹ và hydrogen nặng để biết ở trên đỉnh có một liên kết với hydrogen bị đứt hay không. Tập O3 dùng điều này như một thám tử.

## Ai sửa cái gì {#sec:top-who-repairs}

::: figure fig:top-who-repairs {fig=p6-14-who-repairs-what width=1}
Bốn chỗ sai của phép đếm: chiều của mỗi chỗ, khi nào nó lớn, và tập nào sửa nó.
:::

Hãy nhìn cột ghi các chiều trong @fig:top-who-repairs. Hai chỗ sai làm số đếm quá lớn, và một chỗ làm nó quá nhỏ. Chỗ thứ tư có thể theo cả hai chiều. Vậy một hằng số tính được mà khớp với số đo thì có thể đúng cả hai lần, mà cũng có thể sai cả hai lần. Để biết là trường hợp nào, bạn cần một nhiệt độ thứ hai hoặc một khối lượng thứ hai.

::: check chk:top-too-large-or-small
Với mỗi trường hợp, hãy nói phép đếm của @law:top-rate quá lớn hay quá nhỏ. *(a)* Một phân tử lớn lật mình trong một chất lỏng sánh. *(b)* Một nguyên tử hydrogen riêng lẻ đổi chỗ ở −150 °C. *(c)* Vạch được đặt ở nơi mà tấm bản đồ có một chỗ trũng nhỏ trên đường đi lên. *(d)* Các nguyên tử nặng phản ứng trong một chất khí đặc và nóng.
:::
