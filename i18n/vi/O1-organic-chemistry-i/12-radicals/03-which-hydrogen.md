---
title: Nguyên tử hydrogen nào?
source: content/O1-organic-chemistry-i/12-radicals/03-which-hydrogen.md
source_hash: 96d41383
translator: agent:vi-2026-12
reviewed_by: ""
---

Giờ đến hai con số của bạn từ những trang mở đầu. Propane có sáu nguyên tử hydrogen ngoài và hai nguyên tử trong, còn 2-methylpropane có chín và một. @fig:rad-inside-outside có đủ tất cả.

::: figure fig:rad-inside-outside {fig=o1-12-inside-and-outside width=1}
Các nguyên tử hydrogen của hai alkane, xếp theo loại. Hydrogen bậc một ở một carbon có một láng giềng carbon, bậc hai ở carbon có hai láng giềng, và bậc ba ở carbon có ba.
:::

May rủi sẽ đặt 25 % halogen vào giữa propane. @fig:rad-chance cho thấy thí nghiệm cho gì, ở thể khí và 25 °C [@reusch2023].

::: figure fig:rad-chance {fig=o1-12-chance-chlorine-bromine width=1}
Halogen nằm ở đâu trong sản phẩm từ propane. Thanh thứ nhất chỉ là may rủi. Hai thanh kia là số đo [@reusch2023].
:::

Chlorine cho 55 %, và bromine cho 97 %. Cả hai chọn chỗ giữa nhiều hơn may rủi, và bromine gần như không lấy gì khác. Sao hai nguyên tử cùng một họ lại khác nhau đến thế? Trước hết ta cần một con số nói một nguyên tử kén chọn đến mức nào.

## Một tốc độ cho mỗi hydrogen {#sec:rad-rate-each}

Các thanh trộn hai điều với nhau. Một là mỗi loại có bao nhiêu hydrogen, và hai là một hydrogen loại ấy ra đi dễ đến đâu. Ta hãy tách chúng ra.

::: derivation der:rad-share-from-hydrogens (Phần của mỗi sản phẩm tính từ số hydrogen) {lean="none: một mô hình có may rủi, và các tốc độ của nó là số đo"}
Một phân tử có $n_1$ nguyên tử hydrogen loại thứ nhất, $n_2$ loại thứ hai, và cứ thế. Gọi $s_i$ là tốc độ mà *một* hydrogen loại $i$ bị lấy đi. Ta so nó với một hydrogen bậc một, nên $s = 1$ cho hydrogen bậc một.

