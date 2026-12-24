---
title: Lời giải
source: content/F1-mathematics-for-chemists/07-rate-equations/solutions.md
source_hash: 3628433b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-rule-for-the-slope
1. Độ dốc ở đâu cũng như nhau, nên đó là những đường thẳng đi xuống. $k$ có đơn vị của vế trái, mol/(L min). Đây là phản ứng bậc không.
2. Mỗi bước nhân với $1 - 2 \times 0{,}1154 = 0{,}769$. Ba bước cho $100 \times 0{,}769^3 = 45{,}5$. Thế là quá ít: trong mỗi bước, bạn giữ nguyên độ dốc lớn ở đầu bước, còn độ dốc thật thì thoải dần.
3. Nó chứa thời gian chứ không chứa độ cao, như trong $\mathrm{d}c/\mathrm{d}t = a\,t$. Khi ấy, đẩy một đường cong lên hay xuống thì vẫn được một nghiệm. Chương 5 nói về những phương trình như thế.
4. Vế phải bằng không khi $c = r_0/k = 0{,}6/0{,}2 = \qty{3}{mol/L}$. Tại $c = 0$ độ dốc là $+0{,}6$ mol/(L h), nên đường cong đi lên, về phía 3 mol/L.
5. Độ dốc là $-65\,k\,\mathrm{e}^{-kt}$. Hiệu $T - 20$ là $65\,\mathrm{e}^{-kt}$, và $-k$ nhân với nó thì cũng ra như vậy. Tại $t = 0$ hàm số cho 85 °C, đúng là tách trà.
:::

::: answer chk:first-order
1. $\mathrm{d}c/c^2 = -k\,\mathrm{d}t$ và $\mathrm{d}c/c = -k\,t\,\mathrm{d}t$. Phương trình thứ ba thì không tách được: không phép chia nào tách $r_0$ và $k\,t\,c$ thành một thừa số chỉ có $c$ và một thừa số chỉ có $t$.
2. Lúc đầu nó cho $\ln c = 0$, tức là $c = 1$ chứ không phải 2,0 mol/L. Còn thiếu hằng số. Có hằng số rồi thì dòng ấy là $\ln (c/c_0) = -kt$, và ở đó logarit cũng nhận được một con số không có đơn vị.
3. Mỗi 10 phút để lại phần 0,80. Sau ba lần còn $0{,}80^3 = 0{,}512$, nên đã dùng hết 48,8 phần trăm.
4. Theo @eq:req-time, sau $\ln(100/30)/k = 1{,}204/0{,}1154 = \qty{10.4}{h}$, vào khoảng 6 giờ 25 phút tối. Hai người không bao giờ có lượng bằng nhau. Cả hai lượng giảm theo cùng một thừa số, nên tỉ số mãi mãi là 100 trên 30.
5. Sự khác nhau đến từ cả diện tích dưới đường $k$, chứ không từ $k$ ở lúc đang xét. Chừng nào $k$ còn cao hơn giá trị của hai giờ đầu thì diện tích còn vượt xa thêm. Số đo lúc 390 min ghi 16 °C, và trong giờ trước đó logarit vẫn giảm 0,0040 mỗi phút. Chỉ khi căn phòng nguội đi thì đường cong mới đuổi kịp.
:::

::: answer chk:other-single-equations
1. Chu kì bán huỷ thứ hai dài 10 phút, nên sau 15 phút còn một phần tư. Chu kì thứ ba dài 20 phút, nên sau 35 phút còn một phần tám.
2. Với bậc một thì không có gì xảy ra. Với bậc hai, chu kì ấy là $1/(k_\mathrm{II}\,c_0)$, nên nó giảm còn một nửa.
3. Ở chỗ mỗi chất một nửa. Đi được nửa đường mất $\ln 2/0{,}20 = 3{,}5$ giờ. Nếu không có chiều nghịch, B sẽ lên đến 100 phần trăm, và nửa con đường ấy mất $\ln 2/0{,}10 = 6{,}9$ giờ.
4. Độ dốc của đường cong là $-b\,(y_0 - y_\infty)\,\mathrm{e}^{-bt}$. Ở vế bên kia, $a - b\,y = a - b\,y_\infty - b\,(y_0 - y_\infty)\,\mathrm{e}^{-bt}$. Vì $a = b\,y_\infty$ nên hai số hạng đầu triệt tiêu, và hai vế bằng nhau. Tại $t = 0$ đường cong cho $y_0$.
5. Không có gì vào và không có gì ra, nên $1/\tau = 0$ và $\mathrm{d}c/\mathrm{d}t = -k\,c$. Giá trị dừng mới là không.
:::

::: answer chk:two-steps-in-a-row
1. $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}]$, rồi $k_1[\mathrm{A}] - k_2[\mathrm{B}]$ cho B, $k_2[\mathrm{B}] - k_3[\mathrm{C}]$ cho C, và $k_3[\mathrm{C}]$ cho D. Mỗi tốc độ có mặt một lần với dấu cộng và một lần với dấu trừ, nên tổng bằng không.
2. Sau $\ln(0{,}10/0{,}30)/(0{,}10 - 0{,}30) = \ln 3/0{,}20 = \qty{5.5}{h}$. Khi hai hằng số đổi chỗ, cả tử số và mẫu số đều đổi dấu, nên thời điểm ấy vẫn như cũ. Độ cao thì không: khi bước nhanh đi trước, B lên cao gấp ba, vì thừa số đứng trước có $k_1$ trong đó.
3. Theo @eq:req-top, $[\mathrm{B}] = 0{,}30 \times 0{,}20/0{,}10 = \qty{0.60}{mol/L}$.
4. Rằng đã có B ngay từ khoảnh khắc đầu tiên. Độ dốc của C là $k_2[\mathrm{B}]$, mà lúc đầu thì chưa có B. Đường cong của bạn ấy sẽ đúng cho một phản ứng đi từ A đến C trong một bước.
5. Độ dốc của nó là $k_1[\mathrm{A}]\,\mathrm{e}^{k_2t}$, và không thừa số nào âm. Phần mất của B đã được đưa vào thừa số, nên chỉ phần mới đến mới làm $u$ thay đổi.
:::

