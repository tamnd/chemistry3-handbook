---
title: Một ngọn đèn trong sương mù
source: content/Q2-computational-chemistry/04-finding-the-minimum/01-one-lamp-in-the-fog.md
source_hash: "ef638b5c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn đèn soi thấy gì? Trong mục này, bạn đọc các lực trong kết quả in ra của một chương trình và nói xem từng nguyên tử đi về phía nào. Bạn cũng thấy vì sao một chương trình có được tất cả các lực ấy với giá rẻ.

## Một độ cao và chín độ dốc {#sec:min-lamp}

Hãy lấy một phân tử nước có hình dạng xấu. Cả hai liên kết dài 120 pm, và góc là 90°. Phương pháp Hartree-Fock với bộ hàm cc-pVDZ cho năng lượng $E = -75{,}94305\,E_\mathrm{h}$. Đó là một độ cao, và tự nó không nói gì về đường đi.

Bây giờ hãy dời một nguyên tử đi một chút. Năng lượng thay đổi. Nếu nó tăng khi nguyên tử đi sang phải thì bên trái là hướng tốt. Mỗi nguyên tử trong phân tử có ba hướng, nên với $N$ nguyên tử có $3N$ độ dốc như thế, và với nước là chín.

::: definition def:min-gradient (Gradient và lực) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Gradient* $\mathbf g$ của một phân tử là danh sách $3N$ độ dốc của năng lượng, mỗi độ dốc cho một toạ độ của một nguyên tử. *Lực* lên các nguyên tử là cùng danh sách ấy với dấu ngược lại, $\mathbf F = -\mathbf g$. Độ dốc chỉ lên dốc, còn lực chỉ xuống dốc.
:::

::: figure fig:min-nine-numbers {fig=q2-04-nine-numbers width=1}
Các độ dốc của phân tử nước xấu, đúng như chương trình in ra, tính bằng $E_\mathrm{h}$/bohr. Bên cạnh là các lực vẽ thành mũi tên. HF/cc-pVDZ, chúng tôi tự tính.
:::

::: example ex:min-read-forces (Đọc chín con số)
*Từng nguyên tử của @fig:min-nine-numbers đi về phía nào, và lực đẩy mạnh bao nhiêu?*

*Nguyên tử hydrogen H1.* Nó nằm trên trục $x$, cách nguyên tử oxygen 120 pm về bên phải. Các độ dốc của nó là +0,1292 theo $x$ và +0,0091 theo $y$. Vậy năng lượng *tăng* khi nó đi sang phải. Lực hướng sang trái, về phía nguyên tử oxygen. Liên kết quá dài.

*Con số nhỏ.* Theo $y$, lực là −0,0091, nên H1 còn bị đẩy xuống một chút, ra xa nguyên tử hydrogen kia. Góc quá nhỏ.

*Nguyên tử oxygen.* Các độ dốc của nó là −0,1383 theo $x$ và theo $y$. Lực hướng sang phải và lên trên, vào giữa hai nguyên tử hydrogen.

*Một phép thử không mất gì.* Hãy cộng ba con số theo $x$: $-0{,}1383 + 0{,}1292 + 0{,}0091 = 0{,}0000$. Mọi lực của một phân tử tự do cộng lại bằng không. Nếu không thế, phân tử có thể tự đẩy mình bay đi.

*Mạnh bao nhiêu?* Một $E_\mathrm{h}$/bohr là 82,4 nanôniutơn. Vậy liên kết kéo với lực
$$ \qty{0.129}{} \times \qty{82.4}{nN} = \qty{10.6}{nN}. $$
Con số ấy nhỏ, nhưng proton có rất ít khối lượng. Nếu không có phần còn lại của phân tử, lực này sẽ cho nó thêm $6 \times 10^{18}$ mét trên giây trong mỗi giây.
:::

::: figure fig:min-forces-sum {fig=q2-04-forces-sum-to-zero width=1}
Ba lực của phân tử nước xấu. Đặt nối đuôi nhau, chúng quay về chỗ xuất phát.
:::

Bạn thấy chương trình đã nói hai điều về phân tử, bằng ngôn ngữ riêng của nó. Các liên kết quá dài, và góc quá nhỏ. Cả hai đều đúng.

## Độ dốc là một hiệu số {#sec:min-slope-difference}

Độ dốc từ đâu mà có? Bạn đã biết cách đơn giản từ tập F1. Tính năng lượng ở chệch sang trái một chút và chệch sang phải một chút, trừ cho nhau, rồi chia cho quãng đường ở giữa.

::: figure fig:min-slope-difference {fig=q2-04-slope-as-a-difference width=1}
Năng lượng của nước khi một liên kết $\ce{O-H}$ bị kéo. Hai điểm gần nhau cho độ dốc ở khoảng giữa. HF/cc-pVDZ, chúng tôi tự tính.
:::

::: example ex:min-slope-difference (Một độ dốc từ hai năng lượng)
*Một liên kết $\ce{O-H}$ của nước bị kéo dọc theo $x$, phần còn lại giữ nguyên. Chương trình cho −76,025691 $E_\mathrm{h}$ ở 98 pm và −76,021740 $E_\mathrm{h}$ ở 102 pm. Độ dốc ở 100 pm lớn bao nhiêu?*

*Quãng đường.* Một bohr là 52,918 pm. Từ 98 đến 102 pm là $4/52{,}918 = 0{,}07559$ bohr.

