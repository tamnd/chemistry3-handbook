---
title: Cân bằng nhanh đứng trước
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/03-the-fast-first-balance.md
source_hash: 411d0b24
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đứng ở cửa một cửa hàng và quan sát. Một trăm người đi vào, chín mươi chín người đi ra tay không, và một người đến quầy tính tiền. Nếu bạn đếm ở quầy, điều gì giới hạn số hàng bán được? Không phải cánh cửa. Và làm cửa rộng hơn có giúp được gì không?

Các phân tử B cũng thường làm như thế. Chúng đến từ A, và phần lớn quay về A trước khi có chuyện gì khác xảy ra. @fig:nev-way-back-wins cho thấy 20 lần mở ra, với đường về nhanh gấp 19 lần đường đi tiếp.

::: figure fig:nev-way-back-wins {fig=p4-06-way-back-wins width=1}
Hai mươi phân tử A mở ra thành B. Mười chín phân tử quay về, và một phân tử đi tiếp đến C. Hình vẽ cho $k_{-1}/k_2$ = 19.
:::

## Hai đầu của một công thức {#sec:nev-two-ends}

Hãy lấy hằng số toàn phần của @eq:nev-whole,
$$ k = \frac{k_1k_2}{k_{-1} + k_2}, $$
và hỏi số hạng nào trong hai số hạng ở mẫu số là lớn.

*Đường đi tiếp nhanh hơn đường về rất nhiều.* Khi ấy $k_{-1}$ không đáng kể, $k_2$ giản ước mất, và $k = k_1$. B nào cũng đi tiếp, và phản ứng nhanh bằng giai đoạn đầu. Đây là cái chuỗi của mục trước.

*Đường về nhanh hơn đường đi tiếp rất nhiều.* Khi ấy $k_2$ ở mẫu số không đáng kể, và $k = k_1k_2/k_{-1}$. Hai hằng số của giai đoạn đầu đứng đó thành một thương, và thương của một giai đoạn với đường về của nó là một hằng số cân bằng, $K = k_1/k_{-1}$. Vậy $k = K k_2$.

::: definition def:nev-pre-equilibrium (Cân bằng nhanh đứng trước) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cân bằng nhanh đứng trước** là một giai đoạn đầu đi tới đi lui nhiều lần hơn hẳn so với số lần chất nấp bên trong đi tiếp. Khi ấy chất nấp bên trong gần như ở trạng thái cân bằng với các chất đầu, và tốc độ là tốc độ của giai đoạn tiếp theo.
:::