::: answer chk:the-limits
1. Tỉ số bằng 3 trong cả hai, nên hình dạng giống nhau, và B lên đến cùng một phần của lượng ban đầu. Thời gian thì khác: $1/k_1$ là 50 giây ở chuỗi thứ nhất và một phần ba ngày, tức 8 giờ, ở chuỗi thứ hai.
2. Sau $1/k = 5$ phút. Khi ấy B là $1/\mathrm{e} = 36{,}8$ phần trăm của lượng ban đầu, và A cũng bằng như thế.
3. $1/2 + 1/0{,}5 = 0{,}5 + 2 = 2{,}5$ giờ. Bước chậm chiếm 2 giờ trong đó, tức 80 phần trăm.
4. Độ dốc của B nhỏ so với phần được và phần mất, nhưng không bằng không. B giảm cùng với A, vì $[\mathrm{B}] \approx (k_1/k_2)[\mathrm{A}]$. Chỗ độ dốc đúng bằng không là đỉnh của B, và đó chỉ là một khoảnh khắc.
5. Không. Thời gian trung bình là tổng $1/k_1 + 1/k_2$, và tổng thì không biết thứ tự. Ngay cả toàn bộ đường cong của C cũng không cho cô ấy biết. Cô ấy phải nhìn vào B: nếu bước chậm đi trước thì có ít B, nếu bước chậm đi sau thì có nhiều B.
:::

::: answer chk:meet-the-data
1. Hằng số nhỏ hơn, vì hàm mũ chậm hơn là hàm còn lại sau cùng. Hằng số nhỏ hơn ấy là $k_1$ hay $k_2$ thì bạn không nói được.
2. $k_1 = 0{,}05$ và $k_2 = 0{,}4$ mỗi phút. Theo @der:req-swap, hoạt độ như nhau ở mọi thời điểm.
3. Một đường cong có thể đi rất cao trên vài điểm và rất thấp dưới vài điểm khác, mà trung bình của các độ lệch vẫn bằng không. Các bình phương thì không triệt tiêu nhau được. Trung bình của các độ lệch cho bạn biết một điều khác: cả đường cong nằm quá cao hay quá thấp.
4. Có lẽ không ai cả. Sáu số đo kết thúc sau năm giờ thì không định được hằng số chậm, và cả hai cặp số cùng nằm trong một thung lũng dài. Họ cần những số đo ở các giờ muộn, khi chỉ còn lại hàm mũ chậm.
5. Có. Lượng B ở đỉnh phụ thuộc vào thứ tự. Nếu bước chậm đi trước thì ít, nếu bước nhanh đi trước thì nhiều. Theo @eq:req-top và @ex:req-table, tỉ số của hai hằng số định ra độ cao.
:::

::: answer chk:four-wrong-readings
*(a)* sai. Ở đỉnh, phần được bằng phần mất, $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, và hai lượng chỉ bằng nhau khi hai hằng số bằng nhau. (b) đúng. (c) sai. Đường cong của C như nhau với cả hai thứ tự. Bạn ấy phải đo B, hoặc điều chế B rồi theo dõi riêng nó. (d) sai. Lúc đầu B không mất gì, nhưng được $k_1[\mathrm{A}]_0$, và về sau không lúc nào nó tăng nhanh như thế.
:::

## Bài tập

::: answer exr:req-fields
Trường (a) có quy tắc 1, trường (b) có quy tắc 2 và trường (c) có quy tắc 3. Còn thừa quy tắc 4. Các vạch của nó nằm ngang ở độ cao 0 và dốc dần theo độ cao, và các đường cong của nó đi lên.
:::

::: solution exr:req-fields
Trong trường (b), mọi vạch ngắn trên cùng một cột đều song song, còn các vạch trên cùng một hàng thì không. Vậy độ dốc phụ thuộc vào thời gian chứ không vào $c$, và chỉ quy tắc 2 là như thế. Các vạch của nó nằm ngang tại $t = 0{,}8/0{,}2 = 4$ giờ. Ở hai trường kia, các vạch trên cùng một hàng song song với nhau. Trong trường (a), các vạch nằm ngang ở độ cao 3, và quy tắc 1 bằng không khi $c = 0{,}6/0{,}2 = 3$. Trong trường (c), chúng chỉ nằm ngang ở sát đáy, và đó là quy tắc 3.

Với quy tắc 4, độ dốc ở các độ cao 0, 1, 2 và 4 là 0; 0,2; 0,4 và 0,8 mol/(L h). Một đường cong xuất phát từ 1 sẽ qua 2 sau $\ln 2/0{,}2 = 3{,}5$ giờ và qua 4 sau 7 giờ. Đường nằm ngang ở độ cao 0 là một giá trị dừng, nhưng không có gì trở về với nó: một đường cong xuất phát cao hơn nó một chút sẽ đi xa dần.
:::

::: answer exr:req-test-it
Độ dốc là $-a\,t\,c_0\,\mathrm{e}^{-at^2/2} = -a\,t\,c$, vậy đó là một nghiệm, và tại $t = 0$ nó cho $c_0$. Đơn vị của $a$ là một chia cho bình phương của thời gian. Các chu kì bán huỷ của đường cong này ngắn dần.
:::

::: solution exr:req-test-it
Quy tắc dây chuyền cho thừa số đứng trước: số mũ $-at^2/2$ có độ dốc $-at$. Vế phải của phương trình là $-a\,t$ nhân với hàm số, và đó là cùng một thứ.

Vế trái có đơn vị mol/(L min) khi thời gian tính bằng phút. Ở vế phải có $a$, một thời gian và một nồng độ. Vậy $a$ phải tính bằng 1/min². Khi ấy số mũ là một con số không có đơn vị, đúng như phải thế.

Còn một nửa khi $at^2/2 = \ln 2$, tức là tại $t = \sqrt{2\ln 2/a} = 1{,}18/\sqrt{a}$. Còn một phần tư khi $at^2/2 = 2\ln 2$, muộn gấp $\sqrt2$ lần, tại $1{,}67/\sqrt{a}$. Lần giảm một nửa thứ hai chỉ mất $0{,}49/\sqrt{a}$. Phản ứng nhanh dần vì chất xúc tác của nó tốt dần.
:::

::: answer exr:req-two-lives
$k = 0{,}00426$ mỗi phút, chu kì bán huỷ là 163 min và thời gian sống trung bình là 235 min. Còn 1 phần trăm sau 1081 min, tức 18 giờ.
:::

