---
title: Một phép đếm ngắn
source: content/P6-statistical-thermodynamics/09-leftover-entropy/03-a-short-count.md
source_hash: 33a57731
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta muốn biết $W$, số cách giữ đúng cả hai quy tắc của một tinh thể có $N$ phân tử. Năm 1935, Linus Pauling công bố một phép đếm viết vừa trên một tấm bưu thiếp [@pauling1935]. Tập P2 đã trình bày nó trong năm dòng (@der:why-residual). Ở đây bạn tháo nó ra xem.

## Mười sáu và sáu {#sec:lef-sixteen}

Hãy bắt đầu bằng quy tắc thứ nhất. Mỗi nguyên tử hydrogen có hai chỗ trên đường nối của nó, gần đầu này hoặc gần đầu kia. Bây giờ nhìn vào một nguyên tử oxygen. Trên mỗi đường nối trong bốn đường của nó, nguyên tử hydrogen ở gần hoặc ở xa. Như thế có $2^4 = 16$ cách đặt.

::: example ex:lef-six-of-sixteen (Sáu cách đặt hợp lệ trong mười sáu)
Hãy xếp 16 cách đặt theo số nguyên tử hydrogen ở gần.

| Ở gần | 0 | 1 | 2 | 3 | 4 |
| ------------------ | ---: | ---: | ---: | ---: | ---: |
| Số cách đặt | 1 | 4 | 6 | 4 | 1 |
| Loại hạt | $\ce{O^2-}$ | $\ce{OH-}$ | $\ce{H2O}$ | $\ce{H3O+}$ | $\ce{H4O^2+}$ |

Chỉ cột ở giữa giữ đúng quy tắc thứ hai. Tỉ lệ của nó là $6/16 = 3/8$.

*Nhìn lại.* Đây cũng là các con số khi bạn tung bốn đồng xu và đếm mặt ngửa. Một phần tư số lần tung cho một mặt ngửa, một phần tư cho ba, và ba phần tám cho hai.
:::

::: figure fig:lef-sixteen {fig=p6-09-sixteen-and-six width=1}
Tất cả 16 cách đặt trên bốn đường nối quanh một nguyên tử oxygen. Sáu cách trong khung có hai nguyên tử hydrogen ở gần.
:::

## Bốn lựa chọn, và cứ tám thì ba còn lại {#sec:lef-three-of-eight}

