---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/08-many-reactions/solutions.md
source_hash: cfab36c6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:from-a-list-to-equations
1. Số của R ở hàng thứ ba. Giai đoạn ấy lấy đi hai R, nên số ấy phải là −2.
2. $r_1 = k_1\,p\,q$, $r_2 = k_2\,r$ và $r_3 = k_3\,r\,r$.
3. X thay đổi 0. Tuy vậy nó vẫn đứng trong tốc độ, vì giai đoạn ấy nhận X vào trước rồi mới trả lại. Chất giúp đỡ theo cách này gọi là chất xúc tác.
4. Tổng giữ nguyên, vì nó không hỏi một hằng số lớn bao nhiêu. Các đường cong thì không. Chúng có hình dạng như cũ, nhưng tất cả diễn ra trong một nửa thời gian.
:::

::: answer chk:the-calm-reaction-that-broke
1. Mỗi bước nhân cú đẩy với −0,6, nên $\lambda h = 1{,}6$, và $\lambda = 1{,}6/0{,}010 = 160$ mỗi giây. Bước an toàn dài nhất là $2/160 = 0{,}0125$ s.
2. Tốc độ tắt lớn nhất quyết định: $2/5000 = 4 \times 10^{-4}$ s. Một phút cần ít nhất $60/(4 \times 10^{-4}) = 150\,000$ bước.
3. Chia đôi bước rồi so. Cũng nên hỏi chương trình xem dọc đường có lượng nào nhỏ hơn 0 không.
4. Mọi tốc độ tắt đều tăng gấp đôi, nên bước an toàn dài nhất còn một nửa.
:::

::: answer chk:look-from-the-end
1. P xuống dưới 0, mà một bước nhìn từ điểm cuối thì không bao giờ như thế. Vậy P tính từ điểm đầu, với $1 - kh = -0{,}4$ và $kh = 1{,}4$. Q nhìn từ điểm cuối: $1/2{,}4 = 0{,}417$.
2. $kh = 3$, nên còn lại $1/(1 + 3) = 0{,}25$. Như thế là nhiều gấp năm lần, mặc dù không có gì trông sai cả. Một bước êm vẫn có thể là một bước tồi.
3. Số đoán 1 sai $1 - 1 - 2 = -2$, và số này giảm nhanh gấp 5 lần $x$ tăng. Số đoán tiếp theo là $1 - 2/5 = 0{,}6$. Nó sai −0,32 và giảm nhanh gấp 3,4 lần: 0,506. Đáp án đúng là 0,5.
4. Ổn định nghĩa là sai số không lớn lên. Nó không có nghĩa là sai số nhỏ. Bạn ấy vẫn cần một lượt chạy thứ hai với bước ngắn hơn.
:::

::: answer chk:a-step-that-chooses-its-length
1. P: 102 bước và 0,8 %. Q: 285 bước và 0,1 %. R: 867 bước và 0,011 %. Với một hình vẽ thì P là đủ, vì không ai nhìn ra 0,8 phần trăm trên một nét vẽ.
2. Nó bị từ chối, vì 9 lớn hơn 1. Độ dài tiếp theo là $0{,}9 \times 2/\sqrt{9} = 0{,}6$ s.
3. $0{,}74 - 0{,}06 = 0{,}68$.
4. Trong phản ứng này, phần nhanh quên đi mọi sai số, và cuối cùng gần như tất cả là C. Một phản ứng khác có thể giữ lại các sai số hay để chúng lớn lên, và khi ấy cột cuối sẽ trông tệ hơn.
:::

