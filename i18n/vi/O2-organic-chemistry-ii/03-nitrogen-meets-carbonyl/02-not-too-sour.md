---
title: Đừng chua quá
source: content/O2-organic-chemistry-ii/03-nitrogen-meets-carbonyl/02-not-too-sour.md
source_hash: b6a645d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Acid giúp nhóm OH rời đi. Vậy cho thêm acid thì imine đến nhanh hơn. Nghe có lí, và cho đến một điểm thì đúng là như thế. Rồi mọi chuyện quay ngược lại.

Hãy nghĩ xem acid còn làm gì khác. Amine là một base. Trong acid mạnh, phân tử amine nào cũng nhận một proton vào cặp riêng của mình, và thế là mất cặp electron đáng ra phải tấn công. Ion ammonium không phải là tác nhân nucleophile. Vậy động tác thứ nhất cần một amine *không có* proton, còn động tác thứ hai cần một nhóm OH *có* proton. Mà một cốc chỉ có thể có một pH.

::: figure fig:imi-two-needs {fig=o2-03-two-needs width=1}
Mỗi giai đoạn trong hai giai đoạn có thể đi nhanh đến đâu, theo pH, với một amine có tính base yếu mà acid của nó có số 6. Thang đo đi theo luỹ thừa của mười. Ở mỗi pH, đường nằm dưới là giai đoạn chậm, và nó được vẽ đậm.
:::

Hãy theo đường đậm trong @fig:imi-two-needs từ trái sang phải. Ở pH 1 có đủ acid cho nhóm OH, nhưng cứ 100 000 phân tử amine mới có một phân tử tự do. Sự tấn công chậm, và mọi thứ khác phải chờ. Ở pH 9 gần như toàn bộ amine là tự do. Sự tấn công nhanh, nhưng hầu như không còn acid cho nhóm OH. Giữa hai đầu ấy, đường đậm có một cái đỉnh.

Các phép đo khớp với bức tranh này. Một bài tổng quan về nhiều phản ứng của họ này cho biết: từ khoảng pH 3 đến pH 7, sự mất nước là giai đoạn chậm, và acid làm nó nhanh lên. Dưới khoảng pH 3 thì sự tấn công chậm, vì amine mang một proton. Thường thì pH gần 4,5 là tốt cho phản ứng [@kolmel2017].

## Bao nhiêu amine là tự do? {#sec:imi-free}

Đây là một câu hỏi của Tập P2. Với một acid và base của nó, @eq:pro-share cho phần của mỗi dạng ở bất kì pH nào. Trong trường hợp của chúng ta, với $K_\mathrm{a}$ của acid mà amine biến thành và $h$ là nồng độ của $\ce{H+}$, phần tự do là

