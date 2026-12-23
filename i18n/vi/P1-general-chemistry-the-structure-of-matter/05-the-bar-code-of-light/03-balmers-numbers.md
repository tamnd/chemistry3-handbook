---
title: Những con số của Balmer
source: content/P1-general-chemistry-the-structure-of-matter/05-the-bar-code-of-light/03-balmers-numbers.md
source_hash: 9a9fd8f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một câu đố đã bỏ ngỏ suốt nhiều năm. Hydrogen là nguyên tử nhẹ nhất, chỉ có một electron. Bốn vạch của nó đã được đo đến năm chữ số, và @fig:lin-four-lines ghi các con số ấy. Trong chúng có quy tắc nào không, hay đó chỉ là bốn sự ngẫu nhiên?

::: figure fig:lin-four-lines {fig=p1-05-four-lines width=1}
Bốn con số và khoảng cách giữa chúng, tính bằng nanômét. Nếu có vạch thứ năm, bạn sẽ tìm nó ở đâu?
:::

Các khoảng cách nhỏ dần: 170, rồi 52, rồi 24. Trông như có quy tắc, nhưng từ đó chưa nói được con số tiếp theo. Hãy dành vài phút với máy tính cầm tay trước khi đọc tiếp. Thử lấy các số chia cho nhau.

## Trò chơi với phân số {#sec:lin-a-game-with-fractions}

Phép chia đầu tiên cho một bất ngờ: 656,28/486,13 = 1,3500. Phép chia thứ ba cho một bất ngờ nữa: 656,28/410,17 = 1,6000. Sự ngẫu nhiên không kết thúc bằng những số không. Các bước sóng liên hệ với nhau qua những phân số của các số nguyên nhỏ, giống như các nốt nhạc trên một sợi dây đàn.

Năm 1885 Johann Balmer đi tìm một độ dài mà từ đó cả bốn số đều có được nhờ những phân số như thế, và ông tìm ra. Với những con số mà Anders Ångström đã đo, độ dài ấy là 364,56 nm [@balmer1885]. @fig:lin-balmer-puzzle ghi các phân số của ông.

::: figure fig:lin-balmer-puzzle {fig=p1-05-balmer-puzzle width=1}
Những con số trên bàn của Balmer. 364,56 nm nhân với phân số cho mỗi bước sóng đo được, sai không quá 0,01 nm. Các ô trống dành cho bạn: hãy viết phân số thứ hai và thứ tư bằng những số lớn hơn, sao cho dãy trở nên đều đặn.
:::

Hãy nhìn 9/5 và 25/21. Ở trên là các số chính phương, $3^2$ và $5^2$. Ở dưới là số nhỏ hơn nó 4 đơn vị. Vậy phân số thứ hai phải có $4^2 = 16$ ở trên và 12 ở dưới, và đúng thế: 16/12 là 4/3. Phân số cuối phải là 36/32, và đó là 9/8. Vậy dãy số là
$$ \frac{9}{5}, \quad \frac{16}{12}, \quad \frac{25}{21}, \quad \frac{36}{32}, \qquad\text{hay}\qquad \frac{n^2}{n^2 - 4} \ \text{ với } n = 3, 4, 5, 6. $$

::: example ex:lin-balmer (Quy tắc với những con số ngày nay)
Độ dài hợp nhất cho bốn con số trong @fig:lin-four-lines là 364,60 nm. Ta thử quy tắc.

| $n$ | phân số | theo quy tắc, nm | đo được, nm |
|---|---|---|---|
| 3 | 9/5 | 656,28 | 656,28 |
| 4 | 16/12 | 486,13 | 486,13 |
| 5 | 25/21 | 434,05 | 434,05 |
| 6 | 36/32 | 410,18 | 410,17 |

Một độ dài, cộng với một số nguyên cho mỗi vạch, cho ra hai mươi chữ số. Đó không phải là ngẫu nhiên.
:::

Quy tắc được làm ra từ bốn vạch, nên bốn vạch không kiểm tra được nó. Phải có vạch thứ năm.

