---
title: Hai chuỗi, một hình dạng
source: content/B1-biochemistry/12-nucleic-acids/02-two-chains-one-shape.md
source_hash: 9631c410
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1953, người ta đã biết các bộ phận, nhưng chưa ai biết chúng nằm thế nào. Trên bàn có hai manh mối. Một đến từ việc đếm các base, và một đến từ hình chữ thập của các vết. Mỗi manh mối nói một điều mà cái kia không nói được. Chúng ta bắt đầu từ các base, vì bạn vẽ được chúng.

## Cặp nào cũng rộng như nhau {#sec:dna-one-width}

Một chuỗi mười chữ phải mang được mười chữ bất kì, nếu không nó chẳng ghi được một lời nhắn nào. Nhưng base lớn và base nhỏ cần chỗ rộng khác nhau. Nếu hai chuỗi chạy song song ở một khoảng cách cố định, thì chỉ có một kiểu cặp là đúng: *một base lớn với một base nhỏ*.

::: figure fig:dna-two-pairs {fig=b1-12-two-pairs-one-width width=1}
Hai cặp, vẽ trong cùng một khung. A giữ T bằng hai liên kết hydrogen, và G giữ C bằng ba. Các liên kết với đường, ở phía dưới bên trái và bên phải, nằm đúng cùng chỗ trong cả hai cặp.
:::

::: figure fig:dna-wrong-pairs {fig=b1-12-wrong-pairs width=1}
Ba cặp không vừa khung. Hai base lớn thì quá rộng. Hai base nhỏ thì không với tới nhau. A với C có bề rộng đúng, nhưng ở chỗ đánh dấu, hai nguyên tử chìa ra cùng một thứ.
:::

Kích thước là phép thử thứ nhất, và mép là phép thử thứ hai. Một base lớn có thể gặp C hoặc T. Hãy nhìn các mép trong @fig:dna-two-pairs. A chìa ra *cho, nhận*, còn T chìa ra *nhận, cho*. Chúng khớp nhau như phích cắm với ổ cắm. G chìa ra *nhận, cho, cho*, còn C chìa ra *cho, nhận, nhận*. Chúng cũng khớp, lại có thêm một chỗ nữa. Nhưng A với C thì đặt một nguyên tử hydrogen trước một nguyên tử hydrogen, và một cặp electron tự do trước một cặp khác (@fig:dna-wrong-pairs).

::: definition def:dna-base-pair (Cặp base) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **cặp base** là hai base phẳng nằm cạnh nhau, giữ nhau bằng liên kết hydrogen: A với T (hoặc U) bằng hai liên kết, và G với C bằng ba. Hai mạch của một chuỗi kép như thế *bổ sung* cho nhau: mỗi chữ của mạch này cho biết chữ của mạch kia.
:::

::: example ex:dna-one-width (Bề rộng của mười hai cặp)
**Các cặp trong một chuỗi xoắn có thật có rộng bằng nhau không?** *Mục 1BNA của Protein Data Bank có các nguyên tử của một chuỗi kép mười hai cặp, lấy từ một tinh thể [@drew1981]. Ta đo từ carbon 1′ của một phân tử đường đến carbon 1′ của phân tử đường ghép đôi với nó.*

*Các con số.* Mười hai bề rộng đi từ 10,2 đến 10,9 Å, trung bình 10,6 Å. Cặp thứ nhất, C với G, rộng 10,7 Å, và cặp thứ năm, A với T, rộng 10,4 Å.

*Chúng nói gì?* Cặp hẹp nhất và cặp rộng nhất chênh nhau 0,7 Å, bằng nửa độ dài của một liên kết C-C. Hai base lớn cạnh nhau sẽ cần thêm khoảng 2 Å, còn hai base nhỏ sẽ để lại một khe hở cũng cỡ ấy.

*Kiểm tra bằng các liên kết hydrogen.* Trong cả mười hai cặp, hai nguyên tử nitrogen ở giữa cách nhau từ 2,70 đến 3,09 Å. Đó là độ dài thường gặp của một liên kết hydrogen giữa hai nguyên tử nitrogen.
:::

