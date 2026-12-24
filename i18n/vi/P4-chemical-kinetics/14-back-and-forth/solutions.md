---
title: Lời giải
source: content/P4-chemical-kinetics/14-back-and-forth/solutions.md
source_hash: 027f3dd8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:what-may-swing
1. B và C. Nhiên liệu trong A cứ leo trở lại gần độ cao cũ, và không có gì trả giá cho việc đó. Năng lượng Gibbs trong D tăng, mà trong bình kín thì điều này bị cấm. Chất ẩn trong B được phép dao động, còn sản phẩm trong C đi lên từng bậc, không bao giờ đi xuống.
2. Màu trở lại, còn hỗn hợp thì không. Nó có ít nhiên liệu và nhiều chất thải hơn một lượt trước. Điểm xuất phát không bao giờ trở lại.
3. Một khoảng cách không đổi. Bể nhận nhiên liệu mới, nên không lượt nào có ít hơn lượt trước.
:::

::: answer chk:a-product-that-helps-itself
1. Ở bình 1. Nhúm sản phẩm dời đoạn dốc đến một thời điểm sớm hơn. Ở bình 2, nó nâng đường cong lên đúng bằng nhúm ấy và không thay đổi gì khác.
2. Một phần mười nghìn, $b_0/a_0 = 10^{-4}$. Thời gian chờ đi theo logarit, nên muốn chờ gấp đôi thì phải lấy bình phương của tỉ số.
3. Công thức nói "không bao giờ": $b$ cứ bằng không, và phải chờ vô hạn. Trong một bình thật, một thứ khác tạo ra chút B đầu tiên: một phản ứng chậm không cần tiếp sức, hoặc một tạp chất. Vì vậy những hỗn hợp như thế bắt đầu vào những lúc mà không ai lặp lại cho đúng được.
:::

::: answer chk:two-equations-of-lotka
1. X, ở dấu P. Đỉnh của Y đến sau đó một phần của lượt, ở Q. Tại đó X đi xuống qua giá trị 1, và nó giảm nhanh.
2. Nó bằng 1. Ở P và R, lượng X quay đầu, nên $\mathrm{d}x/\mathrm{d}t = x(1-y)$ bằng không.
3. Không có gì xảy ra, mãi mãi. Sau một cú đẩy nhỏ, trạng thái đi quanh một vòng nhỏ, với chu kì gần 6,28, và không bao giờ trở về nghỉ.
:::

::: answer chk:a-loop-that-all-ways-reach
1. Hỗn hợp 2. Ở đó, sau một lúc ngắn, hai bản ghi có cùng độ cao và cùng khoảng cách. Ở hỗn hợp 1, mỗi chỗ xuất phát giữ độ cao riêng của nó.
2. Nó phải giảm từ 60 xuống khoảng 1. Việc ấy mất $\ln 60 = 4{,}1$ đơn vị.
3. Chu kì ngắn lại, còn gần một nửa, vì phần chậm chiếm gần hết chu kì. Các cú nhảy vẫn như cũ.
:::

::: answer chk:in-a-dish-and-in-history
1. A với 3: không có bụi, bọt khí và thành bình ấy nữa mà dao động vẫn còn. B với 1: nhiên liệu chỉ giảm. C với 2: hai dụng cụ thuộc hai loại khác nhau không bày cùng một trò.
2. Sau mỗi làn sóng, chất lỏng bị phanh một lúc. Nơi hai làn sóng gặp nhau, trước mặt mỗi bên là chất lỏng đang bị phanh, và không còn gì để khởi động.
3. Chưa. Lắc đĩa thì trộn mất hoa văn, chứ không trộn mất nhiên liệu. Một lúc sau, những đốm mới hiện ra.
:::

## Bài tập

::: answer exr:osc-s-or-not
Phản ứng 1 là tự xúc tác, và phản ứng 2 có bậc một. Chỉ trong phản ứng 1 sản phẩm mới tự tiếp sức cho mình.
:::

