---
title: Lời giải
source: content/F1-mathematics-for-chemists/12-approximation/solutions.md
source_hash: e67afce0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:the-tangent-stands-in
1. Sau 1 giờ, đường thẳng cho $1 - 0{,}1154 = 0{,}885$. Sau 6 giờ, nó cho $1 - 0{,}692 = 0{,}308$. Nhưng 6 giờ là một chu kì bán rã, nên còn lại 0,50. Đáp số thứ nhất tốt: hàm mũ cho 0,891, và đường thẳng sai 0,7 phần trăm của số ấy. Đáp số thứ hai vô dụng.
2. Thời gian gấp ba thì độ lệch gấp khoảng chín, $9 \times 0{,}0012 = 0{,}011$. Độ lệch chính xác là 0,0107.
3. Tiếp tuyến cho $1 + 0{,}06/2 = 1{,}03$. Đường cong của căn bậc hai càng đi càng thoải, nên nó cong xuống và nằm dưới tiếp tuyến của nó. Đáp số quá cao. Giá trị đúng là 1,0296.
4. Chính giá trị. Ở gần $x = 0$, $\mathrm{e}^x$ khoảng bằng 1, còn $\ln(1+x)$ chỉ khoảng bằng $x$. Cùng một độ lệch là phần $x^2/2$ của số thứ nhất và phần $x/2$ của số thứ hai. Ở $x = 0{,}1$, đó là nửa phần trăm so với năm phần trăm.
:::

::: answer chk:one-more-term
1. $1 - 0{,}2 + 0{,}02 = 0{,}82$. Số hạng tiếp theo là $-0{,}2^3/6 = -0{,}0013$. Vậy giá trị đúng nằm giữa 0,8187 và 0,8200. Nó là 0,81873.
2. Độ cao là 1, độ dốc là 0, và độ cong là $-1$. Vậy $\cos x \approx 1 - x^2/2$. Không có số hạng với $x$, vì tại 0 đường cong nằm ngang.
3. $0{,}05 - 0{,}05^2/2 = 0{,}04875$. Số hạng tiếp theo là $0{,}05^3/3 = 0{,}00004$, nên đáp số đúng đến khoảng bốn chữ số sau dấu phẩy. Giá trị đúng là 0,04879.
4. Không. Độ cứng là độ cong ở đáy thung lũng. Năng lượng để phá liên kết là độ cao của sườn ở rất xa phía ngoài. Hai thung lũng có thể có cùng độ cong mà sâu khác nhau.
5. Không. Đường cong của một lò xo hoàn hảo giống nhau ở hai phía, nên các nguyên tử dao động vào và ra xa như nhau. Trung bình đứng yên tại chỗ. Chỉ số hạng còn thiếu, thứ làm thung lũng dốc hơn ở phía trong, mới đẩy trung bình ra phía ngoài.
:::

::: answer chk:which-term-may-go
1. Trong phương trình thứ nhất, $0{,}001x$ bỏ được. Khi đó $x = 2$, và số hạng bị bỏ là 0,002 bên cạnh 4. Trong phương trình thứ hai, $x^2$ bỏ được. Khi đó $x = 0{,}004$, và số hạng bị bỏ là 0,000016 bên cạnh 4. Con số đứng trước không quyết định điều này. Độ lớn của các số hạng tại nghiệm mới quyết định.
2. Công thức gần đúng quá cao khoảng một nửa của 6 phần trăm, tức 3 phần trăm (chính xác là 3,1). Với pH, đó là 0,013.
3. Có, nếu nước không đáng kể. Giá trị gần đúng $s$ luôn cao hơn $h$, nên $h/c$ nhỏ hơn 0,02.
4. Phương trình trở thành $h^2 = 0$. Acid sẽ không cho chút oxonium nào, và dung dịch sẽ trung tính như nước tinh khiết. Ở đó $K_\mathrm{a}$ là một thừa số, nên không có số hạng lớn hơn nào đứng cạnh nó.
5. Các giá trị nhảy từ bên này sang bên kia, nên đáp số nằm giữa 0,0297 và 0,0299. Cú nhảy đã nhỏ đi khoảng bảy lần, nên giá trị tiếp theo sẽ gần 0,0299.
:::

