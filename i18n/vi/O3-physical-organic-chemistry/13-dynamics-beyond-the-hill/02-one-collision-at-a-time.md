---
title: Mỗi lần một va chạm
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/02-one-collision-at-a-time.md
source_hash: 01d277c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một cái bình, phân tử nào cũng gặp các phân tử khác suốt, và cuối cùng bạn biết giá trị trung bình của rất nhiều lần gặp. Muốn thấy một quỹ đạo, bạn phải bỏ đám đông đi.

## Một cái buồng trống {#sec:dyn-empty-chamber}

::: figure fig:dyn-crossed-beams {fig=o3-13-crossed-beams width=1}
Sơ đồ của cái máy. Hai chùm hạt mảnh cắt nhau trong một buồng trống. Một điện trường đẩy các ion iodide lên một tấm bản, và một máy ảnh chụp các chớp sáng. Ion rơi vào đâu thì chỉ phụ thuộc vào tốc độ và hướng bay của nó.
:::

Cái máy có hai chùm hạt. Một chùm mang các ion chloride, tất cả có tốc độ gần như nhau. Trong chùm kia là các phân tử iodomethane bay cạnh nhau. Hai chùm cắt nhau, và thỉnh thoảng một ion gặp một phân tử, mỗi lần một cặp. Ion iodide sinh ra ở đó bay đi và không gặp ai nữa. Một cú đẩy ngắn của điện trường đưa nó tới một tấm bản, nó tạo ra một chớp sáng, và máy ảnh chụp lại. Điện trường được dựng sao cho các ion có cùng vận tốc rơi vào cùng một chỗ [@mikosch2010].

Vậy mỗi điểm trên ảnh là một vận tốc: *hướng* tính từ tâm là hướng bay, và *khoảng cách* tính từ tâm là tốc độ. Ta nhìn từ khối tâm chung của hai chất tham gia. Từ đó mà nhìn, cả hai cùng đi vào, từ hai phía ngược nhau, và hai sản phẩm bay ra theo hai hướng ngược nhau.

::: figure fig:dyn-how-to-read-a-ring {fig=o3-13-how-to-read-a-ring width=1}
Cách đọc bản đồ. Mỗi điểm là một ion iodide. P bay thẳng tiếp và nhanh. Q bay ngược lại và chậm. R có tốc độ của P nhưng hướng khác. Vòng tròn nét đứt là tốc độ lớn nhất mà năng lượng cho phép.
:::

## Từ năng lượng ra tốc độ {#sec:dyn-speeds}

Hai con số tính bằng electronvolt thì liên quan gì đến một cái vòng? Bạn cần một bước đi từ năng lượng sang tốc độ. Chỉ tốc độ *tương đối* có tác dụng, vì hai chất bay cạnh nhau thì không gặp nhau.

