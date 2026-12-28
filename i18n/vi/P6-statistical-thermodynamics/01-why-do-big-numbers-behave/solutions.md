---
title: Lời giải
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/solutions.md
source_hash: 0640e8cf
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:thr-more-ways
Thứ tự là B, D, A, C. Ở B, cả năm vật ở một trạng thái: 1 cách. D có 4 và 1: 5 cách. A có 3 và 2: 10 cách. C có 2, 2 và 1: $5!/(2!\,2!\,1!) = 30$ cách.
:::

::: answer chk:thr-how-wide
Với 400 mảnh giấy, tỉ lệ có độ rộng $1/(2\sqrt{400}) = 2{,}5\,\%$. Đó là đường cong B, nó giảm còn 0,61 chiều cao ở 47,5 % và 52,5 %. Đường rộng nhất, A, có 5 %, ứng với 100 mảnh. Đường hẹp nhất, C, có 1,25 %, ứng với 1600 mảnh. Số mảnh giấy nhiều gấp bốn thì đường cong hẹp đi một nửa.
:::

::: answer chk:thr-add-or-multiply
Cả cặp có $\mathrm{e}^{20}\times\mathrm{e}^{30} = \mathrm{e}^{50}$ cách, nên entropy của cặp là $50\,k$. Hộp thứ ba nhân số cách với 1 và cộng $\ln 1 = 0$ vào entropy. Không có gì thay đổi. Một mẫu chỉ có một cách thì không có entropy, và đó là định luật thứ ba, nói bằng ngôn ngữ của phép đếm (@law:why-third-law).
:::

::: answer chk:thr-three-parts
Trước có một chỗ thì nay mỗi nguyên tử có ba, nên số cách của hai nguyên tử tăng $3^2 = 9$ lần. Một mol được thêm $R\ln3 = 9{,}13$ J/(K mol). Nếu chỉ bỏ vách thứ nhất thì được thêm $R\ln2 = 5{,}76$ J/(K mol). Sau này bỏ nốt vách thứ hai, chỗ tăng gấp rưỡi, và thêm $R\ln\tfrac32 = 3{,}37$ nữa. Tổng lại là 9,13. Entropy không nhớ bạn đã làm trong mấy bước.
:::

::: answer chk:thr-which-has-entropy
Mỗi bức ảnh cho thấy một cách, và cả hai cách có cùng một xác suất, $2^{-100}$. Riêng một cách thì không có entropy. Nếu quy tắc là "50 mảnh có chấm nằm trên", thì cả hai bức ảnh tuân theo cùng một quy tắc, với cùng số cách, $1{,}0\times10^{29}$. Nếu người ấy muốn nói đến quy tắc "không theo hình nào", thì trước hết phải nói thế nào là một hình. Khi ấy mới đếm được, và sẽ thấy số cách không theo hình nào nhiều hơn hẳn số cách có hình. Entropy thuộc về quy tắc ấy, không thuộc về bức ảnh.
:::

## Những bước đầu tiên

::: solution exr:thr-nine-or-ten
*(a)* 3 và 6, 4 và 5, 5 và 4, 6 và 3. Đó là 4 cách trong 36, nên xác suất là 0,111.

*(b)* Nếu con thứ ba ra 1 thì hai con kia phải cho 8, và chồng ấy có 5 ô. Nếu ra 2 thì chúng phải cho 7 (6 cách), ra 3 thì cho 6 (5 cách), ra 4 thì cho 5 (4 cách), ra 5 thì cho 4 (3 cách), ra 6 thì cho 3 (2 cách). Tổng là 25 cách trong 216, nên xác suất là 0,116.

*(c)* Với ba con xúc xắc, nhưng chỉ hơn chút ít: 0,116 so với 0,111. Trong cả hai trường hợp, các con xúc xắc có đánh dấu.
:::

::: solution exr:thr-birthdays
Trung bình là 15, với độ phân tán $\tfrac12\sqrt{30} = 2{,}7$. Ở đây ta coi hai nửa năm dễ gặp như nhau, và điều đó gần đúng. Con số 19 lệch 1,5 độ rộng. Nó, hoặc một số lớn hơn, gặp ở 10 % các lớp như thế, nên không có gì đáng ngạc nhiên. Con số 25 lệch 3,7 độ rộng, và khoảng 6000 lớp mới gặp một lần. Khi ấy hãy tìm một lí do. Có thể lớp đã được xếp theo tuổi.
:::

