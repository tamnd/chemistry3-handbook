---
title: Lời giải
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/solutions.md
source_hash: d52a725a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vir-taken
1. Tám lần. Phần chỗ bị đóng đi theo $d^3$, và $2^3 = 8$.
2. Chất khí có đường đi lên. Với quả cầu cứng, $pV_\mathrm{m}/(RT)$ lớn hơn một. Khí kia nằm dưới đường lí tưởng, nên có cái gì đó kéo các phân tử của nó lại gần nhau.
3. Không cặp nào. Cùng nhiệt độ nghĩa là cùng động năng trung bình. Các quả cầu đẩy mạnh hơn vì chúng có ít chỗ hơn, chứ không phải vì chúng nhanh hơn.
:::

::: answer chk:vir-bonus
1. Ở xa, thừa số phải bằng một. Vậy đường kết thúc ở không và đường kết thúc ở hai là không thể có. Hai đường kia thì có thể: một đường là quả cầu cứng không có lực hút, và một đường là cặp có thung lũng.
2. Không thay đổi gì. Trong thừa số chỉ có $\varepsilon/(kT)$.
3. Chỉ nhỏ thôi. Ở 0,32 nm, năng lượng là khoảng 530 K nhân với $k$. Ở 300 K, thừa số là 0,17. Ở 0,25 nm, nó nhỏ đến mức không chương trình nào phân biệt được nó với số không.
:::

::: answer chk:vir-areas
1. $B(T)$ thấp nhất thuộc về hình mà ngọn đồi thắng nhiều nhất. Thứ tự là C, A, B.
2. Vẫn thứ tự ấy: C lạnh nhất và B nóng nhất. Với cùng một chất khí, $B(T)$ cao hơn nghĩa là nhiệt độ cao hơn, chừng nào chất khí chưa cực kì nóng.
3. Nó giảm. Ở xa hơn, cùng một bề rộng có nhiều chỗ hơn, nên ngọn đồi lớn lên. (Nếu cái hố vẫn như cũ.)
:::

::: answer chk:vir-boyle
1. Ở nơi đường cong của nó cắt vạch số không: khí A gần 120 K, khí B gần 409 K, và khí C gần 570 K. Đó là neon, argon và krypton.
2. Khí C. Nếu các thung lũng có cùng hình dạng thì nhiệt độ của chỗ bằng không đi theo độ sâu.
3. Dấu đổi ở cùng một nhiệt độ. Mọi giá trị của $B(T)$ đều có độ lớn lớn hơn ở chất khí có nguyên tử lớn, theo tỉ số của các $d^3$.
:::

## Những bước đầu tiên

::: solution exr:vir-long-rods
*(a)* Đầu trái của nó ở được các chỗ từ 1 đến 8. Đó là tám cách.

*(b)* Khi que xanh ở 1 đến 3, que đỏ bắt đầu được ở 4, 5, 6, 7 hoặc 8. Đó là năm. Khi que xanh ở 4 đến 6, que đỏ bắt đầu được ở 1, 7 hoặc 8. Đó là ba.

*(c)* Que xanh bắt đầu ở 1, 2, ..., 8. Que đỏ có 5, 4, 3, 3, 3, 3, 4 và 5 cách. Cộng lại là 30. Nếu được đè lên nhau thì có 64, vậy mất 34.

*(d)* Độ dốc của $\ln(n-5) + \ln(n-4)$ tại $n = 10$ là $\tfrac15 + \tfrac16 = 0{,}367$. Hai điểm có 0,200. Hai que đẩy mạnh gấp 1,83 lần.
:::

::: solution exr:vir-hard-gas
*(a)* $1261\times0{,}40^3 = 80{,}7$ cm³/mol.

*(b)* Một mol có 24 943 cm³. $80{,}7/24943 = 0{,}32$ %.

*(c)* Vẫn thế, 80,7 cm³/mol. Quả cầu cứng không biết đến nhiệt độ.

*(d)* Nó nhỏ đi tám lần, còn 10,1 cm³/mol.
:::

::: solution exr:vir-colour-the-sign
*(b)* Khí A âm, vì ngọn đồi của nó thắng. Khí B bằng không. Khí C dương.

*(c)* Bình có khí A. Các phân tử của nó cần ít chỗ hơn định luật chất khí nói, nên ở 1 bar có nhiều phân tử hơn vừa vào bình. Trong hình vẽ, vài phân tử của A đứng thành cặp. Phân tử của C thì không, và chúng ít hơn vài phân tử.