::: answer chk:digits-that-die
1. Khí có khối lượng 0,187 g. Trong trường hợp xấu nhất, hiệu lệch 0,002 g, tức 1,1 phần trăm.
2. Căn là 1,000100, nên cách thứ nhất cho 0,000100. Cách thứ hai cho $0{,}0002/2{,}0001 = 0{,}000099995$. Cách thứ nhất chỉ giữ được ba chữ số, còn cách thứ hai giữ được tất cả.
3. Với những acid có $K_\mathrm{a}$ nhỏ hơn $c$ rất nhiều. Ở đó căn lớn hơn $K_\mathrm{a}$ nhiều, và phép trừ không làm mất gì. Khi $K_\mathrm{a}$ lớn, căn gần bằng $K_\mathrm{a}$.
4. Bước ấy quá nhỏ. Hai độ cao giống nhau ở gần hết 16 chữ số, và hiệu phần lớn là nhiễu. Trong @fig:apx-valley, sai số tại $10^{-15}$ là 14 phần trăm. Một bước gần $10^{-8}$ tốt hơn nhiều.
5. $c$ lệch 2 phần trăm thì $h$ lệch 1 phần trăm, và với pH đó là 0,004. $\mathrm{p}K_\mathrm{a}$ đã làm tròn cũng thêm chừng ấy. Vậy 2,42 là một đáp số hợp lí, còn hai chữ số cuối không có nghĩa gì.
:::

## Bài tập

::: answer exr:apx-root-tangent
1,02; 0,98 và 10,2. Cả ba đều quá cao.
:::

::: solution exr:apx-root-tangent
Tiếp tuyến là $1 + x/2$. Với $x = 0{,}04$ và $x = -0{,}04$, nó cho 1,02 và 0,98. Với số thứ ba, hãy viết $\sqrt{104} = 10\sqrt{1{,}04}$, khoảng 10,2. Máy tính bỏ túi nói 1,0198; 0,9798 và 10,198. Đường cong của căn cong xuống, nên nó nằm dưới tiếp tuyến ở *cả hai* phía. Một bước sang trái không làm đổi dấu của $x^2$.
:::

::: answer exr:apx-twelve-steps
1. 1,12 theo tiếp tuyến, 1,127 nếu tính chính xác: quá đặc khoảng 13 phần trăm. 2. 37 phần trăm.
:::

::: solution exr:apx-twelve-steps
1. $1{,}01^{12} \approx 1 + 12 \times 0{,}01 = 1{,}12$. Thừa số chính xác là 1,1268. Tiếp tuyến lệch 0,007.
2. $0{,}99^{100} = 0{,}366$, gần $\mathrm{e}^{-1}$. Mỗi bước lấy đi 1 phần trăm số phân tử *vẫn còn đúng*, và số này ít dần. Tổng của các phần trăm chính là tiếp tuyến. Trong câu thứ nhất, tổng ấy là 0,12, nhỏ so với 1. Ở đây nó là 1, và khi ấy tiếp tuyến chẳng dùng được vào việc gì.
:::

::: answer exr:apx-which-tangent
Đường 2 là tiếp tuyến. Đường 1 đến từ hai lần đọc và quá thoải. Đường 3 không phải cả hai.
:::

::: solution exr:apx-which-tangent
Sát điểm P, đường 2 và đường cong đi cùng một hướng, và ở cả hai phía đường thẳng nằm dưới đường cong. Đường 1 gặp lại đường cong ở 5 phút, vậy nó đi qua hai lần đọc, ở 1,5 và ở 5 phút. Độ dốc của nó là −0,45 mmol/L mỗi phút, còn của tiếp tuyến là −0,94. Đường cong thoải dần theo thời gian, nên đường thẳng nối đến một điểm muộn hơn thì quá thoải. Đường 3 đi qua P và ở đó dốc hơn đường cong, nên nó cắt ngang đường cong. Có rất nhiều đường thẳng đi qua P. Chỉ một đường có độ dốc đúng.
:::

