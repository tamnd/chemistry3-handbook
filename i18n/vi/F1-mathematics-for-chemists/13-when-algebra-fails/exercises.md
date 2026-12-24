---
title: Bài tập
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/exercises.md
source_hash: 2b6226c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Bạn cần bút chì, thước kẻ và một máy tính bỏ túi có $10^x$ và $\mathrm{e}^x$. Những bài cuối cho phép dùng máy tính, nhưng không bài nào bắt buộc. Trước mỗi bảng, hãy nói điều gì trong bảng phải giữ nguyên.

## Những bước đầu

::: exercise exr:num-three-halvings {level=1 kind=computation}
Một acid yếu có $K_\mathrm{a} = 2{,}0\times10^{-4}$, và dung dịch chứa 0,050 mol/L acid ấy. pH nằm giữa 2 và 3. Hãy chia đôi ba lần. Với mỗi lần đoán, viết ra bên dương và bên âm của @eq:num-acetic. Có thể bỏ hydroxide; vì sao? Sau lần đoán thứ ba, pH nằm trong khoảng nào?
:::

::: exercise exr:num-how-many {level=1 kind=estimation}
Bạn chỉ biết một nồng độ nằm giữa $10^{-6}$ và $10^{-1}$ mol/L, và bạn muốn biết nó đến một phần trăm. Cần bao nhiêu lần đoán nếu bạn chia đôi pH? Cần bao nhiêu nếu bạn chia đôi chính nồng độ, và nghiệm ở gần $10^{-6}$? Còn nếu nghiệm ở gần $10^{-3}$?
:::

::: exercise exr:num-which-roots {level=1 kind=data}
@fig:num-prob-roots cho thấy ba đường cong. Bạn tìm một giá trị $x$ dương mà ở đó đường cong bằng không.

1. Mỗi đường cong có bao nhiêu chỗ như vậy?
2. Với những đường cong nào thì cách chia đôi bắt đầu được từ khoảng 0 đến 5?
3. Ở B, nó tìm ra nghiệm nào?
4. Chuyện gì xảy ra ở C, và ở đó bạn sẽ làm gì?
:::

::: figure fig:num-prob-roots {fig=f1-13-prob-roots width=1}
Cho @exr:num-which-roots. Ba đường cong và đường có độ cao bằng không. Đường nét đứt nằm ở $x = 0$.
:::

::: exercise exr:num-three-steps {level=1 kind=computation}
Một chất phân huỷ ngay trong lọ. Mỗi ngày, tốc độ bằng 0,18 của lượng đang có. Hãy đi theo phần còn lại trong ba ngày, với những bước tiến dài một ngày. Làm lại với những bước nửa ngày. Từ hai đáp số, hãy làm ra một đáp số tốt hơn, rồi so cả ba với $\mathrm{e}^{-0{,}54}$.
:::

::: exercise exr:num-next-step {level=1 kind=data views=true}
@fig:num-prob-next-step có bước tiến đầu tiên của một sự phân huỷ, từ 8 xuống 4 mmol/L trong 2 phút. Hãy chép hình lên giấy kẻ ô và vẽ hai bước tiếp theo. Hằng số tốc độ là bao nhiêu? Rồi từ điểm bắt đầu, vẽ một bước duy nhất dài 5 phút bằng nét đứt. Nó đáp xuống đâu?

Bây giờ hãy rời đồ thị. Trong cốc là những phân tử phân huỷ từng cái một. Đầu cuối của đường nét đứt nói gì về chúng?
:::

::: figure fig:num-prob-next-step {fig=f1-13-prob-next-step width=0.67}
Cho @exr:num-next-step. Nồng độ theo thời gian, với một bước đã vẽ sẵn.
:::

