---
title: Lời giải
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/solutions.md
source_hash: "8c3448d0"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:the-staircase
1. C là năng lượng điểm không: methane có chín sóng, và phần lớn là cứng. B là $-TS$, bậc duy nhất đi xuống. A là $pV = RT = 2{,}5$ kJ/mol, như nhau với mọi chất khí loãng. E là nhiệt, $3RT$ và một chút từ các sóng. D không phải là bậc. Nó là chỗ kết thúc, $G$, vì $113{,}4 + 7{,}5 + 2{,}5 - 55{,}6$ là 67,9 nếu kể cả những chữ số không in ra.
2. Năng lượng điểm không, nhiệt và $pV$. Entropy không nằm trong đó. Hãy xem tài liệu hướng dẫn để biết chương trình của bạn có tính năng lượng điểm không vào đó hay không.
3. Vài kJ/mol. Cả hai vế đều có hai phân tử, nên các phần bay to lớn gần như triệt tiêu nhau. Các con số $s$ thì không triệt tiêu: $\ce{H2}$ và $\ce{I2}$ có 2 còn HI có 1, và điều đó cho $RT\ln4 = 3{,}4$ kJ/mol.
:::

::: answer chk:the-table-of-waves
1. CO có $3\times2 - 5 = 1$, $\ce{CO2}$ có $3\times3 - 5 = 4$, nước $3\times3 - 6 = 3$, ammonia $3\times4 - 6 = 6$, và butane $3\times14 - 6 = 36$. Với hai phân tử nằm trên một đường thẳng, chỉ trừ đi hai cách quay, vì một phép quay quanh chính đường thẳng ấy không làm nguyên tử nào chuyển động.
2. Một trong những con số đáng lẽ bằng không là 22, và nó lớn gần bằng 31. Sóng ấy có thể là 31, hoặc 20, hoặc 40. Trước khi dùng entropy của nó, hãy tìm lại cực tiểu với một tiêu chuẩn dừng chặt hơn và một lưới mịn hơn.
3. Phương pháp làm liên kết mềm quá nhiều. Một sóng điều hoà hoàn hảo của một dao động kéo giãn nằm *trên* dải, nên sóng này thấp quá, thấp cả khoảng chênh thứ hai và thêm một ít nữa.
:::

::: answer chk:fly-turn-shake
1. Hai cột thì dễ. B chỉ có phần bay, nên nó là một nguyên tử: argon. C có phần quay lớn nhất và một ít phần dao động, nên nó là phân tử $\ce{CO2}$ dài với những dao động uốn mềm. A và D có phần quay gần bằng nhau. Phần bay phân biệt được chúng: cột nặng hơn, D, là nitơ, còn A là nước.
2. Chương trình đã quên trừ đi $R\ln3$. Entropy cao quá 9,1 J/(mol K), và $G$ thấp quá 2,7 kJ/mol.
3. Ít hơn. Dao động uốn chỉ cho tất cả 0,03 J/(mol K), nên khi sóng cứng thêm, không thay đổi nào của phần này có thể lớn hơn thế.
:::

::: answer chk:a-constant-from-nothing
1. Quá thấp. Ở nhiệt độ thấp, năng lượng cai quản hằng số. Ở đó $K$ quá lớn, nên các sản phẩm trông quá sâu, và $\Delta E$ âm quá mức.
2. Thừa số là $\mathrm e^{5/(RT)}$. Ở 298 K, đó là $\mathrm e^{5/2{,}479} = 7{,}5$, và ở 1000 K là $\mathrm e^{5/8{,}314} = 1{,}8$.
3. Con số $s$ có mặt trong $S$ dưới dạng $-R\ln s$. Trong $K = \mathrm e^{\Delta S/R}\,\mathrm e^{-\Delta H/(RT)}$, entropy không có $T$ nào bên cạnh, nên thừa số chính là $s$ ở mọi nhiệt độ.
:::

::: answer chk:the-soft-ones
1. Các sóng thấp nhất, dưới khoảng 100 cm⁻¹. Những sóng kia cho một entropy gần bằng không, hoặc một entropy ít thay đổi khi sóng lệch đi mười. Ở 31 cm⁻¹, một sai số mười về mỗi phía dời $TS$ trong khoảng từ 8,2 đến 6,5 kJ/mol. Ở 790 cm⁻¹, cũng sai số ấy dời nó chưa đến 0,02.
2. Với @eq:ens-soft, hiệu là $R\ln(25/12) = \qty{6.1}{J/(mol K)}$, và $TS$ khác nhau 1,8 kJ/mol.
3. Trọng số là $w = 1/(1 + (100/1600)^4) = 0{,}99998$. Gần như tất cả đến từ lò xo.
:::

