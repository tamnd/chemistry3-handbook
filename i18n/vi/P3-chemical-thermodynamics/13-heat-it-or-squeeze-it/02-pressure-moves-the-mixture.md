---
title: Áp suất làm hỗn hợp dịch đi
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/02-pressure-moves-the-mixture.md
source_hash: d84fe5ca
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một hỗn hợp đang cân bằng và ấn pit-tông xuống cho đến khi áp suất tăng gấp đôi. Nhiều người trong chúng ta đã học điều xảy ra tiếp theo: "hằng số thay đổi", hoặc "hệ tự chống lại". Cả hai đều không phải. Trước hết hãy nhìn các con số.

## Hằng số không cảm thấy áp kế {#sec:sqz-k-stays}

@fig:sqz-k-stays có phản ứng tạo ammonia ở 450 °C dưới ba áp suất. Ba hỗn hợp khác xa nhau. Cột cuối thì hàng nào cũng giống hàng nào.

::: figure fig:sqz-k-stays {fig=p3-13-k-stays width=1}
Một nhiệt độ, ba áp suất. Phần của ba chất khí thay đổi mạnh, còn thương số của các áp suất riêng phần thì không. Khí lí tưởng, một phần nitơ với ba phần hydrogen.
:::

Bạn có thể biết điều này trước khi tính phép tính đầu tiên. $K$ đến từ $\Delta G^\circ$, và $\Delta G^\circ$ so sánh các khí ở trạng thái chuẩn, mỗi khí ở 1 bar. Áp suất trong bình của bạn không có mặt trong đó. Trong kí hiệu ° có một áp suất, và lúc nào cũng vẫn là áp suất ấy.

Vậy cái gì làm hỗn hợp dịch đi? Vế bên kia của phép so sánh, $Q_\mathrm{r}$.

## Ép nó lại {#sec:sqz-squeeze}

