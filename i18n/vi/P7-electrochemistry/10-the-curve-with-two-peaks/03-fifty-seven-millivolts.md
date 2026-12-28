---
title: Năm mươi bảy milivôn
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/03-fifty-seven-millivolts.md
source_hash: c3cc609f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn giải thích được một cái đỉnh. Bạn có nói được nó cao bao nhiêu và đứng ở đâu không? Với một cặp nhanh, bạn không cần máy tính để làm việc này, vì mọi đường cong như thế đều có cùng một hình dạng.

## Một hình dạng cho tất cả {#sec:duk-one-shape}

Ở Chương 9, mọi vùng vơi đều là cùng một bức tranh, chỉ co giãn khác nhau. Ở đây cũng vậy.

::: derivation der:duk-one-shape (Một đường cong cho mọi cặp nhanh) {lean="none: một phép đổi đơn vị"}
*Một nấc điện thế.* Trong @eq:duk-share, điện thế được đếm theo từng nấc $RT/(zF)$, tức là 25,7 mV với một electron ở 25 °C.

*Một nấc thời gian.* Để đi hết một nấc như thế, lần quét cần thời gian $\tau = RT/(zFv)$. Ở 0,1 V/s đó là 0,257 s.

*Một nấc đường.* Trong thời gian ấy, một hạt tự đi được khoảng $\sqrt{D\tau}$, ở đây là 13,4 µm.

*Một nấc dòng điện.* Phần thiếu đầy đủ $c^*$ trên độ dài này cho
$$ \frac{zFDc^*}{\sqrt{D\tau}} = zFc^*\sqrt{\frac{zFvD}{RT}}, $$
ở đây là 0,504 mA/cm².

*Hãy xem còn lại gì.* Đếm điện thế, thời gian, đường đi và dòng điện theo các nấc này. Khi ấy cả cân bằng ở kim loại lẫn định luật Fick thứ hai đều không còn con số nào có thể khác nhau từ cặp này sang cặp khác. Vậy mọi cặp nhanh có cùng một đường cong. Chỉ có chỗ quay đầu là có thể khác.
:::

::: figure fig:duk-one-shape-for-all {fig=p7-10-one-shape-for-all width=1}
Đường cong tính theo các nấc không có đơn vị. Điểm cao nhất của nó là 0,446, và nằm quá điểm giữa 1,11 nấc. Cặp nhanh nào có hai dạng tan cũng có đường cong này. Tính bằng cách cộng các vùng vơi của nhiều khoảnh khắc nhỏ.
:::

Độ cao của đỉnh phải tính từng bước, và @exr:duk-pencil làm việc ấy bằng bút chì. Một chương trình cho 0,4463. Con số này đã có trong sách từ lâu [@wikipediarandles2026].

