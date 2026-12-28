---
title: Khi ánh huỳnh quang nói dối
source: content/A3-instrumental-analysis/05-molecules-that-absorb-and-glow/04-when-a-glow-lies.md
source_hash: 921b030b
translator: agent:vi-2026-12
reviewed_by: ""
---

Quinine gấp đôi thì ánh huỳnh quang gấp đôi. Nghe tự nhiên đến mức không ai hỏi lại. Với một giọt nước tonic trong một lít nước thì điều ấy đúng. Trong nước tonic nguyên chất thì nó sai, và sai nặng: ở đó, sau khi bạn tăng quinine lên gấp đôi, đầu dò lại thấy *ít hơn*.

## Vì sao có ít thì dễ {#sec:glw-little}

Trước hết là tin vui. Vì sao ánh huỳnh quang lại tăng theo nồng độ?

::: law law:glw-little (Ánh huỳnh quang của một lượng nhỏ) {evidence=xp:glw-five-lines lean="none: một quy tắc có giới hạn; phần toán của nó là der:glw-from-share"}
Khi độ hấp thụ nhỏ, chừng 0,02 trở xuống, ánh huỳnh quang tỉ lệ với nồng độ:

$$ F = \qty{2.303}{}\,k\,\Phi\,P_0\,\varepsilon c l . $$ {#eq:glw-little}

Ở đây $k$ là phần của ánh huỳnh quang đến được đầu dò.
:::

::: derivation der:glw-from-share (Từ phần bị thiếu đến ánh huỳnh quang) {lean="none: số hạng đầu của một hàm mũ, dùng với các con số"}
1. Cái cốc lấy phần $1 - 10^{-A}$ của ánh sáng (@eq:glw-share).
2. Trong số photon bị lấy, phần $\Phi$ quay lại thành ánh sáng, và phần $k$ của số này đến được đầu dò. Vậy

$$ F = k\,\Phi\,P_0\,\bigl(1 - 10^{-A}\bigr) . $$ {#eq:glw-full}

3. Khi $A$ nhỏ, ta có $1 - 10^{-A} \approx 2{,}303\,A$, và $A = \varepsilon c l$ (@law:bee-beer-lambert).
:::

Hãy nhìn $P_0$ trong công thức. *Đèn mạnh gấp đôi thì ánh huỳnh quang gấp đôi.* Độ hấp thụ không như thế, vì nó là một tỉ số. Vậy nhiều ánh sáng hơn lúc nào cũng cho nhiều ánh huỳnh quang hơn để đếm. Khi đo bằng màu, nhiều ánh sáng hơn chỉ giúp được cho đến lúc cái run của đèn lớn hơn cái run của số đếm (@fig:glw-noise-two-ways). Nhưng có một cái giá. Con số trên màn hình phụ thuộc vào chính ngọn đèn này, cuvette này và đầu dò này. Ánh huỳnh quang không có thang đo của riêng nó. Không có dung dịch chuẩn đo cùng ngày, nó chẳng nói lên điều gì.

"Ít" kéo dài đến đâu? Đường thẳng hứa $2{,}303\,A$, còn cái cốc cho $1 - 10^{-A}$. Số hạng tiếp theo của chuỗi cho biết chỗ chênh. Ánh huỳnh quang hụt so với đường thẳng một phần gần bằng

$$ \frac{\text{đường thẳng} - \text{ánh huỳnh quang}}{\text{đường thẳng}} \approx \frac{\qty{2.303}{}\,A}{2} = \qty{1.15}{}\,A . $$ {#eq:glw-short}

::: example ex:glw-falls-short (Đường thẳng hứa quá bao nhiêu?)
Ở độ hấp thụ 0,02; 0,05 và 0,1, ánh huỳnh quang hụt bao nhiêu so với đường thẳng?

*Nghĩ.* Ta tính cả hai vế rồi so sánh. Sau đó ta thử công thức ngắn.

*Làm.* Ở 0,02 cái cốc lấy $1 - 10^{-0{,}02} = 0{,}0450$, còn đường thẳng nói 0,0461. Thế là quá 2,3 phần trăm. Ở 0,05 là 0,1087 so với 0,1151, tức 5,5 phần trăm. Ở 0,1 là 0,2057 so với 0,2303, tức 10,7 phần trăm.

*Nhìn lại.* Công thức ngắn cho 2,3 phần trăm, 5,8 phần trăm và 11,5 phần trăm. Để quyết định nên dừng ở đâu thì nó đủ tốt. Muốn sai số không quá 5 phần trăm, ta dừng ở độ hấp thụ 0,045. Với quinine trong cuvette 1 cm, đó là 2,7 mg/L.
:::

## Đầu tối của cái cốc {#sec:glw-too-much}

@eq:glw-full không bao giờ đi xuống. Nó cong đi rồi nằm ngang, khi toàn bộ ánh sáng đã bị lấy. Thế thì vì sao nhiều quinine hơn mà đầu dò lại thấy ít hơn? Vì nó không nhìn cả cái cốc. Nó nhìn qua một cái khe vào chỗ *giữa* (@fig:glw-deep-cup).

::: figure fig:glw-deep-cup {fig=a3-05-deep-cup-dark-end width=1 interactive=load-the-cup}
Cái cốc nhìn từ trên xuống, đèn ở bên trái. Độ đậm nhạt ở mỗi chỗ đều được tính ra. Với 1 mg/L, ánh sáng đi qua gần như nguyên vẹn, và cả quãng đường phát sáng đều nhau. Với 65 mg/L, ánh sáng bị ăn hết ở gần vách đầu tiên. Đầu dò chỉ nhìn vùng nằm giữa hai đường kẻ. Bạn có thể tự cho thêm quinine vào cốc.
:::

Mỗi lớp lấy phần của mình từ những gì các lớp trước để lại. Vậy những lớp đầu phát sáng mạnh nhất. Khi có nhiều quinine, chúng chẳng để lại gì cho chỗ giữa. Cái cốc sáng hơn bao giờ hết, nhưng sáng không đúng chỗ.

::: example ex:glw-too-much (Nước tonic nguyên chất trong cuvette)
Một loại nước tonic có 65 mg quinine trong một lít. Nó nằm trong cuvette 1 cm, và ánh sáng 347,5 nm đi vào. Bao nhiêu ánh sáng đến được chỗ giữa?

*Nghĩ.* Ta cần nồng độ tính bằng mol/L, rồi độ hấp thụ. Một mol quinine nặng 324,4 g. Ở bước sóng này $\varepsilon$ vào khoảng 5400 L/(mol cm) [@velapoldi1980].

*Làm.* $c = 0{,}065/324{,}4 = 2{,}00 \times 10^{-4}$ mol/L. $A = 5400 \times 2{,}00 \times 10^{-4} \times 1 = 1{,}08$. Sau cuvette còn lại $10^{-1{,}08} = 0{,}083$ của ánh sáng. Ở chỗ giữa, sau 0,5 cm, còn $10^{-0{,}54} = 0{,}29$.

*Nhìn lại.* 92 phần trăm ánh sáng mất trước khi đến vách bên kia, và phần lớn mất trước chỗ giữa. Giá trị $\varepsilon$ này là của acid mạnh trong phòng thí nghiệm. Trong chai, acid yếu hơn, nên con số thật là một con số khác. Dù vậy, cái đầu tối vẫn có ở đó.
:::

@fig:glw-bends vẽ ánh huỳnh quang mà ba đầu dò sẽ thấy. Đường thẳng là lời hứa của @law:glw-little. Đường thứ hai cong dần rồi nằm ngang: đó là ánh sáng của cả cái cốc. Đường thứ ba là của một phần năm ở giữa. Nó có đỉnh ở độ hấp thụ 0,88, với quinine là 53 mg/L. *Từ đó trở đi, nhiều hơn lại cho ít hơn.*

::: figure fig:glw-bends {fig=a3-05-glow-bends-down width=1}
Ánh huỳnh quang theo nồng độ quinine, tính cho một cuvette 1 cm. Đường nét đứt là điều bạn mong. Hai lượng khác nhau có thể cho cùng một ánh huỳnh quang.
:::

Đây là câu trả lời cho phần dự đoán của chúng ta. Với một giọt trong một lít, quinine nằm tít bên trái. Quinine gấp đôi thì ánh huỳnh quang gấp đôi. Trong nước tonic nguyên chất, 65 mg/L đã ở bên kia đỉnh. Quinine gấp đôi sẽ làm ánh huỳnh quang ở chỗ giữa *yếu đi* 41 phần trăm. Mà trên màn hình chẳng có gì báo cho bạn. Một số đọc có thể thuộc về hai lượng, một lượng nhỏ và một lượng lớn.

::: definition def:glw-inner-filter (Hiệu ứng lọc nội) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu ứng lọc nội** là sự mất ánh huỳnh quang vì chính chất lỏng lấy đi ánh sáng. Nó lấy ánh sáng của đèn trước khi ánh sáng đến chỗ đầu dò nhìn, hoặc lấy ánh huỳnh quang trên đường đi ra.
:::

Không nhất thiết là quinine gây ra điều đó. Một thứ si-rô vàng trong cùng cái cốc cũng làm như thế.

Stokes đã thấy điều này năm 1852, bằng mắt mình. Gần cuối màu tím, nơi quinine lấy ít, ánh xanh lam đi suốt bề ngang của ống. Ở xa bên ngoài màu tím, nó "chỉ còn trong một lớp chất lỏng cực mỏng, sát bề mặt mà ánh sáng đi vào" [@stokes1852, page 468]. Màu xanh lam ở bề mặt mà Herschel thấy, và cái rìa xanh lam của chai nước bên cửa sổ, cũng chính là điều này. *Ánh xanh nằm ở rìa vì tia tử ngoại không đi được xa hơn.*

## Một kẻ dập tắt {#sec:glw-partner}

Stokes còn cho thêm muối ăn vào dung dịch của mình, và màu xanh lam biến mất. Với hydrochloric acid cũng vậy. Quinine không bị phá vỡ, vì ông lấy lại được nó, và nó lại phát sáng [@stokes1852, pages 541 and 542]. Thế thì muối đã làm gì? Ông nghĩ đến một muối mới của quinine. Ngày nay ta biết rằng kẻ dập tắt chẳng cần liên kết nào cả.

::: figure fig:glw-partner {fig=a3-05-partner-puts-it-out width=1}
Hai phân tử quinine sau khi mỗi phân tử đã lấy một photon. Phân tử ở trên không gặp ai và cho ra ánh sáng của mình. Phân tử ở dưới bị một ion chloride va vào kịp lúc, và năng lượng của nó đi mất dưới dạng nhiệt. Ion ấy, không thay đổi gì, đi tiếp đến phân tử sau.
:::

Món vay kéo dài chừng 19 nanô giây. Trong khoảng ấy, một ion chloride của muối có thể va vào phân tử. Khi đó năng lượng đi mất dưới dạng nhiệt, và không có photon nào ra. Việc này nhanh đến đâu đã được đo bằng các chớp sáng laser [@gutow2005].

::: definition def:glw-quenching (Sự dập tắt huỳnh quang) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự dập tắt huỳnh quang** là sự mất ánh huỳnh quang vì một hạt khác lấy năng lượng của phân tử đang kích thích trước khi nó kịp phát sáng. Chất được đo không bị tiêu hao.
:::

Cần bao nhiêu muối? Phần ánh huỳnh quang còn lại là $1/(1 + K\,[\mathrm{Cl^-}])$. Từ tốc độ đo được của các va chạm ấy, $5{,}2 \times 10^{9}$ L/(mol s) [@gutow2005], và thời gian sống, ta được $K = 5{,}2 \times 10^{9} \times 19{,}2 \times 10^{-9} = 100$ L/mol. Vậy với 10 mmol/L chloride, ánh huỳnh quang còn một nửa. Với 100 mg chloride trong một lít, tức 2,8 mmol/L, vẫn còn 78 phần trăm. Một loại nước uống có thể có chừng ấy. Ai pha dung dịch chuẩn bằng nước tinh khiết mà pha loãng mẫu bằng nước máy thì mất một phần năm, và không nhận ra.

## Một câu hỏi cho mẫu {#sec:glw-dilute}

Ánh huỳnh quang có thể nói dối theo ba cách. Một thứ gì đó ăn mất ánh sáng. Một kẻ dập tắt làm nó tắt. Và có ánh sáng đến không phải từ chất ấy mà từ nước hay từ chất bẩn. *Làm sao biết được, khi ta không biết sự thật?*

Hãy hỏi mẫu một câu. **Pha loãng nó gấp đôi, rồi xem ánh huỳnh quang có còn một nửa không.**

::: figure fig:glw-three-ways {fig=a3-05-three-ways-to-lose-light width=1}
Ba cách nói dối của ánh huỳnh quang, và pha loãng gấp đôi làm gì với mỗi cách.
:::

Nếu ánh huỳnh quang còn đúng một nửa, bạn đang ở trên đường thẳng, và không có dấu hiệu của kẻ dập tắt nào. Nếu nó giảm nhưng chưa xuống đến một nửa thì có gì đó không ổn, và @fig:glw-three-ways cho bạn biết phải đi tiếp thế nào. Nếu nó lại còn *tăng*, trong cốc có thứ ăn mất ánh sáng: quá nhiều chất cần đo, hoặc quá nhiều một chất khác cũng hấp thụ. Hãy pha loãng cho đến khi nồng độ còn một nửa thì ánh huỳnh quang cũng còn một nửa.

Với kẻ dập tắt còn một câu hỏi thứ hai: thêm một lượng đã biết. Thêm một lượng quinine đã biết vào mẫu. Nếu có kẻ dập tắt, phần quinine thêm vào cũng phát sáng yếu đi, và yếu đi cùng một số lần. Vậy phương pháp thêm chuẩn của A1 sửa lại được (@law:cal-additions-meet-the-axis). Nó không giúp được khi có quá nhiều chất, vì lúc ấy các điểm không nằm trên một đường thẳng. Và nó không giúp được với ánh sáng đến từ chỗ khác, vì ánh sáng ấy cộng thêm vào mọi điểm (@def:cal-matrix-effect).

Trường hợp xấu nhất là một chất bẩn phát sáng giống hệt chất cần đo, ở cả hai bước sóng. Không phép pha loãng nào làm lộ ra nó, vì nó cũng loãng đi theo. Lúc ấy bạn cần một chỗ khác trên bản đồ, hoặc một phương pháp tách các chất ra trước. Đó là Chương 9.

::: check chk:glw-brighter
1. Một mẫu cho ánh huỳnh quang 40. Có người pha loãng nó gấp đôi và đọc được 52 (@fig:glw-check-brighter). Chuyện gì đã xảy ra? Người ấy nên làm gì tiếp?
2. Khi mẫu được pha loãng gấp đôi, ánh huỳnh quang giảm từ 40 xuống 26, và độ hấp thụ là 0,01. Bạn nghĩ đến điều gì?
3. Rượu vang đỏ lấy đi ánh sáng 350 nm. Nó có làm mờ ánh huỳnh quang của một ít quinine trong đó không? Hiện tượng này tên là gì?
:::

::: figure fig:glw-check-brighter {fig=a3-05-check-diluted-and-brighter width=0.9}
Dùng cho câu hỏi thứ nhất. Một mô hình. Hai số đọc trên đường cong của chỗ giữa cốc.
:::
