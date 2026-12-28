---
title: Hai mũi tên tìm ra một chỗ
source: content/B3-molecular-biology-for-chemists/12-pcr/03-two-arrows-that-find-one-place.md
source_hash: 64db185c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người có hai bộ nhiễm sắc thể, tổng cộng 6,2 tỉ cặp. Đâu đó trong ấy có gen của insulin, dài 1431 chữ. Hai đoạn mồi dài khoảng hai mươi chữ phải tìm ra nó. Vì sao chúng không bám cả vào một trăm chỗ khác?

## Dài bao nhiêu thì đủ? {#sec:pcr-how-long}

Hãy nghĩ đến một từ mà bạn tìm trong một văn bản gồm các chữ ngẫu nhiên. Một từ có một chữ thì ở đâu cũng gặp. Thêm một chữ là một lần khớp ngẫu nhiên hiếm đi bốn lần.

::: example ex:pcr-how-long-an-arrow (Mũi tên phải dài bao nhiêu?)
Một bộ nhiễm sắc thể của người có $3{,}055 \times 10^9$ cặp. Đoạn mồi có thể bám vào mạch nào cũng được, nên nó thử được $6{,}1 \times 10^9$ chỗ. Một từ cho trước dài $L$ chữ tình cờ đứng ở một chỗ trong $4^L$ chỗ. Số lần khớp dự kiến là
$$ \frac{\qty{6.1}{} \times 10^9}{4^L} . $$

| Số chữ | $4^L$ | Số lần khớp do ngẫu nhiên |
| ---: | ---: | ---: |
| 10 | $1{,}0 \times 10^6$ | 5800 |
| 15 | $1{,}1 \times 10^9$ | 5,7 |
| 16 | $4{,}3 \times 10^9$ | 1,4 |
| 17 | $1{,}7 \times 10^{10}$ | 0,36 |
| 20 | $1{,}1 \times 10^{12}$ | 0,006 |

Với mười sáu chữ, con số xuống gần một. Với hai mươi chữ, đó là một trường hợp trong 180.
:::

::: figure fig:pcr-word-length {fig=b3-12-word-length-and-chance width=1}
Số lần khớp do ngẫu nhiên trong một bộ nhiễm sắc thể của người, đếm cả hai mạch. Mỗi chữ thêm vào làm đường này xuống bốn lần, và nó cắt mức một ở giữa mười sáu và mười bảy.
:::

Vậy mười sáu chữ là ít nhất, và hai mươi chữ thì có dự trữ. Phần dự trữ ấy là cần thiết, vì một bộ gen thật không phải là văn bản ngẫu nhiên. Có những đoạn đứng trong đó hàng nghìn lần. Một đoạn mồi nằm trong một đoạn như thế sẽ tìm thấy tất cả chúng, dù nó dài đến đâu.

Và trên cánh cửa còn có ổ khoá thứ hai. *Một* chỗ sai thì không gây ra gì, hoặc gần như không, vì một mạch chỉ có một đầu định sẵn thì chỉ tăng theo đường thẳng (@sec:pcr-count-them). Muốn nhân đôi thì phải có hai chỗ sai nằm gần nhau, trên hai mạch đối nhau, và chỉ về phía nhau. Điều này hiếm hơn một lần khớp rất nhiều.

## Cặp mồi trên gen của chúng ta {#sec:pcr-the-pair}

Đây là hai đoạn mồi của cuốn sách này.

| Đoạn mồi | Văn bản, từ 5′ đến 3′ | Chỗ trong gen | Nóng chảy ở |
| --- | --- | --- | ---: |
| chỉ sang phải | AGCCTTTGTGAACCAACACC | 307 đến 326, trong exon 2 | 57,2 °C |
| chỉ sang trái | AGGGAGCAGATGCTGGTAC | 1330 xuống 1312, trong exon 3 | 57,4 °C |

Các nhiệt độ nóng chảy được tính như trong @sec:dna-melt, cho 1 µmol/L mạch và 0,05 mol/L muối. Hãy nhìn ba điều.

