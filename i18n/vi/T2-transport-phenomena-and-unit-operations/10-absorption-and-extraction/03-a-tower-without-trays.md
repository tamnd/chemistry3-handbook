---
title: Một cái tháp không có mâm
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/03-a-tower-without-trays.md
source_hash: 87fdceeb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy hết mâm ra và đổ từng xô vòng vào. Nước chảy trên chúng thành một lớp mỏng, và khí luồn lách đi lên ở giữa. Bây giờ không còn chỗ nào để hai bên dừng lại và đồng ý với nhau. Ở độ cao nào, khí cũng còn đang cho, và nó không bao giờ cho xong. Vậy thì đếm thế nào?

## Một cái tháp đầy vòng {#sec:abx-packings}

Những cái vòng chỉ làm một việc: chúng cho nước một *bề mặt*. Loại cổ nhất là một mẩu ống, dài bằng rộng. Friedrich Raschig đã lấy bằng sáng chế cho nó vào năm 1914, và nó vẫn mang tên ông [@wikipediaraschigring2026]. Các loại vòng về sau có cửa sổ ở thành, để nước và khí vào được cả bên trong. Những miếng hình yên ngựa và những tấm gấp nếp cũng làm việc ấy (@fig:abx-packings).

::: figure fig:abx-packings {fig=t2-10-packings width=1}
Bốn thứ để đổ đầy một cái tháp: vòng trơn, vòng có cửa sổ, miếng yên ngựa, và những tấm gấp nếp xếp chồng. Chúng tôi vẽ, không đúng tỉ lệ.
:::

Bề mặt ấy là bao nhiêu? Một loại vòng đời sau được bán theo các cỡ cho 60 đến 440 m² trong mỗi mét khối tháp [@wikipediaraschigring2026]. Trong các ví dụ của chúng ta, một mét khối có 100 m² bề mặt ướt. Đó là một mặt sàn 10 m nhân 10 m, gói vào một cái hộp mà bạn ôm được. Ta viết $a_\mathrm{p}$ cho nó, với đơn vị m²/m³. Mà phần lớn cái hộp vẫn trống, để khí đi qua được.

## Chẻ câu hỏi làm đôi {#sec:abx-split}

"Tháp phải cao bao nhiêu?" có hai câu hỏi ở trong. Trộn chúng thì bạn lạc đường. Tách chúng ra thì câu nào cũng dễ (@fig:abx-two-questions-one-tower).

::: figure fig:abx-two-questions-one-tower {fig=t2-10-two-questions-one-tower width=1}
Hai câu hỏi cho một cái tháp. Câu bên trái hỏi về đường thẳng và đường cong, và câu trả lời không có đơn vị. Câu bên phải hỏi về màng, bề mặt và tốc độ, và câu trả lời tính bằng mét.
:::

- *Khí cần bao nhiêu cơ hội?* Điều này tuỳ vào việc nó phải giảm bao nhiêu, và nước cho phép đến đâu. Tốc độ không có mặt ở đây.
- *Một cơ hội cao bao nhiêu?* Điều này tuỳ vào các màng, vào bề mặt và vào việc khí bay qua nhanh đến đâu. Độ tinh khiết không có mặt ở đây.

Chiều cao là tích của hai số. Ở Chương 7, bạn cũng gặp cách chẻ đôi này với nhiệt, vì ở đó một thiết bị trao đổi nhiệt cũng có các đơn vị truyền.

## Cân bằng của một lát mỏng {#sec:abx-slice}

Hãy cắt từ tháp ra một lát mỏng, dày $\mathrm{d}z$ (@fig:abx-slice-of-a-tower). Gọi $u$ là tốc độ mà khí sẽ có nếu tháp rỗng, và $c_\mathrm{t}$ là nồng độ của toàn bộ khí.

::: figure fig:abx-slice-of-a-tower {fig=t2-10-slice-of-a-tower width=1}
Một lát của cái tháp. Khí từ dưới mang vào nhiều hơn một chút so với chỗ nó mang ra ở trên. Phần chênh đã đi qua hai lớp màng vào nước.
:::