::: law law:lef-pauling (Phép đếm của Pauling) {lean="none: một ước lượng, coi các phân tử như thể chúng không biết gì về nhau"}
Một tinh thể gồm $N$ phân tử nước, mỗi phân tử có bốn láng giềng, có chừng
$$ W \approx 2^{2N}\left(\frac{6}{16}\right)^N = \left(\frac{3}{2}\right)^N $$ {#eq:lef-pauling}
cách giữ đúng hai quy tắc. Với một mol, entropy dư là
$$ S_0 = R\ln\tfrac32 = \qty{3.37}{J/(K mol)}. $$
:::

::: figure fig:lef-step-by-step {fig=p6-09-short-count-step-by-step width=1}
Phép đếm ngắn trong ba bước. Mỗi phân tử có phần là hai đường nối, và mỗi đường nối có hai chỗ: bốn cách đặt cho mỗi phân tử. Trong số đó, ở mỗi nguyên tử oxygen, cứ mười sáu cách thì sáu cách qua được.
:::

Hãy theo các bước trong @fig:lef-step-by-step. Một phân tử có bốn đường nối, nhưng đường nào nó cũng dùng chung với một láng giềng. Vậy tinh thể có $N$ phân tử thì có $2N$ đường nối, và theo quy tắc thứ nhất nó có $2^{2N}$ cách đặt, tức là *bốn cho mỗi phân tử*. Bây giờ đến quy tắc thứ hai. Ở một nguyên tử oxygen, cứ tám cách đặt thì ba cách hợp lệ. Nếu các nguyên tử không biết gì về nhau, tỉ lệ các cách đặt hợp lệ trong cả tinh thể sẽ là $3/8$ luỹ thừa $N$. Và $4\times\tfrac38 = \tfrac32$.

Các cách của một tinh thể thì *nhân* với nhau. Một cách rưỡi cho mỗi phân tử nghe thật ít. Nhưng với một tinh thể tuyết có $10^{18}$ phân tử, nặng 0,03 mg, đó là một con số có $1{,}8\times10^{17}$ chữ số.

::: figure fig:lef-gap-meets-count {fig=p6-09-gap-meets-count width=1}
Entropy dư nhìn từ ba phía, tính bằng J/(K mol): khoảng hụt giữa hai cuốn sổ của chúng ta, phép đo năm 1974 kèm độ không chắc chắn, và các phép đếm với $w$ cách cho mỗi phân tử. Con số năm 1974 lấy từ [@feistel2006].
:::

@fig:lef-gap-meets-count đặt phép đếm cạnh khoảng hụt. Đây có phải là một phép thử không? Có. Khoảng hụt đến từ dây đốt, áp kế và ánh sáng. Phép đếm đến từ bốn đường nối và một cây bút chì, và nó không biết nhiệt độ là gì. Hai bên không có gì chung ngoài tinh thể ấy.

## Phép đếm ăn gian ở đâu? {#sec:lef-cheat}

Trong lập luận có một chữ "nếu": *nếu các nguyên tử không biết gì về nhau*. Thật ra chúng có biết. Hãy xem điều đó trên một mẩu nhỏ.

::: example ex:lef-row (Hai phân tử, rồi một phân tử thứ ba ở giữa)
*Một hàng dài thêm.* Phân tử đầu tiên có 6 cách. Phân tử tiếp theo có chung một đường nối với nó, và đường này đã đặt xong. Nếu nguyên tử hydrogen trên đường ấy ở gần, phân tử mới cần thêm một nguyên tử nữa trên ba đường còn tự do, tức là 3 cách. Nếu nó ở xa, phân tử mới cần hai nguyên tử trên ba đường, và lại là 3. Vậy mỗi phân tử mới mang vào một thừa số 3, dù các phân tử kia đã làm gì. Ở đây phép đếm không cần chữ "nếu" nào.

*Một vòng khép lại.* Bây giờ hãy đặt vào một phân tử có *hai* đường nối đã do láng giềng đặt xong. Nó còn hai đường tự do.

| Hai đường đã đặt | Hai đường tự do cần | Số cách |
| ------------------------------- | -------------- | ---: |
| cả hai ở gần | không có gì ở gần | 1 |
| một ở gần, một ở xa | một ở gần | 2 |
| cả hai ở xa | cả hai ở gần | 1 |

Nếu bốn trường hợp hay gặp như nhau thì trung bình là $(1+2+2+1)/4 = \tfrac32$. Đó là con số của Pauling.

*Nhìn lại.* Trong một vòng, bốn trường hợp *không* hay gặp như nhau. Hai láng giềng nối với nhau qua phần còn lại của vòng, và bên này biết đôi chút về việc bên kia đã làm.
:::

::: figure fig:lef-cheats {fig=p6-09-where-the-count-cheats width=1}
Một phân tử mới gặp những đường nối đã đặt xong. Trái: một đường đã đặt, và lúc nào cũng có ba cách. Phải: hai đường đã đặt, và có một hoặc hai cách. Chỉ ở đây phép đếm mới phải lấy trung bình.
:::

Vậy chỗ sai của phép đếm ngắn nằm ở các *vòng*. Trên một mạng không có vòng, nó sẽ chính xác. Trong nước đá, vòng nhỏ nhất có sáu phân tử, và tin tức đi quanh vòng thì yếu dần qua từng phân tử. Vì thế phép đếm này tốt đến vậy với nước đá. Trên một mạng ô vuông phẳng, các vòng chỉ có bốn phân tử, và ở đó bạn nên dự đoán một sai số lớn hơn.

Lớn bao nhiêu? Đứng ở đây thì không nói được. Một ước lượng không cho biết nó sai bao nhiêu. Muốn biết, ta phải đếm mà không có chữ "nếu".

::: check chk:lef-three-lines
Hãy lấy một mạng phẳng có *ba* đường nối ở mỗi điểm (@fig:lef-check-three). Trên mỗi đường nối có một dấu, nằm gần một trong hai đầu. Một điểm là hợp lệ khi có một hoặc hai dấu ở gần nó.

1. Ba đường nối có bao nhiêu cách đặt, và bao nhiêu cách trong số đó hợp lệ?
2. Mỗi điểm ứng với bao nhiêu đường nối?
3. Phép đếm ngắn cho bao nhiêu cách với mỗi điểm?
:::

::: figure fig:lef-check-three {fig=p6-09-check-count-with-three-lines width=0.8}
Cho @chk:lef-three-lines. Một mẩu của mạng có ba đường nối ở mỗi điểm.
:::
