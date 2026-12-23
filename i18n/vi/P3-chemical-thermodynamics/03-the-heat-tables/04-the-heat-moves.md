---
title: Nhiệt của phản ứng thay đổi
source: content/P3-chemical-thermodynamics/03-the-heat-tables/04-the-heat-moves.md
source_hash: 943b3260
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại với dự đoán của bạn. Ở 25 °C, phản ứng tạo ammonia toả 92 kJ. Trong nhà máy ở 450 °C, tức là 723 K, nó toả bao nhiêu? Nhiều người viết "vẫn thế, vì vẫn những liên kết ấy đứt ra và hình thành". Đó là một lí do hay, nhưng chưa phải là toàn bộ lí do.

## Hai đường đến cùng một đích {#sec:tab-two-ways}

Bắt đầu từ nitrogen và hydrogen nguội, kết thúc ở ammonia nóng. @fig:tab-two-ways có hai cách đi.

::: figure fig:tab-two-ways {fig=p3-03-two-ways-at-723 width=1}
Từ khí nguội đến ammonia nóng. Một đường làm ấm bốn mol khí trước. Đường kia cho phản ứng trước, rồi làm ấm hai mol. Tính bằng kJ, đúng tỉ lệ, từ các bảng của [@janaf1998].
:::

- *Làm ấm trước.* Bạn phải làm ấm 1 mol nitrogen và 3 mol hydrogen từ 298 K lên 723 K. Việc này tốn 49,9 kJ. Rồi chúng phản ứng ở 723 K, với lượng nhiệt mà ta đang tìm.
- *Phản ứng trước.* Phản ứng ở 298 K toả 91,8 kJ. Rồi bạn làm ấm 2 mol ammonia lên 723 K. Việc này tốn 36,0 kJ.

Hai đường có cùng điểm đầu và cùng điểm cuối, nên hai tổng bằng nhau:
$$ \qty{49.9}{} + \Delta H(\qty{723}{K}) = -\qty{91.8}{} + \qty{36.0}{}, \qquad \Delta H(\qty{723}{K}) = \qty{-105.7}{kJ/mol}. $$

Vậy phản ứng nóng toả *nhiều* nhiệt hơn, thêm 14 kJ, tức 15 phần trăm. Các liên kết gần như vẫn thế, nhưng trong hoá đơn còn một khoản nữa. Khí nóng mang năng lượng. Bốn mol khí nóng mang nhiều hơn hai mol ammonia nóng, và phần chênh lệch trở ra dưới dạng nhiệt. (Bảng JANAF bắt đầu từ −91,80 chứ không phải −91,88. Chênh lệch 0,08 này không liên quan đến câu hỏi của ta.)

## Quy tắc {#sec:tab-kirchhoff}

Bước nhiệt độ nào, dù nhỏ đến đâu, bạn cũng làm được như thế.

::: derivation der:tab-kirchhoff (Nhiệt của phản ứng thay đổi theo nhiệt độ ra sao) {lean="none: vòng khép kín là định luật Hess, một định luật vật lí; phần còn lại là một tổng"}
Lấy một phản ứng ở nhiệt độ $T$, rồi lại ở $T + \mathrm{d}T$. Hãy đi từ chất phản ứng nguội đến sản phẩm ấm theo hai đường.

