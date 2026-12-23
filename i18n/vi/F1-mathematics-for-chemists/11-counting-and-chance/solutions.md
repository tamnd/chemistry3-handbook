---
title: Lời giải
source: content/F1-mathematics-for-chemists/11-counting-and-chance/solutions.md
source_hash: 11cd9051
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:count-the-ways
1. Mười. Ở hàng cho năm chỗ, các số là 1, 5, 10, 10, 5 và 1, và ba nguyên tử nặng là số thứ tư trong hàng. Công thức cho $5 \times 4 \times 3/(3 \times 2 \times 1) = 60/6 = 10$. Ba nguyên tử nặng thì còn lại hai nguyên tử nhẹ, nên con số phải bằng con số của hai nguyên tử nặng.
2. Xác suất của một cách là $3\times3\times3 = 27$, $3\times3\times1 = 9$, 3 và 1 trên 64. Số cách là 1, 3, 3 và 1. Các vạch có 27, 27, 9 và 1 trên 64. Hai vạch đầu cao bằng nhau: số cách gấp ba, mỗi cách có xác suất bằng một phần ba.
3. $6{,}5/1{,}07 = 6{,}1$, vậy là sáu. Với công thức $\ce{C6H6}$, hydrogen thêm vào chưa đến 0,1 phần trăm, và điều đó không làm thay đổi gì.
4. Đúng: ở một chỗ *cho trước* thì ¹³C hiếm, khoảng 1 trên 94. Sai: phân tử có 100 chỗ như thế. Tỉ lệ các phân tử không có nguyên tử nào là $0{,}9894^{100} = 0{,}34$, và khoảng hai trong ba phân tử có ít nhất một.
5. Sáu cách lấp đầy bốn chỗ cho khối lượng này, và không khối lượng nào khác có nhiều cách đến thế.
:::

::: answer chk:mean-and-spread
1. $400 \times 0{,}4935 = 197$. Độ phân tán là $\sqrt{400 \times 0{,}4935 \times 0{,}5065} = 10{,}0$. Ở đây đừng lấy $\sqrt{197} = 14$, vì $p$ không nhỏ.
2. Con số là $900 \pm 30$, nên bạn biết nó chính xác đến 3,3 phần trăm. Muốn có 1 phần trăm thì căn phải bằng một phần trăm của số đếm, và phải có 10 000 giọt. Với cùng tốc độ thì mất 11 phút.
3. "Cậu không tung thật." Độ phân tán của 100 đồng xu là 5, còn các con số của bạn ấy lệch chưa đến 1. Xác suất để cả mười lần tung đều rơi vào giữa 49 và 51 là khoảng một phần hai triệu. Số liệu có thể tốt quá mức.
4. Căn của 31 là 5,6, nên 42 cao hơn trung bình hai độ phân tán. Theo @eq:cha-poisson, cứ 29 phút thì có một phút được 42 hay nhiều hơn. Trên một băng giấy dài, nếu nó không bao giờ đến thì mới lạ.
5. $4{,}4\times10^{-15} \times 10^{-7} \times \const[4]{N_A} = 265$ ion, và $\sigma = 16$. Tỉ lệ là 6 phần trăm, so với 19 phần trăm trong tế bào nhỏ.
:::

::: answer chk:big-numbers
1. $\sigma = \sqrt{10^6}/2 = 500$ mặt ngửa. Đó là 0,05 phần trăm của một triệu lần tung.
2. $1/\sqrt{\bar k} = 10^{-4}$ cần $\bar k = 10^8$, tức là một trăm triệu ion.
3. Thể tích là $100/(2{,}43\times10^{25}\ \mathrm{m^{-3}}) = 4{,}1\times10^{-24}\ \mathrm{m^3}$, và cạnh là căn bậc ba của nó, 16 nm. Áp suất lệch $1/\sqrt{100} = 10\,\%$.
4. Các lần tung mới đem lại 500, vậy là 1020 trong 2000, hay 51 phần trăm. Bạn ấy biết rằng tỉ lệ đi về một nửa, và nghĩ rằng con số cũng phải như thế.
5. $50\ln 50 - 50 = 145{,}60$. Sai số là 2,88, nhỏ hơn một chút so với 3,22 ở 100. Xét về tỉ lệ thì nó là 1,9 phần trăm, lớn gấp đôi 0,9 phần trăm ở 100.
:::