::: solution exr:thr-four-hundred
*(a)* Số chấm có độ lệch chuẩn $\tfrac12\sqrt{400} = 10$, còn tỉ lệ có $10/400 = 2{,}5\,\%$.

*(b)* Giữa 190 và 210.

*(c)* 1600. Muốn rộng bằng một nửa thì cần số mảnh giấy nhiều gấp bốn.
:::

::: solution exr:thr-two-boards
*(a)* Hình A: 6 nguyên tử ở nửa trái. Hình B: 4 nguyên tử.

*(b)* Đặt 6 nguyên tử vào 8 chỗ bên trái, và 2 nguyên tử vào 8 chỗ bên phải: $28\times28 = 784$ cách. Với 4 và 4 thì là $70\times70 = 4900$ cách. (Ở đây hai nguyên tử không bao giờ ở chung một chỗ, và ta chỉ đếm những chỗ nào có nguyên tử.)

*(c)* Mỗi hình là một cách, và hai hình có cùng một xác suất. Theo nghĩa này thì bạn ấy sai. Còn *số chỉ* "bên trái có 4" có xác suất gấp 6,25 lần số chỉ "bên trái có 6", vì số hình thuộc về nó nhiều gấp 6,25 lần. Theo nghĩa này thì bạn ấy đúng.
:::

## Hai ý cùng một lúc

::: solution exr:thr-four-shares
*(a)* $-(\tfrac12\ln\tfrac12 + \tfrac14\ln\tfrac14 + 2\times\tfrac18\ln\tfrac18) = 1{,}213$. Tính theo $\ln2$ thì là $\tfrac12\times1 + \tfrac14\times2 + \tfrac14\times3 = 1{,}75$. Trung bình bạn cần 1,75 câu hỏi loại "có hay không" để tìm ra trạng thái của một vật. Trước hết hỏi "trạng thái 1 phải không?", rồi "trạng thái 2 phải không?", rồi "trạng thái 3 phải không?".

*(b)* $W = 8!/(4!\,2!\,1!\,1!) = 840$ và $\ln W = 6{,}73$. Công thức cho $8\times1{,}213 = 9{,}70$, cao hơn 44 %.

*(c)* $800\times1{,}213 = 970{,}4$. Bây giờ chỉ còn cao hơn 1,0 %.
:::

::: solution exr:thr-two-throws
*(a)* $\sigma^2 = \tfrac14N_1 + \tfrac14N_2$, nên $\sigma = \tfrac12\sqrt{N_1 + N_2}$.

*(b)* Hai bên như nhau, và buộc phải thế. Không mảnh giấy nào biết nó rơi từ tay ai.

*(c)* Vẫn là $\tfrac12\sqrt{N_1 + N_2}$. Độ phân tán không có dấu, nên cả với một hiệu, các bình phương cũng *cộng* với nhau. Vì thế hiệu của hai số đếm lớn rất kém chắc chắn: trung bình thì nhỏ đi, mà độ phân tán thì vẫn đó.
:::

::: solution exr:thr-mixing
*(a)* Ở cùng nhiệt độ và áp suất, thể tích tỉ lệ với số mol. Helium có phần $x_1$ của bình và bây giờ có cả bình, nên chỗ của nó tăng $1/x_1$ lần. Với argon thì là $1/x_2$.

*(b)* Theo @eq:thr-expansion, phần tăng thêm là $n_1R\ln(1/x_1) + n_2R\ln(1/x_2)$. Với $n_1 = x_1$ và $n_2 = x_2$, tính bằng mol, thì đó là $-R(x_1\ln x_1 + x_2\ln x_2)$ cho một mol hỗn hợp.

*(c)* $-8{,}314\times(0{,}8\ln0{,}8 + 0{,}2\ln0{,}2) = 4{,}16$ J/(K mol).

*(d)* Lấy $N$ chỗ và hỏi những chỗ nào có helium. Đó là một phân bố với các tỉ lệ $x_1$ và $x_2$, và @eq:thr-shares đếm số cách của nó.

*(e)* Phép tính cho cùng một phần tăng thêm khi cả hai bên là helium. Nhưng bỏ tấm vách giữa hai chất khí như nhau thì không có gì xảy ra, và bạn nghĩ kết quả sẽ là số không. Các nguyên tử đã được đếm như thể có đánh dấu. Chương 4 xoá các dấu ấy đi.
:::

::: solution exr:thr-election
*(a)* $\tfrac12\sqrt{1000} = 15{,}8$ người, tức là 1,6 %.

