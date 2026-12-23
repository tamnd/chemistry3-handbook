---
title: Lời giải
source: content/P4-chemical-kinetics/03-honest-fits/solutions.md
source_hash: 8d7df66d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:what-a-logarithm-does
1. 1/50 = 0,02, và 1/5 = 0,2. Cùng một sai số của tín hiệu, mà trong logarit thì lớn gấp mười lần.
2. Điểm có $c$ gấp đôi thì có trọng số gấp bốn.
3. Một đường thẳng đơn giản của logarit với phiếu bằng nhau. Logarit nào cũng có cùng độ không đảm bảo đo 0,03.
4. B. Các độ lớn phải co lại theo $c^2$. Trong A mọi điểm có phiếu bằng nhau, còn trong C thì các điểm cuối có nhiều phiếu nhất.
:::

::: answer chk:fit-the-curve-itself
1. Một khoảng hở có thể dương hoặc âm, và trong một tổng thường chúng sẽ triệt tiêu nhau. Bình phương cũng làm cho một khoảng hở lớn bị tính đắt hơn nhiều khoảng hở nhỏ.
2. Của người bạn thứ hai. Độ phân tán là $\sqrt{40/10} = 2{,}0$ cho người thứ nhất và $\sqrt{150/58} = 1{,}6$ cho người thứ hai.
3. Vẽ đường cong cùng với các điểm. Chương trình đã lạc đường. Hãy cho nó một chỗ bắt đầu tốt hơn, lấy từ độ dốc của một đường thẳng của logarit, rồi chạy lại.
4. Khoảng $k$ = 0,12 và $c_0$ = 60. Với $k$ = 0,11, hãy đi theo thung lũng: khi đó $c_0$ tốt nhất là khoảng 58,5.
:::

::: answer chk:what-is-left-over
1. Một bậc thấp hơn một. Số liệu lúc đầu ở dưới đường cong, rồi ở trên, rồi lại ở dưới, nên chúng ít cong hơn một hàm mũ. Cũng hãy nhìn lúc bắt đầu: một khởi đầu chậm, như trong một cái bình còn lạnh, cũng để lại những dấu như thế.
2. Các phần dư theo thời gian. Hãy hỏi thêm xem ở điểm cuối đã phản ứng được bao nhiêu.
3. "Số liệu không quyết định được giữa bậc một và bậc hai." Sau đó cho hằng số của mỗi bậc, hoặc theo dõi lần chạy tiếp theo lâu hơn.
4. Một thứ khác. Các điểm nhảy về cả hai phía của số không, nên định luật tốt. Càng về cuối chúng nhảy càng mạnh, nên sai số của các logarit không bằng nhau, và phiếu bằng nhau là sai.
:::

::: answer chk:an-end-that-nobody-knows
1. Quá lớn. Với một giá trị cuối quá nhỏ, lượng còn lại trông ít hơn thật, nhất là ở gần cuối lần chạy. Lượng chất có vẻ hết nhanh hơn.
2. Tổng thì chắc chắn, với 0. Khi số này quá lớn thì số kia quá nhỏ đúng một lượng như thế. Hiệu thì có 6.
3. Khoảng năm lần $1/k$, tức là 250 s.
4. Lần chạy bên phải: thả giá trị cuối ra, vì các điểm cho thấy nó. Lần chạy bên trái không tìm được giá trị cuối của mình: cả ba đường cong đều đi qua các điểm của nó. Hãy đo giá trị cuối bằng một cách khác, hoặc theo dõi phản ứng lâu hơn.
:::

::: answer chk:one-constant-from-many-runs
1. Vài phần trăm, chứ không phải 0,1. Hai giá trị khác nhau 4 phần trăm, nên trung bình của chúng có độ không đảm bảo đo khoảng 2 phần trăm, và với chỉ hai lần chạy thì cả con số này cũng là một con số thô.
2. $5/\sqrt{6} = 2{,}0$ phần trăm. Để được 1 phần trăm bạn cần 25 lần chạy.
3. Chương trình coi mỗi điểm là một lần thử độc lập. Một sai số như nhau trong cả một lần chạy khi đó được tính như thể nó tự triệt tiêu, và độ không đảm bảo đo ra quá nhỏ.
4. Số lần chạy, nhiệt độ cùng độ không đảm bảo đo của nó, định luật, cách tìm giá trị cuối, và ± chứa những gì. Bảy chữ số không thay được những điều ấy.
:::