::: answer chk:twenty-four-reactions-of-clean-air
1. P là HO: nó chỉ có mặt khi có ánh sáng, và đỉnh của nó ở gần giữa trưa. Q là NO: từ sáng sớm ánh sáng làm ra nó từ $\ce{NO2}$, rồi suốt cả ngày nitrogen đi tiếp thành $\ce{HNO3}$. R là HCHO: nó còn lại suốt đêm.
2. $1{,}165 \times 10^{-2} \times 0{,}5^{0{,}244} \times \mathrm{e}^{-0{,}534} = 5{,}8 \times 10^{-3}$ mỗi giây. Một $\ce{NO2}$ tiêu biểu sống khoảng 170 s, tức là gần ba phút.
3. Không bài nào. Mọi nguyên tử đều còn, và bước dài một nửa cho đúng đáp án ấy. Phải có người so danh sách với nguồn của nó.
4. Ví dụ: các phân tử từ động cơ và sơn, nhiều NO hơn hẳn, mặt đất nơi các chất đọng lại, hoặc gió mang tất cả những thứ ấy đi.
:::

## Những bước đầu tiên

::: answer exr:mny-four-steps
(a) Các hàng: −1 −1 +1 0 0; +1 +1 −1 0 0; 0 0 −1 +1 0; 0 −1 0 −1 +1. (b) Chỉ tốc độ đầu khác 0, nó bằng 2. (c) A −0,111; B −0,206; C −0,025; D +0,041; E +0,095. (d) A + C + D + E, và B + C + D + 2 E.
:::

::: solution exr:mny-four-steps
(a) Theo thứ tự A, B, C, D, E, các hàng là −1, −1, +1, 0, 0; rồi +1, +1, −1, 0, 0; rồi 0, 0, −1, +1, 0; và 0, −1, 0, −1, +1.

(b) $r_1 = 2 \times 1 \times 1 = 2$. Ba giai đoạn kia cần C hoặc D, mà chưa có chất nào, nên tốc độ của chúng là 0. Các độ dốc là −2, −2, +2, 0 và 0.

(c) $r_1 = 2 \times 0{,}4405 \times 0{,}3828 = 0{,}3372$, $r_2 = 0{,}5 \times 0{,}4522 = 0{,}2261$, $r_3 = 0{,}3 \times 0{,}4522 = 0{,}1357$, và $r_4 = 5 \times 0{,}0495 \times 0{,}3828 = 0{,}0947$. Độ dốc của A là $-r_1 + r_2 = -0{,}1111$. B có $-r_1 + r_2 - r_4 = -0{,}2059$. C có $r_1 - r_2 - r_3 = -0{,}0245$. D có $r_3 - r_4 = +0{,}0409$, và E có $+0{,}0947$.

(d) C giữ một A và một B, D cũng vậy. E giữ một A và hai B. Tất cả A cộng lại là $0{,}4405 + 0{,}4522 + 0{,}0495 + 0{,}0577 = 0{,}9999$. Tất cả B cộng lại là $0{,}3828 + 0{,}4522 + 0{,}0495 + 2 \times 0{,}0577 = 0{,}9999$. Cả hai đáng lẽ bằng 1, và chữ số cuối đã mất vì làm tròn.

::: figure fig:mny-answer-four {fig=f5-08-answer-four-steps width=1}
Mười giây đầu của danh sách này. B cạn hết, nên còn thừa gần một nửa A.
:::
:::

::: answer exr:mny-longest
(a) 0,4 s; 10 s và $6{,}7 \times 10^{-4}$ s. (b) 900 000. (c) Còn $10^{-13}$ của nó.
:::

::: solution exr:mny-longest
(a) $2/5 = 0{,}4$ s, $2/0{,}2 = 10$ s, và $2/3000 = 6{,}7 \times 10^{-4}$ s.

(b) Tốc độ tắt lớn nhất quyết định cho tất cả. $600/(6{,}67 \times 10^{-4}) = 900\,000$ bước.

(c) $\mathrm{e}^{-3000 \times 0{,}010} = \mathrm{e}^{-30} \approx 10^{-13}$. Nhưng chương trình lúc nào cũng để sót lại một chút, ít ra là do làm tròn. Với một bước dài hơn, chút ấy lớn lên sau mỗi bước (@eq:mny-push), và không có gì nhỏ đến mức không thể lớn lên theo cách ấy.
:::