::: solution exr:osc-s-or-not
Gọi phần đã phản ứng là $p$. Với một giai đoạn tự xúc tác, $\ln(p/(1-p))$ là đường thẳng, còn với bậc một thì $\ln(1-p)$ là đường thẳng.

| Thời gian, phút | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Phản ứng 1, $\ln(p/(1-p))$ | −2,72 | −1,51 | −0,31 | 0,89 | 2,09 | 3,29 |
| Phản ứng 2, $\ln(1-p)$ | −0,30 | −0,60 | −0,90 | −1,20 | −1,50 | −1,80 |

Cả hai hàng đi từng bước đều nhau. Các độ dốc là 0,60 mỗi phút, tức là $kc_0$, và −0,15 mỗi phút, tức là $-k$. Đi ngược về thời điểm không, phản ứng 1 xuất phát ở −3,9, tức là có sẵn 2 phần trăm sản phẩm. Nếu chỉ có hai điểm đầu của phản ứng 1, bạn không thể quyết định. Chữ S cần cả chiều dài của nó.
:::

::: answer exr:osc-period-of-a-record
5,99 s; lượt ngắn nhất mất 5,8 s, lượt dài nhất 6,4 s; khoảng 100 lượt trong mười phút.
:::

::: solution exr:osc-period-of-a-record
Giữa mười chỗ cắt có chín lượt: $(655{,}0-601{,}1)/9 = 53{,}9/9 = 5{,}99$ s. Các hiệu là 5,8; 6,1; 5,9; 5,9; 6,0; 5,9; 6,0; 5,9 và 6,4 s. Trong 600 s có chỗ cho $600/5{,}99 = 100$ lượt, nếu nhịp giữ nguyên. Nhịp không giữ nguyên hẳn: lần chạy trôi chừng một phần năm trong một khắc.
:::

::: answer exr:osc-which-is-dead
B đã chết, A có chu trình giới hạn, và C là một vòng của Lotka, chỉ gặp trên giấy.
:::

::: solution exr:osc-which-is-dead
Ba hình vẽ có phần đầu giống nhau. A có một hay hai làn sóng khác thường sau cú đẩy, rồi lại là những làn sóng cũ, chỉ dời đi theo thời gian. B là một đường nằm ngang. C có những làn sóng cao hơn cho đến hết. Hãy cẩn thận với chữ "chết": ở một giá trị $f$ gần mép dưới, mô hình của @sec:osc-oregonator có thể nghỉ hoặc dao động, và cú đẩy quyết định. Vậy hãy đẩy B thêm lần nữa, mạnh hơn, trước khi đem chôn nó.
:::

::: answer exr:osc-how-many-rounds
Một hay hai ngày.
:::

::: solution exr:osc-how-many-rounds
Lấy 40 s cho "vài chục giây" và 3000 cho "vài nghìn". Khi đó $3000 \times 40\ \text{s} = 1{,}2\times10^5$ s, còn một ngày có $0{,}86\times10^5$ s. Vậy là 1,4 ngày. Với 20 s và 2000 lượt thì là nửa ngày, còn với 60 s và 5000 lượt thì là ba ngày rưỡi. Để canh chừng thì máy quay giỏi hơn.
:::

::: answer exr:osc-rate-at-the-top
$r_\text{max} = kc_0^2/4$. Khi cả hai lượng tăng gấp đôi, tốc độ lớn nhất tăng gấp bốn, và thời điểm dốc nhất đến sau một nửa thời gian.
:::

::: solution exr:osc-rate-at-the-top
$ab = (\tfrac12c_0+d)(\tfrac12c_0-d) = \tfrac14c_0^2 - d^2$. Bình phương không bao giờ âm, nên tích lớn nhất khi $d = 0$, tức là $a = b$. Khi đó tốc độ là $kc_0^2/4$. Tăng gấp đôi cả hai lượng thì $c_0$ tăng gấp đôi, còn tỉ số $a_0/b_0$ giữ nguyên. Vậy tốc độ lớn nhất tăng $2^2 = 4$ lần, và $t_\mathrm{s} = \ln(a_0/b_0)/(kc_0)$ còn một nửa.
:::