## Bài tập

::: answer exr:hon-error-of-a-log
0,01; 0,04 và 0,4. Nó không như nhau theo hai phía: với số đọc 5 là +0,34 về phía trên và −0,51 về phía dưới.
:::

::: solution exr:hon-error-of-a-log
$u(\ln c) = u/c$ cho $2/200 = 0{,}01$, $2/50 = 0{,}04$ và $2/5 = 0{,}4$. Bây giờ là các bước thật: $\ln 5 = 1{,}609$, $\ln 7 = 1{,}946$ và $\ln 3 = 1{,}099$. Về phía trên là 0,337, và về phía dưới là 0,511. Quy tắc $u/c$ coi logarit là một đường thẳng ở gần số đọc. Đó là một hình ảnh tốt khi $u$ nhỏ so với $c$, còn ở 5 ± 2 thì không phải vậy.
:::

::: answer exr:hon-weights-for-five
1; 0,263; 0,056; 0,019 và 0,0006. Hằng số của người đồng nghiệp ra tốt, nhưng lí do thì sai.
:::

::: solution exr:hon-weights-for-five
Các trọng số là $(c/80)^2$: 1; 0,263; 0,056; 0,019 và 0,0006. Ba đường thẳng cho $k$ = 0,087 mỗi phút với phiếu bằng nhau, 0,069 với phiếu theo mức xứng đáng, và 0,067 cho bốn điểm đầu với phiếu bằng nhau. Phản ứng tự đặt ra có 0,070.

Logarit cuối cùng có độ không đảm bảo đo $2/2 = 1$. Vậy điểm ấy không sai. Nó nằm ở khoảng mà một số đọc với sai số này có thể nằm. Với trọng số mà nó xứng đáng, nó không gây hại gì, và bạn không cần một vị quan toà quyết định xem điểm nào trông đúng. Nếu bạn vứt các điểm đi vì vẻ ngoài của chúng, có ngày bạn sẽ vứt đúng cái điểm có điều muốn nói.
:::

::: answer exr:hon-read-ellipse
$k$ = 0,0764 mỗi phút, với độ không đảm bảo đo 0,0017.
:::

::: solution exr:hon-read-ellipse
Cái hộp đi từ 0,076 đến 0,084 và từ 38 đến 42. Hình elip chạm cả bốn cạnh, và nó ngả về bên trái, vì $r$ âm. @fig:hon-answer-ellipse vẽ nó.

Đường nghiêng có độ dốc $r\,u_k/u_E = -0{,}9 \times 0{,}004/2 = -0{,}0018$ cho mỗi đơn vị của giá trị cuối. Giá trị cuối tăng 2, nên $k$ giảm 0,0036 xuống 0,0764. Độ không đảm bảo đo co lại còn $0{,}004\,\sqrt{1-0{,}81} = 0{,}0017$. Điều này đúng nếu giá trị cuối của người bạn là chính xác. Nếu chính nó cũng có độ không đảm bảo đo, thì một phần của độ không đảm bảo đo ấy quay lại qua độ dốc.

::: figure fig:hon-answer-ellipse {fig=p4-03-answer-ellipse width=0.8}
Cái hộp, hình elip và đường nghiêng cho @exr:hon-read-ellipse. Ở giá trị cuối 42, đường nghiêng ở 0,0764.
:::
:::

::: answer exr:hon-write-a-report
$k$ = 0,0122 ± 0,0003 s⁻¹ ở 30,0 ± 0,1 °C, từ ba lần chạy. Còn thiếu vài điều, và phần lời giải nêu tên chúng.
:::

