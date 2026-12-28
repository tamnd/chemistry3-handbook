---
title: Lời giải
source: content/Q2-computational-chemistry/04-finding-the-minimum/solutions.md
source_hash: "c0d4b177"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:min-forces
1. Dọc theo $y$, đi lên. Độ dốc nhỏ hơn không, nên năng lượng giảm khi nguyên tử đi về phía $y$ lớn hơn.
2. Các tổng phải bằng không theo từng trục, nên nguyên tử thứ ba có (−0,02; −0,02; 0,00).
3. Methanol có sáu nguyên tử và 18 độ dốc. Bằng hiệu số thì đó là 36 năng lượng.
4. Liên kết quá ngắn: hai nguyên tử đẩy nhau ra dọc theo liên kết. Liên kết quá dài: chúng kéo nhau lại. Góc quá lớn: hai nguyên tử hydrogen đi lại gần nhau, vuông góc với liên kết của mình.
:::

::: answer chk:min-downhill
1. Bước là $(+0{,}020;\ -0{,}005)$: sang phải và hơi xuống trên bản đồ.
2. Độ cao tăng nhanh nhất dọc theo chính độ dốc, $(-20;\ 5)$. Nó không tăng theo hướng vuông góc với độ dốc, ví dụ dọc theo $(5;\ 20)$.
3. $1/500 = 0{,}002$ đưa bạn đến đó trong một bước. Từ $2/500 = 0{,}004$ trở lên, bạn không bao giờ đến nơi.
4. A có 0,0004: sau bốn bước nó ở đường đáy của thung lũng và ở lại đó. B có 0,0001 và cần khoảng hai mươi bước cho cùng quãng đường. C có 0,0006 và đung đưa mãi mãi.
:::

::: answer chk:min-learned
1. Độ dốc thay đổi $4 - (-12) = 16$ trên quãng đường $3 - 1 = 2$, nên $b = 8$. Từ chỗ 3, đáy nằm cách $4/8 = 0{,}5$ về bên trái, tức là ở 2,5.
2. Vì nó đòi một độ dốc bằng không, và trên một sống núi thì chỗ gần nhất như thế là đỉnh. Sợi dây cương thứ nhất ngăn nó lại: chương trình nhìn vào các độ cong và lật ngược cái xấu.
3. Không biết gì. Theo hướng $y$, cô vẫn chỉ có phỏng đoán đầu tiên của mình.
4. Một lần tính cho một bước cần một năng lượng và một độ dốc, tức là bốn đơn vị. Thừa số cố định cần $160 \times 4 = 640$. Chuyến đi biết học cần $9 \times 4 = 36$, và phép thử năng lượng đã nằm sẵn trong đó, vì đằng nào cũng cần năng lượng ở chỗ mới cho độ dốc tiếp theo.
:::

::: answer chk:min-names
1. Propane là một cái cây gồm mười một nguyên tử, nên nó có mười liên kết. Mỗi nguyên tử trong ba nguyên tử carbon cho sáu góc, tổng cộng 18. Mỗi liên kết $\ce{C-C}$ cho $3 \times 3$ độ xoắn, tổng cộng 18. Đó là 46 cái tên cho $3 \times 11 - 6 = 27$ số tự do.
2. Một bước dọc theo $x$ là một sự pha trộn. Với nguyên tử này nó có thể là kéo giãn, với nguyên tử bên cạnh lại là xoắn. Trước khi tính, không ai nói được nó có cứng hay không.
3. Ammonia có $12 - 6 = 6$ số tự do. Ba nguyên tử của carbon dioxide nằm trên một đường thẳng, nên chỉ bớt đi 5 và còn lại 4. Butane có $42 - 6 = 36$.
4. Không cái nào. Nếu cả hai đã đứng yên với cùng những cái mốc và ở cùng một năng lượng thì chúng là cùng một hình dạng. Các toạ độ thay đổi đường đi chứ không thay đổi điểm cuối.
:::