::: answer exr:osc-round-by-hand
Sau 12 đến 13 bước, tức khoảng 6,2 đơn vị: cách giá trị đúng không quá ba phần trăm.
:::

::: solution exr:osc-round-by-hand
Các điểm là (1,50; 1,25), (1,31; 1,44), (1,02; 1,45), (0,79; 1,30), (0,67; 1,09), (0,64; 0,89), (0,68; 0,75), (0,77; 0,66), (0,90; 0,63), (1,07; 0,65), (1,26; 0,73), (1,43; 0,89) và (1,51; 1,12). Lúc xuất phát, $y = 1$ và đang đi lên. Ở bước 12, $y$ là 0,89 và ở bước 13 nó là 1,12, vậy nó đi qua 1 ở khoảng giữa: 12,5 bước, tức 6,2 đơn vị. Máy tính có 6,38, và ta sai không quá 3 phần trăm. Giá trị $x$ thấp nhất là 0,64, còn máy tính tìm được 0,63.
:::

::: answer exr:osc-small-period
63 s.
:::

::: solution exr:osc-small-period
Viết $[\ce{X}] = X_0(1+u)$ và $[\ce{Y}] = Y_0(1+v)$ với $X_0 = k_3/k_2$ và $Y_0 = k_1a/k_2$. Dòng thứ nhất của @eq:osc-lotka thành $\mathrm{d}u/\mathrm{d}t = k_1a\,(1+u) - k_1a\,(1+u)(1+v) = -k_1a\,v$, khi bỏ $uv$ đi. Dòng thứ hai thành $\mathrm{d}v/\mathrm{d}t = k_3u$. Lấy đạo hàm của dòng thứ nhất: $\mathrm{d}^2u/\mathrm{d}t^2 = -k_1a\,k_3\,u$. Đây là một dao động với $\omega = \sqrt{k_1a\,k_3}$ và chu kì $2\pi/\omega$.

Hằng số $k_2$ quyết định các lượng ở điểm nghỉ lớn bao nhiêu. Tính theo các lượng ấy thì nó biến mất. Với các con số đã cho, $\sqrt{0{,}20\times0{,}050} = 0{,}10$ mỗi giây, và chu kì là 63 s.
:::

::: answer exr:osc-two-loops
Bản ghi 1 là vòng Q với chu kì 8,1, và bản ghi 2 là vòng P với 6,4.
:::

::: solution exr:osc-two-loops
Giá trị $x$ cao nhất của vòng Q là 4, và bản ghi 1 có các đỉnh ở 4. Vòng P đi từ 0,63 đến 1,5, đúng như bản ghi 2. Muốn có chu kì thì đo qua vài lượt: bản ghi 1 có các đỉnh ở 0 và ở 16,1, vậy 8,05 cho một lượt. Bản ghi 2 có chúng ở 0 và 19,1, vậy 6,4.

Bản ghi của $y$ cho vòng Q có các đỉnh cao như thế, 4, vì hai phương trình giống nhau đối với $x$ và $y$. Mỗi đỉnh đứng sau đỉnh của $x$ một chút, nơi $x$ đi xuống qua 1. Giữa các đỉnh, $y$ gần bằng không suốt một lúc lâu, và ở đó $x$ bắt đầu tăng.
:::

::: answer exr:osc-sixth-run
Từ 4,6 đến 6,8 s. Con số 5,0 s không nói gì về giọt ấy.
:::