::: solution exr:hon-write-a-report
Một cách viết: "Thuốc nhuộm mất màu theo bậc một với $k$ = 0,0122 ± 0,0003 s⁻¹ ở 30,0 ± 0,1 °C. Đây là trung bình của ba lần chạy, mỗi lần 25 số đọc, theo dõi đến khi 99 phần trăm đã phản ứng. Với mỗi lần chạy, chúng tôi khớp một đường cong hàm mũ với trọng số bằng nhau và giá trị cuối tự do. Số ± là độ không đảm bảo đo chuẩn của trung bình, tính từ độ phân tán giữa các lần chạy ($s$ = 0,0005 s⁻¹), và trong đó không có sai số nào mà mọi lần chạy cùng mắc."

Con số ±0,0001 của chương trình không xuất hiện, vì các lần chạy khác nhau nhiều hơn thế. Những gì cuốn sổ còn thiếu: phương trình của phản ứng và trong dung dịch còn có gì khác, sai số của tín hiệu, các giá trị cuối mà phép khớp tìm được, các phần dư, và nơi cất giữ các số đọc. 0,1 °C của bể nước cũng cần một lời. Không có năng lượng hoạt hoá thì không ai nói được nó làm gì với $k$.
:::

::: answer exr:hon-r-squared-of-the-wrong-order
Bậc một, với 0,9999 so với 0,9991 của bậc không và 0,9973 của bậc hai. Các phần dư quyết định được nhiều hơn những con số này, và một số đọc muộn thì quyết định tốt nhất.
:::

::: solution exr:hon-r-squared-of-the-wrong-order
Đường thẳng của $c$ có $r^2$ = 0,9991, của $\ln c$ là 0,9999, và của $1/c$ là 0,9973. Cả ba trông đều đẹp. Chỗ khác nhau nằm ở chữ số thứ ba, và không ai nên cược vào đó.

Bây giờ hãy khớp ba đường cong với chính $c$ và nhìn những gì còn lại, tính bằng mmHg. Bậc không để lại 0,7; −0,6; −0,8; 0,7. Bậc một để lại −0,3; 0,4; 0,2; −0,3. Bậc hai để lại −1,0; 1,5; 0,9; −1,4. Một áp kế được đọc đến 1 mmHg không loại được bậc không với bốn điểm này. Bậc hai thì khó xảy ra hơn, nhưng bạn cũng chưa nên thề điều đó.

Các định luật tách nhau ra về sau. Ở phút 12, bậc không hứa 71 mmHg, bậc một 113 và bậc hai 134. Một số đọc ở đó là đủ, và lần chạy có 113,5. Ở phút 38, bậc một và bậc hai ở 10 và 56 mmHg, và thực tế còn lại 11,3. Vậy hãy lấy số đọc thật muộn, đừng lấy ở giữa các số đọc kia.
:::

::: answer exr:hon-end-from-three
Giá trị cuối ở 329,8 mmHg, và $k$ = 0,094 mỗi phút. Khi số cuối tăng thêm 1, chúng là 333,7 và 0,083.
:::

::: solution exr:hon-end-from-three
Hai phần tăng thêm là $309{,}0 - 285{,}7 = 23{,}3$ và $320{,}0 - 309{,}0 = 11{,}0$. Tỉ số của chúng là $q = 0{,}472$, và $k = -\ln(0{,}472)/8 = 0{,}0938$ mỗi phút. Mọi phần tăng thêm về sau là $q, q^2, \dots$ của phần cuối, và cộng lại chúng là $11{,}0\,q/(1-q) = 9{,}8$. Giá trị cuối là $320{,}0 + 9{,}8 = 329{,}8$ mmHg.

Với 321,0 ở chỗ cuối, tỉ số là 0,515, $k$ = 0,0829 và giá trị cuối 333,7. Với 319,0 thì sẽ là 326,5 và 0,106. Sai số 1 mmHg của một số đọc làm giá trị cuối dời khoảng 4 và hằng số dời 12 phần trăm. Hãy cược ít thôi. Ba điểm gần lúc cuối là một phỏng đoán đầu tiên tốt cho một chương trình, không phải là một kết quả.
:::

