---
title: Đèo trông giống láng giềng của nó
source: content/O1-organic-chemistry-i/07-the-energy-hill/05-the-pass-looks-like-its-neighbour.md
source_hash: 06ff9f3d
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai có ảnh chụp một ngọn đèo. Ta không cho nó vào chai được, và nó qua đi trong 0,16 ps. Vậy mà chiều cao của nó quyết định mọi thứ nhà hoá học phải đợi. Có cách nào đoán được nó trông thế nào không?

Năm 1955, George Hammond hỏi câu này, và câu trả lời của ông đơn giản đến mức nghe như ăn gian [@hammond1955]. Hãy nhìn thung lũng gần nhất.

## Gần về chiều cao, gần về hình dạng {#sec:hil-near-in-height}

Hãy nghĩ đến người đi bộ một lần nữa. Khi đèo chỉ cao hơn thung lũng bên cạnh một chút, đường giữa hai chỗ ấy ngắn. Không có chỗ cho nhiều thứ thay đổi. Vậy phân tử ở trên đèo phải trông gần giống phân tử ở trong thung lũng này.

::: model mod:hil-hammond (Quy tắc Hammond)
Trong một giai đoạn, đèo giống thung lũng nào gần nó hơn về năng lượng. Đây là **định đề Hammond**. Trong một giai đoạn đi xuống xa, đèo nằm sớm và trông giống điểm đầu. Trong một giai đoạn đi lên xa, đèo nằm muộn và trông giống điểm cuối.
:::

@fig:hil-early-and-late có cùng một giai đoạn hai lần, với hai bạn phản ứng.

::: figure fig:hil-early-and-late {fig=o1-07-early-and-late width=1 interactive=hammond-slider}
Một đèo ở giữa và một đèo muộn. Một nguyên tử chlorine hay một nguyên tử bromine lấy một nguyên tử hydrogen của methane. Các điểm cuối nằm cao hơn điểm đầu 7 và 73 kJ/mol (tính từ năng lượng liên kết). Các ngọn đồi được vẽ theo mô hình ở dưới với $E_0 = \qty{30}{kJ/mol}$, một con số do chúng tôi chọn.
:::

Nguyên tử chlorine tạo ra liên kết H−Cl mạnh, 432 kJ/mol, gần bằng liên kết C−H của methane với 439. Giai đoạn này gần như bằng phẳng. Nguyên tử bromine tạo ra một liên kết yếu hơn, 366, và phải leo 73 kJ/mol. Đèo của nó nằm gần điểm cuối: ở đó liên kết C−H gần như đã đứt, và nguyên tử carbon gần như là một gốc tự do. Trong hình động, bạn tự hạ và nâng điểm cuối, rồi xem ở đỉnh thì liên kết đã mở đến đâu.

Điều này dùng để làm gì? Trong Chương 12, hai nguyên tử ấy chọn giữa các nguyên tử hydrogen ở những chỗ khác nhau. Nếu đèo gần như là một gốc tự do, thì điều gì làm cho gốc tốt hơn cũng làm cho đèo thấp hơn. Nếu đèo còn xa gốc tự do, thì chọn chỗ nào cũng không khác nhau mấy. Vậy trước khi thấy sản phẩm nào, bạn đã nói được trong hai nguyên tử, ai là kẻ kén chọn: bromine.

## Phép tính với hai đường cong {#sec:hil-two-curves}

"Giống" là một từ mềm. Ta có gắn được con số vào nó không? Mô hình đơn giản nhất của một giai đoạn có hai đường cong. Một đường là năng lượng của điểm đầu khi liên kết của nó bị kéo dài, đường kia là năng lượng của điểm cuối khi liên kết của nó bị kéo dài. Chỗ chúng cắt nhau là đèo.

