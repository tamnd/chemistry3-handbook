---
title: Một chiều dài là một thời gian
source: content/P4-chemical-kinetics/13-faster-than-mixing/01-a-length-is-a-time.md
source_hash: 4cb13f02
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn rót cốc này vào cốc kia, khuấy, rồi bấm đồng hồ. Nếu nhanh tay, bạn mất ba giây. Trong ba giây ấy đã xảy ra những gì?

## Việc trộn cấm điều gì {#sec:jum-what-mixing-forbids}

Hãy lấy ba phản ứng bậc 1, với 0,05; 0,5 và 5 mỗi giây. Trong ba giây của bạn, phản ứng thứ nhất đã mất 14 phần trăm lượng ban đầu. Phản ứng thứ hai đã mất 78 phần trăm. Phản ứng thứ ba đã mất 99,99997 phần trăm, và chẳng còn gì để nhìn (@fig:jum-hand-and-stopwatch). *Bạn không đo dở. Bạn đến muộn.*

::: figure fig:jum-hand-and-stopwatch {fig=p4-13-hand-and-stopwatch width=1}
Ba phản ứng và ba giây rót. Phần xám đã qua trước lần nhìn đầu tiên. Với phản ứng thứ ba, không còn gì để thấy. Kết quả tính toán.
:::

Vậy mỗi cách trộn vạch ra một ranh giới: phản ứng nào có chu kì bán huỷ ngắn hơn nhiều so với lúc trộn thì không dành cho bạn. Một chiếc cốc được khuấy cần một giây hoặc hơn. Hai tia chất lỏng mảnh đâm vào nhau cần khoảng một phần nghìn của một giây. Khó mà xuống thấp hơn thế nhiều, vì đoạn cuối của mọi việc trộn là do các phân tử làm, khi chúng lang thang từ sợi chất lỏng này sang sợi bên cạnh.

Không thể làm cho phản ứng chậm lại sao? Với hai chất phản ứng thì được. Hãy lấy cả hai ít đi, và chúng sẽ gặp nhau thưa hơn.

::: example ex:jum-mixing-forbids (Một miligiây cấm điều gì)
Hai chất gặp nhau, mỗi chất 1,0 mmol/L, và việc trộn mất 1,0 ms. Bạn còn đo được những hằng số tốc độ bậc 2 nào?

*Giới hạn.* Chu kì bán huỷ đầu tiên là $1/(k[\mathrm{A}]_0)$ (@der:fas-second-order trong P2). Nó phải dài ít nhất bằng lúc trộn. Vậy
$$ k \le \frac{1}{[\mathrm{A}]_0\,t_\mathrm{mix}} = \frac{1}{\qty{1.0e-3}{mol/L} \times \qty{1.0e-3}{s}} = \qty{1.0e6}{L/(mol.s)}. $$

*Loãng hơn.* Với 10 µmol/L mỗi chất, giới hạn là $1{,}0 \times 10^{8}$. Như thế tốt hơn một trăm lần.

*Còn những phản ứng nhanh nhất?* Hai chất trung hoà phản ứng với nhau ở mỗi lần gặp trong nước có khoảng $7{,}4 \times 10^{9}$ L/(mol s). (Lí do ở Chương 12.) Muốn làm chúng chậm lại đến một miligiây, bạn cần $1/(7{,}4 \times 10^{9} \times 1{,}0 \times 10^{-3})$ = 0,14 µmol/L. Khi ấy trong ống có ít chất đến nỗi ít dụng cụ nào thấy được.
:::

*Hỗn hợp càng loãng thì tín hiệu càng yếu.* Giữa hai bức tường ấy là khoảng trống cho một phương pháp trộn. @fig:jum-walk-along-the-ruler vẽ khoảng này và các khoảng khác.

::: figure fig:jum-walk-along-the-ruler {fig=p4-13-walk-along-the-ruler width=1 interactive=walk-along-the-ruler}
Phương pháp nào với tới thời gian nào. Các thanh đã làm tròn, và dụng cụ tốt ngày nay đi xa hơn các thanh. Trong bản đọc trên máy, bạn đi dọc theo thước, và ở mỗi chỗ hiện ra một phản ứng cùng chu kì bán huỷ của nó.
:::

## Dòng chảy là đồng hồ {#sec:jum-stream-is-the-clock}