*(b)* $20/15{,}8 = 1{,}3$ độ rộng. Riêng ngẫu nhiên cũng làm ra một độ lệch như thế trong một trên chín cuộc thăm dò, nên đó không phải là một đa số rõ ràng. "Chúng tôi không biết được" mới là dòng tít trung thực.

*(c)* Hai độ rộng là $1/\sqrt N = 0{,}02$, nên $N = 2500$.

*(d)* Không. Những người đứng trước cửa sở xây dựng có thể không giống cả thành phố. Hỏi nhiều người hơn chỉ làm kết quả hẹp lại quanh một giá trị sai.
:::

::: solution exr:thr-quarter-minute
*(a)* Tổng là 150, nên trung bình là 7,5. Phương sai là 7,55.

*(b)* Tỉ số là 1,01. Với 20 khoảng, nó có thể lệch chừng $\sqrt{2/20} = 0{,}32$. Ngẫu nhiên thuần tuý rất khớp, nhưng 20 khoảng thì không thể cho thấy một sai khác nhỏ.

*(c)* Độ phân tán là căn của trung bình, nên độ phân tán tương đối là $1/\sqrt{\text{trung bình}}$. Nó giảm từ 52 % xuống 37 %, tức là $\sqrt2$ lần.
:::

::: solution exr:thr-ink
*(a)* C là hình đầu, B là hình cuối. Các hạt xuất phát ở cùng một chỗ rồi lan ra.

*(b)* Ba ngọn đồi có cùng diện tích. Đồi của C cao và hẹp, đồi của A thấp hơn và rộng hơn, còn đồi của B thì bẹt.

*(c)* Số bước sang phải có độ phân tán $\tfrac12\sqrt M$ (@eq:thr-width). Vị trí là hai lần con số ấy trừ đi một số cố định, nên độ phân tán của nó là $\sqrt M$. Đó là 5, 10 và 20 bước. Thời gian gấp bốn chỉ cho độ rộng gấp đôi.

*(d)* Không. Hạt nào cũng sang trái nhiều bằng sang phải. Số hạt rời chỗ giữa nhiều hơn số hạt quay về, vì ở đó có nhiều hạt hơn.
:::

::: solution exr:thr-ten-atoms
*(a)* $(\tfrac12)^{10} = 1/1024$, khoảng một lần trong một nghìn lần nhìn.

*(b)* $10^{-6}\ \mathrm{m}/(400\ \mathrm{m/s}) = 2{,}5$ ns.

*(c)* Khoảng $1024\times2{,}5$ ns, tức là 2,6 µs. Trong một giây, chuyện ấy xảy ra gần 400 000 lần. Với 100 nguyên tử, bạn đợi $2^{100}\times2{,}5$ ns, tức là $10^{14}$ năm. (Ước lượng này coi các nguyên tử không cảm thấy nhau.)
:::

## Cho một buổi tối dài

::: hint exr:thr-neighbours
Ở câu (a), một mảnh giấy đổi từ "không có chấm" sang "có chấm": dùng @eq:thr-one-move. Ở câu (b), viết $W(510)/W(500)$ thành mười bước như thế, rồi lấy logarit của từng bước. Ở câu (c), dải ba độ rộng về mỗi phía hơi hẹp cho 99,9 %; hãy lấy 3,3 độ rộng.
:::

::: answer exr:thr-neighbours
*(a)* Khi có 500 chấm thì có 500 mảnh không có chấm. Một mảnh trong số đó chuyển sang nhóm 500 mảnh có chấm, và @eq:thr-one-move cho $500/(500+1)$.

*(b)* Bước từ $500+j$ đến $501+j$ có thừa số $(500-j)/(501+j)$. Logarit của nó gần bằng $-(2j+1)/500$. Hãy cộng các logarit này với $j = 0$ đến 9: tổng của $2j+1$ là $10^2 = 100$, nên logarit là $-100/500 = -0{,}2$. So với @eq:thr-price: $2N\delta^2 = 2\times1000\times0{,}01^2 = 0{,}2$.

*(c)* Một độ rộng là 15,8, và 3,3 độ rộng là 52. Vậy bạn cần khoảng 52 cách chia ở mỗi phía cộng với cách ở giữa, tất cả là 105.

*(d)* Khoảng một phần mười tất cả các cách chia. Với $10^{22}$ phân tử, một độ rộng là $5\times10^{10}$, và 3,3 độ rộng về mỗi phía là $3{,}3\times10^{11}$ cách chia. Đó là $3\times10^{-11}$ của tất cả các cách chia.
:::

