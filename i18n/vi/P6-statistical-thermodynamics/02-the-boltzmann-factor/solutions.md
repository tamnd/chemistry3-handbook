---
title: Lời giải
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/solutions.md
source_hash: 11528647
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bol-next-bar
Các cột là 400, 240 và 144 người chơi. Mỗi cột bằng 0,6 cột trước nó, nên cột thứ tư có $0{,}6\times144 = 86$. Với một mảnh cho mỗi người thì thừa số là chừng một nửa (@ex:bol-small-and-large-store). Ở đây thừa số lớn hơn, nên bàn này giàu hơn. Trung bình mỗi người có $0{,}6/0{,}4 = 1{,}5$ mảnh.
:::

::: answer chk:bol-count-five
Có hai phân bố. Cả năm phân tử ở mức 1 thì năng lượng là 5, và đó là một cách. Một phân tử ở mức 3 thì còn lại hai đơn vị, nên có hai phân tử ở mức 1 và hai ở mức 0: $5!/(2!\,2!\,1!) = 30$ cách. Hai phân tử ở mức 3 thì cần 6 đơn vị. Vậy có tất cả 31 cách, và hai trong các cái thang để trống.
:::

::: answer chk:bol-which-is-hotter
Mẫu B nóng hơn. Các cột của mẫu này thấp đi chậm hơn, nên mỗi bậc giữ lại nhiều hơn. Trong A, mỗi bậc giữ lại 0,3, còn trong B là 0,6. Muốn nói nóng bao nhiêu, bạn phải biết một bậc lớn bao nhiêu. Khi tính bậc bằng kelvin, $T$ là bậc ấy chia cho $\ln(1/0{,}6)$. Còn thương của hai nhiệt độ thì hình đã cho, không cần biết bậc: $\ln(1/0{,}3)/\ln(1/0{,}6) = 2{,}4$.
:::

::: answer chk:bol-is-it-the-top
Hãy chuyển hai phân tử từ giữa ra ngoài. A có 20, 6 và 4: thừa số là $6\times5/(21\times5) = 0{,}29$, nên lần chuyển này là dở. Lần chuyển ngược lại đưa một phân tử từ mức 0 và một từ mức 2 vào giữa, với thừa số $20\times4/(7\times8) = 1{,}43$. Vậy A không ở đỉnh. B có 19, 8 và 3: chuyển ra ngoài cho $8\times7/(20\times4) = 0{,}70$ và chuyển vào trong cho $19\times3/(9\times10) = 0{,}63$. Cả hai đều dưới một, nên B ở đỉnh. C có 14, 18 và 0: chuyển ra ngoài cho $18\times17/(15\times1) = 20$, còn xa mới đến đỉnh. A và B là cùng một đám đông với cùng một năng lượng, 14 đơn vị cho 30 phân tử. C là một đám đông khác.
:::

::: answer chk:bol-read-temperature
Hai cột đầu là 0,55 và 0,25, nên $T = 200/\ln(0{,}55/0{,}25) = 254$ K. Cột thứ nhất và cột thứ ba cách nhau hai bậc: $T = 400/\ln(0{,}55/0{,}111) = 250$ K. Hai kết quả khớp nhau đến mức mà mắt bạn đọc được các cột. Nếu không khớp thì mẫu chưa yên.
:::

::: answer chk:bol-which-fails
*(a)* Được. Một chất khí đã yên có một cái kho lớn, và dao động hầu như không cảm thấy các phân tử khác. *(b)* Không. Laser được bơm năng lượng liên tục, nên mẫu chưa yên: câu hỏi thứ hai chặn bạn lại. *(c)* Không. Trong chất lỏng, năng lượng của một phân tử phụ thuộc vào các phân tử bên cạnh: câu hỏi thứ ba. Hãy lấy một vật lớn hơn, và cuối cùng là cả mẫu.
:::

## Những bước đầu tiên

::: solution exr:bol-three-and-four
*(a)* Hai người kia chia nhau 4, 3, 2, 1 và 0 mảnh, tức là 5, 4, 3, 2 và 1 cách.

*(b)* 15.

*(c)* Mỗi người chơi trắng tay trong 5 trên 15 cách, nên $3\times\tfrac5{15} = 1$ người.

*(d)* Đều nhất có thể là 2, 1, 1. Người có hai mảnh có thể là bất cứ ai trong ba người, nên có 3 cách trong 15.
:::

::: solution exr:bol-short-ladder
*(a)* Các con số theo tỉ lệ $1 : \tfrac12 : \tfrac14$, và tổng là $\tfrac74$. Các tỉ lệ là 57,1; 28,6 và 14,3 %.

*(b)* $0{,}286\times1 + 0{,}143\times2 = 0{,}571$ bậc.