*(d)* Nó có cả kích thước lẫn lực hút. Hai điều ấy triệt tiêu nhau trong đúng cái tổng này, ở đúng nhiệt độ này.
:::

::: solution exr:vir-ten-bar
*(a)* $RT/p = 83{,}145\times200/10 = 1662{,}9$ cm³.

*(b)* Ở áp suất thấp, phần hiệu chỉnh là chính $B$ (@eq:fug-virial-p): $1662{,}9 - 48{,}0 = 1614{,}9$ cm³.

*(c)* Độ lệch là 0,4 cm³, tức là 0,02 %. Khi chưa sửa, nó là 48 cm³, tức là 3 %.

*(d)* Không. Ở đó định luật chất khí cho 83 cm³, và 48 là hơn một nửa của nó. Ở mật độ này, mỗi nguyên tử có vài láng giềng.
:::

## Hai ý cùng một lúc

::: solution exr:vir-well-again
*(a)* $\mathrm{e}^{93/400} - 1 = 0{,}2618$. Nhân với 3,913 được 1,024. $B = 36{,}49\times(1 - 1{,}024) = -0{,}9$ cm³/mol.

*(b)* $\mathrm{e}^{0{,}093} - 1 = 0{,}0975$, nhân với 3,913 được 0,381. $B = 22{,}6$ cm³/mol.

*(c)* Khi rất nóng, ngọn đồi biến mất, và còn lại $b = 36{,}5$ cm³/mol.

*(d)* Không hoàn toàn. Ở 700 K, thung lũng vách thẳng đã cao quá 1,1, và độ lệch còn tăng. Khi nóng, bức tường của nguyên tử thật lún xuống, nên giá trị thật ở 1000 K sẽ thấp hơn.
:::

::: solution exr:vir-a-and-b
*(a)* $b = 36{,}5$ cm³/mol $= 0{,}0365$ L/mol. $N_\mathrm{A}\varepsilon = 8{,}3145\times93 = 773$ J/mol. $a = 3{,}65\times10^{-5}\times3{,}913\times773 = 0{,}110$ J m³/mol², tức là 1,10 L² bar/mol².

*(b)* $b = a/(RT)$ cho $T = a/(Rb) = (\lambda^3 - 1)\,\varepsilon/k = 3{,}913\times93 = 364$ K.

*(c)* Thừa số thật $\mathrm{e}^x - 1$ lớn hơn $x$. Vậy ở nhiệt độ nào ngọn đồi thật cũng cao hơn ngọn đồi của ông, và phải làm chất khí nóng thêm nữa thì cái hố mới thắng.

*(d)* Trong $a/(Rb)$, $b$ triệt tiêu, và $d$ mất theo nó.
:::

::: solution exr:vir-neon
*(a)* $\varepsilon/k = 119{,}5\times\ln(1 + 1/3{,}913) = 27{,}2$ K. Ở 690 K, ngọn đồi chia cho cái hố là $3{,}913\times(\mathrm{e}^{27{,}2/690} - 1) = 0{,}157$. Vậy $b = 13{,}9/0{,}843 = 16{,}5$ cm³/mol và $d = \sqrt[3]{16{,}5/1261} = 0{,}236$ nm.

*(b)* Ở 290 K: $16{,}5\times(1 - 3{,}913\times0{,}0983) = 10{,}2$ cm³/mol. Ở 50 K: $16{,}5\times(1 - 3{,}913\times0{,}723) = -30{,}2$ cm³/mol.

*(c)* Độ sâu và kích thước là kết quả của phép khớp, và chúng đã dùng hết hai giá trị đo. Các dự đoán ở 290 và 50 K là phép thử. Cái thứ nhất lệch 1,2 và cái thứ hai lệch 6. Dấu và độ lớn thì đúng, còn hình dạng khi lạnh thì không. Tầm với được lấy nguyên từ argon, và nó có thể sai với neon.

*(d)* Argon có thung lũng sâu hơn, gấp $93/27 = 3{,}4$ lần. Neon có ít electron hơn, và chúng bị giữ chặt hơn. Vì thế đám mây của nó ngả đi ít hơn (@sec:clouds-that-lean).
:::

