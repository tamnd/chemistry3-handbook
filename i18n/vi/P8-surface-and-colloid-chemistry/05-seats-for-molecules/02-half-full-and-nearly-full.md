---
title: Đầy một nửa và gần đầy
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/02-half-full-and-nearly-full.md
source_hash: 4b69cc54
translator: agent:vi-2026-12
reviewed_by: ""
---

Các phân tử đáp xuống và rời đi, lúc nào cũng thế. *Vậy vì sao con số trên bề mặt lại đứng yên?*

## Hai đám đông, một con số {#sec:sts-two-crowds}

Hãy nhìn một bảng có 36 chỗ ngồi ở hai thời điểm (@fig:sts-same-share). Lần nào cũng có 12 chỗ có khách. Bây giờ so sánh từng chỗ một. Chỉ có ba chỗ có khách trong cả hai hình.

::: figure fig:sts-same-share {fig=p8-05-same-share-other-molecules width=1}
Hai thời điểm của một bề mặt. Con số thì vẫn vậy, còn khách đã là người khác. Một cái cân đặt dưới chất rắn không cho thấy thay đổi nào.
:::

Nó giống một quán cà phê buổi trưa. Suốt một giờ, lúc nào cũng có một phần ba số ghế có người, vậy mà không ai ngồi ở đó cả giờ. Phần ấy đứng yên vì có bao nhiêu người đến thì có bấy nhiêu người đi. Đây là một cân bằng, và là một cân bằng bận rộn.

## Hai tốc độ cắt nhau {#sec:sts-two-rates}

Bây giờ hãy viết điều đó thành hai dòng. Số phân tử đến một chỗ ngồi trong một giây tăng theo áp suất. Chỉ chỗ trống mới nhận được khách. Vậy số lần đáp xuống, tính cho mỗi chỗ ngồi, là $k_\mathrm{on}\,p\,(1-\theta)$. Muốn rời đi thì trước hết phải có khách ngồi đó, nên số lần rời đi là $k_\mathrm{off}\,\theta$, với $k_\mathrm{off} = 1/\tau$. (Chữ *on* chỉ chiều đáp xuống, *off* chỉ chiều rời đi.)

::: figure fig:sts-two-rates {fig=p8-05-two-rates-cross width=1}
Bề mặt càng đầy thì việc đáp xuống càng hiếm, còn việc rời đi càng hay xảy ra. Hai đường phải cắt nhau, và chỉ cắt một lần. Khi áp suất giảm một nửa, giao điểm dời sang trái, nhưng dời chưa đến một nửa.
:::