::: answer exr:hon-one-step-apart
$x(t+T) - x(t) = A\,(1-\mathrm{e}^{-kT})\,\mathrm{e}^{-kt}$. Hai phần tăng thêm của lần chạy 26 cho $k$ = 0,0928 mỗi phút.
:::

::: solution exr:hon-one-step-apart
Hãy trừ đi, và giá trị cuối $E$ biến mất:
$$ x(t+T) - x(t) = -A\,\mathrm{e}^{-k(t+T)} + A\,\mathrm{e}^{-kt} = A\,(1-\mathrm{e}^{-kT})\,\mathrm{e}^{-kt}. $$
Thừa số $A(1-\mathrm{e}^{-kT})$ như nhau cho mọi điểm. Vậy logarit của phần tăng thêm là một hằng số trừ $kt$.

Với lần chạy 26, thời gian giữa hai phần tăng thêm là 26 phút, và $\ln(122{,}8/11{,}0) = 2{,}413$. Từ đó $k = 2{,}413/26 = 0{,}0928$ mỗi phút. Với cả tám phần tăng thêm mà bảng cho phép, 122,8; 101,2; 84,2; 70,2; 49,3; 33,4; 23,3 và 11,0, nó là 0,0923 khi mỗi phần có trọng số bằng bình phương của nó, và 0,0925 với trọng số bằng nhau.

Nếu $T$ nhỏ, hai số đọc gần bằng nhau. Khi đó phần tăng thêm là một hiệu nhỏ của hai số lớn, và nó mang sai số của cả hai. Rồi bạn lấy logarit của một con số mà phần lớn là nhiễu, và toàn bộ @sec:what-a-logarithm-does quay trở lại.
:::

::: answer exr:hon-six-runs
Trung bình có trọng số 4,93 ± 0,01, tỉ số Birge 6,9, trung bình thường 5,04 ± 0,09. Hãy in số cuối: $k$ = (5,04 ± 0,09) × 10⁻³ s⁻¹.
:::

::: solution exr:hon-six-runs
Các trọng số $1/u^2$ là 1111, 2500, 625, 1111, 400 và 2500. Chúng cho trung bình 4,933 với độ không đảm bảo đo $1/\sqrt{\sum w} = 0{,}011$. Tổng của $w\,(k_i - \bar{k})^2$ là 237 cho 5 hiệu. Tỉ số Birge là $\sqrt{237/5} = 6{,}9$. Các lần chạy nằm cách nhau xa gấp bảy lần mức mà các thanh sai số cho phép, nên các thanh không chứa toàn bộ sai số.

Trung bình thường là 5,04, độ lệch chuẩn là 0,215, và $0{,}215/\sqrt{6} = 0{,}088$. Trung bình có trọng số chạy theo hai lần chạy có thanh nhỏ, 4,86 và 4,78. Ta không có lí do gì để tin hai lần này hơn các lần khác, vì độ phân tán đáng kể là độ phân tán giữa các lần chạy, và lần chạy nào cũng chịu phần như nhau của nó.
:::

::: answer exr:hon-error-in-percent
$w = c^2/(u_0^2 + a^2c^2)$. Nó là $1/a^2$ khi $c$ lớn và $c^2/u_0^2$ khi $c$ nhỏ. Hai sai số bằng nhau ở $c$ = 50.
:::

::: solution exr:hon-error-in-percent
Độ không đảm bảo đo của logarit là $u/c$, nên
$$ w = \frac{1}{(u/c)^2} = \frac{c^2}{u_0^2 + a^2c^2}. $$
Khi $c$ lớn, $a^2c^2$ lớn hơn $u_0^2$ nhiều, và $w$ tiến đến $1/a^2$: mọi điểm được tính như nhau, và đường thẳng đơn giản là đúng. Khi $c$ nhỏ, $u_0^2$ thắng và $w = c^2/u_0^2$, như với áp kế. Hai phần bằng nhau khi $u_0 = a\,c$, ở $c = 1/0{,}02 = 50$. Một lần chạy từ 1000 xuống 200 được phép dùng đường thẳng đơn giản. Một lần chạy đi tiếp xuống 5 thì không.
:::

