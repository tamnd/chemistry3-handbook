---
title: Một chuỗi ghép thành cặp
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/05-a-chain-that-pairs.md
source_hash: 3f38dd81
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ mọi mối nối trong chuỗi đều bằng nhau. Chúng ta chưa hề hỏi chuỗi có đồng ý không. Hãy lấy một hàng nguyên tử hydrogen cách đều nhau rồi thả tay ra. Nhà hoá học nào cũng nói được điều gì xảy ra: các nguyên tử tìm bạn, và bạn có một hàng phân tử H₂. Ngắn, dài, ngắn, dài. Trong vùng có lí do của chuyện này, và nó giải thích được nhiều thứ hơn là hydrogen.

## Hai mối nối thay cho một {#sec:rtb-two-links}

Cứ hai nguyên tử thì dời một nguyên tử sang trái một chút. Chuỗi vẫn dài như trước, nhưng bây giờ nó có hai loại mối nối. Mối ngắn, với sự ghép mạnh hơn $\beta_1$, nằm trong mỗi cặp, và mối dài, với sự ghép yếu hơn $\beta_2$, nằm giữa các cặp. Điều gì xảy ra với vùng?

::: figure fig:rtb-long-short {fig=m2-07-long-short-long-short width=1}
Một chuỗi có các mối nối bằng nhau, cũng chuỗi ấy khi ghép thành cặp, và hai orbital. Trong chuỗi có các mối nối bằng nhau, cả hai có năng lượng $\alpha$. Khi có cặp, một orbital đi xuống và orbital kia đi lên.
:::

Hãy nhìn vào giữa vùng. Ở đó, tại $k = \pi/2a$, hai orbital có cùng năng lượng $\alpha$, vì sóng sang phải và sóng sang trái tốt như nhau. Bạn có thể chọn hai orbital ấy như trong nửa dưới của @fig:rtb-long-short: các dấu đi cộng, cộng, trừ, trừ, và orbital thứ hai là orbital thứ nhất dời đi một nguyên tử. Trong mỗi orbital, nguyên tử nào cũng có một hàng xóm cùng dấu và một hàng xóm khác dấu, nên các mối nối triệt tiêu nhau.

Bây giờ hãy để các nguyên tử ghép cặp. Trong orbital thứ nhất, mọi mối nối *mạnh* nối hai dấu giống nhau. Nó đi xuống. Trong orbital thứ hai, mọi mối nối mạnh nối hai dấu ngược nhau. Nó đi lên. Ở giữa vùng, trước kia là một chỗ, bây giờ là hai chỗ, và ở giữa hai chỗ ấy không có gì.