::: exercise exr:num-wrong-line {level=1 kind=data}
A biến thành B với 0,20 mỗi phút, và B biến thành C với 0,10 mỗi phút. Có người đã đi theo chúng bằng tay, từng bước một phút (@fig:num-prob-table). Một hàng bị sai. Hãy tìm ra nó mà không tính lại tất cả các hàng. Người ấy đã quên điều gì, và hàng ấy đúng ra phải là gì? Hàng tiếp theo có đúng không?
:::

::: figure fig:num-prob-table {fig=f1-13-prob-table width=0.75}
Cho @exr:num-wrong-line. Phần của A, B và C, viết đến ba chữ số sau dấu phẩy.
:::

::: exercise exr:num-sum-not-enough {level=1 kind=context}
Có người chỉ thử chương trình của mình cho một chuỗi phản ứng theo một cách: "Tổng của mọi phần luôn là 1, vậy là đúng." Hãy nêu ba lỗi khác nhau mà phép thử này không thấy được. Với mỗi lỗi, hãy nêu một phép thử thấy được nó.
:::

## Hai ý cùng lúc

::: exercise exr:num-methanoic {level=2 kind=computation}
Methanoic acid có $K_\mathrm{a} = 1{,}8\times10^{-4}$. Một dung dịch chứa 0,010 mol/L. Hãy viết phương trình bậc hai cho $x$, tức oxonium tính bằng mmol/L, không kể hydroxide. Lấy công thức gần đúng ở @sec:pro-short làm điểm xuất phát, rồi nhảy hai bước theo tiếp tuyến. pH là bao nhiêu, và công thức gần đúng đã sai bao nhiêu? Vì sao ở đây nó tệ hơn so với ethanoic acid 0,10 mol/L?
:::

::: exercise exr:num-gas-twenty {level=2 kind=computation}
Một mol carbon dioxide ở 300 K và 20 bar. Hãy dùng các con số của @ex:num-vdw và tìm thể tích của nó bằng hai tiếp tuyến, xuất phát từ thể tích theo định luật đơn giản. Ở đây định luật đơn giản sai bao nhiêu phần trăm, và ở 50 bar nó đã sai bao nhiêu? Vì sao lần này điểm xuất phát ít quan trọng hơn?
:::

::: exercise exr:num-longest-step {level=2 kind=derivation}
Một cốc nước nóng nguội dần về nhiệt độ của phòng, $T_\mathrm{r}$, và $\mathrm{d}T/\mathrm{d}t = -k\,(T - T_\mathrm{r})$. Hãy chỉ ra rằng trong mỗi bước tiến, *khoảng cách* $T - T_\mathrm{r}$ được nhân với $1 - k\,\Delta t$. Bước dài nhất mà không nổ tung là bao nhiêu? Bây giờ làm như thế với một bước Heun, dùng thừa số trong @eq:num-heun. Bước dài nhất của nó có dài hơn không? Giá trị nhỏ nhất mà thừa số này có thể nhận là bao nhiêu?
:::

::: exercise exr:num-order-runs {level=2 kind=data views=true}
@fig:num-prob-steps cho thấy một sự phân huỷ với $k = 0{,}10$ mỗi phút và bốn chặng đi theo nó. Bốn lần tính là: bước tiến 2, 5 và 15 phút, và bước lùi 5 phút. Chữ cái nào ứng với lần nào? Hãy cho biết thừa số của một bước trong mỗi lần.

Bốn chặng đi là hình vẽ của những con số trong một bảng. Ở chặng nào, chỉ liếc qua *bảng* là thấy ngay lỗi, dù không có đường cong của công thức? Và chặng nào bạn sẽ không bao giờ nghi ngờ?
:::

::: figure fig:num-prob-steps {fig=f1-13-prob-steps width=1}
Cho @exr:num-order-runs. Đường đậm là công thức. P, Q, R và S là những chặng đi từng bước.
:::

::: exercise exr:num-two-sours {level=2 kind=estimation}
Để trộn salad, người ta trộn nước chanh và giấm với thể tích bằng nhau. Hỗn hợp chứa 0,125 mol/L citric acid và 0,415 mol/L ethanoic acid. Đứng một mình, và loãng như thế, phần nước chanh sẽ có pH 1,95 còn phần giấm có pH 2,57.