::: answer chk:one-bar-or-one-mole
1. Hai thành một, nên $\Delta n = -1$ và $\Delta G = -5{,}0 - 7{,}96 = \qty{-13.0}{kJ/mol}$. Cặp ấy được ưu tiên nhiều hơn.
2. A: không đổi, một phân tử vẫn là một. B: hai thành một, nên $\Delta G$ *thấp hơn* 7,96 kJ/mol ở 1 mol/L. C: một thành hai, nên nó cao hơn 7,96 kJ/mol.
3. *Con số* $K_p$ thay đổi khi $\Delta n$ khác không, vì nó đếm áp suất bằng một đơn vị khác. $\Delta G^\circ$ thay đổi theo nó. Lượng chất trong bình vẫn thế. Một con số không kèm trạng thái chuẩn của mình chỉ là một nửa câu nói.
:::

## Các bài tập

::: answer exr:ens-zero-water
*(a)* 56,4 kJ/mol. *(b)* 53,9 kJ/mol. *(c)* Nhiều nhất là 2,5 kJ/mol.
:::

::: solution exr:ens-zero-water
*(a)* Tổng là 9424 cm⁻¹, và $\tfrac12\times0{,}0119627\times9424 = \qty{56.4}{kJ/mol}$.

*(b)* Tổng là 9008 cm⁻¹, và nó cho 53,9 kJ/mol.

*(c)* Hai kết quả khác nhau 2,5 kJ/mol. Giá trị thật nằm giữa chúng, nên một phương pháp hoàn hảo với các lò xo sai ít hơn thế.

*Nhìn lại.* 2,5 kJ/mol là bằng cả một $RT$. Trong một phản ứng, một phần lớn của nó triệt tiêu, nếu hai vế có cùng số liên kết với hydrogen.
:::

::: answer exr:ens-larger-entropy
*(a)* CO, nhờ phần quay. *(b)* Argon, nhờ phần bay. *(c)* Ethane, nhờ cả ba phần. *(d)* Hơi nước ở 1000 K, nhờ cả ba phần.
:::

::: solution exr:ens-larger-entropy
*(a)* Cả hai có khối lượng 28,01 u, nên phần bay bằng nhau. Nitơ cho cùng một hình ảnh sau nửa vòng quay, $s = 2$, còn CO thì không. Nhờ thế CO có thêm $R\ln2 = \qty{5.8}{J/(mol K)}$. Các hằng số quay gần như bằng nhau. Các bảng ghi 191,6 và 197,7 J/(mol K) [@cox1989].

*(b)* Argon nặng hơn. Các nguyên tử không quay và không dao động.

*(c)* Ethane nặng hơn, nó dài hơn nên các hằng số quay của nó nhỏ hơn, và nó có một dao động xoắn mềm. Methane lại còn có con số lớn $s = 12$, trong khi ethane có 6.

*(d)* Cả ba phần đều tăng theo $T$. Phần bay tăng nhanh nhất, vì ở cùng áp suất, chất khí còn được thêm chỗ.

*Nhìn lại.* Hãy hỏi theo thứ tự này: chất nào nặng hơn, chất nào dài hơn, chất nào có nhiều cách quay như nhau hơn, chất nào có một sóng mềm.
:::

::: answer exr:ens-neon-argon
*(b)* 146,33 và 154,85 J/(mol K), nên argon có nhiều hơn 6 %. *(c)* Không gì cả: chỉ có khối lượng là đáng kể.
:::

::: solution exr:ens-neon-argon
*(a)* 5 % là câu trả lời tốt nhất trong ba câu.

*(b)* Neon: $12{,}472\times\ln20{,}18 + 108{,}86 = 12{,}472\times3{,}0047 + 108{,}86 = \qty{146.33}{J/(mol K)}$. Argon: $12{,}472\times3{,}6876 + 108{,}86 = \qty{154.85}{J/(mol K)}$. Argon có nhiều hơn $8{,}5/146{,}3 = 6\ \%$.

