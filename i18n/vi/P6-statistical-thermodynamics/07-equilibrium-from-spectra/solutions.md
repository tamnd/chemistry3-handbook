---
title: Lời giải
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/solutions.md
source_hash: 99cf82f1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:keq-three-letters
*(a)* Nửa bên trái mang chữ nào cũng được. Nửa bên phải mang cùng chữ ấy trong một trên ba trường hợp. Vậy có chừng 100 thẻ mang hai chữ giống nhau. (Chính xác là 199 trên 599, và như thế cho 99,7.)

*(b)* AB chiếm hai trong chín góc, tức 67 trong 300 tấm thẻ.

*(c)* AA, BB và AB theo tỉ lệ 1 : 1 : 2, nên hằng số vẫn là 4. Chữ cái thứ ba lấy bớt thẻ của cả ba loại như nhau.
:::

::: answer chk:keq-which-side
Khi lạnh thì cái sàn thấp hơn thắng, khi nóng thì các bậc sát nhau hơn thắng. *(1)* X có sàn thấp hơn, Y có các bậc sát hơn: X khi lạnh, Y khi nóng. *(2)* Y có cả hai. Nó được ưa ở mọi nhiệt độ. *(3)* Y có sàn thấp hơn, X có các bậc sát hơn: Y khi lạnh, X khi nóng.
:::

::: answer chk:keq-other-isotopes
Chlorine gần nhất, với 3,9999. Nitơ có 3,996 và hydrogen có 3,26. Điều đáng kể là *tỉ số* của hai khối lượng. Nó là 2 với hydrogen, 1,07 với nitơ và 1,06 với chlorine. Liên kết của chlorine cũng mềm hơn của nitơ, nên các sàn của nó nằm sát nhau hơn.
:::

::: answer chk:keq-largest-factor
$K$ của người bạn lớn gấp 1,5 lần. Trước hết là cái sàn: nó đứng trên số mũ, và chỉ cần 2,3 kJ/mol là đủ gây ra lỗi này. Rồi đến chuyển động quay của $\ce{H2}$: người ấy có quên các trọng số, hay quên số 2 không? Quên số 2 sẽ cho một thừa số 2, và như thế là quá nhiều. Sau cùng là các khối lượng. Người ta biết chúng đến nhiều chữ số, và ở đây chỉ có phép tính là sai được.
:::

::: answer chk:keq-low-pressure
*(a)* Tăng. *(b)* $K$ giữ nguyên. Nó chỉ phụ thuộc vào nhiệt độ. *(c)* Phần đã tách đi từ 0,028 lên 0,27. Vậy trong hình thứ hai, cứ chừng bốn phân tử phải có một phân tử đã tách.
:::

## Những bước đầu tiên

::: solution exr:keq-unequal-heaps
*(a)* Nửa thứ nhất có 5 bạn để ghép. Khi đó còn bốn nửa phải ghép thành hai cặp, theo 3 cách. Vậy có 15 cách.

*(b)* Hai chữ D là một cặp, còn bốn chữ H ghép thành cặp theo 3 cách: 3 trong 15.

*(c)* Trong 12 cách còn lại có hai thẻ HD. Trung bình là $24/15 = 1{,}6$.

*(d)* Có 120 nửa mang chữ H và 80 nửa mang chữ D. HD: $120\times80/199 = 48{,}2$. HH: $(120 - 48{,}2)/2 = 35{,}9$. DD: 15,9. Hằng số là $48{,}24^2/(35{,}88\times15{,}88) = 4{,}08$. Đó lại là 4, chỉ lệch đi vì chồng thẻ nhỏ. Phần của mỗi loại phụ thuộc vào những gì bạn bỏ vào, còn hằng số thì không. Chính vì thế mà nó có ích.
:::

::: solution exr:keq-chlorine
*(a)* 35 với 35: $\tfrac34\times\tfrac34 = \tfrac{9}{16}$. 35 với 37, cả hai cách: $2\times\tfrac34\times\tfrac14 = \tfrac{6}{16}$. 37 với 37: $\tfrac{1}{16}$. Các phần là 56, 38 và 6 %. Ba cột cao theo tỉ lệ 9 : 6 : 1.

*(b)* $6^2/(9\times1) = 4$.