::: answer exr:hon-one-bad-point
Đường thẳng. Nó dời đi 0,0097 và đường cong dời đi 0,0007. Hãy vẽ các phần dư của đường cong: một điểm thò ra 10 mmHg.
:::

::: solution exr:hon-one-bad-point
Trong đường thẳng đơn giản, điểm cuối có cánh tay đòn dài nhất và cùng một phiếu như các điểm khác, mà 10 mmHg thì bằng một nửa của những gì còn lại ở đó: 21,3 thay cho 11,3. Logarit nhảy 0,63. Hằng số giảm từ 0,0900 xuống 0,0803. Đường cong thì thấy một khoảng hở 10 mmHg trong một lần chạy 331, vào lúc đường cong gần như nằm ngang và nói rất ít về $k$. Nó dời từ 0,0914 xuống 0,0907.

Đường cong còn chỉ cho bạn chỗ gõ nhầm. Phần dư của nó là +10,5 ở điểm cuối và nhiều nhất là 1,1 ở mọi điểm khác. Trong đường thẳng của logarit, lỗi ấy bị bôi ra các điểm bên cạnh.

Quy tắc của chúng tôi: một điểm được phép ra đi khi bạn biết một nguyên nhân không liên quan gì đến giá trị của nó, như một chỗ chép nhầm, một dòng ghi trong sổ hay một chỗ rò. Trước hết hãy quay về nguồn. Nếu không tìm thấy nguyên nhân, hãy giữ nó lại, hoặc cho cả hai kết quả, có nó và không có nó. Và lúc nào cũng phải viết ra rằng bạn đã làm việc đó.
:::

::: answer exr:hon-how-long
Đến khoảng 8 đến 10 phần trăm. Muốn được 3 phần trăm thì cần khoảng 52 phút.
:::

::: solution exr:hon-how-long
Chu kì bán huỷ 12 phút nghĩa là $k = 0{,}693/12 = 0{,}058$ mỗi phút, nên $kT = 1{,}16$ sau 20 phút. Với giá trị cuối tự do, bảng cho thừa số 10 ở $kT = 1$ và 4,2 ở $kT = 2$. Với sai số 1 phần trăm, như thế là hơi dưới 10 phần trăm. (Phép tính đầy đủ cho 8,2.) Muốn được 3 phần trăm bạn cần thừa số 3,0, ứng với $kT = 3$, tức là $3/0{,}058 = 52$ phút.

Trong hình của bạn, cả hai hình elip ngả về bên trái, vì giá trị cuối cao hơn đi với hằng số nhỏ hơn. Hình của lần chạy ngắn dài và mảnh, với độ tương quan −0,99. Hình của lần chạy dài hẹp hơn gần ba lần theo $k$ và hơn năm lần theo giá trị cuối. Nó ngả ít hơn, với −0,91.
:::

::: answer exr:hon-limit-of-the-end
$\delta k/k = -4\,\delta/c_0$ và $\delta c_0 = 0$.
:::

::: hint exr:hon-limit-of-the-end
Khi giá trị cuối quá lớn một lượng $\delta$, phép khớp nhận được các số đọc $c + \delta$. Hãy hỏi những thay đổi nhỏ nào của $c_0$ và $k$ bắt chước hằng số $\delta$ tốt nhất. Ở gần các giá trị đúng, đường cong thay đổi một lượng $\delta c_0\,\mathrm{e}^{-kt} - c_0\,\delta k\,t\,\mathrm{e}^{-kt}$. Hãy thay các tổng theo số đọc bằng các tích phân từ không đến vô cùng.
:::

