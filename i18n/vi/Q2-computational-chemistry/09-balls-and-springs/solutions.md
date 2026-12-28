---
title: Lời giải
source: content/Q2-computational-chemistry/09-balls-and-springs/solutions.md
source_hash: "928c935a"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spr-electrons
1. Với B, D, F và H. B hỏi về ánh sáng, thứ làm một electron chuyển chỗ. Trong F và H có một liên kết đứt. D hỏi về một loại liên kết mà chưa ai có hằng số, vì vậy trước hết phải có người tính nó. Bốn câu còn lại hỏi về vị trí và hình dạng.
2. Ví dụ với C: phép xoắn phải được khớp với một đường cong đo được hoặc tính được của một mạch, và các cặp ở xa phải được khớp với thứ gì đó như khối lượng riêng của một chất lỏng. Với A, đường cong của cặp phải đến từ argon, với E thì từ nước, và với G thì từ những mạch thuộc loại này.
:::

::: answer chk:spr-which-term
1. Ở A là số hạng kéo giãn: liên kết CC dài quá nhiều. Ở B là số hạng uốn: góc giữa ba nguyên tử carbon chỉ có 85°. Ở C là số hạng xoắn: các liên kết trên hai nguyên tử ở giữa đứng sau lưng nhau. Các số hạng uốn và các cặp ở xa của C cũng trả một phần.
2. Các thung lũng nằm ở 60°, 180° và 300°. Đi từ thung lũng này sang thung lũng kế tiếp phải lên cao 12 kJ/mol.
3. Các cặp ở xa và các số hạng uốn đã có một phần năng lượng của phép xoay. Người bạn ấy tính phần này hai lần, và mọi ngọn đồi trở nên quá cao.
:::

::: answer chk:spr-pairs
1. $14\times13/2 = 91$ cặp. Trong đó 13 cặp có một liên kết ở giữa và 24 cặp có hai, nên 37 cặp bị bỏ ra. 27 cặp khác có ba liên kết ở giữa, và một trường lực có thể tính chúng một phần. 27 cặp cuối được tính đủ.
2. Nó không có lực ở điểm thấp nhất, 0,391 nm, và không có năng lượng ở 0,349 nm. Ở xa thì cả hai gần bằng không.
3. Lớn hơn. $138\,935\times0{,}04/500 = 11{,}1$ kJ/mol, gấp khoảng mười một lần độ sâu 0,98.
:::

::: answer chk:spr-use
1. Với A, C và F.
2. Trong B có liên kết đứt: *một lò xo không có chỗ hết*. Trong D một proton chuyển sang phía kia: các điện tích và các liên kết đã nằm sẵn trong bảng. Trong E nguyên tử thuộc một loại không có trong danh sách.
:::

::: answer chk:spr-step
1. B có bước dài nhất, 60 fs: đường của nó đi lên. A có bước ngắn nhất, 10 fs. C có 40 fs: nó rung, nhưng không đi lên.
2. Chúng được giữ cứng. Một liên kết OH có chu kì 9 fs, nên bước của nó sẽ phải ngắn hơn 1 fs.
3. Không. Đường phẳng nói rằng chương trình tuân theo tốt quy tắc của chính nó. Nó không nói gì về quy tắc ấy. Một đường cong của cặp bị sai cũng cho một đường phẳng.
:::

::: answer chk:spr-run
1. B và D là công bằng. Chúng nói về lần chạy. A nói về chất lỏng, mà ở đó đỉnh đo được nằm ở 0,364 nm. C lầm mô hình với sự vật: ta cho các quả cầu vào, nên các quả cầu đi ra.
2. Cái đỉnh vẫn thế vì đường cong của cặp vẫn thế. Chạy lâu hơn làm cho con số chắc hơn, chứ không làm cho đường cong tốt hơn. Muốn thử đường cong, bạn cần một giá trị đo được.
:::

## Những bước đầu tiên

::: answer exr:spr-rahmans-pairs
*(a)* 372 816 cặp, gấp 65 lần. *(b)* 19 900 cặp, 5 % của tất cả. *(c)* 3,44 nm. *(d)* 100 lần, và 10 lần nếu có danh sách.
:::