::: solution exr:osc-sixth-run
Trung bình là 5,66 s và độ lệch chuẩn là 0,36 s, với bốn bậc tự do. Một lần chạy mới tự nó đã phân tán, và trung bình của năm lần cũng không chắc, nên nửa bề rộng là $2{,}776\times0{,}362\times\sqrt{1+1/5} = 1{,}1$ s. Khoảng ấy là từ 4,6 đến 6,8 s, và 5,0 s nằm trong đó. Nó cách trung bình 1,8 độ lệch chuẩn, và chuyện ấy vẫn xảy ra.

Tiếp theo: vài bình đo có giọt ấy và vài bình không có, trong cùng một ngày, theo thứ tự do một đồng xu quyết định, và những bình không có thì nhận cùng một lượng chất lỏng thường. Trong một lần chạy có nhiều lượt, nhưng chúng vẫn chỉ là một lần chạy. Một nghìn lượt của một bình không thay được bình thứ hai.
:::

::: answer exr:osc-wave-against-spreading
0,35 mm trong một phút và 1,1 mm trong mười phút. Để đi 5 cm nó cần khoảng hai tuần.
:::

::: solution exr:osc-wave-against-spreading
$\sqrt{2\times10^{-9}\times60} = 3{,}5\times10^{-4}$ m, và với 600 s thì là $1{,}1\times10^{-3}$ m. Với 5 cm, hãy đảo lại: $t = L^2/(2D) = 0{,}0025/(2\times10^{-9}) = 1{,}25\times10^6$ s, tức 14 ngày. Làn sóng đi hết quãng ấy trong mười phút.

Sự lan toả càng xa càng chậm, vì độ dốc cứ thoải dần. Làn sóng thì chỉ phải lan qua một mặt trước mỏng. Ở đó chất tiếp sức tự làm mới mình, và mặt trước mỏng kế tiếp lại xuất phát với đủ sức.
:::

::: answer exr:osc-fed-tank
$b = a_0 - \varphi/k$. Khi $\varphi > ka_0$, tất cả B bị cuốn trôi.
:::

::: solution exr:osc-fed-tank
B do phản ứng làm ra và bị dòng chảy mang đi: $\mathrm{d}b/\mathrm{d}t = k\,a\,b - \varphi\,b = b\,(ka-\varphi)$. Nó bằng không khi $b = 0$ hoặc khi $a = \varphi/k$. Trong trường hợp thứ hai, $b = a_0 - \varphi/k$. Số này chỉ dương khi $\varphi < ka_0$. Dòng chảy nhanh hơn thế thì mang B đi nhanh hơn mức B tự làm ra mình, và chỉ còn lại câu trả lời rỗng.

Trong một dòng sông, một loài tảo nhỏ cứ một ngày lại tăng gấp đôi thì chỉ ở lại được nơi nước cần hơn chừng một ngày rưỡi để chảy qua, vì $1/\ln 2 = 1{,}4$. Trong bếp cũng có chuyện ấy: một hũ men làm bánh mì sống được nếu bạn không lấy ra nhiều hơn phần nó kịp mọc lại.
:::

::: answer exr:osc-how-far-from-rest
9,2 $RT$, tức 23 kJ/mol. Giữa đỉnh và chỗ thấp có 0,74 $RT$, tức 1,8 kJ/mol.
:::

::: solution exr:osc-how-far-from-rest
$\Delta\mu = RT\ln(0{,}01/1{,}0\times10^{-6}) = RT\ln 10^4 = 9{,}2\,RT$. Với $RT$ = 2,48 kJ/mol thì đây là 22,8 kJ/mol. Riêng làn sóng có $\ln(0{,}021/0{,}010) = 0{,}74$, tức 1,8 kJ/mol. Dao động chỉ là một gợn sóng nhỏ, ở rất cao so với mặt đất.
:::

::: answer exr:osc-letter-of-an-editor
Không có một lá thư đúng duy nhất. Thư nên gọi tên các điều nghi ngờ, là bụi hay bọt khí, dụng cụ, và nguyên lí thứ hai, và đề nghị một phép thử cho mỗi điều.
:::

