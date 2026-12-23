---
title: Chỗ phẳng và chỗ cong
source: content/F1-mathematics-for-chemists/04-slopes/05-flat-points-and-bends.md
source_hash: 441cab98
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái hồ nhỏ ở xứ lạnh nằm trong gió tháng Mười một. Không khí lấy nhiệt từ mặt hồ. Lớp nước trên cùng lạnh đi, mà nước lạnh hơn thì nặng hơn, nên nó chìm xuống. Nước ấm hơn trồi lên rồi đến lượt mình cũng nguội. Cứ thế cả hồ lạnh dần, xuống tận đáy. Rồi một đêm nọ, sự chìm ấy dừng lại. Lớp trên cùng vẫn tiếp tục nguội, nhưng nằm yên tại chỗ. Vài ngày sau, mặt hồ đóng băng, còn cá dưới đáy vẫn có nước ở khoảng 4 °C.

Cái gì đã làm nước thôi chìm? Bảng khối lượng riêng của nước cho biết điều đó [@nistfluid2026].

| Nhiệt độ, °C | Khối lượng riêng, kg/m³ | Độ dốc đến hàng sau, kg/m³ mỗi độ |
| --- | --- | --- |
| 1 | 999,9018 | +0,0412 |
| 2 | 999,9430 | +0,0242 |
| 3 | 999,9672 | +0,0077 |
| 4 | 999,9749 | −0,0083 |
| 5 | 999,9666 | −0,0237 |
| 6 | 999,9429 | −0,0386 |
| 7 | 999,9043 | |

Hãy đọc cột cuối từ dưới lên trên, theo đúng đường đi của cái hồ. Từ 7 xuống 4 °C, độ dốc âm: nước lạnh hơn thì nặng hơn, và nó chìm. Dưới 4 °C, độ dốc dương. Ở đó nước lạnh hơn lại *nhẹ hơn*, và nó nổi. @fig:slo-lake vẽ cả hai trường hợp.

::: figure fig:slo-lake {fig=f1-04-lake width=1}
Cái hồ trước và sau cái đêm mà nước thôi chìm. (a) Lớp trên cùng lạnh hơn phần còn lại, và có khối lượng riêng lớn hơn. Nó chìm. (b) Lớp trên cùng lạnh hơn 4 °C, và có khối lượng riêng nhỏ hơn. Nó nằm yên, và băng hình thành ở đó. Màu xanh càng đậm thì khối lượng riêng càng lớn. Hình vẽ không theo tỉ lệ, cho một hồ nước ngọt không có gió.
:::

Hồ thật còn có gió khuấy nước, và dưới nhiều mét nước thì áp suất cao hơn. Vì thế con số thật ở đáy hồ có thể thấp hơn một chút. Nhưng lí do khiến băng nằm ở trên mặt chính là dấu của một độ dốc.

## Nơi độ dốc bằng không {#sec:slo-flat}

Độ dốc đi từ cộng sang trừ. Ở giữa, nó phải có lúc bằng không, và ở đó khối lượng riêng đạt đỉnh. Tại nhiệt độ nào?

Không đúng tại 4 °C. Độ dốc +0,0077 là trung bình từ 3 đến 4 °C, nên nó thuộc về điểm giữa, 3,5 °C. Độ dốc −0,0083 thuộc về 4,5 °C. Trong một độ ấy, độ dốc giảm 0,0160. Để về đến không, nó phải giảm 0,0077, và việc đó cần $0{,}0077/0{,}0160 = 0{,}48$ độ. Vậy đỉnh nằm ở $3{,}5 + 0{,}48 = 3{,}98$ °C. @fig:slo-water-density vẽ cả hai cột của bảng.

::: figure fig:slo-water-density {fig=f1-04-water-density width=1}
Nước ở áp suất của không khí ngang mực nước biển. (a) Phần khối lượng riêng vượt quá 999 kg/m³. (b) Độ dốc giữa các giá trị cạnh nhau, mỗi độ dốc đặt ở điểm giữa của khoảng. Chúng đi qua số không tại 3,98 °C. Số liệu: [@nistfluid2026].
:::