::: answer chk:sharing-energy
1. Một hàng ba chấm và hai vạch đứng có $5!/(2!\,3!) = 10$ cách. Nếu chỗ thứ nhất trống thì hai chỗ kia chia nhau ba gói theo 4 cách. Xác suất là 40 phần trăm.
2. Không có gì đặc biệt. Chỗ ấy gặp may, và các lượt sau không biết điều đó. Về sau nó là một chỗ như mọi chỗ: trong một nửa số lần nhìn thì trống, trong một phần tư số lần nhìn thì có một gói.
3. Gấp $1/x^3 = 8$ lần. Tỉ lệ các chỗ có ba gói hay nhiều hơn là $x^3$, cũng là một phần tám.
4. Gấp 1,69 lần, vì $\frac{\qty{40000}{J/mol}}{R}\left(\frac{1}{\qty{298.15}{K}} - \frac{1}{\qty{308.15}{K}}\right) = 0{,}524$ và $\mathrm{e}^{0{,}524} = 1{,}69$. Với 80 kJ/mol thì số mũ lớn gấp đôi, và thừa số là bình phương của thừa số đầu, 2,85.
5. Một nam châm có từ trường gấp đôi, 18,8 T, làm khoảng cách giữa hai mức tăng gấp đôi. Nhiệt độ giảm còn một nửa, 149 K, cũng làm tỉ số $E/(k_\mathrm{B}T)$ thay đổi như thế.
:::

::: answer chk:many-small-steps
1. $\sigma = 10$. Với 200 mặt ngửa, xác suất là $1/(10\sqrt{2\pi}) = 4{,}0\,\%$. Với 220, thừa số là $\mathrm{e}^{-20^2/200} = \mathrm{e}^{-2} = 0{,}135$, nên được 0,54 phần trăm.
2. Bề rộng gấp đôi cần thời gian gấp bốn, 4 ngày. Bề rộng gấp mười cần 100 ngày.
3. Khoảng cách là $0{,}1\,N$ và $\sigma$ là $0{,}5\sqrt N$. Từ $0{,}1\,N = 6 \times 0{,}5\sqrt N$ suy ra $\sqrt N = 30$ và $N = 900$.
4. Không có tiếng nào: chính xác là $\mathrm{e}^{-2} = 13{,}5\,\%$, và theo hình chuông là $\mathrm{e}^{-1}/\sqrt{4\pi} = 10{,}4\,\%$. Tám tiếng: chính xác là 0,086 phần trăm, và theo hình chuông là 0,0035 phần trăm. Ở xa, hình chuông sai đến 25 lần.
5. Điểm xuất phát có xác suất lớn hơn bất kì vị trí *riêng lẻ* nào khác. Nhưng có rất nhiều vị trí khác. Sau 100 bước, 92 phần trăm người đi ở một nơi khác.
:::

## Bài tập

::: answer exr:cha-ten-bases
1. 1 048 576; 2. 153 090; 3. 14,6 %.
:::

::: solution exr:cha-ten-bases
1. Mỗi chỗ có bốn lựa chọn, nên có $4^{10} = 1\,048\,576$ dãy. Đó là $2^{20}$, đúng bằng con số của hai mươi đồng xu.
2. Bốn G có thể nằm trên $\binom{10}{4} = 210$ bộ chỗ. Mỗi chỗ trong sáu chỗ còn lại có ba lựa chọn, tức là $3^6 = 729$. Tích là 153 090.
3. $153\,090/1\,048\,576 = 14{,}6\,\%$. Bạn cũng được như thế từ @eq:cha-binomial với $p = \tfrac14$. Trung bình là 2,5, nên bốn cao hơn trung bình hơn một $\sigma$ một chút.
:::

::: answer exr:cha-propane
1. 56 cho cả hai; 2. bốn, với 70 cách; 3. sáu cách và hai cách.
:::