::: answer exr:apx-one-percent
Trong khoảng 13 giờ.
:::

::: solution exr:apx-one-percent
$k = \ln 2/2{,}75 = 0{,}252$ mỗi ngày. Giới hạn $(kt)^2/2 = 0{,}01$ cho $kt = 0{,}141$, và đó là 0,56 ngày, tức 13,5 giờ. Với 0,135 lấy từ @ex:apx-polonium thì là 12,8 giờ. Mắt chỉ thấy độ lệch khi nó rộng hơn nét vẽ. Trong hình, một phần trăm của độ cao mảnh hơn thế. Vì vậy hầu hết mọi người đoán một ngày hoặc hơn, mà sau một ngày đường thẳng đã sai 3,8 phần trăm.
:::

::: answer exr:apx-draw-terms
1. 100; −50; +12,5; −2,1. Các tổng là 100; 50; 62,5 và 60,4, còn con số đúng là 60,7. 2. Đường thẳng gạch bỏ 50 vòng tròn, tự nhiên khoảng 39. 3. Đường thẳng gạch bỏ 150 trong 100 vòng tròn.
:::

:::: solution exr:apx-draw-terms
@fig:apx-ans-draw-terms có các thanh ấy. Với $kt = 0{,}5$, mỗi thanh ngắn hơn hẳn thanh trước, và tổng dừng lại ở gần 60,7. Với $kt = 1{,}5$, các số hạng là 100; −150; +112,5 và −56,3 nguyên tử, với các tổng 100; −50; 62,5 và 6,3. Con số đúng là 22,3. Thanh thứ hai dài hơn thanh thứ nhất, và sau bốn số hạng vẫn chưa có gì dừng lại. Một hình vuông có −50 nguyên tử thì không vẽ được. Hình vẽ nói ngay điều mà công thức không nói: bạn đang ở quá xa điểm đầu.

::: figure fig:apx-ans-draw-terms {fig=f1-12-ans-draw-terms width=1}
Các thanh của @exr:apx-draw-terms với $kt = 0{,}5$ và với $kt = 1{,}5$. Đường nét đứt là con số đúng.
:::
::::

::: answer exr:apx-i-got-a-ph
Thiếu phép kiểm tra: $s/c = 0{,}83$. pH đúng là 3,26.
:::

::: solution exr:apx-i-got-a-ph
Công thức cho ra một con số dù điều kiện của nó có đúng hay không, và máy tính bỏ túi không biết điều kiện ấy. Công thức gần đúng chỉ đúng chừng nào một phần nhỏ của acid đã phân li. Hãy chia đáp số cho nồng độ: $8{,}3\times10^{-4}/0{,}0010 = 0{,}83$, vậy số hạng đã bỏ không hề nhỏ. Theo @ex:apx-hf, pH là 3,26, và một pH bằng 3,08 trông cũng hợp lí như thế. Vì vậy "hợp lí" không phải là phép kiểm tra.
:::

::: answer exr:apx-base
1. $1{,}33\times10^{-3}$ và $1{,}33\times10^{-4}$ mol/L hydroxide, với $s/c$ = 0,013 và 0,13. 2. Khoảng 0,003 và 0,03. 3. Quá cao.
:::

::: solution exr:apx-base
1. $K_\mathrm{b} = 10^{-4{,}75} = 1{,}78\times10^{-5}$. Căn của $1{,}78\times10^{-6}$ và của $1{,}78\times10^{-8}$ là 0,00133 và 0,000133. Tính theo phần của $c$, đó là 1,3 và 13 phần trăm.
2. Một nửa phần ấy là sai số của hydroxide, 0,67 và 6,7 phần trăm. Theo @ex:apx-percent, 2,3 phần trăm ứng với 0,01 của pH. Như vậy được 0,003 và 0,03. Phương trình bậc hai cho 0,0029 và 0,029.
3. Công thức gần đúng cho quá nhiều hydroxide. Tích của hai ion là cố định, nên nó cho quá ít oxonium, và pH quá cao. Với acid, nó cho quá nhiều oxonium. Vẫn là một lỗi ấy, nhìn từ đầu kia của thang.
:::

