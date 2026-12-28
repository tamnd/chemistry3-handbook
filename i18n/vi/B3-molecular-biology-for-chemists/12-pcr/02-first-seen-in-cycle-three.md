---
title: Lần đầu thấy ở chu kì ba
source: content/B3-molecular-biology-for-chemists/12-pcr/02-first-seen-in-cycle-three.md
source_hash: 9172982d
translator: agent:vi-2026-12
reviewed_by: ""
---

Đoạn mồi nói một bản chép *bắt đầu* ở đâu. Nhưng ai nói nó kết thúc ở đâu? Trong ống không có gì là dấu chấm hết. Enzyme viết cho đến khi hết khuôn, hoặc cho đến khi đợt nhiệt tiếp theo chặn nó lại. Vậy chúng ta hãy theo dõi từng mạch bằng tay. Đó là một phần tư giờ có ích nhất mà bạn có thể dành cho phương pháp này.

## Từng mạch một, bằng tay {#sec:pcr-every-strand}

Hãy bắt đầu với một mạch kép dài hơn nhiều so với văn bản ta muốn.

*Chu kì 1.* Hai mạch tách nhau. Đoạn mồi chỉ sang phải bám vào mạch dưới, và enzyme viết đến hết khuôn, vượt xa khỏi văn bản. Đoạn mồi chỉ sang trái làm như thế trên mạch trên. Các mạch mới có *một* đầu định sẵn, đó là đầu có đoạn mồi. Đầu kia thì ở đâu cũng được. Hãy gọi chúng là mạch dài.

*Chu kì 2.* Cả bốn mạch tách nhau, và cả bốn đều nhận một đoạn mồi. Hai mạch cũ cho thêm hai mạch dài nữa. Nhưng hãy nhìn các mạch dài của chu kì 1. Khi một mạch dài làm khuôn, enzyme viết về phía cái đầu có đoạn mồi thứ nhất. *Ở đó thì hết khuôn.* Vậy mạch mới có một đoạn mồi ở chỗ bắt đầu và dừng ở chỗ của đoạn mồi kia. Nó có hai đầu định sẵn. Đây là một mạch ngắn. Có hai mạch như thế, và mỗi mạch vẫn còn nằm trên một khuôn dài.

*Chu kì 3.* Bây giờ các mạch ngắn cũng làm khuôn. Một mạch ngắn cho một mạch ngắn, và hai mạch ấy nằm bên nhau: lần đầu tiên có một *mạch kép với cả hai đầu định sẵn.* Có hai mạch kép như thế.

::: figure fig:pcr-cycle-three {fig=b3-12-first-seen-in-cycle-three interactive=first-seen-in-cycle-three width=1}
Mọi mạch của ba chu kì, từ một mạch kép. Màu xám là hai mạch cũ, màu nhạt là các mạch dài có một đầu định sẵn, và màu đậm là các mạch ngắn có hai đầu định sẵn.
:::

Vậy câu đố có một lời đáp nhỏ. *Không ai bảo enzyme phải dừng ở đâu. Bản chép dừng ở chỗ khuôn của nó bắt đầu, và khuôn ấy bắt đầu bằng một đoạn mồi.* Dấu chấm hết của mạch này là chữ đầu tiên của mạch kia.

::: remark rem:pcr-not-the-whole-dna
PCR có chép toàn bộ DNA trong ống không? Mạch cũ thì dài, và chu kì nào nó cũng được đọc lại. Nhưng mỗi chu kì nó chỉ được đọc *hai lần*, mỗi mạch một lần, không hơn. Chỉ những gì nằm giữa hai đoạn mồi mới nhân đôi.
:::

## Hãy đếm chúng {#sec:pcr-count-them}

Sau $n$ chu kì, mỗi loại có bao nhiêu? Mạch cũ lúc nào cũng là hai. Mỗi chu kì viết từ chúng hai mạch dài mới, nên có $2n$ mạch dài. Tổng cộng có $2 \times 2^n$ mạch. Phần còn lại là mạch ngắn.