*(c)* 35 và 37 khác nhau 6 %, còn 1 và 2 khác nhau hai lần. Vậy các sàn của chlorine gần như triệt tiêu nhau. Các bậc quay của nó cũng nhỏ đến mức các tổng rất dài, và công thức ngắn là đúng.
:::

::: solution exr:keq-heavy-nitrogen
*(a)* $29{,}0032^2/(28{,}0062\times30{,}0002) = 1{,}001183$, và luỹ thừa 3/2 của số này là 1,00177.

*(b)* Cái sàn cho $\mathrm{e}^{-4{,}10/(8{,}314\times300)} = 0{,}99836$. Vậy $K = 1{,}00177\times3{,}99528\times0{,}99836 = 3{,}996$.

*(c)* $\mathrm{e}^{-4{,}10/(8{,}314\times77{,}4)} = 0{,}99365$, và $K = 3{,}977$.

*(d)* Lệch 0,004. Đó là ít hơn HD chừng 180 lần.
:::

::: solution exr:keq-one-kilojoule
*(a)* $\mathrm{e}^{1000/(8{,}314T)}$ là 1,50; 1,13 và 1,06.

*(b)* $RT\ln1{,}1$ là 236 J/mol ở 298 K và 792 J/mol ở 1000 K.

*(c)* 0,06 %. Vì thế mà khó tính được các hằng số ở nhiệt độ phòng khi có liên kết mạnh đứt ra.
:::

## Hai ý cùng một lúc

::: solution exr:keq-hd-fifty
*(a)* HD: 1; 0,2295; 0,0022; tổng 1,2317. $\ce{H2}$: 0,2500; 0,0740; tổng 0,3240. $\ce{D2}$: 0,6667; 0,1789; 0,0191; tổng 0,8647. Ba số hạng là đủ.

*(b)* Khối lượng 1,193, quay $1{,}2317^2/(0{,}3240\times0{,}8647) = 5{,}41$, sàn $\mathrm{e}^{-655/(8{,}314\times50)} = 0{,}207$. Vậy $K = 1{,}34$.

*(c)* $\sqrt{1{,}34} = 1{,}158$ và $x = 1{,}158/3{,}158 = 0{,}367$.

*(d)* Chuyển động quay cho $1/(\tfrac14\times\tfrac69) = 6$, và sàn cho $3{,}8\times10^{-4}$. Vậy $K = 0{,}0027$, và 2,5 % số phân tử là HD. Ở 0 K, $K$ là 0. Chỉ cái sàn thấp hơn có phân tử. Điều này đúng cho một chất khí có vô vàn thời gian, và ở 10 K không chất khí thật nào có được như thế.
:::

::: solution exr:keq-iodine-thin
*(a)* $x = \sqrt{K/(K + 4p)}$ cho 0,088 ở 0,1 bar và 0,27 ở 0,01 bar.

*(b)* $x^2 = \tfrac14$ nghĩa là $K + 4p = 4K$, nên $p = \tfrac34K = 2{,}3\times10^{-3}$ bar.

*(c)* Với $x = \tfrac12$ thì có nửa mol phân tử và một mol nguyên tử. Vậy $p(\ce{I2}) = p/3 = 7{,}8\times10^{-4}$ bar và $p(\ce{I}) = 1{,}55\times10^{-3}$ bar. $K = (1{,}55\times10^{-3})^2/(7{,}8\times10^{-4}) = 3{,}1\times10^{-3}$. Thế là khớp.

*(d)* Không thay đổi. Các áp suất của $\ce{I}$ và $\ce{I2}$ vẫn như cũ. Trong @eq:keq-share-split, $p$ là áp suất của iodine chứ không phải của cả hỗn hợp khí.
:::

::: solution exr:keq-heat-of-splitting
*(a)* Nguyên tử: $\tfrac32RT$. Phân tử: $\tfrac32RT + RT + U_\mathrm{vib}$ với $U_\mathrm{vib} = R\theta_\mathrm{v}/(\mathrm{e}^{\theta_\mathrm{v}/T} - 1)$.

*(b)* $2(\tfrac32RT + RT) - (\tfrac52RT + U_\mathrm{vib} + RT) = \tfrac32RT - U_\mathrm{vib}$. Ở 1273 K, $RT$ là 10,58 kJ/mol và $U_\mathrm{vib} = 9{,}36$ kJ/mol. Vậy $\Delta H^\circ = 148{,}8 + 15{,}9 - 9{,}4 = 155{,}3$ kJ/mol.