*Độ dốc.* Hai năng lượng khác nhau 0,003951 $E_\mathrm{h}$, nên
$$ g = \frac{\qty{0.003951}{}}{\qty{0.07559}{}} = \qty{0.0523}{}\,E_\mathrm{h}/\mathrm{bohr}. $$

*So sánh.* Chương trình cho độ dốc ở 100 pm là 0,0527. Ta lệch một phần trăm, vì đường cong uốn đi giữa hai điểm. Nếu hai điểm cách nhau 0,4 pm thì sai số sẽ nhỏ hơn một trăm lần. Nhưng khi ấy hai năng lượng chỉ khác nhau từ chữ số thập phân thứ tư, và chương trình phải tính chúng thật cẩn thận.
:::

Với một liên kết thì cách này ổn. Nhưng nước có chín độ dốc, và mỗi độ dốc cần hai năng lượng. Thế là 18 phép tính cho một bước đi. Ethanol cần 54, còn alanine cần 78. Kế hoạch nào cũng sẽ chết vì chuyện này.

Lối ra là một trong những món hời nhất của ngành này. Chương trình biết công thức nó dùng để tính năng lượng, và nó có thể lấy độ dốc của công thức ấy theo các quy tắc trên giấy, từng mảnh một, như bạn làm trong giải tích. Trong phương pháp Hartree-Fock, phần lớn công việc đã xong khi có năng lượng. Vì thế *tất cả* $3N$ độ dốc gộp lại tốn chừng bằng vài năng lượng, dù có bao nhiêu nguyên tử.

::: figure fig:min-price-of-slope {fig=q2-04-price-of-a-slope width=1}
Thời gian cho một năng lượng và cho tất cả các độ dốc của ethanol và butane, trong hai bộ hàm. Bên cạnh là giá của các độ dốc nếu tính bằng hiệu số. HF, chúng tôi tự tính trên một máy chủ.
:::

Trong bộ lớn hơn, một năng lượng của ethanol mất 2,4 s của bộ xử lí, và cả 27 độ dốc gộp lại mất 5,2 s. Đó là giá của chừng hai năng lượng. Tính bằng hiệu số thì bạn phải trả cho 54 năng lượng, tức là hơn hai phút. Với butane, một năng lượng mất 8,0 s và cả 42 độ dốc mất 21 s, còn bằng hiệu số thì là 84 năng lượng và mười một phút. Các thời gian này chỉ là thô, vì trên cùng máy chủ còn có những chương trình khác đang chạy. Bạn thấy rõ điều đó ở bộ nhỏ, nơi phân tử lớn hơn lại có vẻ rẻ hơn.

(Ethanol là chất lỏng còn butane là chất khí, và cả hai đều dễ bắt lửa [@cameoethanol2026; @cameobutane2026]. Trong chương này, chúng chỉ là những danh sách vị trí.)

## Chuyến đi có một cái tên {#sec:min-optimization}

Bây giờ bạn có mọi thứ mà cô gái trên núi có: một độ cao, một độ dốc theo mỗi hướng, và quyền được bước đi.

::: definition def:min-optimization (Tối ưu hoá cấu trúc) {lean="none: một định nghĩa, không có gì để chứng minh"}
Việc **tối ưu hoá cấu trúc** thay đổi chỗ của các hạt nhân từng bước một, cho đến khi năng lượng không giảm nữa. Ở mỗi bước, một chương trình tính năng lượng và các độ dốc, và một quy tắc biến chúng thành bước tiếp theo.
:::

Hai người thợ chia nhau việc này. Một người là chương trình lo cho các electron. Nó nhận các vị trí và trả lại một độ cao cùng các độ dốc. Nó chậm và chính xác, và nó không nhớ gì về chỗ trước, ngoài một phỏng đoán đầu tiên tốt cho các orbital. Người kia là người đi bộ. Người này không biết gì về electron. Nhận được các con số, người ấy nói phải đi đâu tiếp, chỉ trong một phần nghìn giây.

Với bạn, đây là tin tốt. Người đi bộ không cần biết độ cao đến từ một phân tử hay từ một công thức trên trang giấy. Vì thế bạn có thể học mọi điều về cách đi trên một vùng đất mà bạn vẽ ra được.

::: check chk:min-forces
1. Một nguyên tử hydrogen có các độ dốc 0,000, −0,020 và 0,000. Nó bị đẩy về phía nào?
2. Một chương trình in ra độ dốc của hai trong ba nguyên tử của nước: (0,03; 0,00; 0,00) và (−0,01; 0,02; 0,00). Độ dốc của nguyên tử thứ ba là bao nhiêu?
3. Methanol, $\ce{CH3OH}$, có bao nhiêu độ dốc? Nếu tính bằng hiệu số thì bạn cần bao nhiêu năng lượng? (Methanol là chất độc, có thể gây mù và gây chết người [@pubchemmethanol2026]. Ở đây nó chỉ là một công thức.)
4. Trong @fig:min-check-which-way, mũi tên nào thuộc về lỗi nào: liên kết quá ngắn, liên kết quá dài, góc quá lớn?
:::

::: figure fig:min-check-which-way {fig=q2-04-check-which-way width=1}
Ba phân tử nước, mỗi phân tử có một lỗi trong hình dạng. Các mũi tên là lực.
:::