Mọi hydrogen cùng loại thì giống nhau, và hydrogen nào cũng có thể bị trúng. Vì vậy loại $i$ bị lấy với tốc độ tỉ lệ với $n_i s_i$. Tất cả các loại cộng lại thì tỉ lệ với tổng của các tích này. Phần $x_i$ của loại $i$ trong sản phẩm là phần của nó trong tổng:
$$ x_i = \frac{n_i\,s_i}{n_1 s_1 + n_2 s_2 + \dots}. $$ {#eq:rad-share}
Bây giờ hãy đọc ngược lại. Với hai loại, hãy chia phần này cho phần kia, và tổng triệt tiêu:
$$ \frac{s_2}{s_1} = \frac{x_2/n_2}{x_1/n_1}. $$ {#eq:rad-rate}
Ở đây có hai điều được coi là đúng sẵn. Về sau các sản phẩm không đổi thành nhau, và mới chỉ một phần nhỏ alkane đã phản ứng. Nếu phần lớn alkane đã phản ứng thì các sản phẩm cũng mất hydrogen, như ở @sec:rad-more.
:::

::: example ex:rad-propane
**Từ phần đến tốc độ, rồi quay lại.** *Chlorine và propane cho 45 % 1-chloropropane và 55 % 2-chloropropane. Một hydrogen bậc hai bị lấy nhanh hơn một hydrogen bậc một bao nhiêu lần?*

*Lời giải.* Sáu hydrogen bậc một chia nhau 45 %, tức là 7,5 % mỗi cái. Hai hydrogen bậc hai chia nhau 55 %, tức là 27,5 % mỗi cái. Theo @eq:rad-rate, tốc độ lớn gấp $27{,}5/7{,}5 = 3{,}7$ lần.

Từ các alkane khác cũng ra gần những con số ấy, và một giáo trình cho 3,8 với hydrogen bậc hai và 5 với hydrogen bậc ba [@liu2021]. Hãy đặt 3,8 vào @eq:rad-share. Hai tích là $6 \times 1 = 6$ và $2 \times 3{,}8 = 7{,}6$, tổng là 13,6. Vậy các phần là $6/13{,}6 = 44\ \%$ và $7{,}6/13{,}6 = 56\ \%$.

*Kiểm tra.* Đo được 45 và 55. Một phép đo như thế cũng chỉ đúng đến khoảng một phần trăm.
:::

::: example ex:rad-two-methylpropane
**Một chọi chín.** *2-Methylpropane có chín nguyên tử hydrogen bậc một và một nguyên tử bậc ba. Chloride nào là sản phẩm chính?*

*Lời giải.* Các tích là $9 \times 1 = 9$ và $1 \times 5 = 5$, tổng là 14. Như thế có $9/14 = 64\ \%$ 1-chloro-2-methylpropane và $5/14 = 36\ \%$ 2-chloro-2-methylpropane.

*Kiểm tra.* Một bài giảng ở Yale cho 64 và 36 là phần của hai sản phẩm [@mcbride2011]. Bài giảng không nêu thí nghiệm nào, nên các số ấy có thể đến từ cùng một phép tính như của chúng ta. Hydrogen bậc ba là hydrogen ra đi dễ nhất, vậy mà chloride *bậc một* lại là sản phẩm chính. Chín cái chậm thắng một cái nhanh.
:::

@fig:rad-share-area vẽ một tổng như thế thành hình. Bề ngang của mỗi khối là số hydrogen, chiều cao là tốc độ của mỗi hydrogen, và diện tích là phần.

::: figure fig:rad-share-area {fig=o1-12-share-from-hydrogens width=1 interactive=share-from-hydrogens}
Các phần vẽ thành diện tích, cho chlorine và ba alkane. Con số dưới mỗi khối đếm số hydrogen, và con số ở trên là phần của khối tính bằng phần trăm. Tốc độ là 1 cho hydrogen bậc một, 3,8 cho bậc hai và 5 cho bậc ba [@liu2021].
:::

::: example ex:rad-choosy
**Bromine kén chọn đến mức nào?** *Bromine và propane cho 3 % 1-bromopropane và 97 % 2-bromopropane. Tốc độ của một hydrogen bậc hai là bao nhiêu?*

*Lời giải.* Mỗi hydrogen bậc một có $3/6 = 0{,}5\ \%$, và mỗi hydrogen bậc hai có $97/2 = 48{,}5\ \%$. Tốc độ là $48{,}5/0{,}5 = 97$. Chlorine có 3,7.

*Kiểm tra.* Hãy cẩn thận với con số này. 3 % là số đã làm tròn, và nó có thể là 2,5 hoặc 3,5. Khi ấy tốc độ sẽ là 117 hoặc 83. Hãy nói "khoảng một trăm", và không ai trách bạn được. Với hydrogen bậc ba, các số từ 2-methylpropane là 1 % và 99 % [@liu2021], và chúng cho một tốc độ từ vài trăm đến hơn một nghìn.
:::

## Vội vàng và kén chọn {#sec:rad-hasty}

Vì sao bromine kén chọn hơn nhiều đến thế? Hai nguyên tử lấy cùng những hydrogen ấy của cùng một phân tử, và để lại cùng hai gốc ấy. Gốc bậc hai tốn ít hơn gốc bậc một 10 kJ/mol, và điều này đúng với cả hai halogen.

Khác nhau là ở chỗ đứng của đèo. Chương 7 đã chuẩn bị điều này (@mod:hil-hammond). Hãy lấy các năng lượng liên kết của propane, 423 và 413. Với chlorine, bước thứ nhất đi xuống, 9 hoặc 19 kJ/mol. Với bromine nó leo lên, 57 hoặc 47. Bây giờ hãy nhìn @fig:rad-early-late.

::: figure fig:rad-early-late {fig=o1-12-early-chlorine-late-bromine width=1}
Bước thứ nhất với propane, hai lần, trên cùng một thang. Các số ở hai đầu tính bằng kJ/mol và đến từ năng lượng liên kết. Đường liền là hydrogen bậc một, và đường đứt nét là hydrogen bậc hai. Chiều cao của các đèo là vẽ phỏng. Chỉ khoảng cách giữa hai đèo, 4 với chlorine và 9 với bromine, là lấy từ [@malik2026].
:::

Một bước đi xuống có đèo sớm. Khi nguyên tử chlorine ở trên đèo, liên kết C−H vẫn gần như nguyên vẹn, và hầu như chưa thấy gì của gốc tự do. Vì vậy nó sẽ là gốc nào cũng ít quan trọng. Một bước leo lên có đèo muộn. Khi nguyên tử bromine ở trên đèo, liên kết C−H gần như đã đứt, và gốc tự do gần như đã có mặt. Điều gì làm gốc rẻ hơn thì cũng làm đèo này thấp hơn.

Các con số nói cùng một điều. Hai gốc chênh nhau 10 kJ/mol. Trong 10 ấy, hai đèo với chlorine cảm được 4, và hai đèo với bromine cảm được 9 [@malik2026]. Ở Chương 7 bạn đã gặp phần này dưới tên chỗ đứng của đèo (@sec:hil-two-curves): 0,4 là trước chỗ giữa, và 0,9 thì gần như ở cuối.

Các đèo này có cho ra tốc độ đo được không? @eq:hil-ratio đổi hiệu giữa hai đèo thành một tỉ số. Ở 25 °C, 4 kJ/mol cho $\mathrm{e}^{4/2{,}48} = 5$, và 9 kJ/mol cho $\mathrm{e}^{9/2{,}48} = 38$. Đo được là 3,7 và khoảng 100. Vậy bức tranh đúng về thứ tự và đúng về độ lớn, nhưng không đúng đến từng chữ số. Nếu đi ngược từ các phần, bạn tìm được 3,2 và 11,3 kJ/mol. Số thứ hai lớn hơn 10 kJ/mol giữa hai gốc. Trong bức tranh đơn giản này không đèo nào cảm được nhiều hơn toàn bộ, nên hãy coi các phần 0,4 và 0,9 là lời chỉ dẫn, không phải số đo. Sai 2 kJ/mol ở một đèo là sai ít, vậy mà nó đã làm tỉ số đổi hơn hai lần.

Kén chọn thì phải trả giá. Với methane, đèo thứ nhất cao 17 kJ/mol cho chlorine và 75 cho bromine [@malik2026]. Vậy bromine chậm, và chlorine nhanh. Nhưng chậm không phải là *lí do* của sự lựa chọn. Lí do là đèo muộn, và sự chậm chạp đến từ cùng một đoạn leo ấy.

## Bên cạnh liên kết đôi {#sec:rad-beside}

Có một chỗ còn tốt hơn chỗ bậc ba. Liên kết C−H bên cạnh một liên kết đôi chỉ tốn 372 kJ/mol, và @fig:rad-lies-lower cho thấy vì sao.

::: figure fig:rad-lies-lower {fig=o1-12-radical-lies-lower width=1}
Trái: gốc của propene có hai hình vẽ. Phải: bốn loại liên kết C−H tốn bao nhiêu. Thang bắt đầu từ 360, để nhìn rõ các bậc. Số liệu: Bảng 1 của [@blanksby2003].
:::

Hãy lấy một nguyên tử hydrogen ra khỏi nhóm methyl của propene. Electron đơn lẻ khi ấy ở bên cạnh liên kết đôi, và bạn vẽ được phân tử theo hai cách: dấu chấm ở đầu trái hoặc dấu chấm ở đầu phải. Không nguyên tử nào dời chỗ giữa hai hình. Như ở P1, Chương 10, không hình nào là sự thật. Phân tử chỉ là một, và electron đơn lẻ của nó trải ra trên cả hai đầu. Electron có nhiều chỗ hơn thì có ít năng lượng hơn, và vì vậy gốc này được tạo ra với giá rẻ.

Một vòng benzene ở ngay bên cạnh cũng làm như thế, và ở đó liên kết C−H tốn 376. Vậy nguyên tử bromine lấy một hydrogen bên cạnh liên kết đôi hoặc bên cạnh vòng trước mọi hydrogen khác. Bạn sẽ còn cần đến chỗ này. Các mạch của dầu hướng dương có những nguyên tử carbon có liên kết đôi ở *cả hai* phía, và đó là nơi dầu bắt đầu hỏng (Mục 12.5).

## Một trang không thể đúng {#sec:rad-printed}

Chúng tôi tìm phần của các sản phẩm từ 2-methylpropane và chlorine trên bốn trang mở cho sinh viên và trong một bài giảng mở. Bốn trang ấy in 35 % chloride bậc một và 65 % chloride bậc ba [@reusch2023; @clark2024; @morsch2019; @potsdamradicals2026]. Bài giảng thì ngược lại, với 64 % và 36 % [@mcbride2011]. Ai đúng?

Ở đây bạn không có khí và không có đèn, nhưng bạn có @eq:rad-rate. Hãy tin lời bốn trang ấy. Khi ấy hydrogen bậc ba có 65 %, và mỗi hydrogen trong chín cái còn lại có $35/9 = 3{,}9\ \%$. Tốc độ sẽ là $65/3{,}9 = 16{,}7$. Nhưng chính các trang ấy, hoặc các trang bên cạnh, nói rằng một hydrogen bậc ba ra đi dễ hơn một hydrogen bậc một khoảng năm lần. Cũng phép tính ấy cho bài giảng ra $36/(64/9) = 5{,}1$. @fig:rad-printed đặt cả hai cạnh phép tính với tốc độ 5.

::: figure fig:rad-printed {fig=o1-12-a-printed-exchange width=1}
Hai cách in một phép đo, và phép tính với các tốc độ 1 và 5. Cột cuối có tốc độ của hydrogen duy nhất ở giữa, suy ra từ mỗi hàng.
:::

Vậy hai con số đã bị đổi chỗ trên bốn trang ấy. Các trang có cùng những từ, và có vẻ một trang đã là khuôn cho các trang khác. Bốn chọi một ở đây không phải là một cuộc bỏ phiếu. Một dòng tính nặng hơn bốn trang nói cùng một điều. Nói cho thật thà: chúng tôi chưa mở bài báo có phép đo đầu tiên. Điều chúng tôi nói được là 65 % chloride bậc ba không hợp với tốc độ 5, còn 36 % thì hợp.

::: check chk:rad-main-bromide
1. @fig:rad-check-bromide có bốn phân tử. Với một nguyên tử bromine, sản phẩm chính trong mỗi trường hợp là gì?
2. Với một trong bốn phân tử, bạn không cần tốc độ nào cả. Phân tử nào, và vì sao?
3. Một nhà hoá học cần 2-bromo-2-methylpropane tinh khiết, và một người khác cần 1-chloro-2-methylpropane tinh khiết. Với ai thì một dây chuyền gốc tự do là cách tốt?
4. Fluorine còn vội vàng hơn chlorine. Bước thứ nhất với methane đi xuống 131 kJ/mol. Bạn chờ đợi những phần nào với propane?
:::

::: figure fig:rad-check-bromide {fig=o1-12-check-main-bromide width=1}
Bốn phân tử cho các câu tự kiểm tra.
:::