::: solution exr:req-two-lives
Sau 30 min còn 88 phần trăm, nên $k = -\ln 0{,}88/30 = 0{,}1278/30 = 0{,}00426$ mỗi phút. Chu kì bán huỷ là $\ln 2/k = 163$ min. Thời gian sống trung bình là $1/k = 235$ min. Với 1 phần trăm, hãy dùng @eq:req-time: $\ln 100/k = 4{,}605/0{,}00426 = 1081$ min. *Kiểm tra:* 1 phần trăm nằm giữa sáu lần giảm một nửa (1,6 phần trăm) và bảy lần (0,8 phần trăm), nên nằm giữa 976 và 1139 min.
:::

::: answer exr:req-which-is-b
Đường 3 không thuộc về chuỗi. Đường 1 là A, đường 2 là B và đường 4 là C. Đỉnh của B đến sau 7 phút, với 25 phần trăm A và 50 phần trăm B. Vậy $k_2/k_1 = 0{,}5$, và $k_1 = 0{,}20$, $k_2 = 0{,}10$ mỗi phút.
:::

::: solution exr:req-which-is-b
A bắt đầu ở 100 và giảm. B bắt đầu từ không, tăng lên rồi lại giảm. Có hai đường chỉ tăng. C phải khởi đầu nằm ngang, vì lúc đầu chưa có B, còn đường 3 thì dốc nhất ngay lúc đầu. Tổng là phép thử thứ hai. Sau 7 phút, các đường 1, 2 và 4 cho $25 + 50 + 25 = 100$. Nếu lấy đường 3 thay cho đường 4, bạn được khoảng 109.

Ở đỉnh $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, nên $k_2/k_1 = 25/50 = 0{,}5$. A giảm còn một nửa trong 3,5 phút, nên $k_1 = \ln 2/3{,}5 = 0{,}20$ mỗi phút, và $k_2$ bằng nửa số ấy. *Kiểm tra* bằng @eq:req-tmax: $\ln 0{,}5/(0{,}10 - 0{,}20) = 6{,}9$ phút.
:::

::: answer exr:req-pond
Nồng độ trong ao dừng ở 0,10 mg/L và đạt một nửa giá trị ấy sau 4,6 ngày. Khi thôi dùng chất diệt cỏ, lại sau 4,6 ngày thì mất đi một nửa.
:::

::: solution exr:req-pond
Đây là cái bể ở @sec:req-tank. Thời gian ở lại trung bình là $\tau = 2000/100 = 20$ ngày, và $k\tau = 0{,}10 \times 20 = 2{,}0$. Vậy $c_\infty = 0{,}30/(1 + 2{,}0) = \qty{0.10}{mg/L}$. Khoảng cách đến giá trị dừng tắt dần với $1/20 + 0{,}10 = 0{,}15$ mỗi ngày, và đi được nửa đường mất $\ln 2/0{,}15 = 4{,}6$ ngày.

Khi nước sạch chảy vào, chỉ có nguồn cấp thay đổi. Giá trị dừng mới là không, còn hằng số 0,15 mỗi ngày vẫn thế. Vì vậy đường đi xuống có cùng chu kì bán huỷ với đường đi lên. Hãy cẩn thận với $k$: chất diệt cỏ bị phân huỷ với 0,10 mỗi ngày, nhưng nó cũng theo nước chảy ra khỏi ao. Nếu con suối cũng cạn thì chu kì bán huỷ sẽ là $\ln 2/0{,}10 = 6{,}9$ ngày.
:::

::: answer exr:req-boxes
*(a)* Hai mũi tên rời A, một đến B và một đến C, và $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}]$ không đổi. (b) A → B → C với một mũi tên thứ ba từ B trở lại A, và cũng tổng ấy không đổi. (c) Một mũi tên từ A đến B, và $[\mathrm{A}] + 2[\mathrm{B}]$ không đổi.
:::

::: solution exr:req-boxes
Hãy tìm những số hạng có mặt hai lần, với dấu trừ ở một dòng và dấu cộng ở một dòng khác. Mỗi cặp là một mũi tên, đi từ dấu trừ đến dấu cộng.

*(a)* $k_1[\mathrm{A}]$ đi từ A đến B, và $k_2[\mathrm{A}]$ đi từ A đến C. Hai bước này chạy song song chứ không nối tiếp nhau. (b) $k_1[\mathrm{A}]$ đi từ A đến B, $k_\mathrm{r}[\mathrm{B}]$ từ B đến A và $k_2[\mathrm{B}]$ từ B đến C. (c) Hai số hạng không bằng nhau. A mất gấp đôi phần B được, nên hai A tạo ra một B: 2 A → B. Một B chứa hai đơn vị A và được tính hai lần trong tổng, như ở @sec:what-never-changes. *Kiểm tra:* $-k_\mathrm{II}[\mathrm{A}]^2 + 2 \cdot \tfrac12 k_\mathrm{II}[\mathrm{A}]^2 = 0$.
:::

::: answer exr:req-ninety
Bậc một: 33 và 66 phút. Bậc hai: 90 và 990 phút. Với một nửa lượng ban đầu, chu kì bán huỷ của phản ứng bậc một vẫn là 10 phút, còn của phản ứng bậc hai thành 20 phút.
:::

::: solution exr:req-ninety
Với bậc một, thời gian để mất 90 phần trăm là $10 \times \ln 10/\ln 2 = 33{,}2$ min. Để mất 99 phần trăm thì cần thêm một thừa số mười nữa, tức là thêm đúng chừng ấy thời gian. Với bậc hai, $1/c$ tăng theo một đường thẳng. Trong 10 phút nó đi từ $1/c_0$ đến $2/c_0$, tức là thêm $1/c_0$. Muốn còn một phần mười thì nó phải đến $10/c_0$, chín bước 10 phút. Muốn còn một phần trăm thì nó đến $100/c_0$, và đó là 99 bước. Chính vài phần trăm cuối cùng làm cho một phản ứng bậc hai kéo dài. Với một nửa lượng ban đầu, mỗi phân tử gặp số bạn phản ứng ít đi một nửa, và thời gian dài gấp đôi.
:::

::: answer exr:req-say-it
"Trong mỗi phút, số phân tử B mất đi bằng số phân tử B mới đến từ A." Điều này đúng hoàn toàn chỉ ở đỉnh của B. Nó gần đúng trong một thời gian dài khi B mất đi nhanh hơn nhiều so với lúc được tạo ra. Hai lượng chỉ bằng nhau nếu hai bước nhanh như nhau.
:::