Vậy cái thang có các bậc dài bằng nhau, và sau bất kì chữ nào cũng có thể là bất kì chữ nào khác. Đây là bí mật thứ nhất của phân tử. *Hình dạng không phụ thuộc vào lời nhắn.*

## Những phần bằng nhau {#sec:dna-equal-shares}

Quy tắc ghép cặp nói lên một điều có thể thử mà không cần bức hình nào. Hãy cắt toàn bộ DNA của một sinh vật thành từng chữ, rồi đếm.

::: theorem thm:dna-equal-shares (Những phần bằng nhau) {lean="none: một phép đếm cặp, dài một vạch"}
Trong một chuỗi gồm các cặp base, số A bằng số T, và số G bằng số C.
:::

::: proof
Mỗi A của mạch này đứng trước một T của mạch kia, và mỗi T đứng trước một A. Vậy mỗi A thuộc về đúng một cặp có một T, và không T nào còn thừa. Với G và C cũng thế.
:::

::: figure fig:dna-shares {fig=b1-12-shares-of-four-bases width=1}
Phần của bốn base trong sáu loại DNA. Ở năm hàng đầu, A và T gần bằng nhau, G và C cũng vậy. Virus ở hàng cuối phá quy tắc. Số liệu từ một bài báo năm 1952, theo như một bách khoa toàn thư ghi lại.
:::

Erwin Chargaff và nhóm của ông đã đếm trước khi có ai biết về các cặp. Trong DNA của người, họ thấy 29,3 phần trăm A và 30,0 phần trăm T, 20,7 phần trăm G và 20,0 phần trăm C [@wikipediachargaff2026]. Ở lúa mì, nấm men và ngô, hai con số của một cặp cũng gần nhau như thế. Còn phần của G cùng với C thì không giống nhau ở mọi sinh vật. Một loài vi khuẩn sống trong ruột có 51,7 phần trăm, còn nấm men bánh mì có 35,8 phần trăm. Vậy những phần bằng nhau không phải do một chuỗi buồn tẻ cứ lặp đi lặp lại bốn chữ.

Hàng cuối của @fig:dna-shares có 24,0 phần trăm A và 31,2 phần trăm T. Đó là một virus nhỏ chỉ tấn công vi khuẩn. DNA của nó chỉ có *một* mạch, nên không có gì bắt các phần phải bằng nhau. Quy tắc có một ngoại lệ, và chính ngoại lệ cho thấy quy tắc từ đâu mà ra.

## Hai mạch chạy ngược chiều nhau {#sec:dna-opposite}

Hãy nhìn lại một cặp, lần này kèm cả đường. Nếu một mạch đi xuống trang giấy từ 5′ đến 3′, thì mạch kia đi *lên* từ 5′ đến 3′. Chỉ khi ấy hai base mới chìa đúng mép cho nhau. Vậy mạch ghép đôi được viết ngược lại. Mạch ghép đôi của 5′-CGTTGA-3′ là 5′-TCAACG-3′. Hãy viết nó theo hai bước: trước hết viết chữ ghép đôi dưới mỗi chữ, rồi đọc hàng dưới từ phải sang trái.

::: figure fig:dna-dodecamer {fig=b1-12-dodecamer-in-space interactive=dodecamer-in-space width=1}
Chuỗi xoắn 1BNA với mười hai cặp của nó. Hai dải đi qua các nguyên tử phosphorus, và mỗi thanh ngang là một cặp, từ phân tử đường này đến phân tử đường kia. Hãy xoay nó: từ một phía bạn nhìn vào rãnh rộng, và từ phía kia nhìn vào rãnh hẹp.
:::

Bây giờ hãy dựng nó lên. Xếp các cặp phẳng chồng lên nhau. Một base phẳng không có gì giữ nước ở hai mặt, nên cặp tiếp theo phải nằm sát, cách 3,4 Å, bằng bề dày của một vòng phẳng. Nhưng các mối nối giữa những phân tử đường lại dài hơn thế. Trong 1BNA, các nguyên tử phosphorus của một mạch cách nhau 6,2 đến 7,1 Å. Một cái thang có các bậc cách nhau 3,4 Å, mà thanh dọc dài 6,7 Å cho mỗi bậc, thì thừa thanh dọc. Một thanh dọc quá dài thì làm gì? *Nó đi vòng quanh.* Mỗi cặp xoay đi một chút so với cặp bên dưới, trung bình 36° trong 1BNA. Sau mười cặp, thanh dọc đã đi hết một vòng.

