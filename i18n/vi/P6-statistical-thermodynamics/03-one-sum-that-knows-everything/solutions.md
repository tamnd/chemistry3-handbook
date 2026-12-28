---
title: Lời giải
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/solutions.md
source_hash: 4cb9872f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prt-count-the-doors
Thang B có bậc bằng ba $kT$, nên nó có một cửa mở và thêm một chút: 1,05. Thang A vô tận, và bậc của nó bằng một $kT$: 1,58. Thang D có ba trạng thái ở bậc thứ nhất: $1 + 3\times0{,}368 = 2{,}10$. Thang C có các bậc ngắn và nhiều cửa mở: 5,5. Ba trạng thái đem lại nhiều hơn cả một cái thang vô tận, vì cả ba đều nằm ở bậc thứ nhất.
:::

::: answer chk:prt-hot-limit
Đường A thấp nhất. Nó thuộc về hai trạng thái và dừng ở nửa bậc. Đường B thuộc về ba trạng thái. Khi nóng, cả ba đông như nhau, nên trung bình tiến đến $(0+1+2)/3 = 1$ bậc. Đường C là cái thang vô tận. Nó không có điểm dừng và tăng theo $kT$. Khi lạnh, cả ba đường trùng nhau.
:::

::: answer chk:prt-which-gap
Đỉnh nằm ở 0,417 khoảng cách. Mẫu A có đỉnh ở 10 K, nên khoảng cách là 24 K. Mẫu B có đỉnh ở 40 K, nên khoảng cách là 96 K. B có khoảng cách lớn hơn. Hai cái bướu cao như nhau, vì chiều cao không phụ thuộc vào khoảng cách.
:::

::: answer chk:prt-entropy-of-three
Khi rất nóng, cả ba trạng thái đông như nhau. Entropy của một mol tiến đến $R\ln3 = 9{,}13$ J/(K mol). Khi rất lạnh, chỉ còn trạng thái thấp nhất, nên entropy tiến về không. Nếu hai trạng thái trên hạ xuống ngang trạng thái thấp nhất thì ở nhiệt độ nào cũng có ba trạng thái ngang nhau. Khi ấy entropy là $R\ln3$ ở cả hai đầu, và không dây đốt nào nhận ra nó.
:::

::: answer chk:prt-heat-or-work
*(a)* Các mức hạ xuống theo thừa số $1/1{,}1^2 = 0{,}826$. Mỗi phân tử ở lại mức của mình, nên các tỉ lệ giữ nguyên. Nhiệt độ giảm theo cùng thừa số ấy, chẳng hạn từ 300 K xuống 248 K. Đó là công, và cái hộp đã sinh ra công ấy. *(b)* Bây giờ các mức đứng yên, và các tỉ lệ dịch lên trên cho đến khi hợp với nhiệt độ cũ. Đó là nhiệt, và nó đến từ kho.
:::

## Những bước đầu tiên

::: solution exr:prt-three-states
*(a)* Giữa 1 và 3. Trạng thái thấp nhất lúc nào cũng mở, và có tất cả ba trạng thái.

*(b)* Các thừa số là $\mathrm{e}^{-0{,}401} = 0{,}670$ và $\mathrm{e}^{-1{,}002} = 0{,}367$. Vậy $q = 1 + 0{,}670 + 0{,}367 = 2{,}037$. Các tỉ lệ là 49,1; 32,9 và 18,0 %.

*(c)* $0{,}329\times1000 + 0{,}180\times2500 = 779$ J/mol.

*(d)* Tỉ lệ thấp nhất chỉ giảm, và tỉ lệ cao nhất chỉ tăng. Tỉ lệ ở giữa lúc đầu tăng, vì có phân tử từ dưới lên. Khi nóng vô hạn, cả ba là một phần ba, 33,3 %. Ở 1000 K, tỉ lệ ở giữa đã cao hơn số ấy. Vậy nó có một đỉnh ở đâu đó rồi hạ xuống một chút.
:::

::: solution exr:prt-limits
*(a)* Đường A bắt đầu ở 3 và không nhúc nhích. Nó thuộc về ba trạng thái cùng năng lượng. Đường B đi từ 1 đến 2 và có hai trạng thái. Đường C đi từ 1 đến 6, với một trạng thái ở dưới và năm ở trên. Đường D cứ tăng mãi và là cái thang.

