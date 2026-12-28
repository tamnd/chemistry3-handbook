---
title: Tất cả không khí ở một nửa phòng
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/04-all-the-air-in-one-half.md
source_hash: 43bde7cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đang ngồi trong phòng. Tất cả không khí có thể dồn sang nửa bên kia không? F1 đã đếm chuyện này cho bạn (@sec:cha-half-empty). Mỗi phân tử ở nửa phòng của bạn với xác suất ½, nên cả $N$ phân tử đi hết với xác suất $(\tfrac12)^N$. Ta hỏi một điều mà bạn cảm nhận được: phải đợi bao lâu?

::: example ex:thr-hundred-atoms (Đợi một nửa hộp trống)
Cho 100 nguyên tử bay trong một chiếc hộp, và mỗi giây bạn nhìn chúng mười tỉ lần. Cứ $2^{100} = 1{,}27\times10^{30}$ lần nhìn thì có một lần cả 100 nguyên tử ở nửa trái. Vậy bạn đợi
$$ \frac{\qty{1.27e30}{}}{10^{10}\ \mathrm{1/s}} = \qty{1.27e20}{s}, $$
tức là khoảng 4 nghìn tỉ năm. Nếu nửa nào trống cũng được thì chỉ phải đợi một nửa chừng ấy.

*Nhìn lại.* Số lần nhìn như vậy có hợp lí không? Ở 25 °C, một nguyên tử argon có tốc độ trung bình khoảng 400 m/s. Nó cần một phần tư của một phần nghìn giây để đi 10 cm. Vậy trong một chiếc hộp thật, hình ảnh thay đổi chậm hơn nhiều, và thời gian phải đợi còn dài hơn.
:::

::: figure fig:thr-waiting-time {fig=p6-01-waiting-time width=1}
Thời gian trung bình cho đến khi mọi nguyên tử ở nửa trái, nếu mỗi giây nhìn mười tỉ lần. Cứ thêm một nguyên tử thì thời gian gấp đôi.
:::

Hãy đi theo đường trong @fig:thr-waiting-time. Với 30 nguyên tử, bạn đợi một phần mười giây. Với 40 thì đợi hai phút, với 50 thì một ngày và một phần ba, và với 60 thì gần bốn năm. Đâu đó trên đường này, giữa lần đợi mà bạn ngồi chờ được và lần đợi không ai thấy được phần cuối, từ "không bao giờ" ra đời. Không định luật nào cấm một nửa hộp trống. Chỉ là có quá ít cách để thành như thế.

## Chỗ gấp đôi, chỗ gấp ba {#sec:thr-more-room}

Bây giờ ta hỏi ngược lại. Một chất khí ở trong một phần của bình, và bạn bỏ vách đi. Nó có thêm bao nhiêu cách?

Hãy cắt không gian thành những ô nhỏ bằng nhau, nhỏ đến mức số ô nhiều hơn số nguyên tử rất nhiều. Một nguyên tử có thể ở bất kì ô nào. Nếu thể tích tăng từ $V_1$ lên $V_2$ thì số ô tăng $V_2/V_1$ lần. Đó là thừa số cho *một* nguyên tử. Với $N$ nguyên tử không biết gì về nhau, các thừa số nhân với nhau. @fig:thr-expansion-by-count viết ra mọi cách với một, hai và ba nguyên tử.

::: figure fig:thr-expansion-by-count {fig=p6-01-expansion-by-count width=1}
Một, hai và ba nguyên tử có chỗ rộng gấp đôi. Trước kia mỗi nguyên tử có một chỗ thì bây giờ có hai, nên số cách tăng 2, 4 và 8 lần.
:::