::: derivation der:sts-langmuir (Định luật từ hai tốc độ) {lean="none: hai đường cắt nhau, giải ra phần chỗ có khách"}
Ở cân bằng, hai tốc độ bằng nhau:
$$ k_\mathrm{on}\,p\,(1-\theta) = k_\mathrm{off}\,\theta. $$ {#eq:sts-balance}
Chia cho $k_\mathrm{off}$ và cho $1-\theta$, rồi viết $K = k_\mathrm{on}/k_\mathrm{off}$:
$$ \frac{\theta}{1-\theta} = Kp. $$ {#eq:sts-odds}
Ở vế trái là "số chỗ có khách cho mỗi chỗ trống". Đây là dạng đơn giản nhất của định luật, và là dạng nên nhớ. Giải ra $\theta$ thì bạn có dạng thường gặp.
:::

::: law law:sts-langmuir (Định luật Langmuir) {evidence=lab:sts-butane-three-ways lean="none: suy ra từ sự cân bằng của hai tốc độ, với bốn giả thiết về bề mặt"}
Trên một bề mặt có mọi chỗ ngồi giống nhau, mỗi chỗ nhiều nhất một phân tử và không có lực nào giữa các láng giềng, phần chỗ có khách ở cân bằng là
$$ \theta = \frac{Kp}{1+Kp}. $$ {#eq:sts-langmuir}
$K$ thuộc về cặp chất rắn và chất khí, và phụ thuộc nhiệt độ. Đơn vị của nó là một chia cho một áp suất. Đường cong của $\theta$ theo $p$ ở một nhiệt độ là **đường đẳng nhiệt Langmuir**.
:::

Chính Langmuir cũng cẩn thận. Trong bài giảng Nobel, ông nói rằng định luật đơn giản này đúng với độ chính xác chấp nhận được trong một số trường hợp nhiều đến ngạc nhiên. Ông nói thêm rằng không ai nên xem nó là một phương trình tổng quát [@langmuir1932].

Trong @fig:sts-sliders, bạn chỉnh áp suất và nhiệt độ. Rồi hãy kéo thanh trượt thứ ba, thanh chọn thời điểm, và theo dõi từng chỗ ngồi.

::: figure fig:sts-sliders {fig=p8-05-seats-with-sliders width=1 interactive=seats-with-sliders}
Một bảng có 100 chỗ ngồi ở ba áp suất. Trên màn hình, bạn chỉnh được áp suất, nhiệt độ và thời điểm. Những chỗ vừa có khách lúc trước có một dấu riêng. Chất khí là một mô hình với sự giữ 30 kJ/mol.
:::

## Một nửa, và sau đó {#sec:sts-half}

Trong định luật có hai trường hợp đơn giản. Khi $Kp$ nhỏ, số 1 dưới mẫu thắng, và $\theta \approx Kp$. Áp suất gấp đôi thì số phân tử gấp đôi. Khi $Kp$ lớn, $\theta$ tiến tới 1, và tăng áp suất thêm nữa thì hầu như không được gì. Giữa hai trường hợp ấy có một điểm mà bạn đọc được từ mọi đường cong.

::: theorem thm:sts-half-full (Đầy một nửa) {lean="none: thay một phần hai vào định luật"}
Một bề mặt tuân theo @law:sts-langmuir thì đầy một nửa ở áp suất $p = 1/K$.
:::

Hãy cho $Kp = 1$ vào @eq:sts-odds: mỗi chỗ trống ứng với một chỗ có khách. Vậy $1/K$ là một áp suất có ý nghĩa. Một chất rắn giữ mạnh thì có $K$ lớn và đầy một nửa ở áp suất thấp (@fig:sts-three-k). Enzyme cũng tuân theo chính định luật ấy, và ở đó điểm một nửa nằm tại $K_\mathrm{M}$ (@eq:hel-theta).

::: figure fig:sts-three-k {fig=p8-05-three-k-three-curves width=1}
Ba chất rắn, hoặc một chất rắn với ba chất khí. Mọi đường cong có cùng một dạng. Chúng chỉ khác nhau ở áp suất mà tại đó bề mặt đầy một nửa.
:::

::: example ex:sts-share (Gần đầy thì còn bao xa?)
*Câu hỏi.* $K = 1$ trên một bar. Bao nhiêu phần chỗ có khách ở 0,1; 1; 2; 9 và 99 bar?

*Lời giải.* Trong @eq:sts-langmuir, $Kp$ là 0,1; 1; 2; 9 và 99:

| Áp suất, bar | 0,1 | 1 | 2 | 9 | 99 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Số chỗ có khách cho mỗi chỗ trống | 0,1 | 1 | 2 | 9 | 99 |
| Phần có khách, phần trăm | 9 | 50 | 67 | 90 | 99 |

*Ý nghĩa.* Từ 50 đến 90 phần trăm, bạn cần áp suất gấp chín. Từ 90 đến 99 phần trăm, lại phải gấp thêm mười một lần nữa. Không áp suất nào cho 100 phần trăm.
:::

Và đây là đáp án của câu dự đoán. Ở 1 bar, mỗi chỗ trống ứng với một chỗ có khách. Ở 2 bar, mỗi chỗ trống ứng với hai chỗ có khách, nên cứ ba chỗ thì hai chỗ có khách (@fig:sts-check-two-bar). Ai trả lời "tất cả" thì đã nghĩ đến một cái cốc đang được rót nước, nơi hai lần một nửa là đầy. Nhưng phần khí thứ hai chỉ còn thấy một nửa số chỗ là trống.

::: figure fig:sts-check-two-bar {fig=p8-05-check-two-bar width=1}
Đáp án của câu dự đoán. Phần chỗ có khách là 1/2 ở 1 bar, 2/3 ở 2 bar và 3/4 ở 3 bar. Ở 9 bar, nó là 9/10.
:::

## Vẫn định luật ấy, không cần đồng hồ {#sec:sts-count}

Có một điều đáng ngờ. Chúng ta đã nói về tốc độ, về bám lại và rời đi. Thế mà kết quả là một cân bằng, và một cân bằng không quan tâm người ta đến đó bằng cách nào. Vậy định luật cũng phải hiện ra khi chúng ta chỉ *đếm*.

Lấy $M$ chỗ ngồi với $N$ phân tử trên đó. Chúng ngồi được theo bao nhiêu cách? Với ba phân tử trên sáu chỗ thì có 20 cách (@fig:sts-ways).

::: figure fig:sts-ways {fig=p8-05-count-the-ways width=1}
Mọi cách xếp ba phân tử giống nhau vào sáu chỗ ngồi. Mỗi hàng là một cách.
:::

::: derivation der:sts-counting (Định luật từ phép đếm) {lean="none: tỉ số của hai số tổ hợp"}
*Thêm một phân tử.* Bắt đầu với $N$ phân tử trên bề mặt. Một phân tử mới có thể vào bất kì chỗ nào trong $M-N$ chỗ trống. Khi ấy có $N+1$ phân tử ngồi ở đó. Phân tử nào trong số ấy cũng có thể là người đến sau cùng, nên chúng ta đã đếm mỗi bức tranh $N+1$ lần. Do đó
$$ \frac{W(N+1)}{W(N)} = \frac{M-N}{N+1} \approx \frac{1-\theta}{\theta}. $$ {#eq:sts-ways}

*Cái giá phải trả khi rời chất khí.* Một phân tử ngồi xuống thì được lợi năng lượng $q$. Nhưng nó phải bỏ khoảng không gian rộng của chất khí. Trong khoảng ấy càng có nhiều khí thì nó mất càng ít. Với khí lí tưởng, thừa số này tỉ lệ với $p$. Mọi thứ còn lại, chúng ta gom vào một con số $K$ chỉ phụ thuộc nhiệt độ.

*Ở cân bằng*, thêm hay bớt một phân tử không làm cơ hội thay đổi. Vậy $Kp\,(1-\theta)/\theta = 1$. Đây lại là @eq:sts-odds.
:::

Trong đó không có tốc độ nào, cũng không có phần bám lại. Vậy định luật không phụ thuộc vào cách một phân tử đáp xuống. Nó phụ thuộc vào *các chỗ ngồi*: có bao nhiêu chỗ, và mỗi chỗ nhận một khách. Với sáu chỗ và ba phân tử, tỉ số chính xác là 3/4 chứ không phải 1. Với $10^{20}$ chỗ, không ai thấy được sự khác nhau. Trong Bài tập @exr:sts-sum-over-states, bạn làm trọn phép tính tổng này bằng những công cụ của Tập P6.

## Mỗi giả thiết phải trả giá gì {#sec:sts-four}

Trong định luật có bốn câu. Câu nào cũng có thể sai, và mỗi cái sai để lại một dấu riêng trong số liệu (@fig:sts-four-assumptions).

::: figure fig:sts-four-assumptions {fig=p8-05-four-assumptions width=1}
Bốn giả thiết. Dưới mỗi giả thiết là chỗ mà nó không còn đúng.
:::

1. *Một chỗ, một khách.* Khi một chất khí ở gần điểm nó hoá lỏng, một lớp thứ hai nằm lên trên. Đường cong không phẳng ra. Nó đi tiếp. Đó là Chương 6.
2. *Mọi chỗ giống nhau.* Một chất rắn thật có những chỗ phẳng, những bậc và những lỗ hẹp. Chỗ tốt nhất có khách trước. Đường cong bắt đầu dốc rồi lên chậm trong một quãng dài (@sec:sts-strong-first).
3. *Không trò chuyện với bên cạnh.* Nếu các láng giềng ưa nhau, một chỗ có khách làm cho chỗ bên cạnh tốt hơn, và đường cong bắt đầu thoải rồi cong *lên*. Nếu chúng cản nhau, đường cong phẳng ra quá sớm.
4. *Hai chiều, và cân bằng.* Với sự giữ 120 kJ/mol, không phân tử nào rời đi trong ngày đo. Khi ấy lượng khí giữ được phụ thuộc vào những gì đã xảy ra trước đó, và không có cân bằng nào để một định luật mô tả.

::: check chk:sts-half
1. Một chất khí trên một chất rắn đầy một nửa ở 0,4 bar. $K$ bằng bao nhiêu? Ở 1,6 bar, bao nhiêu phần chỗ có khách?
2. Người ta đo được phần có khách là 0,80 ở 2 bar. Áp suất nào cho 0,90?
3. Một chỗ ngồi rộng gấp đôi so với chúng ta nghĩ, nên nó bị đập nhiều gấp đôi. *Dạng* của đường cong có thay đổi không?
4. Giả thiết nào trong bốn giả thiết đáng ngờ khi một đường cong bắt đầu thoải rồi cong lên?
:::