*(b)* Ba đường bắt đầu ở 1: khi lạnh chỉ có một cửa mở. Đường thứ tư bắt đầu ở 3, vì ở đó *mức* thấp nhất có ba trạng thái.

*(c)* Ba phân tử có trạng thái cuối cùng thì dừng ở số trạng thái của mình: 2, 3 và 6. Cái thang không có trạng thái cuối cùng.
:::

::: solution exr:prt-gap-from-hump
*(a)* $12/0{,}417 = 28{,}8$ K, và $28{,}8\times8{,}314 = 239$ J/mol.

*(b)* Chỉ một nửa số phân tử tham gia được. Trong một muối, có thể một nửa số ion kim loại ngồi ở những chỗ mà chúng có hai trạng thái với khoảng cách này, còn nửa kia thì không. Cái bướu thấp hơn ở cùng một chỗ có nghĩa là ít phân tử hơn, chứ không phải là một khoảng cách khác.

*(c)* Mức ấy có ba trạng thái. Danh sách trong bài ghi 1,02 $R$ cho một trạng thái ở dưới và ba ở trên. (Khi ấy đỉnh nằm ở một $kT$ khác, nên không được dùng 0,417.)
:::

::: solution exr:prt-co-doors
*(a)* $J = 9$ nằm ở $90\times2{,}77 = 249$ K và $J = 10$ ở $110\times2{,}77 = 305$ K. Vậy các mức từ 0 đến 9 nằm dưới $kT$.

*(b)* $1 + 3 + 5 + \cdots + 19 = 100$ trạng thái.

*(c)* Ta đã đếm trọn mỗi trạng thái nằm dưới $kT$, và như thế là thừa. Ta đã bỏ hết các trạng thái nằm trên, và như thế là thiếu. Hai sai số gần như bù nhau. Ước lượng nhỏ hơn 8 %.

*(d)* $\mathrm{e}^{-3084/300} = 3\times10^{-5}$. Vậy cửa thứ hai đóng, và chỉ một trạng thái mở.
:::

## Hai ý cùng một lúc

::: solution exr:prt-ladder-energy
*(a)* $\ln q = -\ln(1-\mathrm{e}^{-x})$. Đạo hàm của nó theo $x$ là $-\mathrm{e}^{-x}/(1-\mathrm{e}^{-x}) = -1/(\mathrm{e}^x-1)$. Khi $T$ thay đổi, $x$ thay đổi $-x/T$ cho mỗi kelvin. Vậy $\partial\ln q/\partial T = \frac{x}{T}\,\frac{1}{\mathrm{e}^x-1}$. Nhân với $kT^2$ rồi dùng $kTx = \varepsilon$. Kết quả là $\varepsilon/(\mathrm{e}^x-1)$.

*(b)* $\mathrm{e}^x - 1 \approx x(1+\tfrac12x)$, nên năng lượng chừng $\frac{\varepsilon}{x}\,\frac{1}{1+x/2} \approx kT\,(1-\tfrac12x) = kT - \tfrac12\varepsilon$.

*(c)* Năng lượng chính xác là $1/(\mathrm{e}^{0{,}1}-1) = 9{,}508$ bậc. Dạng ngắn cho $10 - 0{,}5 = 9{,}5$ bậc.

*(d)* Độ dốc của $kT - \tfrac12\varepsilon$ là $k$ cho mỗi phân tử, nên $C_V = R$ cho một mol. Độ lớn của bậc đã biến mất. Khi nóng, mọi cái thang có bậc đều nhau đều nhận cùng một lượng nhiệt cho thêm một kelvin.
:::

::: solution exr:prt-minus-p-ln-p
*(a)* $q = 1 + \tfrac12 + \tfrac12 = 2$. Các tỉ lệ là $\tfrac12$, $\tfrac14$ và $\tfrac14$.

*(b)* $k\left(\tfrac12\ln2 + \tfrac14\ln4 + \tfrac14\ln4\right) = \tfrac32\,k\ln2 = 1{,}04\,k$.