::: solution exr:cha-propane
1. $\binom83 = \frac{8 \times 7 \times 6}{3 \times 2 \times 1} = 56$. Năm D thì còn lại ba H, và đặt ba H cũng là việc y như thế. Vậy lại là 56.
2. Hàng của tam giác cho tám chỗ là 1, 8, 28, 56, 70, 56, 28, 8, 1. Giữa hàng ứng với bốn D.
3. Phân tử là một mạch $\ce{CH3-CH2-CH3}$. Sáu chỗ nằm ở hai đầu, và hai chỗ nằm ở giữa. Bạn có thể xoay phân tử và đổi hai đầu cho nhau, nên sáu cách ở hai đầu cho một chất, và hai cách ở giữa cho chất kia. Ta đã đếm cách, chứ không đếm chất. Nếu mỗi chỗ trong tám chỗ nhận D với cùng một xác suất thì chất thứ nhất nhiều gấp ba lần chất thứ hai.
:::

::: answer exr:cha-bromoform
1. Bốn vạch, ở 250, 252, 254 và 256, với 13,0; 38,0; 37,0 và 12,0 %. 2. Ba cách, và bạn không phân biệt được chúng.
:::

::: solution exr:cha-bromoform
1. Phân tử nhẹ nhất có số khối $12 + 1 + 3 \times 79 = 250$, và mỗi ⁸¹Br thêm 2. Với $p = 0{,}4935$, các xác suất là $0{,}5065^3 = 0{,}130$, rồi $3 \times 0{,}5065^2 \times 0{,}4935 = 0{,}380$, rồi $3 \times 0{,}5065 \times 0{,}4935^2 = 0{,}370$, và $0{,}4935^3 = 0{,}120$.
2. Vạch ở 252 có một ⁸¹Br, và nó có thể nằm ở chỗ thứ nhất, thứ hai hay thứ ba. Vẽ nguyên tử carbon, H ở trên và ba Br ở dưới. Xoay một phần ba vòng quanh trục đi từ C đến H thì hình này thành hình kế tiếp. Vậy đó là một loại phân tử, với ba cách tạo thành. Vạch cao là nhờ ba cách ấy.
:::

::: answer exr:cha-draw-four
Các cột 5, 20, 30, 20 và 5 lần tung. Trung bình là 2 và $\sigma$ là 1. Các chấm lệch khoảng 2, 4, 4, 4 và 2.
:::

::: solution exr:cha-draw-four
Số cách là 1, 4, 6, 4 và 1, cộng lại 16, và $80/16 = 5$. Độ phân tán là $\sqrt{4 \times \tfrac12 \times \tfrac12} = 1$, nên dải đi từ 1 đến 3 mặt ngửa. Mỗi cột là một số đếm các lần tung, và chính nó cũng lệch. Với cột giữa, độ lệch là $\sqrt{80 \times \tfrac{6}{16} \times \tfrac{10}{16}} = 4{,}3$, với hai cột bên cạnh là 3,9, và với hai cột ngoài cùng là 2,2. Nếu mọi chấm của bạn nằm đúng trên các cột thì đã có ai giúp chúng. Hình dạng này là hình dạng của các phân tử $\ce{CBr4}$ ở @fig:cha-ways.
:::

::: answer exr:cha-which-made-up
Biểu đồ (b). Độ phân tán của nó là 1,1, mà phải gần 2,24.
:::

::: solution exr:cha-which-made-up
Hãy tính độ phân tán. Trung bình của (b) là $10{,}0$, và trung bình của bình phương các khoảng cách là $(5 \times 4 + 12 + 11 + 5 \times 4)/50 = 1{,}26$, nên độ phân tán là 1,1. Đồng xu phải cho $\sqrt5 = 2{,}24$. Biểu đồ (a) và (c) có 2,5 và 2,1. Một cách ngắn hơn: từ 8 đến 12 mặt ngửa đến trong 73,7 phần trăm số lần tung. Xác suất để cả 50 lần tung đều rơi vào đó là $0{,}737^{50}$, khoảng 1 trên 4 triệu.

