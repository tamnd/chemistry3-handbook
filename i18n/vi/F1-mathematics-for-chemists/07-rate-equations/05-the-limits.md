---
title: Các trường hợp giới hạn
source: content/F1-mathematics-for-chemists/07-rate-equations/05-the-limits.md
source_hash: 0f4fd60e
translator: agent:vi-2026-12
reviewed_by: ""
---

A biến thành B, và B biến thành C. Một bước có hằng số 1 mỗi giờ, bước kia có hằng số 10 mỗi giờ. Bạn được chọn thứ tự. *Theo thứ tự nào thì C đến sớm hơn: bước chậm đi trước, hay bước chậm đi sau?* Hãy ghi câu trả lời lên tờ giấy có ba đường cong. Chắc bạn sẽ thấy câu này dễ.

## Một con số quyết định hình dạng {#sec:req-ratio}

Đường cong của B có hai hằng số. Có phải mỗi cặp cần một hình mới không? Hãy lấy $k_1 = 0{,}10$ và $k_2 = 0{,}15$ mỗi phút, rồi lấy 6 và 9 mỗi giờ. Đó là cùng một cặp, viết theo đơn vị khác, nên hình cũng như nhau. Chỉ các con số dưới trục là thay đổi. Điều đáng kể đối với hình dạng là hai hằng số so với nhau ra sao:
$$ r = \frac{k_2}{k_1}. $$
Với 64 phân tử thì $r$ là 1,5, và với technetium là 11.

Để so các tỉ số khác nhau cho công bằng, ta đo thời gian bằng đơn vị $1/k_1$, tức là thời gian sống trung bình của A (@sec:are-mean-life). Khi ấy hình nào cũng có cùng một đường cong A, và chỉ B và C thay đổi. @fig:req-four-ratios có bốn hình như thế.

::: figure fig:req-four-ratios {fig=f1-07-four-ratios width=1}
Cùng một bước thứ nhất, với bốn bước thứ hai khác nhau. Lần nào A cũng là đường cong ấy. Từ trái sang phải, bước thứ hai nhanh dần, còn B thấp dần và lên đến đỉnh sớm dần. Trong hình cuối, B nằm gần sát trục.
:::

B lên cao đến đâu? Ở đỉnh, theo @eq:req-top, ta có $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, nên ở đó B bằng $[\mathrm{A}]/r$. Mà A thì ta biết ở mọi thời điểm.

