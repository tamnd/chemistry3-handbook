---
title: Những đường bị cong
source: content/P4-chemical-kinetics/05-why-warm-is-fast/05-lines-that-bend.md
source_hash: 6be6ac9f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đường đo được có thể cong lên, cong xuống, quay đầu, hoặc đi xuống khi bạn chờ nó đi lên. Người mới học nói "dữ liệu xấu". Đôi khi điều đó đúng. Nhưng một chỗ cong trở lại trong lần chạy thứ hai là thứ quý nhất mà một đường có thể cho bạn, vì nó nói về các *giai đoạn*.

Một quy tắc cho mọi hình ở đây: trên trục $1/T$, ấm ở bên *trái*.

## Hai con đường cùng một lúc {#sec:war-two-ways}

Một chất có thể phân huỷ theo hai con đường. Con đường thứ nhất có rào năng lượng thấp và ít cơ hội, con đường thứ hai có rào cao và nhiều cơ hội. Cả hai cùng chạy một lúc, nên các hằng số của chúng cộng lại: $k = k_1 + k_2$. Bạn đo được độ dốc nào?

::: law law:war-two-ways (Độ dốc của hai con đường cùng một lúc) {lean="none: đạo hàm của logarit của một tổng"}
Với $k = k_1 + k_2$, và các độ dốc $E_1$ và $E_2$,
$$ E_\mathrm{a} = w_1E_1 + w_2E_2, \qquad w_1 = \frac{k_1}{k_1 + k_2}, \quad w_2 = \frac{k_2}{k_1 + k_2}. $$ {#eq:war-two-ways}

Mỗi con đường được tính theo phần của phản ứng đi qua nó.
:::

::: derivation der:war-two-ways (Vì sao các phần là các trọng số) {lean="none: đạo hàm của logarit của một tổng"}
Theo @eq:war-measured-slope, $\mathrm{d}k_1/\mathrm{d}T = k_1E_1/(RT^2)$, và con đường thứ hai cũng thế. Cộng chúng lại rồi chia cho $k = k_1 + k_2$. Thừa số $1/(RT^2)$ chung cho cả hai, và cái còn lại là $(k_1E_1 + k_2E_2)/(k_1 + k_2)$.
:::

Đây lại là định luật của hai trung bình, lần này cho các con đường chứ không phải cho các phân tử. Khi ấm lên, con đường dốc giành được ngày càng nhiều lượt đi qua. Vì vậy độ dốc tăng, và đường cong *lên* ở đầu ấm.

::: example ex:war-two-ways (Năm mươi và một trăm)
Hai con đường có 50 và 100 kJ/mol, và ở 350 K chúng nhanh như nhau. Bạn đo được độ dốc nào giữa 300 và 400 K?

Ở 350 K, mỗi phần là một nửa, và độ dốc là 75. Ở một $T$ khác, tỉ số là $k_2/k_1 = \exp\left[\frac{50\,000}{R}\left(\frac{1}{350\ \mathrm{K}} - \frac{1}{T}\right)\right]$.

| $T$, K | phần của con đường thứ nhất | độ dốc, kJ/mol |
| --- | --- | --- |
| 300 | 0,946 | 52,7 |
| 325 | 0,789 | 60,5 |
| 350 | 0,500 | 75,0 |
| 375 | 0,241 | 87,9 |
| 400 | 0,105 | 94,8 |

Một nhà hoá học cẩn thận đo từ 340 đến 360 K, tìm được một đoạn thẳng đẹp với 75 kJ/mol, và đem in. Không giai đoạn nào trong bình có 75.
:::

::: figure fig:war-two-ways {fig=p4-05-two-ways-at-once width=0.85}
Hai con đường cùng một lúc. Hai đường mảnh là hai con đường, và đường đậm là thứ bạn đo được, tổng của chúng. Nó cong lên về phía đầu ấm.
:::

## Hai giai đoạn nối tiếp nhau {#sec:war-two-steps}

Bây giờ hãy đặt cái nọ sau cái kia. Một chất phải qua một giai đoạn trước rồi mới đến giai đoạn thứ hai, như một hạt đường phải tan trước rồi mới phản ứng. Mỗi giai đoạn mất thời gian của nó, và các *thời gian* cộng lại. Thời gian của một giai đoạn đi theo $1/k$, nên trong trường hợp đơn giản nhất $1/k = 1/k_1 + 1/k_2$. (Chương 6 cho thấy khi nào được phép viết như thế.)

Ở đây giai đoạn *chậm* quyết định. Khi lạnh, đó là giai đoạn có rào năng lượng cao. Khi ấm lên, giai đoạn này trở nên nhanh sớm hơn giai đoạn kia, và khi ấy giai đoạn kia lại là giai đoạn chậm. Vì vậy độ dốc *giảm* trên đường đi đến đầu ấm. Với 80 và 16 kJ/mol, bằng nhau ở 330 K, nó là 78 ở 290 K, 48 ở 330 K và 21 ở 370 K.

::: figure fig:war-two-steps {fig=p4-05-two-steps-in-a-row width=0.85}
Hai giai đoạn nối tiếp nhau. Bây giờ đường đo được nằm dưới cả hai đường mảnh, và nó thoải dần về phía đầu ấm.
:::

Độ dốc thấp ở đầu ấm có một nguyên nhân mà bạn hay gặp. Nhiều khi giai đoạn thứ hai không phải là phản ứng mà là *di chuyển*: một chất phải tìm đường đi qua một chất lỏng, một lỗ nhỏ hay một lớp. Di chuyển như thế có độ dốc nhỏ. Arrhenius cho khoảng 2 phần trăm mỗi độ với độ đặc sánh của chất lỏng, và theo @eq:war-measured-slope thì đó là $8{,}314 \times 298^2 \times 0{,}02 = 15$ kJ/mol. Vậy khi độ dốc tụt từ 80 xuống khoảng 16 ở vùng ấm, bạn đừng viết "cơ chế đã thay đổi". Trước hết hãy hỏi xem bạn có khuấy quá chậm không. Trong một bài thực hành ở nhà với viên sủi, bạn sẽ gặp câu hỏi này ngay.

::: figure fig:war-bend-reader {fig=p4-05-bend-reader width=1 interactive=bend-reader}
Chọn hai rào năng lượng, và chọn xem hai thứ làm việc song song hay nối tiếp nhau. Đường cong là thứ bạn sẽ đo được. Song song thì nó cong lên về phía đầu ấm, và nối tiếp thì nó cong xuống.
:::

Một đường cong lên thì nói "song song", và một đường cong xuống thì nói "nối tiếp". Đó có phải là một định luật không? Với các tổng của hằng số thì phải: @exr:war-sum-bends-up cho thấy một tổng các con đường không bao giờ cong xuống được. Chiều ngược lại chỉ là một gợi ý, vì có nhiều cách hơn để uốn một đường cong xuống. Đây là một cách.

## Một chất xúc tác chết dần {#sec:war-dying}

Nấm men cho nhiều khí trong khối bột ấm hơn trong khối bột lạnh. Trong khối bột nóng, nó không cho khí nào. Ở giữa có một nhiệt độ tốt nhất. Không rào năng lượng nào làm được điều này. Chuyện gì xảy ra?

Enzyme là một phân tử cuộn gập, và nó chỉ làm việc khi còn ở dạng cuộn gập. Khi ấm lên, một phần của nó duỗi ra. Nếu hai dạng ở trạng thái cân bằng, với hằng số $K$ của sự duỗi ra, thì phần còn làm việc là $1/(1+K)$, và
$$ k = \frac{k_\mathrm{cat}}{1 + K}. $$ {#eq:war-dying}
Sự duỗi ra thu nhiều nhiệt, trong hình của chúng tôi là 300 kJ/mol, nên $K$ tăng rất dốc. Khi lạnh, nó gần bằng 0 và bạn thấy độ dốc của giai đoạn phản ứng. Cao hơn điểm giữa của sự duỗi ra vài độ thì nó lớn, và bạn thấy độ dốc của giai đoạn ấy *trừ đi* nhiệt của sự duỗi ra.

::: figure fig:war-enzyme {fig=p4-05-enzyme-that-dies width=1}
Một enzyme tự đặt ra, có giai đoạn phản ứng 50 kJ/mol và sự duỗi ra 300 kJ/mol với điểm giữa ở 45 °C. Bên trái, như người nấu ăn thấy: một nhiệt độ tốt nhất ở gần 40 °C. Bên phải, như nhà hoá học vẽ: một đường quay đầu.
:::

Hãy cẩn thận với hình này ở một điểm. Nó nói rằng enzyme trở lại khi nguội đi. Có những enzyme như thế. Nhiều enzyme thì không: quả trứng đã luộc vẫn là quả trứng luộc. Khi ấy kết quả còn phụ thuộc vào việc nó ấm trong *bao lâu*, và không có "nhiệt độ tốt nhất" nào mà không có một thời gian bên cạnh. Vì vậy khi so sánh, hãy giữ thời gian như nhau.

## Những thứ đang sống {#sec:war-living}

Còn sữa thì sao? Sữa chua vì vi khuẩn sinh sôi trong đó, và một tế bào có hàng nghìn giai đoạn, mỗi giai đoạn có độ dốc riêng. Năm 1982, David Ratkowsky và những người khác lấy dữ liệu của nhiều loài vi khuẩn và thấy rằng định luật Arrhenius không mô tả tốt sự sinh sôi của chúng. Các điểm $\ln(\text{tốc độ})$ theo $1/T$ tạo thành một đường cong. Có một quy tắc khác khớp trên một khoảng rộng: *căn bậc hai* của tốc độ là một đường thẳng theo chính nhiệt độ,
$$ \sqrt{r} = b\,(T - T_0), $$ {#eq:war-root-growth}
trong đó $T_0$ là một con số cho mỗi loài vi khuẩn [@ratkowsky1982]. (Chúng tôi đã đọc phần tóm tắt của bài báo.)

Lấy $T_0 = -5$ °C, một con số chúng tôi tự đặt ra. Khi đó từ 5 đến 25 °C, sự sinh sôi nhanh lên $(30/10)^2 = 9$ lần. Theo @eq:war-measured-slope, định luật này có độ dốc $2RT^2/(T - T_0)$. Đó là 129 kJ/mol ở 5 °C và 49 ở 25 °C. Và đây là điều bất ngờ. Câu hỏi "rào năng lượng của sữa là bao nhiêu?" không có câu trả lời. Đằng sau nó không có một giai đoạn duy nhất, và cũng không có một độ dốc duy nhất. Tủ lạnh làm việc tốt nhất vì đường của sự sống dốc nhất ở vùng lạnh.

## Các hằng số nhân với nhau {#sec:war-multiply}

Độ dốc cũng có thể là một *tổng*. Giả sử một giai đoạn với hằng số $k_2$ cần một chất đang ở trạng thái cân bằng nhanh với chất đầu, với hằng số $K$. Khi đó hằng số đo được là một tích.

::: law law:war-composite (Các hằng số nhân, các độ dốc cộng) {lean="none: logarit của một tích, lấy đạo hàm"}
Nếu $k = K\,k_2$ thì
$$ E_\mathrm{a} = \Delta H^\circ + E_2, $$ {#eq:war-composite}
trong đó $\Delta H^\circ$ là nhiệt của cân bằng và $E_2$ là độ dốc của giai đoạn. Với một luỹ thừa, $k = K^{n}k_2$, nó là $n\,\Delta H^\circ + E_2$. Một hằng số ở mẫu số được tính với dấu trừ.
:::

Lí do thì ngắn gọn. Logarit của một tích là một tổng, và $RT^2\,\mathrm{d}\ln K/\mathrm{d}T = \Delta H^\circ$ theo phương trình van 't Hoff.

::: figure fig:war-composite {fig=p4-05-composite-slope width=1}
Cách đọc một hằng số ghép. Các hằng số nhân với nhau dọc theo hàng trên, và bên dưới mỗi hằng số là phần của nó trong độ dốc.
:::

::: example ex:war-hydrogen-bromide (Một độ dốc không có giai đoạn)
Năm 1907 Max Bodenstein và Samuel Lind đo xem hydrogen và bromine tạo ra $\ce{HBr}$ như thế nào [@bodenstein1907, Bảng 14]. Hằng số của họ tăng từ $3{,}24 \times 10^{-4}$ ở khoảng 225 °C lên 0,0856 ở 301,3 °C. Độ dốc là bao nhiêu, và giai đoạn nào có nó?

Bốn hằng số (cùng với 0,00260 ở 251,4 và 0,0159 ở 277,5 °C) cho một đường thẳng với $175 \pm 2$ kJ/mol. (Với nhiệt độ thấp nhất, bài báo in 224,7 °C trong bảng này và 225,7 °C trong các bảng khác. Chúng tôi dùng 225,7. Con số kia cho 172.)

*Giai đoạn nào?* Không giai đoạn nào cả. Định luật tốc độ của phản ứng này có *căn bậc hai* của bromine ở trong, và chính các tác giả nói rằng hằng số của họ chứa nhiều thừa số, trong đó có cân bằng giữa bromine và các nguyên tử của nó. Theo @eq:war-composite, độ dốc khi ấy là $\tfrac12\Delta H^\circ(\ce{Br2 -> 2Br})$ cộng với độ dốc của giai đoạn mà một nguyên tử gặp hydrogen. Chương 10 sẽ tháo rời phản ứng này.
:::

## Dưới 0 {#sec:war-below-zero}

Bây giờ hãy cho cân bằng toả nhiệt. Khi ấy $\Delta H^\circ$ âm. Nếu độ lớn của nó lớn hơn $E_2$ thì tổng nhỏ hơn 0, và phản ứng *chậm đi* khi bạn làm nó ấm lên.

::: example ex:war-below-zero (Ấm hơn thì chậm hơn)
Với $\ce{2NO + O2 -> 2NO2}$, một nhóm chuyên gia khuyên dùng $k = 3{,}3 \times 10^{-39}\,\mathrm{e}^{530\ \mathrm{K}/T}\ \mathrm{cm^6\,s^{-1}}$ giữa 270 và 600 K [@atkinson2004, trang 1573]. Độ dốc là bao nhiêu, và mười độ làm được gì?

Hãy so sánh với $\mathrm{e}^{-E_\mathrm{a}/(RT)}$. Ở đây $-E_\mathrm{a}/R = 530$ K, nên $E_\mathrm{a} = -4{,}4$ kJ/mol, với độ không đảm bảo đo 3,3. Từ 25 đến 35 °C, hằng số giảm còn 0,94 giá trị của nó. Từ 270 đến 600 K, nó giảm còn một phần ba. Một trong các nghiên cứu trên trang ấy thấy nó tăng trở lại khi trên 600 K, nên đường này cũng cong.
:::

::: figure fig:war-below-zero {fig=p4-05-below-zero width=0.85}
Hằng số được khuyên dùng cho $\ce{2NO + O2}$. Về phía đầu ấm, nó đi xuống.
:::

Khó mà tin vào một con đường trong đó ba phân tử gặp nhau tại một điểm. Có một cách đọc khớp được, gồm hai giai đoạn: hai phân tử tạo thành một cặp lỏng lẻo trong một cân bằng nhanh và toả nhiệt, rồi cặp ấy gặp phân tử thứ ba. Khi ấm thì có ít cặp hơn. Trang của các chuyên gia nêu những cách đọc như thế và không quyết định chọn cách nào. Chúng ta được phép nói rằng độ dốc *phù hợp với* một cặp. Chương 7 nhìn kĩ hơn vào chuyện ba phân tử gặp nhau.

## Nằm ngang ở vùng lạnh {#sec:war-flat}

Còn một kiểu cong nữa, ở đầu kia của thang. Trong những chất khí lạnh hơn nhiều so với điểm băng tan, có những đường thôi không đi xuống nữa mà nằm ngang, hoặc quay đầu. Khí methanol, $\ce{CH3OH}$, phản ứng với $\ce{OH}$ qua một rào năng lượng. Vậy mà hằng số của nó ở 63 K lớn gần gấp một trăm lần so với ở khoảng 200 K [@shannon2013]. Các tác giả giải thích như sau: hai thứ ấy tạo thành một cặp lỏng lẻo sống lâu trong giá lạnh, và có đủ thời gian để một nguyên tử hydrogen đi *xuyên qua* rào chứ không vượt lên trên nó. Đó là chuyện của cơ học lượng tử, và P14 nói về nó. (Chúng tôi đã đọc phần tóm tắt của bài báo.)

::: figure fig:war-tunnel {fig=p4-05-tunnel-hint width=0.85}
Một đường cong vẽ ra cho một phản ứng có con đường thứ hai xuyên qua rào năng lượng. Ở vùng lạnh, nó rời đường Arrhenius và nằm ngang. Một trường hợp tự đặt ra.
:::

## Đọc một chỗ cong {#sec:war-read-a-bend}

| Thứ bạn thấy, khi đi từ lạnh đến ấm | Một nguyên nhân khớp được | Hãy hỏi thêm |
| ---------------------------- | ---------------------------- | ---------------------------- |
| ngày càng dốc | hai con đường cùng một lúc | sản phẩm của mỗi con đường |
| ngày càng thoải, nhưng vẫn đi lên | hai giai đoạn nối tiếp nhau, hoặc di chuyển chậm | cùng lần chạy ấy, khuấy nhanh hơn |
| đi lên, rồi đi xuống | một chất xúc tác chết dần | một lần chạy sau khi đã làm nguội lại |
| đi xuống suốt | một cân bằng toả nhiệt, đứng trước giai đoạn chậm | bậc theo từng chất tham gia |
| nằm ngang ở vùng lạnh, rồi dốc | một con đường xuyên qua rào năng lượng | cùng phép đo ấy với hydrogen nặng, D thay cho H |

Cột giữa ghi "một nguyên nhân khớp được". Một chỗ cong cho bạn biết rằng có hơn một thứ quyết định. Nó không cho biết đó là thứ nào. Cột cuối là nơi phép thử tiếp theo ra đời.

::: check chk:lines-that-bend
1. Hai con đường có 40 và 120 kJ/mol. Độ dốc đo được là 60. Phần nào đi qua con đường thứ nhất?
2. Một hằng số là $k = K k_2$ với $\Delta H^\circ = -30$ và $E_2 = 20$ kJ/mol. Thêm mười độ thì có gì xảy ra?
3. Một đường thoải dần ở vùng ấm. Một người bạn khuấy nhanh gấp đôi, và các điểm ấm đi lên, còn các điểm lạnh đứng yên. Bạn đã đo cái gì ở vùng ấm?
4. Hãy ghép bốn đường trong @fig:war-check-bends với bốn dòng của bảng.
:::

::: figure fig:war-check-bends {fig=p4-05-check-bends width=1}
Cho câu hỏi kiểm tra số 4. Trong mỗi đồ thị, ấm ở bên trái.
:::

Trên giấy như thế là đủ. Trang tiếp theo cần một cái cốc, một nhiệt kế và một viên sủi.