Hãy nhìn hai hình và tự hỏi: bạn muốn tìm đỉnh ở hình nào hơn? Trong (a), đường cong ở đó phẳng, và từ 3 đến 5 °C khối lượng riêng chỉ thay đổi 0,008 kg/m³, tức là tám phần triệu của chính nó. Quanh đỉnh, hầu như chẳng có gì xảy ra. Trong (b), đường nối các độ dốc cắt qua số không mà không hề chậm lại. Vậy đừng tìm đỉnh ở các độ cao. Hãy tìm số không ở các độ dốc.

Có phải ở đỉnh nào độ dốc cũng bằng không? Phải, nếu ở đó đường cong có độ dốc.

::: theorem thm:slo-flat (Đỉnh thì phẳng) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Một đại lượng có giá trị lớn nhất tại một điểm nằm *bên trong* một khoảng, và có đạo hàm tại điểm ấy. Khi đó đạo hàm ở đấy bằng không. Với giá trị nhỏ nhất cũng vậy.
:::

::: proof
Hãy đứng trên đỉnh. Bước tới một bước thì bạn đi xuống hoặc vẫn ở ngang đó. Vậy $\Delta f$ âm hoặc bằng không, $\Delta x$ dương, và mỗi độ dốc trung bình âm hoặc bằng không. Lùi một bước thì bạn cũng đi xuống hoặc vẫn ở ngang đó. Nhưng lần này $\Delta x$ âm, mà trừ chia cho trừ thành cộng. Vậy mỗi độ dốc trung bình dương hoặc bằng không. Đạo hàm là con số duy nhất mà cả hai loại độ dốc cùng tiến về. Chỉ có số không hợp với cả hai phía. Với giá trị nhỏ nhất, hãy đổi chỗ cộng và trừ.
:::

Định lí này chỉ đúng theo một chiều. Khi độ dốc bằng không, có thể bạn đang ở trên đỉnh, ở dưới đáy, hoặc ở một bậc thềm nơi đường cong nghỉ chân rồi lại đi tiếp theo hướng cũ. Vì thế hãy xem dấu ở trước và ở sau. Còn nếu giá trị lớn nhất nằm ở *đầu mút* của bảng, thì độ dốc ở đó có thể là bất cứ số nào. Có khi đỉnh nằm ngoài bảng.

## Đến nhiều hơn đi {#sec:slo-generator}

Bệnh viện lấy technetium-99m từ một cái cột nhỏ chứa molybdenum-99. Hạt nhân molybdenum biến dần thành hạt nhân technetium, với chu kì bán rã 65,9 giờ. Technetium rơi xuống trạng thái thấp hơn với chu kì bán rã 6,0 giờ [@lnhb]. Nước muối cuốn technetium ra và để molybdenum lại trong cột. Sau đó technetium lại nhiều dần lên. Khi nào thì có nhiều nhất?

Lúc đầu chưa có technetium, nên chẳng có gì để mất đi. Nó chỉ có đến. Càng có nhiều thì mỗi giây càng mất đi nhiều. Đến một lúc nào đó, bao nhiêu hạt nhân đến thì bấy nhiêu hạt nhân đi. Đúng lúc ấy độ dốc bằng không, và số lượng ở trên đỉnh. Sau đó molybdenum cho ngày càng ít, đi nhiều hơn đến, và độ dốc âm. @fig:slo-sign-of-slope có đường cong này cùng độ dốc của nó.

::: figure fig:slo-sign-of-slope {fig=f1-04-sign-of-slope width=0.85}
Technetium-99m trong một cái cột được rửa vào thời điểm 0. Trên: số hạt nhân, tính cho mỗi 100 hạt nhân molybdenum lúc đầu. Dưới: độ dốc. Ở chỗ độ dốc bằng không, 22,8 giờ sau khi rửa, đường cong trên nằm ngang. Tính từ hai chu kì bán rã và từ 87,6 phần trăm molybdenum đi theo lối này.
:::

Đỉnh đến sau 22,8 giờ. Đó là gần một ngày, nên bệnh viện có thể rửa cột vào mỗi buổi sáng. Không ai phải canh cho đúng giờ. Sớm hay muộn một giờ chỉ làm mất chưa đến một phần nghìn lượng technetium, vì đỉnh thì phẳng.

Trong hoá học, hãy đọc một chỗ phẳng theo cách ấy. Nó không nói rằng chẳng có gì xảy ra. Mỗi giây có hàng triệu hạt nhân đến, và cũng chừng ấy hạt nhân đi. Độ dốc là hiệu của hai bên.