::: solution exr:osc-letter-of-an-editor
Đây là một lá thư dùng được: "Quan sát của ông là điều mới đối với chúng tôi, và chúng tôi muốn in nó. Người đọc sẽ nghĩ đến ba điều. Dao động có còn không khi chất lỏng được lọc và bình được thay? Ông có thấy nó bằng một phương pháp thứ hai, chẳng hạn một điện cực, không? Lượng chất đầu có chỉ giảm không? Nếu ông trả lời được các câu này thì bây giờ chưa cần lời giải thích nào. Xin ông nói thẳng rằng ông chưa có. Và xin ông tả công việc của mình sao cho người khác làm lại được." Điều cốt yếu là câu ở giữa: một sự thật có thể được in mà chưa có lí do.
:::

::: hint exr:osc-mean-over-a-loop
Chia phương trình thứ hai cho $y$. Khi đó vế trái là đạo hàm của một logarit. Sau trọn một lượt, logarit ấy thay đổi bao nhiêu?
:::

::: answer exr:osc-mean-over-a-loop
Trung bình của $x$ là 1, nên lượng trung bình của X là $k_3/k_2$ và không thay đổi. Lượng trung bình của Y tăng mười phần trăm.
:::

::: solution exr:osc-mean-over-a-loop
$\frac{1}{y}\frac{\mathrm{d}y}{\mathrm{d}t} = \frac{\mathrm{d}\ln y}{\mathrm{d}t} = x - 1$. Lấy tích phân qua một chu kì $T$. Sau trọn một lượt, $y$ có lại giá trị cũ, nên vế trái cho không: $\int_0^T (x-1)\,\mathrm{d}t = 0$, và trung bình của $x$ là 1. Phương trình thứ nhất cho điều tương tự với $y$.

Với các hằng số, giá trị trung bình là các lượng ở điểm nghỉ, $k_3/k_2$ cho X và $k_1a/k_2$ cho Y. Thêm cỏ cho thỏ thì được thêm *cáo*, không được thêm thỏ. Phần lớn mọi người ngạc nhiên vì điều đó. Thỏ có sinh ra nhanh hơn, nhưng cáo ăn hết phần thêm.
:::

::: hint exr:osc-one-cannot-swing
Một dao động phải đi qua cùng một giá trị $x$ cả lúc đi lên lẫn lúc đi xuống.
:::

::: answer exr:osc-one-cannot-swing
Tại một giá trị $x$, tốc độ $F(x)$ chỉ có một dấu, nên $x$ luôn đi qua đó theo cùng một chiều.
:::

::: solution exr:osc-one-cannot-swing
Giả sử $x$ đi lên rồi sau đó đi xuống. Khi ấy có một giá trị $x_1$ mà nó đi qua lúc đi lên, với $F(x_1) \ge 0$, và đi qua lần nữa lúc đi xuống, với $F(x_1) \le 0$. Cả hai chỉ có thể cùng đúng khi $F(x_1) = 0$. Điều này phải đúng cho mọi giá trị nằm giữa chỗ thấp và chỗ cao. Nhưng ở đâu $F$ bằng không thì ở đó $x$ không chuyển động, vậy nó chưa bao giờ đi qua. Đó là một mâu thuẫn, và $x$ chỉ tăng, chỉ giảm hoặc đứng yên.

Với hai chất ẩn, tốc độ của $x$ là $F(x, y)$. Ở cùng một $x$, giá trị $y$ lúc đi lên và lúc đi xuống có thể khác nhau, nên dấu có thể khác nhau. Khi có sự trễ, tốc độ tuỳ vào giá trị $x$ của một lúc trước, và một lần nữa cùng một $x$ có thể có hai tốc độ. Vậy dao động cần một con số thứ hai biết ghi nhớ.
:::

::: hint exr:osc-edges-of-f
Ở điểm nghỉ, $z = x$. Khi $f < 1$, điểm nghỉ có $x \approx 1-f$, lớn hơn $q$ nhiều. Khi $f > 1$, nó cũng nhỏ cỡ $q$: hãy đặt $x = q\,s$ rồi tìm $s$.
:::