Bạn có nghi (c) không, vì cái lỗ ở 9 mặt ngửa và lần tung lẻ loi có 17? Với 50 lần tung thì những cái lỗ như thế là bình thường. Cứ tám dãy dài như thế thì một dãy có lần được ba mặt ngửa hay ít hơn, hoặc 17 hay nhiều hơn. Những danh sách bịa thì trơn quá, và không ai dám ghi một con số 17.
:::

::: answer exr:cha-decays
1. $100 \pm 10$; 2. lệch 3 $\sigma$, hãy xem lại; 3. 100 giây, và không quan trọng.
:::

::: solution exr:cha-decays
1. $\bar k = 2\times10^6 \times 5\times10^{-5} = 100$, và $\sigma = \sqrt{100} = 10$. Trong 96 phần trăm số giây, số đếm nằm từ 80 đến 120.
2. 131 cao hơn trung bình 3,1 $\sigma$. Trong khoảng sáu trăm giây sẽ có một giây như thế hoặc cao hơn. Nếu đó là giây duy nhất bạn đã đếm thì hãy đếm lại trước khi tin vào điều gì.
3. Số đếm 10 000 có độ phân tán 100, tức là 1 phần trăm. Như vậy mất 100 giây. Trong thời gian ấy, $100 \times 5\times10^{-5} = 0{,}5\,\%$ số nguyên tử phân rã. Tốc độ trung bình trong 100 giây thấp hơn tốc độ lúc đầu 0,25 phần trăm, và như thế là nhỏ bên cạnh 1 phần trăm.
:::

::: answer exr:cha-exact-pressure
Với cái chai, áp suất lệch một phần trên $8\times10^{11}$. Lỗ xốp có trung bình 1,6 phân tử và trống trong 21 % thời gian.
:::

::: solution exr:cha-exact-pressure
Một mol có $6\times10^{23}$ phân tử, và số phân tử trong một thể tích cho trước lệch $1/\sqrt{6\times10^{23}} = 1{,}3\times10^{-12}$. Không áp kế nào có mười hai chữ số. Với cái chai thì câu ấy coi như đúng.

Lỗ xốp có thể tích $(4\times10^{-9}\ \mathrm{m})^3 = 6{,}4\times10^{-26}\ \mathrm{m^3}$, nên $\bar k = 1{,}56$. Theo @eq:cha-poisson, nó trống với xác suất $\mathrm{e}^{-1{,}56} = 0{,}21$. Lúc này trong đó không có áp suất nào, và lúc sau áp suất gấp đôi mức thường gặp. Điều vẫn dùng được là *trung bình* trong một thời gian dài hay trên nhiều lỗ xốp. Lỗ xốp thật có thành giữ được phân tử, nên trung bình của nó có thể khác.
:::

::: answer exr:cha-two-halogens
1. (a) có hai Cl, (b) có hai Br, (c) có mỗi thứ một. 2. 146, 234 và 190. 3. Bốn phân tử ³⁵Cl⁷⁹Br, bốn ³⁵Cl⁸¹Br, một ³⁷Cl⁷⁹Br và một ³⁷Cl⁸¹Br.
:::

::: solution exr:cha-two-halogens
1. Hai nguyên tử bromine giống như hai đồng xu cân đối: 1, 2, 1, và đó là (b). Chlorine nặng thì hiếm hơn, nên có hai nguyên tử nặng là chuyện hiếm, và vạch cuối nhỏ, như ở (a). Chất thứ ba nằm giữa. Kiểm tra (a): $0{,}758^2 = 0{,}575$, $2 \times 0{,}758 \times 0{,}242 = 0{,}367$ và $0{,}242^2 = 0{,}059$. Chia cho số đầu thì được 100, 64 và 10.
2. Vòng có $6 \times 12 + 4 = 76$. Với $2 \times 35$ là 146, với $2 \times 79$ là 234, và với $35 + 79$ là 190.
3. Các xác suất là $0{,}758 \times 0{,}5065 = 0{,}384$ cho ³⁵Cl⁷⁹Br, $0{,}758 \times 0{,}4935 = 0{,}374$ cho ³⁵Cl⁸¹Br, $0{,}242 \times 0{,}5065 = 0{,}123$ cho ³⁷Cl⁷⁹Br và $0{,}242 \times 0{,}4935 = 0{,}119$ cho ³⁷Cl⁸¹Br. Trong mười phân tử thì đó là 4, 4, 1 và 1. Vạch giữa gồm hai loại phân tử, và ³⁷Cl⁷⁹Br chỉ góp một phần tư.
:::