::: answer exr:mny-ringing
(a) −0,6. (b) 80 mỗi giây; 0,025 s. (c) −11,2 rồi 15,7. (d) 3,1.
:::

::: solution exr:mny-ringing
(a) $-4{,}8/8 = -0{,}6$, và hai bước kia cũng cho số ấy.

(b) $1 - \lambda h = -0{,}6$, nên $\lambda h = 1{,}6$ và $\lambda = 1{,}6/0{,}020 = 80$ mỗi giây. Bước an toàn dài nhất là $2/80 = 0{,}025$ s.

(c) Bây giờ $1 - 80 \times 0{,}030 = -1{,}4$. Cú đẩy thành $-11{,}2$ rồi $+15{,}7$. Nó lớn lên.

(d) $8/(1 + 1{,}6) = 3{,}1$.
:::

::: answer exr:mny-which-sum
(b) 1 E và 2 P. (c) E + ES, và S + ES + P. (d) Tổng thứ hai: nó cho 9 thay vì 8.
:::

::: solution exr:mny-which-sum
(a) Lúc đầu ống nghiệm trong suốt và không màu. Lúc cuối nó trong suốt và màu vàng. E và ES ít đến nỗi bạn chẳng thấy gì của chúng.

(b) Trong 3 E, hai nằm trong ES, nên còn 1 E tự do. Trong 8 S, 4 còn tự do và 2 nằm trong ES, nên 2 đã thành P. Hình vẽ có 1 E, 2 ES, 4 S và 2 P.

(c) Theo thứ tự E, S, ES, P, các hàng là −1, −1, +1, 0; rồi +1, +1, −1, 0; và +1, 0, −1, +1. Trong mỗi hàng, số của E và của ES cộng lại bằng 0, nên E + ES giữ nguyên. Số của S, ES và P cộng lại bằng 0, nên S + ES + P giữ nguyên. Trong hộp: $1 + 2 = 3$, và $4 + 2 + 2 = 8$.

(d) $1 + 2 = 3$ là đúng. $4 + 2 + 3 = 9$ thì không phải 8. Có một P từ đâu không biết hiện ra. Tổng thứ nhất không thấy được điều đó, vì P không có mặt trong nó.
:::

## Thêm một ý nữa

::: answer exr:mny-one-end-step
(a) $a/(1 + kh)$ và $b + kh\,a/(1 + kh)$. (b) 0,333 A và 0,667 B. (c) 0,25 rồi 0,167, và số này là tốt nhất.
:::

::: solution exr:mny-one-end-step
(a) Các lượng mới thoả mãn $a' = a - kh\,a'$ và $b' = b + kh\,a'$. Phương trình đầu cho $a' = a/(1 + kh)$, rồi $b' = b + kh\,a/(1 + kh)$. Cộng hai phương trình lại: $a' + b' = a + b$.

(b) $kh = 0{,}5 \times 4 = 2$. A là $1/3 = 0{,}333$ và B là 0,667.

(c) Bây giờ $kh = 1$ cho mỗi nửa: $1/2$ rồi $1/4$. Đi thêm đúng chừng ấy: $0{,}25 - (0{,}333 - 0{,}25) = 0{,}167$. Các sai số là 0,20; 0,11 và 0,03. Với một bước dài như thế thì ngay cả số tốt nhất cũng chỉ là một đáp án thô.
:::

::: answer exr:mny-how-long
(a) 14 phút. (b) Gần một năm. (c) Bước nhìn từ điểm cuối thắng, khoảng 250 000 lần.
:::

::: solution exr:mny-how-long
(a) Một ngày có 86 400 s, nên cần $8{,}6 \times 10^8$ bước và 864 s, khoảng 14 phút.

(b) $86\,400/(3 \times 10^{-9}) = 2{,}9 \times 10^{13}$ bước. Mỗi giây một triệu bước thì mất $2{,}9 \times 10^7$ s, khoảng 330 ngày. Cái ngày ấy sẽ qua từ lâu trước khi tính xong về nó.