*(c)* Thừa số là một nửa, nên $\varepsilon/(kT) = \ln2$. Một nửa số phân tử ở trên, nên $U/T = \tfrac12k\ln2$. Cộng với $k\ln q = k\ln2$, ta lại được $\tfrac32\,k\ln2$.

*(d)* Bạn ấy được $k\ln2$. Bạn ấy đã đếm mức chứ không đếm trạng thái. Một phân tử ở mức trên vẫn còn hai trạng thái để chọn. Một nửa số phân tử có quyền chọn này, và nó đáng giá $\tfrac12k\ln2$.
:::

::: solution exr:prt-oxygen-room
*(a)* $7{,}016\times4{,}184 = 29{,}35$ J/(K mol), tức là $3{,}5306\,R$. Phần còn lại là $0{,}0306\,R$.

*(b)* $x = 2239/298{,}15 = 7{,}51$, và cái thang cho $0{,}0309\,R$. Hai số chênh nhau $0{,}0003\,R$, còn chữ số cuối của bảng đáng $0{,}0005\,R$. Chúng hoàn toàn khớp nhau.

*(c)* Chưa, chừng nào bạn còn chưa biết giá trị ấy từ đâu ra. Nếu nó được tính từ phổ bằng cùng một công thức thì ta đang so công thức với chính nó, và tất nhiên phải khớp. Bạn phải tra xem các bảng được lập thế nào, và tìm một phép đo bằng dây đốt. Trong @lab:prt-oxygen-starts-to-shake, ta biết người ta đã dùng dây đốt, nên ở đó mới là một phép thử. Chúng tôi không tra nguồn gốc của giá trị trong bảng.
:::

::: solution exr:prt-two-shapes
*(a)* Thừa số là $\mathrm{e}^{-3000/(8{,}314\times300)} = 0{,}300$. Vậy $q = 1 + 2\times0{,}300 = 1{,}601$, và tỉ lệ là $0{,}601/1{,}601 = 37{,}5$ %.

*(b)* Khi $2\,\mathrm{e}^{-\varepsilon/(kT)} = 1$. Từ đó $T = 3000/(8{,}314\ln2) = 521$ K.

*(c)* $U = 0{,}375\times3000 = 1126$ J/mol. $S = 1126/300 + 8{,}314\ln1{,}601 = 3{,}75 + 3{,}91 = 7{,}66$ J/(K mol).

*(d)* Ở 300 K, nó là $3000 - 300\times8{,}314\ln2 = 1271$ J/mol, nên dạng gập cao hơn và giữ ít phân tử hơn. Ở 521 K, nó bằng không, và mỗi dạng giữ một nửa.
:::

::: solution exr:prt-box-one
*(a)* Lực là năng lượng mà mức tăng thêm cho mỗi mét: $-\mathrm{d}\varepsilon/\mathrm{d}L = 2h^2/(8mL^3) = 2\varepsilon/L$.

*(b)* Khối lượng là $6{,}646\times10^{-27}$ kg. Vậy $\varepsilon = 8{,}26\times10^{-24}$ J, và $\varepsilon/k = 0{,}60$ K. Lực là $1{,}65\times10^{-14}$ N.

*(c)* Tốc độ là $\sqrt{2\varepsilon/m} = 49{,}8$ m/s. Quả bóng cần $2L/v$ cho cả đi lẫn về, nên mỗi giây nó đập vào vách này $2{,}5\times10^{10}$ lần. Mỗi cú đập truyền $2mv$. Lực đẩy trung bình là $2mv\times v/(2L) = mv^2/L = 2\varepsilon/L$, như ở câu (a).

*(d)* Nguyên tử ở trạng thái thấp nhất không bay qua bay lại như quả bóng. Nhưng khi vách tiến vào, nó đẩy mức lên, và việc ấy tốn công. Công chia cho quãng đường là lực. Những cú đập là một bức tranh của lực, còn mức là một bức tranh khác.
:::

::: solution exr:prt-balance
*(a)* $TS$ cao hơn ở mọi nhiệt độ trên không. Vậy $A$ không bao giờ dương. Ví dụ ở 300 K, $U$ là 401, $TS$ là 1680 và $A$ là $-1279$ J/mol.