::: answer exr:apx-two-steps
$1{,}349\times10^{-3}$, rồi $1{,}255\times10^{-3}$ và $1{,}2615\times10^{-3}$. Giá trị đúng nằm giữa hai số cuối, và nó là $1{,}261\times10^{-3}$ mol/L.
:::

::: solution exr:apx-two-steps
$K_\mathrm{a} = 10^{-3{,}74} = 1{,}820\times10^{-4}$, và $x_0 = \sqrt{1{,}820\times10^{-6}} = 1{,}349\times10^{-3}$. Khi đó $x_1 = \sqrt{K_\mathrm{a}\,(0{,}010 - 0{,}001349)} = 1{,}255\times10^{-3}$ và $x_2 = \sqrt{K_\mathrm{a}\,(0{,}010 - 0{,}001255)} = 1{,}2615\times10^{-3}$. Các giá trị nhảy qua giá trị đúng, nên nó nằm giữa $x_1$ và $x_2$.

Khoảng 12,6 phần trăm đã phân li. Thừa số là $-0{,}126/(2 \times 0{,}874) = -0{,}072$. Giá trị đầu quá cao khoảng 7 phần trăm. Vậy $x_1$ phải quá thấp 0,5 phần trăm, và $x_2$ quá cao khoảng 0,04 phần trăm. Phương trình bậc hai cho $1{,}2610\times10^{-3}$, và $x_2$ cao hơn số ấy 0,036 phần trăm.
:::

::: answer exr:apx-small-pressure
2. Quá thấp, khoảng một nửa của $\Delta p/p$. 3. 50,1 J so với 49,6 J, và 553 J so với 496 J.
:::

::: solution exr:apx-small-pressure
1. Viết $y = \Delta p/p$. Logarit là $\ln\dfrac{1}{1 - y} = -\ln(1 - y) \approx y$. Vậy công khoảng $nRT\,\Delta p/p$. Định luật khí nói $nRT/p = V$, và còn lại $V\,\Delta p$.
2. Số hạng tiếp theo của $-\ln(1 - y)$ là $+y^2/2$. Mọi số hạng sau đó cũng mang dấu cộng, nên $V\,\Delta p$ quá thấp. Phần còn thiếu là $y^2/2$ bên cạnh $y$, tức phần $y/2$.
3. $nRT = 2479$ J. Với $y = 0{,}02$, công chính xác là 50,1 J và giá trị gần đúng là 49,6 J, quá thấp 1,0 phần trăm. Với $y = 0{,}2$, chúng là 553 và 496 J, và giá trị gần đúng quá thấp 10 phần trăm. Cả hai lần đó là $y/2$.
:::

::: answer exr:apx-four-acids
A dưới 1 phần trăm, C dưới 5 phần trăm, B và D hơn thế. D hỏng vì nước. Trong B, 25 trên 40 hạt đã phân li, trong C là một trên 40.
:::

::: solution exr:apx-four-acids
1. A có $\mathrm{p}K_\mathrm{a}$ 4,76 và 0,1 mol/L, B có 2,0 và 0,01, C có 3,16 và 1, D có 9,25 và 0,00001. Tính $c/K_\mathrm{a}$, ta được 5750 với A, 1 với B và 1450 với C. Theo @eq:apx-rule, 380 là biên của 5 phần trăm *đã phân li* và 2450 là biên của 2 phần trăm. Vậy A sai dưới 1 phần trăm (0,7) và C hơn một chút (1,3). B quá cao 62 phần trăm.
2. D có $c/K_\mathrm{a}$ rất lớn, và hầu như chẳng phân li chút nào. Nhưng $K_\mathrm{a}c = 5{,}6\times10^{-15}$ nhỏ hơn $K_\mathrm{w}$. Công thức gần đúng cho $7{,}5\times10^{-8}$, ít oxonium hơn cả nước tinh khiết. Số hạng đã bị bỏ là hydroxide. Có nó thì $h = \sqrt{K_\mathrm{a}c + K_\mathrm{w}} = 1{,}25\times10^{-7}$, và công thức gần đúng quá thấp 40 phần trăm.
3. Trong B, $f = 0{,}62$, nên 25 trên 40 hạt đã phân li. Trong C, $f = 0{,}026$, và đó là một trên 40. Dung dịch C có nhiều acid hơn B một trăm lần, mà trên hình nó trông gần như còn nguyên.
:::

