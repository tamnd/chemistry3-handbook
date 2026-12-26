---
title: Đọc một logarit
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/04-reading-a-logarithm.md
source_hash: d676ea20
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một điện cực, một chất lỏng và một cái đồng hồ. Bạn đo mười dòng điện và mười điện áp. Làm sao lấy được $j_0$ và $\alpha$ ra từ chúng? $j_0$ là dòng điện của một đám đông lúc nghỉ, mà lúc nghỉ thì đồng hồ chỉ 0. Bạn phải tìm một con số ở chỗ mà bạn không thể thấy nó.

## Một đường thẳng và lối về của nó {#sec:btv-way-back}

Năm 1905, nhà hoá học Thuỵ Sĩ Julius Tafel mô tả hydrogen thoát ra như thế nào ở những kim loại như thuỷ ngân và chì. Ông thấy rằng quá thế đi theo logarit của dòng điện [@tafel1905]. Đó là 25 năm trước khi có ai viết được phương trình cho ngọn đồi. Ông có một quy tắc rút ra từ các phép đo, có hai con số mà không có lí do.

Cách dùng nó là một hình vẽ. Đặt $\lg|j|$ lên trục ngang và $|\eta|$ lên trục đứng. Xa lúc nghỉ, các điểm nằm trên một đường thẳng (@eq:btv-tafel).

- *Độ dốc* là $b$. Từ $b$ bạn có $\alpha$.
- Chỗ đường thẳng chạm $\eta = 0$ là $\lg j_0$. Ở chỗ này, đường cong đo được đã bỏ đi từ lâu. Nó cong xuống dòng điện 0, và chỉ còn cây thước đi tiếp.

::: figure fig:btv-tafel-line {fig=p7-07-tafel-line width=1}
Một đường Tafel cho sự khử. Các vòng rỗng là những số đọc tự nghĩ ra, tính với $j_0$ = 1 µA/cm² và $\alpha = 0{,}5$ ở 25 °C. Đường nét đứt đi qua các điểm bên phải, và nó chạm 0 ở $j_0$. Những điểm đầu tiên rời khỏi đường thẳng, vì ở đó chiều về vẫn còn đáng kể.
:::

::: example ex:btv-read-two-numbers (Hai con số từ hai điểm)
Ở 25 °C, một sự khử cần $|\eta| = \qty{237}{mV}$ cho 0,10 mA/cm² và 355 mV cho 1,0 mA/cm². Tìm $\alpha$ và $j_0$.

*Độ dốc.* Dòng điện gấp mười tốn $355 - 237 = \qty{118}{mV}$. Vậy $b = 118$ mV và $\alpha = 59{,}16/118 = 0{,}50$.

*Lối về.* Từ 1,0 mA/cm², ta phải lùi sang trái $355/118 = 3{,}0$ luỹ thừa của mười. Vậy $j_0 = 10^{-3}$ mA/cm², tức là 1 µA/cm².

*Cách thứ hai.* Đặt kết quả vào phương trình đầy đủ ở 237 mV: $j = 10^{-3}\times\mathrm{e}^{0{,}5\times38{,}92\times0{,}237} = 0{,}10$ mA/cm². Chiều về nhỏ hơn mười nghìn lần, nên bỏ nó đi là đúng.
:::

Hai điểm thì lúc nào cũng nằm trên một đường thẳng. Vì thế đừng ai làm việc này với hai điểm. Hãy lấy ít nhất năm điểm, trải trên ít nhất hai luỹ thừa của mười, và nhìn xem chúng có cong không.

## Cái gì làm hỏng đường thẳng? {#sec:btv-what-spoils}

Ở mỗi đầu có một thứ đang chờ (@fig:btv-what-spoils-a-line).

*Ở đầu bên trái* là chiều về. Gần lúc nghỉ hơn khoảng 80 mV, đám đông kia cũng đáng kể, và các điểm rơi khỏi đường thẳng. Bạn thấy điều này trong @fig:btv-tafel-line.

*Ở đầu bên phải* là một điện trở. Đồng hồ không chạm vào chính bề mặt. Giữa bề mặt và sợi dây thứ hai có chất lỏng, và ở đó dòng điện cũng cần điện áp. Phần này tăng tỉ lệ với $j$, và trên một trục luỹ thừa của mười, một phần tỉ lệ bẻ cong đầu bên phải lên. Với 5 ôm cm² chất lỏng, 1 mA/cm² tốn 5 mV và 10 mA/cm² tốn 50 mV. Khi đó, độ dốc trên hệ số mười cuối cùng là 163 mV thay vì 118, và ai không biết điều này sẽ báo cáo $\alpha = 0{,}36$.