::: solution exr:req-say-it
Câu ấy so sánh hai dòng chảy chứ không so sánh hai lượng. Nếu bước thứ hai nhanh gấp mười lần thì chỉ cần lượng B bằng một phần mười lượng A là hai dòng đã bằng nhau.

Với A ⇌ B, hai dòng đi ngược chiều nhau giữa cùng hai ô. Khi chúng bằng nhau, *cả hai* lượng giữ nguyên mãi mãi. Trong chuỗi, dòng vào đến từ A và dòng ra đi về C. Ngay trong lúc hai dòng bằng nhau, A vẫn ít đi và C vẫn nhiều lên, và một lúc sau thế cân bằng không còn nữa. Trường hợp thứ nhất là cân bằng hoá học. Trường hợp thứ hai là một sự cân bằng trên đường đi.
:::

::: answer exr:req-best-stop
Sau 4,4 giờ, với 54 phần trăm lượng ban đầu ở dạng B. Một giờ sau còn 53 phần trăm. Nếu hai chu kì bán huỷ đổi chỗ, lúc tốt nhất vẫn là 4,4 giờ, nhưng chỉ có 22 phần trăm.
:::

::: solution exr:req-best-stop
$k_1 = \ln 2/2{,}0 = 0{,}3466$ và $k_2 = \ln 2/5{,}0 = 0{,}1386$ mỗi giờ, nên $r = k_2/k_1 = 0{,}40$. Theo @eq:req-tmax
$$ t_\mathrm{max} = \frac{\ln \qty{0.40}{}}{\qty{0.1386}{} - \qty{0.3466}{}}\ \mathrm{h} = \frac{\qty{0.9163}{}}{\qty{0.2079}{}}\ \mathrm{h} = \qty{4.4}{h}. $$
Lúc ấy A là $\mathrm{e}^{-0{,}3466 \times 4{,}406} = 0{,}217$, và B là $0{,}217/0{,}40 = 0{,}543$. Sau 5,4 giờ, @eq:req-chain cho 0,532. Thế là kém lượng tốt nhất 2 phần trăm, vì gần đỉnh thì đường cong nằm ngang. Nhà hoá học có thể dừng vào bất cứ lúc nào từ 3,1 đến 6,0 giờ mà vẫn thu được 95 phần trăm của lượng tốt nhất.

Với thứ tự kia, $t_\mathrm{max}$ không đổi, do tính đối xứng của nó. Nhưng bây giờ $r = 2{,}5$. A là $\mathrm{e}^{-0{,}1386 \times 4{,}406} = 0{,}543$, và B là $0{,}543/2{,}5 = 0{,}217$. Hai con số của A và B cũng đã đổi chỗ. Khi chất muốn có mất đi nhanh hơn lúc nó đến thì không chiếc đồng hồ nào cứu được.
:::

::: answer exr:req-tea
55,7 °C sau 20 phút, và 60 °C sau 16,2 phút. *Hiệu* giữa trà và căn phòng cứ 23 phút lại giảm một nửa, nên sau 23 phút trà có 52,5 °C.
:::

::: solution exr:req-tea
Đường cong là $T = 20 + 65\,\mathrm{e}^{-0{,}030t}$, tính bằng °C và phút. Sau 20 phút, nhiệt độ là $20 + 65\,\mathrm{e}^{-0{,}60} = 20 + 65 \times 0{,}5488 = 55{,}7$. Để đến 60 °C, hiệu phải giảm từ 65 xuống 40, nên $t = \ln(65/40)/0{,}030 = 0{,}4855/0{,}030 = 16{,}2$ phút.

Người bạn ấy chia đôi nhầm con số. Cứ để bạn ấy đi tiếp: sau 115 phút, trà của bạn ấy sẽ có $85/32 = 2{,}7$ °C trong một căn phòng 20 °C. Cái giảm một nửa là khoảng cách đến giá trị dừng: 65; 32,5; 16,25 và cứ thế. Nếu bạn ấy tính bằng kelvin thì lỗi còn lớn hơn, vì một nửa của 358 K là 179 K. Khoảng cách thì như nhau trên cả hai thang.
:::

::: answer exr:req-milk
Cho sữa trước thì sau mười phút có 58,3 °C, cho sữa sau thì có 57,6 °C. Với sữa 20 °C thì không có gì khác nhau. Nếu tách đầy hơn có $k$ nhỏ hơn thì cho sữa trước hơn xa hơn nữa.
:::

::: solution exr:req-milk
*Cho sữa ngay.* Hỗn hợp có $(200 \times 85 + 40 \times 5)/240 = 71{,}7$ °C. Sau mười phút còn $20 + 51{,}7\,\mathrm{e}^{-0{,}30} = 58{,}3$ °C.

*Cho sữa sau.* Sau mười phút, trà không sữa có $20 + 65\,\mathrm{e}^{-0{,}30} = 68{,}2$ °C. Rồi sữa mới vào: $(200 \times 68{,}15 + 40 \times 5)/240 = 57{,}6$ °C.

Trà nóng truyền cho căn phòng nhiều nhiệt hơn. Nhưng hai cách chỉ khác nhau 0,6 độ, và ít cái lưỡi nào nhận ra.

*Sữa có nhiệt độ của căn phòng* làm một việc đơn giản với khoảng cách đến nhiệt độ phòng: nhân nó với $200/240$. Sự nguội đi thì nhân nó với $\mathrm{e}^{-0{,}30}$. Thứ tự của hai phép nhân không quan trọng, nên cả hai cách đều cho 60,1 °C. Sữa lạnh thì khác, vì nó *thấp hơn* nhiệt độ phòng 15 độ. Nếu bạn để sữa trong tủ lạnh đến phút cuối thì không có gì làm nó ấm lên. Nếu sữa ở trong tách thì căn phòng làm giúp một chút.

*Tách đầy hơn.* Nó chứa nhiều hơn, và truyền nhiệt qua một mặt gần như cũ. Nếu $k$ giảm theo tỉ lệ với thể tích thì $k$ là $0{,}030 \times 200/240 = 0{,}025$ mỗi phút, và cho sữa trước thì được $20 + 51{,}67\,\mathrm{e}^{-0{,}25} = 60{,}2$ °C. Bây giờ nó ấm hơn 2,6 độ so với cho sữa sau. Điểm này, mà phép tính đầu đã bỏ qua, lại nặng hơn tất cả những điểm kia.
:::