::: derivation der:rtb-pair-gap (Vùng cấm của chuỗi có hai mối nối) {lean="none: kiểm tra bằng tay hai orbital ở một nguyên tử, đúng cho mọi nguyên tử của chuỗi"}
Lấy orbital thứ nhất, với độ lớn $c$ ở mọi nguyên tử. Mỗi nguyên tử cảm thấy bạn cùng cặp mang *cùng* dấu, qua $\beta_1$, và cảm thấy nguyên tử ở phía bên kia mang dấu *ngược lại*, qua $\beta_2$. Vậy ở mỗi nguyên tử
$$ E c = \alpha c + \beta_1 c - \beta_2 c, \qquad E = \alpha + (\beta_1 - \beta_2). $$
Trong orbital thứ hai các dấu đổi chỗ, và $E = \alpha - (\beta_1 - \beta_2)$. Khoảng cách của hai mức là
$$ E_\mathrm{g} = 2|\beta_1 - \beta_2|. $$ {#eq:rtb-pair-gap}

*Ở giữa chúng có thật không có gì không?* Với mọi làn sóng khác, hai mối nối không kéo ngược hẳn nhau. Nếu từ cặp này sang cặp kia làn sóng quay một góc $\theta$, các mối nối cộng lại như hai mũi tên tạo với nhau góc $\theta$:
$$ E = \alpha \pm \sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos\theta}. $$ {#eq:rtb-pair-band}
Căn nhỏ nhất khi hai mũi tên chỉ ngược nhau, và khi ấy nó là $|\beta_1 - \beta_2|$. Vậy không mức nào đến gần $\alpha$ hơn thế.

*Thử lại.* Với $\beta_1 = \beta_2$, vùng cấm bằng 0, và ta có lại vùng cũ. Với $\beta_2 = 0$, các cặp không chạm nhau, vùng cấm là $2|\beta_1|$, và đó là một hàng phân tử H₂ với các mức $\alpha \pm \beta_1$.
:::

::: definition def:rtb-gap (Vùng cấm) {concept=band-gap lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Vùng cấm** là một khoảng năng lượng trong đó chất rắn không có mức nào. Độ rộng $E_\mathrm{g}$ của nó là khoảng cách từ đỉnh của vùng ở dưới đến đáy của vùng ở trên.
:::

::: example ex:rtb-pair-gap (Khác nhau ít, vùng cấm rõ)
*Một chuỗi có các mối nối $\beta_1 = -2{,}2$ eV và $\beta_2 = -1{,}8$ eV. Các vùng của nó ở đâu?*

*Vùng cấm.* $E_\mathrm{g} = 2 \cdot |-2{,}2 + 1{,}8| = 0{,}8$ eV.

*Hai đầu ngoài.* Khi mọi mối nối đều nối dấu giống nhau thì có $\alpha + \beta_1 + \beta_2$, tức là 4,0 eV dưới $\alpha$. Đầu trên nằm 4,0 eV trên $\alpha$.

*Các vùng.* Vùng dưới đi từ 4,0 đến 0,4 eV dưới $\alpha$, vùng trên từ 0,4 đến 4,0 eV trên $\alpha$. Mỗi vùng rộng 3,6 eV.

*Nhìn lại.* Mối nối trung bình vẫn là 2,0 eV, và từ đầu này đến đầu kia là 8 eV, như trong @ex:rtb-step. Các mối nối thay đổi một phần mười. Hai đầu không nhúc nhích chút nào, còn ở giữa thì vỡ đôi. Ở 300 K, năng lượng nhiệt là 0,026 eV, nhỏ hơn vùng cấm này 30 lần.
:::

::: figure fig:rtb-gap {fig=m2-07-gap-opens width=1 interactive=gap-opens}
Năng lượng tính bằng eV theo $k$, cho ba bộ hai mối nối có cùng trung bình. Trong hình động, bạn làm cho hai mối nối khác nhau và xem vùng cấm mở ra. Mô hình.
:::

Trong @fig:rtb-gap có một điều trông mới. Trục kết thúc ở $\pi/2a$ chứ không ở $\pi/a$, và trước kia có một đường cong thì bây giờ có hai. Không có gì mất đi cả. Bây giờ chuỗi lặp lại sau *hai* nguyên tử, và chúng ta gọi tên mỗi làn sóng theo góc quay từ cặp này sang cặp kia. Nửa trên của đường cong cũ được gấp về bên trái, như gấp một dải giấy. Khi các mối nối bằng nhau, nếp gấp chỉ là một cách vẽ. Khi chúng khác nhau, hai phần tách ra đúng ở nếp gấp.

::: check chk:rtb-which-has-a-gap
::: figure fig:rtb-check-gap {fig=m2-07-check-which-has-a-gap width=1}
Ba chuỗi nguyên tử như nhau, mỗi nguyên tử một electron. Nét dày là mối nối mạnh.
:::

1. Chuỗi nào trong ba chuỗi có vùng cấm?
2. Trong chuỗi b, các mối nối mảnh bị cắt đi. Bây giờ bạn có gì, và vùng cấm rộng bao nhiêu?
3. Chuỗi c đi lên rồi đi xuống. Vì sao trong mô hình của chúng ta điều ấy không quan trọng?
:::

## Vì sao chuỗi tự làm việc ấy {#sec:rtb-by-itself}

Bây giờ hãy tính xem việc ghép cặp mang lại gì. Khi mỗi nguyên tử có một electron, vùng dưới đầy và vùng trên trống. Mọi mức nằm ngay dưới mực nước đều đi xuống, và các electron ngồi ở đó. Các mức đi lên thì trống và không tốn gì. Vậy các electron được lợi, *dù* hai mối nối khác nhau ít đến đâu.

Ở cột bên kia của bảng thu chi có gì? Có cái khung của chuỗi. Nó cũng có những lò xo, và một lò xo bị nén một đoạn $d$ thì tốn một năng lượng tăng theo $d^2$. Với vòng bốn ở @sec:huc-square-gives-way, phần lợi của các electron tỉ lệ với $d$, và hình vuông phải chịu thua ngay từ cái chạm đầu tiên. Với chuỗi, cuộc đua sít sao hơn. Các electron được lợi nhiều hơn $d^2$ nhân với một con số một chút, vì ở gần nếp gấp các mức nằm sát $\alpha$ đến nỗi một $d$ tí xíu đã dời chúng đi nhiều. $d$ càng nhỏ thì cái "một chút" ấy càng lớn khi đem so. Vì vậy, ở sát chuỗi cách đều, các electron luôn thắng các lò xo, dù lò xo cứng đến đâu.

::: figure fig:rtb-why-pairs {fig=m2-07-why-the-chain-pairs width=1}
Bảng thu chi của việc ghép cặp. Trục là sự thay đổi của các mối nối: ở 0,1 chúng là 1,1 và 0,9 lần $\beta$. Mô hình có độ cứng được chọn để chỗ thấp nhất nằm ở 0,1.
:::

Đường tổng trong @fig:rtb-why-pairs có một ngọn đồi nhỏ ở giữa và một thung lũng ở mỗi bên. Chuỗi có các mối nối bằng nhau đứng trên đỉnh đồi. Nó có thể lăn về phía nào cũng được, và hai thung lũng là cùng một chuỗi, dời đi một nguyên tử.

::: definition def:rtb-peierls (Biến dạng Peierls) {concept=peierls-distortion lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Biến dạng Peierls** là sự dời chỗ của các nguyên tử, nhờ đó một chuỗi có vùng chỉ đầy một phần hạ được năng lượng của mình và mở ra một vùng cấm ở mực nước.
:::

Đó là tên của Rudolf Peierls. Vào những năm 1930 ông cho thấy rằng một hàng nguyên tử natri cách đều nhau không bền ở nhiệt độ thấp, và chuyển từ kim loại thành chất cách điện [@nobelpolymers2000]. Một nhà hoá học sẽ nói rằng các nguyên tử tạo liên kết. Cả hai đều đúng, và Hoffmann coi việc của mình là nói cho mỗi bên biết bên kia muốn nói gì [@hoffmann1988]. Đó cũng là người anh lớn của định lí Jahn và Teller, @law:brk-jahn-teller: những mức có cùng năng lượng mà chỉ đầy một phần, và những nguyên tử dời chỗ cho đến khi các mức ấy tách ra.

Có chuỗi thật nào làm như vậy không? Hãy lấy một mạch dài gồm các nguyên tử carbon (cacbon), mỗi nguyên tử kèm một nguyên tử hydrogen, và mỗi nguyên tử carbon còn một electron cho một orbital p. Đó là polyacetylene. Theo hình ảnh đầu tiên của chúng ta, vùng của nó đầy một nửa, và nó phải là kim loại. Nó không phải. Các liên kết của nó lần lượt ngắn hơn một chút rồi dài hơn một chút, và có một vùng cấm khoảng 1,7 eV [@nobelpolymers2000]. Bạn đã gặp mạch này ở cuối @sec:huc-colour, nơi màu của những phân tử dài không chịu chạy về không. Bây giờ bạn biết điều gì đã chặn chúng lại. Thế mà tấm màng này đã dẫn đến một giải Nobel cho những chất dẻo dẫn điện. Làm thế nào để có dòng điện đi qua một chuỗi có vùng cấm là câu chuyện của Chương 8.

::: informal (Có phải kim loại nào cũng như vậy không?)
Không. Đồng cũng có một vùng đầy một nửa, và các nguyên tử của nó đứng yên ở những chỗ cách đều nhau. Trong một chuỗi, *một* lần dời mở ra vùng cấm cho *mọi* electron ở mực nước cùng một lúc. Trong tinh thể, sóng chạy theo mọi hướng, và một lần dời giúp được vài làn sóng thì không làm gì cho những làn sóng khác. Các lò xo thắng. Nhiệt cũng chống lại việc ghép cặp: khi các mức ở trên vùng cấm nhận electron, phần lợi nhỏ đi.
:::