::: answer exr:apx-spring-from-curve
Khoảng 0,295 kJ/mol cho mỗi pm², tức 490 N/m.
:::

::: solution exr:apx-spring-from-curve
Các số đọc là 17,5 kJ/mol ở bên trái và 12 ở bên phải. Từ $E = \tfrac{1}{2}k_\mathrm{s}x^2$ với $x^2 = 100$, chúng cho 0,35 và 0,24. Ở @eq:apx-well, số hạng tiếp theo có $x^3$. Nó dương ở bên trái và âm ở bên phải, với cùng độ lớn. Khi lấy trung bình hai bên, nó triệt tiêu. Trung bình là 14,75 kJ/mol, nên $k_\mathrm{s} = 2 \times 14{,}75/100 = 0{,}295$ kJ/mol cho mỗi pm², và $0{,}295 \times 1661 = 490$ N/m.

Đường cong được vẽ với 480 N/m. 2 phần trăm còn lại là do số hạng có $x^4$, vốn cùng dấu ở cả hai phía. Nếu đọc ở 5 pm thì phần ấy nhỏ đi bốn lần, nhưng khi đó bạn phải đọc những năng lượng nhỏ hơn trên cùng tờ giấy. Lại là thung lũng của @sec:apx-valley.
:::

::: answer exr:apx-ten-digits
Ngay cả một chữ số cũng không chắc. Giọt acid đã thêm khoảng $2\times10^{-6}$ mol/L, đâu đó giữa 1,1 và $3{,}4\times10^{-6}$.
:::

::: solution exr:apx-ten-digits
*Lỗi thứ nhất.* Các chữ số trên màn hình của máy tính đã bị chép nguyên. pH bằng 4,32 có thể là bất cứ số nào từ 4,315 đến 4,325. Đó là 1,2 phần trăm của $h$ về mỗi phía. Vậy số thứ nhất là $4{,}8\times10^{-5}$, và số thứ hai là $5{,}0\times10^{-5}$.

*Lỗi thứ hai.* Hai số khác nhau 5 phần trăm đã đem trừ cho nhau, rồi hiệu được tin như chính hai số ấy. Mỗi số có độ không đảm bảo khoảng $0{,}06\times10^{-5}$. Trong trường hợp xấu nhất, hiệu có độ không đảm bảo $0{,}11\times10^{-5}$, mà bản thân nó chỉ là $0{,}23\times10^{-5}$.

*Câu viết lại.* "Oxonium tăng khoảng $2\times10^{-6}$ mol/L. Với màn hình này, chúng em chỉ biết nó nằm giữa 1,1 và $3{,}4\times10^{-6}$ mol/L." Muốn biết rõ hơn, bạn ấy cần một màn hình có thêm một chữ số, hoặc một giọt lớn hơn.
:::

::: answer exr:apx-four-digits
1. $1\times10^{-7}$ mol/L. 2. $1{,}404\times10^{-7}$ mol/L. 3. Chưa đầy một chữ số so với ba.
:::

::: solution exr:apx-four-digits
1. Căn là $R = 7{,}118\times10^{-4}$. Hiệu là $R - K_\mathrm{a} = 0{,}198\times10^{-4}$, còn ba chữ số, và $h = 9{,}9\times10^{-6}$. Khi đó $c - h = 0{,}1\times10^{-6}$, có một chữ số.
2. $2K_\mathrm{a}c = 1{,}384\times10^{-8}$ và $K_\mathrm{a} + R = 1{,}404\times10^{-3}$, nên $h = 9{,}858\times10^{-6}$. Khi đó $h^2/K_\mathrm{a} = 1{,}404\times10^{-7}$.
3. Cách thứ nhất quá thấp 29 phần trăm. Phép trừ đầu làm mất một hai chữ số, và phép trừ thứ hai làm mất nốt phần còn lại. Cách thứ hai sai một đơn vị ở chữ số thứ tư. Cả hai dùng cùng một $R$, và trong cả hai $R$ được làm tròn ở cùng một chỗ.
:::