::: answer exr:req-wrong-separation
Các đơn vị không hợp nhau, vì không thể lấy $r_0$ trừ $k$. Và khi $c_0 = 0$ thì công thức cứ ở mãi số không, dù vẫn có chất được tạo ra. Lỗi nằm ở bước đầu tiên. Nghiệm đúng là $c = \frac{r_0}{k}\left(1 - \mathrm{e}^{-kt}\right)$.
:::

::: solution exr:req-wrong-separation
$r_0$ tính bằng mol/(L s) và $k$ bằng 1/s, nên $r_0 - k$ không có nghĩa. Còn có dấu hiệu thứ ba nữa. Phương trình có một giá trị dừng là $r_0/k$, mà công thức thì đi về không hoặc tăng mãi không thôi.

Ở dòng đầu, người bạn chia cho $c$, nhưng chỉ chia một trong hai số hạng. Chia cho đúng thì vế phải là $r_0/c - k$, và $c$ vẫn còn ở đó. Muốn tách biến, hãy chia cho *cả* vế phải:
$$ \frac{\mathrm{d}c}{r_0 - k\,c} = \mathrm{d}t. $$
Hoặc đừng tách gì cả mà dùng khoảng cách, như ở @der:req-distance: $a = r_0$, $b = k$, và với $c_0 = 0$ bạn có ngay đáp án. Hãy thay trở lại: độ dốc của nó là $r_0\,\mathrm{e}^{-kt}$, và $r_0 - k\,c = r_0 - r_0(1 - \mathrm{e}^{-kt})$ cũng bằng như thế.
:::

::: answer exr:req-early-c
Sau 1 phút, công thức ngắn cho 0,48 phân tử và công thức chính xác cho 0,44. Sau 4 phút là 7,7 so với 5,5. Với D, hãy đoán là $t^3$.
:::

::: solution exr:req-early-c
Khi $[\mathrm{A}]$ không đổi và B không mất đi, B tăng theo một đường thẳng, $[\mathrm{B}] = k_1[\mathrm{A}]_0\,t$. Độ dốc của C là $k_2[\mathrm{B}] = k_1k_2[\mathrm{A}]_0\,t$. Hãy cộng lại, và diện tích dưới một đường thẳng là một hình tam giác: $[\mathrm{C}] = \tfrac12 k_1k_2[\mathrm{A}]_0\,t^2$.

Với 64 phân tử, $\tfrac12 \times 0{,}10 \times 0{,}15 \times 64 = 0{,}48$, nên C là $0{,}48\,t^2$. Các giá trị chính xác là 0,44; 1,63 và 5,55 sau 1, 2 và 4 phút, so với 0,48; 1,92 và 7,68. Công thức ngắn lúc nào cũng quá cao, vì thật ra A ít dần và B có mất đi một ít.

Mỗi bước thêm vào có nghĩa là cộng thêm một lần nữa, nên luỹ thừa tăng thêm một: $\tfrac16 k_1k_2k_3[\mathrm{A}]_0\,t^3$ cho D. Một chất khởi đầu như một parabol thì có ít nhất một bước đứng trước bước cuối. Điều này nói với nhà hoá học được ít nhiều, nếu những số đo đầu tiên đủ tốt.
:::

::: answer exr:req-lead
*(a)* Sau 33 ngày. (b) 13,9 và 82,3 phần trăm. (c) Sau một năm, cách tính ngắn đúng đến 1 phần trăm, còn sau 30 ngày nó cao quá gần một phần ba. (d) Hoạt độ của polonium, hơn 1,7 phần trăm.
:::

::: solution exr:req-lead
Các hằng số là $k_1 = 8{,}537 \times 10^{-5}$ cho chì, 0,1383 cho bismuth và 0,005009 cho polonium, tất cả tính cho mỗi ngày.

*(a)* Cái ngoặc trong @eq:req-activity bằng 0,99 khi $\mathrm{e}^{-(k_2 - k_1)t} = 0{,}01$, tức là sau $4{,}605/0{,}1382 = 33$ ngày. Trong thời gian ấy chì chỉ mất 0,3 phần trăm. Đối với bismuth, nguồn cấp coi như đều đặn.

*(b)* Không kể bismuth thì đó là một chuỗi hai bước, với 0,005009 là hằng số thứ hai. Hoạt độ, tính bằng phần trăm của chì lúc đầu, là $100\,\frac{k_2}{k_2 - k_1}(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t})$. Sau 30 ngày, đó là $101{,}73 \times (0{,}9974 - 0{,}8605) = 13{,}9$, và sau 365 ngày là $101{,}73 \times (0{,}9693 - 0{,}1607) = 82{,}3$.

*(c)* Trung bình một hạt nhân ở dạng bismuth trong $5{,}012/\ln 2 = 7{,}2$ ngày. Polonium chậm lại đằng sau chừng ấy thời gian. Trong tháng đầu thì như thế là nhiều. Sau một năm, đường cong nằm ngang và một tuần không làm nên khác biệt. Vậy bạn có thể bỏ một bước nhanh đi khi bạn hỏi về những thời gian dài so với thời gian sống trung bình của nó.

*(d)* Tỉ số của hai hoạt độ dừng ở $k_2/(k_2 - k_1) = 1{,}017$. Polonium phóng xạ mạnh hơn một chút so với chì đang nuôi nó, vì lí do đã nói ở @sec:req-follows: nó vẫn còn nhớ một thời có nhiều chì hơn. Sau năm năm, chì còn 86 phần trăm hoạt độ ban đầu của mình, và polonium có 87 phần trăm của cùng con số ấy.
:::

::: answer exr:req-two-tanks
Đó là A → B → C với hai hằng số bằng nhau, 0,050 mỗi phút. Bể thứ hai đậm màu nhất sau 20 phút, với 7,4 g chất màu trong bể, tức 0,074 g/L. Nếu bể thứ hai chứa 50 L thì nó đậm màu nhất sau 13,9 phút, với 5,0 g trong bể và 0,10 g/L. Đối với nước chảy ra, thứ tự của hai bể không quan trọng.
:::