::: solution exr:vir-energy
*(a)* Chuyển động bay cho $\tfrac32NkT$ như trước. Phần còn lại của $\ln Q$ là $N^2v_\mathrm{x}/(2V)$. Với một mol, đó là $-N_\mathrm{A}B/V_\mathrm{m}$. Độ dốc của nó theo $T$ là $-(N_\mathrm{A}/V_\mathrm{m})\,\mathrm{d}B/\mathrm{d}T$. Nhân với $kT^2$ thì được công thức.

*(b)* Độ dốc là 0,208 cm³/(mol K). $\Delta U = -8{,}3145\times300^2\times0{,}208\times10^{-6}/0{,}02494 = -6{,}2$ J/mol.

*(c)* 0,60 J/mol cho 0,1 bar là 6,0 J/mol cho 1 bar. Có khớp. Khác biệt nhỏ là do độ dốc ở (b) tính hơi thô.

*(d)* Dấu trừ nghĩa là các cặp trong thung lũng có ít năng lượng hơn các nguyên tử ở xa nhau. Với quả cầu cứng, $B$ không thay đổi theo nhiệt độ, nên $\Delta U = 0$. Năng lượng của chúng chỉ là của chuyển động bay, ở mọi mật độ.
:::

::: solution exr:vir-helium
*(a)* Gần 24 K.

*(b)* $\varepsilon/k = 23{,}6\times0{,}2276 = 5{,}4$ K. Đó là một phần mười bảy của argon.

*(c)* Cái van chỉ làm lạnh khi lực hút quyết định, và muốn thế thì $kT$ phải thấp so với độ sâu. Thung lũng của helium nông, nên chất khí phải lạnh rồi thì lực hút mới đáng kể.

*(d)* Bước sóng dài bằng bề ngang của nguyên tử. Ta đã đếm các chỗ như thể nguyên tử ngồi ở một điểm. Với helium ở 5 K, điều này sai, nên độ sâu chỉ là một con số thô.
:::

::: solution exr:vir-how-near
*(a)* Mỗi nguyên tử có $24943/602{,}2 = 41{,}4$ nm³. Căn bậc ba là 3,5 nm, tức là khoảng 11 lần đường kính.

*(b)* Thung lũng có chỗ là $\tfrac43\pi(0{,}522^3 - 0{,}307^3) = 0{,}475$ nm³. $0{,}475/41{,}4\times1{,}36 = 0{,}016$. Vậy 1,6 % số nguyên tử có một láng giềng trong thung lũng.

*(c)* Ở mật độ gấp khoảng 64 lần, tức là gần 60 bar.

*(d)* Mỗi cặp có hai nguyên tử, nên mỗi nguyên tử được tính một nửa $\varepsilon$: mất $\tfrac12\times0{,}0156\times773 = 6{,}0$ J/mol. Bài kia đã cho cùng kết quả bằng một con đường khác.
:::

::: solution exr:vir-two-sheets
*(a)* Tờ Q. Ngọn đồi của chất khí nóng thì thấp hơn.

*(b)* P: $(63 - 128)\times0{,}757 = -49$ cm³/mol, nên khoảng 200 K. Q: $(59 - 60)\times0{,}757 = -0{,}8$ cm³/mol, nên khoảng 400 K.

*(c)* Bức tường dốc, nhưng không phải tường cứng. Nguyên tử nóng hơn thì chạy lên cao hơn. Với quả cầu cứng, cái hố sẽ như nhau trên cả hai tờ.

*(d)* Cái bậc sâu bằng nhau trên cả hai tờ, khoảng 118 K nhân với $k$. Cái cột cao $\mathrm{e}^{118/200} = 1{,}80$ với P và $\mathrm{e}^{118/400} = 1{,}34$ với Q.
:::

## Cho một buổi tối dài

::: hint exr:vir-far-pull
$f(r)$ bằng $-1$ ở bên trong $d$. Ở bên ngoài, nó là $\varepsilon d^6/(kTr^6)$, và $r^2/r^6 = 1/r^4$.
:::

::: answer exr:vir-far-pull
*(a)* $B(T) = \tfrac23\pi N_\mathrm{A}d^3 - 2\pi N_\mathrm{A}\int_d^\infty\frac{\varepsilon d^6}{kT\,r^6}\,r^2\,\mathrm{d}r$.

*(b)* $\int_d^\infty r^{-4}\,\mathrm{d}r = 1/(3d^3)$. Vậy ngọn đồi là $\tfrac23\pi N_\mathrm{A}d^3\,\varepsilon/(kT) = b\,N_\mathrm{A}\varepsilon/(RT)$, và $a = b\,N_\mathrm{A}\varepsilon$.

