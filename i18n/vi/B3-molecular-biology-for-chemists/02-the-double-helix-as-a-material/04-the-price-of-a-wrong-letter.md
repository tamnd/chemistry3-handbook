---
title: Cái giá của một chữ sai
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/04-the-price-of-a-wrong-letter.md
source_hash: 66bfc6d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Các liên kết hydrogen chọn base bạn. Chúng ta đã nói đến thế, và bây giờ ta hỏi chúng chọn *giỏi* đến đâu. Không ai hoàn hảo, và một cặp sai không bị cấm. Nó chỉ tốn một cái giá. Giá ấy bao nhiêu thì quyết định nó xảy ra thường đến đâu, và riêng ý nghĩ này gánh một nửa tập sách.

## Một cặp sai trông ra sao? {#sec:dhm-wrong-pairs}

::: definition def:dhm-mismatch (Cặp base sai) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cặp base sai**, gọi tắt là cặp sai, là một chỗ trong chuỗi xoắn kép mà hai base đứng đối diện nhau không phải là A với T và cũng không phải là G với C.
:::

::: figure fig:dhm-right-and-wrong {fig=b3-02-right-and-wrong-pairs width=1}
Hai cặp đúng và hai cặp sai, vẽ vào cùng một khung. G với T có hai liên kết hydrogen, giống như A với T. Nhưng muốn tạo được chúng, hai base phải trượt đi so với nhau, và cặp ấy ra khỏi khung. A với C được vẽ như khi ở trong nước trung tính, với một liên kết.
:::

Hãy lấy G và T. Để nguyên thì hai mép của chúng không vừa nhau. Nếu T dời một chút vào rãnh lớn và G dời một chút vào rãnh nhỏ, thì hai liên kết hydrogen tốt được tạo ra (@fig:dhm-right-and-wrong). Vậy một cặp G với T có số liên kết hydrogen đúng bằng một cặp A với T. Nếu liên kết là tất cả, không ai phân biệt được hai cặp ấy. Cái sai là *vị trí* của hai phân tử đường. Các cặp đúng đều có cùng bề rộng và cùng các góc (@sec:dna-one-width). Cặp này thì không. Khung chuỗi phải cong đi một chút, và tấm bên trên cùng tấm bên dưới nằm không khít lên nó.

Vì thế cái giá không phải là một con số cố định. Nó phụ thuộc vào hàng xóm. Ở một chỗ tốt, một cặp G với T vẫn còn *giữ* được một chút, còn ở một chỗ xấu thì nó đẩy ra. Chỗ tốt nhất và chỗ xấu nhất chênh nhau 8,8 kJ/mol [@allawi1997]. Với A và C, ở pH 7, chỗ nào cũng xấu [@allawi1998ac]. Điều đáng kể với chúng ta là hiệu so với cặp *đúng* ở cùng chỗ ấy. Ta gọi nó là $\Delta\Delta G$, hiệu của hai hiệu. Với một cặp sai bên trong chuỗi xoắn, nó vào khoảng từ 8 đến 24 kJ/mol. Một nhóm đã đo nhiều cặp sai cho 10,5 kJ/mol làm giá trị điển hình [@hooyberghs2009].

Ở *đầu* một mạch thì là chuyện khác. Ở đó cặp sai chỉ có một hàng xóm, và không ai ép nó vào khung. Ở đó một cặp sai chỉ tốn hơn cặp đúng từ 0,8 đến 1,7 kJ/mol [@petruska1988]. Hãy nhớ điều này cho Chương 4. Một enzyme chép DNA bao giờ cũng làm việc ở đầu một mạch.

## Một cặp sai trong hai mươi {#sec:dhm-one-wrong-of-twenty}

Bây giờ đến dự đoán của bạn. Hai mươi cặp, một cặp sai, ở giữa. Trong 0,05 mol/L muối, chuỗi xoắn ở trang đầu nóng chảy ở 57,2 °C.

Cặp sai làm enthalpy bớt âm, và entropy cũng thế. Muốn có câu trả lời nhanh, hãy đưa toàn bộ cái giá ở $T_\mathrm{m}$ vào công thức. Điều kiện của sự nóng chảy là một tổng bằng không, và bây giờ $\Delta\Delta G$ phải được trả bằng một nhiệt độ thấp hơn. Mỗi độ đáng giá $\Delta S$, kể cả số hạng của các mạch, tức 1955 J/(mol K):