*(c)* Trong một cái kho nóng, cả ba mức đông như nhau, nên trung bình tiến đến một bậc. Nó không bao giờ vượt quá. Đám đông có 30 đơn vị cho 30 phân tử ở @ex:bol-climb có đúng năng lượng này.
:::

::: solution exr:bol-match
*(a)* Đường cong dốc nhất thuộc về cái thang có nhiều phân tử nhất ở dưới cùng. Mẫu 1 có đường cong ở giữa, mẫu 2 có đường dốc nhất và mẫu 3 có đường thoải nhất.

*(b)* 2, 1, 3.

*(c)* Khi $kT$ bằng một bậc, mỗi mức có 37 % của mức ngay dưới. Đó là mẫu 1. Đường cong của mẫu này đi qua 0,37 ở bậc thứ nhất.
:::

::: solution exr:bol-one-kj
*(a)* $1000/(8{,}314\times300) = 0{,}401$ và $\mathrm{e}^{-0{,}401} = 0{,}670$, vậy là 67.

*(b)* $T = 1000/(8{,}314\times\ln2) = 174$ K.

*(c)* Khoảng cách gấp đôi thì phải trả tỉ lệ ấy hai lần: $0{,}670^2 = 0{,}449$, vậy là 45.
:::

## Hai ý cùng một lúc

::: solution exr:bol-zero-two-three
*(a)* Khi không có ai ở mức 3, có ba phân tử ở mức 2: (3, 3, 0) với 20 cách. Khi có hai phân tử ở mức 3 thì không có ai ở mức 2: (4, 0, 2) với 15 cách. Một phân tử ở mức 3 thì còn lại ba đơn vị, mà mức 2 không làm nên số ba được. Tất cả là 35 cách.

*(b)* Mức 0: $(20\times3 + 15\times4)/35 = 3{,}43$. Mức 2: $60/35 = 1{,}71$. Mức 3: $30/35 = 0{,}86$.

*(c)* Ba phân tử rời mức 2 với sáu đơn vị. Hai trong số đó lên mức 3, và một xuống mức 0. Điều kiện là $n_2^3 = n_0n_3^2$.

*(d)* Từ 0 đến 2 là hai đơn vị: $\sqrt{25{,}2/58{,}3} = 0{,}657$. Từ 2 đến 3 là một đơn vị: $16{,}5/25{,}2 = 0{,}655$. Điều kiện: $0{,}252^3 = 0{,}0160$ và $0{,}583\times0{,}165^2 = 0{,}0159$.
:::

::: solution exr:bol-iodine-lines
*(a)* $306{,}9/\ln(1000/410) = 344$ K. Qua bốn bậc, đó là $4\times306{,}9/\ln(1000/28) = 343$ K.

*(b)* Cặp thứ nhất lại cho 344 K. Cặp thứ hai cho $306{,}9/\ln(410/300) = 982$ K.

*(c)* "Mẫu này không có nhiệt độ cho dao động của nó." Mức 2 có quá nhiều phân tử. Có gì đó làm đầy mức ấy, như ánh sáng hay một phản ứng, hoặc một vạch của phân tử khác nằm đúng chỗ đó. Giá trị 344 K từ cặp thứ nhất sẽ là một cái bẫy.
:::

::: solution exr:bol-mountain
*(a)* $Mgh = 0{,}02897\times9{,}81\times8800 = 2{,}50$ kJ/mol. $RT$ là 2,27 kJ/mol, nên đó là 1,10 $RT$.

*(b)* $\mathrm{e}^{-1{,}10} = 0{,}33$.

*(c)* Không khí ở trên cao lạnh hơn. Chất khí lạnh hơn thì loãng đi nhanh hơn, nên điều này làm khối lượng riêng thật ở trên cao nhỏ hơn. Nhưng không khí bên dưới lại hay ấm hơn 273 K, và điều đó tác động theo chiều ngược lại. Gió trộn không khí suốt ngày đêm, nên khí quyển chưa yên. Với điều này, không tính thì bạn không nói được con số thật lớn hơn hay nhỏ hơn.
:::

::: solution exr:bol-double-grain
*(a)* Khối lượng tỉ lệ với $r^3$, nên nó lớn gấp 8 lần, và số mũ cũng thế. $\mathrm{e}^{-8a} = (\mathrm{e}^{-a})^8 = 0{,}549^8 = 0{,}0083$.

*(b)* Các hạt đơn: $30\times\ln2/\ln(1/0{,}549) = 34{,}7$ µm. Các hạt đôi có một phần tám con số ấy, 4,3 µm.

*(c)* Trong một hỗn hợp, các hạt lớn nằm gần đáy và các hạt nhỏ ở tít trên cao. Khi ấy logarit của tổng số hạt không còn là một đường thẳng, và không khối lượng nào thuộc về nó. Một sai số nhỏ của bán kính cũng đủ làm hỏng kết quả, vì bán kính đi vào với luỹ thừa ba.
:::

