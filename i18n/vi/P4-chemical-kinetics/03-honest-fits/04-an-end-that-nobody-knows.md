---
title: Một giá trị cuối mà không ai biết
source: content/P4-chemical-kinetics/03-honest-fits/04-an-end-that-nobody-knows.md
source_hash: 96a45cb8
translator: agent:vi-2026-12
reviewed_by: ""
---

Muốn nói còn lại bao nhiêu, bạn phải biết lần chạy kết thúc ở đâu. Ở mẩu 1 và mẩu 2, giá trị cuối lấy từ bài báo: tổng cộng 331,3 mmHg $\ce{N2O5}$. Các tác giả không đọc con số này. Họ tính nó từ áp suất cuối cùng, mà họ đọc đến khoảng 1 mmHg, và từ một hằng số của các cặp mà họ lấy của người khác (@sec:the-pressure-of-1921). Sai số 1 mmHg ở áp suất cuối cùng làm ra sai số 0,54 mmHg ở giá trị cuối này.

Nghe thì vô hại. Ta hãy xem thử.

## Năm giá trị cuối {#sec:hon-five-ends}

::: example ex:hon-wrong-end (Một giá trị cuối sai một chút)
Ta lại lấy lần chạy 26 và chỉ làm hỏng giá trị cuối. Mọi thứ khác giữ nguyên. Bảng ghi $k$ mỗi phút.

| Sai số của giá trị cuối, mmHg | −2 | −1 | 0 | +1 | +2 |
| --- | --- | --- | --- | --- | --- |
| Đường thẳng của logarit, phiếu bằng nhau | 0,0943 | 0,0921 | 0,0900 | 0,0881 | 0,0863 |
| Đường cong, giữ chặt giá trị cuối | 0,0930 | 0,0922 | 0,0914 | 0,0905 | 0,0897 |

Một milimét trong 331 là 0,3 phần trăm. Nó làm đường thẳng dời 2,2 phần trăm và đường cong dời 0,9.
:::

::: figure fig:hon-end-moves-the-line {fig=p4-03-end-moves-the-line width=1}
Logarit của lượng còn lại trong lần chạy 26, với năm giá trị cuối. Lúc đầu, năm bộ điểm nằm chồng lên nhau. Điểm cuối trải từ 2,23 đến 2,59 trên trục này, và nó kéo đường thẳng theo.
:::