$$ \Delta T_\mathrm{m} \approx -\frac{\Delta\Delta G}{|\Delta S|} = -\frac{\qty{10500}{}}{1955} = -\qty{5.4}{}\ \text{K} . $$ {#eq:dhm-tm-shift}

Với 8 kJ/mol thì đó là −4,1 độ, và với 24 thì đó là −12,3. Vậy trong bốn câu trả lời, câu tốt nhất là *khoảng 5 độ*. Nếu bạn đã viết 1, có lẽ bạn nghĩ rằng một trong hai mươi thì ít. Nếu bạn đã viết 50, có lẽ bạn nghĩ rằng một cặp sai cắt chuỗi xoắn làm đôi. Nó chẳng làm điều nào trong hai điều ấy. Nhưng 5 độ là đủ để nhìn ra. Trong một chuỗi xoắn dài hơn, cũng lỗi ấy tạo ra chênh lệch nhỏ hơn, vì có nhiều cặp đúng hơn cùng chia hoá đơn.

## Từ một cái giá đến một tỉ lệ {#sec:dhm-share-of-errors}

Bây giờ hãy lật câu hỏi lại. Cho một chỗ để trống, và cho hai chữ giành nhau chỗ ấy, một chữ đúng và một chữ sai. Hai chữ có lượng bằng nhau, và cả hai đến rồi đi cho đến khi có cân bằng. Chữ sai ngồi vào chỗ ấy thường đến mức nào?

Bạn đã có công cụ. Tỉ số của hai trạng thái là $\mathrm{e}^{-\Delta\Delta G/RT}$, như với mọi cặp trạng thái có năng lượng Gibbs khác nhau. Tỉ lệ của chữ sai trong cả hai là

$$ f = \frac{1}{1 + \mathrm{e}^{\Delta\Delta G/RT}} \approx \mathrm{e}^{-\Delta\Delta G/RT} \quad\text{cho tỉ lệ nhỏ } f . $$ {#eq:dhm-share-of-errors}

::: example ex:dhm-one-in-a-hundred (Một trong một trăm)
**Ở 37 °C, một cặp sai phải tốn bao nhiêu để trong 100 chỗ chỉ có một chỗ sai? Trong 1000 chỗ? Trong 100 000 chỗ?** *Hãy xoay công thức lại:* $\Delta\Delta G = RT \ln(1/f)$, *với* $RT = 2{,}579$ *kJ/mol.*

*Một trong 100:* $2{,}579 \times \ln 100 = 2{,}579 \times 4{,}605 = 11{,}9$ kJ/mol.

*Một trong 1000:* $2{,}579 \times 6{,}908 = 17{,}8$ kJ/mol.

*Một trong 100 000:* $2{,}579 \times 11{,}513 = 29{,}7$ kJ/mol.

*Quy tắc nằm trong đó.* Mỗi lần nhân mười tốn như nhau, 5,9 kJ/mol.

*Bây giờ theo chiều ngược lại.* Một cặp sai điển hình bên trong chuỗi xoắn tốn 10,5 kJ/mol. Điều này cho $f = \mathrm{e}^{-10{,}5/2{,}579} = 0{,}017$, tức một trong 59. Những cặp rẻ nhất, với 8 kJ/mol, cho một trong 22, và những cặp đắt nhất, với 24 kJ/mol, cho một trong 11 000. Còn ở đầu một mạch, với 1,7 kJ/mol, chữ sai ngồi ở đó trong *một trên ba* trường hợp.
:::

::: figure fig:dhm-price-and-share {fig=b3-02-price-and-share interactive=slide-the-price width=1}
Tỉ lệ lỗi theo cái giá của cặp sai, trên một trục logarit. Dải màu cho biết một cặp sai bên trong chuỗi xoắn tốn bao nhiêu. Dấu ở phía dưới là mức mà một tế bào *E. coli* đạt được. Trên màn hình, bạn thay đổi cái giá và nhìn 200 chỗ được lấp đầy.
:::

Bây giờ hãy nhìn @fig:dhm-price-and-share và nghĩ đến một văn bản dài vài triệu chữ. Cứ 59 chữ có một lỗi thì chỉ sau một lần chép, nó đã thành vô dụng. Một tế bào *E. coli* có 4,6 triệu cặp, và trong khoảng 1000 thế hệ nó mới để lại một lỗi lâu dài [@niccum2018]. Thế là ít hơn nhiều so với một trên một nghìn triệu chữ. Chỉ để được chừng ấy nhờ ghép đôi ở cân bằng, một cặp sai đã phải tốn 53 kJ/mol. Không cặp sai nào tốn đến thế.

Vậy *sự ghép đôi không giải thích được việc sao chép*. Nó là một khởi đầu tốt và chỉ có thế. Phải có một thứ khác nhìn vào cặp và hỏi nhiều hơn là "có liên kết không?". Bạn đã đoán được nó có thể nhìn vào cái gì: cái khung. Một cặp đúng có bề rộng đúng, và một enzyme có cái túi hẹp cảm thấy được điều đó. Rồi nó có thể nhìn lại lần nữa, sau khi chữ đã vào chỗ. Đó là kế hoạch của Chương 4. Và bạn thấy hoá học của chương này dùng để làm gì: *nó cho bạn biết còn thiếu cái gì.*

## Một chữ dời nguyên tử hydrogen của mình {#sec:dhm-letter-moves}

::: figure fig:dhm-moving-h {fig=b3-02-one-letter-moves-an-h width=1}
G ở dạng thường gặp và ở một dạng hiếm, trong đó một H đã đi từ nitơ sang oxygen. Ở dạng hiếm, G đưa ra cho T cái mép mà A vẫn đưa ra, và cặp ấy vừa với khung.
:::

Có một cách để một cặp sai trông như đúng. Các base có [[tautomers>]], tức những dạng khác nhau ở chỗ đứng của một hydrogen. Dạng thường gặp của G có một H trên nitơ của vòng và không có H nào trên oxygen. Ở dạng hiếm, H ngồi trên oxygen (@fig:dhm-moving-h). Khi ấy mép của G cho và nhận ở những chỗ khác, và nó vừa với T trong cái khung của một cặp đúng. James Watson và Francis Crick đã nghĩ đến điều này vào năm 1953, theo lời kể của chính bài báo trong đoạn kế tiếp [@kimsey2018].

Phải mất hơn sáu mươi năm người ta mới *thấy* nó. Nhóm của Hashim Al-Hashimi dùng cộng hưởng từ để nhìn một cặp G với T bên trong một chuỗi xoắn ở trong nước. Phần lớn thời gian, đó là cặp bị trượt. Trong chưa đến 0,4 phần trăm thời gian, nó nhảy sang dạng trông như đúng [@kimsey2018]. Còn có cách thứ hai, trong đó một trong hai base nhường H của mình cho nước. Ở pH trung tính, cách này hiếm hơn một trăm lần. Nó thắng khi nước có tính base hơn.

Vậy một lỗi không nhất thiết là do cỗ máy hỏng hóc. Chính phân tử mang khuôn mặt đúng trong một khoảnh khắc. Nếu enzyme nhìn vào đúng khoảnh khắc ấy, nó không thấy gì sai, vì *chưa có gì sai cả*. Sau đó H trở về, và cặp ấy là một cặp sai.

::: check chk:dhm-what-pairing-can-do
::: figure fig:dhm-check-pairing {fig=b3-02-check-what-pairing-can-do width=1}
Ba cặp sai a, b và c, trên đường của @eq:dhm-share-of-errors ở 37 °C.
:::

1. Hãy đọc tỉ lệ lỗi của từng cặp trong ba cặp ở @fig:dhm-check-pairing.
2. Cặp b tốn hơn cặp a 6 kJ/mol. Điều này làm gì với tỉ lệ?
3. Một tế bào ấm lên từ 37 đến 42 °C. Các tỉ lệ tăng hay giảm? Hãy nghĩ đến công thức chứ đừng nghĩ đến tế bào.
4. Một người bạn nói: "Ba liên kết hydrogen thay vì hai, vì thế mà bản chép tốt đến vậy." Bạn trả lời thế nào?
:::