::: answer chk:min-is-it
1. A và C. B có một con số dưới không, nên nó là một con đèo chứ không phải cực tiểu. D chỉ có năm con số, mà ammonia cần $3 \times 4 - 6 = 6$. Thiếu một số, nên danh sách chưa chứng minh được gì.
2. Điểm kết thúc có thể là một con đèo gần như phẳng, và một cú đẩy nhỏ sẽ dẫn xuống dưới. Hoặc hướng ấy là một độ xoắn mềm, và các độ dốc lúc dừng chưa đủ nhỏ để có một độ cong sạch. Hãy đặt các mốc chặt hơn, đi lại, và xem con số ấy có còn không.
3. Nó không có phép quay thứ ba. Nếu bạn quay một phân tử thẳng quanh chính trục của nó thì không hạt nhân nào dời chỗ. Vậy còn lại thêm một hướng cho hình dạng.
4. "Một chỗ xuất phát đối xứng thì cứ đối xứng mãi. Nếu hình dạng thật kém đối xứng hơn, anh sẽ không bao giờ thấy nó. Hãy đẩy các nguyên tử một chút trước khi bắt đầu, hoặc tính các số sóng ở điểm kết thúc." Anh ấy có thể đỡ mất thời gian mà mất luôn câu trả lời.
:::

::: answer chk:min-whose
1. Không ai cả. Butane có một thung lũng dạng thẳng và hai thung lũng dạng gập, và mỗi người bạn đã tìm được một trong số đó.
2. Phương pháp, bộ hàm, và chữ "cực tiểu" cùng phép thử của nó. Câu ấy cũng không nói đó là độ dài nào.
3. Vì phía ngoài của thung lũng mềm hơn. Các hạt nhân ở đó lâu hơn, và trung bình nằm xa hơn về phía ngoài so với điểm thấp nhất.
4. Ví dụ một chỗ gần (0,2; 0,3), sát con đèo thấp. Hãy xuất phát ở đó ba lần với những thay đổi nhỏ, hoặc với một quy tắc khác cho bước đi, và xem điểm kết thúc có như nhau không.
:::

## Những bước đầu tiên

::: solution exr:min-one-step
*(a)* Ngược với độ dốc: sang trái và xuống trên bản đồ.

*(b)* $x = 0{,}500 - 0{,}0002 \times 164{,}2 = 0{,}467$ và $y = 0{,}500 - 0{,}0002 \times 138{,}9 = 0{,}472$.

*(c)* Độ giảm bằng thừa số nhân bình phương của độ dốc: $0{,}0002 \times (164{,}2^2 + 138{,}9^2) = 0{,}0002 \times 46\,250 = 9{,}25$. Chương trình cho 8,65. Trên đường đi, mặt đất bớt dốc dần.

*(d)* Vuông góc với độ dốc, dọc theo $(138{,}9;\ -164{,}2)$ hoặc ngược lại. Đó là hướng của đường cùng độ cao.
:::

::: solution exr:min-count-directions
*(a)* Mỗi nguyên tử có ba toạ độ, có $N$ nguyên tử, và sáu chuyển động không làm đổi hình dạng: ba phép dời của cả phân tử và ba phép quay.

*(b)* 3, 4 (nó thẳng), 9, 21 và 33.

*(c)* Hai nguyên tử luôn nằm trên một đường thẳng, nên $3 \times 2 - 5 = 1$. Đó là độ dài liên kết.

*(d)* Cặp này có sáu nguyên tử và $18 - 6 = 12$ số tự do. Mỗi phân tử mang theo ba. Sáu số kia nói phân tử thứ hai đứng ở đâu và quay thế nào, nhìn từ phân tử thứ nhất. Sáu số này là những số mềm.
:::

::: solution exr:min-which-walk
*(a)* Chuyến 1 nhìn dọc theo đường thẳng. Nó đi cho đến khi đất lại lên, rồi nó rẽ, và vì thế nó chạy qua chạy lại ngang thung lũng. Chuyến 2 biết học. Nó có ít điểm nhất, nó đi những bước dài, và sau vài bước đầu nó đi theo thung lũng. Chuyến 3 có thừa số cố định. Các điểm của nó nằm ngày càng sát nhau, vì chỗ bằng phẳng cho một bước ngắn.

*(b)* Chuyến biết học. Ở điểm kết thúc, bảng độ cong của nó đúng đến một phần trăm. Hai chuyến kia chỉ biết độ dốc cuối cùng của mình.

*(c)* Bước đi có thể leo lên con đèo, như trong @fig:min-newton-wrong. Newton không có dây cương thì đi tìm một độ dốc bằng không và không hỏi chỗ ấy cao hay thấp.
:::

::: solution exr:min-price-by-differences
*(a)* $2 \times 3 \times 13 = 78$.

*(b)* Bằng hiệu số: $79 \times 40 = 3160$ s, tức là 53 phút. Bằng độ dốc của chương trình: 80 giây.