*(c)* $\int_{2d}^\infty r^{-4}\,\mathrm{d}r = 1/(24d^3)$. Đó là một phần tám.

*(d)* Khi ấy các lớp cho $\int r^{-1}\,\mathrm{d}r$, một logarit tăng mãi không dừng. Bình càng lớn thì càng cộng thêm vào $B(T)$, và chất khí sẽ không có một giá trị chung cho mọi bình.
:::

::: hint exr:vir-two-gases
Khi $N$ lớn, có $\tfrac12(x_1N)^2$ cặp thuộc loại thứ nhất. Mỗi cặp thay đổi số đếm theo thừa số riêng của nó.
:::

::: answer exr:vir-two-gases
*(a)* $\tfrac12x_1^2N^2$, $\tfrac12x_2^2N^2$ và $x_1x_2N^2$. Cộng lại là $\tfrac12N^2$.

*(b)* Logarit của phần hiệu chỉnh là $\frac{N^2}{2V}(x_1^2v_{11} + 2x_1x_2v_{12} + x_2^2v_{22})$, với một phần chỗ thêm cho mỗi loại cặp. Vậy $B = x_1^2B_{11} + 2x_1x_2B_{12} + x_2^2B_{22}$. Đó là @eq:fug-b-mix.

*(c)* Hai tâm đến gần nhau được đến một nửa tổng của hai đường kính, 0,30 nm. Ba hệ số là $1261\times0{,}20^3 = 10{,}1$, $1261\times0{,}30^3 = 34{,}1$ và $1261\times0{,}40^3 = 80{,}7$ cm³/mol. $B = \tfrac14(10{,}1 + 2\times34{,}1 + 80{,}7) = 39{,}7$ cm³/mol.

*(d)* Trung bình là 45,4, cao quá 14 %. Lập phương của đường kính ở giữa nhỏ hơn trung bình của hai lập phương.
:::

::: hint exr:vir-wrong-point
Hãy nhìn các bước giữa hai giá trị cạnh nhau. Trong một hàng số trơn, chúng nhỏ dần đều đặn.
:::

::: answer exr:vir-wrong-point
*(a)* Giá trị ở 310 K. Các bước là 38,8; 24,6; 6,9; 22,4; 13,4; 12,1; 8,3 và 8,3. Con số 6,9 lạc ra khỏi hàng.

*(b)* Từ 270 đến 350 K, đường thẳng theo $1/T$ đi từ −63,2 đến −33,9. Ở 310 K, nó cho $-63{,}2 + 0{,}564\times29{,}3 = -46{,}7$ cm³/mol. Giá trị thật của bảng số là −46,3.

*(c)* Chỗ bằng không ở gần 570 K, nên $\varepsilon/k = 570\times0{,}2276 = 130$ K. Đó là 1,40 lần argon. Các nhiệt độ tới hạn có tỉ số 1,39.

*(d)* Nó vẫn tìm ra ba con số, và tự nó không báo gì cả. Tám điểm kia kéo đường cong về gần đúng chỗ. Phải nhìn từng độ lệch một: một độ lệch lớn đứng lẻ loi giữa những độ lệch nhỏ là dấu hiệu.
:::

::: hint exr:vir-rods-in-full
Hãy bỏ đi chiều dài $d$ ở phía sau mỗi que. Còn lại là một hàng điểm. Bạn có đi ngược từ các điểm về các que được không?
:::

::: answer exr:vir-rods-in-full
*(a)* Mỗi cách xếp các que trở thành một cách xếp các điểm trên phần chiều dài còn trống, và mỗi cách xếp các điểm trả lại một cách xếp các que. Vậy có $(L - Nd)^N$ cách, chia cho $N!$ và cho $\Lambda^N$.

*(b)* $\ln Q$ có phần $N\ln(L - Nd)$. Độ dốc theo $L$ nhân với $kT$ là $p = NkT/(L - Nd) = kT\rho/(1 - \rho d)$.

*(c)* $p/(kT) = \rho + d\rho^2 + d^2\rho^3 + \dots$ Vậy hệ số thứ hai là $d$ và hệ số thứ ba là $d^2$, đều tính cho mỗi que.

*(d)* Đúng một lần chiều dài của que. Một que đóng chiều dài $2d$ đối với tâm của que khác, vì ở mỗi phía có một $d$. Một nửa của nó là $d$. Trong không gian, quả cầu bị đóng bằng tám lần nguyên tử, và một nửa của nó là bốn.
:::