(c) $11\,656 \times 10\,000 = 1{,}2 \times 10^8$ bước đơn giản, tức là khoảng hai phút. Tỉ số là $2{,}9 \times 10^{13}/(1{,}2 \times 10^8) \approx 250\,000$. Con số 10 000 là phỏng đoán, và nó có sai mười lần thì đáp án cũng không hề gì.
:::

::: answer exr:mny-two-alike
(a) $x = 1 - kh\,x^2$; 0,5, vì nghiệm kia là −1. (b) 0,6; 0,506; 0,50002. (c) Đúng là 0,333 và 0,0050. Bước này cho 0,5 và 0,068, còn Euler cho −199.
:::

::: solution exr:mny-two-alike
(a) $x = 1 - kh\,x^2$. Với $kh = 2$ thì đó là $2x^2 + x - 1 = 0$, có $x = (-1 \pm \sqrt{1 + 8})/4$, tức là 0,5 hoặc −1. Không lượng nào âm, nên đáp án là 0,5.

(b) Chỗ "sai" là $1 - x - 2x^2$, và nó giảm nhanh gấp $1 + 4x$ lần $x$ tăng. Từ 1: sai −2, chia cho 5, được 0,6. Từ 0,6: sai −0,32, chia cho 3,4, được 0,5059. Từ đó ta được 0,50002. Nếu bạn bắt đầu ở phía các số dương, các số đoán sẽ tìm đến nghiệm dương.

(c) Với $kh = 2$, giá trị đúng là 0,333, và bước này cho 0,5. Với $kh = 200$, giá trị đúng là $1/201 = 0{,}0050$, và bước này cho $(-1 + \sqrt{801})/400 = 0{,}068$. Như thế là nhiều gấp 14 lần, nhưng vẫn là một lượng có thể có. Euler cho $1 - 200 = -199$.
:::

::: answer exr:mny-lost-atom
(a) 2 mol và 1,5 mol; đáng lẽ phải giữ nguyên 2. (b) Dòng cuối phải là `2 NO2`. (c) Ba thay vì bốn. (d) Nitrogen chỉ mất đi khi giai đoạn cuối xảy ra.
:::

::: solution exr:mny-lost-atom
(a) Một $\ce{N2O5}$ có hai nguyên tử nitrogen, nên lúc đầu có 2 mol. Lúc cuối đường cong ở 1,5. Một phần tư đã biến mất.

(b) Dòng 1, 2 và 3 cân bằng. Dòng cuối có 2 N và 4 O ở bên trái, 1 N và 2 O ở bên phải. Nó phải là `NO + NO3 -> 2 NO2`.

(c) Hai $\ce{N2O5}$ tách ra thành hai $\ce{NO2}$ và hai $\ce{NO3}$. Một $\ce{NO3}$ cho ra một NO ở giai đoạn thứ ba, trong đó $\ce{NO2}$ quay ra còn nguyên. NO này lấy nốt $\ce{NO3}$ kia. Danh sách đúng làm ra hai $\ce{NO2}$ từ đó, tất cả là bốn. Danh sách sai chỉ làm ra một, tất cả là ba. Vậy còn lại 3 trong 4 nguyên tử nitrogen, và $2 \times 3/4 = 1{,}5$.

(d) Mỗi lần giai đoạn cuối xảy ra thì một nguyên tử biến mất. Nó xảy ra đúng bằng số lần $\ce{N2O5}$ mất hẳn, nên tổng giảm cùng với đường cong của $\ce{N2O5}$.
:::

::: answer exr:mny-two-tolerances
(a) 0,03 mm; như thế là đủ tốt. (b) $10^{-4}$. (c) Khoảng 3,1 lần, gần bằng $\sqrt{10}$. (d) Khoảng 8600.
:::

::: solution exr:mny-two-tolerances
(a) Nếu 5 cm ứng với các lượng từ 0 đến 1 thì $0{,}0006 \times 50$ mm $= 0{,}03$ mm. Một nét in dày gấp mấy lần thế. Dung sai $10^{-2}$ là đủ cho hình này.