::: solution exr:hon-limit-of-the-end
Viết $a = \delta c_0$ và $b = -c_0\,\delta k$. Ta tìm $a$ và $b$ làm cho
$$ \int_0^\infty \big(\delta - a\,\mathrm{e}^{-kt} - b\,t\,\mathrm{e}^{-kt}\big)^2\,\mathrm{d}t $$
nhỏ hết mức có thể. (Riêng tích phân của $\delta^2$ thì không có giới hạn, nhưng nó không phụ thuộc vào $a$ và $b$. Hãy lấy một thời gian dài thay cho vô cùng, và những gì viết sau đây không đổi.) Các độ dốc theo $a$ và theo $b$ phải bằng không:
$$ \frac{a}{2k} + \frac{b}{4k^2} = \frac{\delta}{k}, \qquad \frac{a}{4k^2} + \frac{b}{4k^3} = \frac{\delta}{k^2}. $$
Nhân phương trình thứ nhất với $2k$ và phương trình thứ hai với $4k^2$. Khi đó $a + b/2k = 2\delta$ và $a + b/k = 4\delta$. Hiệu của chúng cho $b = 4k\delta$, và vì vậy $a = 0$. Với $b = -c_0\,\delta k$, đây là $\delta k/k = -4\,\delta/c_0$.

Một lần chạy ngắn hơn cho ít hơn. Tính bằng máy, với nhiều số đọc và 1 phần trăm ở giá trị cuối, $k$ dời 1,6 phần trăm khi $kT = 1$, 2,9 phần trăm khi $kT = 3$, và 3,7 phần trăm khi $kT = 5$. Đường thẳng đơn giản có 1,7; 5,6 và 22 phần trăm cho cùng những lần chạy ấy. Nó không có giới hạn, vì trong @eq:hon-end-moves-k mỗi điểm kéo với mức $1/c_i$, và số này lớn lên mãi khi $c_i$ về 0. Bạn đợi càng lâu thì càng tệ.
:::

::: answer exr:hon-drifting-baseline
Một hình cánh cung với một đoạn dốc ở cuối: số 0 của dụng cụ trôi xuống. Với độ trôi là con số thứ tư, $k$ = 0,098 ± 0,002 mỗi phút. Chúng tôi đã làm ra lần chạy này với 0,100.
:::

::: hint exr:hon-drifting-baseline
Một phản ứng bậc một không thể tăng đến 93 rồi lại giảm. Còn thứ gì khác có thể thay đổi chậm trong một giờ? Hãy thêm vào định luật một đường thẳng theo thời gian, với thêm một con số tự do, hoặc chỉ dùng phần của lần chạy mà độ trôi còn nhỏ.
:::

::: solution exr:hon-drifting-baseline
Các phần dư đi cộng, trừ, cộng, trừ, và ba số cuối giảm dần. Chính các số đọc cũng giảm sau phút 45. Định luật bậc một không có cách nào làm được điều này. Vậy hoặc có một phản ứng thứ hai, hoặc số 0 của dụng cụ dời chỗ.

Hãy lấy điều thứ hai làm giả định, và viết $x = E - A\,\mathrm{e}^{-kt} + gt$. Phép khớp cho $k$ = 0,098 ± 0,002 mỗi phút, $E$ = 100,5 ± 1,2 và $g$ = −0,158 ± 0,024 mỗi phút. Độ phân tán giảm từ 1,12 xuống 0,46. Nếu làm bằng tay, hãy thử vài giá trị của độ trôi, cộng bù nó vào các số đọc rồi khớp mỗi lần. Tổng các bình phương là 12,5 khi không có độ trôi, 3,2 với −0,10, 1,9 với −0,15 và 2,5 với −0,20.

Một cách khác là chỉ dùng 30 phút đầu. Cách này cho 0,104 ± 0,003. Nó gần sự thật hơn 0,111 và không cần định luật nào cho độ trôi, nhưng độ trôi vẫn còn trong đó.

Con số $r^2$ so với một đường nằm ngang, mà bất cứ đường cong nào tăng đến 90 rồi ở lại đó đều tốt hơn một đường nằm ngang rất nhiều. Vậy 0,999 nói rằng có một thứ gì đó đã phản ứng. Nó không nói rằng hằng số đúng, và ở đây hằng số sai 11 phần trăm, gần bốn lần số ± được in ra. Những gì ta phải giả định: độ trôi là một đường thẳng theo thời gian, và không có phản ứng thứ hai nào làm ra nó. Một lần chạy có dụng cụ mà không có phản ứng sẽ kiểm tra được điều này.
:::