::: answer exr:osc-edges-of-f
Với $\varepsilon$ = 0,04, hai mép là 0,52 và 2,35. Khi $\varepsilon$ rất nhỏ, chúng là $\tfrac12$ và $1+\sqrt2$.
:::

::: solution exr:osc-edges-of-f
*Đạo hàm.* $\frac{\partial}{\partial x}\frac{x-q}{x+q} = \frac{2q}{(x+q)^2}$. Vậy dấu ngoặc cho $1 - 2x - f z\,\frac{2q}{(x+q)^2}$, với $z = x$ ở điểm nghỉ.

*Mép dưới.* Với $x \gg q$, điểm nghỉ thoả $x(1-x) = fx$, nên $x = 1-f$. Số hạng cuối rất nhỏ. Còn lại $1 - 2(1-f) = 2f-1$, và điều kiện là $2f - 1 > \varepsilon$. Với 0,04 thì đó là $f > 0{,}52$.

*Mép trên.* Đặt $x = qs$. Khi đó $x(1-x) \approx x$, và điểm nghỉ thoả $1 = f\,\frac{s-1}{s+1}$, nên $s = \frac{f+1}{f-1}$ và $s+1 = \frac{2f}{f-1}$. Số hạng cuối là $\frac{2fs}{(s+1)^2} = \frac{2f(f+1)(f-1)}{4f^2} = \frac{f^2-1}{2f}$, còn $2x$ thì rất nhỏ. Điều kiện là $1 - \frac{f^2-1}{2f} > \varepsilon$. Với 0,04, nó cho $f^2 - 1{,}92f - 1 < 0$, nên $f < 0{,}96 + \sqrt{0{,}96^2+1} = 2{,}35$.

*So sánh.* Hai mép chính xác cho $q$ của chúng ta là 0,523 và 2,338, khác không quá một phần trăm. Khi $\varepsilon \to 0$, mép dưới tiến đến $\tfrac12$, và mép trên là nghiệm của $f^2 - 2f - 1 = 0$, nên $f = 1+\sqrt2 = 2{,}41$.
:::

::: hint exr:osc-what-next
Hãy lập một bảng có ba hàng cho ba ý và một cột cho mỗi thứ mà bạn đo được: nhiệt độ, lượng nhiên liệu, một điện cực thứ hai. Điền vào đó điều mỗi ý dự báo.
:::

::: answer exr:osc-what-next
Một điện cực thứ hai còn mới nhận hoặc loại ngay một ý. Nhiệt độ quyết định ý thứ hai. Với nhiên liệu, bạn phải theo dõi lượng của nó.
:::

::: solution exr:osc-what-next
| Ý | Nhiệt kế | Điện cực mới cạnh điện cực cũ | Nhiên liệu |
| --- | --- | --- | --- |
| Nhiên liệu sắp hết | đứng yên | đỉnh như ở điện cực cũ | ít |
| Bình đo nguội đi | giảm | đỉnh như ở điện cực cũ | vẫn nhiều |
| Điện cực bị bẩn | đứng yên | đỉnh cao hơn ở điện cực cũ | vẫn nhiều |

Một điện cực bẩn có thể làm các đỉnh thấp xuống, nhưng không thể làm các lượt dài ra, vì chất lỏng không biết điện cực đang làm gì. Vậy ý thứ ba chỉ giải thích được một nửa những gì bạn thấy, và ngay bây giờ bạn đã có thể nghi ngờ nó. Nếu chỉ được chọn một thứ, hãy chọn nhiệt độ: nó rẻ, không làm phiền bình đo, và tách được hai ý còn lại. Nếu nhiệt độ đứng yên thì ý về sự nguội đi bị loại, còn nhiên liệu thì vẫn chưa bị chứng minh là có tội. "Phù hợp với" là mấy chữ nên có trong bản báo cáo.
:::