::: answer exr:cha-all-left
Khoảng một lần mỗi giây. Muốn một lần mỗi năm thì 55 phân tử là đủ, và muốn một lần trong tuổi của vũ trụ thì 88.
:::

::: solution exr:cha-all-left
Xác suất là $(\tfrac12)^{30} = 9{,}3\times10^{-10}$. Với $10^9$ hình mới mỗi giây, chuyện ấy xảy ra khoảng một lần trong mỗi giây.

Một năm có $3{,}2\times10^7$ s, tức là $3{,}2\times10^{16}$ hình. Xác suất phải là một trên con số ấy, và $N = \log_2(3{,}2\times10^{16}) = 54{,}8$. Với $4\times10^{26}$ hình thì $N = 88{,}4$. Vậy từ "lúc nào cũng thấy" đến "không bao giờ" chỉ cách nhau chừng 60 phân tử. Một bọt khí nhỏ đến mức bạn không nhìn thấy đã có hàng triệu phân tử. Và nếu trộn nhanh hơn một nghìn lần thì chỉ cần thêm 10 phân tử là bù lại đủ.
:::

::: answer exr:cha-two-counts
1. 20 và 20,5; hiệu lệch 29. 2. Chưa chứng tỏ được gì. 3. Dài hơn khoảng 18 lần, mỗi lần đo ba giờ.
:::

::: solution exr:cha-two-counts
1. $\sqrt{400} = 20$ và $\sqrt{420} = 20{,}5$. Các bình phương là 400 và 420, và tổng của chúng là 820. Vậy hiệu là $20 \pm 28{,}6$.
2. Hiệu chỉ bằng 0,7 độ phân tán của chính nó. Hai lần đo *không* có mẫu nào cũng khác nhau 20 hay nhiều hơn trong gần một nửa số lần. Mẫu có thể có tính phóng xạ, và có thể không. Phép đo này không nói được.
3. Gọi số đếm thứ nhất là $k$. Số thứ hai là $1{,}05\,k$, và hiệu $0{,}05\,k$ có độ phân tán $\sqrt{2{,}05\,k}$. Từ $0{,}05\,k = 3\sqrt{2{,}05\,k}$ suy ra $k = 9 \times 2{,}05/0{,}0025 = 7380$. Đó là 18,5 lần 400, nên mỗi lần đo cần 185 phút.
:::

::: answer exr:cha-two-boxes
1. Trung bình 4 và độ phân tán 1,6. 2. 0,77 %, 24 % và 11 %. 3. Ở (b); đó là hình hay gặp nhất, nhưng chỉ thấy nó trong một phần tư thời gian.
:::

::: solution exr:cha-two-boxes
1. Một phân tử ở trong hộp nhỏ với xác suất $p = \tfrac13$. Vậy trung bình là $12/3 = 4$, và $\sigma = \sqrt{12 \times \tfrac13 \times \tfrac23} = 1{,}63$.
2. Theo @eq:cha-binomial: (a) $(\tfrac23)^{12} = 0{,}0077$; (b) $\binom{12}{4}(\tfrac13)^4(\tfrac23)^8 = 495 \times 0{,}012346 \times 0{,}039018 = 0{,}238$; (c) $\binom{12}{6}(\tfrac13)^6(\tfrac23)^6 = 924 \times 0{,}00137 \times 0{,}0878 = 0{,}111$.
3. Hai áp suất bằng nhau khi các số phân tử theo tỉ lệ của các thể tích, 8 và 4. Trong bốn lần nhìn thì ba lần thấy một hình khác. Hai số bằng nhau, như ở (c), có nghĩa là áp suất trong hộp nhỏ gấp đôi. Với một mol phân tử thì hình *lúc nào cũng* trông như 2 và 1, chính xác đến mười một chữ số.
:::