::: derivation der:dyn-speed-of-a-meeting (Tốc độ trước và sau lần gặp) {lean="none: phép biến đổi đại số từ hai định luật bảo toàn, vật lí nằm trong giả thiết"}
*Trước lần gặp.* Hai chất có khối lượng $m_1$ và $m_2$ tiến lại gần nhau với tốc độ tương đối $v$. Nhìn từ khối tâm chung, năng lượng chuyển động của chúng là
$$ E = \tfrac12\,\mu v^2, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}, $$ {#eq:dyn-reduced}
với khối lượng rút gọn $\mu$. (@exr:dyn-two-into-one để bạn tự tìm ra điều này.) Vậy tốc độ là
$$ v = \sqrt{\frac{2E}{\mu}} . $$ {#eq:dyn-speed}

*Sau lần gặp.* Phản ứng giải phóng năng lượng $Q$. Các sản phẩm có nhiều nhất là $E + Q$ dưới dạng chuyển động, và khi ấy không còn gì ở lại bên trong chúng. Với khối lượng rút gọn $\mu'$ của các sản phẩm, tốc độ tương đối của chúng nhiều nhất là $\sqrt{2(E+Q)/\mu'}$.

*Chia phần.* Nhìn từ khối tâm, hai động lượng bằng nhau và ngược chiều, nên sản phẩm nhẹ là sản phẩm nhanh. Sản phẩm 3 nhận phần $m_4/(m_3 + m_4)$ của tốc độ tương đối. Tốc độ lớn nhất của nó là
$$ v_{3,\max} = \frac{m_4}{m_3 + m_4}\,\sqrt{\frac{2(E+Q)}{\mu'}} . $$ {#eq:dyn-largest}
:::

Đơn vị năng lượng trong các bài báo này là electronvolt, tính cho một hạt. Tính cho một mol thì $\qty{1}{eV} = \qty{96.5}{kJ/mol}$.

::: example ex:dyn-speeds (Chúng gặp nhau nhanh đến đâu?)
*Câu hỏi.* Chloride và iodomethane gặp nhau với 0,39 eV và với 1,90 eV. Các tốc độ tương đối là bao nhiêu?

*Khối lượng.* $\mu = 35{,}45 \times 141{,}94/177{,}39 = \qty{28.37}{g/mol}$, tức là $\qty{0.02837}{kg/mol}$.

*Lần gặp chậm.* $0{,}39 \times 96{,}5 = \qty{37.6}{kJ/mol}$. Vậy $v = \sqrt{2 \times 37600/0{,}02837} = \qty{1630}{m/s}$.

*Lần gặp nhanh.* $1{,}90 \times 96{,}5 = \qty{183}{kJ/mol}$, và $v = \qty{3600}{m/s}$.

*So sánh.* Trong chất khí ở 25 °C, hai chất này gặp nhau trung bình với 470 m/s, và $RT$ bằng 2,5 kJ/mol. Cả hai chùm hạt đều khác xa những gì xảy ra trong một cái bình ấm. Chữ "chậm" chỉ có nghĩa trong mục này.
:::

::: example ex:dyn-time-of-a-meeting (Một lần gặp kéo dài bao lâu?)
*Câu hỏi.* Chloride cần bao lâu để đi quãng đường 5 Å, khoảng bằng kích thước của cả cảnh?

*Làm phép chia.* $5 \times 10^{-10}/1630 = 3{,}1 \times 10^{-13}$ s trong lần gặp chậm và $1{,}4 \times 10^{-13}$ s trong lần gặp nhanh. Đó là 0,31 ps và 0,14 ps.

*So sánh.* Một phân tử iodomethane ở nhiệt độ phòng cần khoảng 3 ps để quay một vòng. Nếu không ai đẩy, nó đứng yên trong suốt lần gặp. Vậy một phân tử đã quay một vòng thì hoặc đã bị đẩy, hoặc hai chất đã ở bên nhau lâu hơn.
:::

## Hai mô hình, hai bức ảnh {#sec:dyn-two-models}

Trước khi nhìn số liệu, hãy nói mỗi mô hình dự đoán điều gì.

**Mô hình A, cú đánh thẳng.** Chloride đến từ phía sau, và iodide bị đẩy ra ở phía trước, một mạch. Khi ấy iodide phải bay tiếp theo hướng của chloride. Năng lượng không có thời gian để lạc vào trong phân tử, nên iodide bay nhanh, ở gần vòng tròn nét đứt. Bức ảnh của mô hình A là *một đốm ở mép*.

**Mô hình B, cặp dính nhau.** Ion hút một phân tử có lưỡng cực. Hai chất bắt được nhau, quay tròn mãi, và về sau sự trao đổi mới xảy ra. Đến lúc ấy không ai còn nhớ chloride đã đến từ đâu. Iodide phải bay *đều ra mọi hướng*. Năng lượng đã có thời gian đi vào các dao động và chuyển động quay, nên iodide chậm. Bức ảnh của mô hình B là *một cái đĩa không nghiêng về phía nào*.

::: figure fig:dyn-slow-meeting-all-directions {fig=o3-13-slow-meeting-all-directions width=1}
Lần gặp ở 0,39 eV. Bên trái: điều hai mô hình dự đoán. Bên phải: hình chúng tôi vẽ phác theo ảnh đo được [@mikosch2010]. Các con số cạnh vòng tròn là tốc độ của iodide.
:::

Ở 0,39 eV, bức ảnh là một cái đĩa (@fig:dyn-slow-meeting-all-directions). Phần sáng của nó dừng ở khoảng 450 m/s, trong khi năng lượng cho phép tới 640. Với tốc độ này, mô hình A bị loại, và mô hình B còn lại.

::: figure fig:dyn-fast-meeting-one-direction {fig=o3-13-fast-meeting-one-direction width=1}
Lần gặp ở 1,90 eV, vẽ theo cùng một cách. Phần lớn iodide đã đi tiếp theo hướng của chloride, với khoảng 1000 m/s.
:::

Ở 1,90 eV, bức ảnh có một đốm ở mép, theo hướng mà chloride đã bay. Tốc độ lớn nhất là 1030 m/s, và phần lớn các ion có gần bằng ngần ấy. Bây giờ mô hình B bị loại đối với phần lớn các lần gặp, và mô hình A còn lại cho những lần ấy.

Vẫn hai chất ấy, vẫn các sản phẩm ấy, vẫn những mũi tên ấy, mà hai mô hình. Năng lượng của lần gặp quyết định bạn cần mô hình nào.

## Cái gì giữ hai chất bên nhau? {#sec:dyn-two-wells}

::: figure fig:dyn-double-well-of-sn2 {fig=o3-13-double-well-of-sn2 width=1}
Giản đồ của một sự trao đổi ở carbon trong pha khí, vẽ phác, không có con số. Ion liên kết với phân tử ở trước đèo và cả ở sau đèo. Đèo nằm thấp hơn điểm xuất phát. Trong nước thì cả hai thung lũng biến mất, và đèo đứng cao.
:::

Khi không có dung môi, ion chloride cảm thấy lưỡng cực của phân tử từ rất xa. Năng lượng giảm xuống khi chưa có gì xảy ra, và cặp này ngồi trong một thung lũng (@fig:dyn-double-well-of-sn2). Sau đèo có một thung lũng thứ hai, ở đó iodide liên kết với chloromethane. (Chloromethane là một chất khí dễ bắt lửa. Hít phải nó thì có hại, và nó bị nghi ngờ gây ung thư [@pubchem2026]. Ở đây ta cũng chỉ có các con số về nó.)

Với phản ứng này, đèo còn nằm thấp hơn cả điểm xuất phát. Vậy lần gặp nào cũng có đủ năng lượng, luôn luôn. Nếu độ cao là tất cả thì gần như mỗi lần gặp đều cho sản phẩm. Thế nhưng cứ khoảng mười cặp bắt được nhau thì chỉ một cặp phản ứng [@mikosch2010]. Đèo thấp, nhưng nó *hẹp*: chloride phải đến từ phía sau, mà phần lớn thì không. Đây là entropy của Tập P4 (@sec:pas-eyring), nhìn thấy trong một lần gặp duy nhất.

Một ion chloride chậm rơi vào thung lũng thứ nhất và trao một phần tốc độ của mình cho các dao động và chuyển động quay của cặp. Khi ấy nó còn quá ít để chạy thẳng qua đèo, và nó ở lại một lúc. Một ion nhanh thì chạy qua cả hai thung lũng mà không dừng.

## Quay một vòng {#sec:dyn-turn}

Còn các ion chậm ở giữa bức ảnh nhanh thì sao? Chúng nằm ở cả hai phía của tâm, phía trước và phía sau. Chúng quá chậm để là một cú đánh thẳng. Chúng có phải là các cặp dính nhau không? Ở 1,90 eV thì một cặp khó mà ở bên nhau được.

Nhìn ảnh thì không ai thấy được điều đó. Vậy nên một máy tính đã cho các viên bi lăn: nó đặt sáu nguyên tử lên bề mặt của chúng, cho chúng tốc độ như trong các chùm hạt, rồi theo dõi chúng. Phần lớn quỹ đạo là những cú đánh thẳng (@fig:dyn-straight-hit). Nhưng trong khoảng một phần mười số quỹ đạo có một con đường mới. Phân tử quay một vòng 360 độ, quanh một trục nằm ngang so với liên kết giữa carbon và iodine. Rồi sự trao đổi mới diễn ra, và iodide rời đi chậm chạp, vì nhiều năng lượng đã đi vào chuyển động quay và dao động của chloromethane [@mikosch2010].

::: figure fig:dyn-straight-hit {fig=o3-13-straight-hit width=1}
Cú đánh thẳng trong năm khung hình, một hình vẽ chứ không phải phim tính ra. Chloride tiến vào cái ô của ba nguyên tử H, cái ô lộn ngược, và iodide đi tiếp theo cùng hướng.
:::

::: figure fig:dyn-roundabout {fig=o3-13-roundabout width=1 interactive=roundabout-by-time}
Chiếc đu quay trong năm khung hình, một hình vẽ chứ không phải phim tính ra. Phân tử quay một vòng 360 độ, rồi sự trao đổi mới diễn ra. Mũi tên cho biết chiều quay.
:::

Các tác giả gọi nó là *chiếc đu quay* (tiếng Anh: roundabout) [@mikosch2008]. Hãy cẩn thận với các từ ở đây. Các ion chậm là *đo được*. Vòng quay là *tính ra*, và nó phù hợp với các ion chậm. Số liệu chưa cho ai thấy một phân tử đang quay.

::: example ex:dyn-roundabout (Năng lượng đã đi đâu?)
*Câu hỏi.* Trong một lần gặp ở 1,90 eV, một ion iodide rời đi với 260 m/s. (Đây là một ví dụ: chúng tôi chọn một phần tư của tốc độ lớn nhất, chứ đó không phải giá trị đo được.) Bao nhiêu năng lượng ở lại trong chloromethane?

*Cái đang có.* $1{,}90 + 0{,}55 = \qty{2.45}{eV}$, vì phản ứng giải phóng 0,55 eV [@stei2016].

*Cái bay đi.* Năng lượng chuyển động tỉ lệ với bình phương của tốc độ. Một phần tư tốc độ là 1/16 năng lượng, tức là 0,15 eV.

*Trả lời.* 2,30 eV ở lại bên trong, tức là 94 phần trăm. Đó là 222 kJ/mol trong chuyển động quay và dao động của một phân tử nhỏ.

*Một cú đánh thẳng* với 1000 m/s có $(1000/1030)^2 = 0{,}94$ năng lượng dưới dạng chuyển động, và chỉ 6 phần trăm ở lại bên trong.
:::

::: figure fig:dyn-energy-left-inside {fig=o3-13-energy-left-inside width=1}
Phần năng lượng ở lại trong chloromethane, vẽ theo tốc độ của iodide tính bằng phần của tốc độ lớn nhất. Cả hai lần gặp có cùng một đường cong.
:::

Thêm một kết quả nữa, vì nó cho thấy riêng một láng giềng làm được bao nhiêu. Người ta bắn một ion hydroxide vào iodomethane khi trên ion không có phân tử nước nào, có một, và có hai. Bạn sẽ đoán rằng ion trần đánh thẳng, còn nước làm nó vụng về. Nhưng chỉ với *một* phân tử nước thì sự trao đổi theo đường thẳng mới là con đường chính [@otto2012]. Với hai phân tử nước, iodide đi ra chậm và theo mọi hướng [@wester2021].

::: figure fig:dyn-check-read-the-ring {fig=o3-13-check-read-the-ring width=1}
Dành cho các câu hỏi. Ba bản đồ của một ion sản phẩm X từ ba phản ứng mô hình. Trong cả ba, chất kia bay từ trái sang phải.
:::

::: check chk:dyn-ring
1. Bản đồ nào trong @fig:dyn-check-read-the-ring thuộc về một cú đánh thẳng từ phía sau, và bản đồ nào thuộc về một cặp ở bên nhau lâu?
2. Trong bản đồ thứ ba, X bay nhanh, và bay ngược về chỗ mà chất kia đã đến. Hãy tả một lần gặp làm được điều này.
3. Một sản phẩm có một nửa tốc độ lớn nhất của nó. Phần nào của năng lượng còn ở bên trong?
4. Trong các câu của @sec:dyn-turn, câu nào là đo được, và câu nào là tính ra?
:::
