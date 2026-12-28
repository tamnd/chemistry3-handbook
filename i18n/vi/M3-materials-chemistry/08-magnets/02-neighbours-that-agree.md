---
title: Những hàng xóm đồng lòng
source: content/M3-materials-chemistry/08-magnets/02-neighbours-that-agree.md
source_hash: 8487f92e
translator: agent:vi-2026-12
reviewed_by: ""
---
Hãy lấy một tinh thể mà nguyên tử nào cũng có electron độc thân. Thường thì các moment của nó chỉ lung tung, và hơi ấm làm chúng xoay không ngừng. Trong sắt thì khác. Không cần từ trường nào từ bên ngoài, hàng chục nghìn nguyên tử xếp hàng chỉ cùng một hướng. Ai ra lệnh cho chúng?

## Đồng lòng hay chống nhau {#sec:dom-agree-or-disagree}

Hai hàng xóm có hai lựa chọn. Chúng có thể chỉ cùng một hướng, hoặc chỉ ngược nhau. Cách nào tốn ít hơn thì tuỳ các nguyên tử và tuỳ thứ nằm giữa chúng.

::: definition def:dom-ferromagnetism (Tính sắt từ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất rắn có **tính sắt từ** khi moment của các nguyên tử chỉ cùng một hướng mà không cần từ trường nào từ bên ngoài.
:::

Sắt, cobalt và nickel làm được thế ở nhiệt độ phòng. Nhiều oxide làm điều ngược lại: trong MnO, mỗi moment có các hàng xóm chỉ ngược với nó, và không còn lại gì. Các ferrite đứng ở giữa, với hai nhóm chỉ ngược nhau và không bằng nhau.

::: figure fig:dom-agree-or-disagree {fig=m3-08-agree-or-disagree width=1}
Ba kiểu trật tự. Tất cả đồng lòng, như trong sắt. Các hàng xóm triệt tiêu nhau, như trong MnO. Hai nhóm không bằng nhau và còn dư một phần, như trong một ferrite.
:::

## Không phải nhờ từ tính {#sec:dom-not-by-magnetism}

Hầu như ai cũng nghĩ đến điều này trước tiên. Nguyên tử là những nam châm nhỏ, và các nam châm nhỏ kéo nhau cho thẳng hàng. Đó là một ý hay, vì bạn thử nó được bằng một con số. Ta đã biết moment của một nguyên tử sắt và khoảng cách từ nó đến nguyên tử bên cạnh.

::: example ex:dom-not-by-magnetism (Hai nguyên tử như hai nam châm nhỏ)
*Câu hỏi.* Hai nguyên tử sắt cách nhau 248,2 pm, nằm nối đuôi nhau theo hướng của moment. Nếu chúng chỉ là những nam châm nhỏ, năng lượng nào giữ chúng thẳng hàng?

*Quy tắc.* Hai nam châm nhỏ có moment $m$, cách nhau $r$ và nối đuôi nhau, có năng lượng
$$ U = \frac{\mu_0m^2}{2\pi r^3}. $$

*Các con số.* Với $m = 2{,}17\,\mu_\mathrm{B} = \qty{2.01e-23}{J/T}$, ta được $U = \qty{5.3e-24}{J}$. Chia cho $k_\mathrm{B}$, đó là hơi ấm của 0,4 K.

*So sánh.* Sắt giữ trật tự của nó đến 1043 K. Từ tính của các nguyên tử yếu hơn mức ấy 2700 lần.

*Nhìn lại.* Một nguyên tử có tám hàng xóm gần và nhiều hàng xóm xa. Dù tất cả cùng giúp, mười hay hai mươi lần cũng không lấp được khoảng cách 2700 lần. Ý nghĩ này không đứng được.
:::

::: figure fig:dom-two-forces-compared {fig=m3-08-two-forces-compared width=1}
Ba năng lượng viết dưới dạng nhiệt độ, trên một trục có luỹ thừa của mười. Nếu nguyên tử chỉ là những nam châm nhỏ, sắt chỉ giữ được trật tự ở dưới một kelvin, lạnh hơn không khí lỏng rất nhiều.
:::

Vậy từ tính không làm nên nam châm. Thế thì cái gì?

## Những lực giữa các điện tích {#sec:dom-push-of-charges}

Câu trả lời có hai phần, và bạn đã biết cả hai. Phần thứ nhất là lực đẩy bình thường giữa các electron, vì tất cả đều mang điện tích âm. Phần thứ hai là nguyên lí Pauli: hai electron có cùng spin không bao giờ ở cùng một chỗ.

Hãy ghép chúng lại. Hai electron cùng spin tránh nhau. Lật một trong hai spin, và chúng không còn giữ khoảng cách ấy nữa. Vậy đám mây của hai electron có hình dạng khác, và mọi năng lượng điện giữa electron và hạt nhân thay đổi theo. Năng lượng của hai electron phụ thuộc vào spin của chúng, dù chẳng có lực từ nào xuất hiện. Khoảng chênh này đến từ sự trao đổi (@eq:spi-exchange-integral). Trong một nguyên tử helium có một electron được nâng lên, người ta đo được nó là 0,80 eV, và hai spin giống nhau thắng. Tập Q1 lần theo năng lượng này từng khoản một (@ex:spi-helium-pair), và ở đó câu chuyện ngắn quen thuộc, "chúng đẩy nhau ít hơn", hoá ra là quá ngắn.

Giữa các hàng xóm trong một chất rắn còn có người chơi thứ hai. Các electron cùng spin cần những orbital khác nhau, và điều đó có thể tốn năng lượng. Trong phần lớn chất rắn, cái giá này thắng, và các hàng xóm ghép đôi hoặc chỉ ngược nhau. Trong sắt, cobalt và nickel thì phần lợi thắng. Nhìn vào bảng tuần hoàn bằng mắt không thì không biết được bên nào thắng. Phải tính hoặc phải đo.

Điều bạn nên nhớ là độ lớn. Sự trao đổi đến từ lực điện giữa các điện tích, thứ lực giữ cho vật chất không rời ra. Bên cạnh nó, lực từ giữa các nguyên tử chỉ là một tiếng thì thầm. Với sắt, phần lợi cho một nguyên tử vào cỡ $k_\mathrm{B}T_\mathrm{C}$, khoảng $\qty{1.4e-20}{J}$ hay 9 kJ/mol. Như vậy là chưa đến một phần mười của một liên kết hoá học, mà hơn tiếng thì thầm hàng nghìn lần.

Sự trao đổi có cánh tay ngắn. Một nguyên tử cảm thấy các hàng xóm gần và hầu như không cảm thấy ai khác. Tiếng thì thầm có cánh tay dài: càng xa nó càng yếu, nhưng mọi nguyên tử của một mẩu lớn cộng lại với nhau. Hãy nhớ hai cánh tay này. Mục sau kể về cuộc giằng co giữa chúng.

## Khi quá nóng {#sec:dom-too-hot}

Hơi ấm lay các moment. Cứ mỗi bậc nhiệt độ lại có thêm vài moment đi lạc, và tổng của tất cả nhỏ dần. Lúc đầu mất ít, vì mỗi nguyên tử đi lạc được tám nguyên tử chưa lạc giữ lại. Nhưng khi nhiều nguyên tử đã lạc, các hàng xóm không còn giữ được ai. Vì thế trật tự sụp đổ mỗi lúc một nhanh, và đến một nhiệt độ thì mất hẳn.

::: law law:dom-curie (Nhiệt độ Curie) {lean="none: một quy luật rút ra từ các phép đo; mô hình trong hình tiếp theo minh hoạ nó chứ không chứng minh nó"}
Mỗi chất sắt từ có một nhiệt độ Curie $T_\mathrm{C}$. Dưới nhiệt độ ấy, moment của các hàng xóm chỉ cùng một hướng mà không cần từ trường. Trên nhiệt độ ấy, trật tự này không còn, và chất rắn chỉ bị nam châm hút rất yếu. Khi nguội đi, trật tự trở lại.
:::

| Chất rắn | $T_\mathrm{C}$, K | °C |
| --- | ---: | ---: |
| Cobalt | 1400 | 1127 |
| Sắt | 1043 | 770 |
| SmCo₅ | 1020 | 747 |
| Ferrite, BaFe₁₂O₁₉ | 742 | 469 |
| Nickel | 631 | 358 |
| Nd₂Fe₁₄B | 585 | 312 |

Các giá trị cho ba kim loại lấy từ [@jones2022], các giá trị khác từ [@skomski2001].

Một mô hình nhỏ cho thấy trật tự mất đi theo dáng nào. Cho mỗi moment chỉ có hai hướng, lên hoặc xuống. Và cho mỗi moment cảm thấy trung bình của tất cả các moment khác, như thể cả tinh thể là hàng xóm của nó. Nếu gọi mức trật tự là $m$, với $m=1$ khi trật tự hoàn toàn, thì mô hình nói
$$ m = \tanh\!\left(\frac{m\,T_\mathrm{C}}{T}\right). $$

::: figure fig:dom-heat-against-order {fig=m3-08-heat-against-order width=1 interactive=heat-against-order}
Mức trật tự theo nhiệt độ trong mô hình. Cả hai trục đều là tỉ lệ, nên một đường cong dùng được cho mọi chất rắn. Bên cạnh nó là hai điểm đo được.
:::

Mô hình đúng ở điều chính. Có một nhiệt độ rõ ràng, và đường cong rơi xuống đó như mép một vách đá. Ở 61 phần trăm của $T_\mathrm{C}$ vẫn còn 90 phần trăm trật tự. Ở 91 phần trăm của $T_\mathrm{C}$ thì còn một nửa.

Nó sai ở chi tiết. Với sắt ở 21 °C, mô hình cho 0,998. Đo được là $218{,}0/221{,}7 = 0{,}983$ [@jones2022; @danan1968]. Với nickel, nó cho 0,969, còn đo được là 0,943. Trong một tinh thể thật, nhiều hàng xóm có thể cùng ngả đi một chút, như cỏ trong gió. Làm thế tốn ít hơn là lật riêng một moment, mà mô hình thì không biết điều đó.

Sắt không chảy ra ở 770 °C. Các nguyên tử vẫn ở nguyên chỗ cũ. Chỉ có sự đồng lòng là mất.

::: figure fig:dom-check-hot-magnet {fig=m3-08-check-hot-magnet width=1}
Dùng cho câu hỏi thứ hai dưới đây. Đường cong của mô hình cho bốn chất rắn. Đường đứt nét đánh dấu 500 °C.
:::

::: check chk:neighbours-that-agree
1. Hai nam châm trên bàn hút nhau mạnh qua vài xentimét. Hai nguyên tử sắt, xét như hai nam châm, thì hút nhau gần như không đáng kể. Vì sao hai điều này không mâu thuẫn?
2. Một cảm biến phải làm việc ở 500 °C. Trong @fig:dom-check-hot-magnet, chất rắn nào trong bốn chất vẫn có thể là nam châm ở đó? Chất nào còn hơn một nửa trật tự của mình?
3. Gadolinium có $T_\mathrm{C} = 293$ K, tức là 20 °C [@wikipediacurietemperature2026]. Một mẩu gadolinium ở cạnh nam châm sẽ làm gì trong một căn hầm lạnh, và làm gì vào một ngày nóng?
:::