::: law law:nev-both-limits (Hằng số toàn phần và hai đầu của nó)
Với $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C}$ và ít B, tốc độ là $k\,[\mathrm{A}]$ với
$$ k = \frac{k_1k_2}{k_{-1} + k_2}, \qquad k \to k_1 \text{ khi } k_{-1} \ll k_2, \qquad k \to K k_2 \text{ khi } k_{-1} \gg k_2. $$ {#eq:nev-both-limits}
Hằng số toàn phần luôn nằm dưới cả hai đầu. Nó kém $K k_2$ theo thừa số $1 + k_2/k_{-1}$, và nó kém $k_1$ theo thừa số $1 + k_{-1}/k_2$.
:::

Bạn đã biết đầu thứ hai từ P2. Ở đó chúng ta nói rằng giai đoạn đầu của $\ce{N2O5}$ chạy tới chạy lui nhiều lần (@der:fas-n2o5-order), và rằng các cặp $\ce{NO}$ tạo thành rồi lại rời nhau (@der:fas-fast-equilibrium). Bây giờ bạn thấy lối tắt này bỏ đi cái gì. Nó coi cân bằng của giai đoạn đầu là chính xác, và nó quên rằng có vài B rời đi.

::: figure fig:nev-one-formula {fig=p4-06-one-formula-two-ends width=1}
Hằng số toàn phần theo đường về, với $k_1$ = 1 và $k_2$ = 10 mỗi giây, trên các trục logarit. Ở bên trái nó là $k_1$, ở bên phải nó là $Kk_2$. Gần chỗ góc, không đầu nào đúng: ở đó nó bằng một nửa của mỗi đầu. Tính ra.
:::

::: example ex:nev-when-fair (Ba cơ chế và hai công thức)
Ba cơ chế có $k_1 = 1$ và $k_2 = 10$ mỗi giây. Đường về là 1000; 0,01 và 10 mỗi giây. *Hằng số toàn phần, lối tắt $Kk_2$ và hằng số chính xác là bao nhiêu?*

Với cơ chế thứ nhất, $k = 1 \times 10/1010 = 0{,}0099$ mỗi giây, và $Kk_2 = 0{,}001 \times 10 = 0{,}010$. Con số chính xác đến từ một chương trình theo dõi cả ba chất và đọc xem A và B cùng phai đi nhanh thế nào, ở cuối lần chạy.

| $k_{-1}$, 1/s | Chính xác, 1/s | Trạng thái dừng, 1/s | Lối tắt, 1/s |
| --- | --- | --- | --- |
| 1000 | 0,00989 | 0,0099 | 0,010 |
| 0,01 | 0,9989 | 0,9990 | 1000 |
| 10 | 0,488 | 0,500 | 1,0 |

Trạng thái dừng tốt ở cả ba, đến 0,1; 0,01 và 2,6 phần trăm. Lối tắt thì tốt ở cơ chế thứ nhất, sai hai lần ở cơ chế thứ ba, và sai một nghìn lần ở cơ chế thứ hai.
:::

Sai một nghìn lần, từ một công thức nằm trong biết bao nhiêu cuốn vở. Tự nó, lối tắt không báo trước điều gì. Nó nói 1000 mỗi giây, mặc dù không B nào có thể tạo thành nhanh hơn $k_1 = 1$ mỗi giây. Đó là một phép thử không tốn gì của bạn: nếu lối tắt cho kết quả lớn hơn $k_1$ thì nó sai.

::: figure fig:nev-balance-or-steady {fig=p4-06-balance-or-steady width=1 interactive=balance-or-steady}
Hãy chuyển đường về từ chậm sang nhanh. Bề rộng của mỗi mũi tên là một dòng. Cái chấm chạy dọc theo đường cong từ đầu này sang đầu kia.
:::

## Tấm bản đồ của những gì được phép {#sec:nev-map}

Hai con số quyết định tất cả. Số thứ nhất là $q = k_1/(k_{-1} + k_2)$, chất nấp bên trong tính theo phần của A. Số thứ hai là $k_{-1}/k_2$, có bao nhiêu phân tử quay về cho mỗi phân tử đi tiếp. Mỗi cơ chế thuộc loại này là một điểm trong @fig:nev-map-of-fairness.

::: figure fig:nev-map-of-fairness {fig=p4-06-map-of-fairness width=1}
Bản đồ những chỗ dùng được. Ở phần dưới, trạng thái dừng cho hằng số đúng đến 5 phần trăm. Trong góc đậm hơn, lối tắt cũng thế. Ở phần trên thì B không ít, và không công thức nào tốt. Ba điểm là ba cơ chế của @ex:nev-when-fair. Tính ra.
:::

Vùng của lối tắt nằm *bên trong* vùng của trạng thái dừng. Vậy trong họ này không có trường hợp nào mà lối tắt cho một B hiếm lại đúng còn trạng thái dừng thì sai. Thế thì vì sao có người dùng lối tắt? Vì nó cần ít hơn. Bạn không phải biết riêng $k_1$ và riêng $k_{-1}$, chỉ cần thương của chúng, và một thương như thế thì đo được trên một hỗn hợp đang đứng yên.

Nếu B không ít, ở phần trên của bản đồ, thì sao? Khi ấy A và B gộp lại là kho dự trữ, và bạn giải các phương trình như ở F1. Nếu việc đi tới đi lui là nhanh thì kho lúc nào cũng ở trạng thái cân bằng, và một công thức ngắn đã sửa đổi lại đúng. Chúng ta không cần nó ở đây, vì khi ấy B không nấp nữa.

## Một ngọn đồi làm từ ba ngọn đồi {#sec:nev-composite}

Lối tắt $k = k_1k_2/k_{-1}$ có một hệ quả đối với nhiệt độ. Mỗi hằng số đi theo định luật Arrhenius với năng lượng hoạt hoá của riêng nó. Logarit biến tích thành tổng, nên các độ dốc cộng lại cùng với dấu của chúng:
$$ E_\mathrm{a} = E_1 - E_{-1} + E_2. $$ {#eq:nev-composite}

::: figure fig:nev-composite-again {fig=p4-06-composite-again width=1}
Một giản đồ có hai con đèo và một thung lũng ở giữa. Lên 80, xuống 20, lên 30: con đèo thứ hai cao hơn A 90, và một cân bằng nhanh đứng trước có độ cao này làm năng lượng hoạt hoá. Theo kJ/mol, tự đặt ra.
:::

Trong @fig:nev-composite-again, bạn đọc được tổng này bằng một ngón tay. Hãy đi lên sườn thứ nhất, xuống thung lũng rồi lên con đèo thứ hai. Bạn dừng ở độ cao của con đèo thứ hai so với A. Không giai đoạn riêng lẻ nào có đoạn leo cao như thế. Vậy một năng lượng hoạt hoá đo được có thể chẳng thuộc về một giai đoạn nào. Và khi giai đoạn đầu đi xuống nhiều hơn đoạn leo của giai đoạn thứ hai thì tổng nhỏ hơn 0. Khi ấy phản ứng chậm đi lúc ấm, như với $\ce{NO}$ và oxygen ở P2.

## Chất khí của năm 1921, không bỏ đi thứ gì {#sec:nev-n2o5}

Bây giờ là cơ chế thật. $\ce{N2O5}$ có hai chất nấp bên trong, $\ce{NO3}$ và $\ce{NO}$, nên có hai bản cân đối.

::: figure fig:nev-n2o5-three-steps {fig=p4-06-n2o5-three-steps width=1}
Ba giai đoạn cùng các hằng số của chúng. Giai đoạn đầu mở ra và đóng lại. Giai đoạn thứ hai hiếm khi xảy ra và tạo ra oxygen. Giai đoạn thứ ba lấy $\ce{NO}$ đi ngay và dùng thêm một $\ce{NO3}$ nữa.
:::

::: derivation der:nev-n2o5-law (Định luật của N2O5 từ các giai đoạn của nó) {lean="none: hai bản cân đối các dòng, và đại số"}
*NO.* Nó được tạo ra ở giai đoạn 2 và rời đi ở giai đoạn 3:
$$ k_2\,[\ce{NO2}][\ce{NO3}] = k_3\,[\ce{NO}][\ce{NO3}]. $$
*$\ce{NO3}$.* Nó được tạo ra khi một $\ce{N2O5}$ mở ra. Nó rời đi theo ba cách, và cách cuối nhanh bằng giai đoạn 2, như dòng trên nói:
$$ k_1[\ce{N2O5}] = k_{-1}[\ce{NO2}][\ce{NO3}] + k_2[\ce{NO2}][\ce{NO3}] + k_3[\ce{NO}][\ce{NO3}] = (k_{-1} + 2k_2)\,[\ce{NO2}][\ce{NO3}]. $$
*Phần mất đi.* $\ce{N2O5}$ đi theo giai đoạn 1 và trở lại theo đường về của giai đoạn ấy. Còn lại là $2k_2[\ce{NO2}][\ce{NO3}]$. Hãy đặt tích của hai nồng độ vào:
$$ -\frac{\mathrm{d}[\ce{N2O5}]}{\mathrm{d}t} = \frac{2k_1k_2}{k_{-1} + 2k_2}\,[\ce{N2O5}]. $$ {#eq:nev-n2o5-law}
Bậc 1, với ba giai đoạn và bốn hằng số, và $k_3$ không nằm trong số những hằng số còn lại.
:::

Đây lại là @eq:nev-whole, với $2k_2$ ở chỗ của $k_2$. Số 2 có mặt vì mỗi $\ce{NO3}$ đi theo cách thứ hai thì phái một $\ce{NO}$ đuổi theo một $\ce{NO3}$ nữa. Và hãy nhìn $\ce{NO2}$. Nó giúp việc đóng lại và giúp giai đoạn 2 theo cùng một thừa số, nên nó giản ước mất. Thêm $\ce{NO2}$ không làm tốc độ thay đổi, định luật nói thế.

::: example ex:nev-n2o5 (Với chất khí này, có được dùng trạng thái dừng không?)
Ở 25 °C, hằng số đo được cho $\ce{N2O5 -> 2NO2 + 1/2 O2}$ là $\qty{3.38e-5}{1/s}$ [@daniels1921]. Việc mở ra có $k_1$ = 0,044 mỗi giây trong nitơ ở 1 bar, tính từ [@atkinson2004, trang 1591]. *Đây là đầu nào của định luật, và $\ce{NO3}$ có đủ ít không?*

*Đầu nào.* Hằng số toàn phần nhỏ hơn $k_1$ theo thừa số $0{,}044/3{,}38 \times 10^{-5} = 1300$. Vậy $1 + k_{-1}/2k_2 = 1300$. Gần như lần mở ra nào cũng đóng lại, và đây là đầu của cân bằng nhanh đứng trước. Lối tắt đúng đến một phần 1300.

*Ít đến đâu.* @ex:nev-no3-stay tìm được một $\ce{NO3}$ cho 17 triệu $\ce{N2O5}$, với 1 mmol/L $\ce{NO2}$. Vậy $q$ là $6 \times 10^{-8}$, và trạng thái dừng tốt đến mức không ai mong hơn được.

*Một lời báo trước.* Với $k_{-1} = \qty{7.5e8}{L/(mol s)}$, giai đoạn 2 phải có $k_2 = k_{-1}/2600 = \qty{2.9e5}{L/(mol s)}$.
:::

::: figure fig:nev-n2o5-inside {fig=p4-06-n2o5-inside width=1}
Ba thời gian của cùng một chất khí ở 25 °C và 1 bar, trên một trục gồm các luỹ thừa của mười: thời gian một $\ce{NO3}$ ở lại khi có 1 mmol/L $\ce{NO2}$ bên cạnh, thời gian trung bình cho đến khi một $\ce{N2O5}$ mở ra, và thời gian trung bình cho đến khi nó mất hẳn. Theo [@daniels1921] và [@atkinson2004].
:::

Dòng cuối của ví dụ đáng được nhìn lại lần nữa. Ở đó không ai đo $k_2$. Tốc độ của cả một phản ứng, từ năm 1921, và hai chiều của một giai đoạn, từ những dụng cụ hiện đại, cùng nhau *báo trước* một hằng số cho một giai đoạn quá hiếm để nhìn thấy được trong cái bình ấy. Cơ chế chịu một rủi ro với con số này. Ai đó có thể đi đo giai đoạn này theo một cách khác, và nếu con số lệch xa thì cơ chế sai.

::: check chk:the-fast-first-balance
1. Một cơ chế có $k_1 = 0{,}02$, $k_{-1} = 50$ và $k_2 = 0{,}5$ mỗi giây. Lối tắt lớn hơn mức đúng bao nhiêu?
2. Lối tắt cho 40 mỗi giây, và $k_1$ là 3 mỗi giây. Bạn nói gì?
3. Trong @eq:nev-composite, cho $E_1 = 60$, $E_{-1} = 75$ và $E_2 = 10$ kJ/mol. Điều gì xảy ra với tốc độ khi trời ấm lên?
4. @fig:nev-check-short-way cho thấy ba cơ chế có mũi tên rộng theo hằng số của chúng. Với cơ chế nào thì bạn được dùng lối tắt?
:::

::: figure fig:nev-check-short-way {fig=p4-06-check-short-way width=1}
Cho câu 4 của phần tự kiểm tra. Các số là hằng số theo 1/s, tự đặt ra.
:::

Ở một đầu, giai đoạn đầu quyết định. Ở đầu kia, giai đoạn thứ hai quyết định, với sự giúp sức của giai đoạn đầu. Ở khoảng giữa thì cả hai. Vậy câu hỏi "giai đoạn nào là giai đoạn chậm?" là một câu hỏi kém. Câu hỏi nào sẽ tốt hơn?
