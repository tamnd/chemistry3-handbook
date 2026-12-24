---
title: Ba phương trình nữa
source: content/F1-mathematics-for-chemists/07-rate-equations/03-other-single-equations.md
source_hash: 446f1ef7
translator: agent:vi-2026-12
reviewed_by: ""
---

Lời đoán 2 trong @ex:req-put-back là $N = N_0/(1 + kt)$, và nó đã bị loại. Nó bắt đầu ở đúng độ cao, nó đi xuống, và nó thoải dần theo thời gian. Đó là một đường cong tử tế đặt sai chỗ. Nó theo quy tắc nào?

Hãy lấy độ dốc của nó và xem. Theo quy tắc dây chuyền, độ dốc là $-k\,N_0/(1 + kt)^2$. Bình phương của chính đường cong là $N_0^2/(1 + kt)^2$. Vậy độ dốc bằng
$$ -\frac{k}{N_0}\,N^2. $$
Trong đó có một bình phương. Khi độ cao còn một nửa, đường cong này đi xuống với *một phần tư* tốc độ. Có phản ứng nào làm thế không?

## Hai phân tử phải gặp nhau {#sec:req-second}

Một hạt nhân rơi khi đến lượt nó. Nhưng trong nhiều phản ứng, hai phân tử phải gặp nhau. Bây giờ hãy lấy đi một nửa số phân tử. Số phân tử đi tìm bạn còn một nửa, và mỗi phân tử gặp được bạn chỉ thường bằng một nửa. Một nửa của một nửa là một phần tư. Đó là bình phương, và đó là phương trình tốc độ phản ứng ở @sec:fas-second-order. Với một chất A mất đi theo cách này
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k_\mathrm{II}\,c^2. $$ {#eq:req-second-rate}

Ta viết hằng số là $k_\mathrm{II}$, vì ở các mục sau, $k_1$ và $k_2$ sẽ là hằng số của bước thứ nhất và bước thứ hai. Tập P2 gọi nó là $k_2$.

Hãy đọc trước đã. Đường cong đi xuống, vì bình phương không bao giờ âm. Nó dừng ở $c = 0$. Và đơn vị của $k_\mathrm{II}$ không còn là 1/s. Vế trái là mol/(L s), và vế phải có bình phương của nồng độ, nên $k_\mathrm{II}$ có đơn vị L/(mol s).

::: derivation der:req-second (Bậc hai, cũng trong năm bước ấy)
1. Quy tắc là @eq:req-second-rate, và $c = c_0$ tại $t = 0$.
2. Tách ra:
$$ -\frac{\mathrm{d}c}{c^2} = k_\mathrm{II}\,\mathrm{d}t. $$
3. Cộng cả hai vế, từ lúc bắt đầu đến thời điểm $t$.
4. Độ dốc của $1/x$ là $-1/x^2$. Vậy vế trái là độ biến thiên của $1/c$:
$$ \frac{1}{c} - \frac{1}{c_0} = k_\mathrm{II}\,t. $$ {#eq:req-second}
5. Giải ra $c$. Nhân phương trình với $c_0$, ta được $c_0/c = 1 + k_\mathrm{II}\,c_0\,t$, rồi lấy nghịch đảo:
$$ c = \frac{c_0}{1 + k_\mathrm{II}\,c_0\,t}. $$ {#eq:req-second-curve}
:::

Lời đoán 2 lại hiện ra, với $k_\mathrm{II}\,c_0$ đứng ở chỗ của $k$.

::: example ex:req-second (Lúc đầu nhanh, về sau chậm và kiên nhẫn)
Một dung dịch bắt đầu với $c_0 = \qty{0.10}{mol/L}$, và $k_\mathrm{II} = \qty{0.50}{L/(mol s)}$. Đây là những con số đặt ra cho bài tính. *Khi nào mất đi một nửa, và khi nào mất đi 90 phần trăm?*

Còn một nửa là khi $1/c$ đi từ 10 đến 20 L/mol. Mỗi giây nó tăng 0,50 L/mol, nên việc này mất 20 s. Còn một phần mười là khi $1/c$ bằng 100 L/mol. Đó là một đoạn 90, và mất 180 s.

Hãy so với một phản ứng bậc một cũng có chu kì bán huỷ 20 s. Theo @eq:req-time, nó mất 90 phần trăm sau $20 \times \ln 10/\ln 2 = 66$ s. Hai phản ứng bắt đầu sát bên nhau, và đến cuối thì một trong hai cần thời gian dài gần gấp ba.
:::

::: figure fig:req-first-and-second {fig=f1-07-first-and-second width=1}
Hai phản ứng có cùng điểm xuất phát và cùng chu kì bán huỷ đầu tiên là 20 s. Bên trái là các đường cong. Bên phải là thời gian của mỗi lần giảm một nửa. Với bậc một, chúng đều bằng nhau. Với bậc hai, lần sau dài gấp đôi lần trước.
:::

Vì sao lâu đến thế? Mỗi nửa còn lại phải tìm bạn trong một dung dịch ngày càng vắng. Nửa tiếp theo bắt đầu với một nửa nồng độ, nên theo @eq:req-second nó cần gấp đôi thời gian: 20, 40, 80, 160 giây. Nếu bạn dừng đồng hồ sau chu kì bán huỷ đầu tiên thì không thể phân biệt hai phản ứng.

Đường thẳng giúp được bạn. Với bậc một, $\ln c$ theo thời gian là đường thẳng. Với bậc hai thì là $1/c$, đúng như @eq:req-second nói. @fig:req-second-line vẽ cả hai phản ứng trên cả hai loại trục.

::: figure fig:req-second-line {fig=f1-07-second-line width=1}
Vẫn hai phản ứng ấy trên hai loại trục khác. Logarit làm cho bậc một thành đường thẳng, và nghịch đảo của nồng độ làm cho bậc hai thành đường thẳng. Các độ dốc là $-k$ và $k_\mathrm{II}$.
:::

::: pitfall pit:req-two (Hằng số của ai?)
Lấy phản ứng 2 A → P, và cho $k_\mathrm{s}$ đếm các *biến cố*: mỗi lít mỗi giây có $r = k_\mathrm{s}\,c^2$ biến cố. Mỗi biến cố dùng hết hai phân tử A. Vậy độ dốc của A là $-2k_\mathrm{s}\,c^2$, và trong @eq:req-second bạn phải đặt $k_\mathrm{II} = 2k_\mathrm{s}$. Thừa số hai trong hằng số tốc độ là một cái bẫy hay gặp, vì có bảng đếm biến cố và có bảng đếm phân tử. Hãy tìm dòng mà nguồn viết phương trình tốc độ phản ứng của nó. Nếu không có dòng ấy thì bạn chưa biết hằng số.
:::

## Đo từ giá trị dừng {#sec:req-distance}

Hai phương trình tiếp theo trông khó hơn, nhưng không khó hơn. Tách trà đã cho bạn thấy mẹo rồi. @eq:req-cooling nói rằng nhiệt độ thay đổi tỉ lệ với khoảng cách của nó đến nhiệt độ phòng. Vậy đừng theo dõi nhiệt độ. Hãy theo dõi *khoảng cách*.

::: derivation der:req-distance (Có phần đến và có phần đi)
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Cho $y$ là một lượng được cấp đều đặn $a$, và trong mỗi đơn vị thời gian mất đi phần $b$ của chính nó:
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = a - b\,y. $$ {#eq:req-supply}
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
*Nó dừng ở đâu?* Vế phải bằng không khi $y_\infty = a/b$. Chỉ số dưới nói "sau một thời gian dài".

<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
*Nó còn cách chỗ ấy bao xa?* Hãy gọi khoảng cách là $d = y - y_\infty$. Vì $y_\infty$ là một hằng số, $d$ và $y$ có cùng độ dốc. Còn vế phải là
$$ a - b\,y = b\left(\frac{a}{b} - y\right) = -b\,d. $$
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Vậy khoảng cách theo quy tắc $\mathrm{d}d/\mathrm{d}t = -b\,d$. Đây là bậc một, và ta đã giải nó:
$$ y = y_\infty + (y_0 - y_\infty)\,\mathrm{e}^{-bt}. $$ {#eq:req-approach}
:::

::: lean der:req-distance
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:req-approach theo cả hai chiều. Đường cong theo đúng quy tắc, và không có đường cong nào khác với cùng điểm xuất phát làm được thế. Với $b$ dương, Lean cũng đã kiểm tra rằng $y$ đến gần $a/b$ bao nhiêu tuỳ ý, từ mọi điểm xuất phát. Nguồn cấp $a$ và phần $b$ được đưa vào như những con số không bao giờ đổi. Phản ứng có chiều nghịch và cái bể ở phần sau của mục này được kiểm tra như hai trường hợp của cùng chứng minh ấy.
:::

Hãy nói thành lời, và bạn sẽ không phải học thuộc: *khoảng cách đến giá trị dừng tắt dần như một phản ứng bậc một.* Nguồn cấp $a$ quyết định đường cong kết thúc ở đâu. Phần $b$ quyết định cả nơi kết thúc *lẫn* đến đó nhanh hay chậm. Khoảng cách còn một nửa sau $\ln 2/b$, dù đi từ trên xuống hay từ dưới lên.

Với tách trà, $b$ là $k$ của cái cốc, và $y_\infty$ là nhiệt độ phòng. Với một dòng điện đang nạp cho cái gì đó, với một căn phòng đang được sưởi, và với hai ví dụ tiếp theo, bạn chỉ việc tìm $a$ và $b$.

## Đi rồi về {#sec:req-return}

Có những phân tử mang hai hình dạng và lật qua lật lại giữa chúng. A biến thành B với hằng số $k_\mathrm{f}$ (chiều thuận), và B biến trở lại thành A với $k_\mathrm{r}$ (chiều nghịch), cả hai đều bậc một. Lúc đầu chỉ có A. Chuyện gì xảy ra?

Ở đây có hai thứ thay đổi, mà cách của ta chỉ dùng cho một. Nhưng không phân tử nào mất đi. Cái gì không phải A thì là B, nên lúc nào cũng có $[\mathrm{A}] = c_0 - [\mathrm{B}]$. Chỉ còn lại một ẩn.

::: derivation der:req-return (Từ A sang B rồi trở về)
B đến từ A và trở lại thành A:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_\mathrm{f}\,[\mathrm{A}] - k_\mathrm{r}\,[\mathrm{B}]. $$
Thay $[\mathrm{A}] = c_0 - [\mathrm{B}]$ vào rồi gom các số hạng có $[\mathrm{B}]$:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_\mathrm{f}\,c_0 - (k_\mathrm{f} + k_\mathrm{r})\,[\mathrm{B}]. $$ {#eq:req-return}
Đây là @eq:req-supply với $a = k_\mathrm{f}\,c_0$ và $b = k_\mathrm{f} + k_\mathrm{r}$. Vậy B dừng ở
$$ [\mathrm{B}]_\infty = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{r}}\,c_0, $$ {#eq:req-return-rest}
và khoảng cách đến đó tắt dần với hằng số $k_\mathrm{f} + k_\mathrm{r}$.
:::

::: example ex:req-return (Đi chậm, về nhanh hơn một chút)
Cho $k_\mathrm{f} = 0{,}020$ và $k_\mathrm{r} = 0{,}030$ mỗi phút. *Nó dừng ở đâu, và khi nào thì đi được nửa đường?*

Lúc dừng, phần của B là $0{,}020/0{,}050 = 0{,}40$. Vậy 40 phần trăm là B và 60 phần trăm là A. Nửa đường được đi xong sau
$$ \frac{\ln 2}{\qty{0.050}{}}\ \mathrm{min} = \qty{13.9}{min}. $$
Lúc ấy 20 phần trăm là B. Sau 30 phút là $40 \times (1 - \mathrm{e}^{-1{,}5}) = 31$ phần trăm.
:::

::: figure fig:req-there-and-back {fig=f1-07-there-and-back width=1}
Năm mươi phân tử, lúc đầu và lúc đã dừng. Mỗi mũi tên rộng đúng bằng số phân tử đi theo chiều ấy trong một phút. Lúc dừng, hai mũi tên rộng như nhau. Số phân tử A và B thì không.
:::

::: figure fig:req-return-curve {fig=f1-07-return-curve width=0.85}
Phần của B từ hai điểm xuất phát, với 0,020 và 0,030 mỗi phút. Một bình bắt đầu chỉ với A, bình kia chỉ với B. Cả hai dừng ở 40 phần trăm, và cả hai đi được nửa đường sau 13,9 phút.
:::

Có hai điều đáng nhìn lại lần nữa. Thứ nhất, lúc dừng không có gì ngừng cả. A vẫn biến thành B, $0{,}020 \times 60 = 1{,}2$ phần trăm mỗi phút, và B biến thành A, $0{,}030 \times 40 = 1{,}2$. Hai tốc độ bằng nhau, nên bạn không thấy thay đổi nào. Đó là cân bằng ở @sec:both-ways, và thương số của hai lượng là $k_\mathrm{f}/k_\mathrm{r}$, tức là hằng số $K$.

Thứ hai, tốc độ đi đến đó là do *tổng*. Giả sử bạn đo B lớn lên thế nào, khớp một hàm mũ vào, và được 0,050 mỗi phút. Đó không phải là hằng số của A → B. Nó lớn hơn, phần dư ra là của chiều nghịch. Có thể bạn đã nghĩ ngược lại, rằng chiều nghịch làm mọi thứ chậm đi. Đúng là nó làm cho có ít B hơn. Nhưng đường cong phải đi một quãng ngắn hơn, và đến nơi sớm hơn.

## Một cái bể có dòng chảy {#sec:req-tank}

Không phải bình nào cũng kín. Trong nhà máy, dung dịch chảy vào một cái bể có khuấy rồi chảy ra, và phản ứng trên đường đi. Một cái hồ có sông chảy qua cũng thế, và không khí trong căn phòng mở cửa sổ cũng thế. @fig:req-tank vẽ cái bể. Nó chứa thể tích $V$, và lưu lượng $\dot V$ ở hai ống như nhau, nên mực nước đứng yên. Cánh khuấy giữ cho nồng độ $c$ ở mọi chỗ đều như nhau, vì vậy thứ chảy ra có đúng nồng độ trong bể.

::: figure fig:req-tank {fig=f1-07-tank width=1}
Một cái bể có khuấy, cắt mở ra. Ba việc làm thay đổi lượng A trong bể: dòng chảy mang đến, dòng chảy lấy đi, và phản ứng dùng bớt.
:::

::: derivation der:req-tank (Vào, ra và bị dùng)
Hãy đếm *lượng* A, tính bằng mol. Mỗi phút dòng chảy mang đến $\dot V c_\mathrm{in}$. Nó lấy đi $\dot V c$. Phản ứng dùng hết $kc$ trong mỗi lít, tức là $kcV$ trong cả bể. Lượng chất trong bể là $Vc$, và $V$ không đổi:
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = \dot V\,c_\mathrm{in} - \dot V\,c - k\,c\,V. $$
Chia cho $V$. Thương số $\dot V/V$ là phần của bể được thay mới trong mỗi phút. Một giọt trong bể có đúng khả năng ấy để rời đi, nên theo @eq:are-mean-life, trung bình nó ở lại trong thời gian $\tau = V/\dot V$. Như vậy
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{c_\mathrm{in}}{\tau} - \left(\frac{1}{\tau} + k\right)c. $$ {#eq:req-tank}
Lại là @eq:req-supply. Giá trị dừng là
$$ c_\infty = \frac{c_\mathrm{in}/\tau}{1/\tau + k} = \frac{c_\mathrm{in}}{1 + k\tau}. $$ {#eq:req-tank-rest}
:::

::: example ex:req-tank (Hai mươi phút trong bể)
Bể chứa 100 L, và 5,0 L/min chảy qua. Dung dịch đi vào có 0,50 mol/L, và phản ứng có $k = 0{,}050$ mỗi phút. Lúc đầu trong bể chỉ có nước. *Cuối cùng cái gì chảy ra, và bao lâu thì được như thế?*

Thời gian ở lại trung bình là $\tau = 100/5{,}0 = 20$ min, và $k\tau = 1{,}0$. Vậy $c_\infty = 0{,}50/(1 + 1{,}0) = \qty{0.25}{mol/L}$. Một nửa số A đã phản ứng, và nửa kia đi ra mà chưa được dùng.

Khoảng cách tắt dần với $1/20 + 0{,}050 = 0{,}10$ mỗi phút. Nửa đường được đi xong sau $\ln 2/0{,}10 = 6{,}9$ phút.

*Kiểm tra lúc dừng:* mỗi phút vào $5{,}0 \times 0{,}50 = 2{,}5$ mol. Ra $5{,}0 \times 0{,}25 = 1{,}25$, và phản ứng dùng $0{,}050 \times 0{,}25 \times 100 = 1{,}25$. Phần vào bằng phần ra cộng phần bị dùng.
:::

::: figure fig:req-tank-bars {fig=f1-07-tank-bars width=1}
Phần vào, phần ra và phần bị dùng, tính bằng mol mỗi phút, ở ba thời điểm. Lúc đầu bể giữ lại tất cả. Lúc dừng thì không còn gì để giữ lại, và nồng độ đứng yên.
:::

Nếu bạn muốn 90 phần trăm phản ứng thì sao? Khi ấy $1/(1 + k\tau)$ phải là 0,10, nên $k\tau = 9$. Với cùng phản ứng ấy, trung bình mỗi giọt phải ở lại 180 phút, và bể phải lớn gấp chín lần. Trong một bình kín, 90 phần trăm phản ứng xong trong 46 phút, theo @eq:req-time. Bể có khuấy kém đến thế vì lúc nào nó cũng làm việc ở nồng độ *thấp* của đoạn cuối. Bù lại, không bao giờ phải tháo cạn nó rồi đổ đầy lại.

## Bốn phương trình, một phương pháp {#sec:req-four}

| Quy tắc cho độ dốc | Dừng ở | Đường cong | Nửa đường sau |
| --- | --- | --- | --- |
| $-k\,c$ | 0 | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$, lần nào cũng thế |
| $-k_\mathrm{II}\,c^2$ | 0 | $c_0/(1 + k_\mathrm{II}c_0t)$ | $1/(k_\mathrm{II}c_0)$, rồi mỗi lần dài gấp đôi |
| $k_\mathrm{f}\,c_0 - (k_\mathrm{f} + k_\mathrm{r})\,[\mathrm{B}]$ | $k_\mathrm{f}\,c_0/(k_\mathrm{f} + k_\mathrm{r})$ | @eq:req-approach | $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$ |
| $c_\mathrm{in}/\tau - (1/\tau + k)\,c$ | $c_\mathrm{in}/(1 + k\tau)$ | @eq:req-approach | $\ln 2/(1/\tau + k)$ |

Đừng học thuộc bảng này. Hãy học cách làm: đọc quy tắc, tìm giá trị dừng, tách biến hoặc đo khoảng cách, rồi thay kết quả trở lại.

::: check chk:other-single-equations
1. Một phản ứng bậc hai có chu kì bán huỷ đầu tiên là 5 phút. Sau 15 phút còn lại bao nhiêu, và sau 35 phút còn bao nhiêu?
2. Có người tăng $c_0$ lên gấp đôi. Chu kì bán huỷ thay đổi thế nào ở bậc một, và thế nào ở bậc hai?
3. A ⇌ B có $k_\mathrm{f} = 0{,}10$ và $k_\mathrm{r} = 0{,}10$ mỗi giờ. Nó dừng ở đâu? Đi nửa đường mất bao lâu, và nếu không có chiều nghịch thì mất bao lâu?
4. Hãy thay @eq:req-approach trở lại vào @eq:req-supply.
5. Dòng chảy qua cái bể trong @ex:req-tank bị ngắt, và dung dịch ở lại trong bể. Từ giờ phương trình nào đúng? Giá trị dừng mới là bao nhiêu?
:::

Trong mọi trường hợp vừa rồi chỉ có một ẩn, hoặc có một mẹo để chỉ còn một ẩn. Cái cột của bệnh viện có hai, molybdenum và technetium. Và độ dốc của chất thứ hai phụ thuộc vào chất thứ nhất.