::: answer exr:cha-pays-back
Phút kế tiếp có trung bình 10, không ít hơn. Sau mười phút nữa, trung bình của cả 13 phút là khoảng 10,9. Ba phút có 42 tiếng hay nhiều hơn thì đến một lần trong 45 lần thử. Máy đếm hoặc nguồn có thể đã thay đổi.
:::

::: solution exr:cha-pays-back
Nguồn không biết là nó đang dôi ra. Trong mười phút tới, theo dự tính có 100 tiếng, và $(42 + 100)/13 = 10{,}9$. Sau một trăm phút nữa là $1042/103 = 10{,}1$. Phần dôi 12 ở lại, và nó chìm đi.

Trong ba phút, theo dự tính có 30 tiếng, và 42 cao hơn $12/\sqrt{30} = 2{,}2$ độ phân tán. Cộng @eq:cha-poisson từ 42 trở lên thì được 2,2 phần trăm. Vậy sinh viên ấy cũng nên hỏi xem trung bình *có còn* là 10 không. Có ai đặt một mẫu cạnh máy đếm chăng? Nếu ba phút tiếp theo lại chỉ khoảng 42 thì ngẫu nhiên là một lời giải thích tồi.
:::

::: answer exr:cha-two-levels
1. 0,018 và 0,135. 2. Căn bậc hai. 3. Ở 1735 K; không. 4. Thừa số hai nằm ở số mũ.
:::

::: solution exr:cha-two-levels
1. Ở 300 K, $RT$ là 2,494 kJ/mol, và $\mathrm{e}^{-10/2{,}494} = \mathrm{e}^{-4{,}01} = 0{,}018$. Ở 600 K là $\mathrm{e}^{-2{,}005} = 0{,}135$.
2. $\sqrt{0{,}0182} = 0{,}135$. Nhiệt độ gấp đôi làm số mũ còn một nửa, và số mũ còn một nửa chính là căn bậc hai.
3. $E/(RT) = \ln 2$ cho $T = 10\,000/(8{,}314 \times 0{,}6931) = \qty{1735}{K}$. Càng nóng thì tỉ số càng đến gần một, và nó không bao giờ vượt qua một.
4. Số phân tử ở hình dạng trên không tỉ lệ với $T$. Từ 300 K đến 600 K, nó tăng từ 1,8 phần trăm lên 11,9 phần trăm của tất cả, tức là gấp gần bảy lần.
:::

::: answer exr:cha-class-titres
1. Khoảng 20. 2. Chừng 4. 3. Khoảng một. 4. Nó lệch sáu độ phân tán, nên hãy tìm nguyên nhân.
:::

::: solution exr:cha-class-titres
1. Đỉnh của hình chuông là $1/(\sigma\sqrt{2\pi}) = 1/(0{,}10 \times 2{,}507) = 3{,}99$ cho mỗi mL. Nhân với 0,05 mL thì được 0,199, tức là 20 trong 100. Hình vẽ có 24.
2. Con số trong một cột cũng là một số đếm: $\sqrt{100 \times 0{,}2 \times 0{,}8} = 4$. Vậy con số 24 của hình vẽ lệch một độ phân tán, và nếu là 14 thì cũng không có gì đáng ngạc nhiên lắm.
3. Các cột ở 24,55; 24,60 và 24,65 cách trung bình 2,5; 3 và 3,5 $\sigma$. Đỉnh có 19,9 phần trăm. Các thừa số là $\mathrm{e}^{-2{,}5^2/2} = 0{,}044$; 0,011 và 0,002, nên các cột có 0,88; 0,22 và 0,04 phần trăm. Cộng lại là một sinh viên. Lớp này không có ai, trừ giá trị màu đỏ.
4. Hình chuông cho khoảng 1 trên $10^9$ đối với một giá trị cách xa sáu độ phân tán. Đừng tin chính con số ấy, vì ở xa như thế hình chuông không tốt. Nhưng thông điệp thì rõ: giá trị này có một nguyên nhân riêng, chẳng hạn đọc nhầm buret. Nó cũng nặng ký: có nó thì độ phân tán của lớp là 0,11 mL chứ không phải 0,10. Hãy hỏi sinh viên ấy và xem lại sổ ghi. Hãy ghi ra bạn đã làm gì với giá trị ấy và vì sao.
:::

