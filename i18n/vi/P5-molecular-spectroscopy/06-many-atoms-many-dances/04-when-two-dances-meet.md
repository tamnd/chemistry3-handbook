---
title: Khi hai điệu múa gặp nhau
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/04-when-two-dances-meet.md
source_hash: 8796cfa6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai đài phát thanh ở hai tần số gần như nhau thì quấy rối nhau. Hai điệu múa có năng lượng gần như nhau cũng vậy. Chúng trộn vào nhau, và sau đó không điệu nào còn đứng ở chỗ cũ.

## Hai mức đẩy nhau {#sec:nmd-two-that-push}

Trong F1, bạn đã có hai trạng thái, mỗi trạng thái một mức, và một sự ghép giữa chúng (@eq:eig-levels). Kết quả đủ ngắn để thuộc lòng, và nó cũng dùng được cho các điệu múa.

::: law law:nmd-two-that-meet (Hai mức gặp nhau) {evidence=lab:nmd-foretell-light-water lean="none: nhắc lại từ F1, các trị riêng của một ma trận hai hàng"}
Hai mức cách nhau $\Delta$, và sự ghép giữa chúng là $w$. Khi ấy hai mức mà bạn tìm thấy cách nhau
$$ d = \sqrt{\Delta^2 + 4w^2}, $$ {#eq:nmd-push}
còn điểm giữa của chúng không dời đi.

*Giới hạn:* chỉ có hai mức này. Một mức thứ ba ở gần cũng sẽ đẩy.

*Bằng chứng:* hai vạch của nước trở thành hai vạch của nước nặng một nửa khi làm cho $\Delta$ lớn lên (@sec:nmd-hod).
:::

::: figure fig:nmd-push {fig=p5-06-two-levels-that-push width=1}
Hai mức đến gần nhau. Không có sự ghép thì chúng sẽ cắt nhau (nét đứt). Có sự ghép thì chúng đẩy nhau ra, và khoảng cách nhỏ nhất là $2w$. Sự ghép trong hình này là sự ghép của @ex:nmd-one-line-too-many.
:::

Hãy nhìn hai đầu của công thức này. Khi $\Delta$ bằng 0, khoảng cách là $2w$, và mỗi điệu múa là một nửa của điệu này cộng một nửa của điệu kia. Khi $\Delta$ lớn hơn $w$ nhiều, các mức hầu như không dịch chuyển, và mỗi điệu múa giữ hình dạng riêng. Vậy câu hỏi quan trọng lúc nào cũng là một: *sự ghép lớn hơn hay nhỏ hơn khoảng cách?*

Hai bên của phân tử nước là trường hợp thứ nhất. Hai liên kết có cùng một nốt, $\Delta$ bằng 0, và $2w$ là 99 cm⁻¹. Nước nặng một nửa là trường hợp thứ hai. Sự ghép lớn gần như trước, nhưng $\Delta$ là 1000 cm⁻¹. Công thức nói $\sqrt{1000^2 + 99^2} = 1005$, nên mỗi vạch dịch đi chưa đến ba đơn vị.

## Thừa một vạch {#sec:nmd-fermi}

Carbon dioxide có *một* điệu múa trong đó cả hai liên kết cùng dài ra. Chúng ta đã đặt nó ở 1337 cm⁻¹. Nó tối trong ánh sáng hồng ngoại, nhưng có một loại ánh sáng khác cho thấy nó (Chương 7). Và ở đó người ta thấy *hai* vạch mạnh, ở 1285 và ở 1388 cm⁻¹ [@nistco2vib2026]. Không có vạch nào đứng ở 1337.

Có ai đếm sai chăng? Không. Hãy nhìn dao động uốn. Một bậc của nó cần 667,4 cm⁻¹. *Hai* bậc cần 1334,8. Hoàn toàn do ngẫu nhiên, năng lượng này gần đúng bằng một bậc của dao động kéo dãn. Vậy hai trạng thái đứng ở gần như cùng một mức: một bậc của dao động kéo dãn, và hai bậc của dao động uốn. Chúng đẩy nhau.

::: figure fig:nmd-fermi {fig=p5-06-fermi-pair-of-co2 width=1}
Trái: điều bạn dự đoán, một vạch duy nhất. Phải: hai vạch đo được [@nistco2vib2026]. Vạch xám là điểm giữa của chúng, và vạch nét đứt là hai lần dao động uốn.
:::

::: definition def:nmd-fermi-pair (Cộng hưởng Fermi) {lean="none: một định nghĩa"}
**Cộng hưởng Fermi** là sự ghép giữa một bậc duy nhất của một điệu múa với một trạng thái mà trong đó một điệu múa khác đã đi hai bậc, hoặc hai điệu múa khác đã đi mỗi điệu một bậc, ở năng lượng gần như nhau. Hai vạch hiện ra gọi là *cặp Fermi*.
:::

Enrico Fermi tìm ra lời giải thích này năm 1931 cho chính chất khí này [@fermi1931] [@wikipediafermiresonance2026]. Để có sự ghép ấy, những lò xo kéo tỉ lệ với độ dãn thì không đủ. Chúng giữ cho mỗi điệu múa mãi mãi chỉ có một mình. Nhưng khi phân tử carbon dioxide uốn mạnh, các liên kết của nó cảm thấy điều ấy, và phần nhỏ này của các lực nối hai trạng thái lại.

::: example ex:nmd-one-line-too-many (Lực đẩy mạnh đến đâu?)
Các vạch đứng ở 1285,40 và 1388,15 cm⁻¹. Bạn học được gì từ hai con số này?

Trước hết là ước đoán. Nếu câu chuyện là đúng thì điểm giữa của hai vạch phải ở đâu?

Phép tính. Điểm giữa là $(1285{,}40 + 1388{,}15)/2 = 1336{,}8$. Một trong hai trạng thái khi chưa có sự ghép thì ta biết: hai lần dao động uốn, 1334,8. Trạng thái kia, dao động kéo dãn, phải đứng gần nó, nếu không thì hai bên đã không trộn vào nhau. Hai vạch cách nhau 102,75, còn $\Delta$ thì nhỏ. Vậy $w \approx 102{,}75/2 = 51$ cm⁻¹.

*Nhìn lại.* Câu chuyện này có hơn một câu chuyện không? Đây là một phép thử. Hãy thay nguyên tử carbon bằng carbon-13. Trong dao động kéo dãn cùng nhịp, carbon không chuyển động, nên mức này đứng yên. Dao động uốn làm carbon chuyển động nhiều nhất, và nó tụt xuống 648,91 [@shimanouchi1972]. Hai lần dao động uốn tụt 36,9. Điểm giữa của cặp phải tụt một nửa số đó, 18,5 cm⁻¹. Cặp vạch đo được nằm ở 1266,03 và 1369,90 [@shimanouchi1972]. Điểm giữa của nó là 1318,0. Nó đã tụt 18,8.
:::

Đó là lí do chúng tôi lấy 1337 cho dao động kéo dãn trong @ex:nmd-carbon-dioxide. Đó là một lựa chọn tốt, nhưng không hoàn hảo. Ta không biết chính xác dao động kéo dãn sẽ đứng ở đâu nếu không ai đẩy nó.

Làm sao tìm ra một cặp như thế trong một phổ chưa biết? Hãy tìm hai vạch ở chỗ bạn dự đoán một vạch. Rồi tìm một vạch thấp hơn, đứng ở một nửa điểm giữa của chúng. Và hãy hỏi F7 xem hai trạng thái ấy có trộn được với nhau không: chỉ những trạng thái thuộc cùng một hàng của bảng mới trộn được (@prop:see-same-row-may-mix).

## Cái ô lật ngược {#sec:nmd-umbrella}

Ammonia có hình một cái ô dẹt, với nguyên tử nitơ ở trên đỉnh. Trong một trong sáu điệu múa của nó, cái ô mở ra rồi khép lại. Nếu mở quá rộng, nó lật ngược. Chất khí này độc và làm bỏng mắt và phổi [@njammonia2016], và ở đây nó chỉ là một hàng con số.

Có hai chỗ bằng nhau cho nguyên tử nitơ, mỗi chỗ ở một phía của ba nguyên tử H. Giữa hai chỗ là một ngọn đồi. Hạt có thể đi xuyên qua ngọn đồi, như bạn đã biết từ Q1. Vậy ta có hai trạng thái bằng nhau, "lên" và "xuống", với $\Delta$ = 0, và một sự ghép nhỏ xuyên qua ngọn đồi. @law:nmd-two-that-meet nói điều gì phải xảy ra: mỗi mức trở thành một cặp, và khoảng cách trong cặp là $2w$.

::: figure fig:nmd-umbrella {fig=p5-06-umbrella-of-ammonia width=1}
Thung lũng của cái ô với ngọn đồi ở giữa, vẽ tay và không theo tỉ lệ. Bốn mức là số đo, và khoảng cách giữa chúng ghi ở bên cạnh [@nistvibtables2026] [@wikipediaammonia2026]. Các mũi tên là hai vạch trong ánh sáng hồng ngoại.
:::

Ở trạng thái thấp nhất, cặp mức chỉ rộng 0,79 cm⁻¹. Lên một bậc thì cặp rộng 36 cm⁻¹, vì ở đó ngọn đồi mỏng hơn. Ánh sáng đưa phân tử từ nửa dưới của cặp này lên nửa trên của cặp kia, hoặc từ nửa trên lên nửa dưới. Vậy có hai vạch:
$$ \qty{968.3}{} - 0 = \qty{968.3}{}, \qquad \qty{932.5}{} - \qty{0.8}{} = \qty{931.7}{}\ \text{cm}^{-1}. $$

Một điệu múa đáng lẽ cho một vạch lại cho hai. Bạn thấy cả hai mà không cần phép tính nào. Đó là hai chỗ rộng và sâu trong một khu rừng vạch mảnh (@fig:nmd-needles). Nếu trên đường đi của ánh sáng có ít khí hơn thì chúng sẽ là hai cái kim nhọn, và chúng ta gọi chúng như thế.

::: figure fig:nmd-needles {fig=p5-06-ammonia-has-two-needles width=1}
Dải của cái ô trong khí ammonia. Chúng tôi đọc từ đường cong in trong một bản báo cáo năm 1960 [@plyler1960], nên các vị trí đúng đến khoảng 2 cm⁻¹. Hai cái kim đứng gần 931 và 965 cm⁻¹. Ở đó nhiều ánh sáng bị hấp thụ đến nỗi đường cong bẹt ra ở chỗ thấp nhất.
:::

Hai cái kim đứng hơi lệch sang phải so với hai con số chúng ta vừa tính, cái kim trên lệch 3 cm⁻¹. Mỗi cái kim là một đám đông gồm vạch của những phân tử quay nhanh chậm khác nhau. Con số 968,3 dành cho phân tử không quay. Đó là mép của đám đông, không phải đỉnh của nó.

Vậy "thừa một vạch" có thể có hai lí do, một cặp gồm hai điệu múa khác nhau hoặc một cặp gồm hai chỗ bằng nhau. Trong cả hai trường hợp, hai mức đã gặp nhau.

::: figure fig:nmd-check-too-many {fig=p5-06-check-too-many-lines width=1}
Cho phần tự kiểm tra: một chất khí tự nghĩ ra có bốn điệu múa, và năm vạch.
:::

::: check chk:nmd-too-many (Tự kiểm tra)
1. Chất khí trong @fig:nmd-check-too-many có bốn điệu múa. Hai vạch nào thuộc về nhau, và vạch nào khác cho bạn biết điều ấy?
2. Không có sự ghép thì hai mức cách nhau 30 cm⁻¹, và sự ghép là 20 cm⁻¹. Bạn tìm thấy chúng cách nhau bao xa?
3. Trong một phân tử, cặp mức của cái ô rộng 0,001 cm⁻¹ chứ không phải 0,79. Ngọn đồi của nó cao hơn hay thấp hơn ngọn đồi của ammonia?
:::