(b) Với $10^{-3}$ thì sai số là 0,10 %, và như thế là sát ngay giới hạn. Với $10^{-4}$ thì nó là 0,011 %. Sai số của chương trình nên nhỏ hơn nhiều so với sai số mà bạn chịu được, vậy hãy chọn $10^{-4}$.

(c) $867/285 = 3{,}0$ và $2712/867 = 3{,}1$. Sai số của một bước tăng theo bình phương độ dài của nó. Muốn sai số còn một phần mười thì bước phải ngắn đi $\sqrt{10} = 3{,}2$ lần, và khi đó số bước nhiều gấp 3,2 lần.

(d) $2712 \times 3{,}16 = 8600$. Chương trình cần 8558.
:::

::: answer exr:mny-steady
(b) $9{,}185 \times 10^{-6}$. (c) $3{,}65 \times 10^{-5}$. (d) 71 583 A, 28 416 C và đúng một B.
:::

::: solution exr:mny-steady
(a) B được thêm $0{,}04\,a$ ở giai đoạn 1. Nó mất $3 \times 10^7\,b^2$ ở giai đoạn 2, mỗi lần một B, và $10^4\,b\,c$ ở giai đoạn 3. Khi độ dốc bằng 0, phần thêm và phần mất bằng nhau.

(b) Đó là một phương trình bậc hai của $b$:
$$ b = \frac{-10^4 c + \sqrt{(10^4 c)^2 + 4 \times 3 \times 10^7 \times \qty{0.04}{}\,a}}{2 \times 3 \times 10^7} = \frac{-2842 + 3393}{6 \times 10^7} = \qty{9.185}{} \times 10^{-6}. $$
Chương trình tốt có 9,186. Bạn có để ý căn bậc hai không? Nó là 3393 mỗi giây, đúng tốc độ tắt lớn của @sec:mny-two-speeds.

(c) Với $c = 0$ ta có $b = \sqrt{0{,}04/(3 \times 10^7)} = 3{,}65 \times 10^{-5}$. Đó là giá trị cao nhất mà B từng có.

(d) 71 583 A, 28 416 C và 1 B. Cái cốc trông yên lặng, và không ai vẽ được cái hộp này. Nhưng toàn bộ C đều đã đi qua một B như thế.

(e) Bạn ấy không được bỏ B ra, nhưng được tính nó từ $a$ và $c$ bằng phương trình này. Khi đó tốc độ tắt nhanh biến khỏi chương trình, và ngay cả Euler cũng đi được những bước dài hàng giây. Bạn ấy mất hai phần nghìn giây đầu tiên, lúc B leo lên. Trong bốn ngày sau đó sẽ chẳng ai tiếc chúng.
:::

## Xa hơn một bước

::: hint exr:mny-three-tanks
A không hỏi các chất khác làm gì. Hãy giải phương trình của nó trước, rồi đặt đáp án vào phương trình sau.
:::

::: answer exr:mny-three-tanks
(b) Sau hai bước: 0,444; 0,111; 0,386 và 0,059. (c) B nhảy xuống −0,25, vì $2h = 2$ là giới hạn. (d) Sai số của A giảm từ 0,077 xuống 0,042.
:::