Năm 1923, Hamilton Hartridge và Francis Roughton có một ý hay. Hãy ép hai chất lỏng qua hai lỗ nhỏ vào cùng một ống, mạnh đến mức chúng trộn vào nhau ngay lập tức. Hỗn hợp chạy dọc theo ống, và *nó vừa chạy vừa phản ứng*. Cách bộ trộn một xentimét, nó già hơn một chút so với lúc ở bộ trộn. Cách hai xentimét, nó già gấp đôi. Mỗi chỗ trong ống có một tuổi riêng, và giữ tuổi ấy chừng nào dòng còn chảy [@eigen1967].

::: figure fig:jum-jet-meets-jet {fig=p4-13-jet-meets-jet width=1}
Hai dòng gặp nhau trong một bộ trộn rồi chạy tiếp trong một ống, 10 m mỗi giây. Các dấu trên ống là chiều dài, và những con số bên dưới là tuổi. Màu nhạt dần dọc theo ống và đứng yên theo thời gian. Hình vẽ minh hoạ.
:::

Hãy xem điều này làm được gì. Mỗi mẩu chất lỏng thì nhanh. Nhưng *chỗ nhìn* đứng yên, và bạn có thể nhìn vào đó bao lâu tuỳ thích. Một con mắt chậm và một dụng cụ chậm là đủ. Cái phải nhanh là máy bơm.

::: example ex:jum-flow (Từ một xentimét đến một miligiây)
Một dòng chảy với 10 m/s. Cách bộ trộn 1,0 cm, hỗn hợp bao nhiêu tuổi?
$$ t = \frac{d}{v} = \frac{\qty{0.010}{m}}{\qty{10}{m/s}} = \qty{1.0e-3}{s}. $$
Ở 1 cm, 2 cm và 5 cm, bạn thấy phản ứng sau 1, 2 và 5 ms. Nếu ở đó bạn thấy còn 80, 64 và 33 phần trăm lượng ban đầu thì mỗi miligiây ứng với $\ln 0{,}80 = -0{,}223$, và $k$ = 223 mỗi giây. Chu kì bán huỷ là 3,1 ms. Không ai bấm được đồng hồ nhanh như thế.
:::

Cái giá là chất lỏng. Với tốc độ này, một ống rộng bằng ống hút nuốt một trăm mililít mỗi giây, hoặc hơn. Với một protein mà ai đó đã tinh chế suốt một tháng thì đây không phải là phương pháp.

## Hãy cho nó dừng {#sec:jum-stop-it}

::: definition def:jum-stopped-flow (Phương pháp dòng dừng) {lean="none: định nghĩa một phương pháp"}
Trong **phương pháp dòng dừng**, hai chất lỏng được ép cùng lúc qua một bộ trộn vào một cuvet nhỏ, rồi dòng chảy bị chặn đột ngột. Tuổi của hỗn hợp trong cuvet bằng thời gian nó đi từ bộ trộn đến cuvet. Từ lúc ấy, một nguồn sáng và một cảm biến theo dõi nó theo thời gian.
:::

Bây giờ chất lỏng chỉ cần một lần, và chưa đến một mililít là đủ. Trong @fig:jum-stopped-flow-parts bạn thấy các bộ phận: hai xilanh, một bộ trộn, một cuvet có nguồn sáng, và một xilanh thứ ba ở cuối. Dòng chảy làm đầy xilanh thứ ba cho đến khi pit-tông của nó chạm vào vách chặn. Đó là lúc dừng, và nó bắt đầu bản ghi.

::: figure fig:jum-stopped-flow-parts {fig=p4-13-stopped-flow-parts width=1}
Các bộ phận của một máy dòng dừng. Hai xilanh bên trái được ép cùng lúc. Pit-tông bên phải chạm vách chặn, dòng chảy đứng yên, và cảm biến ghi. Hình vẽ minh hoạ.
:::

Ở đây cảm biến lại phải nhanh. Nó gồm một nguồn sáng và một đầu dò, mà hai thứ này đều nhanh. Dòng chảy lo việc trộn, còn đầu dò lo việc bấm giờ. Ai làm ra phương pháp này? Các nguồn chúng tôi đọc không nói giống nhau. Bài giảng của Eigen nêu tên Britton Chance, người đã làm cho công việc với dòng chảy tinh hơn [@eigen1967]. Một bài tổng quan năm 2020 nói rằng Chance làm cho thể tích nhỏ lại, còn Quentin Gibson dựng máy dòng dừng thật sự đầu tiên vào năm 1950 [@delgadillo2020]. Các phương pháp thường có nhiều hơn một ngày sinh.