*(c)* 22 giờ so với 33 phút.

*(d)* Hai độ dốc cho mỗi toạ độ trong 39 toạ độ, mỗi lần kèm theo năng lượng của nó: $78 \times 80 = 6240$ s, tức là 104 phút. Phép thử tốn gấp ba lần chuyến đi. Một chương trình biết công thức cho các độ cong thì nhanh hơn, nhưng phép thử vẫn đắt.
:::

## Hai ý tưởng, hoặc một đồ thị

::: solution exr:min-best-factor
*(a)* Khoảng cách dọc theo mỗi hướng được nhân với $1 - tb$. Nó co lại nếu $-1 < 1 - tb < 1$, tức là $0 < tb < 2$. Độ cong lớn nhất phá vỡ điều này trước tiên, nên $t < 2/b_2$.

*(b)* $1 - tb_1 = -(1 - tb_2)$ cho $2 = t(b_1 + b_2)$.

*(c)* Thay vào: $1 - 2b_1/(b_1 + b_2) = (b_2 - b_1)/(b_1 + b_2)$.

*(d)* Thung lũng bên trái: $3658/4478 = 0{,}817$. Từ $0{,}817^n = 1/1000$ suy ra $n = 6{,}908/0{,}202 = 34$ bước. Phân tử: $299/301 = 0{,}99336$, và $n = 6{,}908/0{,}00667 = 1036$ bước. Mỗi bước ấy là một phép tính đầy đủ.

*Nhìn lại.* Đây là điều tốt nhất mà một thừa số cố định làm được, và bạn phải biết trước các độ cong thì mới chọn được nó.
:::

::: solution exr:min-bottom-between
*(a)* Quãng đường là $2/52{,}918 = 0{,}03779$ bohr. Vậy $b = (0{,}01523 + 0{,}00773)/0{,}03779 = 0{,}608\,E_\mathrm{h}/\mathrm{bohr}^2$.

*(b)* Từ 94 pm, quãng đường là $0{,}00773/0{,}608 = 0{,}0127$ bohr, tức là 0,67 pm. Đáy nằm ở 94,67 pm, còn trên đường cong nó nằm ở 94,64 pm.

*(c)* Hai chỗ nằm gần nhau hơn. Giữa chúng, độ cong của đường cong thay đổi ít hơn, nên parabol khớp tốt hơn.

*(d)* $b = 0{,}0573/0{,}18897 = 0{,}303$, và đường quay về từ 100 pm là $0{,}0527/0{,}303 = 0{,}174$ bohr, tức là 9,2 pm. Như thế được 90,8 pm, ở phía bên kia của đáy. Ở xa, đường cong cong ít hơn, nên người đi bộ tin rằng mình ở trong một cái bát mềm và nhảy quá xa. Đó là điều phân tử nước đã làm ở bước thứ hai của nó (@sec:min-when-to-stop).
:::

::: solution exr:min-flat-ammonia
*(a)* Bốn nguyên tử, không nằm trên một đường thẳng: $12 - 6 = 6$. Đếm đúng. Một con số có dấu trừ, nên đó không phải là cực tiểu.

*(b)* Có những cặp chuyển động chỉ khác nhau ở một phép quay của phân tử. Chuyện này xảy ra khi hình dạng có một trục bậc ba. Ba nguyên tử hydrogen vẫn như nhau.

*(c)* Nguyên tử nitrogen đi lên và ba nguyên tử hydrogen đi xuống, hoặc ngược lại. Cái ô cụp lại.

*(d)* Dời các nguyên tử một chút theo chuyển động này rồi đi lại. Lên và xuống cho hai cực tiểu. Chúng là cùng một hình chóp, một lần đỉnh ở trên và một lần đỉnh ở dưới.

*(e)* Ammonia phẳng. Từ đó đất chỉ đổ xuống theo một hướng, về mỗi phía là một thung lũng. Từ nước thẳng, đất đổ xuống theo hai hướng, nên về mặt này nó là một cái đỉnh, và đường từ dạng gập này sang dạng gập kia không đi qua nó như qua một con đèo. Chương 5 nói về những điểm kết thúc có đúng một dấu trừ.
:::

::: solution exr:min-walk-in-feet
*(a)* Thung lũng của cô trông y như vậy trên giấy của cô, nhưng trục có những con số khác. Độ cao thay đổi cùng một lượng trên một số đơn vị ít hơn. Vì thế độ dốc của cô có con số lớn hơn, $g' = q\,g$.