Có một cách để thấy điện trở ấy. Đừng kẻ một đường thẳng qua mọi điểm. Hãy lấy độ dốc của từng bước ngắn từ điểm này sang điểm kế. Với một đường Tafel thuần, mọi độ dốc này bằng nhau. Khi có điện trở $R$, chúng tăng theo dòng điện:
$$ \frac{\Delta|\eta|}{\Delta\lg|j|} \approx b + \qty{2.303}{}\,R\,|j|. $$ {#eq:btv-local-slope}
Vẽ chúng theo dòng điện rồi đi ngược về dòng điện 0. Cái bạn gặp ở đó là $b$. Hai bài thực hành của chương này dùng cách ấy.

*Xa hơn nữa về bên phải* thì nguồn cung hết. Các ion không đến kịp nữa, và điện áp chạy vọt đi (Chương 9).

::: figure fig:btv-what-spoils-a-line {fig=p7-07-what-spoils-a-line width=1}
Điện cực của hình trước, thêm một điện trở 5 ôm cm² đứng trước nó. Bên trái, chiều về bẻ cong đường này, bên phải là điện trở. Phần thẳng ở giữa là phần bạn được dùng. Hình tính ra.
:::

Còn một rắc rối thứ ba mà không lần đo đơn lẻ nào cho thấy. *Đường đến $j_0$ có thể rất dài.* Giả sử bạn đo chì ở 1 mA/cm², và $j_0$ nằm cách đó chín luỹ thừa của mười. Nếu độ dốc của bạn sai 5 phần trăm, bạn đến một chỗ sai $0{,}05\times9 = 0{,}45$ luỹ thừa của mười. Đó là hệ số 2,8 cho $j_0$. Và bạn đã tin rằng đường thẳng vẫn là đường thẳng qua chín luỹ thừa của mười, nơi chẳng ai đo gì. Các bảng $j_0$ đầy những niềm tin như thế. Hãy coi một con số như vậy là một luỹ thừa của mười, đừng coi nó là một con số có nhiều chữ số.

## Đường cong của một pin nhiên liệu {#sec:btv-fuel-cell}

Bây giờ đến các chấm ở trang đầu [@fensterle2026]. Trong một pin nhiên liệu có dòng điện chạy, và điện áp còn lại là
$$ U = E - \text{các phần mất}. $$
Hydrogen cho electron ở một phía, và oxygen nhận chúng ở phía kia. Trên platinum, hydrogen rất nhanh. Phía oxygen cần bốn electron cho mỗi phân tử và chạy chậm [@quaino2014]. Vì vậy ta coi như cả phần mất đến từ phía oxygen, cộng thêm một điện trở chung cho màng, các tấm và các chỗ nối:
$$ U = U_1 - b\,\lg\frac{j}{1\ \text{A/cm}^2} - Rj. $$ {#eq:btv-fuel-cell-curve}
$U_1$ là điện áp ở 1 A/cm² nếu không có điện trở.

::: figure fig:btv-slope-of-the-fuel-cell {fig=p7-07-slope-of-the-fuel-cell width=1}
Mười mức tải thấp nhất. Chấm đặc: số đo. Nét đứt: đường thẳng khớp nhất, với 116 mV cho một hệ số mười. Nó lệch các chấm đến 12 mV, và các chấm nằm thành một cái cung quanh nó. Nét liền: @eq:btv-fuel-cell-curve, với 82 mV cho một hệ số mười và một điện trở 0,058 ôm cm². Nó lệch các chấm chưa đến 3 mV. Số liệu của [@fensterle2026].
:::

Bạn có thấy cái bẫy trong @fig:btv-slope-of-the-fuel-cell không? Ở trang đầu, chúng tôi nói đường cong bắt đầu "gần như" là một đường thẳng. Nếu bạn đặt thước kẻ một đường qua mười chấm, bạn được 116 mV. Số này gần 118 mV của một electron với $\alpha = 0{,}5$ đến mức bạn có thể viết một bản báo cáo rất đẹp. Nhưng các chấm cong. Chỉ lấy bốn chấm đầu thì cây thước cho 94 mV. Một độ dốc cứ thêm một điểm lại đổi thì không phải là độ dốc.

Khi có điện trở trong phương trình, ba con số tả được mười chấm, và phần còn lại không còn cái cung lớn nào nữa.

::: example ex:btv-from-a-fuel-cell (82 milivôn nói gì?)
Phép khớp cho $b = \qty{82}{mV}$ ở khoảng 70 °C. Đó là $\alpha$ bằng bao nhiêu?

*Một electron với $\alpha = 1$* sẽ cho $b = RT\ln10/F$. Ở 343 K, đó là $\qty{68.1}{mV}$.

*Tỉ số.* $\alpha = 68{,}1/82 = 0{,}83$.

*Chắc đến đâu?* Lượt tải đi xuống cho 86 mV và lượt đi lên cho 77 mV. Vậy ta nói 82 ± 5 mV, và $\alpha$ nằm giữa 0,78 và 0,88.

*Phép khớp có biết gì về lúc nghỉ không?* Hãy đi ngược theo đường ấy đến 1,2 V, gần chỗ mà một pin với hydrogen và không khí nên đứng khi nghỉ. Bạn đến khoảng 4 µA/cm². Nhưng cái pin thật chỉ cho 0,95 V khi không có dòng điện. Vậy đường này đi qua một vùng mà ở đó cái pin làm một việc khác, và "$j_0$" này là một con số để so các pin với nhau, chứ không phải dòng qua lại lúc nghỉ.
:::

Một $\alpha$ bằng 0,83 cho một phản ứng có bốn electron không thể là vị trí của một đỉnh giữa hai bên. Vậy nó là gì?

## Cùng một độ dốc, hai câu chuyện {#sec:btv-two-stories}

Hydrogen cho thấy điều này rõ nhất. Hai ion hydrogen và hai electron làm thành một phân tử, và việc ấy không xảy ra trong một giai đoạn. Trên một kim loại trong acid, có thể có ba giai đoạn [@quaino2014]. Trong các dòng này, H là một nguyên tử ngồi trên kim loại:
$$ \ce{H+ + e- -> H}, $$ {#eq:btv-volmer}
$$ \ce{H + H+ + e- -> H2}, $$ {#eq:btv-heyrovsky}
$$ \ce{2H -> H2}. $$ {#eq:btv-recombination}
Lối nào đến H₂ cũng bắt đầu bằng giai đoạn thứ nhất, rồi qua giai đoạn thứ hai hoặc thứ ba. Một trong các giai đoạn ấy chậm nhất và bắt những giai đoạn khác phải chờ. Ta thấy độ dốc nào?

*Giai đoạn thứ nhất chậm.* Khi đó ta có một electron và một ngọn đồi: 118 mV với $\alpha = 0{,}5$.

*Giai đoạn thứ hai chậm, và ít chỗ bị chiếm.* Khi đó giai đoạn thứ nhất cân bằng. Cân bằng của nó là một định luật Nernst: cứ mỗi 59 mV thì số H trên kim loại tăng mười lần. Thêm vào đó là ngọn đồi của giai đoạn chậm. Dòng điện đi theo $\mathrm{e}^{-F\eta/RT}\times\mathrm{e}^{-\alpha F\eta/RT}$, tức là với một $\alpha$ biểu kiến bằng 1,5: 39 mV.

*Giai đoạn thứ hai chậm, và gần hết các chỗ bị chiếm.* Số H không thể nhiều hơn số chỗ. Hệ số thứ nhất mất đi, và độ dốc lại là 118 mV.

*Giai đoạn thứ ba chậm, và ít chỗ bị chiếm.* Nó cần hai H và không cần electron. Dòng điện đi theo bình phương của số H: 30 mV.

::: figure fig:btv-two-slopes-two-stories {fig=p7-07-two-slopes-two-stories width=1}
Bốn câu chuyện cho cùng một chất khí, và độ dốc mà mỗi câu chuyện cho ở 25 °C, với $\alpha = 0{,}5$ cho mỗi giai đoạn có electron. Hai câu chuyện khác nhau cùng cho 118 mV.
:::

Vậy một độ dốc có thể *loại trừ* một câu chuyện. Nếu bạn tìm được 118 mV thì hàng cuối của @fig:btv-two-slopes-two-stories bị loại. Nhưng một độ dốc không thể *chọn* ra một câu chuyện. Hai câu chuyện cho cùng 118 mV, và chỉ một loại thí nghiệm khác mới phân biệt được chúng, chẳng hạn một thí nghiệm đếm số H trên kim loại.

Vì thế con số bạn tính từ một độ dốc bằng @eq:btv-tafel được gọi là hệ số chuyển điện tích *biểu kiến*. Với một giai đoạn có một electron, nó là $\alpha$ của ngọn đồi. Với mọi phản ứng khác, nó chỉ là một cách viết khác của độ dốc, và nó có thể lớn hơn một.

::: check chk:reading-a-logarithm
1. Ở 60 °C, một sự oxi hoá có độ dốc Tafel 132 mV. $1-\alpha$ bằng bao nhiêu?
2. Bạn có mười điểm từ 5 đến 300 mV và khớp một đường thẳng qua tất cả theo $\lg|j|$. Phép khớp sai ở đầu nào trước, và nó dời $j_0$ về phía nào?
3. Có người báo cáo $j_0 = 2{,}137\times10^{-13}$ A/cm², từ các điểm giữa 1 và 100 mA/cm². Bạn nghĩ gì về các chữ số ấy?
4. Người ta đo được một độ dốc 30 mV. Những hàng nào của @fig:btv-two-slopes-two-stories bị loại?
:::
