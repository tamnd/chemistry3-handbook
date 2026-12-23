---
title: Cái kèn trumpet
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/04-the-trumpet.md
source_hash: 311c602e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương bạn đã phỏng đoán. Phòng thí nghiệm nào lệch nhau nhiều hơn tính theo phần trăm: những phòng tìm 0,07 mg cadmium trong một kilôgam sô cô la, hay những phòng tìm 130 mg iodine trong một kilôgam viên thuốc? Phần lớn mọi người nói cadmium, vì nó ít như thế. Đó là một lí do tốt. Những người đã xem hàng nghìn thí nghiệm liên phòng cũng nói vậy, và họ có cả một công thức.

William Horwitz làm việc ở Cục Quản lí Thực phẩm và Dược phẩm Hoa Kỳ. Trong những năm 1970, ông và các đồng nghiệp đặt cạnh nhau những thí nghiệm mà họ biết, trước hết với thuốc rồi với thực phẩm, với vết của các chất độc và với nhiều thứ khác [@horwitz2006, pages 1095 and 1096]. Với mỗi thí nghiệm họ ghi hai con số: có bao nhiêu chất, và các phòng lệch nhau bao nhiêu phần trăm. Phương pháp nào thì cũng gần như vậy, chất nào thì cũng gần như vậy. Lượng chất thì có ảnh hưởng.