Làm ấm trước: chất phản ứng nhận $C_p(\text{chất phản ứng})\,\mathrm{d}T$, rồi phản ứng với $\Delta H(T + \mathrm{d}T)$. Phản ứng trước: $\Delta H(T)$, rồi sản phẩm nhận $C_p(\text{sản phẩm})\,\mathrm{d}T$. Hai tổng bằng nhau, nên
$$ \Delta H(T + \mathrm{d}T) - \Delta H(T) = \bigl[C_p(\text{sản phẩm}) - C_p(\text{chất phản ứng})\bigr]\,\mathrm{d}T. $$
Gọi phần trong ngoặc là $\Delta C_p$. Đó là một tổng với các hệ số của phương trình, sản phẩm trừ chất phản ứng, y như với $\Delta H$. Khi ấy
$$ \frac{\mathrm{d}\Delta H}{\mathrm{d}T} = \Delta C_p. $$ {#eq:tab-kirchhoff}
Với một bước lớn, bạn cộng các bước nhỏ lại, và đó là diện tích dưới một đường cong:
$$ \Delta H(T_2) = \Delta H(T_1) + \int_{T_1}^{T_2} \Delta C_p\,\mathrm{d}T. $$ {#eq:tab-kirchhoff-area}

*Dùng được ở đâu.* Giữa $T_1$ và $T_2$ không chất nào được nóng chảy hay sôi. Nếu có, nhiệt nóng chảy hoặc nhiệt hoá hơi của nó thêm vào thành một bậc nhảy.

*Ba lần kiểm tra.* Nếu làm ấm sản phẩm và làm ấm chất phản ứng tốn như nhau, $\Delta H$ giữ nguyên. Nếu làm ấm sản phẩm rẻ hơn, $\Delta C_p$ âm, và một phản ứng toả nhiệt sẽ toả nhiều hơn. Còn J/(mol K) nhân với K thì ra J/mol.
:::

Phương trình này mang tên Gustav Kirchhoff. Ta gọi tên nó một lần, rồi cứ thế mà dùng.

Lấy $\Delta C_p$ ở đâu? Bạn cần nhiệt dung của từng khí, và @fig:tab-cp có năm khí.

::: figure fig:tab-cp {fig=p3-03-cp-of-five-gases width=1}
Nhiệt dung của năm chất khí ở áp suất không đổi. Đến 700 K, hydrogen và nitrogen hầu như không thay đổi. Ammonia thì đi lên. Các điểm và các đường lấy từ các bảng của [@janaf1998].
:::

::: example ex:tab-kirchhoff-ammonia (Phản ứng tạo ammonia ở 450 °C)
*Bên trong ranh giới:* các khí của phản ứng, tất cả ở cùng nhiệt độ. *Đi qua ranh giới:* nhiệt, ở áp suất không đổi.

Ở 298 K, nhiệt dung là 29,12 với nitrogen, 28,84 với hydrogen và 35,65 với ammonia, tính bằng J/(mol K). Vậy
$$ \Delta C_p = 2 \times \qty{35.65}{} - \qty{29.12}{} - 3 \times \qty{28.84}{} = \qty{-44.3}{J/(mol K)}. $$
*Câu trả lời thứ nhất.* Cứ làm như con số này không đổi. Từ 298 K đến 723 K là 425 K, nên
$$ \Delta H(\qty{723}{K}) = -\qty{91.8}{} - \qty{0.0443}{} \times 425 = \qty{-110.6}{kJ/mol}. $$
*Câu trả lời tốt hơn.* $\Delta C_p$ có đứng yên đâu. Trong @fig:tab-cp ammonia đi lên, nên khoảng cách hẹp dần, từ −44 ở 298 K còn −21 ở 723 K. Diện tích giữa hai đường cong là 13,9 kJ, và
$$ \Delta H(\qty{723}{K}) = -\qty{91.8}{} - \qty{13.9}{} = \qty{-105.7}{kJ/mol}. $$
Đúng bằng kết quả của hai đường đi. Câu trả lời thứ nhất đi đúng hướng, nhưng quá đà 5 kJ.
:::

::: figure fig:tab-area {fig=p3-03-delta-cp-as-area width=1}
Đường trên là phần làm ấm chất phản ứng tốn, 1 mol nitrogen và 3 mol hydrogen. Đường dưới là phần làm ấm 2 mol ammonia tốn. Diện tích ở giữa là phần thay đổi của $\Delta H$. Tính từ [@janaf1998].
:::

@fig:tab-with-temperature có cả hai câu trả lời, ở mọi nhiệt độ từ 298 K đến 800 K. Với một bước một trăm kelvin, câu trả lời đơn giản đủ tốt cho phần lớn công việc. Với một lò nung thì không.

::: figure fig:tab-with-temperature {fig=p3-03-heat-with-temperature width=1 interactive=p3-heat-and-temperature}
Nhiệt của phản ứng tạo ammonia theo nhiệt độ. Đường liền nét: từ các bảng. Đường đứt nét: dùng $\Delta C_p$ của 298 K cho cả quãng. Trong hình động, bạn chọn nhiệt độ.
:::

## Vì sao đường của ammonia đi lên? {#sec:tab-store}

@fig:tab-store vẽ ý này bằng hình. Khi bạn làm ấm hydrogen hay nitrogen, các phân tử bay nhanh hơn và xoay nhanh hơn. Ở những nhiệt độ này chúng chỉ làm được có thế. Phân tử ammonia còn biết gập, như chiếc ô trước gió. Ở dưới nhiệt độ phòng, nó hầu như không gập. Khí càng nóng thì càng nhiều phân tử gập, và việc gập lấy một phần nhiệt. Vì vậy thêm một kelvin nữa lại tốn hơn.

::: figure fig:tab-store {fig=p3-03-why-more-ways-to-store width=1}
Nhiệt đi đâu trong hai chất khí. Cả hai phân tử đều bay và xoay. Ammonia còn gập, khí càng nóng càng gập nhiều. Các mũi tên chỉ để gợi ý, không theo tỉ lệ.
:::

Vì sao phải đợi đến nhiệt độ cao hơn phân tử mới gập? Muốn trả lời thì cần các bậc năng lượng, và chuyện đó ở tập P6. Ở đây có đường cong đo được là đủ.

## Một bậc nhảy giữa đường {#sec:tab-jump}

Quy tắc đòi rằng không có gì nóng chảy hay sôi. Hydrogen và oxygen tạo ra nước. Dưới 100 °C nước là chất lỏng, trên đó là hơi. @fig:tab-jump có nhiệt của phản ứng này từ 25 °C đến 225 °C.

::: figure fig:tab-jump {fig=p3-03-jump-at-boiling width=0.95}
Nhiệt khi tạo ra 1 mol nước ở 1 bar. Tại 100 °C, đường nhảy lên một bậc bằng nhiệt hoá hơi. Tính từ [@janaf1998] và nhiệt dung của nước lỏng.
:::

Ở bên trái, đường đi lên 32 J/(mol K), vì làm ấm nước lỏng rất tốn. Rồi đến một bậc nhảy khoảng 41 kJ/mol, vì hơi nước ra đi mà vẫn mang theo nhiệt hoá hơi. Sau bậc nhảy, đường đi xuống thoai thoải. Vậy một dòng trong bảng mà không ghi thể thì chẳng dùng được: đó là nước lỏng hay hơi nước? Câu trả lời làm nhiệt thay đổi 15 phần trăm.

::: check chk:tab-moves
1. @fig:tab-check-way có nhiệt dung của hai phản ứng do chúng tôi đặt ra, chất phản ứng so với sản phẩm. Với mỗi phản ứng: khi nhiệt độ tăng, $\Delta H$ đi lên hay đi xuống?
2. Một phản ứng có $\Delta H = -100$ kJ/mol ở 300 K, và $\Delta C_p = +20$ J/(mol K). $\Delta H$ ở 800 K là bao nhiêu? Phản ứng toả nhiều nhiệt hơn hay ít hơn?
3. Hai đường cong trong @fig:tab-area tiến lại gần nhau khi nóng lên. Ở nhiệt độ mà chúng gặp nhau, đường liền nét của @fig:tab-with-temperature làm gì?
4. "Ở 723 K phản ứng tạo ammonia toả nhiều nhiệt hơn, vậy nên cho nó chạy nóng." Câu này đã quên không hỏi điều gì?
:::

::: figure fig:tab-check-way {fig=p3-03-check-which-way-it-moves width=1}
Cho @chk:tab-moves. Hai phản ứng, A và B. Đường liền nét là của sản phẩm, đường đứt nét là của chất phản ứng.
:::

Từ đầu đến giờ, bạn giữ sản phẩm ở một nhiệt độ đã chọn và để nhiệt đi ra. Nếu làm ngược lại thì sao? Giữ hết nhiệt ở bên trong, rồi hỏi sản phẩm nóng đến đâu.