::: hint exr:thr-tenth-percent
Một chuyện hiếm có số trung bình $m$ thì có độ phân tán $\sqrt m$. Muốn đổi một luỹ thừa của $\mathrm{e}$ thành một luỹ thừa của mười, hãy chia số mũ cho 2,303.
:::

::: answer exr:thr-tenth-percent
*(a)* $\sqrt{2{,}4\times10^{19}} = 4{,}9\times10^9$ phân tử.

*(b)* 0,1 % là $2{,}4\times10^{16}$ phân tử, tức là $4{,}9\times10^6$ độ rộng.

*(c)* $z^2/2 = 1{,}2\times10^{13}$, nên xác suất vào khoảng $10^{-5\times10^{12}}$. Riêng số mũ đã có mười ba chữ số.

*(d)* Một phần ba số lần nhìn nằm ngoài một độ rộng. Vậy một độ rộng phải là 0,1 %, và $1/\sqrt N = 0{,}001$ cho $N = 10^6$. Khi ấy hình lập phương có $10^6/(2{,}4\times10^{19}) = 4{,}2\times10^{-14}$ cm³ và cạnh 0,35 µm.
:::

::: hint exr:thr-red-beads
Bảy hạt trắng thành hàng có sáu khe ở giữa và mỗi đầu một chỗ trống. Ở câu (c), hãy nhìn hạt cuối cùng: nó trắng hoặc đỏ. Khi ấy hạt đứng trước nó phải thế nào?
:::

::: answer exr:thr-red-beads
*(a)* Bảy hạt trắng để lại 8 chỗ, và mỗi chỗ nhận nhiều nhất một hạt đỏ. Vậy có $\binom83 = 56$ hàng. Nếu không có quy tắc thì có $\binom{10}{3} = 120$.

*(b)* $N - r$ hạt trắng để lại $N - r + 1$ chỗ, và $r$ chỗ trong số đó nhận một hạt đỏ.

*(c)* Nếu hạt cuối màu trắng thì các hạt còn lại là một hàng được phép bất kì có $N-1$ hạt. Nếu nó màu đỏ thì hạt trước nó màu trắng, và phần còn lại là một hàng được phép bất kì có $N-2$ hạt. Từ $F_1 = 2$ và $F_2 = 3$, bạn được 5, 8, 13, 21, 34, 55, 89 và $F_{10} = 144$.

*(d)* $\ln1024/10 - \ln144/10 = 0{,}693 - 0{,}497 = 0{,}196$. Quy tắc làm mất 0,196 $k$ cho mỗi hạt. Với một hàng dài thì là 0,212 $k$. Quy tắc giữa hai hạt cạnh nhau là loại tương tác đơn giản nhất, và Chương 11 và 13 có thêm những quy tắc như thế.
:::

::: hint exr:thr-bag
Độ phân tán của một lần tung là $\tfrac12\sqrt{30}$, và trung bình của 20 lần tung lệch chừng con số ấy chia cho $\sqrt{20}$. Ở câu (c), hãy nhân xác suất của 30 mảnh giấy với nhau.
:::

::: answer exr:thr-bag
*(a)* Trung bình là 18,0. Với các mảnh giấy cân đối, trung bình của 20 lần tung lệch chừng $2{,}74/\sqrt{20} = 0{,}61$, nên khoảng cách 3,0 là 4,9 lần độ phân tán của nó. Cái túi không cân đối.

*(b)* $p = 360/600 = 0{,}60$, với sai số $\sqrt{0{,}6\times0{,}4/600} = 0{,}02$.

*(c)* Không. Một cách có $k$ chấm có xác suất $0{,}6^k\,0{,}4^{30-k}$. Cách nào nhiều chấm hơn thì dễ gặp hơn. Mọi cách có *cùng* $k$ vẫn có xác suất bằng nhau.

*(d)* Xác suất của nó là $0{,}6^{30} = 2\times10^{-7}$, và chỉ một cách có 30 chấm. Có $1{,}6\times10^8$ cách có 15 chấm và $8{,}6\times10^7$ cách có 18 chấm. Mỗi cách trong số ấy khó gặp hơn, nhưng chúng nhiều quá. Cách dễ gặp nhất không phải là phân bố có xác suất lớn nhất. Ở Chương 2, chuyện này xảy ra với các phân tử: mức thấp nhất là mức dễ gặp nhất, vậy mà phần lớn mẫu lại ở chỗ khác.
:::