*(c)* $\ln(0{,}499/0{,}0480) = 2{,}341$ và $1/1173{,}15 - 1/1373{,}15 = 1{,}2415\times10^{-4}$ K⁻¹. Như thế cho 156,8 kJ/mol.

*(d)* Chúng lệch nhau 1,5 kJ/mol. Tỉ số của hai hằng số phải sai $1{,}5\times10^3\times1{,}24\times10^{-4}/8{,}314 = 0{,}022$. Hai phần trăm là ít hơn mức ta có thể đòi hỏi ở một cái bình 1100 °C.
:::

::: solution exr:keq-para-as-reaction
*(a)* Mức thấp nhất của ortho là $J = 1$: $\Delta E_0 = 2R\theta_\mathrm{r} = 1419$ J/mol.

*(b)* Khối lượng, chỗ rộng và dao động. Chỉ có chuyển động quay là khác.

*(c)* Tính từ sàn của chính mình, ortho có $9(1 + \tfrac{7}{3}\mathrm{e}^{-10\theta_\mathrm{r}/T} + \ldots)$, tức 9,000, còn para có $1 + 5\,\mathrm{e}^{-6\theta_\mathrm{r}/T} = 1{,}0067$. Sàn cho $\mathrm{e}^{-2{,}2066} = 0{,}1101$. Vậy $K = 0{,}984$, và phần para là $1/1{,}984 = 50{,}4$ %, như trong Chương 6.

*(d)* 3. Cứ hai mức thì một mức là của ortho, và nó có ba trạng thái spin. Đó là một con số, còn cái giá đã biến mất.
:::

::: solution exr:keq-is-it-a-test
*(a)* $\Delta H^\circ = 53{,}00 - 62{,}42 = -9{,}42$ kJ/mol. $\Delta S^\circ = 413{,}180 - 391{,}367 = 21{,}813$ J/(K mol). $\Delta G^\circ = -9{,}42 - 6{,}50 = -15{,}92$ kJ/mol, và $K = \mathrm{e}^{6{,}42} = 616$.

*(b)* Trong vòng 0,2 %.

*(c)* Các entropy từ đâu ra? Với ba chất khí nhỏ này, người ta đã tính chúng từ các cái thang, cũng bằng những tổng ấy. Và chúng tôi đã lấy cái sàn từ các nhiệt trong chính bảng ấy. Vậy hai con số là *cùng một* con số, và sự khớp nhau chỉ thử phép tính của chúng tôi.

*(d)* Các bình năm 1899, và tốt hơn nữa là bình thạch anh năm 1910, vì ở đó cái sàn cũng đến từ ánh sáng.
:::

::: solution exr:keq-hot-nitrogen
*(a)* Chỗ rộng là $kT/p^\circ = 4{,}142\times10^{-25}$ m³. Nguyên tử: $\Lambda = 8{,}517$ pm, và $4\times6{,}705\times10^8 = 2{,}68\times10^9$. Phân tử: $\Lambda = 6{,}022$ pm, và $1{,}896\times10^9\times524\times1{,}49 = 1{,}48\times10^{12}$.

*(b)* Tỉ số $4{,}86\times10^6$, sàn $\mathrm{e}^{-37{,}75} = 4{,}0\times10^{-17}$, nên $K = 2{,}0\times10^{-10}$.

*(c)* Khi phần đã tách nhỏ thì $x = \sqrt{K/(4p)} = 7{,}8\times10^{-6}$. Đó là tám phân tử trong một triệu.

*(d)* Gần $3\times10^8$ lần. Cái sàn đã làm việc ấy: $37{,}75$ trên số mũ thành 18,9, và chỉ riêng điều đó cho $1{,}6\times10^8$. Tỉ số của các trạng thái còn chưa tăng gấp đôi.
:::

::: solution exr:keq-stiff-and-loose
*(a)* X: 0, 200, 400, 600, 800 cm⁻¹. Y bắt đầu ở 2,0 kJ/mol, tức 167 cm⁻¹, và từ đó cứ 50 cm⁻¹ lại có một mức.