::: answer exr:cha-three-on-four
1. 20 cách: 4, 12 và 4. 2. 50, 30, 15 và 5 %. 3. 57; 24,5; 10,5 và 4,5 %. 4. 4, 6, 6 và 4.
:::

::: hint exr:cha-three-on-four
Cần bao nhiêu vạch đứng để ngăn bốn chỗ? Ở phần 2, hãy đưa cho chỗ thứ nhất các gói của nó rồi đếm xem ba chỗ kia làm được gì với phần còn lại. Ở phần 4, hai chỗ chia nhau $n$ gói theo $n + 1$ cách.
:::

::: solution exr:cha-three-on-four
1. Ba chấm và ba vạch đứng tạo ra $\frac{6!}{3!\,3!} = 20$ hàng. Cả ba ở một chỗ: 4 cách. Hai ở một chỗ và một ở một chỗ khác: $4 \times 3 = 12$. Một ở mỗi chỗ trong ba chỗ: 4, vì có một chỗ để trống. Tổng là 20.
2. Nếu chỗ thứ nhất có $j$ gói thì ba chỗ kia chia nhau $3 - j$ gói còn lại. Số cách là 10, 6, 3 và 1, nên các xác suất là 50, 30, 15 và 5 phần trăm.
3. $x = 0{,}75/1{,}75 = 0{,}429$. Các xác suất là 57; 24,5; 10,5 và 4,5 phần trăm, và 3 phần trăm có bốn gói hay nhiều hơn. Đám đông nhỏ có ít chỗ trống hơn, và nó không có chỗ nào có bốn gói. Kho lớn lúc nào cũng còn gói thứ tư để cho, còn ở đây chỉ có ba.
4. Một nửa có $n$ gói thì có $n + 1$ cách, và nửa kia có $3 - n + 1$ cách. Các tích là $1 \times 4$, $2 \times 3$, $3 \times 2$ và $4 \times 1$. Vậy các cách chia gần đều, 1 và 2 hay 2 và 1, có 12 trong 20 cách, còn tất cả ở một nửa chỉ có 8. Với nhiều gói và nhiều chỗ hơn thì chia đều thắng rất xa. Vì thế nhiệt đi từ nóng sang lạnh cho đến khi hai bên ấm như nhau, và vì thế bạn không bao giờ thấy nó đi ngược lại.
:::

::: answer exr:cha-binomial-to-poisson
1. 0,0155 và 0,0180, so với 0,0183. 2. Xem lời giải. 3. 800 chỗ. 4. Các chỗ của họ là các nguyên tử.
:::

::: hint exr:cha-binomial-to-poisson
Viết $(1-p)^N$ thành $\mathrm{e}^{N\ln(1-p)}$. Ở cuối, hãy dùng $\mathrm{e}^{-u} \approx 1 - u$ với $u$ nhỏ.
:::

::: solution exr:cha-binomial-to-poisson
1. $0{,}92^{50} = 0{,}0155$, $0{,}992^{500} = 0{,}0180$, và $\mathrm{e}^{-4} = 0{,}0183$. Số thứ nhất nhỏ hơn 16 phần trăm và số thứ hai nhỏ hơn 1,6 phần trăm.
2. Với $p = \bar k/N$ thì $N\ln(1-p) \approx -Np - Np^2/2 = -\bar k - \bar k^{\,2}/(2N)$. Vậy $(1-p)^N = \mathrm{e}^{-\bar k}\,\mathrm{e}^{-\bar k^{2}/(2N)}$, và thừa số thứ hai gần bằng $1 - \bar k^{\,2}/(2N)$. Với 50 chỗ, đó là $16/100 = 16\,\%$, và với 500 chỗ là 1,6 phần trăm, đúng như đã tìm thấy.
3. $16/(2N) = 0{,}01$ cho $N = 800$. Kiểm tra: $0{,}995^{800}/\mathrm{e}^{-4} = 0{,}990$.
4. Mỗi nguyên tử polonium là một chỗ. Nguồn của họ có nhiều triệu nguyên tử, nên sai số nhỏ hơn một phần triệu.
:::