::: law law:duk-peak-current (Độ cao của đỉnh thứ nhất) {lean="none: suy ra từ các định luật Fick và cân bằng ở kim loại; thừa số có được bằng cách cộng từng bước nhỏ"}
Với một cặp nhanh có hai dạng tan, ở một điện cực phẳng trong chất lỏng đứng yên có nhiều muối thêm vào, đỉnh thứ nhất có mật độ dòng điện
$$ j_\mathrm{p} = \qty{0.4463}{}\,zFc^*\sqrt{\frac{zFvD}{RT}}. $$ {#eq:duk-peak}
Chúng tôi viết độ lớn. Với sự khử, nó âm.
:::

Đó là phương trình Randles và Ševčík. Nồng độ đi vào nguyên vẹn. Tốc độ quét và hệ số khuếch tán đi vào bằng căn bậc hai, như mọi khi có thứ gì đó tự đi.

::: example ex:duk-peak (Chậm và nhanh)
Đỉnh của chất phản ứng của chúng ta cao bao nhiêu ở 0,1 V/s và ở 5 V/s?

*Căn bậc hai.* Tính bằng đơn vị SI,
$$ \sqrt{\frac{zFvD}{RT}} = \sqrt{\frac{\qty{96485}{}\times\qty{0.1}{}\times7\times10^{-10}}{\qty{8.314}{}\times\qty{298.15}{}}} = \qty{5.22e-5}{m/s}. $$

*Đỉnh.* $0{,}4463\times96{\,}485\times1\times5{,}22\times10^{-5} = \qty{2.25}{A/m^2}$, tức là 0,225 mA/cm².

*Nhanh hơn.* Từ 0,1 lên 5 V/s là 50 lần, và căn bậc hai của nó là 7,07. Vậy đỉnh cao 1,59 mA/cm².

*Kiểm tra.* Sau một bước nhảy, định luật Cottrell cho 0,225 mA/cm² vào lúc 0,41 s. Vậy khi ở đỉnh, lần quét có dòng điện như một bước nhảy đã bắt đầu trước đó 0,41 s. Trong thời gian này, lần quét đã đi được 41 mV.
:::

## Hai cái mốc {#sec:duk-two-marks}

Đỉnh nằm quá điểm giữa 1,11 nấc, và một nấc là $RT/(zF)$. Ở 25 °C, với một electron, đó là 28,5 mV. Tại chỗ này, @eq:duk-share nói rằng 75 phần trăm chất phản ứng ở kim loại đã phản ứng.

::: figure fig:duk-where-28-comes-from {fig=p7-10-where-28-comes-from width=1}
Trên: phần chất phản ứng ở kim loại đã phản ứng. Dưới: dòng điện. Điểm giữa là chỗ phần ấy bằng một nửa. Đỉnh đến sau đó 28,5 mV, khi phần ấy là ba phần tư. Tính cho một electron ở 25 °C.
:::

Lượt về có cùng hình dạng, nhưng lật lại. Vậy đỉnh của nó nằm ở phía bên kia, cũng cách khoảng chừng ấy.

::: law law:duk-two-marks (Hai cái mốc của một cặp nhanh) {lean="none: đọc từ đường cong đã tính"}
Với một cặp nhanh có hai dạng tan ở 25 °C, hai đỉnh nằm ở
$$ E_\mathrm{p} \approx E_{1/2} \pm \frac{\qty{28.5}{}\ \text{mV}}{z}. $$ {#eq:duk-two-marks}
Khoảng cách giữa chúng là khoảng $57\ \text{mV}/z$. Điểm giữa của chúng là $E_{1/2}$. Cả hai không phụ thuộc vào tốc độ quét, nồng độ hay diện tích.
:::

Chữ "khoảng" có lí do. Đỉnh thứ hai đứng trên cái đuôi của đỉnh thứ nhất, và một cái đuôi đang xuống thì đẩy cái đỉnh sang bên. Nếu bạn quay đầu ở 100 mV quá điểm giữa, khoảng cách là 60 mV. Với 200 mV là 58, và với 300 mV là 57,6. Nó không bao giờ xuống dưới 57,0. Cả ba khoảng cách đều tỉ lệ với nhiệt độ tính bằng kelvin.

Vậy một cái thước cho hai điều. *Khoảng cách cho biết số electron*, nếu cặp nhanh. *Điểm giữa cho biết thế nửa sóng.*

::: example ex:duk-half-wave (Điểm giữa của một con vịt đo được)
Đường cong đo được ở đầu chương có dòng điện cao nhất, 52,2 µA, ở 0,621 V. Dòng điện thấp nhất, −42,3 µA, ở 0,549 V. Hãy tìm thế nửa sóng. Đây có phải là một electron không? Cặp có nhanh không?

*Điểm giữa.* $(0{,}621 + 0{,}549)/2 = 0{,}585$ V. Tệp số liệu không nói đo so với điện cực nào. Vậy con số này là một chỗ trên một cái trục mà ta không biết số 0 của nó ở đâu.

*Khoảng cách.* 72 mV. Một electron hứa 57, hai electron hứa 29. Vậy đây là một electron, thừa ra 15 mV.

*Nhanh không?* Một đường cong không nói được. Phần thừa 15 mV có thể do electron bước qua chậm, hoặc do điện trở của chất lỏng. @sec:duk-tell-apart chỉ cách tìm ra. Ở nhiều phòng thí nghiệm, 70 hay 80 mV là một kết quả bình thường [@wikipediavoltammetry2026].
:::

::: figure fig:duk-ruler-on-a-duck {fig=p7-10-ruler-on-a-duck width=1}
Bạn đo cái gì, và đo từ vạch nào. Đỉnh thứ nhất đo từ dòng điện trước nó. Đỉnh thứ hai đo từ cái đuôi kéo dài của đỉnh thứ nhất (nét đứt). Số liệu: Willimetz và các cộng sự, 2026, CC BY 4.0 [@willimetz2026]; các vạch và dấu là của chúng tôi.
:::

## Đo từ vạch nào? {#sec:duk-which-line}

Hãy lấy số 0 làm mốc và đo cả hai đỉnh của đường cong tính ra. Khi quay đầu ở 200 mV quá điểm giữa, đỉnh thứ hai chỉ cao bằng 0,69 lần đỉnh thứ nhất. Có phải một phần sản phẩm đã mất không?

Không. Trong lúc đỉnh thứ hai mọc lên, cái đuôi của đỉnh thứ nhất vẫn còn đó ở bên dưới. Một lần quét không bao giờ quay đầu sẽ có dòng điện 70 µA/cm² vào lúc này. Hãy đo đỉnh thứ hai từ chỗ ấy: từ +70 xuống −155 là 225 µA/cm². Đó đúng là đỉnh thứ nhất. @exr:duk-second-peak-is-a-copy chứng tỏ rằng phải như thế.

Trong thực tế, người ta kéo dài cái đuôi bằng tay, và kết quả chỉ tốt bằng bàn tay ấy. Một tỉ số 0,95 hay 1,05 không phải là lời nhắn của tự nhiên.

## Căn bậc hai của tốc độ {#sec:duk-root-of-speed}

Bây giờ đến câu dự đoán ở đầu chương. Xoay núm vặn nhanh gấp mười, và đỉnh cao gấp $\sqrt{10} = 3{,}2$ lần. C đúng.

::: figure fig:duk-ducks-of-six-speeds {fig=p7-10-ducks-of-six-speeds width=1}
Cùng một cặp ở sáu tốc độ quét. Mỗi tốc độ nhanh gấp hai tốc độ trước, và mỗi đỉnh cao gấp 1,41 lần. Mọi đỉnh đều đứng ở hai điện thế như nhau. Hình tính ra.
:::

Ai chọn A thì chỉ nhìn vào điện thế. Nhưng dòng điện là lượng phản ứng *trong một giây*, và quét nhanh hơn thì dùng hết hàng xóm của kim loại trong thời gian ngắn hơn. Ai chọn B cũng có một ý hay. Thời gian để đến quả là ít hơn. Vì thế *điện tích* dưới đỉnh nhỏ đi 3,2 lần. Nhưng nó chạy qua trong một phần mười thời gian.

Hình ảnh tốt nhất là vùng vơi. Khi quét nhanh, vùng vơi không có thời gian để rộng ra, nên nó mỏng và chỗ dốc của nó rất dốc.

::: figure fig:duk-divide-by-the-root {fig=p7-10-divide-by-the-root width=1}
Bên trái: đỉnh của sáu đường cong vẽ theo căn bậc hai của tốc độ nằm trên một đường thẳng qua 0. Bên phải: mỗi đường trong sáu đường, chia cho căn bậc hai của tốc độ của nó. Chúng trùng vào một đường. Hình tính ra.
:::

::: figure fig:duk-change-the-speed {fig=p7-10-change-the-speed width=1 interactive=p7-change-the-speed}
Đường cong cho một tốc độ và một nồng độ. Trong hình động, bạn thay đổi cả hai. Hãy xem cái gì dời đi và cái gì ở lại: độ cao thay đổi, hai cái mốc ở nguyên chỗ.
:::

## Ba phép thử với một cái thước {#sec:duk-three-tests}

Một con vịt đo được có thể là của một cặp nhanh, cũng có thể không. Bây giờ bạn có ba phép thử.

::: figure fig:duk-test-of-a-fast-couple {fig=p7-10-test-of-a-fast-couple width=1}
Ba phép thử cho một cặp nhanh có hai dạng tan, và điều có thể đã xảy ra khi một phép thử hỏng.
:::

Đừng dừng lại sau một phép thử. Một màng dính vào kim loại cũng cho một đỉnh ở mỗi chiều. Nhưng mọi phân tử của nó đứng sẵn ở kim loại từ đầu, nên không có gì phải đi. Đỉnh của nó tăng theo *chính tốc độ quét* chứ không theo căn bậc hai (@exr:duk-film-on-the-metal). Một đường cong ở một tốc độ không cho bạn thấy sự khác nhau này.

::: check chk:fifty-seven-millivolts
1. Ở 25 °C, một cặp có hai đỉnh ở 0,412 và 0,353 V. $E_{1/2}$ và $z$ là bao nhiêu, nếu cặp nhanh?
2. Một đỉnh cao 12 µA ở 0,05 V/s. Ở 0,45 V/s nó cao bao nhiêu?
3. Bạn dùng nồng độ gấp đôi. Trong ba thứ, thứ nào thay đổi: độ cao của đỉnh, chỗ của nó, khoảng cách hai đỉnh?
4. Một người bạn đo đỉnh thứ hai từ số 0, thấy 0,7, và nói rằng 30 phần trăm sản phẩm đã bị phá huỷ. Bạn trả lời thế nào?
:::