## Thời gian chết giấu đi cái gì {#sec:jum-dead-time}

::: definition def:jum-dead-time (Thời gian chết) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Thời gian chết]{.idx} $t_\mathrm{d}$ của một phương pháp là tuổi của hỗn hợp ở thời điểm đầu tiên mà bạn nhìn thấy được nó.
:::

Một máy dòng dừng tốt có thời gian chết khoảng một miligiây. Với phản ứng bậc 1, phần còn lại ở lần nhìn đầu tiên là
$$ \frac{[\mathrm{A}]_\mathrm{first}}{[\mathrm{A}]_0} = e^{-kt_\mathrm{d}}. $$ {#eq:jum-left-after-dead}

::: figure fig:jum-dead-time {fig=p4-13-dead-time width=1}
Ba phản ứng trong một dụng cụ có thời gian chết 1 ms. Bên trái: những gì bạn sẽ thấy nếu không có thời gian chết, với phần bị giấu tô xám. Bên phải: vẫn ba phản ứng ấy, vẽ bằng logarit. Độ dốc của phần bạn thấy vẫn là độ dốc đúng. Kết quả tính toán.
:::

Với $t_\mathrm{d}$ = 1 ms và $k$ = 100, 693 và 3000 mỗi giây, còn lại 90, 50 và 5 phần trăm. Vậy phản ứng thứ ba chỉ cho bạn thấy cái đuôi cuối cùng, 5 phần trăm.

Hãy nhìn phía bên phải của @fig:jum-dead-time trước khi đọc tiếp. *Hằng số lấy từ cái đuôi này có sai không?*

Không sai. Logarit của một hàm mũ là một đường thẳng, và mẩu nào của đường thẳng cũng có cùng độ dốc. Vậy thời gian chết giấu đi *độ lớn* của điều đã xảy ra chứ không giấu *hằng số*, miễn là chỉ có một phản ứng chạy và cái đuôi của nó cao hơn nhiễu. Đây là một quy tắc tốt và cũng là một quy tắc nguy hiểm. Nếu có một phản ứng thứ hai nhanh hơn, cả phản ứng ấy có thể nằm gọn trong thời gian chết, và không phép khớp nào nói cho bạn biết. Dấu hiệu duy nhất là một đường thẳng kéo ngược lại mà không về đúng giá trị ban đầu đã biết (@exr:jum-five-marks).

::: figure fig:jum-stop-the-flow {fig=p4-13-stop-the-flow width=1 interactive=stop-the-flow}
Phần còn lại ở lần nhìn đầu tiên, với ba thời gian chết. Trong bản đọc trên máy, bạn chọn hằng số và thời gian chết, rồi xem bản ghi có nhiễu và hằng số mà một phép khớp lấy ra từ đó.
:::

::: check chk:a-length-is-a-time
1. Ở dấu 4 cm trong @fig:jum-check-length-is-time, hỗn hợp bao nhiêu tuổi?
2. Bạn ép mạnh gấp đôi, và dòng chảy nhanh gấp đôi. Điều gì xảy ra với tuổi ở dấu ấy, với màu ở dấu ấy, và với hằng số tốc độ?
3. Một dụng cụ có thời gian chết 2 ms. Phần nào của một phản ứng có 500 mỗi giây đã qua ở lần nhìn đầu tiên?
4. Có người nói "chỉ cần giảm nồng độ của cả hai chất đi một nửa là tôi đo được mọi phản ứng nhanh". Cái gì chặn người này lại?
:::

::: figure fig:jum-check-length-is-time {fig=p4-13-check-length-is-time width=0.8}
Cho câu 1 của phần tự kiểm tra. Dòng chảy với 5,0 m/s.
:::

Một phần nghìn của một giây là một bức tường. Trong bài giảng năm 1967, Manfred Eigen đếm các luỹ thừa của mười giữa bức tường ấy và những phản ứng nhanh nhất trong nước, và ông đếm được bảy hoặc tám. Đó là "cùng một khoảng như giữa một miligiây và một ngày" [@eigen1967]. Các tia chất lỏng thời ông không vượt qua được. Phải có ai đó đặt ra một câu hỏi khác.