## Tìm đỉnh qua ba điểm {#sec:slo-three-points}

Việc ta đã làm với 3, 4 và 5 °C có thể làm một lần cho mọi bảng số. Hãy lấy số đo cao nhất cùng hai số bên cạnh, rồi cho đi qua ba điểm ấy đường cong đơn giản nhất có đỉnh. Đó là một parabol.

::: derivation der:slo-parabola (Đỉnh của parabol qua ba điểm)
Ba số đo cách đều nhau một khoảng $h$: $y_-$ ở bên trái, $y_0$ ở giữa tại $x_0$, và $y_+$ ở bên phải.

Độ dốc trung bình của nửa trái là $(y_0 - y_-)/h$, và nó thuộc về $x_0 - h/2$. Với parabol, điều này đúng chính xác: @eq:slo-square-chord đã cho $2x + \Delta x$ với $x^2$, và đó là độ dốc $2x$ tại điểm giữa, $x + \Delta x/2$. Độ dốc trung bình của nửa phải là $(y_+ - y_0)/h$, tại $x_0 + h/2$.

Tại chính $x_0$, độ dốc là trung bình của hai độ dốc ấy:
$$ \frac{1}{2}\left(\frac{y_0 - y_-}{h} + \frac{y_+ - y_0}{h}\right) = \frac{y_+ - y_-}{2h}. $$
Trên khoảng $h$, độ dốc đổi từ giá trị bên trái sang giá trị bên phải, nên cứ mỗi đơn vị của $x$ nó thay đổi
$$ \frac{1}{h}\left(\frac{y_+ - y_0}{h} - \frac{y_0 - y_-}{h}\right) = \frac{y_+ - 2y_0 + y_-}{h^2}. $$
Độ dốc của parabol là một đường thẳng. Nó về đến không khi bạn đi từ $x_0$ một đoạn bằng độ dốc ở đó chia cho mức thay đổi của độ dốc, rồi đổi dấu. Vậy đỉnh nằm tại
<!-- chb:allow U003 x_0, h and y are any quantities of a table -->
$$ x_0 - h\,\frac{y_+ - y_-}{2\,(y_+ - 2y_0 + y_-)}. $$ {#eq:slo-parabola}
:::

::: lean der:slo-parabola
**Một máy tính đã kiểm tra điều này.** Lean lấy một parabol có đỉnh ở phía trên, đọc nó tại ba chỗ, và kiểm tra rằng @eq:slo-parabola cho đúng đỉnh: ở mọi chỗ khác, đường cong đều thấp hơn. Với một đường cong không phải parabol, phát biểu này không nói gì. Ví dụ tiếp theo cho biết khi ấy ta có thể lệch bao xa.
:::

::: example ex:slo-water (Đỉnh của nước)
Với 3, 4 và 5 °C, bước $h$ là 1 độ. Tử số của phân số là $999{,}9666 - 999{,}9672 = -0{,}0006$. Ở mẫu số, $999{,}9666 - 2 \times 999{,}9749 + 999{,}9672 = -0{,}0160$, và hai lần số ấy là $-0{,}0320$. Đỉnh nằm tại
$$ 4 - 1 \times \frac{-\qty{0.0006}{}}{-\qty{0.0320}{}} = 4 - \qty{0.019}{} = \qty{3.98}{} $$
độ Celsius, như lần trước. @fig:slo-three-point-top vẽ parabol ấy và độ dốc của nó. Với 2, 4 và 6 °C, cũng công thức này cho 4,00. Đường cong của nước không phải parabol, và khi bước dài hơn thì bạn nhận ra điều đó.
:::

::: figure fig:slo-three-point-top {fig=f1-04-three-point-top width=0.85}
Trên: parabol qua các khối lượng riêng của nước ở 3, 4 và 5 °C, tính bằng gam trên mét khối so với giá trị ở giữa. Dưới: độ dốc của nó. Hai độ dốc trung bình nằm ở điểm giữa của bước mình, và đường thẳng qua chúng bằng không tại 3,98 °C.
:::

Bạn đã gặp chuyện này ở @sec:slopes-from-data. Bước dài thì có sai số do độ cong, bước ngắn thì có sai số do chữ số cuối. Ở đây khối lượng riêng có bốn chữ số thập phân. Nếu chỉ có hai, thì ở 3, 4 và 5 °C ta sẽ được ba lần 999,97, và công thức đem không chia cho không.

## Nơi đường cong dốc nhất {#sec:slo-steepest}

Bây giờ là một đường cong mà chỗ đáng chú ý lại không phẳng. Trong bình có 25,0 mL ethanoic acid, tức acetic acid, acid của giấm. Dung dịch sodium hydroxide 0,100 mol/L chảy vào từ burette, và một máy đo cho biết pH. Đó là phép chuẩn độ, và Tập P2, Chương 2, có bài thí nghiệm này, làm cùng giáo viên. Ở đây ta chỉ tính ra các số đo. @fig:slo-titration-slope vẽ chúng, và vẽ độ dốc của chúng bên dưới.

::: figure fig:slo-titration-slope {fig=f1-04-titration-slope interactive=titration-tangent width=0.85}
Một phép chuẩn độ ethanoic acid (0,0966 mol/L, $\mathrm{p}K_\mathrm{a}$ 4,76) bằng sodium hydroxide, do máy tính tính ra. Trên: pH. Dưới: độ dốc của nó, tính bằng số bậc pH mỗi mL. Đỉnh nhọn nằm tại 24,15 mL, khi mỗi phân tử acid đã nhận một hydroxide. Nó lên đến 83, vượt xa khung hình.
:::

pH nhích từng chút, rồi vọt lên, rồi lại nhích từng chút. Hình dưới cho biết vì sao cú vọt ấy có ích đến thế. Độ dốc có một đỉnh nhọn, và đỉnh ấy nằm tại [điểm tương đương]{.idx}, khi base đã phản ứng vừa hết với acid. Trước đó, phần acid còn lại bắt lấy hydroxide. Sau đó, hydroxide đã dư sẵn. Chỉ ở khoảng giữa, một giọt mới làm thay đổi cả bình.

::: example ex:slo-titration (Tìm điểm cuối của phép chuẩn độ bằng độ dốc)
Một máy đo cho các số sau (tính ra rồi làm tròn đến 0,01):

| Thể tích, mL | pH | Độ dốc đến hàng sau, mỗi mL |
| --- | --- | --- |
| 23,7 | 6,48 | 1,30 |
| 23,9 | 6,74 | 3,50 |
| 24,1 | 7,44 | 15,20 |
| 24,3 | 10,48 | 1,85 |
| 24,5 | 10,85 | 0,95 |
| 24,7 | 11,04 | |

Bước dốc nhất đi từ 24,1 đến 24,3 mL. Vậy điểm tương đương nằm giữa hai số ấy, tại 24,2 mL, sai lệch chừng 0,1 mL. Bấy nhiêu base chứa $24{,}2 \times 0{,}100 = 2{,}42$ mmol, và như thế acid có
$$ \frac{\qty{2.42}{mmol}}{\qty{25.0}{mL}} = \qty{0.0968}{mol/L}. $$
Ta đã đưa 0,0966 vào phép tính. Các độ dốc đã tìm lại được nó.
:::

Bảng nói độ dốc lớn nhất là 15,2, còn chú thích hình nói 83. Số nào đúng? Cả hai đều đúng, mỗi số với bước của mình. Bước 0,2 mL quá dài so với một đỉnh nhọn như thế, nên *độ cao* của đỉnh tính ra thấp đi rất nhiều. Nhưng *vị trí* của nó thì đúng, sai không quá nửa bước. Ở đây ta chỉ hỏi vị trí. Hãy luôn biết rõ mình cần cái nào trong hai cái ấy.

Trên đường cong còn một chỗ đặc biệt thứ hai. Trước cú vọt, độ dốc nhỏ nhất ở gần 12 mL, chỉ 0,07 mỗi mL. Ở đó một nửa số acid đã phản ứng, và pH 4,76 chính là $\mathrm{p}K_\mathrm{a}$. Thêm một giọt base, cả bình hầu như không hay biết. Một dung dịch như thế là dung dịch đệm, và Tập P2, Chương 9, sẽ pha một dung dịch đệm.

## Cong lên, cong xuống {#sec:slo-bend}

Hãy nhìn cú vọt thêm lần nữa. Cho đến chỗ dốc nhất, độ dốc tăng, và đường cong cong lên, như lòng một cái chén. Sau chỗ ấy độ dốc giảm, và đường cong cong xuống, như một cái mũ úp. @fig:slo-bend có mỗi loại một hình. Nơi loại này chuyển sang loại kia là [điểm uốn]{.idx}. Với một đường cong trơn tru, "dốc nhất" nghĩa là như vậy: tại đó, chiều cong đổi bên.

::: figure fig:slo-bend {fig=f1-04-bend width=1}
Ba đoạn đường cong. (a) Độ dốc tăng, và cát tuyến (nét đứt) nằm trên đường cong. (b) Độ dốc giảm, và cát tuyến nằm dưới. (c) Tại điểm uốn, chiều cong đổi bên.
:::

Các cát tuyến là một phép thử bằng mắt. Hãy đặt thước nối hai điểm của đường cong. Nếu đường cong võng xuống dưới thước, nó cong lên. Nếu nó vồng lên trên thước, nó cong xuống.

Bản thân độ cong cũng là một độ dốc: độ dốc của độ dốc. Kí hiệu của nó là

$$ \frac{\mathrm{d}^2 f}{\mathrm{d}x^2}, $$ {#eq:slo-second}

đọc là "đê hai ép trên đê ích-xì bình phương", và tên của nó là [đạo hàm cấp hai]{.idx}. Số 2 nhỏ không phải là luỹ thừa. Nó đếm số lần bạn đã lấy độ dốc. Với nước ở gần 4 °C, cứ mỗi độ thì độ dốc giảm 0,016, nên đạo hàm cấp hai của khối lượng riêng là $-0{,}016$ kg/m³ mỗi độ, mỗi độ. Ở một đỉnh, nó âm, và ở một đáy, nó dương.

Hãy thử với không khí ở Mauna Loa. Chỉ lấy các tháng 5, để mùa không quấy rầy ta [@scripps2026].

| Tháng 5 năm | $\ce{CO2}$, ppm | Độ dốc đến hàng sau, ppm mỗi năm |
| --- | --- | --- |
| 1995 | 363,16 | 1,89 |
| 2005 | 382,05 | 2,25 |
| 2015 | 404,51 | 2,52 |
| 2025 | 429,66 | |

Lượng $\ce{CO2}$ tăng. Đó là đạo hàm cấp một. Nhưng độ dốc cũng tăng, từ 1,89 lên 2,52 ppm mỗi năm giữa điểm giữa của mười năm đầu và điểm giữa của mười năm cuối, cách nhau 20 năm. Như thế là 0,03 ppm mỗi năm, mỗi năm. Đường cong cong lên.

Bây giờ hãy trở lại với hai người bạn ở đầu chương. Người thứ nhất có một độ dốc đúng cho một mùa hè, còn người thứ hai có một độ dốc đúng cho một năm. Không độ dốc nào sai cả. Câu hỏi còn dang dở cho đến khi có người nói rõ khoảng thời gian. Và đường cong còn nói được nhiều hơn điều cả hai đã hỏi: nó đang lên, và đang lên nhanh hơn trước.

::: check chk:flat-points-and-bends
1. Độ hấp thụ của một dung dịch là 0,612 tại 500 nm, 0,655 tại 510 nm và 0,640 tại 520 nm. Đỉnh nằm giữa hai bước sóng nào, và hai độ dốc nào cho bạn biết điều đó?
2. Một cái cột đã được rửa cách đây 40 giờ. Bây giờ technetium đến nhiều hơn hay đi nhiều hơn? Độ dốc mang dấu gì?
3. Trong một bảng độ tan của một muối, giá trị lớn nhất nằm ở hàng cuối, tại 100 °C. Bạn có được nói rằng ở đó độ dốc bằng không?
4. Nồng độ $c_0\,\mathrm{e}^{-kt}$ giảm dần. Đường cong cong lên hay cong xuống? Hãy dùng thước, rồi dùng độ dốc.
5. Tốc độ của một phản ứng nhỏ dần, nhưng chưa bằng không. Lượng sản phẩm có còn tăng không?
:::

Bây giờ bạn đã đi được từ độ cao đến độ dốc: từ chỗ có bao nhiêu đến chỗ thay đổi nhanh bao nhiêu. Nhiều khi nhà hoá học lại gặp chiều ngược lại. Dụng cụ cho biết tốc độ, còn câu hỏi là tất cả được bao nhiêu. Đường về là một diện tích, và Chương 5 đi con đường ấy.