::: solution exr:spr-rahmans-pairs
*(a)* $864\times863/2 = 372\,816$. Con số này gấp 65 lần 5778, trong khi số quả cầu chỉ gấp 8 lần.

*(b)* $864\times46/2 = 19\,900$. Đó là 5 % của mọi cặp.

*(c)* Thể tích là $864/21{,}25 = 40{,}7$ nm³, và cạnh là 3,44 nm.

*(d)* Với mọi cặp, công việc tăng gấp 100. Với danh sách, mỗi quả cầu vẫn có 46 quả ở gần, nên công việc tăng gấp 10. (Lập danh sách cũng tốn một ít công.)
:::

::: answer exr:spr-price-of-a-shape
*(a)* 1,8, 2,5 và 3,1 kJ/mol. *(b)* Ở 5,9°. *(c)* 7,4 kJ/mol, gấp ba lần $RT$, và không có gì ngạc nhiên.
:::

::: solution exr:spr-price-of-a-shape
*(a)* Liên kết dài quá 3,7 pm, và điều này tốn $0{,}131\times3{,}7^2 = 1{,}8$ kJ/mol. Góc rộng quá 5,2°, $0{,}0935\times5{,}2^2 = 2{,}5$ kJ/mol. Phép xoắn tốn $\tfrac12\times12{,}25\times(1+\cos120°) = 3{,}1$ kJ/mol.

*(b)* Liên kết tốn $0{,}131\times25 = 3{,}3$ kJ/mol. Góc trả cùng số ấy ở $\sqrt{3{,}3/0{,}0935} = 5{,}9$°.

*(c)* Tổng là 7,4 kJ/mol, còn $RT$ là 2,5. Vậy nó gấp ba lần $RT$, cho ba chuyển động. Trong một chất khí ấm, nhiều phân tử có chừng ấy, và không ai nên ngạc nhiên.
:::

::: answer exr:spr-flat-ring
*(a)* Các số hạng uốn và xoắn. *(b)* 38 kJ/mol. *(c)* 74 kJ/mol. *(d)* Cả hai, và nhiều hơn là khoản xoắn.
:::

::: solution exr:spr-flat-ring
*(a)* Các số hạng uốn, vì góc của một lục giác là 120° mà các lò xo nghỉ ở 111,8°. Và các số hạng xoắn, vì mọi liên kết trên các nguyên tử cạnh nhau đều đứng sau lưng nhau.

*(b)* $6\times0{,}0935\times8{,}2^2 = 38$ kJ/mol.

*(c)* $6\times12{,}25 = 74$ kJ/mol.

*(d)* Cả hai. Trong dạng ghế, các phép xoắn nằm trong thung lũng của chúng, và các góc ở gần chỗ nghỉ. Phần lợi lớn hơn đến từ các phép xoắn.
:::

::: answer exr:spr-three-waves
*(a)* 11,1, 19,6 và 167 fs, vậy các bước là 1,1, 2,0 và 17 fs. *(b)* 1,4 lần. *(c)* 17 phút. *(d)* Khoảng hai lần.
:::

::: solution exr:spr-three-waves
*(a)* 11,1 fs, 19,6 fs và 167 fs. Các bước dài nhất là 1,1, 2,0 và 17 fs.

*(b)* Chu kì ứng với 2200 cm⁻¹ là 15,2 fs. Vậy bước có thể dài gấp 1,4 lần. Vị trí các quả cầu trong một chất lỏng không để ý đến khối lượng, nên điều này được phép khi bạn chỉ hỏi về vị trí.

*(c)* Một triệu bước. Mỗi bước một mili giây thì mất 1000 s, tức 17 phút.

*(d)* Sóng nhanh kế tiếp quyết định, và bước có thể dài gấp khoảng hai lần. Lần chạy không còn nói được gì về dao động kéo giãn CH, chẳng hạn vạch của nó trong phổ.
:::

::: answer exr:spr-all-alike
*(a)* 1,25 và 134,8 kJ/mol. *(b)* 101 K. *(c)* 100,1 K. *(d)* Chúng phân bố theo đường cong Maxwell.
:::