*Chúng quay mặt vào nhau.* Đoạn chỉ sang phải có các chữ của mạch trên, nên nó bám vào mạch *dưới*. Đoạn chỉ sang trái có các chữ của mạch dưới và bám vào mạch trên. Hãy đọc ngược nó và đổi từng chữ sang chữ bạn, bạn sẽ thấy nó trong gen: GTACCAGCATCTGCTCCCT.

*Chúng nóng chảy cùng nhau.* Nếu một đoạn còn bám ở nhiệt độ mà đoạn kia đã buông ra, thì mỗi chu kì chỉ có một mạch được chép.

*Chúng nằm trong hai exon khác nhau.* Đây là phần đẹp, và ví dụ tiếp theo dùng đến nó.

::: example ex:pcr-two-lengths (Hai độ dài, hai nguồn)
Bản chép dài bao nhiêu? Trong gen, nó đi từ chữ 307 đến chữ 1330, kể cả hai đầu. Đó là $1330 - 307 + 1 = 1024$ cặp.

Bây giờ hãy lấy DNA được viết từ *lời nhắn*. Trong đó intron 2 với 787 chữ của nó đã bị cắt ra. Bản chép có $1024 - 787 = 237$ cặp.

Vậy độ dài nói cho ta biết văn bản nào đã ở trong ống: gen hay lời nhắn của nó. Một cặp mồi có thể đặt một câu hỏi, và ở đây nó hỏi "trước hay sau khi cắt?"
:::

::: figure fig:pcr-arrows-on-gene {fig=b3-12-arrows-on-our-gene width=1}
Hai đoạn mồi trên gen và trên lời nhắn, vẽ theo cùng tỉ lệ. Các hộp là exon, và chúng có màu đậm ở nơi có văn bản cho protein. Giữa hai đoạn mồi là 1024 cặp của gen, và 237 cặp của lời nhắn.
:::

::: figure fig:pcr-check-arrow {fig=b3-12-check-which-arrow width=1}
Bốn cặp mũi tên trên cùng một mảnh DNA. Trong mỗi cặp, nửa mũi tên đánh dấu đầu 3′.
:::

::: check chk:pcr-which-arrow
1. Trong những hàng nào của @fig:pcr-check-arrow số bản chép nhân đôi?
2. Trong các hàng khác, số bản chép chỉ cộng thêm sau từng chu kì. Hãy lấy một hàng như thế và nói vì sao.
3. Một người bạn viết đoạn mồi chỉ sang trái là GTACCAGCATCTGCTCCCT, đúng như nó đứng trong gen. Trong ống sẽ hỏng ở đâu?
:::

## Một mũi tên dính vào chính nó {#sec:pcr-folds}

Đoạn mồi là một mạch đơn, và một mạch đơn có thể gấp lại (@sec:dna-rna-folds). Khi đó nó bận với chính mình. Bao nhiêu phần trong số chúng đang gấp? Chúng ta tính được điều này bằng chính cái bảng các chữ láng giềng đã cho nhiệt độ nóng chảy. Cần thêm một con số nữa: cái giá để uốn mạch thành một vòng. Với ba hoặc bốn chữ trong vòng, nó là 14,2 kJ/mol ở 37 °C [@nndbdna2026].

*Một đoạn mồi tốt.* Đoạn mồi chỉ sang trái có các chữ AGC và xa hơn là GCT. Chúng ghép đôi được, với bốn chữ trong vòng. Thân được lợi 14,7 kJ/mol trong 1 mol/L muối, và vòng tốn 14,2. Tổng là $-0{,}5$ kJ/mol, nên ở 37 °C khoảng một nửa số mạch đang gấp. Nghe có vẻ tệ. Nhưng ở 57 °C thân chỉ lợi 10,9 còn vòng tốn 17,1. Bây giờ cứ mười mạch thì có một mạch gấp, và trong muối loãng là một trong ba mươi. Nếp gấp đến rồi đi, và không ai bị giữ lại.