::: figure fig:dna-grooves {fig=b1-12-grooves-from-above width=1}
Một cặp của 1BNA nhìn dọc theo trục. Hai phân tử đường không nằm ở hai đầu của một đường thẳng đi qua trục. Vì thế đường vòng từ phân tử này sang phân tử kia thì ngắn ở một phía và dài ở phía còn lại. Khi xoắn thành cái vít, phía ngắn trở thành rãnh hẹp.
:::

Hai liên kết với đường rời khỏi cặp ở cùng một phía, như @fig:dna-two-pairs và @fig:dna-grooves cho thấy. Vì thế hai thanh dọc không chia cái vít thành hai nửa bằng nhau. Dọc theo trục, một rãnh rộng 22 Å, đó là *rãnh rộng*, còn rãnh kia rộng 12 Å, đó là *rãnh hẹp* [@wikipediadnahelix2026]. Cộng lại được 34 Å, đúng một vòng. Ở đáy mỗi rãnh là mép của các base. Một protein đi tìm một từ trong DNA thường thò vào rãnh rộng, vì ở đó nó nhìn được nhiều hơn của các chữ.

Hình dạng này, hai mạch quấn quanh một trục với các cặp phẳng ở bên trong, là **chuỗi xoắn kép**. Nó xoắn phải, giống một cái vít gỗ thường và giống xoắn α ở Chương 4. Các thanh ở phía trước đi từ dưới bên trái lên trên bên phải. Xoay trang giấy cách nào cũng không đổi được điều đó.

## Một cái vít tạo ra hình chữ thập {#sec:dna-photo}

Bây giờ đến các vết. Tia X là ánh sáng, ở đây có bước sóng 0,154 nm. Mỗi phosphate của sợi gửi một ít ánh sáng đi mọi hướng. Ở phần lớn tấm phim, các sóng nhỏ triệt tiêu lẫn nhau. Vết chỉ hiện ra ở nơi mọi sóng tới cùng nhịp. Bạn đã biết điều này từ các lớp của một tinh thể (@law:brg-bragg). Một cái vít cần thêm ba bước nữa.

*Các vạch.* Sau mỗi vòng trọn, tức là một độ cao $P$, cái vít trông lại y như cũ. Hãy lấy hai phosphate đứng trên dưới nhau đúng một vòng. Với ánh sáng rời cả hai theo góc $\mu$ hướng lên, ánh sáng từ phosphate dưới phải đi xa hơn, thêm $P\sin\mu$. Hai sóng cùng nhịp khi đoạn này là một số nguyên bước sóng:

$$ P\sin\mu = n\lambda, \qquad n = 0, 1, 2, \dots $$ {#eq:dna-lines}

Vậy các vết nằm trên những vạch ngang, mỗi $n$ một vạch. Vòng xoắn càng *cao* thì các vạch càng *sát* nhau.

*Hình chữ thập.* Hãy nhìn một cái lò xo từ bên cạnh. Bạn thấy những đoạn nghiêng theo hai hướng, một hướng là các đoạn phía trước, một hướng là các đoạn phía sau. Mỗi họ đoạn song song gửi ánh sáng của mình theo hướng vuông góc với chính nó. Hai họ tạo ra hai hàng vết, và hai hàng ấy cắt nhau.

*Vết đậm.* Giữa hai vòng xoắn có mười phosphate trên mỗi mạch, cứ một bậc cao $h$ lại có một phosphate. Vạch $n = 10$ có $10\lambda = P\sin\mu$, và điều đó cũng là $\lambda = h\sin\mu$. Ở đấy cả mười bậc cũng cùng nhịp, cùng với các base phẳng. Vì thế vạch của *bậc* thì đậm.

::: example ex:dna-photo (Vòng xoắn và bậc đọc từ tấm phim)
**Trên một tấm phim đặt cách sợi 100 mm, vạch thứ nhất nằm cao hơn chỗ giữa 4,5 mm, và có một vết đậm cao hơn chỗ giữa 50,8 mm. Vòng xoắn và bậc cao bao nhiêu?** *Bước sóng là 0,154 nm. Các độ cao được tính riêng cho trang này.*

*Các góc.* Một độ cao $y$ trên phim ứng với $\tan\mu = y/100$ mm. Với vạch thứ nhất, $\mu = 2{,}58°$, và với vết đậm, $\mu = 26{,}9°$.

*Vòng xoắn.* $P = \lambda/\sin\mu = 0{,}154/0{,}0450 = 3{,}4$ nm.

*Bậc.* Vết đậm là vết thứ nhất của các bậc, nên $h = \lambda/\sin\mu = 0{,}154/0{,}4529 = 0{,}34$ nm.

*Đếm.* $P/h = 10$: mười bậc làm thành một vòng, và vết đậm nằm ở vạch thứ mười. *Kiểm tra.* Nếu cái vít có tám bậc trong một vòng, vết đậm sẽ nằm ở vạch thứ tám.
:::

::: figure fig:dna-spots {fig=b1-12-spots-from-a-screw interactive=spots-from-a-screw width=1}
Bên trái là một cái vít, bên phải là các vết tính ra từ nó. Vết đậm là ánh sáng của các base phẳng, mỗi bậc một base, còn các vết khác là ánh sáng của hai mạch. Trên màn hình, bạn thay đổi độ cao của một bậc và số bậc trong một vòng. Vòng cao hơn làm các vạch xích lại gần nhau, còn vết đậm vẫn ở vạch mang số bằng số bậc.
:::

*Vạch bị thiếu.* Còn vạch bốn thì sao? Muốn hiểu vạch này phải có *hai* mạch. Mạch thứ hai cũng là cái vít ấy, dời lên một đoạn bằng rãnh hẹp. Đó là 12 trong 34 Å, hơn một phần ba vòng một chút. Trên vạch $n$, ánh sáng của mạch thứ hai trễ $n$ lần phần sóng ấy. Với $n = 4$ và độ dời ba phần tám vòng, ta được $4 \times 3/8 = 1{,}5$ sóng. Dư nửa sóng nghĩa là đỉnh gặp đáy. Hai mạch triệt tiêu nhau, và vạch ấy trống. Vậy khoảng trống trong hình nói hai điều: *có hai mạch, và chúng không lệch nhau đúng nửa vòng.*

Đó là câu trả lời cho câu hỏi ở trang đầu. Nhưng hãy để ý điều mà các vết không nói. Chúng cho vòng xoắn, bậc và hai mạch. Chúng không cho thấy một cặp base nào. Các cặp đến từ những mô hình bằng giấy, từ hình dạng đã biết của các base và từ những phần bằng nhau. Một bức ảnh và một phép đếm, cùng nhau, đã làm nên cấu trúc này.

Trong nước, cái vít hơi lỏng hơn trong sợi, với 10,4 đến 10,5 cặp trong một vòng [@wikipediadnahelix2026]. Trong chương này, mỗi khi tính chiều dài và số vòng, ta lấy 10,5 cặp cho một vòng, mỗi cặp cao 0,332 nm, và bề rộng 2 nm.

::: check chk:dna-other-strand
@fig:dna-other-strand có một mạch tám chữ và bốn mạch, từ A đến D, muốn được ghép đôi với nó. Tất cả đều viết từ 5′ đến 3′.

1. Mạch nào vừa? Hãy để ý hai đầu.
2. Mạch A, đúng như in ở đó, có chữ đúng dưới mỗi chữ của mạch thứ nhất. Vì sao nó không vừa?
3. Có một mạch sẽ vừa nếu đổi một chữ của nó. Mạch nào, và chữ nào?
4. Bao nhiêu liên kết hydrogen giữ cặp mạch đúng?
5. Mạch thứ nhất có hai A và một T. Điều này có phá quy tắc những phần bằng nhau không?
:::

::: figure fig:dna-other-strand {fig=b1-12-check-other-strand width=1}
Cho @chk:dna-other-strand. Mạch này do chúng tôi tự đặt ra.
:::