::: law law:thr-expansion (Rộng chỗ hơn thì nhiều cách hơn) {lean="none: suy ra từ việc đếm các ô và giả thiết rằng các nguyên tử không cảm thấy nhau"}
Một khí lí tưởng có $n$ mol đi từ thể tích $V_1$ đến $V_2$, và lúc cuối nhiệt độ vẫn như cũ. Khi đó
$$ \frac{W_2}{W_1} = \left(\frac{V_2}{V_1}\right)^{N}, \qquad \Delta S = nR\ln\frac{V_2}{V_1}. $$ {#eq:thr-expansion}
:::

Phương trình thứ hai suy ra từ phương trình thứ nhất. Lấy $k$ nhân với logarit, và dùng $Nk = nR$. Kích thước của ô đã biến mất, vì nó rút gọn khi chia. Còn nhiệt độ của chất khí thì giữ nguyên, nên năng lượng vẫn thế, và chuyển động của các nguyên tử vẫn có bấy nhiêu cách. Chỉ các vị trí là đáng kể.

::: example ex:thr-double-the-room (Một mol có thêm chỗ)
Với một mol và chỗ rộng gấp đôi
$$ R\ln2 = \qty{5.76}{J/(K mol)}, $$
như ở P2 (@ex:why-two-flasks). Nếu chỗ rộng gấp ba thì là $R\ln3 = \qty{9.13}{J/(K mol)}$. Và nếu rộng gấp rưỡi thì là $R\ln1{,}5 = \qty{3.37}{J/(K mol)}$.
:::

Ở P3, bạn đã tìm ra đúng công thức này mà không cần đến một nguyên tử nào. Bạn để chất khí từ từ đẩy một pit-tông, cộng nhiệt lại, rồi chia cho nhiệt độ (@eq:one-gas-entropy). @fig:thr-same-as-in-p3 đặt hai con đường cạnh nhau. Chúng không có bước nào chung. Đường này dùng nhiệt kế, đường kia dùng các ô và một đồng xu. Vậy mà cả hai cùng đến một con số, và đó là lí do đầu tiên để tin vào tập sách này.

::: figure fig:thr-same-as-in-p3 {fig=p6-01-same-as-in-p3 width=1}
Một mol khí lí tưởng có chỗ rộng gấp đôi. Trái: entropy tính từ nhiệt và nhiệt độ, như ở P3. Phải: entropy tính từ số cách.
:::

## Một tấm vách trượt {#sec:thr-wall-that-slides}

Đến giờ ta toàn bỏ vách đi. Bây giờ hãy để lại một tấm, và cho nó di chuyển.

Một ống dài kín hai đầu. Một tấm vách trượt không ma sát chia ống làm hai phần. Bên trái có 30 nguyên tử, bên phải có 10, tất cả ở cùng một nhiệt độ. Vách sẽ đứng ở đâu?

Theo P3, bạn dự đoán rằng nó đứng ở chỗ hai áp suất bằng nhau. Nhưng ở đây ta không muốn dùng áp suất. Ta chỉ muốn đếm. Cho ống dài $L$ và vách đứng ở $x$. Các nguyên tử bên trái có khoảng rộng tỉ lệ với $x$, các nguyên tử bên phải có khoảng rộng tỉ lệ với $L-x$. Vậy
$$ W(x) \propto x^{30}\,(L-x)^{10}. $$ {#eq:thr-wall}

Nếu vách ở tận bên trái thì 30 nguyên tử hầu như không có chỗ, và thừa số thứ nhất bé tí. Nếu nó ở tận bên phải thì thừa số thứ hai bé tí. Tích lớn nhất nằm giữa hai chỗ ấy.

::: derivation der:thr-equal-pressure (Áp suất bằng nhau là một phép đếm) {lean="none: giá trị lớn nhất của một tích, tìm bằng một đạo hàm"}
1. Cho $N_1$ nguyên tử ở bên trái và $N_2$ ở bên phải. Logarit của số cách là
$$ \ln W = N_1\ln x + N_2\ln(L-x) + \text{hằng số}. $$
2. Tại giá trị lớn nhất, độ dốc bằng không:
$$ \frac{N_1}{x} - \frac{N_2}{L-x} = 0. $$
3. Vậy $N_1/x = N_2/(L-x)$. Hai bên có cùng số nguyên tử trong mỗi xentimét ống, và trong mỗi xentimét khối.
4. Với khí lí tưởng ở cùng một nhiệt độ, "cùng áp suất" nghĩa là như thế.
:::

::: figure fig:thr-wall-that-slides {fig=p6-01-wall-that-slides width=1 interactive=wall-that-slides}
Một ống có 30 nguyên tử bên trái tấm vách trượt và 10 nguyên tử bên phải. Đường cong: số cách với mỗi vị trí của vách, so với vị trí tốt nhất. Ở hình động, bạn chọn số nguyên tử.
:::

Với 30 và 10 nguyên tử, vách đứng ở ba phần tư ống, như @fig:thr-wall-that-slides cho thấy. Nhưng nó không đứng yên. Với 40 nguyên tử, ngọn đồi rộng, và vách trôi qua lại chừng bảy phần trăm chiều dài ống về mỗi phía. Hãy cho 400 hay 4000 nguyên tử vào hình động, và ngọn đồi hẹp lại. Pit-tông của một chiếc bơm khí thật có $10^{22}$ nguyên tử ở mỗi bên. Nó đứng yên.

Không nguyên tử nào biết áp suất ở bên kia, và không có gì "muốn" bằng nhau. Vách bị đẩy ngẫu nhiên từ cả hai phía, và nó dừng ở chỗ có nhiều cách nhất.

Hai chất khí ở hai bên một tấm vách cần có cùng độ dốc của $\ln W$ theo thể tích. Vậy độ dốc này phải có liên quan đến áp suất. P3 cho biết liên quan thế nào. Ở nhiệt độ không đổi, áp suất bằng độ dốc của $A = U - TS$ theo thể tích, đổi dấu (@eq:gib-slopes). Năng lượng $U$ của khí lí tưởng không thay đổi theo thể tích. Còn lại là $T$ nhân với độ dốc của $S$:
$$ p = T\left(\frac{\partial S}{\partial V}\right)_T = kT\,\frac{\partial\ln W}{\partial V} = \frac{NkT}{V}. $$ {#eq:thr-gas-law}

Hãy đọc lại phần cuối của dòng này: đó là $pV = NkT$, phương trình khí lí tưởng. Ta chỉ đưa vào một điều, là chỗ của mỗi nguyên tử tỉ lệ với $V$. Ta chưa hề nói một nguyên tử đập vào thành mạnh bao nhiêu. Bạn đã biết định luật này từ hồi đi học, và ở đây nó là một câu nói về việc đếm chỗ.

::: check chk:thr-three-parts
Một chất khí ở phần đầu trong ba phần bằng nhau của một bình, như trong @fig:thr-check-three-parts. Có người bỏ cả hai vách đi. Số cách của hai nguyên tử tăng bao nhiêu lần? Entropy của một mol tăng bao nhiêu? Và nếu chỉ bỏ vách thứ nhất thì sao?
:::

::: figure fig:thr-check-three-parts {fig=p6-01-check-three-parts width=1}
Một bình có ba phần bằng nhau. Chất khí ở phần đầu.
:::