Mỗi giây, có $c_\mathrm{t}u$ mol khí đi qua mỗi mét vuông của tháp. Giữa hai mặt của lát, phần mol của chất ấy giảm $\mathrm{d}y$. Chỗ thiếu đã đi vào nước, qua bề mặt ướt $a_\mathrm{p}\,\mathrm{d}z$ ở trong lát:
$$ c_\mathrm{t}\,u\,\mathrm{d}y = k_\mathrm{o}\,c_\mathrm{t}\,(y - y^*)\;a_\mathrm{p}\,\mathrm{d}z . $$ {#eq:abx-slice}
Bên phải là một mật độ dòng nhân với một bề mặt. Mật độ dòng là một hệ số $k_\mathrm{o}$ tính bằng m/s, nhân với khoảng cách từ đường thẳng đến đường cong. Chỉ số o lấy từ chữ *overall*, nghĩa là tổng, vì $k_\mathrm{o}$ có cả hai màng ở trong. Mục 10.4 sẽ tháo nó ra.

Đưa mọi thứ thuộc về $y$ sang một bên, và mọi thứ thuộc về cái tháp sang bên kia:
$$ \mathrm{d}z = \frac{u}{k_\mathrm{o}a_\mathrm{p}}\;\cdot\;\frac{\mathrm{d}y}{y - y^*} . $$
Thừa số thứ nhất là một chiều dài. Thừa số thứ hai là một con số thuần tuý. Hai câu hỏi của bạn đứng đó, cạnh nhau.

::: definition def:abx-transfer-unit (Đơn vị truyền của một phép rửa) {lean="none: một định nghĩa"}
*Số đơn vị truyền* của một chất khí trong một phép rửa là
$$ N_\mathrm{tu} = \int_{y_\mathrm{out}}^{y_\mathrm{in}} \frac{\mathrm{d}y}{y - y^*} , $$ {#eq:abx-number}
và *chiều cao của một đơn vị truyền* là
$$ H_\mathrm{tu} = \frac{u}{k_\mathrm{o}\,a_\mathrm{p}} . $$ {#eq:abx-unit-height}
:::

Nói bằng lời: trong một [[transfer-unit|đơn vị truyền]], phần mol trong khí giảm đi đúng bằng khoảng cách trung bình đến đường cong. Vậy một đơn vị là một cơ hội tốt.

Hãy nghĩ về $H_\mathrm{tu}$ bằng cái đồng hồ. Một cụm khí bay qua với tốc độ $u$. Trong một mét khối, bề mặt ướt vét khí với nhịp $k_\mathrm{o}a_\mathrm{p}$, tính bằng 1/s. Vậy $1/(k_\mathrm{o}a_\mathrm{p})$ là thời gian cho một cơ hội, và $H_\mathrm{tu}$ là quãng đường khí bay được trong thời gian ấy. Khí nhanh thì cần tháp cao, cũng như xe nhanh thì cần quãng đường dài để phanh.

::: theorem thm:abx-height (Chiều cao của tháp đệm) {lean="none: một phép cân bằng trên mô hình của một cái tháp, không phải một mệnh đề chỉ thuộc toán học"}
Một chất khí loãng được rửa ngược chiều trong một cái tháp cao $Z$, với cùng $u$, $k_\mathrm{o}$ và $a_\mathrm{p}$ ở mọi độ cao. Khi ấy
$$ Z = H_\mathrm{tu}\,N_\mathrm{tu} . $$ {#eq:abx-height}
Nếu chất lỏng đi vào thì sạch và $y^* = Kx$, số đơn vị là
$$ N_\mathrm{tu} = \frac{\ln\!\left[\left(1 - \dfrac{1}{\Phi}\right)\dfrac{y_\mathrm{in}}{y_\mathrm{out}} + \dfrac{1}{\Phi}\right]}{1 - \dfrac{1}{\Phi}} , $$ {#eq:abx-units}
còn với $\Phi$ = 1 thì nó là $y_\mathrm{in}/y_\mathrm{out} - 1$.
:::

::: derivation der:abx-height (Cộng các lát lại) {for=thm:abx-height lean="none: các bước là những cân bằng của một mô hình"}
1. Cộng mọi lát từ đỉnh, nơi $y = y_\mathrm{out}$, đến đáy, nơi $y = y_\mathrm{in}$. Chiều dài $H_\mathrm{tu}$ ở lát nào cũng như nhau, nên nó ra ngoài tổng. Cái còn lại là @eq:abx-number.
2. Đường làm việc cho $x = (y - y_\mathrm{out})\,\dot n_\mathrm{G}/\dot n_\mathrm{L}$ khi chất lỏng sạch. Vậy $y^* = Kx = (y - y_\mathrm{out})/\Phi$.
3. Khoảng cách đến đường cong là $y - y^* = (1 - 1/\Phi)\,y + y_\mathrm{out}/\Phi$. Nó thay đổi theo đường thẳng khi $y$ thay đổi.
4. Tích phân của nó là một logarit:
$$ N_\mathrm{tu} = \frac{1}{1 - 1/\Phi}\,\ln\frac{(1 - 1/\Phi)\,y_\mathrm{in} + y_\mathrm{out}/\Phi}{y_\mathrm{out}} . $$
Chia ở bên trong logarit thì được @eq:abx-units.
5. Nếu $\Phi = 1$ thì khoảng cách ở đâu cũng là $y_\mathrm{out}$, và tích phân là $(y_\mathrm{in} - y_\mathrm{out})/y_\mathrm{out}$.
:::

Hãy so với @eq:abx-stages. Logarit thì giống nhau, chỉ có con số ở dưới là khác. Vì thế, với mỗi phép rửa, hai cách đếm có một tỉ số cố định, $N_\mathrm{tu}/N = \ln\Phi/(1 - 1/\Phi)$. Với $\Phi$ = 1,425, tỉ số ấy là 1,19. Một bậc là một cú nhảy, còn một đơn vị truyền là một đoạn trượt, và một cú nhảy bằng khoảng một đoạn trượt.

::: figure fig:abx-chances-as-an-area {fig=t2-10-chances-as-an-area width=1}
Số đơn vị truyền là diện tích ở dưới đường $1/(y - y^*)$, từ phần mol đi ra đến phần mol đi vào. Vẽ cho phép rửa với lượng nước gấp 1,5 lần ít nhất. Một nửa diện tích nằm bên trái 0,63 phần trăm, nơi khí gần như đã sạch. Do tính ra.
:::

Nếu đường cân bằng không thẳng thì không có công thức. Khi ấy hãy vẽ $1/(y - y^*)$ theo $y$ rồi đếm các ô vuông ở dưới nó (@fig:abx-chances-as-an-area). Hình vẽ còn nói thêm một điều: phần cuối cùng là phần đắt nhất. Ở đó, khí hầu như chẳng còn gì để cho, nên khoảng cách nhỏ và cột đứng cao.

::: example ex:abx-tower-height (Từ đơn vị ra mét)
Dòng khí của @ex:abx-wash đi qua một cái tháp có vòng với $u$ = 1 m/s. Các vòng có $a_\mathrm{p}$ = 100 m²/m³, và hệ số là $k_\mathrm{o}$ = 0,017 m/s. Với lượng nước gấp 1,5 lần ít nhất, tháp phải cao bao nhiêu?

*Một đơn vị.*
$$ H_\mathrm{tu} = \frac{\qty{1}{m/s}}{\qty{0.017}{m/s}\times\qty{100}{m^2/m^3}} = \qty{0.59}{m} , $$
tức là khoảng 0,6 m.

*Số đơn vị.* Logarit là 1,90 như lúc trước, và $1 - 1/1{,}425 = 0{,}298$. Vậy $N_\mathrm{tu} = 1{,}90/0{,}298 = 6{,}4$.

*Chiều cao.* $Z = 0{,}6\times6{,}4 = 3{,}8$ m.

| Nước, tính theo lượng ít nhất | 1,05 | 1,1 | 1,2 | 1,5 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| số đơn vị truyền | 19,5 | 13,9 | 9,8 | 6,4 | 4,9 | 4,0 |
| chiều cao, m, với 0,6 m một đơn vị | 11,7 | 8,3 | 5,9 | 3,8 | 2,9 | 2,4 |

*Nhìn lại.* Cái đồng hồ cũng đồng ý. Trong 3,8 m, khí ở trong tháp khoảng 4 s. Một cơ hội mất $1/(0{,}017\times100) = 0{,}6$ s, và có sáu cơ hội như thế.
:::

::: figure fig:abx-grow-the-tower {fig=t2-10-grow-the-tower width=1 interactive=abx-grow-the-tower}
Phần mol trong khí theo chiều cao, cho phép rửa có $K$ = 1,2. Đường nét gạch là phần mol sẽ cân bằng với nước ở cùng độ cao. Khoảng cách giữa hai đường đẩy phép rửa đi. Do tính ra.
:::

Trong bản động của @fig:abx-grow-the-tower, bạn có thể làm cho tháp cao thêm, mở vòi, và đổi chiều cao của một đơn vị. Hãy thử một điều trước. Vặn nước xuống dưới lượng ít nhất, rồi cho tháp cao tuỳ thích. Hai đường gặp nhau ở đáy, và khí ở đỉnh không bao giờ sạch.

## Con số chín nào cũng cùng một giá {#sec:abx-each-nine}

Hãy quay lại phần dự đoán. Nước giữ chất khí ấy rất chặt, nên $y^*$ bằng không và nước không bao giờ đẩy lại. Khi ấy
$$ N_\mathrm{tu} = \int_{y_\mathrm{out}}^{y_\mathrm{in}}\frac{\mathrm{d}y}{y} = \ln\frac{y_\mathrm{in}}{y_\mathrm{out}} . $$ {#eq:abx-firm}
Với 95 phần trăm, khí giảm 20 lần, và việc ấy cần $\ln 20 = 3{,}0$ đơn vị. Với 99,75 phần trăm, nó giảm 400 lần, và việc ấy cần $\ln 400 = 6{,}0$ đơn vị. Vậy tháp phải cao *gấp đôi*: 8 m. Mỗi đoạn là một lần giảm 20 lần, và cứ giảm bằng ấy lần thì tốn bằng ấy chiều cao.

::: figure fig:abx-each-nine-costs-the-same {fig=t2-10-each-nine-costs-the-same width=1}
Phần còn lại theo chiều cao, cả hai đường đều với 0,6 m một đơn vị. Mỗi nấc của thang đo là mười lần. Với chất khí mà nước giữ chặt, nấc nào cũng tốn như nhau. Trong phép rửa của @ex:abx-wash, nước đẩy lại, và nấc nào cũng tốn hơn, về cuối thì hơn ba lần. Do tính ra.
:::

Nhiều người đoán một chiều cao gần 4,2 m, vì chỉ còn thiếu năm phần trăm. Người khác đoán 80 m, vì phần còn lại nhỏ đi hai mươi lần. Logarit thì nằm ở giữa.

Còn nếu nước đẩy lại thì sao? Hãy lấy phép rửa của @ex:abx-wash với $\Phi$ = 1,425. Với 95 phần trăm, nó cần 6,4 đơn vị, và với 99,75 phần trăm thì cần 16,1. Như thế không phải gấp đôi mà là gấp 2,5 lần. Nước đến phần dưới của tháp thì đã có sẵn một ít khí ấy, và những phân tử cuối cùng gặp một cánh cửa khép hờ. *Trước hết hãy hỏi nước giữ chất khí chặt đến đâu.*

::: figure fig:abx-check-height {fig=t2-10-check-height width=1}
Cho câu tự kiểm tra thứ ba. Hai phép rửa A và B, cùng một dòng khí, cùng một đích và cùng một loại vòng. Các đường cong cho thấy $1/(y - y^*)$ theo phần mol trong khí. Các con số là bịa ra.
:::

::: check chk:a-tower-without-trays
1. Một cái tháp có $H_\mathrm{tu}$ = 0,5 m và cao 4 m. Nó có bao nhiêu đơn vị truyền? Con số ấy thay đổi ra sao nếu khí chảy nhanh gấp đôi?
2. Nước giữ chặt một chất khí. Một cái tháp để lọt 1 phần trăm. Cái tháp cao gấp đôi để lọt bao nhiêu?
3. Trong @fig:abx-check-height, phép rửa nào cần tháp cao hơn, và phép rửa nào có nhiều nước hơn?
4. Mỗi điều sau đây làm thay đổi câu hỏi nào trong hai câu hỏi của @sec:abx-split: vòng nhỏ hơn, nước lạnh hơn, đích ngặt hơn, khí nhanh hơn?
:::