::: experiment xp:lin-fifth-line (Vạch mà ông chưa biết)
Với $n = 7$, phân số là 49/45, và Balmer tính ra 396,97 nm. Ông không biết có vạch nào như thế. Ông nói con số của mình với một giáo sư tên là Hagenbach, và vị này báo cho ông một tin. Hermann Vogel và William Huggins đã đo thêm nhiều vạch của hydrogen, trong vùng tím và vùng tử ngoại; các vạch của Huggins tìm được trong ánh sáng của những ngôi sao trắng. Một vạch của Vogel nằm ở 396,9 nm. Những vạch khác khớp với các số 8, 9, 10 và 11 [@balmer1885].
:::

Bước sóng đo được ngày nay cho $n = 7$ là 397,01 nm [@sansonetti2005].

## Lật ngược công thức {#sec:lin-turn-the-formula-over}

Công thức dùng được, nhưng nó giấu ý nghĩa của mình. Hãy lật ngược nó lại. Gọi $\lambda_\infty$ là độ dài mà Balmer đã tìm ra; lát nữa bạn sẽ thấy vì sao nó mang tên ấy. Khi đó
$$ \frac{1}{\lambda} = \frac{1}{\lambda_\infty}\cdot\frac{n^2-4}{n^2} = \frac{4}{\lambda_\infty}\left(\frac{1}{4} - \frac{1}{n^2}\right). $$ {#eq:lin-turned}

Phân số đã thành một hiệu, có một số hạng cho số 4, tức là $2^2$, và một số hạng cho $n^2$. @fig:lin-balmer-straight kiểm tra điều này bằng đồ thị. Nếu bạn vẽ $1/\lambda$ theo $1/n^2$, các điểm phải nằm trên một đường thẳng.

::: figure fig:lin-balmer-straight {fig=p1-05-balmer-straight width=0.85}
Bảy vạch đo được của hydrogen, từ $n = 3$ đến 9, với bước sóng trong chân không, tính bằng micrômét. Đường thẳng qua chúng giảm 10,97 khi trục ngang tăng 1. Nó bắt đầu ở 2,742, và bốn lần số này lại là 10,97.
:::

Bạn đọc được cùng một con số từ độ dốc và từ điểm đầu của đường thẳng. Con số này, $4/\lambda_\infty$, là [hằng số Rydberg]{.idx} của hydrogen, $R_\mathrm{H} = \qty{1.09678e7}{1/m}$. Nó mang tên Johannes Rydberg. Hãy dùng nó với bước sóng trong chân không. Bảng ở trên ghi bước sóng trong không khí, và chúng ngắn hơn ba phần vạn.

Điều gì xảy ra khi $n$ lớn? Số hạng $1/n^2$ tiến về không, và các vạch tiến lại ngày càng gần $1/\lambda = R_\mathrm{H}/4$. Trong không khí đó là 364,6 nm, chính độ dài mà Balmer đã bắt đầu. Nó là vạch ứng với một số lớn vô cùng, nên ta đã viết $\lambda_\infty$. @fig:lin-crowd-at-the-limit cho thấy cảnh chen chúc ấy. Có 44 vạch nằm giữa 365 và 370 nm. Giữa 365 nm và chỗ tận cùng còn vô số vạch, không vạch nào là vạch cuối; bên kia chỗ tận cùng thì không có vạch nào.

::: figure fig:lin-crowd-at-the-limit {fig=p1-05-crowd-at-the-limit width=1}
Các vạch cho đến $n = 30$, tính bằng công thức. Ở dưới, đầu tử ngoại được kéo giãn chín lần. Những vạch màu tím nhạt là tử ngoại, hoặc gần tử ngoại đến mức mắt hầu như không thấy.
:::

## Vì sao là số hai? {#sec:lin-why-two}

Trong quy tắc có một số 2 không bao giờ thay đổi. Balmer hỏi ngay: có số nào khác đứng vào chỗ ấy được không? Hãy đặt $n_1$ thay cho số 2 và $n_2$ thay cho $n$:

::: law law:lin-rydberg (Các vạch của hydrogen) {evidence=xp:lin-fifth-line lean="none: định luật rút ra từ thực nghiệm"}
Các vạch của nguyên tử hydrogen trong vùng tử ngoại, vùng nhìn thấy và vùng hồng ngoại có bước sóng trong chân không
$$ \frac{1}{\lambda} = R_\mathrm{H}\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right), $$ {#eq:lin-rydberg}
trong đó $n_1$ và $n_2$ là các số nguyên dương và $n_2$ lớn hơn $n_1$.
:::

Với $n_1 = 1$, công thức đoán trước những vạch mà năm 1885 chưa ai từng thấy.

::: example ex:lin-lyman (Một vạch không con mắt nào thấy)
Lấy những số nhỏ nhất, $n_1 = 1$ và $n_2 = 2$. Khi đó
$$ \frac{1}{\lambda} = \qty{1.09678e7}{1/m} \times \left(1 - \frac{1}{4}\right) = \qty{8.2258e6}{1/m}, $$
và bước sóng là 121,57 nm. Một gói có 1239,84/121,57 = 10,20 eV, gấp hơn năm lần gói của vạch đỏ. Không con mắt nào thấy ánh sáng này, và không khí không cho nó đi qua, nên cả đèn lẫn cách tử phải đặt trong chân không. Giá trị đo được là 121,567 nm [@sansonetti2005].
:::

Mọi vạch có $n_1 = 1$ đều nằm trong vùng tử ngoại. Theodore Lyman đã tìm ra chúng, và chúng được gọi là [dãy Lyman]{.idx}. Những vạch có $n_1 = 3$ nằm trong vùng hồng ngoại. Friedrich Paschen tìm ra chúng năm 1908 [@millikan1917, pp. 206 and 207]. @fig:lin-three-series đặt cả ba nhóm trên một thang.

::: figure fig:lin-three-series {fig=p1-05-three-series width=1}
Ba dãy của hydrogen, tính cho chân không. Số bên cạnh mỗi tên là $n_1$. Mỗi dãy chen chúc về một giới hạn riêng, ở 91,2, 364,7 và 820,6 nm. Những vạch bạn thấy cùng thuộc một dãy chỉ là tình cờ: mắt chúng ta làm việc đúng ở vùng ấy.
:::

Quy tắc này dùng được đến đâu? Nó đúng cho *nguyên tử* hydrogen, từ tử ngoại qua vùng nhìn thấy đến hồng ngoại. (Hydrogen có một vạch vô tuyến nổi tiếng, ở 21 cm, sinh ra từ nguyên nhân khác, và công thức không cho ra nó.) Nó không đúng cho phân tử hydrogen, vốn có hàng nghìn vạch khác. Nó không đúng cho helium, natri hay bất cứ nguyên tử trung hoà nào khác. Có điều gì đó ở một electron và một hạt nhân làm mọi chuyện đơn giản.

Một công thức chưa phải là một lời giải thích. Nhưng hãy nhìn dáng của nó. Mỗi vạch là hiệu của hai số hạng, và mỗi số hạng chứa một số nguyên. Mà từ @sec:light-comes-in-packets bạn đã biết $1/\lambda$ là gì. Nó là một năng lượng, chỉ khác một thừa số $hc$. Cái gì có một năng lượng chứa số nguyên, và khi cho đi thì cho đi một hiệu?

::: check chk:balmers-numbers
1. Tính vạch có $n = 8$ từ 364,60 nm. Bạn có thấy được nó không?
2. Hai số $n_1$ và $n_2$ nào cho bước sóng dài nhất của dãy Paschen? Hãy tính bước sóng ấy.
3. Vạch $n_1 = 1$, $n_2 = 4$ có bước sóng 97,25 nm. Hydrogen có vạch nào nằm giữa 97,25 và 102,57 nm không? Hãy dùng công thức, đừng dùng hình.
4. Công thức của Balmer khớp với bốn vạch, sai không quá 0,01 nm. Vì sao vạch thứ năm lại là một phép thử tốt hơn cả bốn vạch ấy cộng lại?
:::