$$ f = \frac{K_\mathrm{a}}{K_\mathrm{a} + h}. $$ {#eq:imi-free}

::: example ex:imi-free-amine
**Trong acid, một base mạnh có ít để cho.** *Acid của propan-1-amine có số 10,69 ở 25 °C [@iupac2026]. Ở pH 3, 5, 6 và 9, bao nhiêu phần của amine là tự do?*

*Lời giải.* Hãy chia @eq:imi-free cho $K_\mathrm{a}$. Khi đó $f = 1/(1 + 10^{10{,}69 - \mathrm{pH}})$.

- pH 3: $1/(1 + 10^{7{,}69}) = 2{,}0 \times 10^{-8}$, một phân tử trong 49 triệu.
- pH 5: $1/(1 + 10^{5{,}69}) = 2{,}0 \times 10^{-6}$.
- pH 6: $1/(1 + 10^{4{,}69}) = 2{,}0 \times 10^{-5}$.
- pH 9: $1/(1 + 10^{1{,}69}) = 0{,}020$, tức là 2,0%.

*Kiểm tra.* Chừng nào pH còn ở xa bên dưới con số ấy, mỗi bậc pH đáng giá một thừa số mười. Từ pH 5 đến 6 đúng là mười. Từ pH 6 đến 9 là ba bậc, và một nghìn lần $2{,}0 \times 10^{-5}$ là 0,020. Đường cong chỉ uốn ở gần 10,69, nơi một nửa amine là tự do.
:::

Hãy so với amine có tính base yếu trong phần dự đoán. Với số 6, ở pH 3 cứ một nghìn phân tử có một phân tử tự do. Như thế là nhiều gấp khoảng 50 000 lần so với propan-1-amine. Base yếu hơn thường là tác nhân nucleophile kém hơn, nhưng trong acid nó có nhiều phân tử tự do hơn hẳn.

## Đỉnh ở đâu? {#sec:imi-top}

Hai giai đoạn nối tiếp nhau, và một con số mà cả hai đều cần, $h$. Ta cần một mô hình nhỏ. Mô hình nào cũng bỏ bớt vài thứ, và chúng tôi sẽ nói đó là những gì.

::: derivation der:imi-top-of-the-curve (Đỉnh của đường cong) {lean="none: mô hình của hai giai đoạn nối tiếp, các giới hạn của nó nằm trong bài"}
Giả sử sự tấn công đi với tốc độ $k_1 f$ cho một phân tử của hợp chất carbonyl, khi amine có dư. Giả sử sự mất nước đi với tốc độ $k_2 f h$. Nó cần amine đã cộng vào, nên lại có thừa số $f$, và nó cần một proton, nên có $h$.

Khi hai giai đoạn nối tiếp nhau thì cộng các *thời gian*, chứ không cộng các tốc độ. Thời gian cho cả hai là
$$ \frac{1}{r} = \frac{1}{k_1 f} + \frac{1}{k_2 f h} = \frac{k_2 h + k_1}{k_1 k_2 f h}. $$
Hãy lật ngược lại, và viết $a$ thay cho $k_1/k_2$. Số $a$ này là một nồng độ của $\ce{H+}$. Ở nồng độ ấy hai giai đoạn nhanh như nhau.
$$ r = k_1\,\frac{f h}{a + h} = k_1 K_\mathrm{a}\,\frac{h}{(K_\mathrm{a} + h)(a + h)}. $$ {#eq:imi-rate}
Tốc độ này lớn nhất ở đâu? Hãy lật ngược phân số thêm một lần nữa rồi nhân ra:
$$ \frac{(K_\mathrm{a} + h)(a + h)}{h} = \frac{K_\mathrm{a} a}{h} + h + (K_\mathrm{a} + a). $$
Dấu ngoặc ở cuối không đổi theo $h$. Hai số hạng đứng trước có tích là $K_\mathrm{a} a$, dù $h$ bằng bao nhiêu. Hai số dương có tích không đổi thì có tổng nhỏ nhất khi chúng bằng nhau. Vậy thời gian ngắn nhất ở
$$ h = \sqrt{K_\mathrm{a}\,a}. $$ {#eq:imi-top}
Trên thang pH, căn bậc hai là một nửa. Đỉnh nằm chính giữa con số của acid ứng với amine và pH nơi giai đoạn chậm đổi vai.
:::

Mô hình đã bỏ bớt những gì? Nó để giai đoạn đầu chạy mà không cần acid giúp. Nó không nói gì về dung dịch đệm, thứ cũng có thể giúp. Và nó coi cái túi của một protein như một cốc nước, mà cái túi thì không phải thế. Vậy hãy lấy từ mô hình *dạng* của đường cong, chứ đừng lấy chữ số thứ ba.

Có thể bạn muốn đi một đường ngắn hơn: lấy phần amine tự do nhân với phần C=O có mang proton, rồi tìm tích lớn nhất. Hãy thử xem. Dưới con số của amine, tăng pH một bậc làm phần thứ nhất lớn gấp mười và phần thứ hai nhỏ đi mười lần. Tích không đổi, và chẳng có đỉnh nào cả. Đỉnh đến từ chỗ *giai đoạn chậm đổi vai*.

::: figure fig:imi-bell {fig=o2-03-bell-of-the-ph width=1}
Mô hình cho amine có số 6, với giai đoạn chậm đổi vai ở pH 3. Đỉnh nằm ở pH 4,5. Lệch một đơn vị pH sang trái hay sang phải thì mất ít, còn lệch ba đơn vị thì mất gần hết.
:::

::: example ex:imi-best-ph
**Hai amine, hai đỉnh.** *Giả sử với cả hai amine, giai đoạn chậm đổi vai ở pH 3. Đỉnh ở đâu với amine có số 6, và ở đâu với propan-1-amine có số 10,69? Cách đỉnh hai đơn vị thì tốc độ cao bao nhiêu?*

*Lời giải.* Theo @eq:imi-top, đỉnh thứ nhất ở $(6 + 3)/2 = 4{,}5$. Đó là giá trị thường gặp trong bài tổng quan, và chúng tôi đã chọn số 3 để ra đúng giá trị ấy. Đỉnh thứ hai ở $(10{,}69 + 3)/2 = 6{,}8$. Đây là một ví dụ tính toán, không phải phép đo.

Với amine thứ nhất ở pH 6,5, @eq:imi-rate cho 26% của đỉnh, và ở pH 2,5 cũng thế. Với propan-1-amine ở pH 4,8 và pH 8,8, nó vẫn là 99%. Đường cong của nó có một mái bằng rộng, từ khoảng pH 4 đến pH 9.

*Kiểm tra.* Mái kết thúc ở chỗ một trong hai dấu ngoặc của @eq:imi-rate đổi ý, tức là ở pH 3 và ở con số của amine. Với amine thứ nhất, hai chỗ ấy chỉ cách nhau ba đơn vị, nên đường cong là một quả đồi. Với amine thứ hai, chúng cách nhau gần tám đơn vị, nên nó là một ngọn núi đỉnh bằng.
:::

Đó là câu trả lời cho câu hỏi thứ hai của phần dự đoán. Cốc tốt nhất không còn là cốc cũ, và với base mạnh hơn thì lấy cốc nào cũng gần như nhau, miễn là bạn còn ở trên mái. Nhưng hãy nhìn *độ cao*. Trong mô hình có $k_1$ bằng nhau, mái của propan-1-amine nằm thấp hơn khoảng 46 000 lần, vì phần tự do của nó quá nhỏ. Trong một cái bình thật, base mạnh hơn tấn công nhanh hơn, nên $k_1$ lớn hơn và bù lại được một phần. Bù được bao nhiêu thì mô hình không nói được.

Trong @fig:imi-slide, bạn có thể dời cả hai con số.

::: figure fig:imi-slide {fig=o2-03-ph-of-an-imine width=1 interactive=ph-of-an-imine}
Tốc độ của mô hình cho một pH và một amine. Dấu trên đường cong là chiếc cốc trước mặt bạn, và hai thanh cho biết giai đoạn nào là giai đoạn chậm.
:::

## Quả đồi đổi chỗ {#sec:imi-hills}

Có thể vẽ cũng điều ấy như một con đường qua hai cái đèo. Giữa chúng có một thung lũng, là phân tử có OH và N trên cùng một nguyên tử carbon.

::: figure fig:imi-slow-step {fig=o2-03-slow-step-changes width=1}
Con đường qua hai cái đèo ở pH 1 và ở pH 7. Các độ cao được vẽ theo mô hình, dưới dạng hiệu giữa hai đèo. Trong mỗi hình, đèo cao nhất có dấu.
:::

Ở pH 1, đèo thứ nhất cao nhất, vì phần lớn amine nằm trong một thung lũng sâu hơn cùng với proton của nó. Ở pH 7, đèo thứ hai cao nhất. Ở pH 3, hai đèo cao như nhau, và ở đó giai đoạn chậm đổi vai. Trong Tập O1, bạn đã học cách tìm cái đèo *cao nhất* (@sec:hil-far-and-fast). Ở đây, vài giọt acid quyết định đó là đèo nào.

::: misconception mis:imi-more-acid
"Ở đây acid là chất xúc tác, vậy càng nhiều acid càng tốt." Điều này đúng ở phía trên đỉnh và sai ở phía dưới. Cái chuông trong @fig:imi-bell có hai sườn. Hãy hỏi bạn phản ứng nào cần proton và bạn nào bị nó làm hỏng, như ở đầu mục này, trước @sec:imi-free. Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu người học nghĩ như thế, và không tìm thấy.
:::

::: figure fig:imi-check-glasses {fig=o2-03-check-three-glasses width=1}
Cho phần tự kiểm tra: ba cốc và ba amine. Con số trên mỗi tấm thẻ là của acid mà amine biến thành.
:::

::: check chk:imi-glasses
1. Trên các tấm thẻ của @fig:imi-check-glasses có các số 5, 7 và 9. Hãy đặt mỗi amine bên chiếc cốc gần đỉnh của nó nhất. Với tất cả, giai đoạn chậm đổi vai ở pH 3.
2. Ở pH nào thì một nửa của một amine có số 7 là tự do? Còn 1% của nó?
3. Một người bạn đo tốc độ ở pH 2 và ở pH 7, và thấy hai giá trị bằng nhau. Có thể là pH không quan trọng trong phản ứng này chăng?
4. Vì sao phần tự do $f$ đứng trong cả hai giai đoạn của mô hình, dù sự tấn công chỉ xảy ra một lần?
:::