Hãy đoán trước: hỗn hợp có chua hơn phần nước chanh không, hơn nhiều hay hơn một chút? Rồi viết cân bằng điện tích cho cả hai acid cùng lúc. Thử pH 1,95; ở đó điện tích trung bình của citric acid là $z = 0{,}0897$. Acid nào trong hai acid cho ra oxonium?
:::

::: exercise exr:num-own-exponent {level=2 kind=computation}
Hãy tìm con số bằng chính luỹ thừa của mình: $x = \mathrm{e}^{-x}$. Không công thức nào với các phím thường của máy tính bỏ túi cho ra nó.

1. Hãy chỉ ra rằng có một con số như thế, chứ không phải hai (@fig:num-prob-own-exponent).
2. Tìm nó bằng tiếp tuyến, từ $x = 0{,}5$. Độ dốc của $\mathrm{e}^{-x}$ là $-\mathrm{e}^{-x}$.
3. Tìm nó bằng cách đặt đáp số trở lại, như ở @sec:apx-back-in. Cần bao nhiêu vòng để được ba chữ số sau dấu phẩy? Hãy so sánh.
:::

::: figure fig:num-prob-own-exponent {fig=f1-13-prob-fixed-point width=0.68}
Cho @exr:num-own-exponent. Hai vế của phương trình, và đường đi của một con số được đặt trở lại hết lần này đến lần khác, từ 0,2.
:::

::: exercise exr:num-tank {level=2 kind=context views=true}
Một phản ứng toả nhiệt trong một thùng kín, và nhiệt không ra ngoài được. Lúc đầu thùng ở 20 °C, và khi mọi thứ đã phản ứng hết thì nó sẽ ở 60 °C. Ở giữa, nhiệt độ là $T = 20 + 40\,(1 - c)$, với $c$ là phần còn lại. Tốc độ là $k\,c$. Ở 20 °C, hằng số $k$ là 0,05 mỗi phút, và cứ thêm 10 độ thì nó tăng gấp đôi.

Hãy đi theo cái thùng trong 10 phút, với những bước tiến dài 2 phút. Viết năm cột: thời gian, $c$, $T$, $k$ và phần mất đi trong bước. Trong một thùng được giữ ở 20 °C, sau 10 phút sẽ còn 0,607. Ở đây còn bao nhiêu? Những lần tính với bước 1; 0,5 và 0,25 phút cho 0,219; 0,202 và 0,194. Đáp số tốt nhất của bạn là gì?

Rồi hãy kể lại câu chuyện mà không dùng con số nào. Một người chỉ nhìn nhiệt kế thì thấy gì?
:::

## Những bài dài hơn

::: exercise exr:num-base-one-root {level=3 kind=derivation}
Một dung dịch chứa 0,10 mol/L ammonia và 0,10 mol/L ammonium chloride. Ion ammonium là một acid có $\mathrm{p}K_\mathrm{a} = 9{,}25$ [@iupac2026].

1. Viết cân bằng điện tích. Toàn bộ nitơ cộng lại là 0,20 mol/L, và chloride là 0,10 mol/L.
2. Chứng minh rằng nó có đúng một nghiệm dương, theo cách của @thm:num-one-root. Bây giờ vế nào tăng theo $h$? Hãy chỉ ra hai hàng rào.
3. Tìm nghiệm bằng cách chia đôi, hoặc đọc nó từ @fig:num-prob-base rồi thử lại. Ở P2, bạn đã nói "hai lượng bằng nhau, nên pH chính là $\mathrm{p}K_\mathrm{a}$" (@sec:ratio-sets-ph). Ở đây câu ấy tốt đến đâu?
:::

::: figure fig:num-prob-base {fig=f1-13-prob-base width=0.8}
Cho @exr:num-base-one-root. Điện tích dương và điện tích âm trong dung dịch, ứng với mỗi pH mà nó có thể có.
:::