*(b)* $U - TS$ cho thấy hai thứ kéo ngược nhau: năng lượng thấp và nhiều cách. $-RT\ln q$ giấu cả hai trong một con số, nhưng chỉ cần một bước tính. Vậy hãy nghĩ bằng cách thứ nhất và tính bằng cách thứ hai.

*(c)* Độ dốc là $-S$. Khi rất lạnh, nó bằng không. Khi rất nóng, nó là $-R\ln2$, nên $A$ giảm 5,76 J cho mỗi kelvin.

*(d)* Do chữ $T$ trong $TS$. Entropy đã gần đến điểm cuối, $R\ln2$, và không tăng thêm nữa. Nhưng bây giờ mỗi gói nhiệt làm kho mất ít cách hơn, nên cùng một entropy đáng giá nhiều năng lượng hơn.
:::

::: solution exr:prt-cold-thermometer
*(a)* Ở $0{,}417\times2{,}4 = 1{,}0$ K.

*(b)* Ở 0,62 K, $x = 3{,}87$, và ở 1,77 K, $x = 1{,}36$. Cả hai cho $0{,}30\,R$. Hãy làm tinh thể ấm lên một chút. Nếu nhiệt dung tăng thì bạn đang ở phía lạnh.

*(c)* Phía lạnh. Ở đó nhiệt dung thay đổi nhanh theo nhiệt độ, nên một sai số của nó chỉ gây ra một sai số nhỏ ở $T$.

*(d)* Ở đó đường cong nằm ngang. Nhiệt độ thay đổi một chút thì nhiệt dung chẳng thay đổi gì.
:::

## Cho một buổi tối dài

::: hint exr:prt-spread
Lấy đạo hàm của $\mathrm{e}^{-\varepsilon_i/(kT)}$ theo $T$ thì $\varepsilon_i/(kT^2)$ xuất hiện ở phía trước. Tổng ở tử số thay đổi, và tổng ở mẫu số cũng thay đổi.
:::

::: answer exr:prt-spread
*(a)* $\langle\varepsilon\rangle = \frac{\sum\varepsilon_i\,\mathrm{e}^{-\varepsilon_i/(kT)}}{\sum\mathrm{e}^{-\varepsilon_i/(kT)}}$. Tử số cho $\langle\varepsilon^2\rangle/(kT^2)$. Mẫu số cho $-\langle\varepsilon\rangle\times\langle\varepsilon\rangle/(kT^2)$. Cộng lại là $\sigma^2/(kT^2)$.

*(b)* $\langle\varepsilon\rangle = p\,\varepsilon$ và $\langle\varepsilon^2\rangle = p\,\varepsilon^2$. Vậy $\sigma^2 = p(1-p)\,\varepsilon^2$.

*(c)* $p = 0{,}4011$ và $\varepsilon/(kT) = 0{,}4009$. Tính bằng $k$, nhiệt dung là $0{,}4009^2\times0{,}4011\times0{,}5989 = 0{,}0386$.

*(d)* Khi lạnh, mọi phân tử ở dưới, và không có gì phân tán. Khi nóng, độ phân tán lớn hết mức có thể, $\varepsilon/2$, nhưng nó bị chia cho một $T^2$ lớn. Giữa hai cảnh ấy có một đỉnh. Một mẫu nhận nhiệt khi các phân tử của nó có năng lượng khác nhau. Chương 12 dùng điều này cho cả một mẫu.
:::

::: hint exr:prt-two-humps
Mỗi đỉnh cho một khoảng cách. Hãy nhìn ở 2,5 K và ở 25 K. Với câu (c), bạn cần entropy của hai trạng thái ở một nhiệt độ, tính từ $U/T + R\ln q$.
:::

::: answer exr:prt-two-humps
*(a)* Các đỉnh ở gần 2,5 K và 25 K. Các khoảng cách là $2{,}5/0{,}417 = 6$ K và 60 K.

*(b)* Ở 25 K, cái bướu thứ nhất chưa hết hẳn. Nó vẫn còn cho $0{,}014\,R$. Ở 2,5 K, cái bướu thứ hai không cho gì cả, nên đỉnh thứ nhất có đúng chiều cao.