*(c)* Trong tổng này không có electron nào và không có sóng nào. Một chương trình có được entropy đúng của argon bằng phương pháp tồi nhất của nó, hoặc không cần phương pháp nào.

*Nhìn lại.* Khối lượng gấp đôi cho $\tfrac32R\ln2 = 8{,}64$, và argon có khối lượng gần gấp đôi neon, thiếu một chút.
:::

::: answer exr:ens-one-litre
*(b)* 7,96 kJ/mol và 11,7 kJ/mol. *(c)* Không, logarit cũng lớn lên.
:::

::: solution exr:ens-one-litre
*(a)* Một mol ở $p$ có thể tích $RT/p$, và ở $c$ thì có $1/c$. Số chỗ giảm đi $RTc/p$ lần. Vậy $\Delta S = -R\ln(RTc/p)$, và $\Delta G = -T\Delta S$ vì $H$ của một chất khí loãng không cảm thấy thể tích.

*(b)* Ở 298,15 K, thừa số là 24,79, và $2{,}479\times3{,}2104 = \qty{7.96}{kJ/mol}$. Ở 400 K, một mol ở 1 bar chiếm 33,26 lít, và $3{,}3258\times3{,}5044 = \qty{11.65}{kJ/mol}$.

*(c)* Riêng $RT$ thì sẽ cho $7{,}96\times400/298{,}15 = \qty{10.68}{kJ/mol}$. Phần 0,98 kJ/mol còn lại đến từ căn phòng rộng hơn của chất khí ấm.

*Nhìn lại.* Một chương trình cộng 7,96 ở mọi nhiệt độ là sai. Hãy xem nó lấy con số nào.
:::

::: answer exr:ens-ammonia-flat
*(a)* 3 và 6. *(b)* Entropy thấp đi 5,76 J/(mol K), và $G$ cao lên 1,72 kJ/mol. *(c)* Cái ô. Nó bị bỏ ra khỏi mọi tổng. *(d)* 86,3 kJ/mol. Ngọn đồi thấp xuống 5,7 kJ/mol.
:::

::: solution exr:ens-ammonia-flat
*(a)* Dạng gập cho cùng một hình ảnh sau 0, 120 và 240 độ quanh trục của nó, nên $s = 3$. Dạng phẳng có hai mặt như nhau. Bạn còn có thể lật nó quanh mỗi liên kết trong ba liên kết. Như thế thêm ba cách nữa, nên $s = 6$.

*(b)* $-R\ln6 + R\ln3 = -R\ln2 = \qty{-5.76}{J/(mol K)}$, và $-T\Delta S = \qty{1.72}{kJ/mol}$. Các hằng số quay cũng thay đổi một chút, nhưng phần này chỉ là phép đếm.

*(c)* Đó là chuyển động của cái ô. Theo hướng này, dạng phẳng đứng trên đỉnh đồi, nên ở đó độ cong là số âm. Sóng ấy không có mức nào, và chương trình bỏ nó ra.

*(d)* Tổng của sáu dải là $3337 + 950 + 2\times3444 + 2\times1627 = \qty{14429}{cm^{-1}}$. Một nửa của nó nhân với 0,0119627 là 86,3 kJ/mol. Dạng phẳng thiếu sóng ở 950, nên nó có ít hơn $\tfrac12\times0{,}0119627\times950 = \qty{5.7}{kJ/mol}$. Ngọn đồi thấp xuống chừng ấy. Để kiểm tra chữ "giả sử", hãy tính các sóng của cả hai dạng bằng một phương pháp và so năm sóng kia từng đôi một.

*Nhìn lại.* Vì lẽ này mà một hàng rào trong một bài báo cần nói rõ năng lượng điểm không có nằm trong đó hay không.
:::

::: answer exr:ens-three-temperatures
*(a)* $-20{,}47$, $-13{,}07$ và $-3{,}02$ kJ/mol. *(b)* $\Delta H = -37{,}9$ kJ/mol và $\Delta S = -34{,}9$ J/(mol K). Điểm giữa nằm trên đường 0,4 kJ/mol. *(c)* 2,5, 1,9 và 1,0 kJ/mol. *(d)* Cả hai: năng lượng cao quá 4,0 kJ/mol, và entropy cao quá 3,0 J/(mol K).
:::