::: answer exr:hon-grid-by-hand
$k$ = 0,0913 mỗi phút, với $c_0$ = 340 mmHg. Cả 16 điểm cho 0,0914.
:::

::: hint exr:hon-grid-by-hand
Đặt $e_i = \mathrm{e}^{-kt_i}$. Với một đường thẳng $c = c_0 e$ qua gốc, độ dốc tốt nhất là $c_0 = \sum c_i e_i / \sum e_i^2$. Với một parabol qua ba điểm cách đều nhau $h$, có các giá trị $Q_1$, $Q_2$ và $Q_3$, chỗ thấp nhất cách điểm giữa $h\,(Q_1 - Q_3)/\big(2\,(Q_1 - 2Q_2 + Q_3)\big)$.
:::

::: solution exr:hon-grid-by-hand
Với $k$ = 0,090 bạn được $c_0$ = 337,34 và $Q$ = 2,53. Với 0,091 là 339,44 và 0,58, và với 0,092 là 341,55 và 1,10, tất cả tính bằng mmHg và mmHg². Hãy giữ năm chữ số trên đường đi, vì $Q$ được làm từ những hiệu nhỏ.

Parabol có chỗ thấp nhất ở
$$ \qty{0.091}{} + \frac{\qty{0.001}{}\,(\qty{2.53}{} - \qty{1.10}{})}{2\,(\qty{2.53}{} - \qty{1.16}{} + \qty{1.10}{})} = \qty{0.0913}{}. $$
Một chương trình tìm được 0,09128, với $c_0$ = 340,0 và $Q$ = 0,48. Bốn điểm và một máy tính cầm tay cho hằng số của 16 điểm đúng đến 0,1 phần trăm. Một phần đó là may mắn, vì ± từ bốn điểm thì rộng hơn.
:::

::: answer exr:hon-plan-for-one-percent
Khoảng 1000 phút cho mỗi lần chạy, 20 số đọc, 11 lần chạy, và một bể nước tốt đến vài phần trăm của một kelvin. Đừng mua dụng cụ ấy.
:::

::: hint exr:hon-plan-for-one-percent
Bảng ở @sec:hon-how-long cho sai số của một lần chạy. Hãy gộp nó với 3 phần trăm giữa các lần chạy, bằng các bình phương. Sau đó dùng @eq:hon-mean-of-runs để tìm $N$.
:::

::: solution exr:hon-plan-for-one-percent
*Lần chạy.* Giá trị cuối chưa biết, nên hãy theo dõi đến $kT = 5$. Đó là $5/0{,}005 = 1000$ phút, khoảng 17 giờ. Với 20 số đọc, thừa số là 2,5, và $u/c_0 = 1/200 = 0{,}005$. Khi đó một lần chạy cho $k$ đúng đến 1,25 phần trăm.

*Số lần chạy.* Cùng với 3 phần trăm giữa các lần chạy, một kết quả có độ không đảm bảo đo $\sqrt{3^2 + 1{,}25^2} = 3{,}25$ phần trăm. Để được 1 phần trăm bạn cần $N = 3{,}25^2 = 10{,}6$, tức là 11 lần chạy.

*Bể nước.* Một kelvin đáng giá 11,5 phần trăm. Sai số của nhiệt kế như nhau trong mọi lần chạy, và không trung bình nào xoá được nó. Với 1 phần trăm, bể nước được phép lệch nhiều nhất 0,09 K, và khi đó không còn chỗ cho bất cứ thứ gì khác. Hãy đòi 0,03 K, tức là 0,35 phần trăm.

*Dụng cụ.* Số đọc nhiều gấp bốn lần làm sai số của một lần chạy giảm một nửa, từ 1,25 xuống khoảng 0,6 phần trăm. Khi đó kết quả của một lần chạy có độ không đảm bảo đo $\sqrt{3^2 + 0{,}6^2} = 3{,}06$ phần trăm, và bạn cần 10 lần chạy thay cho 11. Hãy để dành tiền, và tìm xem vì sao các lần chạy khác nhau 3 phần trăm.
:::