::: derivation der:hil-early-or-late (Đèo nằm ở đâu)
Cho tiến trình $x$ đi từ 0 ở điểm đầu đến 1 ở điểm cuối. Ta vẽ cả hai đường thành hai parabol giống nhau và viết độ dốc đứng của chúng là $4E_0$, vì một lí do sẽ thấy ngay. Điểm cuối nằm cao hơn điểm đầu $\Delta$:
$$ \text{điểm đầu: } 4E_0x^2, \qquad \text{điểm cuối: } 4E_0(1-x)^2 + \Delta. $$
Chúng cắt nhau ở chỗ hai biểu thức bằng nhau. Các số hạng có $x^2$ mất đi, và $0 = 4E_0(1-2x) + \Delta$ cho
$$ x^\ddagger = \frac12 + \frac{\Delta}{8E_0}. $$ {#eq:hil-place-of-the-pass}
Chiều cao ở chỗ này là
$$ E = 4E_0\left(x^\ddagger\right)^2 = E_0\left(1 + \frac{\Delta}{4E_0}\right)^2. $$ {#eq:hil-height-of-the-pass}
Khi $\Delta = 0$, đèo nằm ở giữa và có chiều cao $E_0$. Vì thế ta đã chọn chữ này.
:::

::: lean der:hil-early-or-late
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:hil-place-of-the-pass và @eq:hil-height-of-the-pass, và kiểm tra rằng hai đường cong chỉ cắt nhau ở một chỗ. Nó cũng kiểm tra rằng đèo nằm muộn đúng khi lối đi lên dốc, và nằm trước điểm cuối đúng khi $\Delta$ nhỏ hơn $4E_0$. Hai parabol giống nhau là mô hình. Không chứng minh nào nói được một phân tử thật theo mô hình ấy đến đâu.
:::

Rudolph Marcus dùng phép tính này cho những electron nhảy từ chỗ này sang chỗ khác, và về sau cho những proton và nguyên tử đổi bạn [@marcus1968]. Đó là mô hình của hai parabol, còn phân tử thật thì không làm bằng parabol. Nhưng nó nói ba điều đúng rộng hơn thế.

*Thứ nhất*, nó chứa quy tắc Hammond: đi xuống, $\Delta < 0$, thì $x^\ddagger$ nhỏ hơn 1/2, một đèo sớm. Đi lên thì đèo muộn. *Thứ hai*, nó chỉ đúng khi $x^\ddagger$ nằm giữa 0 và 1, tức là $\Delta$ từ $-4E_0$ đến $+4E_0$. *Thứ ba*, hãy hỏi ngọn đồi thay đổi bao nhiêu khi điểm cuối dời đi một đơn vị. Độ dốc của @eq:hil-height-of-the-pass là
$$ \frac{\mathrm{d}E}{\mathrm{d}\Delta} = \frac12\left(1 + \frac{\Delta}{4E_0}\right) = x^\ddagger. $$

Hãy xem điều này nói gì. *Chỗ của đèo cũng chính là phần của thung lũng mà ngọn đồi cảm thấy.* Một đèo ở $x^\ddagger = 0{,}9$ nhận được chín phần mười mỗi điều lợi của điểm cuối. Một đèo ở 0,1 nhận được một phần mười.

::: example ex:hil-move-the-end (Dời điểm cuối 20 kJ/mol)
Một họ phản ứng có $E_0 = \qty{80}{kJ/mol}$. Một phản ứng trong họ thì bằng phẳng, $\Delta = 0$. Ở một phản ứng khác, điểm cuối thấp hơn 20 kJ/mol. Nó nhanh hơn bao nhiêu lần?

Quy tắc về độ dốc nói: một nửa của 20, vậy ngọn đồi thấp đi khoảng 10 kJ/mol. @eq:hil-height-of-the-pass cho $80(1 - 20/320)^2 = \qty{70.3}{kJ/mol}$, được lợi 9,7. Ở 25 °C, đó là thừa số $e^{9{,}7/2{,}479} = 50$. Rốt cuộc điểm cuối ở xa vẫn có ảnh hưởng đến tốc độ. Nó có ảnh hưởng *vì hai đèo được dựng giống nhau*, không phải vì điểm cuối kéo.
:::

## Từ cation đến tốc độ {#sec:hil-from-cations-to-rates}

Bây giờ đến các bromide ở đầu mục trước. Giai đoạn thứ nhất, trong đó bromide ra đi, thì đi lên xa. Vậy đèo của nó muộn, nó nằm gần cation, và nó trông giống cation. Điều gì làm cation rẻ hơn thì cũng phải làm đèo thấp hơn. @fig:hil-guess-from-the-intermediate có ý nghĩ này trong ba bước.

::: figure fig:hil-guess-from-the-intermediate {fig=o1-07-guess-from-the-intermediate width=1}
Từ thứ tự của các cation đến thứ tự của các tốc độ, qua ba ý nghĩ. Mỗi mũi tên là một ý nghĩ có thể sai.
:::

::: example ex:hil-test-the-guess (Thử phỏng đoán bằng tốc độ thật)
Trong nước có 80 phần trăm ethanol ở 55 °C, 2-bromo-2-methylpropane phản ứng với $k = \qty{1.01e-2}{1/s}$, và 2-bromopropane với $k = \qty{2.37e-6}{1/s}$ [@bateman1940]. Phỏng đoán nói rằng chất bậc ba nhanh hơn. Đúng vậy, nhanh hơn 4260 lần.

Tính ra chiều cao thì là bao nhiêu? Ở 55 °C, $RT = \qty{2.728}{kJ/mol}$, và
$$ \Delta = \qty{2.728}{kJ/mol} \times \ln 4260 = \qty{23}{kJ/mol}. $$
Hai cation chênh nhau 74 kJ/mol ở thể khí (@ex:hil-cation-cost). Chưa đến một phần ba chỗ chênh ấy đến được các ngọn đồi.
:::

Thứ tự thì đúng, độ lớn thì không. Có ba lí do dễ thấy. Trên đèo, điện tích chưa có đủ. Dung môi giúp cation nhỏ hơn nhiều hơn. Và 2-bromopropane có một lối thứ hai, nhờ một phân tử nước giúp từ phía sau, nên một phần tốc độ của nó hoàn toàn không đến từ cation (Chương 8). Phỏng đoán từ thung lũng cho bạn một *thứ tự bên trong một họ*. Nó không cho bạn một tốc độ.

## Chỗ phỏng đoán yếu {#sec:hil-where-weak}

Một quy tắc không bao giờ sai thì hoặc là định luật, hoặc là chưa ai xem kĩ. @fig:hil-where-the-guess-is-weak có hai trường hợp mà thứ tự của các thung lũng và thứ tự của các ngọn đồi khác nhau.

::: figure fig:hil-where-the-guess-is-weak {fig=o1-07-where-the-guess-is-weak width=1}
Hai họ mà các thung lũng không báo trước được các ngọn đồi. Các số 1 đến 3 ở bên phải đi từ acid yếu nhất đến acid mạnh nhất. Dữ liệu: [@dostrovsky1946] và [@kresge1974].
:::

*Chỗ chật chỉ có trên đèo.* Bromoethane và 1-bromo-2,2-dimethylpropane đều có một nguyên tử carbon bậc một, và với ethoxide thì cả hai đều cho một ether. Hai tốc độ chênh nhau 236 000 lần (@ex:hil-neopentyl-gap). Ba nhóm methyl của chất thứ hai chỉ cản đường trong lúc bạn phản ứng chen vào. Không thung lũng nào chật theo kiểu ấy, nên không thung lũng nào báo trước cho bạn.

*Acid mạnh hơn mà chậm hơn.* Nitromethane, nitroethane và 2-nitropropane cho hydroxide một proton. Theo thứ tự này chúng là những acid mạnh dần, nên điểm cuối nằm thấp dần. Theo quy tắc thì chất sau phải nhanh hơn chất trước. Thực tế thì ngược lại, và chuyện này lạ đến mức nó có tên riêng, sự bất thường của nitroalkane [@kresge1974]. Một cách giải thích là điện tích đến nhóm nitro muộn hơn lúc liên kết với proton đứt. Đèo phải trả giá cho điện tích mới mà chưa được giúp. Khi đó nó hoàn toàn không phải là sự pha trộn của hai thung lũng.

Hai trường hợp này có gì chung? Trên đèo có một thứ mà *không* thung lũng nào có. Quy tắc Hammond không thể biết đến nó. Vậy hãy dùng quy tắc như thế này:

1. Chỉ so sánh bên trong một họ: cùng loại giai đoạn, cùng bạn phản ứng, cùng dung môi.
2. Hãy hỏi trên đèo có gì mà không thung lũng nào có: một chỗ chật, một vòng phải khép lại, một điện tích chưa được chia ra.
3. Khi tốc độ đo được và phỏng đoán không khớp nhau, tốc độ đúng.

Hãy thử một lần nữa với @fig:hil-check-early-or-late.

::: figure fig:hil-check-early-or-late {fig=o1-07-check-early-or-late width=1}
Ba giai đoạn trong đó một liên kết đứt. Ở giai đoạn nào thì trên đèo liên kết gần như còn nguyên, và ở giai đoạn nào thì gần như đã mất?
:::

::: check chk:the-pass-looks-like-its-neighbour
1. Hãy xếp ba giản đồ của @fig:hil-check-early-or-late theo mức độ liên kết đã mở ra ở trên đèo.
2. Một giai đoạn đi lên 60 kJ/mol, và $E_0$ là 60 kJ/mol. Đèo nằm ở đâu, và cao bao nhiêu?
3. Một người bạn nói: "Sản phẩm tốt hơn 10 kJ/mol, vậy phản ứng nhanh hơn $e^{10/RT}$ lần." Trong một họ có đèo ở giữa, phỏng đoán nào tốt hơn?
4. Câu nào trong ba câu ở cuối mục đã có thể báo trước cho bạn về bromide có ba nhóm methyl?
:::

Ta đến với một hình vẽ và ra về với năm câu hỏi cho nó. Trước khi dùng chúng, hãy xem năm câu nghe thì đúng mà lại không đúng.
