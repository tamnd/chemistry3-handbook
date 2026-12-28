---
title: Hai mươi chữ thì chắc đến mức nào?
source: content/B3-molecular-biology-for-chemists/14-crispr/03-how-sure-is-twenty-letters.md
source_hash: 900fafb5
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 12, chúng ta đã hỏi một đoạn mồi phải dài bao nhiêu để tìm ra một chỗ trong bộ gen của mình. Ở đây câu hỏi ấy trở lại, gắt hơn. Một đoạn mồi ở chỗ sai gần như không làm gì. Một *nhát cắt* ở chỗ sai vẫn là một nhát cắt.

## Khớp hoàn toàn do ngẫu nhiên {#sec:cpr-exact-by-chance}

Trước hết hãy nghiêm khắc. Cả hai mươi chữ phải khớp, và hai chữ cố định phải đứng bên cạnh.

::: example ex:cpr-chance-of-a-match (Hai mươi chữ và hai chữ)
**Một văn bản cho trước dài hai mươi chữ, có GG bên cạnh, đứng do ngẫu nhiên ở bao nhiêu chỗ trong bộ gen của chúng ta?** *Hãy lọc các chỗ qua hai bước, trước hết theo hai chữ rồi theo hai mươi chữ.*

*Số chỗ.* Một bộ nhiễm sắc thể của chúng ta có $3{,}055\times10^{9}$ cặp. Văn bản có thể đứng trên mạch nào cũng được, nên có $6{,}11\times10^{9}$ chỗ.

*Bước thứ nhất.* Trong 16 chỗ có một chỗ có GG ở đúng khoảng cách. Còn lại $3{,}8\times10^{8}$.

*Bước thứ hai.* Mỗi chữ khớp do ngẫu nhiên một lần trong bốn, và hai mươi chữ cùng khớp một lần trong $4^{20}=1{,}1\times10^{12}$. Vậy chúng ta dự kiến
$$ \frac{\qty{3.8}{}\times10^{8}}{\qty{1.1}{}\times10^{12}} = \qty{3.5}{}\times10^{-4} $$
chỗ.

*Điều này nghĩa là gì?* Bạn phải tìm trong 2900 bộ gen như thế thì trung bình mới gặp một chỗ do ngẫu nhiên. *Để chống lại việc khớp hoàn toàn do ngẫu nhiên, hai mươi chữ là đủ.*
:::

::: figure fig:cpr-one-in-sixteen {fig=b3-14-one-in-sixteen width=1}
Số chỗ còn lại trong bộ gen của chúng ta, tính cho một văn bản ngẫu nhiên. Hai chữ cố định loại đi mười lăm trong mười sáu chỗ. Cứ mười chữ của RNA dẫn đường lại chia phần còn lại cho một triệu.
:::

Thế là xong chuyện chưa? Mới xong một nửa. Một bộ gen không phải là một văn bản ngẫu nhiên. Có những đoạn đứng trong đó cả trăm nghìn lần, và các gen có những họ hàng trông giống chúng. Với một văn bản như thế, phép tính ở trên vô dụng, và người ta phải tìm trong bộ gen thật.

Nửa kia thì tệ hơn. Phép tính nói về một protein nghiêm khắc. *Cas9 có nghiêm khắc không?*

## Một chữ sai {#sec:cpr-one-letter-wrong}

Không. Năm 2013, một nhóm thử hơn 700 RNA dẫn đường trên tế bào người. Cas9 cho những chữ sai đi qua, và cho qua bao nhiêu thì tuỳ số chữ sai, tuỳ chỗ của chúng và tuỳ các chữ láng giềng [@hsu2013]. Vậy câu hỏi trung thực là một câu khác: *văn bản ấy gần như đứng ở bao nhiêu chỗ?*

Trước hết hãy thử đoán. Hai mươi chữ, và một chữ trong đó được phép sai. Số chỗ nhiều gấp đôi so với trước, gấp hai mươi lần, hay hơn nữa?

::: derivation der:cpr-near-matches (Các chỗ có nhiều nhất $m$ chữ sai) {lean="none: một tổng xác suất cho một văn bản có các chữ được rút ngẫu nhiên"}
Hãy lấy một RNA dẫn đường $k$ chữ. *Có bao nhiêu văn bản khác nó ở đúng một chữ?* Bạn có thể chọn chỗ theo $k$ cách, và ở chỗ ấy có thể đứng ba chữ khác. Vậy có $3k$ văn bản.