::: answer exr:apx-one-degree
2. 6,6 phần trăm. 3. Nó nói −0,35. Với tiếp tuyến ở bên trong số mũ, tốc độ bằng 0,26 của tốc độ đầu, và tính chính xác thì là 0,23.
:::

::: solution exr:apx-one-degree
1. Độ dốc của $\ln k$ là $E_\mathrm{a}/(RT^2)$ (@eq:slo-arrhenius). Vậy làm lạnh $\Delta T$ thì $\ln k$ thay đổi khoảng $-u$ với $u = E_\mathrm{a}\,\Delta T/(RT^2)$. Tốc độ nhân với $\mathrm{e}^{-u} \approx 1 - u$.
2. $u = 50\,000/(R \times 298{,}15^2) = 0{,}0676$ cho một kelvin. Tiếp tuyến nói chậm hơn 6,8 phần trăm, và tỉ số chính xác nói 6,6.
3. Với 20 kelvin, $u = 1{,}35$. Đường thẳng cho $1 - 1{,}35 = -0{,}35$, mà không tốc độ nào âm. Trong câu 1 có hai tiếp tuyến, một cho $\ln k$ và một cho $\mathrm{e}^{-u}$. Ở đây tiếp tuyến thứ hai đã hỏng, vì 1,35 không nhỏ so với 1. Tiếp tuyến thứ nhất vẫn có ích: $\mathrm{e}^{-1{,}35} = 0{,}26$. Tỉ số chính xác là 0,23. Khi bỏ một thứ, hãy bỏ nó ở nơi nó gây hại ít nhất.
:::

::: answer exr:apx-take-twice
Theo kết quả này, yên tâm đến $x = \ln 2 = 0{,}69$, còn thật ra là đến 2,3.
:::

::: hint exr:apx-take-twice
Leo từ dưới lên, như ở @der:apx-tangent. Hãy so các độ dốc trước, và trước đó nữa là độ dốc của các độ dốc. Với phía trên, bắt đầu từ $\mathrm{e}^x - 1 < x\,\mathrm{e}^x$. Vì sao điều này đúng?
:::

::: solution exr:apx-take-twice
Mọi đại lượng ở đây đều bằng không tại $x = 0$. Vậy cái nào có độ dốc lớn hơn thì luôn ở phía trên.

*Phía dưới.* Với $x > 0$, ta có $\mathrm{e}^x > 1$. Vế trái là độ dốc của $\mathrm{e}^x - 1$, còn vế phải là độ dốc của $x$. Vậy $\mathrm{e}^x - 1 > x$. Hai vế này là độ dốc của $\mathrm{e}^x - 1 - x$ và của $x^2/2$. Vậy số thứ nhất lại lớn hơn, và leo thêm một bậc nữa ta được $M > x^3/6$.

*Phía trên.* Độ dốc của $x\,\mathrm{e}^x$ là $\mathrm{e}^x + x\,\mathrm{e}^x$, lớn hơn $\mathrm{e}^x$. Vậy $\mathrm{e}^x - 1 < x\,\mathrm{e}^x$. Độ dốc của $\tfrac{1}{2}x^2\mathrm{e}^x$ là $x\,\mathrm{e}^x$ cộng với một lượng dương, nên $\mathrm{e}^x - 1 - x < \tfrac{1}{2}x^2\mathrm{e}^x$. Cũng như thế, $M < \tfrac{1}{6}x^3\mathrm{e}^x$.

*Đến đâu.* Phần thiếu nhỏ hơn hai lần số hạng ấy chừng nào $\mathrm{e}^x < 2$, tức là đến $x = 0{,}69$. Trong hình, phần thiếu chỉ chạm 2 ở $x = 2{,}3$. Giới hạn ấy đúng nhưng rộng tay. Với $x$ nhỏ, phần thiếu khoảng $1 + x/4$ lần số hạng ấy, vì số hạng tiếp theo của chuỗi là $x^4/24$.
:::