::: solution exr:ens-three-temperatures
*(a)* $\Delta G = -RT\ln K_p$. Ở 500 K, đó là $-4{,}157\times4{,}925 = \qty{-20.47}{kJ/mol}$. Ở 700 K, đó là $-5{,}820\times2{,}245 = -13{,}07$, và ở 1000 K là $-8{,}3145\times0{,}3633 = -3{,}02$.

*(b)* Đường ấy leo 17,45 kJ/mol trong 500 K, nên $\Delta S = -17450/500 = \qty{-34.9}{J/(mol K)}$. Ở 0 K, nó có $-20{,}47 - 17{,}45 = \qty{-37.9}{kJ/mol}$, và đó là $\Delta H$. Ở 700 K, đường ấy có $-37{,}9 + 24{,}4 = -13{,}5$, còn bảng có $-13{,}07$. Đường cong thật thì cong, vì $\Delta H$ và $\Delta S$ thay đổi theo nhiệt độ.

*(c)* $\delta = -RT\ln(K_\text{tính ra}/K_\text{bảng})$. Ở 500 K: $-4{,}157\times\ln(75{,}5/137{,}7) = 2{,}50$. Ở 700 K: $-5{,}820\times\ln(6{,}81/9{,}443) = 1{,}90$. Ở 1000 K: $-8{,}3145\times\ln(1{,}275/1{,}438) = 1{,}00$.

*(d)* Ba điểm nằm trên đường $\delta = 4{,}0 - 0{,}0030\,T$. Chỗ bắt đầu của nó là sai số của năng lượng, $+4{,}0$ kJ/mol. Độ dốc của nó là $-\delta S$, nên entropy cao quá 3,0 J/(mol K).

*Nhìn lại.* Ở 1000 K, hằng số chỉ sai 11 %. Người đọc nào chỉ thấy một nhiệt độ này sẽ khen phương pháp.
:::

::: answer exr:ens-sign-of-state
$\Delta G(\qty{1}{mol/L}) = \Delta G(\qty{1}{bar}) - \qty{7.96}{kJ/mol}$. *(d)* Cái hộp nhỏ ưu tiên C.
:::

::: solution exr:ens-sign-of-state
*Hình vẽ.* Trong một lít, các phân tử đông hơn 24,79 lần, nên một A gặp một B thường hơn 24,79 lần. Một C đơn độc thì rã ra thường như trước. Cái hộp nhỏ ưu tiên C.

*Kí hiệu.* Mỗi chất khí leo lên $RT\ln24{,}79$:
$$ \Delta G(\qty{1}{mol/L}) = [G_C + \qty{7.96}{}] - [G_A + \qty{7.96}{}] - [G_B + \qty{7.96}{}] = \Delta G(\qty{1}{bar}) - \qty{7.96}{kJ/mol}. $$

*Đường cong.* Cặp phân tử tự do có độ dốc $2RT$ và C có $RT$. Hai phân tử mất chỗ, còn C chỉ mất một lần. Vì thế đường của cặp dốc hơn, và hai đường tách ra theo hướng có lợi cho C, hoặc C đi xuống dưới cặp.

*(d)* Cả ba lần, dấu đều là trừ. Lỗi thường gặp là chỉ tính bước ấy cho sản phẩm, và khi đó dấu là cộng.

*Nhìn lại.* Hãy nhớ hình ảnh cái hộp, và bạn không bao giờ cần nhớ dấu.
:::

::: answer exr:ens-odd-wave
*(a)* Sóng cuối cùng là 1306, không phải 130,6. *(b)* Thấp quá 7,0 kJ/mol. *(c)* $TS$ cao quá 3,6 kJ/mol. *(d)* $G$ thấp quá khoảng 8,9 kJ/mol.
:::

::: solution exr:ens-odd-wave
*(a)* Có một dấu phẩy trong một danh sách toàn số nguyên. Và methane có hình dạng của một khối đều với bốn góc như nhau, nên các sóng của nó đến một lần, hai lần và ba lần: 1306 phải có mặt ba lần.

*(b)* Thiếu mất $\tfrac12\times0{,}0119627\times(1306 - 130{,}6) = \qty{7.03}{kJ/mol}$.

*(c)* $x = 130{,}6/207{,}22 = 0{,}6303$, và @eq:ens-shake cho 12,29 J/(mol K). Sóng đúng cho 0,11. Sai số là 12,18 J/(mol K), tức là 3,63 kJ/mol trong $TS$.