*(b)* Các bậc là 287,8 và 71,9 K. Ở 100 K, $q_\mathrm{X} = 1{,}060$ và $q_\mathrm{Y} = 1{,}950$. Sàn cho 0,0902, tỉ số là 0,166, và phần của Y là 14 %. Ở 300 K, các tổng là 1,621 và 4,690, sàn cho 0,449, tỉ số là 1,30, và phần của Y là 56 %.

*(c)* Các tổng tiến đến $T$ chia cho bậc. Vậy tỉ số của chúng tiến đến 4, và phần của Y tiến đến 80 %.

*(d)* 14 chấm trong 100, và 56 chấm trong 100. Các chấm hai màu trộn lẫn vào nhau. Chúng là một chất khí.
:::

## Cho một buổi tối dài

::: hint exr:keq-four
$1/\Lambda^3$ đi theo $M^{3/2}$. Momen quán tính là $\mu r^2$, và $\theta_\mathrm{v}$ đi theo $\sqrt{k_\mathrm{f}/\mu}$.
:::

::: answer exr:keq-four
*(a)* Bay: $M^{3/2}$. Quay: $T/(s\,\theta_\mathrm{r})$ đi theo $\mu/s$. Dao động: $T/\theta_\mathrm{v}$ đi theo $\mu^{1/2}$.

*(b)* $M^{3/2}\mu^{3/2}/s = (M\mu)^{3/2}/s = (m_\mathrm{A}m_\mathrm{B})^{3/2}/s$.

*(c)* Trên tử số là $(m_\mathrm{A}m_\mathrm{B})^3$, dưới mẫu số là $m_\mathrm{A}^3m_\mathrm{B}^3/(2\times2)$. Mọi khối lượng triệt tiêu, và còn lại 4.

*(d)* Cái sàn. $\Delta E_0$ là một số J/mol cố định, còn $RT$ tăng mãi không dừng. Vậy thừa số ấy tiến đến 1.

*(e)* Khối lượng của các *nguyên tử* tách ra từng cái một, $m_\mathrm{A}^{3/2}$ cho mỗi nguyên tử A, dù nó ngồi ở đâu. Một thừa số như thế thuộc về nguyên tử chứ không thuộc về phân tử. Hai vế của phản ứng có cùng những nguyên tử ấy.
:::

::: hint exr:keq-three-hydrogens
Với ammonia, hãy xếp ba chữ cái thành một hàng. HHD, HDH và DHH là cùng một phân tử.
:::

::: answer exr:keq-three-hydrogens
*(a)* $\ce{H2O}$ và $\ce{D2O}$ có số đối xứng 2, còn HDO có 1. Vậy $K = 2\times2 = 4$. Các tấm thẻ cũng nói thế, vì oxygen ở yên tại chỗ.

*(b)* Trong tám hàng, một hàng là HHH, ba hàng là HHD, ba hàng là HDD, và một hàng là DDD. Vậy $K = 3\times3/(1\times1) = 9$. Bằng số đối xứng: 3 cho $\ce{NH3}$ và $\ce{ND3}$, và 1 cho hai phân tử kia.

*(c)* Trong chín góc, AB chiếm hai, AC hai, AA một và BC hai. Vậy $K = 1\times2/(2\times2) = \tfrac12$.

*(d)* Nói thế này thì đúng hơn: "Phân tử đối xứng ghép được theo ít cách hơn, nên ở giới hạn nóng có ít phân tử ấy hơn." Chẳng ai không thích gì cả.
:::

::: hint exr:keq-floor-from-bulbs
$\Delta E_0 = -RT\ln(K/\text{tỉ số})$.
:::

::: answer exr:keq-floor-from-bulbs
*(a)* −7,77; −8,02; −8,14; −8,07; −7,99; −7,98 và −7,54 kJ/mol.

*(b)* Tất cả phải bằng nhau. Năm trong bảy giá trị nằm giữa −7,98 và −8,14. Hai đầu nằm cao hơn, và không một cái sàn nào sửa được cả hai.

*(c)* Trung bình của năm giá trị là −8,04 kJ/mol. Với cả bảy là −7,93. Vậy $-8{,}0\pm0{,}2$ kJ/mol là thành thật. Bảng ghi $-8{,}15$ với sai số chừng 0,2. Hai bên khớp nhau.

*(d)* Cách của (a). Nó dùng các khối lượng và mọi cái thang, và chỉ cần một nhiệt độ. Một độ dốc phải tìm cả nhiệt *lẫn* các trạng thái từ cùng những điểm ấy, và nó nhận mọi sai số ở hai đầu. Nhưng một độ dốc khớp với (a) là một dấu hiệu tốt.
:::