*(c)* Bạn ấy bỏ sót phần entropy mà loại thứ nhất đã có sẵn ở 5 K. Với $x = 6/5 = 1{,}2$, phần ấy là $\frac{1{,}2}{\mathrm{e}^{1{,}2}+1} + \ln(1+\mathrm{e}^{-1{,}2}) = 0{,}278 + 0{,}263 = 0{,}541$ tính bằng $R$. Đó là 78 % của $R\ln2$. Vậy bạn ấy chỉ thấy một phần năm của cái bướu thứ nhất, và có khi không nhận ra là nó có ở đó.

*(d)* Một cái bướu, cao gấp đôi: $0{,}88\,R$ cho hai mol.
:::

::: hint exr:prt-gap-and-pressure
1 bar là $10^5$ Pa, và 1 cm³ là $10^{-6}$ m³. Vậy 1 bar nhân với 1 cm³ là 0,1 J.
:::

::: answer exr:prt-gap-and-pressure
*(a)* $\mathrm{e}^{-(\Delta E_0 + p\,\Delta V)/(RT)}$.

*(b)* Logarit là $-(\Delta E_0 + p\,\Delta V)/(RT)$, và độ dốc của nó theo $p$ là $-\Delta V/(RT)$. Đó là quy tắc của P3 cho mọi cân bằng: độ dốc của $G$ theo áp suất là thể tích (@eq:gib-slopes). Ở đây nó hiện ra từ những mức di chuyển.

*(c)* 1000 bar nhân với 5 cm³/mol là 500 J/mol, nên khoảng cách thành 3,5 kJ/mol. Thừa số đi từ 0,300 đến 0,246, và tỉ lệ đi từ 23,1 đến 19,7 %.

*(d)* Áp suất đẩy về phía trạng thái cần ít chỗ hơn.
:::

::: hint exr:prt-hidden-hump
Hãy lấy căn bậc ba. Rồi dùng việc đỉnh nằm ở 0,417 khoảng cách.
:::

::: answer exr:prt-hidden-hump
*(a)* $(3{,}65/1944)^{1/3} = 0{,}123$.

*(b)* Đến $0{,}123\times150 = 18{,}5$ K.

*(c)* $18{,}5/0{,}417 = 44$ K, tức là 0,37 kJ/mol. Với một phân tử thì như thế là nhỏ. Một liên kết có hàng nghìn kelvin, và cái bướu của nó sẽ nằm ở nhiệt độ mà tinh thể đã nóng chảy từ lâu. Vì vậy người ta tìm thấy cái bướu của hai trạng thái ở vùng lạnh và với những khoảng cách nhỏ.

*(d)* $1944\times(2/150)^3 = 0{,}0046$ J/(K mol). Cái bướu cao hơn chừng 800 lần, nên không có gì che được nó.
:::

::: hint exr:prt-wrong-row
Với hai trạng thái, $q - 1$ là một thừa số Boltzmann. Logarit của nó là gì?
:::

::: answer exr:prt-wrong-row
*(a)* $T\ln(q-1)$ phải như nhau cho cả sáu, vì nó là khoảng cách tính bằng kelvin, kèm dấu trừ.

*(b)* Sáu giá trị là $-200$, $-200$, $-152$, $-200$, $-200$ và $-200$ K. Con số ở 150 K sai. Khoảng cách là 200 K, nên con số phải là $1 + \mathrm{e}^{-200/150} = 1{,}2636$: một chữ số 2 và một chữ số 3 đã bị đổi chỗ.

*(c)* Từ 100 đến 150 K, người ấy tìm được $8{,}314\times125^2\times\frac{\ln1{,}3626 - \ln1{,}1353}{50} = 474$ J/mol. Từ 150 đến 200 K thì được 20 J/mol. Như thế năng lượng sẽ giảm khi nóng lên, mà điều này không bao giờ xảy ra. Độ dốc làm một sai số nhỏ trong bảng lớn lên, vậy hãy kiểm tra bảng trước.

*(d)* Khi ấy $T\ln(q-1)$ không còn như nhau cho mọi nhiệt độ. Nó đứng ở $-200$ K khi lạnh và tăng lên khi nóng, lúc cánh cửa thứ ba mở ra.
:::