::: derivation der:sqz-pressure (Áp suất làm gì với thương số) {lean="none: một tích của các luỹ thừa, không có ý mới nào cho máy kiểm tra"}
*Dòng 1.* Trong hỗn hợp khí lí tưởng, $p_\mathrm{B} = x_\mathrm{B}\,p$. Đưa nó vào thương số:
$$ Q_\mathrm{r} = \prod_\mathrm{B}\left(\frac{x_\mathrm{B}\,p}{p^\circ}\right)^{\nu_\mathrm{B}} = Q_x\left(\frac{p}{p^\circ}\right)^{\Delta\nu}, \qquad Q_x = \prod_\mathrm{B} x_\mathrm{B}^{\nu_\mathrm{B}}, \quad \Delta\nu = \sum_\mathrm{B}\nu_\mathrm{B}. $$ {#eq:sqz-pressure}

*Dòng 2.* Ép khối khí nhanh đến mức chưa phân tử nào kịp phản ứng, và giữ nguyên nhiệt độ. Các phần mol giữ nguyên, nên $Q_x$ cũng vậy. Nếu áp suất tăng $f$ lần thì thương số tăng $f^{\Delta\nu}$ lần.

*Dòng 3.* Trước đó, độ dốc $\Delta G = RT\ln(Q_\mathrm{r}/K)$ bằng không. Bây giờ nó là
$$ \Delta G = \Delta\nu\,RT\ln f. $$ {#eq:sqz-slope-after}
Với $f > 1$, nó có dấu của $\Delta\nu$. Phản ứng đi về bên có ít phân tử khí hơn, cho đến khi $Q_\mathrm{r}$ lại bằng $K$.
:::

Với ammonia, $\Delta\nu = 2 - 1 - 3 = -2$. Tăng áp suất gấp đôi thì $Q_\mathrm{r}$ chỉ còn một phần tư của $K$. Độ dốc là $-2 \times 6{,}013 \times \ln 2 = \qty{-8.34}{kJ/mol}$, vậy ammonia hình thành. Từ 100 lên 200 atmôtphe, phần của nó đi từ 16,2 lên 25,5 phần trăm, và khi ấy $Q_\mathrm{r}$ lại là $4{,}90 \times 10^{-5}$.

Toàn bộ phần hoá học nằm trong một con số nhỏ, $\Delta\nu$. Bạn có nó bằng cách đếm phân tử, như trong @fig:sqz-count-molecules. Trong phản ứng khí than ướt, hai phân tử trở thành hai, $\Delta\nu = 0$, và áp suất biến mất khỏi @eq:sqz-pressure. Một nghìn atmôtphe khí lí tưởng cũng không làm hỗn hợp ấy nhúc nhích.

::: figure fig:sqz-count-molecules {fig=p3-13-count-molecules width=1}
Đếm trước, tính sau. Ở bên trái, bốn phân tử trở thành hai, và áp suất làm hỗn hợp dịch đi. Ở bên phải, hai trở thành hai, và nó không dịch.
:::

Đừng đếm chất rắn và chất lỏng. Khi đá vôi phân huỷ, $\ce{CaCO3(s) <=> CaO(s) + CO2(g)}$, chỉ có một phân tử khí mới, và $\Delta\nu = 1$. Hai chất rắn cũng đáp lại áp suất, nhưng rất nhẹ. Chương 6 đã nói khi nào phải xem lại chuyện này: ở hàng trăm atmôtphe, mà trong chương này thì mọi chất đều là khí.

Bây giờ bạn có thể lần ngón tay trên cả một tấm bản đồ. Ở @fig:sqz-press-ammonia, hãy chọn một áp suất và một nhiệt độ rồi đọc phần ammonia. Cách tính các đường cong này là chuyện của @sec:sqz-one-equation.

::: figure fig:sqz-press-ammonia {fig=p3-13-press-ammonia width=1 interactive=press-ammonia}
Lượng ammonia khi cân bằng ở mỗi áp suất cho đến 300 atmôtphe, ở đây là cho 450 °C. Ở áp suất nào cũng vậy, nung nóng thì mất bớt ammonia, ép lại thì lấy về được một phần.
:::

## Argon, theo hai cách {#sec:sqz-argon}

Bây giờ đến câu hỏi ở đầu chương. Argon đi vào bình, và áp kế tăng từ 100 lên 129 atmôtphe. Áp suất giúp ammonia, ta đã thấy thế. Argon có giúp không?

::: derivation der:sqz-inert-gas (Một chất khí không phản ứng) {lean="none: vẫn là tích như trước, thêm một lượng chất vào tổng"}
*Dòng 1.* Thương số chứa các áp suất riêng phần của những khí *có trong phương trình*. Argon không có ở đó.

*Dòng 2, thể tích không đổi.* Với khí lí tưởng, $p_\mathrm{B} = n_\mathrm{B}RT/V$. Argon không làm thay đổi $n_\mathrm{B}$, không làm thay đổi $V$, cũng không làm thay đổi $T$. Vậy mỗi $p_\mathrm{B}$ giữ nguyên, $Q_\mathrm{r}$ giữ nguyên, độ dốc vẫn bằng không, và *không có gì xảy ra*.

*Dòng 3, áp suất không đổi.* Bây giờ $p_\mathrm{B} = p\,n_\mathrm{B}/(n + n_\mathrm{Ar})$, trong đó $n$ đếm các khí tham gia phản ứng. Mọi áp suất riêng phần của chúng giảm theo cùng một hệ số $g = n/(n + n_\mathrm{Ar})$, vậy thương số trở thành
$$ Q_\mathrm{r} = K\,g^{\Delta\nu}. $$ {#eq:sqz-inert}
Đó là @eq:sqz-pressure với $g$ ở chỗ của $f$. Đối với phản ứng, chuyện này giống hệt như có ai đó *hạ* áp suất.
:::

Vậy câu trả lời cho câu hỏi mở đầu là C, nó giữ nguyên. Áp kế tăng vì nó đếm mọi phân tử đập vào thành của nó. Còn nitơ, hydrogen và ammonia thì vẫn chen nhau y như trước. Điều phản ứng cảm thấy là đám đông của chính những chất tham gia. Trong @fig:sqz-argon-two-ways, bạn có thể ép argon vào theo cả hai cách.

::: example ex:sqz-inert-gas (Một mol argon, hai lần)
Hệ là một mol $\ce{N2}$ và ba mol $\ce{H2}$, đang cân bằng ở 450 °C và 100 atmôtphe (101,325 bar), khí lí tưởng với $K = 4{,}90 \times 10^{-5}$. Độ tiến triển là 0,279 mol: 0,721 mol $\ce{N2}$, 2,164 mol $\ce{H2}$ và 0,557 mol $\ce{NH3}$. Một mol argon đi vào. Điều gì xảy ra ở thể tích không đổi, và điều gì ở áp suất không đổi?

*Thể tích không đổi.* Bình có dung tích 2,043 L. Áp suất của argon là $1 \times 0{,}083145 \times 723{,}15/2{,}043 = \qty{29.4}{bar}$, tức là 29 atm. Áp kế chỉ 129 atm. Các lượng chất giữ nguyên.

*Áp suất không đổi.* Ta tìm độ tiến triển $\xi$ làm cho thương số bằng $K$, với tổng cộng $5 - 2\xi$ mol:
$$ \frac{(2\xi)^2\,(5-2\xi)^2}{(1-\xi)\,(3-3\xi)^3}\left(\frac{1}{\qty{101.325}{}}\right)^2 = \qty{4.90}{} \times 10^{-5}. $$
Thử các giá trị giữa 0 và 0,279 thì được $\xi = 0{,}237$. Vậy còn lại 0,474 mol ammonia, và 15 phần trăm của nó đã quay về điểm đầu.

*Cách thứ hai.* Đưa các lượng chất vào. Tổng là 4,526 mol. Các áp suất riêng phần là 17,1; 51,2 và 10,6 bar, và $10{,}61^2/(17{,}08 \times 51{,}24^3) = 4{,}90 \times 10^{-5}$. Ba chất khí cộng lại có 78 atmôtphe. Và một hỗn hợp không có argon ở 78 atmôtphe có đúng độ tiến triển ấy.
:::

::: figure fig:sqz-argon-two-ways {fig=p3-13-argon-two-ways width=1 interactive=argon-two-ways}
Cũng lượng argon ấy, theo hai cách. Khi thành bình cố định, lượng ammonia không đổi, áp kế có nói gì cũng mặc. Dưới một pit-tông với áp suất không đổi, mỗi mol argon làm mất bớt ammonia.
:::

Với khí thực, câu trả lời thứ nhất không hoàn toàn chính xác. Ở 129 atmôtphe, argon làm thay đổi hoạt áp của các khí bên cạnh khoảng một phần trăm, và hỗn hợp dịch đi một chút. Nếu câu hỏi là về tác dụng *chính* thì chuyện này không quan trọng. @sec:sqz-factor cho biết cách tính phần còn lại.

Trường hợp thứ hai không phải do thầy cô bịa ra. Không khí mà nhà máy lấy nitơ có argon ở trong, và argon không rời đi cùng chất nào cả. Ở một nhà máy cho khí chạy hết vòng này đến vòng khác, nó ở lại và tích dần (@fig:sqz-argon-in-the-loop). Nhà máy giữ áp suất không đổi, vậy argon chiếm chỗ của các khí khác. Vì thế lúc nào cũng có một phần nhỏ khí được xả ra khỏi vòng.

::: figure fig:sqz-argon-in-the-loop {fig=p3-13-argon-in-the-loop width=1}
Vì sao một vòng khí cần có lối ra. Nếu khí mới có 0,3 phần trăm argon, và trong vòng được phép có 10 phần trăm, thì cứ 100 phần vào phải có 3 phần ra. Con số 10 phần trăm là tự đặt ra, còn phép cân đối thì không.
:::

## Thêm nitơ, bớt ammonia {#sec:sqz-nitrogen}

Còn một bất ngờ nữa. Cho thêm một *chất phản ứng* vào thì có thêm sản phẩm. Quy tắc ấy thì chắc rồi, phải không?

Ở thể tích không đổi thì chắc. Khi ấy chỉ $p(\ce{N2})$ tăng, nó đứng ở mẫu số của $Q_\mathrm{r}$, và thương số giảm. Ở áp suất không đổi, lượng nitơ mới làm hai việc. Nó tăng phần của chính nó, và nó làm loãng hydrogen cùng ammonia, giống như argon. Việc nào thắng? Hãy viết thương số theo các lượng chất:
$$ Q_\mathrm{r} = \frac{n(\ce{NH3})^2\;n^2}{n(\ce{N2})\;n(\ce{H2})^3}\left(\frac{p^\circ}{p}\right)^2. $$
Thêm một chút nitơ $\delta$. Trong logarit, $n^2$ mang đến $2\delta/n$, còn $n(\ce{N2})$ mang đến $-\delta/n(\ce{N2})$. Tổng của chúng dương ngay khi $n(\ce{N2}) > n/2$. *Nếu nitơ đã chiếm hơn một nửa khối khí thì thêm nitơ sẽ làm bớt ammonia.*

Hãy lấy một hỗn hợp gồm 6 mol $\ce{N2}$, 2 mol $\ce{H2}$ và 2 mol $\ce{NH3}$, đang cân bằng ở một nhiệt độ và áp suất nào đó. Cho thêm một mol nitơ. Thương số thay đổi $(11/10)^2 \times 6/7 = 1{,}037$ lần. Bây giờ nó quá lớn, và ammonia phân huỷ: từ 2 mol xuống 1,988. Tác dụng ấy nhỏ, và bài học nằm ở *dấu* của nó. @fig:sqz-add-nitrogen-and-lose có cả đường cong cho một lượng hydrogen cố định.

::: figure fig:sqz-add-nitrogen-and-lose {fig=p3-13-add-nitrogen-and-lose width=1}
Ba mol hydrogen ở 450 °C và áp suất không đổi 100 atmôtphe, với ngày càng nhiều nitơ. Ammonia nhiều nhất khi có ba mol nitơ. Sau đó, mỗi mol thêm vào lại lấy bớt đi một ít.
:::

## Một quy tắc và giới hạn của nó {#sec:sqz-rule}

Tập P2 đã cho bạn quy tắc mang tên Henry Le Chatelier, và cả các giới hạn của nó (@sec:far-rule-limits). Nói ngắn gọn, quy tắc bảo rằng một hệ bị tác động sẽ dịch chuyển để làm yếu tác động ấy. Bây giờ bạn có thứ tốt hơn: dấu của $\ln(Q_\mathrm{r}/K)$ sau tác động. @fig:sqz-rule-and-its-edge đặt hai thứ cạnh nhau.

::: figure fig:sqz-rule-and-its-edge {fig=p3-13-rule-and-its-edge width=1}
Sáu tác động lên hỗn hợp ammonia. Quy tắc ngắn đúng trong những trường hợp đơn giản. Ở những trường hợp khác, bạn phải biết nó nói về áp suất nào trong hai áp suất, nếu không thì nó sai.
:::

Đây có phải là những góc khuất hiếm gặp, chỉ để ra đề thi? Hai nghiên cứu nói rằng người ta thật sự vấp phải chúng. Juan Quílez-Pardo và Joan Solaz-Portolés cho 170 sinh viên năm thứ nhất làm một bài kiểm tra viết, và nhờ 40 giáo viên hoá học giải một bài toán loại này. Họ thấy quy tắc được áp dụng cả ở những chỗ nó không còn đúng, còn định luật cân bằng thì ít ai dùng [@quilezpardo1995]. Derek Cheung hỏi 33 giáo viên trung học ở Hong Kong ba câu hỏi mở. Phần lớn họ trả lời sai, và ông cho rằng đó là do tin vào quy tắc [@cheung2009]. Với cả hai nghiên cứu, chúng tôi chỉ đọc được phần tóm tắt.

Vậy hãy giữ quy tắc như một mẹo nhớ. Khi có người hỏi chuyện gì sẽ xảy ra, hãy hỏi lại: cái gì được giữ không đổi? Rồi nhìn $Q_\mathrm{r}$.

::: check chk:pressure-moves
1. Trong @fig:sqz-check-argon, một chất khí gồm các cặp nguyên tử đang cân bằng với các nguyên tử riêng lẻ, $\ce{A2 <=> 2A}$. Argon đi vào theo hai cách. Ở bình nào có chuyện xảy ra, và theo chiều nào?
2. Hydrogen và hơi iodine đang cân bằng với $\ce{HI}$: $\ce{H2 + I2 <=> 2HI}$. Argon đi vào ở áp suất không đổi. Chuyện gì xảy ra?
3. Bạn tăng gấp đôi thể tích của hỗn hợp ammonia ở @ex:sqz-inert-gas, tại 450 °C. Ngay lúc đó $Q_\mathrm{r}$ thay đổi bao nhiêu lần, và phản ứng làm gì?
4. "Ở 200 atmôtphe, $K$ lớn gấp bốn lần so với ở 100, nên có nhiều ammonia hơn." Hãy sửa câu này cho đúng.
:::

::: figure fig:sqz-check-argon {fig=p3-13-check-argon width=1}
Dùng cho câu 1. Khối khí trước khi argon vào và ngay sau khi argon vào: với thành bình cố định, và dưới một pit-tông với áp suất không đổi.
:::