::: hint exr:keq-left-of-the-atoms
Bây giờ hãy giữ $r^2$ trong chuyển động quay và $1/\sqrt{k_\mathrm{f}}$ trong dao động.
:::

::: answer exr:keq-left-of-the-atoms
*(a)* Mỗi $q$ đi theo $(m_\mathrm{A}m_\mathrm{B})^{3/2}\,r^2/(s\sqrt{k_\mathrm{f}})$. Các khối lượng triệt tiêu như trước. Còn lại là @eq:keq-left.

*(b)* $4\times1{,}717\times1{,}002 = 6{,}9$.

*(c)* Các độ dài. Bình phương của 160,9 lớn gấp 1,31 lần $74{,}1\times266{,}6$. Các lò xo cho 1,00, do tình cờ.

*(d)* Cái sàn cho 4,06. Và ở 700 K, $\ce{HI}$ và $\ce{H2}$ còn hầu như chưa dao động: các tổng của chúng là 1,01 và 1,00, trong khi công thức nóng sẽ cho những số nhỏ hơn nhiều, 0,22 và 0,12. Với hai HI, một $\ce{H2}$ và một $\ce{I2}$ gộp lại, điều này làm thành một thừa số 2.

*(e)* Không. Ở 20 000 K, gần như mọi phân tử đã tách, và các công thức ngắn cho lò xo thì hỏng từ lâu trước đó. Đó là một con số để suy nghĩ.
:::

::: hint exr:keq-sodium-star
Nguyên tử và ion có khối lượng gần như nhau, nên chuyển động bay của chúng triệt tiêu. Còn lại một electron trong chỗ rộng của nó.
:::

::: answer exr:keq-sodium-star
*(a)* Chuyển động bay của nguyên tử và của ion triệt tiêu. Các spin cho $2\times1/2 = 1$. Vậy $K = \frac{kT}{p^\circ\Lambda_\mathrm{e}^3}\,\mathrm{e}^{-I/(kT)}$, với bước sóng nhiệt của electron và cái giá $I$.

*(b)* 5000 K: $\Lambda_\mathrm{e} = 1{,}054$ nm, 589 trạng thái bay, thừa số $6{,}6\times10^{-6}$, $K = 3{,}9\times10^{-3}$. 6000 K: 0,962 nm, 930 trạng thái, $4{,}8\times10^{-5}$, $K = 0{,}045$.

*(c)* Số ion so với số nguyên tử như $K$ so với $10^{-5}$: 390 ở 5000 K và 4500 ở 6000 K.

*(d)* Vì con số. Mỗi electron có 930 trạng thái ở 1 bar, và trong chất khí loãng ở $10^{-5}$ bar thì gấp $10^5$ lần thế. Đó là $9\times10^7$ chống lại một cái giá 21 000.
:::

::: hint exr:keq-frozen-gas
Đảo ngược @eq:keq-share-hd: $K = \left(\frac{2x}{1-x}\right)^2$.
:::

::: answer exr:keq-frozen-gas
*(a)* $K = (0{,}918/0{,}541)^2 = 2{,}88$. Đó là hằng số ở chừng 195 K.

*(b)* 45,4 % cho $K = 2{,}77$ và 174 K. 46,4 % cho 3,00 và 222 K. Vậy là chừng 25 K, lên hoặc xuống.

*(c)* 49,8 % đạt được ở trên 1000 K (49,7 %) và dưới 2000 K (49,95 %). Nhưng với sai số 0,5 %, chất khí trong bình có thể đã yên ở bất cứ đâu trên chừng 700 K. Bạn chỉ nói được: nó đã nóng.

*(d)* Chất khí đã có đủ thời gian để đạt cân bằng ở nơi mà bạn hỏi đến. Nó đã được làm lạnh nhanh đến mức dọc đường không có gì thay đổi. Và về sau không có gì thêm vào hay mất đi.

*(e)* Từ chừng 50 đến 400 K. Thấp hơn thì không chất khí thật nào theo kịp, cao hơn thì đường cong quá phẳng. Với những nơi nóng hơn, bạn cần một cặp khác hoặc những máy đo tốt hơn.
:::