::: example ex:req-table (Đỉnh ứng với bốn tỉ số)
*Hãy tìm đỉnh của B khi $r = 10$.* Nhân @eq:req-tmax với $k_1$, và viết $r\,k_1$ thay cho $k_2$. Khi ấy chỉ còn lại tỉ số:
$$ k_1\,t_\mathrm{max} = \frac{\ln r}{r - 1} = \frac{\ln 10}{9} = \qty{0.256}{}. $$ {#eq:req-tmax-ratio}
A đã giảm còn $\mathrm{e}^{-0{,}256} = 0{,}774$ lượng ban đầu. B bằng một phần mười số ấy, tức là 0,0774. Các tỉ số khác cũng tính như thế:

| $k_2/k_1$ | $k_1\,t_\mathrm{max}$ | A ở đỉnh | B cao nhất |
| --- | --- | --- | --- |
| 0,1 | 2,56 | 0,077 | 0,774 |
| 1 | 1 | 0,368 | 0,368 |
| 10 | 0,256 | 0,774 | 0,0774 |
| 100 | 0,0465 | 0,955 | 0,00955 |

Khi bước thứ hai chậm, bạn thu được đến 77 phần trăm lượng ban đầu ở dạng B. Khi bước thứ hai nhanh hơn một trăm lần, bạn chẳng bao giờ thấy nổi một phần trăm.
:::

::: figure fig:req-tmax-map {fig=f1-07-tmax-map width=0.85}
Thời điểm của đỉnh ứng với mỗi tỉ số, tính bằng đơn vị $1/k_1$. Trục của tỉ số là trục logarit. Bước thứ hai càng nhanh thì đỉnh đến càng sớm, và đường cong không đứt ở tỉ số 1.
:::

Điều này có ích khi B là chất bạn muốn bán. Nhà hoá học dừng phản ứng như thế ở gần đỉnh, và tìm những điều kiện làm cho $r$ nhỏ.

Trong bảng có một hàng mà công thức của ta không cho được. Với $k_2 = k_1$, công thức nói không chia cho không. Nhưng đường cong trong @fig:req-tmax-map đi qua chỗ ấy như không có chuyện gì.

## Khi hai bước bằng nhau {#sec:req-equal}

Không chia cho không chẳng phải là một kết quả, mà cũng chẳng phải tai hoạ. Nó báo rằng cách tính này đã đi đến chỗ tận cùng. Vậy ta quay lại dòng cuối cùng còn đúng, đó là độ dốc của $u$ trong @eq:req-u.

::: derivation der:req-equal (Hai hằng số bằng nhau)
1. *Thay $k_1 = k_2 = k$ vào.* Trong @eq:req-u, số mũ $(k_2 - k_1)\,t$ bằng không, nên hàm mũ bằng 1:
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = k\,[\mathrm{A}]_0. $$
2. *Cộng lại.* Độ dốc không đổi, nên $u$ là một đường thẳng đi từ không: $u = k\,[\mathrm{A}]_0\,t$.
3. *Trở về với B.* Nhân với $\mathrm{e}^{-kt}$:
$$ [\mathrm{B}] = [\mathrm{A}]_0\;k\,t\;\mathrm{e}^{-kt}. $$ {#eq:req-equal}
4. *Đỉnh.* Độ dốc của $t\,\mathrm{e}^{-kt}$ là $(1 - k\,t)\,\mathrm{e}^{-kt}$. Nó bằng không khi $t_\mathrm{max} = 1/k$, và ở đó $[\mathrm{B}]$ bằng $[\mathrm{A}]_0/\mathrm{e} = 0{,}368\,[\mathrm{A}]_0$.
:::

::: lean der:req-equal
**Một máy tính đã kiểm tra điều này.** Ngay từ đầu, Lean lấy một hằng số cho cả hai bước, nên chẳng lúc nào phải chia cho không. Lean đã kiểm tra @eq:req-equal, và kiểm tra rằng B có đỉnh tại $1/k$ chứ không ở chỗ nào khác, với $[\mathrm{A}]_0/\mathrm{e}$ ở đỉnh. Còn việc các đường cong của những hằng số gần bằng nhau nằm sát đường này thì không thuộc phần chứng minh. @fig:req-equal-constants cho thấy điều đó với hai tỉ số.
:::

Công thức này trông khác @eq:req-chain, vì bây giờ $t$ đứng ở phía trước như một thừa số. Có phải đúng ở tỉ số này hình dạng đột ngột đổi khác không? @fig:req-equal-constants cho thấy là không. Các đường cong ứng với tỉ số 0,9 và 1,1 nằm sát nó, mỗi bên một đường. Hãy lấy tỉ số 0,99 và 1,01, và bạn không phân biệt được ba đường cong nữa.

::: figure fig:req-equal-constants {fig=f1-07-equal-constants width=0.85}
B ứng với các tỉ số 0,9; 1 và 1,1. Đường cong ở giữa tính theo công thức mới, và hai đường kia theo công thức cũ.
:::

::: pitfall pit:req-nearly-equal (Hai hằng số gần bằng nhau)
Hai hằng số chẳng bao giờ bằng nhau *đúng từng li*, vậy có cần đến @eq:req-equal không? Có, vì chuyện làm tròn. Hãy lấy $k_1 = 1$, $k_2 = 1{,}0001$ và $t = 1$, rồi viết hai hàm mũ với bốn chữ số sau dấu phẩy. Cả hai đều là 0,3679. Hiệu của chúng là 0, và 10 000 lần 0 là 0. Nhưng giá trị đúng là 0,368. Hiệu của hai số gần bằng nhau đã mất hết các chữ số. Khi hai hằng số khác nhau chưa đến khoảng một phần trăm, hãy dùng công thức cho hai hằng số bằng nhau.
:::

## Sản phẩm phải đợi bước nào? {#sec:req-bottleneck}

Bây giờ đến câu trả lời trên tờ giấy của bạn. C là phần còn lại của lượng ban đầu:
$$ [\mathrm{C}] = [\mathrm{A}]_0 - [\mathrm{A}] - [\mathrm{B}] = [\mathrm{A}]_0\left(1 - \frac{k_2\,\mathrm{e}^{-k_1t} - k_1\,\mathrm{e}^{-k_2t}}{k_2 - k_1}\right). $$ {#eq:req-product}
Hãy viết 2 vào chỗ có số 1, và 1 vào chỗ có số 2. Ở trên vạch phân số, hai số hạng đổi chỗ cho nhau, nên dấu đảo lại. Ở dưới vạch phân số, dấu cũng đảo lại. Vậy phân số vẫn như cũ.

*C không để ý đến thứ tự.* Bước chậm đi trước hay đi sau thì C cũng đến cùng lúc. Hãy tìm điều này trong @fig:req-four-ratios. Hai đường cong C ứng với tỉ số 0,1 và 10 sẽ trùng nhau nếu cả hai được vẽ theo cùng những giờ ấy. (Ở đó bước chậm là 1 trong hình này và 0,1 trong hình kia, nên chúng không được vẽ như vậy.)

Sao lại thế được? Hãy theo dõi một phân tử. Nó đợi ở dạng A trong một thời gian do sự tình cờ quyết định, trung bình là $1/k_1$. Rồi nó đợi ở dạng B, trung bình là $1/k_2$. Nó đến nơi sau tổng của hai lần đợi, mà một tổng thì không hỏi số nào đứng trước:
$$ \text{thời gian trung bình để thành C} = \frac{1}{k_1} + \frac{1}{k_2}. $$ {#eq:req-mean-time}
Với 1 và 10 mỗi giờ, đó là $1 + 0{,}1 = 1{,}1$ giờ. Bước chậm chiếm 91 phần trăm thời gian đợi, dù nó đứng ở đâu (@fig:req-two-waits). Đó là nghĩa chính xác của câu "sản phẩm phải đợi bước chậm".

::: figure fig:req-bottleneck {fig=f1-07-bottleneck width=1}
Hai cái phễu, cái này đặt trên cái kia. Trái: cổ hẹp ở phía trên, và phễu dưới gần như luôn rỗng. Phải: cổ hẹp ở phía dưới, và phễu dưới đầy lên. Trong cả hai trường hợp, chính cổ hẹp quyết định khi nào cốc đầy. Hình vẽ này có một giới hạn: nước không chảy khỏi phễu theo quy tắc bậc một.
:::

Vậy thứ tự thay đổi điều gì? Nó quyết định các phân tử đợi ở đâu. Nếu bước chậm đi trước thì chúng đợi ở dạng A, và hầu như không có B. Nếu bước chậm đi sau thì chúng đợi ở dạng B. Hai người chỉ đo C thì không phân biệt được hai trường hợp. Ai đo B thì thấy ngay sự khác nhau.

Còn bước nhanh quan trọng đến mức nào? Hãy so thời gian để một nửa lượng ban đầu thành C. Lần nào bước chậm cũng có hằng số 1 mỗi giờ.

| Hằng số của bước kia, 1/h | 1 | 10 | 100 | không có bước ấy |
| --- | --- | --- | --- | --- |
| Một nửa lượng ban đầu là C sau, h | 1,678 | 0,798 | 0,703 | 0,693 |

Với tỉ số 100, bạn sai 1,4 phần trăm nếu quên bước nhanh. Với tỉ số 10 thì sai 13 phần trăm, và thời gian bạn nói ra là quá ngắn. Còn khi hai bước bằng nhau thì không bước nào là *bước* chậm cả, và bạn không được quên bước nào. Ở Tập P2, Chương 6, bước chậm đã có tên, giai đoạn quyết định tốc độ (@def:fas-rate-determining-step). Ở đây bạn thấy nó phải chậm hơn bao nhiêu thì mới đạt được độ đúng bạn cần.

::: figure fig:req-two-waits {fig=f1-07-two-waits width=1}
Thời gian trung bình cho đến khi một phân tử là C, vẽ thành hai lần đợi nối nhau. Hai hàng trên có bước chậm đi trước và đi sau, và chúng dài bằng nhau. Ở hàng thứ ba, hai bước bằng nhau. Ở hàng cuối, bước nhanh chỉ là một vạch mảnh có thể bỏ qua.
:::

Ở đây cần một lời cảnh báo. Tất cả những điều trên chỉ đúng cho các bước đi một chiều. Nếu B có thể trở lại thành A thì một phân tử có khi phải đợi ở dạng A nhiều lần, và thời gian trung bình dài hơn cái tổng ấy. Khi đó hai hằng số của chiều thuận không còn cho biết sản phẩm đợi bước nào, vì chiều nghịch cũng tính vào. Trong ví dụ về $\ce{N2O5}$ ở @sec:fas-not-the-first, cứ một phân tử lọt qua được thì bước thứ nhất đã chạy 1300 lần. @exr:req-way-back tính kĩ chuyện này.

## Một chất gần như ẩn mình {#sec:req-steady}

Cho bước thứ hai nhanh hơn bước thứ nhất rất nhiều, $k_2 \gg k_1$. B vừa sinh ra gần như đã hết ngay. Công thức sẽ thành gì? Trong phân số, $k_2 - k_1$ gần bằng $k_2$. Trong dấu ngoặc, $\mathrm{e}^{-k_2t}$ tắt sau một thời gian ngắn. Phần còn lại rất gọn:
$$ [\mathrm{B}] \approx \frac{k_1}{k_2}\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t} = \frac{k_1}{k_2}\,[\mathrm{A}]. $$ {#eq:req-steady}

Bạn có thể đến được dòng này mà không phải giải gì. Hãy viết rằng B được bao nhiêu thì mất bấy nhiêu, $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, rồi chia cho $k_2$. Các nhà hoá học làm thế suốt, và họ gọi đó là [trạng thái dừng]{.idx}. Với những cơ chế dài, đó thường là cách duy nhất để tính tay ra kết quả.

Nhưng hãy dừng lại một chút. Ta đã dùng chính dòng ấy cho *đỉnh* của B, và ở đó nó chỉ đúng vào một khoảnh khắc. Bây giờ ta lại dùng nó cho mọi thời điểm. Mà B đâu có đứng yên: nó giảm cùng với A. Sao cả hai điều đều đúng được?

Hãy so độ lớn. Lấy $k_2/k_1 = 100$ và thời điểm $1/k_1$. Tính theo đơn vị $k_1[\mathrm{A}]_0$, B được 0,3679 và mất 0,3716. Độ dốc của nó là hiệu, $-0{,}0037$. Vậy đúng là B giảm. Nhưng độ dốc ấy nhỏ hơn phần được và phần mất cả trăm lần. *Dừng* không có nghĩa là B đứng yên. Nó có nghĩa là phần được và phần mất gần bằng nhau, và hiệu nhỏ xíu của chúng có thể bỏ qua khi đứng bên cạnh chúng.

::: example ex:req-steady (Công thức ngắn tốt đến đâu?)
Cho $k_1/k_2 = 0{,}01$. *Tại $t = 1/k_1$ có bao nhiêu B, tính bằng phần của lượng ban đầu?*

Chính xác, theo @eq:req-chain: $\frac{1}{99}\left(\mathrm{e}^{-1} - \mathrm{e}^{-100}\right) = 0{,}003716$.

Ngắn, theo @eq:req-steady: $0{,}01 \times \mathrm{e}^{-1} = 0{,}003679$.

Giá trị ngắn thấp hơn 1 phần trăm. Đợi thêm cũng không tốt hơn, vì phân số chính xác là $k_1/(k_2 - k_1)$ còn phân số ngắn là $k_1/k_2$. Thương số của chúng cứ ở mãi $100/99 = 1{,}0101$.
:::

::: figure fig:req-steady-state {fig=f1-07-steady-state width=1}
B khi $k_2/k_1 = 100$, tính chính xác và tính theo công thức ngắn, bằng phần trăm của lượng ban đầu. Trái: một phần mười đầu tiên của khoảng thời gian $1/k_1$. Công thức ngắn bắt đầu từ 1 phần trăm, dù lúc đầu không có B. Phải: toàn bộ diễn biến. Sau đoạn đầu dốc đứng, bạn chỉ thấy một đường.
:::

Ở lúc đầu, công thức ngắn sai. Nó cho 1 phần trăm B tại $t = 0$, mà khi ấy không có B nào. B cần vài lần $1/k_2$ để hình thành. Sau $5/k_2$, số hạng $\mathrm{e}^{-k_2t}$ xuống dưới 1 phần trăm.

Vậy trước khi dùng công thức ngắn, hãy hỏi hai câu. Nếu cho phép sai 1 phần trăm thì $k_2$ có lớn hơn $k_1$ ít nhất một trăm lần không? Và thời gian có dài hơn $5/k_2$ không? Với technetium, tỉ số là 11, và quy tắc cho một giá trị thấp hơn 9 phần trăm. Vì thế thương số trong @eq:req-activity dừng ở 0,964 chứ không ở 0,876.

Trường hợp giới hạn kia thì dễ hơn. Cho bước *thứ nhất* nhanh hơn rất nhiều, $k_1 \gg k_2$. Khi ấy A hết sau một thời gian ngắn và mọi thứ đã thành B. Từ đó B giảm như mọi chất đứng một mình, $[\mathrm{B}] \approx [\mathrm{A}]_0\,\mathrm{e}^{-k_2t}$. Chuỗi đã thành một bước.

::: check chk:the-limits
1. Một chuỗi có 0,02 và 0,06 mỗi giây, một chuỗi khác có 3 và 9 mỗi ngày. Hai hình vẽ của B giống nhau ở điểm nào, và khác nhau ở điểm nào?
2. $k_1 = 0{,}20$ mỗi phút, và $k_2$ có cùng giá trị ấy. Khi nào có nhiều B nhất, và đó là bao nhiêu phần của lượng ban đầu?
3. Một chuỗi có 2 mỗi giờ rồi 0,5 mỗi giờ. Trung bình sau bao lâu thì một phân tử là C? Bước chậm đóng góp bao nhiêu vào đó?
4. "Ở trạng thái dừng, $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = 0$, nên $[\mathrm{B}]$ không đổi." Hãy sửa câu này.
5. Một người đo C trong một chuỗi và tìm được thời gian trung bình 1,1 giờ. Chị ấy có thể nói rằng bước thứ nhất là bước chậm không?
:::

Một chuỗi có hai hằng số đã biết thì không còn bí mật nào nữa. Trong phòng thí nghiệm thì ngược lại. Bạn có vài điểm của một đường cong và đi tìm các hằng số, và khi ấy việc đổi chỗ 1 và 2 trở lại thành một câu hỏi thật sự.