*Một đoạn mồi tồi.* Hãy lấy từ GCATTGTTCCACAATGCCAC. Bảy chữ đầu của nó ghép đôi với bảy chữ khác ở xa hơn, và còn ba chữ cho cái vòng. Ở 37 °C và 0,05 mol/L muối, nếp gấp này giữ với 12,7 kJ/mol, và trong một trăm mạch chưa đến một mạch đang mở. Nếp gấp chỉ nóng chảy ở khoảng 57 °C. Mà một mạch có văn bản khớp cũng giữ đoạn mồi này đến 57 °C. *Nếp gấp và đích đến giành nó ở cùng một nhiệt độ, và ở đó khoảng một nửa số mạch đang gấp.*

::: figure fig:pcr-folds {fig=b3-12-arrow-that-folds width=1}
Hai đoạn mồi gấp ngược vào chính mình. Bên trái là đoạn tốt với một thân ba cặp, bên phải là đoạn tồi với bảy cặp. Cả hai tỉ lệ là cho 0,05 mol/L muối.
:::

(Chúng tôi đã giảm phần lợi của thân cho muối loãng theo quy tắc của tập B1. Với cái vòng, chúng tôi dùng cái giá trong 1 mol/L muối, vì nguồn của chúng tôi không cho con số nào khác.)

## Những mũi tên gặp nhau {#sec:pcr-arrows-meet}

Hai đoạn mồi cũng có thể tìm thấy nhau. Hãy nhìn đoạn cuối của mồi chỉ sang trái: GTAC. Mạch bạn của chính nó lại là GTAC. Vậy hai bản của nó có thể nằm đầu nối đầu qua bốn chữ, và mỗi bản có một cái khuôn phía sau đầu 3′ của mình. Nếu enzyme đi ngang qua, nó viết cả hai đến hết. Kết quả là một mạch kép tí hon 34 cặp với một đoạn mồi ở cả hai đầu. *Nó có hai đầu định sẵn, nên từ nay nó nhân đôi.*

::: figure fig:pcr-meet {fig=b3-12-primers-that-meet width=1}
Hai bản của đoạn mồi chỉ sang trái. Phía trên, chúng ghép đôi qua bốn chữ cuối, và enzyme viết tiếp được từ cả hai đầu. Phía dưới, chúng ghép đôi ở giữa, với nhiều cặp hơn, nhưng các đầu 3′ thò ra tự do. Ở đó không viết được gì.
:::

Việc này xảy ra thường xuyên đến mức nào? Bốn cặp thì giữ yếu. Theo bảng các chữ láng giềng, sức giữ ở 37 °C là 4,7 kJ/mol, và ở 1 µmol/L thì vào một lúc bất kì, khoảng một mạch trong 100 000 có một mạch ghép đôi như thế. Điều đó hiếm, và trong một ống có nhiều văn bản đúng thì bạn không bao giờ thấy nó. Trong một ống *không có* văn bản nào, những bản chép nhỏ như thế có thời gian bốn mươi chu kì. Chất màu cũng phát sáng vì chúng. Vì vậy người ta xem cả độ dài hoặc sự nóng chảy của các bản chép sau đó, chứ không chỉ xem ánh sáng.

## Muối dời cả hai {#sec:pcr-salt}

Còn một điều nữa quyết định một mũi tên có giữ được không: muối trong nước. Không có muối, hai mạch đẩy nhau ra.

::: figure fig:pcr-salt {fig=b3-12-salt-under-two-arrows interactive=salt-under-two-arrows width=1}
Nhiệt độ nóng chảy của hai đoạn mồi theo lượng muối. Cả hai cùng leo lên, nên cặp mồi vẫn là một cặp. Tính cho 1 µmol/L mạch.
:::

Từ 0,01 đến 1 mol/L muối, nhiệt độ nóng chảy của cả hai đoạn mồi leo từ 49,5 lên 73 °C. Bước ấy lớn hơn bước từ mười sáu chữ lên hai mươi chữ. Vậy "đoạn mồi này nóng chảy ở 57 độ" mới là nửa câu. Nửa kia là *trong thứ nước nào*.