*(b)* Bước của cô theo đơn vị của cô là $s' = -0{,}5\,q\,g$. Tính bằng bohr, đó là $q\,s' = -0{,}5\,q^2 g$. Bước của bạn là $-0{,}5\,g$.

*(c)* Độ cong của cô là $b' = q^2 b$. Vậy $s' = -g'/b' = -g/(q\,b)$, và tính bằng bohr thì đó là $-g/b$.

*(d)* Khi ấy mỗi toạ độ có đơn vị riêng, và một thừa số $t$ chung cho độ dài và góc thì vô nghĩa. Một chuyến đi dọc theo độ dốc phụ thuộc vào đơn vị. Bước của Newton thì không, vì độ cong mang theo đơn vị. Một độ cong học được cũng làm được như vậy sau vài bước, nếu phỏng đoán đầu tiên được làm riêng cho từng loại toạ độ.
:::

::: solution exr:min-does-not-settle
*(a)* Cả hai mốc cho độ dốc đều đã đạt, độ dốc trung bình (1,2 so với 3,0) và độ dốc lớn nhất (3,8 so với 4,5). Thay đổi của năng lượng thì chưa (7,4 so với 1,0). Hai mốc cho bước đi cũng chưa đạt: 0,9 pm so với 0,12 pm, và 3,1 pm so với 0,18 pm.

*(b)* Nó đung đưa giữa hai nhóm chỗ và không đến gần hơn. Trong @fig:min-to-and-fro, một chuyến đi với thừa số lớn cũng nhảy qua nhảy lại như thế.

*(c)* Hướng ấy mềm, và bước đi nhảy từ bên này sang bên kia của thung lũng phẳng. Hoặc chính năng lượng run rẩy, vì chương trình tính electron làm việc với một lưới điểm hoặc với một cái mốc lỏng của riêng nó. Khi ấy độ dốc không khớp hẳn với năng lượng.

*(d)* Cô đúng nếu cô chỉ cần năng lượng đến 0,1 kJ/mol, và nếu không có hướng mềm nào quan trọng cho câu hỏi của cô. Cô phải tính các số sóng. Ở một chỗ không bằng phẳng, những số thấp nhất có thể ra dưới không, và khi ấy cô chẳng biết được gì.

*(e)* Ví dụ: bắt đầu lại từ cấu trúc cuối cùng, để chương trình bỏ phỏng đoán cũ của nó về các độ cong. Lấy một lưới điểm mịn hơn và một cái mốc chặt hơn cho electron. Chỉ cho phép những bước nhỏ hơn. Tính các độ cong thật một lần rồi đi tiếp từ đó.
:::

::: solution exr:min-names-of-a-ring
*(a)* 6 liên kết $\ce{C-C}$ và 12 liên kết $\ce{C-H}$ là 18 độ dài. Sáu nguyên tử carbon, mỗi nguyên tử 6 góc, là 36. Sáu liên kết $\ce{C-C}$, mỗi liên kết $3 \times 3$ độ xoắn, là 54. Tổng cộng có 108 cái tên.

*(b)* $3 \times 18 - 6 = 48$.

*(c)* Trong một mạch, hai nửa được tự do. Trong một vòng, chúng nối với nhau lần thứ hai ở phía bên kia. Nếu bạn xoay một liên kết thì các đầu vẫn phải gặp nhau, nên những góc và độ xoắn khác phải theo.

*(d)* Không có hình dạng nào như thế. Nó phải tìm hình dạng có thật khớp nhất với những thay đổi mong muốn, và việc này cần vài vòng thử. Phần lớn chương trình làm điều đó mà không nói một lời.
:::

## Ba sao

::: hint exr:min-newton-on-a-ridge
Xét riêng $x$ và $y$. Với (d), hãy so $1/(\lambda + b)$ với $1/\lambda$.
:::

::: solution exr:min-newton-on-a-ridge
*(a)* Các độ dốc là $-ax$ và $by$, còn các độ cong là $-a$ và $b$. Bước là $s_x = -(-ax)/(-a) = -x$ và $s_y = -y$. Nó kết thúc ở $(0, 0)$, tức là con đèo, từ mọi chỗ xuất phát.