::: answer exr:apx-best-step
1. Theo bình phương. 3. Một bước gần $10^{-5}$, với 10 đến 11 chữ số tốt.
:::

::: hint exr:apx-best-step
Viết chuỗi cho hai độ cao, một với $+s$ và một với $-s$, rồi trừ. Trên hình vẽ, mỗi luỹ thừa của $s$ là một đường thẳng. Với mỗi phía của thung lũng, bạn cần một điểm và độ dốc.
:::

:::: solution exr:apx-best-step
1. Bước nhỏ đi mười lần thì sai số nhỏ đi một trăm lần, vậy nó giảm theo $s^2$. Theo @eq:apx-second, hai độ cao là $f + f's + \tfrac{1}{2}f''s^2$ và $f - f's + \tfrac{1}{2}f''s^2$, trong đó các dấu phẩy chỉ độ dốc và độ cong. Trong hiệu, độ cong triệt tiêu. Phần còn lại đến từ lập phương, và với $\mathrm{e}^x$ đó là phần $s^2/6$. Với $s = 0{,}1$, nó là 0,00167.
2. Phía bên phải là một đường thẳng đi lên hai bậc cho mỗi bậc sang phải. Nó đi qua 0,00167 tại $s = 0{,}1$. Phía bên trái đi xuống một bậc cho mỗi bậc sang phải, và nó đi qua $10^{-6}$ tại $s = 10^{-10}$. @fig:apx-ans-best-step vẽ cả hai.
3. Hai đường gặp nhau khi $s^2/6 = 10^{-16}/s$, nên $s^3 = 6\times10^{-16}$ và $s = 8\times10^{-6}$. Điểm thấp nhất của tổng nằm gần đó, tại $s = \sqrt[3]{3\times10^{-16}} = 7\times10^{-6}$. Ở đó sai số là $2\times10^{-11}$, giữa 10 và 11 chữ số tốt.

Thêm một điểm ở phía bên kia đã cho bạn thêm hơn hai chữ số, trên cùng một máy tính. Bước tốt nhất đã *lớn* hơn, vì độ cong không còn quấy rầy nữa.

::: figure fig:apx-ans-best-step {fig=f1-12-ans-best-step width=1}
Hai thung lũng của @exr:apx-best-step. Các chấm màu lục được tính với 16 chữ số. Hai đường thẳng là $s^2/6$ và $10^{-16}/s$.
:::
::::

::: answer exr:apx-one-partner-in-excess
1. Giữa 0,500 và 0,536. 3. $n$ = 20 là đủ.
:::

::: hint exr:apx-one-partner-in-excess
A chỉ có thể dùng hết nhiều nhất $[\ce{A}]_0$ của B. Với câu thứ hai, hãy chia phương trình tốc độ cho $[\ce{A}]$. Khi đó một vế là độ dốc của $\ln[\ce{A}]$, và diện tích dưới $[\ce{B}]$ cho biết nó thay đổi bao nhiêu.
:::