*(d)* $-7{,}03 + 1{,}8 - 3{,}63 = \qty{-8.9}{kJ/mol}$. Một hằng số sẽ sai $\mathrm e^{8{,}9/2{,}479} = 36$ lần.

*Nhìn lại.* Riêng tổng của entropy cũng đã đủ để lộ ra: 198,5 thay cho 186,4 J/(mol K) của bảng. Hãy luôn so $S$ với một bảng trước khi dùng $G$.
:::

::: answer exr:ens-heavy-hydrogen
*(a)* 3113 cm⁻¹ và 18,6 kJ/mol. *(b)* $\ce{D2}$, nhiều hơn 7,7 kJ/mol. *(c)* $\Delta E = 0$ và $\Delta E_0 = \qty{0.66}{kJ/mol}$. *(d)* Khối lượng mới, và không cần electron nào.
:::

::: solution exr:ens-heavy-hydrogen
*(a)* Độ cong vẫn thế, nên $\tilde\nu$ đi theo $1/\sqrt\mu$. Thừa số là $\sqrt{1{,}00783/2{,}01410} = 0{,}70738$, và sóng là $\qty{3113.3}{cm^{-1}}$. Một nửa của nó, tính ra năng lượng, là $\tfrac12\times0{,}0119627\times3113{,}3 = \qty{18.6}{kJ/mol}$.

*(b)* Cả hai phân tử phải leo lên cùng một độ cao, nơi các nguyên tử được tự do. $\ce{D2}$ xuất phát thấp hơn $26{,}3 - 18{,}6 = \qty{7.7}{kJ/mol}$. Vì thế liên kết của nó cần nhiều năng lượng hơn.

*(c)* Ba phân tử có cùng một đường cong, nên $\Delta E = 0$. Với HD, $1/\mu = 1/1{,}00783 + 1/2{,}01410$, và sóng là 3812,1 cm⁻¹ với 22,801 kJ/mol. Khi đó $\Delta E_0 = 2\times22{,}801 - 26{,}325 - 18{,}622 = \qty{0.655}{kJ/mol}$, tức là 0,66. Đáp số là phần dư nhỏ của ba con số lớn, nên ở đây mỗi con số cần ba chữ số thập phân.

*(d)* Nó cần các khối lượng. Các độ cong đến từ các electron, và trong mô hình này các electron không để ý đến khối lượng của hạt nhân (@sec:ens-curvature).

*Nhìn lại.* Tập P6 tìm hằng số của phản ứng này từ các phổ đo được. Nó không xa 4 bao nhiêu, và con số 4 chỉ là phép đếm: HD có $s = 1$ còn hai chất kia có 2.
:::

::: answer exr:ens-guess-the-error
*(b)* A $-1{,}72$, B $-2{,}48$, C $+0{,}18$, D $+0{,}03$ và E $-13{,}9$ kJ/mol. *(c)* A $-1{,}72$, B bằng không và D bằng không.
:::

::: solution exr:ens-guess-the-error
*(b)* A: entropy cao quá $R\ln2 = \qty{5.76}{J/(mol K)}$, nên $G$ thấp quá 1,72 kJ/mol. B: thiếu $RT = \qty{2.48}{kJ/mol}$. C: năng lượng điểm không cao quá $\tfrac12\times0{,}0119627\times30 = 0{,}18$, còn entropy thì không để ý. D: chất khí có ít chỗ hơn, nên $G$ cao hơn $RT\ln1{,}01325 = 0{,}03$. E: thiếu $\tfrac12\times0{,}0119627\times2330 = 13{,}9$. Thứ tự từ lớn đến nhỏ là E, B, A, C, D.

*(c)* A: thừa số của các sản phẩm là $2\times2 = 4$ và của các chất phản ứng là $1\times2 = 2$. Vậy $\Delta S$ cao quá $R\ln(4/2)$, và $\Delta G$ thấp quá 1,72 kJ/mol. B và D: cả hai vế đều có hai phân tử, nên các sai số này triệt tiêu.

*(d)* D và C quá nhỏ nên không nhìn ra được. Áp suất có ghi trong kết quả in ra, và bạn nên đọc nó ở đó. Với C, hãy so sóng ấy với sóng trong tệp.

