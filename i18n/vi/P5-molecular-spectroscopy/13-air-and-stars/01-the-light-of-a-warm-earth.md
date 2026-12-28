---
title: Ánh sáng của một Trái Đất ấm
source: content/P5-molecular-spectroscopy/13-air-and-stars/01-the-light-of-a-warm-earth.md
source_hash: 970d1a55
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mọi vật ấm đều phát sáng {#sec:sky-everything-shines}

Một cái bếp đủ nóng thì đỏ rực. Bớt nóng một chút là nó tối. Nhưng ai đi ngang bức tường ấm của một ngôi nhà vào một tối mùa hè thì vẫn cảm thấy nó. Ánh sáng không dừng lại khi màu đỏ mất đi. Nó dời đến một chỗ mà mắt ta mù.

Mọi thứ trong phòng đều làm thế, cái bàn, bức tường và cả bạn. Trong một vật ấm các điện tích không bao giờ nằm yên, và điện tích rung lắc thì phát ra ánh sáng. Vật càng ấm thì phát ra càng nhiều ánh sáng, và các gói càng lớn.

::: definition def:sky-thermal-radiation (Bức xạ nhiệt) {lean="none: một định nghĩa"}
**Bức xạ nhiệt** là ánh sáng mà một vật phát ra vì nó ấm.
:::

Ánh sáng này chia nhau ra sao trên phổ? Bạn tính được điều đó. Không phải bằng cách nghĩ về cái bếp, mà bằng cách nghĩ về cái hộp của Chương 1.

::: law law:sky-planck (Ánh sáng của một vật ấm) {evidence=lab:sky-bite-from-space lean="none: một định luật của tự nhiên, từ sự cân bằng trong một cái hộp ấm"}
Một vật nuốt hết mọi ánh sáng và có nhiệt độ $T$ thì từ mỗi mét vuông, tính chung mọi hướng và cho mỗi bậc của số sóng, phát ra công suất
$$ M(\tilde\nu, T) = \frac{2\pi hc^2\,\tilde\nu^3}{\mathrm{e}^{x} - 1} \quad\text{với}\quad x = \frac{hc\tilde\nu}{kT}. $$ {#eq:sky-planck}
Ở nhiệt độ này không vật nào phát ra nhiều hơn, dù nó làm bằng gì.
:::

Đây là định luật của Max Planck. Nó có hai nửa kéo ngược nhau. Trên vạch phân số là $\tilde\nu^3$: số sóng lớn thì có nhiều chỗ hơn và gói to hơn. Dưới vạch là thừa số Boltzmann: gói to thì quá đắt với một vật lạnh. Bên trái nửa thứ nhất thắng, bên phải nửa thứ hai thắng, và ở giữa là một ngọn đồi (@fig:sky-warm-curves).

::: figure fig:sky-warm-curves {fig=p5-13-warm-body-curves width=1}
Ba vật ấm, ở 220, 250 và 288 K, tính ra từ @eq:sky-planck. Vật ấm hơn phát ra nhiều hơn ở *mọi* chỗ của phổ. Các đường cong không bao giờ cắt nhau.
:::

::: derivation der:sky-planck (Từ cái hộp đến định luật) {lean="none: một lập luận về tốc độ và một phép đếm sóng"}
Hãy lấy cái hộp kín của Chương 1, trong đó thành hộp, chất khí và ánh sáng có cùng một nhiệt độ.

*Một sóng đầy đến đâu?* Sự cân bằng của cái hộp đã cho biết cứ mỗi phân tử tự rơi thì ánh sáng gọi xuống bao nhiêu phân tử: $1/(\mathrm{e}^x-1)$. Một phân tử tự rơi có thể đặt gói của nó vào bất kì sóng nào vừa. Một phân tử được gọi thì thêm gói vào một sóng đã có sẵn. Một sóng chứa càng nhiều gói thì nó gọi càng nhiều, theo những bậc đều nhau. Vậy con số này cũng là số gói trung bình trong một sóng.

*Có bao nhiêu sóng?* Muốn biết, người ta đếm các sóng dừng trong một cái hộp, như người ta đếm các nốt của một căn phòng. Kết quả là $8\pi\tilde\nu^2$ sóng cho mỗi đơn vị thể tích và mỗi bậc của số sóng. Chúng tôi lấy con số này từ vật lí và không dẫn ra ở đây.

*Trong hộp có bao nhiêu năng lượng?* Số sóng nhân số gói nhân độ lớn của một gói:
$$ u = 8\pi\tilde\nu^2\cdot\frac{1}{\mathrm{e}^x-1}\cdot hc\tilde\nu = \frac{8\pi hc\,\tilde\nu^3}{\mathrm{e}^x-1}. $$ {#eq:sky-box-of-light}

*Có bao nhiêu thoát ra từ một cái lỗ nhỏ?* Ánh sáng chạy với tốc độ $c$. Một nửa của nó chạy ra xa cái lỗ, còn nửa kia đến theo hướng xiên, và điều này lấy đi một nửa nữa. Vậy $M = \tfrac14 cu$, và đó là định luật.

*Còn cái lỗ thì liên quan gì đến một bức tường?* Ánh sáng rơi vào một cái lỗ nhỏ thì mất hút ở bên trong. Vậy cái lỗ là một kẻ nuốt hoàn hảo. Nếu một tấm đen có cùng nhiệt độ mà phát ra nhiều hơn hay ít hơn cái lỗ, thì một trong hai sẽ tự ấm lên khi chúng nhìn nhau. Chuyện đó không xảy ra.
:::

Một bức tường thật, một chiếc lá hay một mặt hồ không đen đối với mắt ta, nhưng đối với ánh sáng hồng ngoại thì phần lớn chúng gần như đen. Cát và đá ở vài chỗ thiếu mất vài phần trăm. Cuối mục này chúng ta sẽ trở lại điều đó.

::: example ex:sky-top-of-the-hill (Đỉnh đồi ở đâu?)
Khi đi dọc theo phổ của một vật 288 K, bạn gặp nhiều ánh sáng nhất ở đâu?

*Trước hết là ước đoán.* Năng lượng trung bình mà nhiệt cho là $kT$, và ở 288 K đó là 200 cm⁻¹. Thừa số $\tilde\nu^3$ đẩy ngọn đồi về phía các gói lớn hơn. Có lẽ gấp ba?

*Phép tính.* Bạn cần giá trị lớn nhất của $x^3/(\mathrm{e}^x-1)$. Hãy thử vài số: với $x$ = 2,5 nó là 1,397; với 2,8 là 1,421; với 3,0 là 1,415. Đỉnh ở $x$ = 2,82. Tức là $\tilde\nu = 2{,}82\times200 = 565$ cm⁻¹. Quy tắc cho mọi vật là
$$ \tilde\nu_\text{đỉnh} = \qty{1.961}{}\ \mathrm{cm^{-1}\,K^{-1}}\times T. $$ {#eq:sky-top}

*Cái bẫy.* Phần lớn các sách nói rằng ngọn đồi của một vật 288 K có đỉnh ở 10,1 µm, và đó là 994 cm⁻¹. Cả hai đều đúng. "Nhiều ánh sáng nhất" thì cần có một bậc. Một bậc của số sóng không phải ở đâu cũng là cùng một mẩu bước sóng. Ở đầu bên trái, 1 cm⁻¹ là một mẩu rộng tính bằng micrômét, còn ở đầu bên phải là một mẩu hẹp. Nếu bạn vẽ ánh sáng cho mỗi micrômét, ngọn đồi có hình khác và đỉnh của nó ở
$$ \lambda_\text{đỉnh} = \frac{2898\ \text{µm K}}{T}. $$ {#eq:sky-top-in-micrometres}

*Điều này nghĩa là:* một ngọn đồi thuộc về cái trục của nó. Trước khi nói "nó sáng nhất ở chỗ này", hãy nói bạn đang nhìn trên trục nào.
:::

Hãy cộng hết ánh sáng dưới đường cong, và bạn tìm được tổng số mà một mét vuông phát ra: $\sigma T^4$ với $\sigma = 5{,}67\times10^{-8}$ W m⁻² K⁻⁴. Ở 288 K đó là 390 W, bằng mấy cái bóng đèn kiểu cũ. Trong toàn bộ ánh sáng ấy, chưa đến một phần triệu có màu mà mắt nhìn thấy được.

## Mười ba cột {#sec:sky-thirteen-strips}

Bây giờ rời bức tường để lên vệ tinh. Aqua bay quanh Trái Đất từ cực này sang cực kia, và một trong các máy của nó, AIRS, tách ánh sáng hồng ngoại của Trái Đất thành 2378 mẩu hẹp [@nasaairs2026]. Tháng 9 năm 2024 nó bay qua miền bắc nước Nga gần như cùng lúc với một vệ tinh nhỏ thuộc loại khác, PREFIRE. Một nhóm nghiên cứu đã so sánh hai bên. Để làm việc này, họ xếp ánh sáng của AIRS vào đúng những cột rộng mà vệ tinh nhỏ dùng, và họ đưa các con số ra cho mọi người [@chen2026prefire]. Chúng ta lấy mười ba trong số các cột ấy (@fig:sky-thirteen-strips).

::: figure fig:sky-thirteen-strips {fig=p5-13-thirteen-channels width=1}
Ánh sáng nhiệt phía trên miền bắc nước Nga (63,0° B, 43,4° Đ) ngày 7 tháng 9 năm 2024 lúc 23:44 giờ quốc tế, vẽ thành các bậc. Các bậc nét liền phần lớn là đo được. Các bậc gạch chéo ở bên trái đến từ một phép tính. Các đường cong mảnh là những vật ấm. Các con số lấy từ bộ dữ liệu mở [@chen2026prefire].
:::

Hãy đặt ngón tay lên đường cong 280 K và đi từ phải sang trái. Ở bên phải các bậc đi theo nó. Ở 1032 cm⁻¹ có một vết khía. Rồi chúng lại đi theo, xuống đến 818. Và rồi chúng tụt: 766, 719, 677, 641. Ở bên trái chúng từ từ trở lại.

Trước khi đọc ra điều gì từ hình này, hãy hỏi nó được làm ra thế nào. Có hai thứ trong đó không phải là số đo.

- *Đầu bên trái.* AIRS dừng ở 15,4 µm, tức là 650 cm⁻¹. Những gì nằm bên trái chỗ đó thì có người đã điền vào bằng một phép tính. Phép tính ấy đã học từ nhiều phổ xem ánh sáng bên trái đi đôi với ánh sáng bên phải thế nào [@huang2008]. Chúng tôi vẽ các bậc này bằng gạch chéo.
- *Mọi hướng.* Cái máy mỗi lần nhìn theo một hướng. Bước từ đó sang mọi hướng cũng là một phép tính.

Vậy nửa bên phải của vết cắn là nhìn thấy, còn nửa bên trái là nói ra. Chúng ta sẽ dựa vào nửa bên phải.

## Nhiệt độ của một cột {#sec:sky-temperature-of-a-strip}

Đường cong của các vật ấm không bao giờ cắt nhau. Vậy mỗi độ sáng có đúng một nhiệt độ. Bạn có thể lật ngược định luật và dùng nó làm nhiệt kế.

::: definition def:sky-brightness-temperature (Nhiệt độ sáng) {lean="none: một định nghĩa"}
**Nhiệt độ sáng** của một mẩu phổ là nhiệt độ của vật ấm nào phát ra ở đó đúng bấy nhiêu ánh sáng.
:::

Với một cột hẹp có điểm giữa $\tilde\nu$, bề rộng $\Delta\tilde\nu$ và ánh sáng $F$, bạn đặt các con số vào @eq:sky-planck rồi giải ra $T$. Với số sóng tính bằng cm⁻¹ và $F$ tính bằng W/m², ta có
$$ T = \frac{\qty{1.4388}{}\,\tilde\nu}{\ln(1+q)} \quad\text{với}\quad q = \frac{\qty{3.742e-8}{}\;\tilde\nu^3\,\Delta\tilde\nu}{F}. $$ {#eq:sky-strip-to-temperature}

::: example ex:sky-colder-in-the-bite (Lạnh hơn ở trong vết cắn)
Hai cột ở trên cùng một nơi, trong cùng một giây. Cột từ 658,4 đến 697,1 cm⁻¹ gửi đi 6,21 W/m². Cột từ 846,5 đến 911,6 gửi đi 19,17 W/m². Mỗi cột cho thấy nhiệt độ nào?

*Vết cắn.* Điểm giữa là 677,8 và bề rộng là 38,7 cm⁻¹. Khi đó
$$ q = \frac{\qty{3.742e-8}{}\times\qty{677.8}{}^3\times\qty{38.7}{}}{\qty{6.21}{}} = \qty{72.6}{} \quad\text{và}\quad T = \frac{\qty{1.4388}{}\times\qty{677.8}{}}{\ln \qty{73.6}{}} = 227\ \mathrm{K}. $$

*Cột kia.* Điểm giữa là 879,1 và bề rộng là 65,1 cm⁻¹. Vậy $q$ = 86,4 và $T$ = 283 K.

*Điều này nghĩa là:* một cột nói 10 °C, một đêm tháng 9 mát mẻ. Cột trong vết cắn nói 46 độ *dưới* 0. Đêm ấy trên mặt đất ở đó không có nơi nào như vậy. Ánh sáng trong vết cắn không đến từ mặt đất.
:::

Đó là câu trả lời cho phần dự đoán: ở 667 Trái Đất trông lạnh hơn, hơn 50 độ. @fig:sky-strip-temperatures cho thấy cả mười ba cột.

::: figure fig:sky-strip-temperatures {fig=p5-13-temperature-of-each-channel width=1}
Chính các cột ấy, đổi thành nhiệt độ. Chấm rỗng: điền vào bằng một phép tính. Từ 790 đến 1185 cm⁻¹ các cột nhìn thấy mặt đất, trừ một cột ở 1032. Giữa 624 và 697 chúng nhìn thấy một thứ ở 226 K.
:::

Một lời cho ngay thẳng. Con số này là nhiệt độ sáng, và nó chỉ tốt bằng câu "cái vật ở dưới kia nuốt hết mọi ánh sáng". Nếu một tảng đá phát ra 95 phần trên 100 ở 879 cm⁻¹, thì ở đó nó trông lạnh hơn thật 3 độ. Đó là một sai số phải nhớ. Nhưng không tảng đá nào làm nên 56 độ.

::: check chk:sky-which-strip-is-cold
@fig:sky-check-cold cho thấy mười ba cột phía trên một nơi có tuyết ở Canada vào tháng 12. Hai cột trong đó có chữ cái.

1. Bậc A thấp hơn bậc B. Có phải A cho thấy nơi lạnh hơn không? Hãy dùng các đường cong.
2. Hãy đọc cả hai nhiệt độ, càng chính xác càng tốt.
3. Các cột từ 790 đến 988 đều cho khoảng 247 K. Chúng nhìn thấy gì?
:::

::: figure fig:sky-check-cold {fig=p5-13-check-which-channel-is-cold width=1}
Cho @chk:sky-which-strip-is-cold. Ánh sáng nhiệt phía trên một nơi ở miền bắc Canada (60,3° B, 96,2° T) ngày 7 tháng 12 năm 2024, cùng các vật ấm từ 210 đến 250 K [@chen2026prefire].
:::