::: solution exr:spr-all-alike
*(a)* 250 m/s là 0,250 nm/ps. Một quả cầu có $\tfrac12\times39{,}95\times0{,}250^2 = 1{,}25$ kJ/mol, và cái hộp có 134,8.

*(b)* $T = 2\times134{,}8/(3\times107\times0{,}008314) = 101$ K.

*(c)* Cô tìm được 100,1 K, thấp quá 0,9 %. Với một triệu quả cầu, sai số là một phần triệu.

*(d)* Chúng phân bố theo đường cong Maxwell (@fig:spr-speeds). Khi đó nhiệt độ đã khác, vì một phần năng lượng đi vào vị trí.
:::

## Hai ý tưởng cùng một lúc

::: answer exr:spr-guess-three-errors
*(a)* 1,2, 0,5 và 5,2 kJ/mol, tất cả đều quá cao. *(b)* 39 % và 35 %. *(c)* Quá chậm tám lần. *(d)* Tốt cho các tỉ lệ, kém cho tốc độ.
:::

::: solution exr:spr-guess-three-errors
*(a)* Với ngọn đồi của ethane, nó cao quá 1,2, với thung lũng gauche cao quá 0,5, và với ngọn đồi của butane ở 0° cao quá 5,2.

*(b)* Với 2,8 kJ/mol, mỗi hình dạng gauche có $\mathrm{e}^{-2{,}8/2{,}478} = 0{,}323$ so với anti. Hai hình dạng cho $0{,}646/1{,}646 = 39$ %. Với 3,3 thì là 35 %.

*(c)* $\mathrm{e}^{5{,}2/2{,}478} = 8$. Phép xoay qua ngọn đồi này sẽ quá chậm tám lần.

*(d)* Tốt cho câu hỏi có hình dạng nào, và có bao nhiêu. Kém cho câu hỏi nó xoay qua ngọn đồi cao nhất nhanh đến đâu.
:::

::: answer exr:spr-push-from-the-curve
*(b)* Ở $1{,}244\,\sigma$, với argon là 0,434 nm. *(c)* −6,74 kJ/mol cho mỗi nanomet. *(d)* Ở năng lượng thấp nhất không có lực.
:::

::: solution exr:spr-push-from-the-curve
*(a)* Lực đẩy là $-\mathrm{d}u/\mathrm{d}r$. Đạo hàm của $(\sigma/r)^{12}$ là $-12(\sigma/r)^{12}/r$, và của $(\sigma/r)^6$ là $-6(\sigma/r)^6/r$. Vậy $F = \tfrac{4\varepsilon}{r}[12(\sigma/r)^{12} - 6(\sigma/r)^6]$. Đưa 6 ra ngoài dấu ngoặc, bạn có @eq:spr-push.

*(b)* Đặt $\mathrm{d}F/\mathrm{d}r = 0$. Ta được $26(\sigma/r)^{12} = 7(\sigma/r)^6$, vậy $r = (26/7)^{1/6}\sigma = 1{,}244\,\sigma$. Với argon, đó là 0,434 nm.

*(c)* $F = -2{,}40\,\varepsilon/\sigma = -6{,}74$ kJ/mol cho mỗi nanomet.

*(d)* Ở năng lượng thấp nhất, 0,391 nm, độ dốc bằng không, nên không có lực. Lực hút mạnh nhất nằm ở xa hơn, nơi đường cong dốc nhất.
:::

::: answer exr:spr-floor-of-the-valley
*(b)* $k = 72\varepsilon/r^2$ ở $r = 2^{1/6}\sigma$. *(c)* 461 kJ/(mol nm²) và 1,31 ps.
:::

::: solution exr:spr-floor-of-the-valley
*(a)* Lực đẩy bằng không khi $2(\sigma/r)^{12} = (\sigma/r)^6$, vậy $(\sigma/r)^6 = \tfrac12$ và $r = 2^{1/6}\sigma$. Năng lượng ở đó là $4\varepsilon(\tfrac14 - \tfrac12) = -\varepsilon$.

*(b)* Đạo hàm cấp hai là $4\varepsilon[156(\sigma/r)^{12} - 42(\sigma/r)^6]/r^2$. Với $(\sigma/r)^6 = \tfrac12$, dấu ngoặc bằng $39 - 21 = 18$. Vậy $k = 72\varepsilon/r^2$ với $r^2 = 2^{1/3}\sigma^2$.