*Nhìn lại.* Sơ suất trông tệ nhất trong danh sách, một sóng sai, lại gần như là nhỏ nhất.
:::

::: answer exr:ens-spring-limit
*(b)* 14,37 so với 14,45 J/(mol K). *(c)* Nó có thể bay đi, hoặc có thể quay tự do. *(d)* Mỗi chuyển động có một cái trần: thành bình, hoặc một vòng quay trọn.
:::

::: hint exr:ens-spring-limit
Với $x$ nhỏ, bạn được viết $\mathrm e^x - 1 \approx x$ và $1 - \mathrm e^{-x} \approx x$. Với (d), hãy hỏi các nguyên tử của một lò xo như thế sẽ đung đưa ra xa đến đâu.
:::

::: solution exr:ens-spring-limit
*(a)* Số hạng thứ nhất là $x/(\mathrm e^x - 1) \to 1$. Ở số hạng thứ hai, $1 - \mathrm e^{-x} \to x$, nên $-\ln(1-\mathrm e^{-x}) \to -\ln x$. Cộng lại, $S/R \to 1 - \ln x$.

*(b)* $x = 100/207{,}22 = 0{,}4826$, và $\qty{8.3145}{J/(mol K)}\times(1 + 0{,}7286) = \qty{14.37}{J/(mol K)}$. Công thức đầy đủ cho 14,45. Sai số chỉ là nửa phần trăm, dù $x$ không nhỏ đến thế.

*(c)* Không có gì kéo về. Khi đó phần ấy bay đi, như khi một cặp yếu rời nhau, hoặc nó quay quanh một liên kết không có ngọn đồi nào.

*(d)* Lò xo càng mềm thì đung đưa càng xa. Cuối cùng, cú đung đưa rộng bằng cái bình, hoặc rộng bằng cả một vòng quay, và khi đó parabol không còn liên quan gì đến chuyển động nữa. Entropy của chuyển động bay trong một cái bình và entropy của chuyển động quay tự do đều hữu hạn.

*Nhìn lại.* Giá trị vô tận là lỗi của parabol. Không chất khí nào đáng trách cả.
:::

::: answer exr:ens-methyl-group
*(a)* 1,363. *(b)* 6,91 J/(mol K). *(c)* 0,2 kJ/mol so với lò xo và 1,5 kJ/mol so với chuyển động quay tự do. *(d)* Bên dưới ngọn đồi, các trạng thái đi theo bộ ba.
:::

::: hint exr:ens-methyl-group
$\mathrm e^{-E/207{,}22}$ với $E$ tính bằng cm⁻¹. Năng lượng trung bình là tổng của $E\,\mathrm e^{-E/207{,}22}$ trên mọi trạng thái, chia cho tổng của $\mathrm e^{-E/207{,}22}$. Với (d): mức thấp nhất nằm cao hơn đáy của đường cong 151 cm⁻¹.
:::

::: solution exr:ens-methyl-group
*(a)* Các thừa số là 1; 0,2491; 0,0721; 0,0268; 0,0231; 0,0140; 0,0098; 0,0049; 0,0022 và 0,0008. Với các số trạng thái, tổng là 4,090, và một phần ba của nó là 1,363.

*(b)* Năng lượng trung bình là $0{,}521\,kT$. Vậy $S = \qty{8.3145}{J/(mol K)}\times(\ln1{,}363 + 0{,}521) = \qty{6.91}{J/(mol K)}$.

*(c)* Lò xo thấp hơn 0,72 J/(mol K), tức là 0,21 kJ/mol trong $TS$. Chuyển động quay tự do cao hơn 5,18, tức là 1,5 kJ/mol.

*(d)* Trong bảng này, đỉnh đồi nằm ở $1024 - 151 = \qty{873}{cm^{-1}}$. Các mức 0, 288 và 545 có ba trạng thái mỗi mức, một trạng thái cho mỗi thung lũng, và ba trạng thái ấy hầu như không cảm thấy nhau. Từ khoảng 750 trở đi, chúng tách ra thành hai và một. Ở cao trên ngọn đồi, các trạng thái đi theo cặp: nhóm ấy quay sang trái hoặc sang phải.

*Nhìn lại.* Với một ngọn đồi cao $5RT$ thì lò xo là tốt. Các mức khiến chúng tôi tốn công viết một chương trình nhỏ, và chúng cứu được 0,2 kJ/mol. Với một ngọn đồi cao $1RT$ thì sẽ là chuyện khác.
:::