::: derivation der:hon-end-moves-k (Giá trị cuối làm hằng số dời đi thế nào) {lean="none: các lá phiếu của độ dốc, và một đạo hàm"}
Lượng còn lại là $c_i = E - x_i$, với giá trị cuối $E$ và lượng đã phản ứng $x_i$. Cho $E$ quá lớn một lượng nhỏ $\delta$. Khi đó mỗi $c_i$ quá lớn $\delta$, và mỗi $\ln c_i$ quá lớn $\delta/c_i$. Độ dốc của một đường thẳng là $\sum v_i \ln c_i$ với các lá phiếu $v_i = (t_i - \bar{t})/S_{tt}$ (@eq:fit-votes), và ở đây $S_{tt}$ là tổng của mọi $(t_i-\bar{t})^2$. Độ dốc là $-k$, nên
$$ \frac{\delta k}{\delta} = -\sum_i \frac{v_i}{c_i}. $$ {#eq:hon-end-moves-k}
Các điểm về sau có một lá phiếu dương lớn và một $c$ nhỏ. Chúng quyết định tổng, và tổng ấy dương. Vậy một giá trị cuối quá lớn làm $k$ quá nhỏ.
:::

Với lần chạy 26, tổng ấy là 0,00198 mỗi phút cho mỗi mmHg. Hai phần ba của nó đến từ điểm cuối cùng. Ở đây bạn thấy hai mối lo của chương này nắm tay nhau. Các điểm về sau có ít điều để nói về $k$ nhất, và chính chúng bị một giá trị cuối sai làm hỏng nhiều nhất.

Bây giờ hãy so điều này với các thanh sai số. Chương trình đã in ±0,0003 cho mẩu 1. Sai số 0,54 mmHg ở giá trị cuối, mà không ai tránh được, làm hằng số dời đi 0,0011. Chương trình không nói dối. Người ta bảo nó rằng giá trị cuối là 331,3, và nó tin.

## Thả giá trị cuối ra {#sec:hon-free-end}

Nếu ta không biết giá trị cuối, sao ta lại bảo chương trình rằng ta biết? Hãy biến nó thành một con số mà phép khớp phải tìm. Định luật cho lượng đã phản ứng là
$$ x(t) = E - A\,\mathrm{e}^{-kt}, $$ {#eq:hon-free-end}
với ba con số tự do. Bây giờ tổng các bình phương có một chỗ thấp nhất theo ba hướng, và chương trình tìm ra nó như trước: $k$ = 0,0923 ± 0,0003 mỗi phút, $E$ = 330,2 ± 0,3 mmHg, $A$ = 339,6 ± 0,4 mmHg. Đây là mẩu 3. Độ phân tán là 0,34 mmHg, nhỏ hơn một chút so với 0,45 của mẩu 2.

Giá trị cuối này thấp hơn của bài báo 1,1 mmHg. Có mâu thuẫn không? Giá trị cuối tự do có độ không đảm bảo đo 0,34, và của bài báo là 0,54. Gộp lại thành 0,64, và hiệu của hai giá trị lớn gấp 1,8 lần số ấy. Chuyện đó vẫn xảy ra. Bài báo và đường cong khớp nhau đủ tốt, và không bên nào bị chứng minh là sai.

Nhưng độ không đảm bảo đo của $k$ đã tăng từ 0,0002 lên 0,0003. Ta đã hỏi cùng 16 điểm ấy thêm một con số, và việc đó có giá của nó.

::: figure fig:hon-free-the-end {fig=p4-03-free-the-end width=1 interactive=free-the-end}
Hãy thả giá trị cuối hoặc giữ nó, và chọn xem bạn theo dõi lần chạy bao lâu. Với một lần chạy dài thì gần như không khác nhau. Với một lần chạy ngắn, khoảng của giá trị cuối tự do rộng hơn nhiều lần, còn khoảng hẹp của giá trị cuối bị giữ thì treo vào một con số từ bên ngoài.
:::

## Hai con số bị buộc vào nhau {#sec:hon-tied}

Hãy nhìn @fig:hon-tied-numbers. Nó cho thấy những cặp $k$ và $E$ nào được các điểm cho phép. Vùng ấy dài, mảnh và nằm nghiêng. Giá trị cuối thấp hơn đi với hằng số lớn hơn, và giá trị cuối cao hơn đi với hằng số nhỏ hơn. Dọc theo độ nghiêng ấy, đường cong gần như không đổi trong khoảng từ 3 đến 38 phút.

::: figure fig:hon-tied-numbers {fig=p4-03-tied-numbers width=0.8}
Lần chạy 26 với giá trị cuối tự do. Hình elip chứa những cặp làm tổng các bình phương tăng không quá một phần độ phân tán của nó. Bóng của nó trên mỗi trục rộng bằng ± về cả hai phía. Dấu chữ thập là đường khớp, và hình vuông là giá trị cuối của bài báo cùng hằng số đi với nó.
:::

Chương trình in ra một con số cho độ nghiêng này, gọi là độ tương quan $r$. Nó nằm giữa −1 và +1, và bằng 0 khi hai con số không bị buộc vào nhau chút nào. Ở đây nó là −0,88. Bạn cần nó khi bạn tính toán với cả hai con số.

::: law law:hon-tied-numbers (Sai số của những con số bị buộc vào nhau) {evidence=lab:hon-one-table-three-answers lean="none: bình phương của một tổng, và một trung bình"}
Hai con số $a$ và $b$ từ cùng một phép khớp có độ không đảm bảo đo $u_a$ và $u_b$ và độ tương quan $r$. Khi đó tổng $z = \alpha a + \beta b$, với các thừa số cố định $\alpha$ và $\beta$, có độ không đảm bảo đo
$$ u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\,\alpha\,\beta\,r\,u_a\,u_b. $$ {#eq:hon-tied-numbers}
:::

::: derivation der:hon-tied-numbers (Số hạng thứ ba từ đâu mà ra) {lean="none: bình phương của một tổng, và một trung bình"}
Gọi sai số của $a$ là $\delta_a$ và của $b$ là $\delta_b$. Sai số của $z$ là $\alpha\delta_a + \beta\delta_b$. Bình phương của nó là $\alpha^2\delta_a^2 + \beta^2\delta_b^2 + 2\alpha\beta\,\delta_a\delta_b$. Bây giờ lấy trung bình qua nhiều lần lặp lại. Hai trung bình đầu là $u_a^2$ và $u_b^2$. Trung bình của $\delta_a\delta_b$ bằng không khi hai con số không biết gì về nhau. Khi chúng bị buộc vào nhau thì nó khác không, và ta gọi nó là $r\,u_a u_b$. Độ tương quan chính là như vậy.
:::

Với $r = 0$ bạn có quy tắc của F3, ở đó các bình phương cộng lại. Khi có ràng buộc, quy tắc của F3 có thể sai theo cả hai hướng, và dấu của $r$ cho bạn biết là hướng nào.

Ràng buộc cũng có cái lợi. Giả sử có người tìm được giá trị cuối đúng bằng một cách khác. Khi đó bạn được phép trượt dọc theo độ nghiêng đến giá trị ấy, và ở đó độ không đảm bảo đo của $k$ nhỏ hơn theo thừa số $\sqrt{1-r^2}$.

::: example ex:hon-slide-along (Từ mẩu 3 sang mẩu 2 mà không khớp lại)
Đường nghiêng đi qua chỗ khớp với độ dốc $r\,u_k/u_E$. Ta trượt từ giá trị cuối tự do 330,17 mmHg đến 331,3 của bài báo:
$$ \Delta k = \frac{r\,u_k}{u_E}\,\Delta E = \qty{-9.5e-4}{1/min}, $$
với $r = -0{,}877$, $u_k = \qty{3.22e-4}{1/min}$, $u_E = \qty{0.337}{mmHg}$ và $\Delta E = \qty{1.13}{mmHg}$. Hằng số 0,0923 trở thành 0,0914. Đó là mẩu 2.
:::

Vậy mẩu 2 và mẩu 3 là hai chỗ trên cùng một đường nghiêng. Chúng khác nhau ở điều mà chúng tin về giá trị cuối.

## Một khoảng mà bạn vẽ được {#sec:hon-cut}

Dấu ± từ đâu mà ra? Có một cách để nhìn thấy nó mà không cần công thức nào của chương trình. Giữ $k$ ở một giá trị nào đó, để các con số kia tìm chỗ tốt nhất của chúng, rồi ghi lại $Q$. Làm như thế với nhiều giá trị của $k$. Bạn được một cái bát.

::: figure fig:hon-interval-by-a-cut {fig=p4-03-interval-by-a-cut width=0.8}
$Q$ nhỏ nhất mà bạn đạt được với mỗi giá trị của $k$, cho lần chạy 26 với giá trị cuối tự do. Nhát cắt nằm cao hơn đáy một phần trong 13, vì 16 điểm trừ 3 con số tự do còn 13. Những giá trị của $k$ nằm dưới nhát cắt chính là khoảng cần tìm.
:::

Đáy bát ở 1,50 mmHg². Một điểm có độ phân tán $s$ với $s^2 = 1{,}50/13$. Khi $k$ dời đi một độ không đảm bảo đo chuẩn, $Q$ tăng thêm $s^2$. Vậy hãy cắt ở $1{,}50\,(1 + 1/13) = 1{,}62$. Dưới nhát cắt là các giá trị từ 0,0920 đến 0,0926, và đó lại là 0,0923 ± 0,0003.

Với một lần chạy dài, bạn chẳng được gì thêm ngoài một hình vẽ. Với một lần chạy ngắn hoặc một định luật khó, cái bát có thể lệch về một bên, và khi đó con số ± của chương trình sai, còn nhát cắt vẫn công bằng.

## Cùng một lần chạy, một trăm lần {#sec:hon-made-again}

Có cách thứ ba, và nó không cần lí thuyết nào cả. Lấy đường cong tốt nhất. Ném lên nó những sai số ngẫu nhiên cỡ 0,34 mmHg, ở đúng 16 thời điểm ấy. Khớp lần chạy tự đặt ra này. Làm lại, một trăm lần.

::: figure fig:hon-data-made-again {fig=p4-03-data-made-again width=1}
Một trăm bản sao tự đặt ra của lần chạy 26, mỗi bản được khớp với giá trị cuối tự do. Bên trái là các hằng số của chúng. Chúng trải từ 0,0914 đến 0,0932, với độ lệch chuẩn 0,0003. Bên phải là mỗi hằng số theo giá trị cuối của chính nó: độ nghiêng hiện ra mà không cần lí thuyết nào.
:::

Ba cách cho cùng một kết quả, và bạn được phép dùng cách mà bạn hiểu rõ nhất. Cách cuối dùng được cho mọi định luật, cả những định luật không có công thức trong sách giáo khoa nào.

Cả ba có chung một điểm mù. Chúng coi độ phân tán quanh đường cong là toàn bộ sai số. Chúng không thể biết rằng các điểm đến từ một đường cong vẽ tay, hay rằng áp kế đã đứng cao hơn 1 mmHg suốt cả ngày.

## Về nhà sớm, trả giá muộn {#sec:hon-how-long}

::: example ex:hon-too-short (Giá trị cuối tự do và một lần chạy ngắn)
Ta chỉ dùng phần đầu của lần chạy 26 và thả giá trị cuối ra.

| Theo dõi trong | Đã phản ứng | $k$ mỗi phút | Giá trị cuối, mmHg |
| --- | --- | --- | --- |
| 8 min | 51 % | 0,088 ± 0,0055 | 341 ± 14 |
| 10 min | 59 % | 0,088 ± 0,0025 | 341 ± 6 |
| 16 min | 76 % | 0,0941 ± 0,0011 | 327,1 ± 1,7 |
| 38 min | 97 % | 0,0923 ± 0,0003 | 330,2 ± 0,3 |

Ở giữa đường, hằng số có độ không đảm bảo đo 6 phần trăm và giá trị cuối có 14 mmHg. Khi giữ giá trị cuối ở 331,3, 8 phút đầu cho 0,0918 ± 0,0003, và trông tốt hơn nhiều. Nó chỉ tốt bằng giá trị cuối ấy mà thôi.
:::

::: figure fig:hon-too-short-with-free-end {fig=p4-03-too-short-with-free-end width=1}
Hằng số của lần chạy 26 với giá trị cuối tự do, theo thời điểm mà có người bấm dừng đồng hồ. Các thanh sai số co lại từ 0,0055 xuống 0,0003. Đường kẻ là giá trị của cả lần chạy.
:::

Bạn nên ở lại bao lâu? Gọi $T$ là thời gian bạn theo dõi lần chạy. Chúng tôi đã tính độ không đảm bảo đo cho 20 số đọc cách đều nhau, cho một sự giảm dần bậc một bất kì. Nó là một con số nhân với $u/c_0$.

| $kT$ | Còn lại lúc cuối | Đã biết giá trị cuối: $u(k)/k$ bằng $u/c_0$ nhân với | Giá trị cuối tự do: nhân với |
| --- | --- | --- | --- |
| 1 | 37 % | 1,3 | 10 |
| 2 | 14 % | 1,1 | 4,2 |
| 3 | 5 % | 1,3 | 3,0 |
| 5 | 0,7 % | 1,6 | 2,5 |
| 7 | 0,1 % | 2,1 | 2,6 |

Khi đã biết giá trị cuối, tốt nhất là hai lần $1/k$. Khi giá trị cuối tự do, hãy ở lại khoảng năm lần $1/k$, tức là bảy chu kì bán huỷ. Sau đó bạn chỉ nhặt thêm những điểm nằm ngang.

## Mẹo giấu giá trị cuối {#sec:hon-hidden-end}

Trước khi có máy tính, người ta có một ý hay. Đọc tín hiệu ở $t$, rồi đọc lại sau một bước cố định $T$, và không bao giờ hỏi giá trị cuối.

Hãy đặt $t + T$ vào @eq:hon-free-end. Hàm mũ được thêm một thừa số $q = \mathrm{e}^{-kT}$, như nhau cho mọi cặp. Vậy
$$ x(t+T) = q\,x(t) + (1-q)\,E. $$ {#eq:hon-one-step-later}
Vẽ số đọc sau theo số đọc trước, và các điểm của một bậc một nằm trên một đường thẳng. Độ dốc của nó là $q$, và từ đó có $k$. Còn giá trị cuối ở đâu? Khi không còn gì thay đổi nữa, số đọc sau bằng số đọc trước. Vậy đường thẳng cắt đường chéo ở $E$.

::: figure fig:hon-line-that-hides-the-end {fig=p4-03-line-that-hides-the-end width=0.8}
Lần chạy 26, mỗi số đọc theo số đọc 8 phút sau. Độ dốc là 0,480, nên $k$ = 0,0919 ± 0,0004 mỗi phút. Đường thẳng gặp đường chéo ở 330,3 mmHg.
:::

Từ một bảng ta có hằng số và giá trị cuối, chỉ bằng một cây thước. Nhưng đừng nghĩ rằng giá trị cuối không còn là vấn đề. Nó bị giấu đi, và ràng buộc vẫn ở đó. Khi lần chạy ngắn, các cặp nằm xa đường chéo. Bạn phải kéo dài đường thẳng một đoạn dài mới tới, và chỉ cần xoay đường thẳng một chút là chỗ cắt dời đi rất xa.

Những đồ thị như thế có tên người đi kèm, và @exr:hon-one-step-apart có đồ thị thứ hai cùng họ. Phần ghi chú nói những gì chúng tôi biết về lịch sử của chúng.

## Ta viết gì cho lần chạy 26? {#sec:hon-write-run-26}

Cả bốn mẩu giấy đều thiếu hai điều mà ta biết. Áp kế được đọc đến 1 mmHg, và bảng số liệu trơn tru che điều này đi. Và giá trị cuối của bài báo bản thân nó cũng là một loại số đọc, với độ không đảm bảo đo 0,54 mmHg.

Vậy hãy cho mỗi điểm trong 16 điểm một độ không đảm bảo đo 1 mmHg. Lấy 331,3 làm số đọc thứ mười bảy, với 0,54 của nó. Để giá trị cuối tự do, và cho cả mười bảy cùng kéo nó. Phép khớp cho $k$ = 0,0916 ± 0,0006 mỗi phút, với giá trị cuối ở 331,0 mmHg. Đây là dải xám trong @fig:hon-four-answers. Mẩu 2 và mẩu 3 nằm bên trong hoặc ngay mép dải, mẩu 1 hơi ở bên ngoài, và mẩu 4 ở rất xa, đúng chỗ của một lỗi về hoá học.

Độ không đảm bảo đo này lớn gấp hai đến ba lần những gì các chương trình in ra, và nó là con số đầu tiên trong chương này mà chúng tôi dám kí tên cho *lần chạy* này.

::: check chk:an-end-that-nobody-knows
1. Có người lấy một giá trị cuối quá nhỏ. $k$ quá lớn hay quá nhỏ? Hãy nói mà không dùng công thức.
2. Hai con số từ một phép khớp, mỗi con số có $u$ = 3, và $r$ = −1. Độ không đảm bảo đo của tổng của chúng là bao nhiêu? Còn của hiệu?
3. Một sự giảm dần có $k$ khoảng 0,02 mỗi giây. Bạn không đo được giá trị cuối bằng cách khác. Bạn theo dõi nó bao lâu?
4. @fig:hon-check-end cho hai lần chạy của cùng một phản ứng. Với mỗi lần, hãy nói bạn có thả giá trị cuối ra không, và bạn làm gì với lần chạy còn lại.
:::

::: figure fig:hon-check-end {fig=p4-03-check-end width=1}
Cho câu hỏi 4 của phần kiểm tra. Mỗi bên có mười hai số đọc: một lần chạy bị dừng sớm và một lần dừng muộn. Ba đường cong có giá trị cuối là 34, 40 và 50. Các số tự đặt ra.
:::

Bây giờ một lần chạy đã có một con số trung thực. Rồi có người làm lại nó.