::: solution exr:bol-add-constant
*(a)* $\mathrm{e}^{-(\varepsilon_i+c)/(kT)} = \mathrm{e}^{-c/(kT)}\,\mathrm{e}^{-\varepsilon_i/(kT)}$. Thừa số thứ nhất như nhau cho mọi trạng thái. Nó mất đi khi bạn chia cho tổng.

*(b)* Với người bạn của bạn, toàn bộ có năng lượng $E + c$. Kho có $E + c - (\varepsilon_i + c) = E - \varepsilon_i$, vẫn như trước. Số cách của kho không biết bạn đo từ đâu.

*(c)* Không. Mọi khoảng cách lớn lên, và các cột thấp đi nhanh hơn. Cứ như thể nhiệt độ đã được chia cho con số ấy.
:::

::: solution exr:bol-town
*(a)* Khi các vật được chuyền đi ngẫu nhiên và không mất cái nào, thì trong phần lớn các cách, các chồng không đều nhau.

*(b)* Chẳng hạn: con người làm việc và làm ra của cải mới, nên tổng không cố định. Họ chọn người để buôn bán. Không ai bắt được họ phải cho đi cùng một lượng dù họ có nhiều hay ít. Họ đóng thuế và giúp đỡ nhau. Một người không có gì thì không thể ngồi chờ lượt rút sau.

*(c)* Trò chơi không nói gì về từng người. Nó nói rằng có *vài* chồng lớn, và người chơi nào cũng có lúc được chồng ấy. Hơn nữa, một luật do người ta đặt ra thì có thể đặt theo cách khác. Một mô hình về các phân tử không phải là mệnh lệnh cho con người.
:::

::: solution exr:bol-one-or-ten
*(a)* Bộ A. Hãy đếm các thời điểm ở số không: có 9. Ở hai bộ kia, cột đầu tiên là 2 và 20.

*(b)* $9/40 = 0{,}225$. Con số này gần 0,23. Với ít thời điểm như thế, khớp đẹp đến vậy một phần là nhờ may.

*(c)* Người chơi bắt đầu đoạn đường này với ít mảnh giấy. Những thời điểm kế tiếp nhau thì giống nhau, nên 40 thời điểm không phải là 40 lần nhìn độc lập. Trung bình của một đường dài hơn nhiều sẽ tiến đến 3.

*(d)* Khi một người chơi đã có đủ thời gian để đi qua mọi vận may nhiều lần, và khi bàn chơi đã yên.
:::

## Cho một buổi tối dài

::: hint exr:bol-two-kinds
Một gói của B là hai đơn vị, nên một chỗ trong B giữ lại $x^2$ cho mỗi gói. Rồi nhân số gói với hai để được số đơn vị.
:::

::: answer exr:bol-two-kinds
*(a)* Một bậc trong B giữ lại $x^2$, nên một chỗ trong B có $x^2/(1-x^2)$ gói.

*(b)* Tính bằng đơn vị, một cặp chỗ có $\frac{x}{1-x} + \frac{2x^2}{1-x^2} = 2$. Nhân với $1 - x^2$: $x(1+x) + 2x^2 = 2 - 2x^2$. Đó là $5x^2 + x - 2 = 0$.

*(c)* $x = (\sqrt{41}-1)/10 = 0{,}540$. A có $100\times0{,}540/0{,}460 = 118$ đơn vị, và B có $200\times0{,}292/0{,}708 = 82$. Phép đếm từng gói nguyên cũng nói 118 và 82.

*(d)* A có nhiều hơn. Nhiệt độ bằng nhau nghĩa là một đơn vị làm cả hai mất cùng một phần số cách. Với cái giá ấy, một chất rắn có bao nhiêu đơn vị là tuỳ cái thang của nó.
:::

::: hint exr:bol-four-levels
Ở câu (a), hãy lấy hai phân tử từ cùng một mức, hoặc mỗi mức một phân tử từ hai mức. Ở câu (b), mỗi phân tử ở mức 0 thiếu một đơn vị, mỗi phân tử ở mức 2 thừa một, và mỗi phân tử ở mức 3 thừa hai.
:::

::: answer exr:bol-four-levels
*(a)* Hai phân tử từ mức 1 đến các mức 0 và 2: $n_1^2 = n_0n_2$. Hai phân tử từ mức 2 đến các mức 1 và 3: $n_2^2 = n_1n_3$. Vậy $n_1/n_0 = n_2/n_1 = n_3/n_2$.

*(b)* Phần thiếu phải bằng phần thừa: $n_0 = n_2 + 2n_3$. Chia cho $n_0$: $1 = x^2 + 2x^3$.