::: answer exr:cha-m-plus-one
1. Từ 94 và từ 188. 2. Quả đồi đi sang phải, rộng ra và tròn hơn. 3. 0,5 %; cả khối lượng trung bình, hoặc vạch cao nhất.
:::

::: hint exr:cha-m-plus-one
Hãy dùng tỉ số của hai cột kề nhau trong @der:cha-rare trước khi bỏ bớt thứ gì. Với phần cuối: xác suất để cả 500 chỗ đều nhẹ là bao nhiêu?
:::

::: solution exr:cha-m-plus-one
1. Theo @eq:cha-carbon, tỉ số của M+1 và M là $N \times 0{,}010714$. Nó bằng một ở $N = 93{,}3$, nên từ 94 trở lên M+1 thắng. Tỉ số kế tiếp là $\frac{N-1}{2} \times 0{,}010714$, và nó bằng một ở $N = 187{,}7$, vậy là từ 188 trở lên. Các nguyên tố khác thêm phần của mình vào cả hai vạch.
2. Tâm nằm ở $0{,}0106\,N$, và bề rộng tăng theo căn của nó. Ở 50 nguyên tử, các cột có hình dạng của những sự kiện hiếm. Ở 500, với trung bình 5,3, chúng bắt đầu trông giống hình chuông, nhưng vẫn còn nghiêng.
3. $0{,}9894^{500} = 0{,}49\,\%$. Trong 200 phân tử chỉ có một phân tử có khối lượng mà chương trình nêu. Khối lượng trung bình là thứ mà cái cân cảm thấy. Trong phổ, vạch cao nhất ứng với năm nguyên tử ¹³C, và ngay cả vạch này cũng chỉ có 17,5 phần trăm số phân tử. (Số nguyên tử trung bình là 5,3.)
:::

::: answer exr:cha-one-ion
1. $1{,}7\times10^{-17}$ L, 255 nm, 90 hình lập phương. 2. 37, 37 và 26 %. 3. Có. 4. Xem lời giải. 5. $5{,}3\times10^{-17}$ L.
:::

::: hint exr:cha-one-ion
Với câu hỏi kế cuối, hãy nghĩ xem máy đo pH làm gì, và trong bao lâu. Một enzyme ở trong hình lập phương sẽ nhận ra điều gì?
:::

::: solution exr:cha-one-ion
1. $1/(10^{-7}\ \mathrm{mol/L} \times \const[4]{N_A}) = 1{,}66\times10^{-17}\ \mathrm{L} = 1{,}66\times10^{-20}\ \mathrm{m^3}$. Căn bậc ba là $2{,}55\times10^{-7}$ m, hay 255 nm. Tế bào 1,5 fL chứa $1{,}5\times10^{-15}/1{,}66\times10^{-17} = 90$ hình lập phương như thế.
2. $\mathrm{e}^{-1} = 0{,}37$ cho trường hợp trống, cũng ngần ấy cho một ion, và $1 - 2 \times 0{,}368 = 0{,}26$ cho hai ion hay nhiều hơn.
3. Trong 24 lần nhìn có 8 lần trống, 7 lần có một ion và 9 lần có hai hoặc ba ion. Theo dự tính là 8,8; 8,8 và 6,3, mỗi số xê dịch chừng 2,4 hoặc ít hơn. Vậy là khớp. Trung bình là $28/24 = 1{,}17$, và nó phải là $1{,}0 \pm 0{,}2$.
4. Công thức cần một nồng độ, mà một lần nhìn thì không cho nồng độ. Cũng không máy đo nào theo kịp: các ion bị giữ lại rồi thả ra suốt, và một lần đọc là trung bình trong một thời gian dài hay trên nhiều hình lập phương. "pH 7" nói rằng trung bình ấy là một ion cho mỗi hình lập phương. Với một enzyme, nó cho biết bao lâu thì có một ion đi ngang qua. (Trong nước nguyên chất, các ion đến và đi thành cặp, nên các xác suất hơi khác một chút. Trong một chất đệm thì chúng khớp hơn.)
5. $10^{-7{,}5}$ nhỏ hơn 3,16 lần, nên thể tích lớn hơn đúng ngần ấy lần: $5{,}3\times10^{-17}$ L.
:::