::: answer exr:ens-hidden-error
$\Delta S$ cao quá 12,0 J/(mol K). *(d)* Nhỏ quá 2,6 lần ở 300 K, và lớn quá 2,1 lần ở 1000 K. *(e)* Một nhiệt độ chỉ thử được một tổng của hai sai số.
:::

::: hint exr:ens-hidden-error
Ở 500 K, hai sai số cộng lại bằng không: $\delta E - T\,\delta S = 0$.
:::

::: solution exr:ens-hidden-error
*Kí hiệu.* $\delta S = \qty{6.0}{kJ/mol}/\qty{500}{K} = \qty{12.0}{J/(mol K)}$.

*Đường cong.* $\delta(T) = 6{,}0 - 0{,}0120\,T$, tính bằng kJ/mol. Đây là một đường đi xuống từ 2,4 ở 300 K, qua số không ở 500 K, đến $-6{,}0$ ở 1000 K.

*Hình vẽ.* Trong cầu thang tính ra, bậc đầu tiên kết thúc cao quá 6,0. Bậc cuối đi xuống thì dài quá, cũng dài quá đúng 6,0 ở riêng nhiệt độ này. Cả hai cầu thang kết thúc trên cùng một sàn nhà.

*(d)* Ở 300 K, thừa số là $\mathrm e^{-2{,}4/2{,}494} = 0{,}38$. Ở 1000 K, nó là $\mathrm e^{6{,}0/8{,}314} = 2{,}06$.

*(e)* Hãy đòi một nhiệt độ thứ hai, hoặc đòi so $\Delta S$ với một bảng. Một lần khớp có thể là hai sai số triệt tiêu nhau.

*Nhìn lại.* Một sai số 12 J/(mol K) rất dễ mắc: một con số $s$ sai 4 lần, hoặc một sóng mềm.
:::

::: answer exr:ens-methods-paragraph
*(a)* Các sóng đến từ một phương pháp khác với phương pháp của cấu trúc. *(c)* 7,96 kJ/mol, tức là 1,9 kcal/mol.
:::

::: hint exr:ens-methods-paragraph
Hãy đi qua cầu thang từng bậc một. Ở mỗi bậc, hãy hỏi: phương pháp nào, nhiệt độ nào, áp suất hay nồng độ nào, và quy tắc nào.
:::

::: solution exr:ens-methods-paragraph
*(a)* Câu thứ hai. Một cấu trúc của B3LYP không phải là cực tiểu của Hartree-Fock. Ở đó độ dốc không bằng không, nên các sóng là độ cong ở sườn một thung lũng (@law:ens-minimum-only). Khi ấy những chữ "được thấy là cực tiểu" không nói lên điều gì.

*(b)* Còn thiếu: nhiệt độ dưới dạng một con số; áp suất hoặc nồng độ của $G$; quy tắc cho các sóng thấp cùng với giới hạn của nó; thừa số nhân cho các sóng, hoặc lời nói rằng không có thừa số nào; chương trình cùng số phiên bản; tiêu chuẩn dừng và lưới điểm; một hiệu chỉnh cho lực hút tầm xa, thứ mà một cặp phân tử cần đến. Nêu được bốn trong số này là đủ.

*(c)* $\Delta n = -1$, nên lấy 1 mol/L thay cho 1 bar làm sự gắn kết tốt lên 7,96 kJ/mol, tức là 1,9 kcal/mol. Như thế là hơn một nửa con số mà đoạn văn lấy làm tự hào.

*(d)* Một cách viết: "Các cấu trúc và các sóng điều hoà được tính bằng B3LYP-D4/def2-SVP; mọi sóng đều thực. Năng lượng ở những cấu trúc này lấy từ PBE0-D4/def2-TZVP. Các năng lượng Gibbs là cho 298,15 K và 1 mol/L trong pha khí. Entropy của các sóng được trộn với entropy của một chuyển động quay tự do, với giới hạn 100 cm⁻¹. Không dùng thừa số nhân nào." Sau đó là chương trình, số phiên bản, tiêu chuẩn dừng và lưới điểm.

*Nhìn lại.* Mỗi từ bị thiếu là một lựa chọn mà ai đó đã làm, hoặc chương trình đã làm mà không nói ra.
:::