::: exercise exr:num-how-many-steps {level=3 kind=estimation}
A biến thành R với 0,001 mỗi giây, và R biến thành P với 1000 mỗi giây. Bạn muốn đi theo A cho đến khi còn 5 phần trăm, và với bạn, A sai một phần trăm là đủ tốt.

Bạn phải đi theo nó trong bao lâu? Việc ấy cần ít nhất bao nhiêu bước tiến, và vì sao một phần trăm kia không giúp gì cho bạn? Cần bao nhiêu bước lùi, nếu chỉ kể sai số của A? Hãy ước lượng sai số bằng điều bạn biết về nửa bước. Rồi so sánh *công việc*, chứ không chỉ số bước.
:::

::: exercise exr:num-heun-fourth {level=3 kind=derivation}
Với một sự phân huỷ, hãy chỉ ra vì sao sai số của phương pháp Heun giảm còn một phần tư khi bước ngắn đi một nửa. Viết $x = k\,\Delta t$, và dùng thêm một số hạng của chuỗi ở @sec:apx-taylor so với thừa số của Heun.

1. Một bước lệch bao nhiêu, khi $x$ nhỏ?
2. Từ đầu đến thời điểm $t$ có $N$ bước, nên $x = kt/N$. Hãy cộng các phần lệch lại. Trên đường đi đến cuối, mỗi phần lệch thay đổi ra sao?
3. Thử công thức của bạn với pentoxide: $kt = 0{,}9$ và 5, 10 rồi 20 bước. Sai số thật là 0,002 27; 0,000 53 và 0,000 128.
4. Ở phần bên phải của @fig:num-prob-heun, tốc độ thứ hai được đọc tại điểm cuối *thật* của bước, mà điểm ấy thì không ai biết trước. Như vậy lấy đi quá nhiều hay quá ít? Phương pháp Heun đọc nó ở chỗ bước đi thử đáp xuống. Hãy chỉ ra rằng như thế lấy đi quá ít, và bạn lại gặp đáp số của câu 1.
:::

::: figure fig:num-prob-heun {fig=f1-13-prob-heun width=1}
Cho @exr:num-heun-fourth. Tốc độ trong một bước. Diện tích dưới đường cong là phần mất đi thật sự, còn diện tích tô màu là phần bị lấy đi quá mức. Ở bên phải, tốc độ thứ hai là tốc độ tại điểm cuối thật.
:::

::: exercise exr:num-keeps-the-sum {level=3 kind=data}
A biến thành B với 0,10 mỗi phút, và B biến thành C với 0,05 mỗi phút. Một chương trình đi theo chúng bằng những bước 2 phút. Sau mỗi bước, tổng ba con số của nó là 1, nửa bước chỉ làm các con số thay đổi chút ít, và không bao giờ có gì âm. Vậy mà quy tắc của nó sai. @fig:num-prob-keeps-the-sum đặt các con số cạnh công thức.

| thời gian, min | A | B | C |
| --- | --- | --- | --- |
| 0 | 1,000 | 0,000 | 0,000 |
| 2 | 0,800 | 0,100 | 0,100 |
| 4 | 0,640 | 0,180 | 0,180 |
| 6 | 0,512 | 0,244 | 0,244 |

1. Hãy lấy tay che công thức. Tìm trong bảng hai điều không thể đúng với chuỗi này.
2. Quy tắc sai nào làm ra những con số ấy? Tính ba bước đầu bằng quy tắc đúng.
3. Trong bốn phép thử ở @sec:num-four-tests, phép nào tìm ra lỗi, và phép nào không? Hãy nêu một trường hợp đã biết tìm ra được nó.
:::

::: figure fig:num-prob-keeps-the-sum {fig=f1-13-prob-keeps-the-sum width=1}
Cho @exr:num-keeps-the-sum. Các điểm: chương trình. Các đường cong: công thức.
:::