*(c)* $k = 57{,}1\times0{,}981/0{,}3486^2 = 461$ kJ/(mol nm²). Chu kì là $2\pi\sqrt{19{,}97/461} = 1{,}31$ ps.

*(d)* Các quả cầu trong hộp không ở lại dưới đáy. Chúng đập vào nhau với nhiều năng lượng, và ở đó bức tường dốc hơn đáy rất nhiều. Một cú va chạm xong trong một phần nhỏ của chu kì.
:::

::: answer exr:spr-weak-charges
*(a)* 1,42 nm. *(b)* 13,9 nm. *(c)* Không được, ở 1 nm vẫn còn 1,4 kJ/mol.
:::

::: solution exr:spr-weak-charges
*(a)* $1{,}389/r = 0{,}981$ cho $r = 1{,}42$ nm. Ở khoảng cách này, lực hút của hai nguyên tử argon coi như bằng không.

*(b)* Ở 13,9 nm.

*(c)* Ở 1 nm, cặp vẫn còn 1,4 kJ/mol. Mọi phân tử nước ở xa hơn sẽ bị quên đi, dù mỗi phân tử có điện tích trên từng nguyên tử. Vậy quy tắc này không được phép dùng cho các điện tích, và ta cần những cách cộng riêng.

*(d)* Mỗi phân tử có cả dương lẫn âm. Nhìn từ xa, hai thứ gần như triệt tiêu nhau, và chỉ còn lại hiệu của chúng. Nó giảm nhanh hơn $1/r$ rất nhiều.
:::

::: answer exr:spr-a-run-that-heats
*(a)* Phẳng, với một độ rung nhỏ. *(c)* Chia đôi bước. *(d)* 19 K. *(e)* Nó giấu lỗi đi.
:::

::: solution exr:spr-a-run-that-heats
*(a)* Phẳng, với một độ rung nhỏ.

*(b)* Ví dụ: Bước quá dài. Quy tắc cho bước là một quy tắc kém, như quy tắc đơn giản của Mục 5. Cặp bị cắt mà không có số hạng thẳng nhỏ, nên năng lượng nhảy ở chỗ cắt. Các lực không khớp với các năng lượng, vì một lỗi trong chương trình. (Ở đây là quy tắc đơn giản với 2,5 fs.)

*(c)* Chia đôi bước. Nếu độ đi lên nhỏ bớt hai hay bốn lần, thì lỗi ở bước hoặc ở quy tắc của nó. Nếu nó vẫn thế, hãy tìm các lỗi khác.

*(d)* Một nửa của 0,47 là 0,235 kJ/mol. Chia cho $\tfrac32R$, bạn được 19 K.

*(e)* Cái đường bị bệnh vẫn còn đó, bạn chỉ che nó đi. Nhiệt đi vào ở mỗi bước và đi ra ở mỗi lần đặt lại. Khi đó cái hộp không ở trạng thái nào mà một chất lỏng có thể có.
:::

::: answer exr:spr-two-programs
*(a)* 13,1 và 6,55 kJ/mol. *(b)* 0,262 kJ/(mol pm²). *(c)* Số sóng quá thấp, kém 1,41 lần. *(d)* Tính cùng một hình dạng bằng cả hai.
:::

::: solution exr:spr-two-programs
*(a)* A cho $0{,}131\times100 = 13{,}1$ kJ/mol, còn B cho 6,55.

*(b)* 0,262 kJ/(mol pm²).

*(c)* Đường cong của B chỉ dốc bằng một nửa. Với 5 kJ/mol, một liên kết của A dài quá 6,2 pm, và một liên kết của B dài quá 8,7 pm. Số sóng đi theo căn bậc hai của độ cứng, nên trong B nó quá thấp, kém 1,41 lần.

*(d)* Tính năng lượng của một phân tử trong một hình dạng bằng cả hai chương trình, rồi so sánh. Việc này mất một phút, và nó tìm ra gần như mọi lỗi về đơn vị và về thừa số một nửa.
:::