::: solution exr:apx-one-partner-in-excess
1. $[\ce{B}]$ bắt đầu ở $n[\ce{A}]_0$. Nó giảm nhiều nhất là $[\ce{A}]_0$, xuống phần $1 - 1/n$. Vậy phần A nằm giữa $\mathrm{e}^{-u}$ và $\mathrm{e}^{-u(1 - 1/n)}$. Tại $u = \ln 2$ với $n = 10$, đó là $0{,}500$ và $2^{-0{,}9} = 0{,}536$. Để biết điều này không phải giải phương trình nào.
2. Theo công thức đơn giản, khi $u$ có giá trị $s$ thì phần $1 - \mathrm{e}^{-s}$ của A đã hết. Lượng B đã hết cũng bằng thế, nên $[\ce{B}]/[\ce{B}]_0 \approx 1 - (1 - \mathrm{e}^{-s})/n$. Độ dốc của $\ln[\ce{A}]$ theo $s$ là số đối của con số này. Diện tích từ 0 đến $u$ là
$$ \ln\frac{[\ce{A}]}{[\ce{A}]_0} \approx -\int_0^u\left(1 - \frac{1 - \mathrm{e}^{-s}}{n}\right)\mathrm{d}s = -u + \frac{u - 1 + \mathrm{e}^{-u}}{n}. $$
3. Tại $u = \ln 2$, phân số là $(0{,}693 - 1 + 0{,}5)/n = 0{,}193/n$. Phần còn lại lớn hơn một nửa theo thừa số $\mathrm{e}^{0{,}193/n} \approx 1 + 0{,}193/n$. Muốn có 1 phần trăm thì $n$ phải là 19,3, vậy hãy lấy 20. Với $n = 10$, công thức cho 0,5098, còn nghiệm chính xác là 0,5096.

Sai số lớn dần theo thời gian. Sau năm chu kì bán huỷ, $u = 3{,}47$, và phân số là $2{,}5/n$. Khi ấy ngay cả $n = 20$ cũng để lại sai số 13 phần trăm, nhưng là của một lượng chỉ còn 3 phần trăm lúc đầu.
:::

::: answer exr:apx-when-steps-fail
2. $c/K_\mathrm{a} = 0{,}75$. 3. Thừa số là $-2(1 - f)/f$, và các bước dừng lại ở đáp số khi hơn hai phần ba đã phân li.
:::

::: hint exr:apx-when-steps-fail
Với câu thứ hai, dùng @eq:apx-rule. Với câu thứ ba, làm như ở @der:apx-steps: thay $x_\text{cũ} = h(1 + e)$ vào, và bỏ $e^2$.
:::

::: solution exr:apx-when-steps-fail
1. Các đoạn thẳng đứng đi từ giá trị cũ trên đường chéo đến đường cong. Đó là một lần dùng @eq:apx-steps. Các đoạn nằm ngang mang giá trị mới trở về đường chéo, và ở đó nó thành giá trị cũ của vòng sau. Ở bên trái, đường gấp khúc xoắn vào chỗ hai đường cắt nhau, và đó là đáp số. Ở bên phải, nó bắt đầu ngay gần đáp số rồi xoắn ra ngoài. Ở đó đường cong dốc hơn đường chéo.
2. Với $f = 2/3$, @eq:apx-rule cho $c/K_\mathrm{a} = (1/3)/(4/9) = 0{,}75$. Công thức gần đúng là $s = \sqrt{K_\mathrm{a}c}$. Khi $c$ nhỏ hơn $K_\mathrm{a}$, số này lớn hơn $c$. Khi đó $c - s$ âm và không có căn. Vậy giữa $0{,}75\,K_\mathrm{a}$ và $K_\mathrm{a}$, các bước vẫn sẽ dừng lại ở đáp số, nhưng công thức gần đúng là điểm xuất phát tồi. Ở đó hãy bắt đầu với $2c/3$. Dù vậy vẫn chậm: để có sáu chữ số tốt, cần khoảng 60 vòng khi $c$ gần $K_\mathrm{a}$ và khoảng 200 vòng tại $0{,}8\,K_\mathrm{a}$. Phương trình bậc hai là cách tốt hơn.
3. Thay $x_\text{cũ} = h(1 + e)$ vào và dùng $h = c - h^2/K_\mathrm{a}$:
$$ x_\text{mới} \approx c - \frac{h^2}{K_\mathrm{a}}(1 + 2e) = h\left(1 - \frac{2h}{K_\mathrm{a}}\,e\right). $$
Từ @der:apx-steps ta có $K_\mathrm{a}/h = f/(1 - f)$, nên thừa số là $-2(1 - f)/f$. Độ lớn của nó nhỏ hơn 1 khi $2 - 2f < f$, tức là khi $f > 2/3$. Hai cách chia nhau công việc, và đường biên là một. Ngay tại đường biên thì không cách nào dừng lại, và bạn dùng phương trình bậc hai.
:::