::: solution exr:req-two-tanks
Mỗi phút, $5{,}0/100 = 0{,}050$ của một bể được thay nước. Gọi $m_1$ và $m_2$ là khối lượng chất màu. Khi ấy
$$ \frac{\mathrm{d}m_1}{\mathrm{d}t} = -\qty{0.050}{}\,m_1, \qquad \frac{\mathrm{d}m_2}{\mathrm{d}t} = \qty{0.050}{}\,m_1 - \qty{0.050}{}\,m_2. $$
Ở đây không có gì biến đổi về mặt hoá học, nhưng các phương trình không biết điều đó. Theo @eq:req-equal, $m_2 = 20\ \mathrm{g} \times kt\,\mathrm{e}^{-kt}$. Đỉnh ở $1/k = 20$ min, với $20/\mathrm{e} = 7{,}4$ g trong 100 L.

Bể 50 L có $k_2 = 0{,}10$ mỗi phút. Đỉnh ở $\ln 2/0{,}050 = 13{,}9$ min. Đến lúc ấy bể thứ nhất đã giảm còn $20 \times \mathrm{e}^{-0{,}693} = 10$ g, và theo @eq:req-top thì $m_2 = 10 \times 0{,}050/0{,}10 = 5{,}0$ g. Trong 50 L, đó là 0,10 g/L.

Nếu bể nhỏ đứng trước, cũng vào lúc ấy bể thứ hai có 10 g. Nhưng bể này chứa 100 L, nên lại là 0,10 g/L. Nước chảy ra mang theo $k_2m_2$ mỗi phút, và đó chính là tín hiệu ở @der:req-swap. Tín hiệu ấy không đổi khi hai hằng số đổi chỗ. Một người chỉ nhìn thấy đường ống ở cuối thì không nói được bể nào lớn hơn.
:::

::: answer exr:req-second-wash
Tốt nhất là rửa lần thứ hai sau 11 đến 12 giờ, tức là từ bảy đến tám giờ tối. Hai lần rửa cho 166 phần trăm so với mỗi ngày rửa một lần. Rửa lúc năm giờ chiều thì được 164 phần trăm.
:::

::: solution exr:req-second-wash
Sau $h$ giờ, lần rửa thứ hai lấy được phần $f(h)$ ở @ex:req-generator, và cột bắt đầu lại với chỗ molybdenum còn lại. Vậy lần rửa buổi sáng hôm sau lấy được $\mathrm{e}^{-k_1h}f(24\ \mathrm{h} - h)$.

| Giờ rửa lần thứ hai | sau 6 h | 9 h | 11,4 h | 12 h | 14 h |
| --- | --- | --- | --- | --- | --- |
| Lần rửa thứ hai, % | 61,3 | 77,7 | 86,5 | 88,3 | 92,9 |
| Sáng hôm sau, % | 92,2 | 86,2 | 79,7 | 77,8 | 70,6 |
| Cộng lại, % | 153,6 | 163,9 | 166,3 | 166,1 | 163,5 |

Không được gấp đôi, vì cả hai lần cột đều không có đủ một ngày. Trong nửa ngày nó đầy đến 88 phần trăm. Vậy hai lần rửa lấy được nhiều hơn một lần, vì chỗ technetium đã lấy ra sớm thì không phân rã trong cột nữa, nhưng vẫn ít hơn gấp đôi. Lúc tốt nhất ở gần giữa khoảng thời gian một ngày và sớm hơn một chút, vì molybdenum yếu dần. Rửa lúc năm giờ chiều thì bạn được 164 thay cho 166. Lại một lần nữa, đỉnh nằm ngang, và cứ để giờ làm việc quyết định.
:::

::: hint exr:req-exposure
Một chút lớp bám đã đến trước lúc lấy thanh ra $x$ phút thì có tuổi $t + x$ phút. Hoạt độ của nó là đường cong cũ tại thời điểm $t + x$. Rồi hãy cộng lại từ $x = 0$ đến $x = \theta$. Với câu (b), hãy dùng $\mathrm{e}^{-u} \approx 1 - u + \tfrac12u^2$ hai lần, mỗi chiều một lần.
:::

::: answer exr:req-exposure
Khi đồng hồ chạy từ lúc đưa thanh vào khí, độ lệch khớp là 5,2 phần trăm của đỉnh, và khi đồng hồ chạy từ lúc lấy thanh ra là 2,3 phần trăm. Công thức đơn giản có 1,8 phần trăm. Vậy mười phút ấy không giải thích được sự khác nhau. Chúng làm nó lớn hơn.
:::

::: solution exr:req-exposure
*(a)* Trong mỗi khoảng thời gian ngắn $\mathrm{d}x$ có cùng một lượng A đến. Phần có tuổi $t + x$ có hoạt độ tỉ lệ với $\mathrm{e}^{-k_1(t+x)} - \mathrm{e}^{-k_2(t+x)}$, theo @eq:req-signal. Hãy cộng theo $x$:
$$ \int_0^\theta \mathrm{e}^{-k(t + x)}\,\mathrm{d}x = \mathrm{e}^{-kt}\,\frac{1 - \mathrm{e}^{-k\theta}}{k} = g\,\mathrm{e}^{-kt}, $$
mỗi hằng số một lần.

*(b)* Khi $k\theta$ nhỏ, cái ngoặc $1 - \mathrm{e}^{-k\theta}$ gần bằng $k\theta - \tfrac12(k\theta)^2$. Vậy $g \approx \theta\,(1 - \tfrac12k\theta) \approx \theta\,\mathrm{e}^{-k\theta/2}$, và $g\,\mathrm{e}^{-kt} \approx \theta\,\mathrm{e}^{-k(t + \theta/2)}$. Thừa số $\theta$ như nhau cho cả hai hằng số. Cái còn lại là đường cong cũ, đã đi trước năm phút. Khi lấy thanh ra, lớp bám trung bình đã năm phút tuổi. Với mười phút của thanh kim loại này, hai công thức lệch nhau chưa đến 0,1 phần trăm của đỉnh.

*(c)* Các phần của đỉnh là

| Thời gian, min | 15 | 30 | 60 | 120 | 220 | 305 | Độ lệch khớp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số đo | 0,23 | 0,37 | 0,63 | 0,91 | 1,00 | 0,96 | |
| Đồng hồ chạy từ lúc đưa thanh vào | 0,137 | 0,314 | 0,578 | 0,869 | 0,999 | 0,975 | 5,2 % |
| Đồng hồ chạy từ lúc lấy thanh ra | 0,258 | 0,414 | 0,646 | 0,897 | 1,000 | 0,969 | 2,3 % |
| Công thức đơn giản | 0,200 | 0,366 | 0,614 | 0,883 | 1,000 | 0,972 | 1,8 % |