::: model mod:man-horwitz (Quy tắc Horwitz)
Nhiều phòng thí nghiệm đo cùng một thứ bằng cùng một phương pháp đã viết sẵn. Từng kết quả của họ phân tán quanh trung bình vào khoảng
$$ \frac{s_\mathrm{R}}{\text{trung bình}} = 2^{\,1 - \qty{0.5}{}\log_{10} C}\ \text{phần trăm}, $$ {#eq:man-horwitz}
với $C$ là phần khối lượng viết thành một số không có đơn vị: 1 cho một chất tinh khiết, $10^{-6}$ cho 1 mg trong 1 kg.

*Nó là gì.* Một đường cong đi qua kết quả của nhiều thí nghiệm. Không có định luật tự nhiên nào đứng sau nó, và chưa ai suy ra được số mũ. Một thí nghiệm có độ phân tán bằng một nửa hay gấp đôi như thế vẫn được coi là bình thường [@horwitz2006, pages 1096 and 1097].

*Nó sai ở đâu.* Khi chính phương pháp quyết định đo cái gì, chẳng hạn "phần mất đi trong lò ở 105 °C". Và ở gần lượng nhỏ nhất mà máy còn thấy được.
:::

::: example ex:man-horwitz (Bốn lượng chất)
Theo quy tắc này, các phòng tốt lệch nhau bao nhiêu?

*Chất tinh khiết*, $C = 1$. Lôgarit là 0, và quy tắc cho $2^1 = 2$ phần trăm.

*Một phần trăm*, $C = 10^{-2}$. Lôgarit là $-2$, và $2^{1+1} = 4$ phần trăm.

*Một miligam trong một kilôgam*, $C = 10^{-6}$. Ta được $2^{1+3} = 16$ phần trăm.

*Một micrôgam trong một kilôgam*, $C = 10^{-9}$. Ta được $2^{1 + 4{,}5} = 45$ phần trăm.

Có hợp lí không? Lượng chất giảm một tỉ lần, còn độ phân tán tăng 23 lần. Mỗi lần lượng chất giảm 100 lần, số mũ tăng thêm 1, và độ phân tán tăng gấp đôi. Bạn chỉ cần nhớ câu này, cùng với 2 phần trăm ở chỗ bắt đầu.
:::

@fig:man-trumpet cho thấy quy tắc cho mọi lượng chất cùng một lúc.

::: figure fig:man-trumpet {fig=f3-11-trumpet width=1 interactive=trumpet}
Quy tắc Horwitz, ở trên và ở dưới giá trị thật. Ở đầu bên trái là một chất tinh khiết, và mỗi bước sang phải thì lượng chất ít đi mười lần. Đường cong cách đường giữa một $s_\mathrm{R}$. Hai chấm là hai thí nghiệm của chương này, mỗi thí nghiệm đã bỏ phòng nằm xa. Tính từ [@horwitz2006, page 1096], [@phillips2016, Table 2] và [@barber2020, Table 2-2].
:::

Người ta hay vẽ quy tắc như thế này, và bạn thấy vì sao các nhà hoá học gọi nó là *cái kèn trumpet*. Hãy đưa lượng chất đi từ đầu này sang đầu kia. Ở giữa cái kèn là các vitamin trong viên thuốc và các chất phụ gia trong đồ uống. Xa tít bên phải là những chất độc mà luật cấm vượt quá vài micrôgam trong một kilôgam. Ở đó, một báo cáo ghi 10 có thể đến từ một mẫu có 7 hay có 15, mà không ai làm nhầm.

## Một đường thẳng trên đúng loại giấy {#sec:man-trumpet-line}

Một đại lượng cứ thêm 100 lần thì gấp đôi, đó là một luỹ thừa. Chúng ta viết lại @eq:man-horwitz với $10^{\log_{10} C} = C$ và $\log_{10}2 = 0{,}301$:
$$ 2^{\,1-\qty{0.5}{}\log_{10} C} = 2\times 2^{-\qty{0.5}{}\log_{10}C} = 2\,C^{-\qty{0.5}{}\times \qty{0.301}{}} = 2\,C^{-\qty{0.15}{}}. $$
Trên giấy có thang lôgarit ở cả hai trục, một luỹ thừa là một đường thẳng, và số mũ là độ dốc. @fig:man-trumpet-on-logs có đường thẳng ấy và các điểm của bốn thí nghiệm.

::: figure fig:man-trumpet-on-logs {fig=f3-11-trumpet-on-logs width=0.95}
Cùng quy tắc ấy trên các trục chia theo luỹ thừa của mười. Vùng xám đi từ một nửa đến gấp đôi quy tắc. Các chấm là những thí nghiệm trong hai báo cáo, không kể các phòng nằm xa hẳn. Tính từ [@horwitz2006], [@phillips2016] và [@barber2020].
:::

Số mũ $-0{,}15$ nhỏ, nhưng không bằng 0. Hãy so nó với hai phỏng đoán đơn giản. Nếu một phòng thí nghiệm mắc sai số phần trăm như nhau ở mọi lượng chất, đường này sẽ nằm ngang. Nếu cả độ phân tán đến từ việc đếm quá ít nguyên tử, thì khi lượng chất nhỏ đi 100 lần, độ phân tán tính theo phần trăm sẽ gấp 10 lần (@sec:sca-squares-add). Sự thật nằm giữa hai điều đó, và gần đường nằm ngang hơn nhiều. Chưa ai biết một lí do dễ hiểu cho độ dốc này.

@fig:man-examples-on-the-trumpet có bốn lượng chất từ công việc hằng ngày.

::: figure fig:man-examples-on-the-trumpet {fig=f3-11-examples-on-the-trumpet width=1}
Bốn lượng chất, và điều mà quy tắc chờ đợi. Thanh dài một $s_\mathrm{R}$ về mỗi phía của giá trị thật, và cả bốn giá trị thật được vẽ ở cùng một chỗ. Các lượng chất là những số tròn, chọn cho hình này.
:::

Bốn hàng này dạy bạn cách đọc báo cáo. Một báo cáo ghi 2,05 phần trăm muối trong bơ và một báo cáo ghi 1,95 nói cùng một điều. Hai báo cáo ghi 7 và 13 µg/kg của một chất độc từ nấm mốc cũng vậy, dù số sau gần gấp đôi số trước.

## Vì sao ít hơn thì khó hơn {#sec:man-why-less}

Hãy tìm một cây kim trong một cọng rơm, trong một trăm cọng và trong mười nghìn cọng (@fig:man-why-less-is-harder). Với đống lớn bạn cần nhiều bước hơn. Bạn nhặt, bạn sàng, rồi bạn làm lại một lượt. Bước nào cũng có thể làm mất cây kim, và bước nào cũng có thể mang vào một thứ trông giống nó.

::: figure fig:man-why-less-is-harder {fig=f3-11-why-less-is-harder width=1}
Một cọng rơm sẫm trong 1 cọng, trong 100 cọng và trong 10 000 cọng. Ô vuông thứ ba chỉ là một góc của đống rơm.
:::

Với một vết chất cũng vậy. Muốn thấy 1 µg trong một kilôgam, nhà hoá học trước hết phải bỏ đi gần hết cả kilôgam ấy. Dọc đường, một phần của vết chất mất đi. Một ít cũng lọt vào, từ acid, từ cái bình hay từ mẫu trước, và phải trừ đi mẫu trắng của @sec:tru-blank. Với một gam chất thì chẳng ai để ý những lượng như thế. Mất bao nhiêu và lọt vào bao nhiêu thì mỗi phòng một khác. Vậy càng ít chất thì sai số của phòng càng chiếm phần lớn.

::: pitfall pit:man-decimals-of-a-trace (Các chữ số của một vết chất)
Một báo cáo ghi "8,37 µg/kg". Quy tắc nói rằng một phòng tốt khác có thể tìm được 6 hay 11. Hai chữ số cuối là chữ số của máy (@sec:tru-three-sizes). Với câu hỏi "có trên 10 không?" thì chúng không có giá trị gì.
:::

## Phỏng đoán, và câu trả lời {#sec:man-the-guess}

Bây giờ đến sô cô la. @fig:man-twenty-laboratories cho thấy kết quả của 20 phòng. Phòng cuối cùng, D019, báo cáo 0,00; 0,06 và 0,06 mg/kg, và bài thực hành với số liệu ở cuối chương sẽ lo chuyện của nó.

::: figure fig:man-twenty-laboratories {fig=f3-11-twenty-laboratories-cadmium width=1}
Cadmium trong một loại sô cô la làm bánh, 20 phòng thí nghiệm, mỗi phòng nhiều nhất ba kết quả. Dải màu là giá trị chứng nhận của NIST với khoảng cho 95 phần trăm, 0,0734 ± 0,0077 mg/kg. Dữ liệu: [@barber2020, Table 2-2].
:::

::: example ex:man-cadmium (Thí nghiệm nào hợp nhau hơn?)
Chúng ta so các số phần trăm với nhau, và so mỗi số với quy tắc.

*Cadmium*, 0,07 mg/kg, nên $C = 7\times10^{-8}$. Quy tắc cho $2\times(7\times10^{-8})^{-0{,}15} = 24$ phần trăm. Từ bảng của thí nghiệm ta được $s_\mathrm{r} = 0{,}0032$, $s_\mathrm{L} = 0{,}0047$ và $s_\mathrm{R} = 0{,}0056$ mg/kg, đều làm tròn ở bước cuối. Trung bình của các phòng là 0,0704. Vậy được 8,0 phần trăm.

*Iodine*, 130 mg/kg, nên $C = 1{,}3\times10^{-4}$. Quy tắc cho 7,7 phần trăm. Thí nghiệm khi không có L137 có $s_\mathrm{R} = 14{,}6$ mg/kg quanh trung bình 130, tức là 11 phần trăm. Có L137 thì là 21 phần trăm.

Vậy những phòng đi tìm một lượng ít hơn gần hai nghìn lần lại hợp nhau hơn. Phỏng đoán của phần lớn người đọc không đúng, và quy tắc cũng không đúng theo. Với cadmium, nó hứa một độ phân tán lớn gấp hơn ba lần.
:::

Ở đây đã có chuyện gì? Quy tắc là trung bình của đủ loại công việc. Một chất có thể dễ hơn, hoặc khó hơn, so với lượng của nó. Trong thí nghiệm sô cô la, phần lớn các phòng đi cùng một đường: acid nóng trong lò vi sóng kín, rồi một máy đếm các nguyên tử cadmium theo khối lượng của chúng [@barber2020, page 32]. Iodine thì có thể bay đi dưới dạng khí hoặc bám lại trên thuỷ tinh, như bạn đã thấy trong @sec:man-what-a-house-brings. Và trong thí nghiệm với các viên thuốc, mỗi phòng dùng phương pháp của riêng mình. Quy tắc được lập cho những thí nghiệm mà ai cũng theo cùng một phương pháp.

Vậy hãy dùng quy tắc đúng với những gì nó có thể cho: một phỏng đoán đầu tiên, khi bạn chưa biết gì khác. Nếu một thí nghiệm kém hơn quy tắc nhiều, phải có người hỏi về phương pháp. Còn nếu bạn có $s_\mathrm{R}$ của chính phương pháp ấy, hãy quên quy tắc đi và dùng số này.

::: check chk:the-trumpet
1. Quy tắc cho bao nhiêu với muối trong bánh mì, 1 g trong 100 g? Và với 0,01 mg trong 1 kg?
2. Một phương pháp mới đo chì trong nước, 0,01 mg/L, có độ phân tán giữa các phòng là 3 phần trăm. Người nghĩ ra nó rất tự hào. Bạn hỏi gì?
3. Lượng chất giảm 10 lần. Độ phân tán tăng bao nhiêu lần?
4. Một thí nghiệm về độ ẩm của bột mì cho độ phân tán gấp 5 lần quy tắc. Điều này có chứng tỏ các phòng ấy kém không?
:::