::: answer exr:spr-is-the-twist-needed
*(a)* 4,6 kJ/mol. *(b)* 14,9 kJ/mol. *(c)* Nó sẽ làm hỏng chất lỏng.
:::

::: solution exr:spr-is-the-twist-needed
*(a)* $16{,}6 - 12{,}0 = 4{,}6$ kJ/mol, chưa đến một phần ba.

*(b)* $21{,}8 - 6{,}9 = 14{,}9$ kJ/mol. Ở 0°, hai đầu chắn chỗ của nhau, nên các số hạng uốn và các cặp ở xa trả phần lớn.

*(c)* Với một phân tử, việc này có thể ổn ở một góc. Nhưng cũng những cặp ấy tác động giữa hai phân tử *khác nhau*. Với lực đẩy mạnh hơn, chất lỏng sẽ có khối lượng riêng sai và nhiệt hoá hơi sai.

*(d)* Lực đẩy của các cặp ở xa đã có một năng lượng. Vậy số hạng xoắn chỉ được là phần còn lại (@sec:spr-left).
:::

::: answer exr:spr-read-the-methods
*(b)* Các liên kết với hydrogen được giữ cứng. *(d)* Chạy lâu làm cho độ phân tán nhỏ đi, chứ không làm cho sai số của mô hình nhỏ đi.
:::

::: solution exr:spr-read-the-methods
*(a)* Ví dụ: Đó là phân tử nào. Tên và phiên bản của trường lực. Nhiệt độ được giữ ra sao, và áp suất ra sao. Quy tắc cho bước, và những liên kết nào được giữ cứng. Hộp được đổ đầy thế nào, và nó có bao lâu để yên trước khi đếm. Hộp có các bản sao hay không. Độ phân tán giữa nhiều lần chạy.

*(b)* Chúng được giữ cứng, và có lẽ các khối lượng cũng đã được đổi. Với một dao động uốn ở 1500 cm⁻¹, chu kì là 22 fs, và 4 fs đã nhiều hơn một phần mười.

*(c)* Có một số hạng nhỏ đưa năng lượng về không ở chỗ cắt không? Các phân tử có mang điện tích không? Nếu có, người ta đã làm gì với các điện tích ở xa? Và có thêm phần hiệu chỉnh cho lực hút từ xa hơn 1 nm không? Nó làm khối lượng riêng thay đổi.

*(d)* Ví dụ: "Khối lượng riêng là 0,781 g/cm³, với độ phân tán chừng này giữa năm lần chạy có hạt giống khác nhau. Giá trị đo được là chừng này. Hiệu số cho thấy sai số của trường lực, và chạy lâu hơn sẽ không làm nó nhỏ đi."
:::

## Mỗi bài một buổi tối

::: hint exr:spr-error-of-a-long-run
Trong thời gian $t$ có $t/h$ bước. Với $x$ nhỏ, logarit của $1 + x$ vào khoảng $x$.
:::

::: answer exr:spr-error-of-a-long-run
*(a)* $(1+h^2)^{t/h}$ có logarit $(t/h)\ln(1+h^2) \approx (t/h)\,h^2 = ht$.

*(b)* Theo luỹ thừa bậc nhất, vì bước ngắn cho sai số nhỏ hơn nhưng lại có nhiều bước hơn. Trong @fig:spr-square, đường của quy tắc đơn giản đi lên gấp mười khi bước dài gấp mười.

*(c)* $ht = 0{,}01$ với $t = 10\times2\pi$ cho $h = 1{,}6\times10^{-4}$. Đó là 39 000 bước cho mỗi lần đung đưa.

*(d)* $h^2/4 = 0{,}01$ cho $h = 0{,}2$, tức 31 bước cho mỗi lần đung đưa.

*(e)* Quy tắc đơn giản cần gấp một trăm lần số bước cho mỗi lần đung đưa. Quy tắc tốt hơn vẫn cần 31 bước, vì sai số của nó đến rồi đi, và không lớn lên.
:::

::: hint exr:spr-seven-points
Ba phương trình giống như trong ví dụ, với những con số khác ở vế phải. Với (d), hãy nghĩ đến @fig:spr-left.
:::