Ba số đo đầu, trên đường đi lên, nằm giữa hàng số thứ hai và hàng số thứ ba. Dời đi khoảng 2 phút thì đường cong sẽ đến gần chúng, còn mười phút trong khí thì dời đi $+5$ hoặc $-5$ phút. Vậy thời gian trong khí là một hiệu ứng có thật, và một phép tính tốt phải kể đến nó. Nhưng một mình nó không phải là nguyên nhân. Còn có gì khác nữa mà cuốn sách không kể. Có thể khí không vào và ra trong một khoảnh khắc, hoặc dụng cụ cần một chút thời gian. Chúng ta không thể biết.
:::

::: hint exr:req-way-back
Hãy đưa hai hàm mũ vào hai quy tắc rồi giản ước $\mathrm{e}^{-\lambda t}$. Bạn được hai phương trình cho $a$ và $b$. Hãy nhân chúng với nhau sao cho $a$ và $b$ giản ước hết. Với câu (d), hãy hỏi một phân tử ở B đi tiếp đến C với xác suất nào, và trung bình nó phải thử bao nhiêu lần.
:::

::: answer exr:req-way-back
*(b)* $\lambda^2 - (k_1 + k_2 + k_\mathrm{r})\,\lambda + k_1k_2 = 0$. (c) $\lambda = 1$ và 6 mỗi giờ, $[\mathrm{B}] = 0{,}4\,[\mathrm{A}]_0(\mathrm{e}^{-t} - \mathrm{e}^{-6t})$ với $t$ tính bằng giờ, và đỉnh ở 0,36 h với 23 phần trăm. (d) Thời gian trung bình là 1,17 h, so với 0,83 h khi không có chiều nghịch. (e) Không.
:::

::: solution exr:req-way-back
*(a)* $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] + k_\mathrm{r}[\mathrm{B}]$ và $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - (k_\mathrm{r} + k_2)[\mathrm{B}]$.

*(b)* Độ dốc của $a\,\mathrm{e}^{-\lambda t}$ là $-\lambda$ nhân với hàm số. Vậy các quy tắc cho $(k_1 - \lambda)\,a = k_\mathrm{r}\,b$ và $(k_\mathrm{r} + k_2 - \lambda)\,b = k_1\,a$. Hãy nhân hai vế trái với nhau và hai vế phải với nhau, và $a\,b$ giản ước:
$$ (k_1 - \lambda)(k_\mathrm{r} + k_2 - \lambda) = k_1k_\mathrm{r}. $$
Nhân ra, và hai số hạng $k_1k_\mathrm{r}$ triệt tiêu. Còn lại là phương trình trong đáp án.

*(c)* $\lambda^2 - 7\lambda + 6 = 0$ có hai nghiệm là 1 và 6. Với $\lambda = 1$, điều kiện thứ nhất cho $b = \tfrac12a$, và với $\lambda = 6$ nó cho $b = -2a$. Lúc đầu A là 1 và B là 0, nên hai phần của A là $\tfrac45$ và $\tfrac15$:
$$ [\mathrm{A}] = [\mathrm{A}]_0\left(\tfrac45\,\mathrm{e}^{-t} + \tfrac15\,\mathrm{e}^{-6t}\right), \qquad [\mathrm{B}] = [\mathrm{A}]_0\,\tfrac25\left(\mathrm{e}^{-t} - \mathrm{e}^{-6t}\right). $$
Đỉnh ở $\ln 6/5 = 0{,}358$ h. Ở đó A là 0,582 và B là 0,233. Phần được là $2 \times 0{,}582 = 1{,}16$ và phần mất là $5 \times 0{,}233 = 1{,}16$. Hãy nhìn hai giá trị của $\lambda$. Không giá trị nào là hằng số của một bước. Người nào khớp hai hàm mũ vào số liệu sẽ tìm ra 1 và 6 mỗi giờ, mà chưa tìm ra $k_1$ hay $k_2$.

*(d)* Từ B, một phân tử đi tiếp đến C với xác suất $p = k_2/(k_\mathrm{r} + k_2)$, nếu không thì nó trở lại. Trung bình nó cần $1/p$ lượt, cũng như bạn cần sáu lần gieo xúc xắc để có một mặt sáu. Mỗi lượt kéo dài $1/k_1$ ở A và $1/(k_\mathrm{r} + k_2)$ ở B. Vậy
$$ \frac{k_\mathrm{r} + k_2}{k_2}\left(\frac{1}{k_1} + \frac{1}{k_\mathrm{r} + k_2}\right) = \frac{k_\mathrm{r} + k_2}{k_1k_2} + \frac{1}{k_2} = \frac{1}{k_1} + \frac{1}{k_2} + \frac{k_\mathrm{r}}{k_1k_2}. $$
Với các con số này, đó là $\tfrac12 + \tfrac13 + \tfrac13 = 1{,}17$ giờ. Số hạng cuối là phần thời gian mất thêm vì chiều nghịch. Nếu $k_\mathrm{r}$ lớn hơn $k_2$ rất nhiều thì số hạng này lớn nhất trong ba. Đó là trường hợp ở @sec:fas-not-the-first. Ở đó, các bước thuận và hai hằng số của chúng không cho bạn biết phải mất bao lâu.

*(e)* Tổng $k_1 + k_2 + k_\mathrm{r}$ và tích $k_1k_2$ vẫn như cũ, nên cả hai $\lambda$ vẫn như cũ. Độ dốc của C là $k_2[\mathrm{B}]$, và theo dạng tổng quát của (c), đó là $[\mathrm{A}]_0\,k_1k_2\,(\mathrm{e}^{-\lambda_1t} - \mathrm{e}^{-\lambda_2t})/(\lambda_2 - \lambda_1)$, trong đó $\lambda_1$ là số nhỏ hơn. Vậy ở đây C cũng không nhận ra việc đổi chỗ, chừng nào $k_\mathrm{r}$ vẫn thế.
:::

::: hint exr:req-drug
Phần về muộn của B luôn thuộc về hằng số nhỏ hơn trong hai hằng số, dù đó là bước nào. Với câu (d), bạn cần một thí nghiệm không có viên thuốc, hoặc cần độ cao của đường cong.
:::