::: solution exr:mny-three-tanks
(a) Với $h = 1$ min:
$$ a' = \frac{a}{\qty{1.5}{}}, \qquad b' = \frac{b + \qty{0.5}{}\,a'}{3}, \qquad c' = \frac{c + 2\,b'}{\qty{1.1}{}}, \qquad d' = d + \qty{0.1}{}\,c'. $$
Theo thứ tự A, B, C, D thì mỗi phương trình chỉ có một ẩn. Trong một danh sách có đường quay lại thì cách này không dùng được.

(b) Bước thứ nhất: 0,6667; 0,1111; 0,2020; 0,0202. Bước thứ hai: 0,4444; 0,1111; 0,3857; 0,0588. Cả hai tổng đều là 1,0000.

(c) Các lượng sau mỗi bước là 0,5; 0,5; 0; 0; rồi 0,25; −0,25; 1; 0; rồi 0,125; 0,375; 0,4; 0,1; và 0,0625; −0,3125; 1,11; 0,14. B nhảy lên nhảy xuống và không chịu yên. Tốc độ tắt của nó là 2 mỗi phút, nên bước an toàn dài nhất là $2/2 = 1$ min, và ta đứng đúng ngay trên mép. Các tổng vẫn là 1.

(d) A sai $0{,}444 - 0{,}368 = 0{,}077$ với các bước 1 min, và sai $0{,}410 - 0{,}368 = 0{,}042$ với các bước 0,5 min. Bước còn một nửa thì sai số còn khoảng một nửa.
:::

::: hint exr:mny-swing
Câu (d) là cái thước để đo cho câu (c). Nếu $V$ lớn lên thì vòng tròn lớn lên.
:::

::: answer exr:mny-swing
(a) Cả hai đứng yên ở X = Y = 1. (b) 1,25 và 0,5; 1,56 và 0,56; 1,90 và 0,72. (c) Euler làm dao động lớn lên, còn bước nhìn từ điểm cuối làm nó tắt. (d) 2,19 lúc đầu; 3,51 và 2,03. (e) Chia đôi bước.
:::

::: solution exr:mny-swing
(a) X được thêm một ở giai đoạn đầu và mất một ở giai đoạn hai: $X - XY$. Y được thêm một ở giai đoạn hai và mất một ở giai đoạn ba: $XY - Y$. Cả hai bằng 0 khi X = 1 và Y = 1. (Chúng cũng bằng 0 khi chẳng có gì cả.)

(b) Lúc đầu các độ dốc là $1 - 0{,}5 = 0{,}5$ và $0{,}5 - 0{,}5 = 0$, nên ta được 1,25 và 0,5. Rồi các độ dốc là 0,625 và 0,125, và ta được 1,5625 và 0,5625. Rồi 0,6836 và 0,3164 cho 1,904 và 0,721.

(c) Euler thổi phồng dao động lên, cho đến khi X âm và tất cả vỡ. Bước nhìn từ điểm cuối nuốt mất dao động. Cái thứ nhất trông dữ dội, còn cái thứ hai trông như phản ứng đã đứng yên. Cả hai bức tranh đều do phương pháp vẽ ra.

(d) Lúc đầu: $1 - 0 + 0{,}5 + 0{,}693 = 2{,}193$. Euler: $0{,}293 + 1{,}228 + 3{,}133 - 1{,}142 = 3{,}51$. Nhìn từ điểm cuối: $0{,}841 + 0{,}173 + 1{,}156 - 0{,}145 = 2{,}03$. Giá trị thấp nhất có thể có là 2, khi đứng yên.

(e) Chia đôi bước, hoặc cho dung sai nhỏ đi mười lần. Dao động mà chính phản ứng làm cho tắt thì trông vẫn như cũ. Dao động mà phương pháp nuốt mất thì kéo dài hơn khi bước ngắn hơn.
:::

::: hint exr:mny-one-and-two
Cho câu (b): $\frac{1}{(1 + u)^2} = 1 - 2u + 3u^2 - \dots$ với $u = z/2$.
:::

::: answer exr:mny-one-and-two
(a) $z^2/2$. (b) $z^2/4$. (c) Hai phần có $z^2$ triệt tiêu nhau, và còn lại $z^3$. (d) 0,0043; 0,0022 và 0,00013.
:::

::: solution exr:mny-one-and-two
(a) $(1 - z + z^2) - (1 - z + z^2/2) = z^2/2$.

(b) $\frac{1}{(1 + z/2)^2} = 1 - z + \frac{3}{4}z^2 - \dots$ Sai số là $\frac{3}{4}z^2 - \frac{1}{2}z^2 = \frac{1}{4}z^2$, bằng một nửa lúc trước.

(c) Hai lần sai số thứ hai trừ sai số thứ nhất là $2 \times \frac{z^2}{4} - \frac{z^2}{2} = 0$. Phần còn lại bắt đầu từ $z^3$. Với $z$ nhỏ thì phần này ít hơn nhiều.

(d) Một bước cho $1/1{,}1 = 0{,}909091$, hai nửa bước cho $1/1{,}05^2 = 0{,}907029$, và đi thêm đúng chừng ấy thì được 0,904968. Giá trị đúng là 0,904837. Các sai số là 0,00425; 0,00219 và 0,00013. Sai số cuối nhỏ hơn sai số thứ hai 17 lần, với cùng một công sức.

(e) Như thế là thận trọng: chương trình nói đáp án của mình kém hơn thực tế. Điều đó trung thực, chừng nào không ai đem dung sai ra nói là sai số của đáp án. Chương trình không biết sai số của đáp án tốt hơn. Muốn biết thì nó phải tính một đáp án còn tốt hơn nữa, và cứ thế mãi không dứt.
:::

::: hint exr:mny-which-constant
10 phần trăm nhiều hơn là gấp 1,10 lần. Gấp 1,26 lần là nhiều hơn 26 phần trăm, tức là 2,6 lần chừng ấy.
:::

::: answer exr:mny-which-constant
(a) Giai đoạn 8; giai đoạn 23 và 24. (b) Lần lượt: −9, +14, −4, −7, +3, −4 và −20 phần trăm. (c) Giai đoạn 24, và giai đoạn 8 bám sát ngay sau. (d) $s = -0{,}21$, và −14 phần trăm, bằng giai đoạn 8.
:::

::: solution exr:mny-which-constant
(a) Giai đoạn 8 làm HO thay đổi nhiều nhất, 5,3 phần trăm. Hằng số của giai đoạn 23 và 24 được biết kém nhất, có thể sai gấp 2 lần.

(b) Giai đoạn 6: $2{,}6 \times (-3{,}6) = -9$ phần trăm. Giai đoạn 8: $2{,}6 \times 5{,}3 = +14$. Giai đoạn 11: $1{,}2 \times (-3{,}5) = -4$. Giai đoạn 12: $2 \times (-3{,}7) = -7$. Giai đoạn 19: $2{,}6 \times 1{,}2 = +3$. Giai đoạn 23: $10 \times (-0{,}4) = -4$. Giai đoạn 24: $10 \times (-2{,}0) = -20$.

(c) Giai đoạn 24, $\ce{HO + NO2}$, đứng đầu, và giai đoạn 8 đứng thứ hai. Chỉ một cột thì không cho bạn biết điều này. Hằng số của giai đoạn 23 được biết kém chẳng khác gì của giai đoạn 24, nhưng HO gần như không cần đến nó.

(d) $0{,}98 = 1{,}10^{s}$, nên $s = \ln 0{,}98/\ln 1{,}10 = -0{,}21$. Với số lần là 2 thì đó là $2^{-0{,}21} = 0{,}86$, tức là −14 phần trăm. Bây giờ giai đoạn 8 và 24 ngang nhau, và bạn được chọn cái nào dễ đo hơn. Một phép ước lượng có thể đặt hai thứ cùng ở hạng nhất, và khi đó nói ra như thế là trung thực.

(e) Bài báo cho ta ánh sáng không cho độ không đảm bảo nào trong bảng của nó. Vì vậy bạn không nói được HO có thể sai bao nhiêu vì ánh sáng. Một ô trống trong bảng không phải là số 0. Trước khi tiêu tiền, bạn nên tìm xem ai đã đo ánh sáng này, và hỏi nó được biết rõ đến đâu.
:::

::: hint exr:mny-seven-digits
Một số được làm tròn đến nấc gần nhất. Nếu thay đổi nhỏ hơn nửa khoảng cách giữa hai nấc thì số ấy quay về chỗ cũ.
:::

::: answer exr:mny-seven-digits
(a) $1{,}6 \times 10^{-6}$, khoảng 27 nấc. (b) $1{,}6 \times 10^{-8}$, và A mãi mãi là 1. (c) Khoảng $3 \times 10^{16}$ bước, 900 năm. (d) Khoảng $10^5$ bước.
:::

::: solution exr:mny-seven-digits
(a) Bước dài $40/10^6 = 4 \times 10^{-5}$ s, và A thay đổi $0{,}04 \times 4 \times 10^{-5} = 1{,}6 \times 10^{-6}$. Đó là 27 nấc. Mỗi bước được làm tròn đến một nấc trọn vẹn, nên có thể sai khoảng một phần năm mươi của nó.

(b) Thay đổi là $1{,}6 \times 10^{-8}$. Nửa khoảng cách là $3 \times 10^{-8}$, nên con chip làm tròn trở lại thành 1. Ở bước sau nó lại làm thế, và ở cả một trăm triệu bước đều thế. Lúc cuối A là 1, còn giá trị đúng là 0,202.

(c) Thay đổi phải nhỏ hơn $5{,}5 \times 10^{-17}$. Vậy $h < 1{,}4 \times 10^{-15}$ s, và có $3 \times 10^{16}$ bước. Mỗi giây một triệu bước thì chúng mất $3 \times 10^{10}$ s, khoảng 900 năm.

(d) Cứ cho là sai số làm tròn tăng như $5{,}6 \times 10^{-11}\,n$. Nó bằng $0{,}26/n$ khi $n^2 = 0{,}26/(5{,}6 \times 10^{-11})$, tức là khi $n \approx 70\,000$. Trong @fig:mny-smaller, điểm thấp nhất trong các điểm có 7 chữ số nằm ở 100 000.
:::

::: hint exr:mny-file-for-a-friend
Hãy nghĩ đến một người mở tệp này sau mười năm nữa, khi cả hai bạn đều đã quên nó.
:::

::: answer exr:mny-file-for-a-friend
(a) Dòng thứ ba làm mất một $\ce{O2}$. (b) Đơn vị, nhiệt độ, áp suất, và nguồn của từng con số. (c) Khi có thêm chất thứ ba, đơn vị có thêm một thể tích; hãy hỏi con số của bạn ấy dùng cho áp suất nào.
:::

::: solution exr:mny-file-for-a-friend
(a) Dòng thứ ba có một N và bốn O ở bên trái, một N và hai O ở bên phải. Nó phải là `NO + O3 -> NO2 + O2`.

(b) Các lượng, và do đó các hằng số, tính theo đơn vị nào? Chúng dùng cho nhiệt độ nào? Cho áp suất nào, hay cho bao nhiêu không khí? Mỗi con số lấy từ đâu, ở trang nào? Thêm câu thứ năm thì càng tốt: ai đã làm tệp này, và khi nào?

(c) Với hai chất, đơn vị là cm³ trên hạt và giây. Với ba chất, đó là cm⁶ trên hạt bình phương và giây. Bạn của bạn đã nhân hằng số cho ba chất với số hạt tất cả trong một xentimét khối: $6 \times 10^{-34} \times 2{,}4 \times 10^{19} = 1{,}5 \times 10^{-14}$. Làm thế thì được, nhưng con số của bạn ấy chỉ đúng ở một áp suất. Trên núi nó sai.

(d) Một cách viết:

```text
# Ozone in sunlight. Made by (name), (date). For learning only.
# Particles in a cubic centimetre, and seconds. 298 K and 1 bar.
# light at noon; source: (paper, page)
O3 -> O2 + O ; 3e-4
# contains the air at 1 bar; source: (paper, page)
O + O2 -> O3 ; 1.5e-14
# source: (paper, page)
NO + O3 -> NO2 + O2 ; 1.8e-14
```

(e) Ví dụ: đếm nguyên tử của từng dòng. Rồi cho một bộ các lượng cùng những độ dốc mà bạn đã tính bằng tay từ chúng, để một chương trình khác phải in ra đúng những số ấy. Bài thứ ba: nói tổng số nguyên tử nitrogen lúc đầu và lúc cuối là bao nhiêu.
:::