::: law law:pcr-short-ones (Mạch ngắn thắng) {lean="none: đếm bằng tay, và làm lại bằng một chương trình theo dõi từng mạch"}
Bắt đầu với một mạch kép, và cho mọi mạch được chép trong mọi chu kì. Sau $n$ chu kì có $2^n$ mạch kép, và trong đó
$$ 2^n - 2n $$ {#eq:pcr-short-ones}
mạch kép có cả hai đầu do các đoạn mồi định sẵn.
:::

::: example ex:pcr-count-the-short-ones (Từ một đến sáu chu kì)
Hãy thay số vào.

| Số chu kì | Mạch kép | Cả hai đầu định sẵn | Mạch đơn dài |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 0 | 2 |
| 2 | 4 | 0 | 4 |
| 3 | 8 | 2 | 6 |
| 4 | 16 | 8 | 8 |
| 5 | 32 | 22 | 10 |
| 6 | 64 | 52 | 12 |

Sau mười chu kì là 1004 trong số 1024. Sau ba mươi chu kì có hơn một tỉ mạch kép, và chỉ 60 mạch kép trong đó có một mạch dài.
:::

::: figure fig:pcr-long-and-short {fig=b3-12-long-and-short width=1}
Mạch đơn dài và mạch đơn ngắn từ một mạch kép. Mạch dài tăng theo một đường thẳng, mạch ngắn tăng bằng cách nhân đôi. Mỗi nấc của thang lớn gấp mười nấc bên dưới.
:::

Sáu mươi trong một tỉ: vì thế cuối cùng bạn thấy *một độ dài* chứ không phải một vệt nhoè gồm mọi độ dài. Hai kiểu tăng đã chạy song song. Một kiểu lần nào cũng thêm cùng một số, kiểu kia thì nhân đôi. Nhân đôi bao giờ cũng thắng, kể cả khi nó bắt đầu muộn.

::: figure fig:pcr-check-four {fig=b3-12-check-count-cycle-four width=1}
Khuôn từ chu kì thứ ba. Mỗi khuôn này cho mạch mới nào?
:::

::: check chk:pcr-count-four
1. Khuôn phía trên trong @fig:pcr-check-four là một mạch dài. Bản chép của nó dài hay ngắn?
2. Khuôn phía dưới là một mạch ngắn. Bản chép của nó dài hay ngắn?
3. Sau chu kì thứ tư có 32 mạch đơn. Bao nhiêu mạch cũ, bao nhiêu mạch dài, bao nhiêu mạch ngắn?
4. Giả sử hai đoạn mồi chỉ *ra xa* nhau. Sau bốn chu kì bạn được gì?
:::

## Con số gây bất ngờ {#sec:pcr-thirty}

Bây giờ hãy quên vài mạch dài đi. Nếu mọi mạch đều được chép, số lượng nhân đôi trong mỗi chu kì. Nếu cứ mười mạch có một mạch lỡ lượt, nó tăng gấp 1,9. Khác biệt này trông có vẻ nhỏ.

::: definition def:pcr-yield (Hiệu suất của một chu kì) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Hiệu suất* $y$ của một chu kì là tỉ lệ các mạch kép được chép trong chu kì ấy. Với $y = 1$, số lượng nhân đôi. Với $y = 0$, không có gì xảy ra. Nhiều bài báo viết $E = 1 + y$ và gọi nó là hiệu quả (*efficiency*), hoặc gọi chính $y$ như thế. Hãy luôn xem người ta muốn nói cái nào trong hai cái.
:::

::: derivation der:pcr-growth (Các bản chép tăng lên thế nào)
Trước một chu kì có $N$ mạch kép. Một tỉ lệ $y$ trong số đó được chép, nên thêm $yN$ mạch kép. Sau chu kì có $N + yN = N(1 + y)$. Làm như thế $n$ lần, bắt đầu với $N_0$:
$$ N_n = N_0\,(1 + y)^n . $$ {#eq:pcr-growth}
Có một điều đã lặng lẽ đi vào: rằng $y$ như nhau trong mọi chu kì. Điều này đúng chừng nào trong ống chưa có gì thiếu.
:::

::: example ex:pcr-thirty-cycles (Một phân tử, ba mươi chu kì)
Hãy thay $N_0 = 1$ và $n = 30$ vào @eq:pcr-growth.

| Hiệu suất | Thừa số trong một chu kì | Sau 30 chu kì |
| ---: | ---: | ---: |
| 1 | 2 | $1{,}07 \times 10^9$ |
| 0,9 | 1,9 | $2{,}3 \times 10^8$ |
| 0,8 | 1,8 | $4{,}6 \times 10^7$ |

Hiệu suất 0,9 nghe như chín phần mười của kết quả tốt nhất. Nó cho *một phần năm*. Hiệu suất 0,8 cho một phần 24. Một mất mát nhỏ ở mỗi bước là một mất mát lớn sau ba mươi bước.
:::

::: figure fig:pcr-growth {fig=b3-12-one-to-thousand-million width=1}
Sự tăng từ một phân tử với ba hiệu suất. Trên thang này mỗi hiệu suất là một đường thẳng, và độ dốc cho biết hiệu suất.
:::

Bài báo đầu tiên năm 1985 nêu con số 220 000 lần trong phần tóm tắt, và đó là một tin chấn động [@saiki1985]. Như thế là bao nhiêu lần nhân đôi hoàn hảo? Vì $2^{18} = 262\,144$, nên là hơi ít hơn mười tám lần.