*(b)* $s_x = ax/a = +x$ và $s_y = -y$. Dọc theo $x$, khoảng cách đến sống núi tăng gấp đôi, và đó là xuống dốc. Dọc theo $y$, nó đi đến đáy. Hãy so với phân tử nước thẳng, có độ gập tăng gấp đôi ở mỗi bước.

*(c)* Dọc theo $x$, bước là $ax/(\lambda - a)$. Nó dẫn ra xa sống núi chỉ khi $\lambda > a$. Dọc theo $y$, nó là $-by/(\lambda + b)$, và đi xuống dốc với mọi $\lambda \geq 0$.

*(d)* Khi ấy mọi độ cong gần bằng $\lambda$, và $\mathbf s = -\mathbf g/\lambda$. Đó là bước dọc theo độ dốc, với thừa số nhỏ $t = 1/\lambda$. Vậy $\lambda$ dẫn từ bước táo bạo sang bước cẩn thận.

*(e)* Không. Ở $x = 0$, độ dốc theo $x$ bằng không, và ở đó cả hai bước đều bằng không. Bạn cần một cú đẩy.
:::

::: hint exr:min-mean-error
Sai số là giá trị tính trừ giá trị đo. Với (c), hãy xếp các liên kết thành loại có nguyên tử hydrogen và loại không có.
:::

::: solution exr:min-mean-error
*(a)* Bảy sai số kia có trung bình −1,7 pm. Vậy bạn báo trước $120{,}75 - 1{,}70 = \qty{119.05}{pm}$. Lần chạy cho 115,17, và bạn lệch 3,9 pm.

*(b)* Không có $\ce{H2}$ thì trung bình là −2,4 pm. Bạn báo trước $74{,}14 - 2{,}41 = \qty{71.74}{pm}$, và lần chạy cho 73,51. Bạn lệch 1,8 pm, chỉ bằng một nửa, và lệch về phía kia.

*(c)* Các liên kết có nguyên tử hydrogen có sai số từ −0,4 đến −1,6, trung bình −0,9 pm. Các liên kết giữa hai nguyên tử nặng hơn có −2,5 đến −5,6, trung bình −3,5 pm. Một liên kết gồm nhiều cặp electron thì khó đối với một định thức, và ở đây cả bốn liên kết của nhóm thứ hai đều là liên kết đôi hoặc ba. Vậy loại nguyên tử và số cặp bị trộn lẫn trong danh sách này. Bạn không nói được cái nào trong hai cái tạo ra các nhóm. Một liên kết đơn giữa hai nguyên tử nặng hơn, như trong $\ce{F2}$ hay $\ce{C2H6}$, sẽ cho bạn biết.

*(d)* "Sau khi hiệu chỉnh, một liên kết không có trong bảng vẫn lệch 1,8 pm trong một phép thử và 3,9 pm trong một phép thử khác. Hãy chờ đợi một sai số vài pm, và nhiều hơn với một liên kết thuộc loại không có trong bảng."

*(e)* Với B3LYP, trung bình của bảy liên kết kia là 0,1 pm cho $\ce{O2}$ và 0,0 cho $\ce{H2}$. Các độ lệch là 0,4 và 0,3 pm. Chúng nhỏ vì phương pháp tốt, chứ không phải vì số trung bình giúp được: hiệu chỉnh bằng số không thì chẳng thay đổi gì. Các nhóm của (c) thì có ích ở đây. Có hydrogen thì trung bình là +0,4 pm, không có thì −0,4 pm.
:::

::: hint exr:min-ridge-start
Đặt một tấm gương trên đường ấy. Ảnh của cả tình huống phải trông thế nào?
:::

::: solution exr:min-ridge-start
*(a)* Chỉ dọc theo đường ấy. Một mũi tên có một phần hướng sang trái sẽ có ảnh trong gương với một phần hướng sang phải, mà ở một chỗ thì chỉ có một lực.

*(b)* Mọi điều người đi bộ biết, tất cả độ cao và độ dốc cho đến lúc này, là ảnh trong gương của chính nó. Một quy tắc đối xử với trái và phải như nhau chỉ có thể cho một bước là ảnh trong gương của chính nó. Một bước như thế nằm trên đường ấy.

*(c)* Từ việc làm tròn. Máy tính giữ khoảng 16 chữ số, và chữ số cuối cùng không đối xứng. Trên một sống núi, sai số nhỏ ấy lớn lên sau mỗi bước, khoảng gấp đôi với phân tử nước của chúng ta. Sau 50 lần gấp đôi, $10^{-16}$ đã thành 0,1. Phía nào thì tuỳ thứ tự của các phép cộng, nên trên cùng một máy tính với cùng một chương trình, thường lần nào cũng vẫn là phía ấy.