*Ở đúng hai chữ?* Có $k(k-1)/2$ cặp chỗ, và ở mỗi chỗ trong hai chỗ có ba chữ khác. Vậy có $9k(k-1)/2$ văn bản.

Cứ thế mà làm tiếp. Với đúng $i$ chữ sai thì có $\binom{k}{i}\,3^{i}$ văn bản. Ở đây $\binom{k}{i}$ là số cách chọn $i$ chỗ trong $k$ chỗ.

Mỗi văn bản này có cùng xác suất với văn bản đúng, là $1/4^{k}$. Vậy chúng ta cộng các văn bản lại và nhân với số chỗ. Trong một DNA có $N$ cặp thì có $2N$ chỗ trên hai mạch, và trong 16 chỗ có một chỗ có GG bên cạnh:

$$ E = \frac{2N}{16}\cdot\frac{1}{4^{k}}\sum_{i=0}^{m}\binom{k}{i}\,3^{i} $$ {#eq:cpr-near-matches}

Ở đây có ba giả định. Bốn chữ thường gặp như nhau, các chữ láng giềng không biết gì về nhau, và protein cho qua mọi văn bản có nhiều nhất $m$ chữ sai chứ không cho qua văn bản nào khác. Không giả định nào trong ba đúng hoàn toàn, và giả định thứ ba là yếu nhất. Phần tiếp theo nói về nó.
:::

::: example ex:cpr-near-matches (Con số ấy tăng nhanh thế nào?)
**Với một RNA dẫn đường hai mươi chữ, chúng ta dự kiến bao nhiêu chỗ trong bộ gen của mình khi cho phép nhiều nhất không, một, hai hay ba chữ sai?** *Hãy đặt $k = 20$ vào @eq:cpr-near-matches.*

| Số chữ sai, nhiều nhất | Số văn bản được cho qua | Số chỗ dự kiến |
| ---: | ---: | ---: |
| 0 | 1 | 0,00035 |
| 1 | 1 + 60 = 61 | 0,021 |
| 2 | 61 + 1710 = 1771 | 0,62 |
| 3 | 1771 + 30 780 = 32 551 | 11 |

*Kiểm tra một bước.* Với hai chữ sai có $20\times19/2 = 190$ cặp chỗ, và $190\times9 = 1710$. Tốt.

*Điều này nghĩa là gì?* Chữ sai đầu tiên không làm số chỗ tăng gấp đôi. Nó nhân số chỗ với 61. Với hai chữ, chúng ta đã gần một chỗ, và với ba chữ thì dự kiến mười một chỗ. *Mối nguy không đến từ ngẫu nhiên. Nó đến từ sự dễ dãi.*
:::

::: figure fig:cpr-near-matches {fig=b3-14-near-matches interactive=near-matches width=1}
Số chỗ dự kiến do ngẫu nhiên trong bộ gen của chúng ta cho các RNA dẫn đường có độ dài khác nhau, tính bằng @eq:cpr-near-matches. Mỗi đường ứng với một số chữ sai được cho qua. Đường nét đứt là một chỗ.
:::

Hãy thử chơi với @fig:cpr-near-matches. Lấy phage lambda với 48 502 cặp của nó. Ngay cả một protein cẩu thả cũng an toàn ở đó, vì văn bản quá ngắn. Một vi khuẩn canh một ngôi nhà nhỏ. *Chúng ta nhờ cùng người gác ấy trông một ngôi nhà lớn hơn sáu trăm lần.*

Thế một RNA dẫn đường dài hơn thì sao? Trên giấy, mỗi chữ thêm vào cho một hệ số bốn. Nhưng protein chỉ giữ khoảng hai mươi cặp, và một văn bản dài hơn cũng có thêm chỗ cho một chữ sai được bỏ qua.

## Gần hay xa {#sec:cpr-near-or-far}

Bạn đã đặt những chữ sai trong @fig:cpr-helix-opens. Ở gần GG, chúng nặng hơn ở đầu xa. Đó mới là một hình vẽ. *Điều ấy có đúng thật không?*

Nhóm của Sternberg thử điều này bằng những đoạn DNA ngắn tranh nhau protein [@sternberg2014]. Có hai kết quả đứng đối diện nhau.

- *Hai* chữ đầu tiên cạnh GG sai, còn mười tám chữ kia khớp. Protein hoàn toàn không giữ DNA này.
- Các chữ sai nằm ở đầu xa. Protein giữ DNA này tốt, ngay khi có khoảng mười hai chữ cạnh GG khớp.

Mười tám chữ tốt chẳng đáng giá gì, còn mười hai chữ thì đủ. Chuyện này nghe như điên rồ nếu bạn nghĩ RNA dẫn đường là một từ được so sánh nguyên cả từ. Nó thành đơn giản nếu bạn nghĩ đến một *cái khoá kéo*. Khoá kéo bắt đầu từ một đầu. Một răng hỏng ở chỗ bắt đầu giữ cho nó đóng, và những răng tốt phía sau không bao giờ được hỏi tới.

::: figure fig:cpr-near-or-far {fig=b3-14-wrong-letter-near-or-far width=1}
Cùng số chữ tốt, và hai kết cục khác nhau. Phía trên, các chữ sai đứng cạnh GG và chuỗi xoắn vẫn khép. Phía dưới, chúng đứng ở đầu xa, và protein giữ DNA. Các dòng chữ kể những kết quả đã đo [@sternberg2014]; các chữ của DNA là tự đặt ra.
:::

Đừng biến điều này thành một quy tắc cho mọi trường hợp. *Giữ* một DNA chưa phải là *cắt* nó. Trong phép thử năm 2013, một chữ sai cũng nặng hơn khi ở gần GG, nhưng bản thân các chữ và láng giềng của chúng cũng góp phần [@hsu2013]. Có những bảng và chương trình cho việc này, và người ta đã làm ra những protein ít dễ dãi hơn. Không cái nào trong đó nói "không bao giờ". Vì vậy ai cắt thì sau đó phải xem đã cắt vào những đâu nữa. *Một phép tính trên giấy là một lời cảnh báo, còn một phép đo là một câu trả lời.*

::: law law:cpr-order-of-asking (Cái được hỏi trước thì nặng nhất) {evidence=xp:cpr-two-wrong-letters lean="none: một phát hiện về một loại protein"}
Một văn bản được so từng bước từ một đầu thì được phán xét chủ yếu theo những chữ đầu tiên của nó. Một chữ sai ở chỗ bắt đầu làm cuộc so sánh dừng lại, còn một chữ sai ở cuối thì đến quá muộn để làm việc ấy.
:::

::: experiment xp:cpr-two-wrong-letters (Mười tám chữ tốt mà không ai đọc)
**Câu hỏi.** Chỗ của một chữ sai có quan trọng không?

**Cách làm.** Cas9 cùng RNA dẫn đường của nó nhận một DNA khớp, và bên cạnh đó là một lượng dư DNA khác, có các chữ sai ở một trong hai đầu. Nếu DNA thứ hai giữ chân protein thì DNA thứ nhất bị cắt chậm hơn.

**Kết quả.** Khi các chữ sai ở đầu xa, DNA thứ hai giữ protein tốt. Khi có hai chữ sai ngay cạnh GG, nó như thể không có mặt [@sternberg2014].

**Điều này cho thấy gì.** Cuộc so sánh bắt đầu ở GG. **Điều này không cho thấy gì.** Một DNA được giữ thì bao nhiêu lần cũng bị cắt.
:::

::: check chk:cpr-is-it-exact
::: figure fig:cpr-check-exact {fig=b3-14-check-is-it-exact width=1}
Số chỗ dự kiến trong bộ gen của chúng ta cho một RNA dẫn đường hai mươi chữ, theo số chữ sai được cho qua. Tính ra; mỗi nấc của thang bên trái là một hệ số 100.
:::

1. Hãy đọc @fig:cpr-check-exact. Từ mấy chữ sai trở đi thì bạn dự kiến có hơn một chỗ?
2. Bước từ 0 lên 1 là một hệ số 61. Bước từ 3 lên 4 lớn hơn hay nhỏ hơn? Vì lí do gì?
3. Có người nói: "RNA dẫn đường của tôi không có chỗ khớp hoàn toàn thứ hai trong bộ gen, nên chỉ có một nhát cắt." Bạn trả lời thế nào?
:::