*(c)* $x = 0{,}65$ cho 0,972 và $x = 0{,}66$ cho 1,011. Ở 0,657 thì được 0,999. Các con số theo tỉ lệ 1; 0,657; 0,432 và 0,284, và các tỉ lệ là 42,1; 27,7; 18,2 và 12,0 %.

*(d)* Một phân tử ở mức 1 có đúng năng lượng trung bình. Nó không có mặt trong phép cân bằng ở câu (b), nên mức ấy có hay không cũng vậy. Cái giá của một đơn vị vẫn thế, chỉ các tỉ lệ là khác.
:::

::: hint exr:bol-how-many-draws
Ở câu (a), hãy đếm các cặp số mà người chơi này có mặt đúng một lần. Ở câu (b), trong chừng một phần năm số lượt ấy, người cho đang trắng tay.
:::

::: answer exr:bol-how-many-draws
*(a)* Có 100 cặp. Người chơi cho trong 9 cặp và nhận trong 9 cặp, nên xác suất là 18 %.

*(b)* Có những lượt hỏng, nên hãy lấy 14 %. Người chơi phải có chừng $3{,}1^2 = 10$ lần chuyển, và việc ấy cần $10/0{,}14 = 70$ lượt rút. Sau hai hoặc ba lần con số này, cảnh ban đầu đã bị quên. Bài thực hành dùng 200 lượt, và nhiều ván chơi của một chương trình nói rằng thế là đủ.

*(c)* Bây giờ một người chơi cho trước được rút trúng hiếm đi mười lần. Vậy cần số lượt gấp mười lần, chừng 2000. Với mỗi người chơi, số lần chuyển vẫn như thế. Một chất khí thật cũng có tính chất này. Một cú va chạm trộn hai phân tử, và mọi cú va chạm diễn ra cùng lúc, nên một mẫu lớn không cần nhiều thời gian hơn một mẫu nhỏ.

*(d)* Trung bình nó trở lại sau 211 915 132 lượt rút. Đó là 212 triệu phút, hay 403 năm.
:::

::: hint exr:bol-a-zero
Hai độ cao đầu cho một thừa số. Hãy dùng nó thêm một lần nữa.
:::

::: answer exr:bol-a-zero
*(a)* $\ln0$ không có giá trị. Điểm ấy sẽ nằm ở vô tận phía dưới.

*(b)* Số không là một kết quả đo: năm mươi lần nhìn mà không có hạt nào. Bỏ nó đi là bạn vứt đúng những lần nhìn nói rằng "ít". Nếu ai đó bỏ các số không và giữ các số một và hai, thì đường thẳng trở nên quá thoải.

*(c)* $9^2/40 = 2{,}0$ hạt. Xác suất không gặp hạt nào là $\mathrm{e}^{-2{,}0} = 0{,}13$. Vậy cứ bảy hoặc tám loạt như thế thì có một loạt ra số không, và điều ấy không chống lại thừa số.

*(d)* Hãy nhìn nhiều lần hơn ở độ cao trên cùng, chẳng hạn 500 lần thay cho 50. Khi ấy con số dự đoán là chừng 20 hạt. Hoặc hãy so sánh *số đếm* với *số đếm dự đoán*, thay vì so logarit với một đường thẳng. Khi ấy số không cũng là một con số như mọi con số khác.
:::

::: hint exr:bol-upside-down
Ở câu (b), năng lượng 8 đơn vị nghĩa là 8 trong mười phân tử ở trạng thái 1.
:::

::: answer exr:bol-upside-down
*(a)* Logarit của $n_i/n_j$ âm, nên $T$ cũng âm.

*(b)* $\binom{10}{8} = 45$ cách và $\binom{10}{9} = 10$ cách. Nhiều năng lượng hơn nghĩa là *ít* cách hơn. Vậy độ dốc của $\ln W$ âm, và theo định nghĩa thì $T$ âm.

*(c)* Khi đám đông cho đi năng lượng, nó được thêm số cách. Cái kho bình thường được thêm số cách khi nhận năng lượng. Cả hai đều được, nên năng lượng chảy từ đám đông sang kho. Đám đông này truyền nhiệt cho mọi cái kho, kể cả cái kho nóng nhất. "Nóng hơn cả nóng" mới là hình ảnh đúng. Con số $1/T$ cho thấy điều này rõ hơn con số $T$: đi từ lạnh đến nóng, $1/T$ giảm về không, rồi đi tiếp xuống dưới không.

*(d)* Trên cái thang không có đỉnh, thêm năng lượng thì luôn mở thêm cách, vì lúc nào cũng còn bậc cao hơn. Độ dốc vẫn dương. Chỉ cái thang có đỉnh mới chất đầy từ trên xuống được. Và một đám đông lộn ngược thì chưa yên với những gì ở quanh nó. Laser phải được bơm năng lượng suốt.
:::