*(d)* "Hai thung lũng là ảnh trong gương của nhau và có cùng độ cao. Anh đã đo thói quen của máy tính mình." Phép thử: lật ngược chỗ xuất phát rồi chạy lại.
:::

::: hint exr:min-floppy-stop
Gần $\varphi = 0$ thì $1 - \cos 3\varphi \approx 9\varphi^2/2$. Và 100 pm là 1,8897 bohr.
:::

::: solution exr:min-floppy-stop
*(a)* $E \approx \tfrac12 \times \tfrac92 B\varphi^2$, nên độ cong là $4{,}5\,B = \qty{54}{kJ/mol}$ trên mỗi radian bình phương, tức là $54/2625{,}5 = 0{,}02057\,E_\mathrm{h}$. Một radian là một cung dài 1,8897 bohr, nên
$$ b = \frac{\qty{0.02057}{}}{\qty{1.8897}{}^2} = \qty{0.00576}{}\,E_\mathrm{h}/\mathrm{bohr}^2. $$

*(b)* $0{,}00045/0{,}00576 = 0{,}0781$ bohr, tức là $0{,}0781/1{,}8897 = 0{,}0413$ rad hay 2,4°. Năng lượng còn lại là $0{,}00045^2/(2 \times 0{,}00576) = 1{,}76 \times 10^{-5}\,E_\mathrm{h}$ hay 0,05 kJ/mol. Bạn không cần bận tâm.

*(c)* Độ cong nhỏ hơn 24 lần, 0,00024. Quy tắc cho $0{,}00045/0{,}00024 = 1{,}9$ bohr hay 57°, và điều đó vô lí. Parabol không còn tốt nữa. Độ dốc lớn nhất của độ xoắn này là $\tfrac32 B = \qty{0.75}{kJ/mol}$ trên mỗi radian, hay 0,00015 $E_\mathrm{h}$/bohr. Nó nằm dưới cái mốc *ở khắp nơi*. Chương trình có thể dừng ở bất kì góc nào.

*(d)* 1° là 0,01745 rad hay 0,033 bohr, và $0{,}033 \times 0{,}00024 = 8 \times 10^{-6}\,E_\mathrm{h}$/bohr. Số này nhỏ hơn cái mốc thông thường khoảng 50 lần.

*Nhìn lại.* Với một độ xoắn mềm như thế, đằng nào thì ở nhiệt độ phòng mọi góc cũng đều mở, nên hỏi về một góc là hỏi sai.
:::

::: hint exr:min-methods-paragraph
Đi qua chương này theo thứ tự của nó: xuất phát, đi, dừng, thử, phương pháp.
:::

::: solution exr:min-methods-paragraph
*(a)* Chỗ xuất phát: một hình vẽ phẳng thì đối xứng, và một chỗ xuất phát chỉ tìm được một thung lũng. Lúc dừng: "hội tụ" đến những cái mốc nào? Phép thử: các tần số dùng một phương pháp và một bộ hàm khác với chuyến đi, nên ở đó các độ dốc không bằng không. Hình dạng thứ hai: mốc lỏng ở một vế và mốc thông thường ở vế kia là trái với quy tắc của Chương 1: hai vế phải tính theo cùng một cách. Cũng có thể hỏi cấu dạng thứ hai được tìm ra thế nào, và có cấu dạng thứ ba không.

*(b)* Chỗ xuất phát và các mốc có thể làm đổi hình dạng, hoặc năng lượng của nó. Các tần số bằng một phương pháp khác thì làm hỏng phần chứng minh.

*(c)* Ví dụ: "Chúng tôi dựng năm chỗ xuất phát của phân tử (tự nghĩ ra) và tối ưu hoá từng cái bằng B3LYP-D4/def2-TZVP đến độ dốc lớn nhất 0,000015 $E_\mathrm{h}$/bohr. Chúng kết thúc ở hai hình dạng khác nhau. Ở cả hai điểm kết thúc, chúng tôi tính mọi số sóng bằng cùng phương pháp và cùng bộ hàm. Không số nào dưới không, và các số thấp nhất là 41 và 38 cm⁻¹ (tự nghĩ ra). Năng lượng của cả hai hình dạng lấy từ các chuyến đi này."
:::