::: answer exr:req-drug
*(a)* Sau 1,9 h, 82 phần trăm. (b) Sau 13,9 h, 25 phần trăm. (c) 6,9 h cho viên thuốc nhanh và 13,9 h cho viên thuốc chậm. Con số thứ hai là chu kì bán huỷ của viên thuốc chứ không phải của cơ thể. (d) Một phép đo không có viên thuốc, trong bệnh viện, với hoạt chất được đưa thẳng vào máu. Khi ấy chu kì bán huỷ về muộn thuộc về cơ thể.
:::

::: solution exr:req-drug
*(a)* $t_\mathrm{max} = \ln(1{,}5/0{,}10)/1{,}4 = 2{,}708/1{,}4 = 1{,}9$ h. Khi ấy A là $\mathrm{e}^{-1{,}5 \times 1{,}934} = 0{,}055$, và B là $0{,}055 \times 1{,}5/0{,}10 = 0{,}82$. (b) $t_\mathrm{max} = \ln 2/0{,}05 = 13{,}9$ h. A là 0,50 và B là $0{,}50 \times 0{,}05/0{,}10 = 0{,}25$. Viên thuốc chậm không bao giờ cho một giá trị cao, nhưng nó kéo dài: sau 36 giờ, trong máu còn 14 phần trăm, so với 3 phần trăm từ viên thuốc nhanh.

*(c)* Đến cuối thì còn lại hàm mũ chậm hơn. Với viên thuốc nhanh, đó là $k_\mathrm{e}$, với $\ln 2/0{,}10 = 6{,}9$ h. Với viên thuốc chậm, đó là $k_\mathrm{a}$, với $\ln 2/0{,}05 = 13{,}9$ h. Cơ thể vẫn thải chất ấy ra nhanh như trước. Nhưng nó chỉ thải được những gì đã đến, và viên thuốc định nhịp. Người ấy đã đo viên thuốc.

*(d)* Một phép đo không có viên thuốc. Ở bệnh viện, hoạt chất có thể đi thẳng vào máu từ một bình truyền. Khi ấy không có bước thứ nhất, và đường cong giảm với $k_\mathrm{e}$ ngay từ đầu. Một viên thuốc khác nhả hoạt chất nhanh hơn cũng được: nếu chu kì bán huỷ về muộn thay đổi thì nó thuộc về viên thuốc. Hình dạng của một đường cong không phân định được điều này (@sec:req-swap). Độ cao thì có thể, nhưng chỉ khi cả liều đều vào đến máu, và không ai được coi điều đó là đương nhiên. Đây là một bài về các đường cong. Trong bài không có lời khuyên nào về một loại thuốc.
:::

::: hint exr:req-fifty-or-hundred
A như nhau trong cả hai cơ chế, và $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}]$ là lượng ban đầu. Điều này nói gì về độ lệch của B và độ lệch của C? Để biết độ lớn, hãy dùng công thức ngắn @eq:req-steady.
:::

::: answer exr:req-fifty-or-hundred
Hai cơ chế khác nhau nhiều nhất là 0,9 phần trăm của lượng ban đầu, ở B cũng như ở C, vào lúc một phần mười của thời gian $1/k_1$. Bạn cần sai số khoảng 0,3 phần trăm của lượng ban đầu hoặc nhỏ hơn. Với C, đó là một phần nhỏ của số đo. Với B, đó là một phần ba của số đo. Hãy lấy dụng cụ đo B.
:::

::: solution exr:req-fifty-or-hundred
A không biết gì về bước thứ hai. Vậy cái thiếu ở C phải nằm ở B, và hai độ lệch có cùng độ lớn, trái dấu. Theo @eq:req-steady, B vào khoảng $[\mathrm{A}]/50$ hoặc $[\mathrm{A}]/100$, tức là 2 hoặc 1 phần trăm của A. Độ lệch vào khoảng 1 phần trăm của A. Nó lớn nhất lúc còn sớm, khi A vẫn gần như là tất cả, nhưng B phải có đủ thời gian để tích lại.

Các giá trị chính xác, tính bằng phần trăm của lượng ban đầu:

| Thời gian theo đơn vị $1/k_1$ | 0,02 | 0,05 | 0,1 | 0,2 | 0,5 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| B, tỉ số 50 | 1,25 | 1,77 | 1,83 | 1,67 | 1,24 | 0,75 |
| B, tỉ số 100 | 0,85 | 0,95 | 0,91 | 0,83 | 0,61 | 0,37 |
| Độ lệch | 0,40 | 0,82 | 0,92 | 0,84 | 0,63 | 0,38 |

*(a)* và (b) Hãy đo vào khoảng một phần mười của $1/k_1$. Muốn phân biệt hai giá trị cách nhau 0,9 thì sai số nên vào khoảng một phần ba của số ấy, tức 0,3 phần trăm của lượng ban đầu. Với C, hai giá trị lúc đó là 7,7 và 8,6, nên bạn so sánh hai số gần bằng nhau. Với B, bạn so sánh 1,8 với 0,9, và số này gấp đôi số kia.

*(c)* Dụng cụ đo B. Sai số 0,2 của nó chưa đến một phần tư của độ lệch. Sai số 0,5 của dụng cụ kia thì quá nửa độ lệch. Với nhiều số đo, dụng cụ thứ hai có thể vẫn làm được, nhưng chỉ khi sai số của nó là ngẫu nhiên chứ không phải một lỗi của thang đo.

*(d)* Còn rất ít. Nếu $k_1$ được tự do thì một giá trị nhỏ hơn 1 phần trăm đã dời đường cong của tỉ số 100 về phía đường cong của tỉ số 50. Tại một nửa của $1/k_1$, hai đường khi ấy cách nhau 0,32 phần trăm của lượng ban đầu thay cho 0,63, và tại $1/k_1$ thì gần như không cách nhau chút nào. Vậy những số đo muộn không giúp được nữa. Chỉ những số đo sớm còn biết sự khác nhau, vì C khởi đầu như một parabol: tại một phần mười của $1/k_1$, giữa hai đường vẫn còn 0,83 phần trăm. Nhưng bấm đồng hồ sai một phần trăm của $1/k_1$ thì C ở đó thay đổi 0,9 phần trăm, và điều này cũng bị che mất. Với B, bạn không gặp phiền phức như thế. Không ai lẫn độ cao gấp đôi với 1 phần trăm của $k_1$. *Hãy đo chất có sự khác nhau, chứ đừng đo chất dễ nhìn thấy.*
:::