::: answer exr:spr-seven-points
*(a)* $1{,}5\,V_1 = 21{,}80 + 3{,}52 - 16{,}56 = 8{,}76$, vậy $V_1 = 5{,}84$. Khi đó $V_2 = 4{,}69 - 5{,}84 = -1{,}15$ và $V_3 = 21{,}80 - 5{,}84 = 15{,}96$ kJ/mol.

*(b)* 13,14, 9,75 và 8,08. Chương trình có 12,80, 8,22 và 8,22.

*(c)* Sai số lớn nhất của bạn là 1,5, ở 90°. Căn của trung bình các bình phương là 0,60. Với phép khớp của máy tính, sai số lớn nhất là 0,8, cũng ở 90°, và căn của trung bình các bình phương là 0,44. Vậy nó chịu thiệt một chút ở ba điểm của bạn, và được lợi nhiều hơn ở các điểm khác.

*(d)* Ba cosin của bạn mô tả *cả* đường cong. Trong MMFF94, các số hạng uốn, kéo giãn và các cặp ở xa cung cấp một phần của nó, và số hạng xoắn riêng của nó chỉ là phần còn lại.
:::

::: hint exr:spr-how-many-at-the-wall
Nếu lớp mỏng, thể tích của nó bằng diện tích bề mặt nhân 0,37 nm.
:::

::: answer exr:spr-how-many-at-the-wall
*(a)* Phần ấy vào khoảng $6\times0{,}37/L$ với cạnh $L$. Để có 1 %, cạnh là 222 nm, và hộp chứa $2{,}3\times10^8$ quả cầu.

*(b)* Với bán kính 5 nm, phần ấy là $1 - (1 - 0{,}37/5)^3 = 21$ %. Với bán kính 500 nm, nó là 0,2 %.

*(c)* Cứ năm nguyên tử của giọt thật thì có một nằm ở bề mặt. Có các bản sao thì không có bề mặt, nên cái hộp sẽ là mô hình của một thứ khác.

*(d)* Hai trong số này: một sóng dài hơn cạnh hộp, một bề mặt, một sự kiện hiếm, một giọt hình thành trong một chất khí, một thay đổi trải trên hơn nửa cạnh hộp.
:::

::: hint exr:spr-time-runs-back
Hãy viết bước bắt đầu ở $x_\mathrm{new}$ với vận tốc $-v_\mathrm{new}$. Rồi thay $v_\mathrm{new}$ bằng biểu thức ở @eq:spr-verlet. Với (c), hãy xem độ lệch lớn lên bao nhiêu lần từ 5 đến 10 ps.
:::

::: answer exr:spr-time-runs-back
*(a)* Vị trí sau bước thứ hai là $x_\mathrm{new} - v_\mathrm{new}\Delta t + F_\mathrm{new}\Delta t^2/(2m)$. Với $v_\mathrm{new} = v + (F + F_\mathrm{new})\Delta t/(2m)$, nó bằng $x_\mathrm{new} - v\Delta t - F\Delta t^2/(2m) = x$. Vận tốc trở thành $-v_\mathrm{new} + (F_\mathrm{new} + F)\Delta t/(2m) = -v$.

*(b)* Không. Nó kết thúc ở $x - F\Delta t^2/m$, chứ không phải ở $x$.

*(c)* Một máy tính giữ khoảng 16 chữ số, nên mỗi bước có một sai số làm tròn nhỏ xíu. Mỗi cú va chạm làm nó lớn thêm. Từ 5 đến 10 ps nó lớn lên gấp 2200, tức gấp 4,7 cho mỗi picô giây. Từ $3{,}4\times10^{-9}$ đến 0,1 nm, nó cần lớn gấp $3\times10^7$, và việc này mất thêm 11 ps. Vậy sau khoảng 21 ps, lối trở về đã mất.

*(d)* *Cái cốc:* có, mực không bao giờ trở lại thành một giọt. *Quả cầu:* với chất lỏng thì không, vì cả hai đoạn phim đều cho thấy những quả cầu chen lấn nhau. (Đoạn phim kết thúc ở một tinh thể hoàn hảo thì tự tố cáo mình.) *Quy tắc:* không, nó như nhau theo cả hai chiều của thời gian. Việc mực loang ra đến từ số cách sắp xếp, và P6 đếm chúng.
:::
